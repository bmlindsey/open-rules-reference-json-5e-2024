#!/usr/bin/env python3
"""Check Open Rules Reference JSON files.

Usage: python scripts/validate.py [options] corpus.json [more.json ...]
       python scripts/validate.py --self-test
Needs: pip install jsonschema

  --previous FILE  also show what changed since an older version
  --release        also check whether a draft is ready to release
  --json           print the results as JSON

The checker looks at three things: structure (does the file match the schema),
consistency (SPECIFICATION.md section 9) and release (section 8). Warnings point
out what is probably a mistake and never make a file fail. The checker cannot
tell whether a page is right: only a person with the book can. It never goes
online and never changes a file.

Exit codes: 0 passed, 1 failed, 2 wrong usage.
"""
import argparse
import copy
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError, validators

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT / "schemas" / "0.1.0" / "corpus.schema.json"
CASES = ROOT / "tests" / "cases.json"
SRD = "srd-5.2"
RULEBOOKS = ("phb-2024", "dmg-2024", "mm-2024")
KINDS = set("""
    class subclass species background feat feature trait option spell spell-school skill tool language weapon armor gear
    magic-item weapon-group armor-group weapon-property mastery condition damage-type creature-type creature action
    area-of-effect attitude hazard ability sense rule
""".split())
QUOTES = str.maketrans("\u2018\u2019\u201c\u201d", "''\"\"")


def no_duplicates(pairs):
    names = [name for name, _ in pairs]
    if len(names) != len(set(names)):
        raise ValueError("duplicate member name")
    return dict(pairs)


def no_constant(text):
    raise ValueError(f"{text} is not a JSON number")


def parse(data):
    try:
        return json.loads(data.decode("utf-8"), object_pairs_hook=no_duplicates, parse_constant=no_constant)
    except RecursionError:
        raise ValueError("the file is nested too deeply") from None


def whole_pattern(validator, pattern, instance, schema):
    """In Python a final $ also allows a line break after it. JSON Schema does not."""
    if isinstance(instance, str) and not re.search(re.sub(r"\$$", r"\\Z", pattern), instance):
        yield ValidationError(f"{instance!r} does not match {pattern!r}")


SchemaValidator = validators.extend(Draft202012Validator, {"pattern": whole_pattern})


def structure(doc):
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    checker = SchemaValidator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
    errors = sorted(checker.iter_errors(doc), key=lambda error: [str(part) for part in error.absolute_path])
    return ["".join(f"/{part}" for part in error.absolute_path) + f": {error.message}" for error in errors]


def split_id(concept_id):
    prefix, _, path = concept_id.partition(":")
    return prefix, path.split("/")[0]


def same_text(value):
    """Text as section 6 compares it: letter case, spacing and the style of quotation marks do not matter."""
    if isinstance(value, str):
        return " ".join(value.translate(QUOTES).split()).casefold()
    return tuple(same_text(item) for item in value) if isinstance(value, list) else value


def place(locator):
    return tuple(sorted((name, same_text(value)) for name, value in locator.items() if name != "url"))


def is_release(doc):
    return "-" not in doc["version"].partition("+")[0]


def srd_codes(doc):
    return {code for code, source in doc["sources"].items() if source.get("prefix") == SRD}


