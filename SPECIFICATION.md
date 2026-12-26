# Open Rules Reference JSON Specification for 5e (2024)

Version 0.1.0 (preview)

Open Rules Reference JSON (ORRJSON) is a file format for an index of the fifth edition (2024) rules. For each rule, spell, feat, condition or other named thing, it answers three questions:

- **What is its id?** Software uses the id to refer to it.
- **Where is it printed?** The book, chapter, heading and page.
- **Has a person checked that place?** If so, who, when, and in which copy.

The format does not contain the rules themselves. It is not tied to any app, and you can use it on its own.

This document is for anyone who wants to read, make or use one of these files. If you only want to see what a file looks like, section 1 is enough.

**Words used here**

| Word | Meaning |
| --- | --- |
| Concept | One named thing in the rules, such as Grappled or Fireball |
| Corpus | One file: a list of concepts and the sources they are printed in |
| Source | A book, document or website |
| Citation | One place where a concept is printed |
| Locator | The part of a citation that gives the book, chapter, heading and page |
| Prefix | The part of an id before the colon, such as `srd-5.2` |
| SRD | The System Reference Document, a free document with part of the rules |
| Errata | A publisher's list of corrections to a book |
| Checker | A program that looks for mistakes in a corpus |

**Must** means required. **Should** means recommended. **May** means allowed.

