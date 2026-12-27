model: claude-opus-5-6 family: claude rung: top launch: sonnet (launched on sonnet by the owner's rule of 2026-12-26 22:03 UTC ("A6 -recomment sonnet"))
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T11.AC1 | The fix pass added a claim about `pack` that the code contradicts (review-2.md:6, attempt-2.md:153, src/superclaude/cli/dev_archive/core.py:242). Only reviewer-flagged sentences were repaired (review-1.md:6-10), and other sentences on the page also say more or less than the code does (attempt-2.md:26, attempt-2.md:59, attempt-2.md:61, attempt-2.md:138, attempt-2.md:140, attempt-2.md:158, attempt-2.md:164, attempt-2.md:169). | Rebuild the page from attempt 2 and replace nine lines with the wording below, which I checked against the code. |
| T11.AC2 | Not missed: review-2.md:3 marks it met. | Restore the index entry unchanged (attempt-2.md:178-182). |
| T11.AC3 | Not missed: review-2.md:4 marks it met. | Restore the test file unchanged (attempt-2.md:192-238). |

differs-by: I checked the whole page against the code, not only the flagged sentence, and I fix the wording of every changed line here, so the executor writes no behaviour sentence from memory.

steps:
1. Create docs/developer-guide/dev-archive.md from attempt-2.md:19-169, removing the leading "+" of each line. Apply steps 2 to 10. Change nothing else and add no other sentence.

2. Replace attempt-2.md:26 (the "A real run" bullet). A real pack also deletes leftover temporary parts that no list names (core.py:754-756).
```
- A real run (`pack --write`, `clean --write`) needs the list file of its dry run and that file's sha256. It packs an item or deletes a log file only when the list names it, and checks each one again first.
```

3. Replace attempt-2.md:59. A skipped or too-young item with no row in the list is counted in neither group (core.py:761-767).
```
- `--write` needs `--list` and `--list-sha256`, and the same folder and `--age-days` as the dry run. An item is packed only when it has a row in the list, its content still has the digest the row records, and no skip rule stops it now. An item that would be packed now but has no row is reported as `not on the list`. A listed item whose content changed, or that is now skipped or too young, is reported as `changed since the dry run`. Neither is touched.
```

4. Replace attempt-2.md:61. A rerun also stages the part and index that an earlier run wrote (core.py:707-714).
```
- `--stage` stages exactly the paths the run removed and wrote, never a whole folder. When a rerun removes the originals of an item that an earlier run packed, that item's part and index are staged too. `--no-stage-under <folder>` leaves the paths under that folder unstaged and prints them.
```

5. Replace attempt-2.md:138 (the keep-list row of the `pack` skip table). Any mention counts, not only a read, and a fixed entry that names a parent folder does keep the items under it (core.py:227-247).
```
| `on the keep list (<file:line>)` | A file under `tests/`, `scripts/` or `src/superclaude/hooks/`, or `.pre-commit-config.yaml`, names the item or a path inside it (such a name of only a parent folder keeps nothing); or a fixed entry in the code (`EXTRA_KEEP` in `core.py`) names the item, a folder that holds it or a path inside it. The place is printed |
```

6. Replace attempt-2.md:140. The same reasons also appear when the part is missing or damaged (core.py:500-522).
```
| `already indexed with other content`, `in a part without an index row` | The archive folder already holds an index row or members for this path, and they do not match the item as it is now (other content, or a part that is missing or damaged). Nothing is overwritten |
```

7. Replace attempt-2.md:153 (the keep-list row of the `clean` table; this is the blocking finding F2.1). Say nothing about `pack` here (core.py:230-238, clean.py:480-484).
```
| `on the keep list (<file:line>)` | A file under `tests/`, `scripts/` or `src/superclaude/hooks/`, or `.pre-commit-config.yaml`, names the file or a folder that holds it, or a fixed entry in the code (`EXTRA_KEEP` in `core.py`) does. A name of only `.dev` or of a folder directly under it, such as `.dev/issues`, found in those files does not count; a fixed entry always counts |
```

8. Replace attempt-2.md:158. For a file that lies less deep, the bare name is searched in the file's own folder (clean.py:399-402).
```
| `a record names it (<place>)` | Another tracked file, a file on the shared branch or a member of an archive holds the file's full path or a shorter ending of it with two or more parts (`r1/out.log`); or a tracked file in the file's own `.dev/<area>/<entry>/` folder (for a file that lies less deep, in its own folder) holds its bare file name |
```

9. Replace attempt-2.md:164 (the `--not-a-record` paragraph). Records include archive members and the shared branch, not only tracked text, and the option does not affect the frozen-record rule or the keep list (clean.py:270-275, 350-359, 405-430).
```
The last rule keeps a file when a record names it in one of the ways its row above lists. Some records name a file without needing it: a report of the dry run itself, for example. `--not-a-record <path>` tells `clean` that the last rule ignores a hit in that file, or in a file or archive member under that folder. It changes nothing for the frozen-record rule or the keep list. The last rule also always ignores hits in `CLEANUP-SUMMARY.md` and `CLEANUP-SUMMARY-<number>.md` files. The output gives the count of ignored hits beside the count of counted hits, and `--hits-out` writes every hit of both kinds.
```

10. Replace attempt-2.md:169. A change that is staged but not committed can be packed (core.py:439-459), so "every packed file is still in the history" is not true.
```
- Packing with `--remove-originals`, or deleting, makes a checkout smaller (packing without it adds the archives and keeps the originals). It does not shrink the stored history of the repository: what was already committed stays there, and the archives are added to it.
```

11. Add the index entry from attempt-2.md:178-182 to docs/developer-guide/documentation-index.md, right after the entry for dev-archive-format.md. Create tests/dev_archive/test_docs.py from attempt-2.md:192-238.

12. Run `uv run pytest tests/dev_archive/test_docs.py tests/docs -q -p no:cacheprovider`. Not checked by me: I ran no code and checked the changed sentences by reading the source only. Sending this advice with SendMessage was blocked by the launch-level guard, so it is delivered only as this final message.