def consistency(doc):
    """Return (problems, warnings) for a corpus that has passed the schema."""
    problems, warnings = [], []
    sources, concepts = doc["sources"], doc["concepts"]
    prefixes, srd = {source.get("prefix") for source in sources.values()}, srd_codes(doc)
    # The latest date anywhere on Earth, so that a check made today is never in the future
    today = (datetime.now(timezone.utc) + timedelta(hours=14)).date().isoformat()
    current, former, names, used = {}, {}, {}, set()

    def check(ok, path, message):
        if not ok:
            problems.append(f"{path}: {message}")

    def expect(ok, path, message):
        if not ok:
            warnings.append(f"{path}: {message}")

    for index, concept in enumerate(concepts):
        check(concept["id"] not in current, f"/concepts/{index}/id", f"'{concept['id']}' is already used")
        current.setdefault(concept["id"], index)

    for index, concept in enumerate(concepts):
        path, (prefix, kind) = f"/concepts/{index}", split_id(concept["id"])
        check(prefix in prefixes, f"{path}/id", f"no source has the prefix '{prefix}'")
        expect(kind in KINDS, f"{path}/id", f"'{kind}' is not a kind in section 3")
        # The same trait or feature may belong to several species or classes, so only neighbors are compared
        group = concept["id"].rpartition("/")[0].partition(":")[2], same_text(concept["name"])
        expect(group not in names, f"{path}/name", f"'{names.get(group)}' has the same kind and name")
        names.setdefault(group, concept["id"])
        for old in concept.get("formerIds", []):
            check(old not in current, f"{path}/formerIds", f"'{old}' is also a current id")
            check(old not in former, f"{path}/formerIds", f"'{old}' is listed twice")
            former[old] = index

        citation_ids, places, cited = set(), set(), set()
        for number, citation in enumerate(concept["citations"]):
            here, locator = f"{path}/citations/{number}", citation["locator"]
            book = locator["book"]
            cited.add(book)
            check(citation["id"] not in citation_ids, f"{here}/id", f"'{citation['id']}' is already used in this concept")
            citation_ids.add(citation["id"])
            check(place(locator) not in places, f"{here}/locator", "this place is already cited")
            places.add(place(locator))
            check(book in sources, f"{here}/locator/book", f"'{book}' is not in sources")
            if "endPage" in locator:
                check("page" in locator and locator["endPage"] > locator["page"], f"{here}/locator/endPage", "must come with a lower page")
            if sources.get(book, {}).get("medium") == "web":
                check("url" in locator, f"{here}/locator", "a place in a web source needs a url")
            if "checked" in citation:
                check(citation["checked"]["date"] <= today, f"{here}/checked/date", "is in the future")
        absent = set()
        for number, absence in enumerate(concept.get("absentFrom", [])):
            here, book = f"{path}/absentFrom/{number}", absence["book"]
            absent.add(book)
            check(book in sources, f"{here}/book", f"'{book}' is not in sources")
            check(book not in cited, f"{here}/book", f"'{book}' is also cited")
            check(absence["checked"]["date"] <= today, f"{here}/checked/date", "is in the future")
        used |= cited | absent

        if prefix == SRD:
            expect(not absent & srd or cited & srd, f"{path}/id", "has the SRD prefix, but the SRD does not contain it")
        else:
            expect(not cited & srd, f"{path}/id", "is cited from the SRD, but does not have the SRD prefix")
    for code in sources:
        expect(code in used, f"/sources/{code}", "nothing uses this source")
    return problems, warnings


def release(doc):
    """Return what keeps a consistent corpus from being a release."""
    problems, srd = [], srd_codes(doc)

    def check(ok, path, message):
        if not ok:
            problems.append(f"{path}: {message}")

    for index, concept in enumerate(doc["concepts"]):
        path, (prefix, _) = f"/concepts/{index}", split_id(concept["id"])
        cited = {citation["locator"]["book"] for citation in concept["citations"]}
        check(cited, f"{path}/citations", "is empty")
        for number, citation in enumerate(concept["citations"]):
            here, locator = f"{path}/citations/{number}", citation["locator"]
            check("checked" in citation, here, "is not checked")
            check("page" in locator or doc["sources"][locator["book"]]["medium"] == "web", f"{here}/locator", "has no page")
        if prefix == SRD:
            check(cited & srd, path, "has the SRD prefix and no citation from the SRD")
        elif prefix in RULEBOOKS:
            check(prefix in cited, path, f"has no citation from '{prefix}'")
            absent = {absence["book"] for absence in concept.get("absentFrom", [])}
            check(absent & srd, path, "nobody has checked that the SRD lacks it")
    return problems


def compare(old, new):
    """Return (problems, warnings, changed concept ids) for a corpus and its previous version."""
    problems, warnings, changed = [], [], []
    if old["id"] != new["id"]:
        return [f"/id: is '{new['id']}', but the previous version has '{old['id']}'"], [], []
    if old["version"] == new["version"] and old != new and is_release(old):
        problems.append(f"/version: release {old['version']} has changed")
    before = {concept["id"]: concept for concept in old["concepts"]}
    after = {concept["id"]: concept for concept in new["concepts"]}
    renamed = {former: concept for concept in new["concepts"] for former in concept.get("formerIds", [])}
    for concept_id, concept in before.items():
        now = after.get(concept_id, renamed.get(concept_id))
        if now is None:
            changed.append(f"{concept_id} (removed)")
            warnings.append(f"{concept_id}: is gone and not in formerIds, so the changelog must say why")
            continue
        if now != concept:
            changed.append(concept_id if now["id"] == concept_id else f"{concept_id} (now {now['id']})")
        citations = {citation["id"]: citation for citation in now["citations"]}
        for citation in concept["citations"]:
            name, later = f"{concept_id}, citation '{citation['id']}'", citations.get(citation["id"])
            if later is None:
                warnings.append(f"{name}: is gone")
            elif "checked" in citation and citation["checked"] == later.get("checked") \
                    and (citation["locator"], citation.get("covers")) != (later["locator"], later.get("covers")):
                warnings.append(f"{name}: the place changed, but its check did not")
    old_ids = set(before) | {former for former, concept in renamed.items() if former in before}
    changed += [f"{concept_id} (new)" for concept_id in after
                if concept_id not in old_ids and not set(after[concept_id].get("formerIds", [])) & set(before)]
    return problems, warnings, changed


