9a22ec1e2e4378e5c7aaf54e6a26827c58c8b633
Implementer claims, not facts (attempt 2 of Task 11).
- Built: docs/developer-guide/dev-archive.md (usage page), an entry in docs/developer-guide/documentation-index.md, tests/dev_archive/test_docs.py.
- Approach: one page with a table of the seven subcommands, one section per subcommand with an example, then recovery, size rules, refused folders, the skip and keep reason tables and the two limits; every statement was written from the help texts and the code.
- T11.AC1: believed met by the page as a whole. T11.AC2: by the index entry. T11.AC3: by the test that removes each subcommand name from the page text.
- The fix pass after review 1 corrected five statements. In the keep-list row of the clean table it added the words "(it does keep an item in pack)", written from memory of KeepList.item and not checked against core.py; review 2 shows them false.
