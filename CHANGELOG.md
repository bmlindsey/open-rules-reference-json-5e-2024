# Changelog

## 0.1.0 (preview)

The first version of the format, for the fifth edition (2024) rules. It includes:

- the specification, which explains every field
- a schema and a checker, which find mistakes in a file
- a small example with four entries
- a sample index with 24 entries, whose places are not marked as checked

Changes made during the preview:

- **One id prefix.** Everything in the core books now has the prefix `5e-2024`. It replaces `srd-5.2`, `phb-2024`, `dmg-2024` and `mm-2024`. Only the prefix changes, so `srd-5.2:condition/grappled` is now `5e-2024:condition/grappled`, and `phb-2024:feat/lucky` is now `5e-2024:feat/lucky`. To update a file, change the prefix of its ids and the `prefix` of its core book sources. The book codes `phb-2024`, `dmg-2024`, `mm-2024` and `basic-rules-2024` stay the same.
- **Names come from the *Player's Handbook*** if the concept is there. Otherwise, they come from the core book that prints it.
- **The System Reference Document (SRD) is no longer used.** The book code `srd-5.2.1` is gone, and no file has to cite or search the SRD. To update a file, remove its SRD source, citations and `absentFrom` entries. `absentFrom` is still there for other books.
- **Citation ids** should be made from the book, the chapter and, if needed, the name of the passage, such as `phb-play-they-dont-stack`.
- **The sample index** has new ids, and some of its citation ids are new too. It points only to the *Player's Handbook* and its errata. None of its citations are marked as checked, because the review behind the old marks covered only SRD page numbers, not headings.
