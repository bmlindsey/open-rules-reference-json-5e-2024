# Open Rules Reference JSON for 5e (2024)

Open Rules Reference JSON is a shared way to say **where a rule is printed**.

It works like the index at the back of a book, in a form that software can read. For each rule, spell, feat or condition, it gives:

- **an id**, such as `5e-2024:condition/grappled`, so that different apps can refer to the same thing
- **the places it is printed**, by book, chapter, heading and page
- **who checked each place**, if anyone has, with the date and the copy of the book

It tells you where to read a rule, not what the rule says. You still need the book or the free [System Reference Document (SRD)](https://www.dndbeyond.com/srd) for that.

## What it looks like

This entry says that the Grappled condition is on page 182 of the SRD:

```json
{
  "id": "5e-2024:condition/grappled",
  "name": "Grappled",
  "citations": [
    {
      "id": "srd-glossary",
      "locator": {
        "book": "srd-5.2.1",
        "chapter": "Rules Glossary",
        "heading": "Grappled [Condition]",
        "page": 182
      },
      "checked": {
        "date": "2026-12-25",
        "by": "Example Reviewer",
        "against": "PDF, version 5.2.1"
      }
    }
  ]
}
```

## What is here

| File | What it is for |
| --- | --- |
| [Sample index](drafts/pilot.json) | 24 rules, spells, feats and other entries you can look through or use. Its places are not marked as checked, so look in the book before you rely on one. |
| [Small example](examples/example-corpus.json) | Four entries that show the format. A good starting point for your own file. |
| [Specification](SPECIFICATION.md) | What every field means, and the rules a file must follow. |
| [Schema](schemas/0.1.0/corpus.schema.json) | Lets editors and other software check the layout of a file. |
| [Changelog](CHANGELOG.md) | What each version contains. |

The format is at version 0.1.0. This is a preview, so details may change.

## Check your own file

The checker finds mistakes such as missing fields, repeated ids and books that are not listed. It needs [Python 3](https://www.python.org/downloads/). Download this repository, open a terminal in its folder, and run:

```
pip install jsonschema
python scripts/validate.py my-index.json
```

Replace `my-index.json` with the name of your file. Two options do more:

| To do this | Run this |
| --- | --- |
| Check that a draft is complete enough to release | `python scripts/validate.py --release my-index.json` |
| See what changed since an older version | `python scripts/validate.py --previous old.json new.json` |

The checker cannot tell whether a page number is right. Only a person with the book can do that.

## Related projects

- [Open Character JSON](https://github.com/bmlindsey/open-character-json-5e-2024) describes characters. It uses the same ids.
- [Open Rules Question JSON](https://github.com/bmlindsey/open-rules-question-json-5e-2024) describes rules questions with worked answers. An answer can point to the places listed here.

[How the three formats work together](https://github.com/bmlindsey/open-rules-question-json-5e-2024/blob/main/WORKING_TOGETHER.md) explains the connections with a full example.

## License

This project is free to use under the [MIT License](LICENSE). Material from the SRD is under the Creative Commons Attribution 4.0 license, as credited in the [notice](NOTICE.md).

This is an independent, unofficial project. It is compatible with fifth edition.
