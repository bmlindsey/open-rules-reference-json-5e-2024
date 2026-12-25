# Open Rules Reference JSON Specification for 5e (2024)

Version 0.1.0, working draft for review, 25 December 2026

Open Rules Reference JSON (ORRJSON) is a file format for an index of the fifth edition (2024) rules. For each rule, spell, feat, condition or other named thing it answers two questions: **what is it called in data**, and **where is it printed**. It also records whether somebody has checked the place.

The format does not hold the rules themselves. It has no rules text, no numbers from the rules, no questions and no lesson plans. It belongs to no application and can be used without any other format.

- Meaning is defined by this document.
- Structure is defined by [`schemas/0.1.0/corpus.schema.json`](schemas/0.1.0/corpus.schema.json) (JSON Schema Draft 2020-12).
- `scripts/validate.py` checks a corpus against both, as section 9 describes.

**Must**, **should** and **may** mark requirements, recommendations and permissions.

Two words are used throughout. A **concept** is one named thing in the rules. A **corpus** is one file of concepts and the sources they are printed in.

## 1. A corpus at a glance

One file holds a whole corpus.

| Field | Required | What it holds |
| --- | --- | --- |
| `$schema` | | Location of the schema, for editors |
| `format`, `schemaVersion`, `ruleset` | yes | `orrjson`, `0.1.0` and `5e-2024` |
| `id` | yes | Name of the corpus in lowercase with hyphens. Stays the same in every version |
| `version` | yes | Version of the corpus (section 8) |
| `name` | yes | Title for people |
| `scope` | yes | What the corpus covers, and what it is known to leave out |
| `license`, `attribution` | | Terms and credit for the corpus |
| `sources` | yes | The books and documents that are cited (section 4) |
| `concepts` | yes | The concepts (section 5) |
| `extensions` | | Application data |

A small corpus in full:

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

The reviewer is invented. The SRD pages are the real ones. The two handbook citations have not been checked, so they give no page and have no `checked`.

## 2. Principles

**An index, not a rulebook.** A corpus says where to read a rule, never what the rule says.

**Unchecked never looks checked.** A place without `checked` is a lead. An application that shows one must say that it is unconfirmed.

**Absent means "not stated".** It never means no, none or zero, and `null` is not used. A concept without an SRD citation is not thereby missing from the SRD. Only `absentFrom` says that.

**Nothing is guessed.** An id that is not found is unresolved. A reader must never look for a similar name instead. Names are for people and for search.

**One way only.** A corpus does not refer to characters, questions or topics. They refer to it.

**Text is plain text.** A reader must not treat it as HTML or code.

## 3. Ids

### Form