def check(data, previous=None, as_release=False):
    """Check the bytes of a corpus. Each check is a list of problems, or None if it was not made."""
    result = {"structure": [], "consistency": None, "release": None, "warnings": []}
    try:
        doc = parse(data)
    except ValueError as error:
        result["structure"].append(f": not valid JSON in UTF-8: {error}")
        return result
    result["structure"] = structure(doc)
    if result["structure"]:
        return result
    result["consistency"], result["warnings"] = consistency(doc)
    if previous is not None:
        problems, warnings, result["changed"] = compare(previous, doc)
        result["consistency"] += problems
        result["warnings"] += warnings
    if not result["consistency"] and (as_release or is_release(doc)):
        result["release"] = release(doc)
    return result


def passed(result):
    return not (result["structure"] or result["consistency"] or result["release"])


def show(name, result):
    print(f"{name}: {'passed' if passed(result) else 'FAILED'}")
    for gate in ("structure", "consistency", "release"):
        found = result[gate]
        print(f"  {gate}: {'not checked' if found is None else f'{len(found)} found' if found else 'pass'}")
        for problem in found or []:
            print(f"    {problem}")
    for warning in result["warnings"]:
        print(f"  warning: {warning}")
    for concept in result.get("changed", []):
        print(f"  changed: {concept}")


def main(arguments):
    parser = argparse.ArgumentParser(usage=__doc__, add_help=False)
    parser.add_argument("files", nargs="*")
    parser.add_argument("--previous")
    for flag in ("--release", "--json", "--self-test", "--help"):
        parser.add_argument(flag, action="store_true")
    options = parser.parse_args(arguments)
    if options.help:
        print(__doc__)
        return 0
    if options.self_test:
        return self_test()
    if not options.files or options.previous and len(options.files) > 1:
        parser.error("give one corpus, or several without --previous")
    try:
        previous, contents = None, {name: Path(name).read_bytes() for name in options.files}
        if options.previous:
            data = Path(options.previous).read_bytes()
            if check(data)["structure"]:
                parser.error("the previous version does not pass the schema")
            previous = parse(data)
    except OSError as error:
        parser.error(str(error))
    results = {name: check(data, previous, options.release) for name, data in contents.items()}
    if options.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for name, result in results.items():
            show(name, result)
    return int(not all(map(passed, results.values())))


# Self-test

def apply_changes(doc, changes):
    """Apply add, replace and remove operations, as in JSON Patch (RFC 6902)."""
    doc = copy.deepcopy(doc)
    for change in changes:
        *parents, name = [part.replace("~1", "/").replace("~0", "~") for part in change["path"].split("/")[1:]]
        node = doc
        for part in parents:
            node = node[int(part)] if isinstance(node, list) else node[part]
        if isinstance(node, list):
            name = len(node) if name == "-" else int(name)
        if change["op"] == "add":
            node.insert(name, change["value"]) if isinstance(node, list) else node.update({name: change["value"]})
            continue
        node[name]  # must already be there
        if change["op"] == "replace":
            node[name] = change["value"]
        else:
            del node[name]
    return doc


def self_test():
    """Every corpus here must be clean, and every case must give exactly the finding it names."""
    failed = 0
    cases = json.loads(CASES.read_text(encoding="utf-8"))
    corpora = sorted([*ROOT.glob("examples/*.json"), *ROOT.glob("drafts/*.json")])

    def report(name, good, detail):
        nonlocal failed
        failed += not good
        print(f"{'ok  ' if good else 'FAIL'} {name}: {detail}")

    def findings(result):
        return [(gate, text) for gate in ("structure", "consistency", "release", "warnings") for text in result[gate] or []]

    Draft202012Validator.check_schema(json.loads(SCHEMA.read_text(encoding="utf-8")))
    for path in corpora:
        found = findings(check(path.read_bytes()))
        report(path.relative_to(ROOT).as_posix(), not found, found[0][1] if found else "valid")
    sample = re.search(r"```json\n(.*?)```", (ROOT / "SPECIFICATION.md").read_text(encoding="utf-8"), re.S)[1]
    same = json.loads(sample) == json.loads((ROOT / "examples" / "example-corpus.json").read_text(encoding="utf-8"))
    report("sample in SPECIFICATION.md", same, "same as the example" if same else "differs from the example")

    for case in cases:
        base = json.loads((ROOT / case["base"]).read_text(encoding="utf-8"))
        previous = apply_changes(base, case["previous"]) if "previous" in case else None
        text = json.dumps(apply_changes(base, case.get("changes", [])))
        if "replaceText" in case:
            old, new = case["replaceText"]
            if text.count(old) != 1:
                raise ValueError(f"{case['name']}: the text to replace must appear once")
            text = text.replace(old, new)
        result = check(text.encode("utf-8"), previous, case.get("release", False))
        found, wanted = findings(result), case["expect"]
        if wanted == "valid":
            good = not found
        else:
            good = bool(found) and all(gate == wanted and case["message"] in text for gate, text in found)
        if "changed" in case:
            good = good and result["changed"] == case["changed"]
        report(case["name"], good, "; ".join(f"{text[:110]} [{gate}]" for gate, text in found[:3]) or "valid")
    print(f"{len(corpora)} corpora, {len(cases)} cases, {failed} failed")
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
