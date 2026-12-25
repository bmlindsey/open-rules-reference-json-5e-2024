# Open Rules Reference JSON for 5e (2024)

An open JSON format for an index of the fifth edition (2024) rules: what each rule, spell, feat or condition is called in data, where it is printed, and whether somebody has checked the place. It holds no rules text, and it belongs to no application. Version 0.1.0, working draft.

- [`SPECIFICATION.md`](SPECIFICATION.md): what every field means
- [`schemas/0.1.0/corpus.schema.json`](schemas/0.1.0/corpus.schema.json): the JSON Schema
- [`examples/example-corpus.json`](examples/example-corpus.json): the small corpus from the specification
- [`drafts/pilot.json`](drafts/pilot.json): 24 concepts chosen to test the format, with every place checked
- [`tests/cases.json`](tests/cases.json): small changes to those two files, each with the finding it must give
- [`CHANGELOG.md`](CHANGELOG.md) and [`NOTICE.md`](NOTICE.md)

To check a corpus:

```
pip install jsonschema
python scripts/validate.py drafts/pilot.json
python scripts/validate.py --release drafts/pilot.json
python scripts/validate.py --previous old.json new.json
python scripts/validate.py --self-test
```

`--release` holds a draft to the rules for a release. `--previous` lists what changed since the last version. The self-test checks the corpora here and the test cases, and GitHub runs it on every pull request and on every change to `main`.

The validator cannot say whether a page is right. That takes a person with the book.

## Related projects

- [Open Character JSON](https://github.com/bmlindsey/open-character-json-5e-2024) describes characters. It uses the same ids.
- [Open Rules Question JSON](https://github.com/bmlindsey/open-rules-question-json-5e-2024) describes worked rules questions. Its citations can lead to the places listed here.

Licensed under the [MIT License](LICENSE). Material from the SRD stays under CC-BY-4.0, as credited in [`NOTICE.md`](NOTICE.md).

This is an independent, unofficial project. It is compatible with fifth edition.