A concept id has the form `prefix:kind/slug`, with more segments where needed, such as `srd-5.2:feature/fighter/second-wind`. It is the content id of [Open Character JSON](https://github.com/bmlindsey/open-character-json-5e-2024) (OCJSON), and the same thing has the same id in both. The exact pattern is:

```
^[a-z0-9]+(?:[.-][a-z0-9]+)*:[a-z0-9]+(?:-[a-z0-9]+)*(?:/[a-z0-9]+(?:-[a-z0-9]+)*)+$
```

The naming advice in section 3 of the OCJSON specification applies here as a rule: how a name becomes a slug, and which segments go in the middle. An id that the OCJSON specification itself uses must be kept. This is why Unarmed Strike is `srd-5.2:action/unarmed-strike`, although the glossary does not tag it as an action.

### The prefix: SRD first

1. If the concept is in the SRD, the prefix is `srd-5.2`.
2. If not, it is the prefix of the first 2024 rules book that prints it, such as `phb-2024`.
3. Homebrew and other publishers use a prefix of their own.

This holds for general rules as well as for options, so an ability check is `srd-5.2:rule/ability-check`. There is no separate prefix for rules that belong to no book.

"In the SRD" means that the rule itself is printed there. A mention of the name is not enough. When the SRD prints only part of the concept, the prefix is still `srd-5.2`, and `covers` on the citation says which part.

**The prefix records where the concept was first found, and says nothing about permission to quote.** What is printed where today is in `citations` and `absentFrom`.

### The kind

The kind is the segment after the colon. It is not repeated in a field of its own.

| Kind | Used for |
| --- | --- |
| Those recommended in OCJSON | `class`, `subclass`, `species`, `background`, `feat`, `feature`, `trait`, `option`, `spell`, `spell-school`, `skill`, `tool`, `language`, `weapon`, `armor`, `gear`, `magic-item`, `weapon-group`, `armor-group`, `weapon-property`, `mastery`, `condition`, `damage-type`, `creature-type`, `creature`, `action` |
| `area-of-effect`, `attitude`, `hazard` | Glossary entries with that tag. The other two tags, Action and Condition, are in the row above |
| `ability`, `sense` | The six abilities, and senses such as Darkvision |
| `rule` | Every other rule or term, such as Cover, Proficiency or Opportunity Attacks |

Use the most precise kind that fits, and `rule` only when none does. Another lowercase word is valid, but a checker should warn about it, since it may be a misspelling.

For a `rule`, the slug comes from the entry in the Rules Glossary when there is one, and otherwise from the heading. The glossary has "Ability Check" and a chapter has "Ability Checks", so the slug is `ability-check`. A tag in brackets is never part of a slug or a `name`.

### An id does not change

From the first release that contains it, an id is permanent. A new SRD that adds the concept, a reprint, or a better name does not change it.

The one exception is an id that was wrong on the day it was assigned, such as a misspelling, or `phb-2024` for something the SRD did contain. It is then corrected, and the old id goes in `formerIds`. An id is never used again for something else.

## 4. Sources

`sources` has one member for each book or document that is cited. The member name is the **book code** that citations use.

| Field | Required | What it holds |
| --- | --- | --- |
| `name` | yes | Title |
| `medium` | yes | `print`, `pdf` or `web` |
| `prefix` | | Prefix of the ids of concepts first found in this source |
| `publisher`, `published`, `version`, `url` | | Publisher, year, version and address |
| `license`, `attribution` | | Terms of the source and the credit it requires, where known |
| `note`, `extensions` | | Anything else |

These codes are fixed, so that every corpus and every question uses the same ones:

| Book code | Id prefix | Source |
| --- | --- | --- |
| `srd-5.2.1` | `srd-5.2` | System Reference Document 5.2.1 |
| `phb-2024` | `phb-2024` | Player's Handbook (2024) |
| `dmg-2024` | `dmg-2024` | Dungeon Master's Guide (2024) |
| `mm-2024` | `mm-2024` | Monster Manual (2024 rules, published 2025) |
| `basic-rules-2024` | | Basic Rules (2024), online |

Any other source has a code of the form `prefix:word`, such as `tidebound:harbor-guide`.

- **The code of the SRD is exact and its id prefix is not.** SRD 5.2.2 would be a new source with the prefix `srd-5.2`. Ids stay the same, and each concept gets a new citation once somebody has looked it up there.
- **Printings of a book share one code.** Which printing somebody looked at is in `checked`. If a later printing moves a passage, correct the page and check it again.
- **An errata document is a source like any other**, such as `errata:phb-2024`. A concept that it changes cites it beside the original place.

## 5. Concepts

| Field | Required | What it holds |
| --- | --- | --- |
| `id` | yes | Section 3 |
| `name` | yes | The name as printed in the source of the prefix |
| `otherNames` | | Other printed names, for search only |
| `citations` | yes | Where it is printed (section 6). May be empty in a draft |
| `absentFrom` | | Sources that somebody searched without finding it |
| `formerIds` | | Wrong ids that this one replaced |
| `note` | | A short remark for people, in the writer's own words |
| `extensions` | | Application data |

**One concept for each thing that a character, a question or a reader needs to name.** Shield the spell and a Shield on the arm are two concepts, `spell/shield` and `armor/shield`. Darkvision is one concept as a sense and another as a trait of a species. A pick made within an option is not a concept of its own: there is one Magic Initiate, whatever class list was chosen.

**Several concepts may cite the same place.** Dwarvish and Elvish are two languages in one table. This does not make them the same or connect them.

**`absentFrom`** lists entries with a `book`, a `checked`, and optionally a `note`. The `checked` is always required: without it there is nothing to say.

**`formerIds`** is for migration. A tool can use it to correct old files. Characters and questions must use the current id, and a reader must not treat an old one as equal without saying so.

## 6. Citations

| Field | Required | What it holds |
| --- | --- | --- |
| `id` | yes | Name of this place, unique within the concept |
| `locator` | yes | The place |
| `covers` | | Which part of the concept is printed here, when it is not the whole |
| `checked` | | Who confirmed the place (section 7) |
| `extensions` | | Application data |

### `locator`

| Field | Required | What it holds |
| --- | --- | --- |
| `book` | yes | A book code from `sources` |
| `heading` | yes | The nearest heading over the passage |
| `chapter` | | The chapter |
| `parents` | | Headings between the chapter and `heading`, the widest first |
| `entry` | | The named part under the heading that holds the passage, when the heading covers several |
| `page`, `endPage` | | First and last page of the passage |
| `url` | | The same passage online. Required when the medium is `web` |

- **Write chapter and headings exactly as printed**, including a tag in brackets: `Grappled [Condition]`. Applications compare them. Letter case, spacing and the style of quotation marks do not matter.
- **`entry` is for a name that is not a heading**: a row of a table, a bold name that opens a paragraph, such as a trait of a species, or an item in an errata document. Write it as printed there, even when it is not the name of the concept. An erratum to the Shield may stand under "Armor Table".
- **`page` is the number printed on the page**, never the position in a PDF viewer. It is the page that holds the passage, even when the heading is on the page before.
- **Leave `page` out until somebody has looked it up.** Never estimate one. A page from an older index may be kept without `checked`.
- `endPage` is used only when the passage runs on. Passages in separate places are separate citations.

### The id of a citation

It has 1 to 100 characters: letters, digits and `. _ -`, starting with a letter or digit. Choose one that says which passage is meant and that stays true when a page changes, such as `phb`, `phb-glossary` or `srd-play`. The order of the list has no meaning.

A corrected heading or page keeps the id, because the passage is the same. A different passage gets a new id. A released id is not used again for another passage.

## 7. Checking

```json
{ "date": "2026-12-26", "by": "Example Reviewer", "against": "first printing" }
```

| Field | Required | What it holds |
| --- | --- | --- |
| `date` | yes | Day of the check |
| `by` | yes | The person, by any name they are willing to publish |
| `against` | yes | The exact copy: a printing, a version, or the day a web page was read |
| `note` | | A remark, never quoted rules text |

**On a citation**, `checked` means that a person opened that copy and found the rule for this concept, not only its name, under this heading and on this page. If there is a `covers`, they confirmed it too.

**In `absentFrom`**, it means that a person searched that copy and the rule is not there.

- A program may find candidates. Its finding is not a check until a person confirms it.
- **When a locator or `covers` changes, the old `checked` must be removed or replaced.**
- One check speaks for one place. A check of the SRD says nothing about the handbook.
- A check says nothing about permission to quote. That is decided for each quotation by whoever publishes it.

## 8. Versions, drafts and releases

The version of the format, `schemaVersion`, and the version of a corpus, `version`, are independent. Both use Semantic Versioning, and a released version of either never changes. Each schema accepts only its own exact `schemaVersion`. Version 0.1.0 of the format is not released yet, so it may still change.

For a corpus:

| Change | Raises |
| --- | --- |
| A corrected name, place or check | Patch |
| New concepts, citations or sources | Minor |
| A corrected or removed id, of a concept or a citation | Major, or minor during 0.x |

**A version with a suffix, such as `0.3.0-draft.1`, is a draft.** It may hold unchecked places. **A version without one is a release**, and must also meet these rules:

1. Every concept has at least one citation, and every citation is checked.
2. Every locator has a `page`, unless the medium is `web`.
3. Every concept with the prefix `srd-5.2` has a checked citation from an SRD source. Every concept with the prefix `phb-2024`, `dmg-2024` or `mm-2024` has a citation from that book, and a checked entry in `absentFrom` for an SRD source.
4. No released id has disappeared, unless it is in `formerIds` or the changelog says why.

A release does not have to wait for everything. Concepts and citations that are not ready are left out of it and stay in the draft, and `scope` says what is missing.

## 9. Conformance

1. **Structure.** Does the file pass the JSON Schema?
2. **Consistency.** Does it pass the rules below, which a schema cannot check?
3. **Release.** If it is a release, does it meet section 8?

A checker must report each one separately, must not repair a file, and must not go online. No checker can tell whether a page is right. That takes a person with the book.

A consistent corpus meets all of these:

1. It is valid JSON in UTF-8. No object repeats a member name.
2. Concept ids are unique. No `formerIds` entry is also a current id, or is listed twice.
3. The prefix of every concept id is the `prefix` of a source.
4. Every `book` is in `sources`.
5. Citation ids are unique within their concept, and no concept cites the same place twice.
6. `endPage` comes with a `page` and is higher.
7. A locator in a `web` source has a `url`.
8. No concept is both cited from a source and absent from it.
9. No date of a check is in the future.

**Warnings** mark what is probably a mistake: a kind that is not in section 3, an id whose prefix does not fit what `citations` and `absentFrom` say about the SRD, a source that nothing uses, and two concepts with the same name whose ids differ only in the prefix or the last segment. Darkvision as a trait of dwarves and as a trait of elves is not a mistake.

When a checker is given the previous version too, it should also list every concept that changed, and report a locator that changed while its `checked` stayed the same.

## 10. Use with the other formats

**Characters.** An OCJSON record names options by content id. Look the id up in `concepts`, exactly. Homebrew and options outside the corpus will not be found, and that is not an error.

**Questions.** [Open Rules Question JSON](https://github.com/bmlindsey/open-rules-question-json-5e-2024) (ORQJSON) links a step of an answer to a concept with `ref`, and to a place with `citationId`. This entry in its bindings file connects the two:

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

The ORQJSON validator then checks that the `book`, `chapter`, `heading`, `entry` and pages written in a question are the ones listed here, and that the corpus is the `version` that was bound. It does not look at `checked`. A question bank that needs checked places must bind a release.

**Coverage.** What to teach, and which questions teach it, belongs to the question bank. It joins its own list to concept ids. Nothing about it is stored here.

**Extensions** hold application data under a reverse-DNS name the application controls, such as `com.example.app`. They must not change the meaning of any field.

## 11. What may be published

This section describes the project's policy. It is not legal advice.

A corpus holds names, ids, headings, page numbers and the writer's own short notes. It must not hold rules text, tables, stat blocks, art or scans, and neither may its notes. Listing where a rule is printed gives no permission to copy it.

A corpus that uses material from SRD 5.2.1 must carry the attribution that document asks for, as in section 1. The specification, schema and tools are under the [MIT License](LICENSE). A corpus should state its own `license`.

The format does not use the game's trademarks in its name, and applications should not suggest that its publisher endorses them.