The [schema](schemas/0.1.0/corpus.schema.json) (JSON Schema Draft 2020-12) defines the layout of a file. This document defines what the fields mean. The checker, `scripts/validate.py`, tests a file against both. The [README](README.md#check-your-own-file) shows how to run it.

## 1. What a file contains

One file holds one whole corpus.

| Field | Required | What it holds |
| --- | --- | --- |
| `$schema` | | Address of the schema, which helps some editors |
| `format` | yes | Always `orrjson` |
| `schemaVersion` | yes | Version of the format: `0.1.0` |
| `ruleset` | yes | Always `5e-2024` |
| `id` | yes | Short name of the corpus, in lowercase with hyphens. It stays the same in every version |
| `version` | yes | Version of the corpus (section 8) |
| `name` | yes | Title for people to read |
| `scope` | yes | What the corpus covers, and what it is known to leave out |
| `license`, `attribution` | | The terms of use, and the credit it gives |
| `sources` | yes | The books and documents it points to (section 4) |
| `concepts` | yes | The concepts (section 5) |
| `extensions` | | Extra data for a particular app (section 10) |

Here is a small but complete corpus:

```json
{
  "format": "orrjson",
  "schemaVersion": "0.1.0",
  "ruleset": "5e-2024",
  "id": "example-corpus",
  "version": "0.1.0-draft.1",
  "name": "Example corpus",
  "scope": "Four concepts that show the format. Everything else is left out.",
  "attribution": "This work includes material from the System Reference Document 5.2.1 (“SRD 5.2.1”) by Wizards of the Coast LLC, available at https://www.dndbeyond.com/srd. The SRD 5.2.1 is licensed under the Creative Commons Attribution 4.0 International License, available at https://creativecommons.org/licenses/by/4.0/legalcode.",
  "sources": {
    "srd-5.2.1": { "name": "System Reference Document 5.2.1", "medium": "pdf", "prefix": "srd-5.2", "license": "CC-BY-4.0", "url": "https://www.dndbeyond.com/srd" },
    "phb-2024": { "name": "Player's Handbook (2024)", "medium": "print", "prefix": "phb-2024", "published": 2024 }
  },
  "concepts": [
    {
      "id": "srd-5.2:rule/ability-check",
      "name": "Ability Check",
      "citations": [
        {
          "id": "srd-glossary",
          "locator": { "book": "srd-5.2.1", "chapter": "Rules Glossary", "heading": "Ability Check", "page": 176 },
          "checked": { "date": "2026-12-25", "by": "Example Reviewer", "against": "PDF, version 5.2.1" }
        },
        {
          "id": "srd-play",
          "locator": { "book": "srd-5.2.1", "chapter": "Playing the Game", "heading": "Ability Checks", "page": 6 },
          "checked": { "date": "2026-12-25", "by": "Example Reviewer", "against": "PDF, version 5.2.1" }
        },
        { "id": "phb-glossary", "locator": { "book": "phb-2024", "chapter": "Rules Glossary", "heading": "Ability Check" } }
      ]
    },
    {
      "id": "srd-5.2:condition/grappled",
      "name": "Grappled",
      "citations": [
        {
          "id": "srd-glossary",
          "locator": { "book": "srd-5.2.1", "chapter": "Rules Glossary", "heading": "Grappled [Condition]", "page": 182 },
          "checked": { "date": "2026-12-25", "by": "Example Reviewer", "against": "PDF, version 5.2.1" }
        }
      ]
    },
    {
      "id": "srd-5.2:feat/archery",
      "name": "Archery",
      "citations": [
        {
          "id": "srd",
          "locator": { "book": "srd-5.2.1", "chapter": "Feats", "parents": ["Feat Descriptions", "Fighting Style Feats"], "heading": "Archery", "page": 87 },
          "checked": { "date": "2026-12-25", "by": "Example Reviewer", "against": "PDF, version 5.2.1" }
        }
      ]
    },
    {
      "id": "phb-2024:feat/lucky",
      "name": "Lucky",
      "citations": [
        { "id": "phb", "locator": { "book": "phb-2024", "chapter": "Feats", "heading": "Lucky" } }
      ],
      "absentFrom": [
        { "book": "srd-5.2.1", "checked": { "date": "2026-12-25", "by": "Example Reviewer", "against": "PDF, version 5.2.1" } }
      ]
    }
  ]
}
```

The reviewer in this example is made up, but the SRD pages are real. Nobody has checked the two *Player's Handbook* citations, so they have no `page` and no `checked`.

## 2. Main ideas

**It is an index, not a rulebook.** A corpus says where to read a rule, never what the rule says.

**Unchecked places are marked as unchecked.** A citation without `checked` is only a lead. An app that shows one must say that it is unconfirmed.

**A missing field means "not stated".** It never means no, none or zero, and `null` is not used. For example, a concept without an SRD citation might still be in the SRD. Only `absentFrom` says that it is not.

**Software must not guess.** If an id is not found, the answer is "not found". Software must not pick something with a similar name instead. Names are for people and for search.

**Links go one way.** Character and question files can point to a corpus. A corpus does not point back to them.

**Text is plain text.** Software must not treat it as HTML or code.

## 3. Ids

### How an id is built

An id has the form `prefix:kind/name`. Some ids have extra parts, such as `srd-5.2:feature/fighter/second-wind`.

| Part | In `srd-5.2:condition/grappled` | Meaning |
| --- | --- | --- |
| Prefix | `srd-5.2` | The source the id is based on |
| Kind | `condition` | What sort of thing it is |
| Name | `grappled` | Its name, in lowercase with hyphens |

[Open Character JSON](https://github.com/bmlindsey/open-character-json-5e-2024) (OCJSON) uses the same ids, so the same thing must have the same id in both formats. Section 3 of the OCJSON specification explains how to turn a name into an id and which extra parts to use. In ORRJSON, that advice is required.

If the OCJSON specification itself uses an id, keep that id. For example, Unarmed Strike is `srd-5.2:action/unarmed-strike`, even though the Rules Glossary does not label it as an action.

For software, the exact pattern is:

```
^[a-z0-9]+(?:[.-][a-z0-9]+)*:[a-z0-9]+(?:-[a-z0-9]+)*(?:/[a-z0-9]+(?:-[a-z0-9]+)*)+$
```

### The prefix: SRD first

1. If the concept is in the SRD, use `srd-5.2`.
2. If not, use the prefix of the first 2024 rulebook that prints it, such as `phb-2024`.
3. For homebrew and other publishers, use a prefix of your own.

This applies to general rules as well as to character options. An ability check, for example, is `srd-5.2:rule/ability-check`.

A concept is "in the SRD" only if the rule itself is printed there. A mention of its name is not enough. If the SRD prints only part of the rule, the prefix is still `srd-5.2`, and `covers` in the citation says which part.

**A prefix does not give permission to quote.** It only shows which source the id was based on. To see where something is printed, look at `citations` and `absentFrom`.

### The kind

Use the most exact kind that fits. Use `rule` only when no other kind does.

| Kind | Used for |
| --- | --- |
| Those recommended in OCJSON | `class`, `subclass`, `species`, `background`, `feat`, `feature`, `trait`, `option`, `spell`, `spell-school`, `skill`, `tool`, `language`, `weapon`, `armor`, `gear`, `magic-item`, `weapon-group`, `armor-group`, `weapon-property`, `mastery`, `condition`, `damage-type`, `creature-type`, `creature`, `action` |
| `area-of-effect`, `attitude`, `hazard` | Rules Glossary entries with that tag. Entries tagged Action or Condition use `action` or `condition` |
| `ability`, `sense` | The six abilities, and senses such as Darkvision |
| `rule` | Every other rule or term, such as Cover, Proficiency or Opportunity Attacks |

You may use another lowercase word as a kind, but a checker should warn about it in case it is a misspelling.

For a `rule`, take the name in the id from the Rules Glossary if it has an entry there. Otherwise, take it from the heading. For example, the glossary has "Ability Check" and a chapter has "Ability Checks", so the id ends in `ability-check`.

Some glossary headings have a tag in brackets, such as `Grappled [Condition]`. Leave the tag out of the id and out of `name`.

### An id does not change

Before version 1.0.0 of a corpus, an id may still change. List the old id in `formerIds`, or explain the change in the changelog. From 1.0.0 on, an id does not change. It stays the same even if a new SRD adds the concept, the book is reprinted, or a better name comes along.

The only exception is an id that was wrong from the start. It may have been misspelled, or it may have used `phb-2024` for something that was in the SRD. In that case, correct the id and list the old one in `formerIds`. Never use an old id for something else.

## 4. Sources

`sources` lists each book or document that the corpus points to. Each one is stored under a short **book code**, and citations use that code.

| Field | Required | What it holds |
| --- | --- | --- |
| `name` | yes | Title |
| `medium` | yes | `print`, `pdf` or `web` |
| `prefix` | | The id prefix that belongs to this source |
| `publisher`, `published`, `version`, `url` | | Publisher, year, version and web address |
| `license`, `attribution` | | The terms of the source, and the credit it asks for, if known |
| `note` | | Anything else |
| `extensions` | | Extra data for a particular app |

These book codes are fixed, so that every file uses the same ones:

| Book code | Id prefix | Source |
| --- | --- | --- |
| `srd-5.2.1` | `srd-5.2` | System Reference Document 5.2.1 |
| `phb-2024` | `phb-2024` | Player's Handbook (2024) |
| `dmg-2024` | `dmg-2024` | Dungeon Master's Guide (2024) |
| `mm-2024` | `mm-2024` | Monster Manual (2024 rules, published 2025) |
| `basic-rules-2024` | none | Basic Rules (2024), online |

For any other source, make a code of the form `prefix:word`, such as `tidebound:harbor-guide`.

- **SRD versions:** the book code names the exact version, but the id prefix does not. SRD 5.2.2, for example, would be a new source that still has the prefix `srd-5.2`. The ids would stay the same, and each concept would get a new citation once a person had looked it up there.
- **Printings:** all printings of a book share one code. `checked` says which printing a person looked at. If a later printing moves a passage, correct the page and check it again.
- **Errata:** an errata document is a source of its own, such as `errata:phb-2024`. A concept that it changes has a citation for the errata as well as for the original place.

## 5. Concepts

| Field | Required | What it holds |
| --- | --- | --- |
| `id` | yes | The id (section 3) |
| `name` | yes | The name as printed in the source that the prefix stands for |
| `otherNames` | | Other printed names, used only for search |
| `citations` | yes | Where it is printed (section 6). The list may be empty in a draft |
| `absentFrom` | | Sources that a person searched without finding it |
| `formerIds` | | Old ids that this one replaced |
| `note` | | A short remark, in the writer's own words |
| `extensions` | | Extra data for a particular app |

**Each thing that needs its own name is its own concept.** For example:

- Shield the spell and a Shield you carry are two concepts: `spell/shield` and `armor/shield`.
- Darkvision as a sense and Darkvision as a trait of a species are separate concepts.
- Magic Initiate is one concept, whichever class list a player picks. A choice made within an option is not a concept of its own.

**Do not make a concept for something that is printed only as a spell's material component.** The spell is the concept. An item that also has its own entry, such as Holy Water, is still a concept.

**Several concepts may point to the same place.** Dwarvish and Elvish are two languages in one table. Sharing a place does not make them the same or connect them.

**`absentFrom`** is a list. Each item must have a `book` and a `checked`, and may have a `note`.

**`formerIds`** helps software update old files. Characters and questions must use the current id. Software that accepts an old id must say so.

## 6. Citations

| Field | Required | What it holds |
| --- | --- | --- |
| `id` | yes | A short name for this place. No two citations of one concept may share it |
| `locator` | yes | The place itself |
| `covers` | | Which part of the concept is printed here, if it is not all of it |
| `checked` | | Who confirmed the place (section 7) |
| `extensions` | | Extra data for a particular app |

### The locator

| Field | Required | What it holds |
| --- | --- | --- |
| `book` | yes | A book code from `sources` |
| `heading` | yes | The closest heading above the passage |
| `chapter` | | The chapter |
| `parents` | | Any headings between the chapter and `heading`, starting with the broadest |
| `entry` | | The named part under the heading that holds the passage, if the heading covers several |
| `page`, `endPage` | | First and last page of the passage |
| `url` | | The same passage online. Required if the source's medium is `web` |

- **Copy the chapter and headings exactly as printed**, including a tag in brackets, such as `Grappled [Condition]`. Software compares them. Differences in capital letters, spacing and the style of quotation marks do not matter.
- **Use `entry` for a name that is not a heading.** It may be a row in a table, a bold name that opens a paragraph, such as a species trait, or an item in an errata document. Copy it as printed, even if it differs from the concept's name. A correction to the Shield, for example, may be listed under "Armor Table".
- **`page` is the number printed on the page**, not the position shown by a PDF viewer. Give the page that has the passage, even if its heading is on the page before.
- **Never estimate a page.** Leave `page` out until a person has looked it up. A page number from an older index may be kept, but without `checked`.
- **Use `endPage` only if the passage continues onto another page.** Passages in separate places are separate citations.

### The citation's id

Pick a name that says which passage it is and stays true if the page changes, such as `phb`, `phb-glossary` or `srd-play`. It may have up to 100 letters, digits, dots, underscores and hyphens, and must start with a letter or digit. The order of the citations has no meaning.

If you correct a heading or page, keep the id, because it is still the same passage. A different passage needs a new id. Once an id has been in a release, never use it for another passage.

## 7. Checking

`checked` records that a person looked a place up:

```json
{ "date": "2026-12-26", "by": "Example Reviewer", "against": "first printing" }
```

| Field | Required | What it holds |
| --- | --- | --- |
| `date` | yes | The day of the check |
| `by` | yes | The person, by any name they are happy to make public |
| `against` | yes | The exact copy: a printing, a version, or the day a web page was read |
| `note` | | A remark. It must never quote rules text |

**In a citation**, it means that the person opened that copy and found the rule itself, not only its name, under this heading and on this page. If the citation has `covers`, they confirmed that too.

**In `absentFrom`**, it means that the person searched that copy and the rule is not there.

- A program may suggest places, but only a person can check one.
- **If a locator or `covers` changes, the old `checked` must be removed or replaced.**
- Each check is for one place only. Checking the SRD says nothing about the *Player's Handbook*.
- A check does not give permission to quote. Whoever publishes a quotation is responsible for that decision.

## 8. Versions, drafts and releases

There are two version numbers, and they are independent:

- `schemaVersion` is the version of the format. Each schema accepts only its own exact version. Format version 0.1.0 is a preview, so it may still change.
- `version` is the version of the corpus.

Both use [Semantic Versioning](https://semver.org), which has three numbers: major, minor and patch. Once a version is released, it never changes.

For a corpus, raise the number that fits the change:

| Change | Number to raise |
| --- | --- |
| A corrected name, place or check | Patch |
| New concepts, citations or sources | Minor |
| A corrected or removed id, of a concept or a citation | Major, or minor while the version starts with 0 |

**A version with a suffix, such as `0.3.0-draft.1`, is a draft.** It may contain unchecked places.

**A version without a suffix, such as `0.3.0`, is a release.** It must also meet these rules:

1. Every concept has at least one citation, and every citation is checked.
2. Every locator has a `page`, unless the source's medium is `web`.
3. Every concept with the prefix `srd-5.2` has a checked citation from an SRD source.
4. Every concept with the prefix `phb-2024`, `dmg-2024` or `mm-2024` has a citation from that book. It also has a checked entry in `absentFrom` for an SRD source.
5. Every id from an earlier release is still there, unless it is listed in `formerIds` or the changelog of the corpus says why it is gone.

A release does not have to cover everything. It leaves out whatever has not been checked, and `scope` says what is missing.

## 9. What a checker does

A checker looks at three things and must report each one separately:

1. **Structure.** Does the file match the schema?
2. **Consistency.** Does it follow the rules below, which a schema cannot test?
3. **Release.** If it is a release, does it meet the rules in section 8?

A checker must not change the file or go online. It cannot tell whether a page is right. Only a person with the book can do that.

A consistent corpus follows all of these rules:

1. It is valid JSON in UTF-8, and no object uses the same field name twice.
2. No two concepts have the same id. An id in `formerIds` is not also a current id, and is not listed twice.
3. The prefix of every concept id is the `prefix` of a source.
4. Every `book` is in `sources`.
5. No two citations of one concept have the same id or the same place.
6. If there is an `endPage`, there is also a `page`, and `endPage` is higher.
7. A locator in a `web` source has a `url`.
8. No concept is both cited from a source and listed as absent from it.
9. No check has a date in the future.

A checker should also **warn** about things that are probably mistakes:

- a kind that is not in section 3
- an id whose prefix does not fit what `citations` and `absentFrom` say about the SRD
- a source that nothing uses
- two concepts with the same name whose ids differ only in the prefix or the last part

Some repeated names are correct. Darkvision, for example, is a trait of both dwarves and elves.

If a checker is also given the previous version, it should list every concept that changed. It should also report any locator that changed while its `checked` stayed the same.

## 10. Using it with other formats

**Characters.** An [Open Character JSON](https://github.com/bmlindsey/open-character-json-5e-2024) file refers to options by id. To find where an option is printed, look for exactly the same id in `concepts`. Homebrew and anything else the corpus does not cover will not be found. That is not an error.

**Questions.** In [Open Rules Question JSON](https://github.com/bmlindsey/open-rules-question-json-5e-2024) (ORQJSON), a step of an answer can point to a concept with `ref` and to a place with `citationId`. A bindings file tells ORQJSON which corpus to use. The entry looks like this:

```json
{
  "name": "rules",
  "format": "orrjson",
  "schemaVersion": "0.1.0",
  "version": "0.1.0-draft.1",
  "file": { "path": "rules.json", "sha256": "…", "pointer": "/concepts" },
  "idPointer": "/id",
  "citations": { "pointer": "/citations", "idPointer": "/id", "locatorPointer": "/locator" }
}
```

The ORQJSON checker then confirms two things. The `book`, `chapter`, `heading`, `entry` and pages in a question must match the ones in the corpus, and the corpus must be the `version` named in the bindings file. It does not look at `checked`, so a set of questions that needs checked places must use a release.

**Teaching topics.** A corpus does not say what to teach or which questions teach it. A set of questions can keep its own list of topics and link it to concept ids.

**Extensions.** An app may store extra data in `extensions`, under a web-style name that it controls, written in reverse, such as `com.example.app`. Extra data must not change the meaning of any other field.

## 11. What you may publish

This section is a policy, not legal advice.

A corpus may hold names, ids, headings, page numbers and short notes in the writer's own words. It must not hold rules text, tables, stat blocks, art or scans, and notes must not contain them either. Listing where a rule is printed does not give permission to copy the rule.

A corpus that uses material from SRD 5.2.1 must include the credit that the SRD asks for, as in the example in section 1. A corpus should also state its own `license`.

This specification, the schema and the tools are under the [MIT License](LICENSE).

The name of the format does not use the game's trademarks. Apps that use it should not suggest that the game's publisher endorses them.
