argv: git diff --no-renames --patch-with-stat 9a22ec1e2e4378e5c7aaf54e6a26827c58c8b633 126159b7abf2e8745a37cdce24fa1ce71dfaaffe -- ':(literal)docs/developer-guide/dev-archive.md' ':(literal)docs/developer-guide/documentation-index.md' ':(literal)tests/dev_archive/test_docs.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=231 of=231 truncated=no
raw: .dev/evidence/TASK-WF-part01Regen-20261226-235026/attempt-2-20261227T023456Z-0cd2a8bb.log sha256=0cd2a8bbceb5dcb6c2fd8533c59bf62d8e9e5c2c845796f4259e8846fc7f0876 bytes=14900 lines=231 redactions=0
@@ raw 1-231 sha256=0cd2a8bbceb5dcb6c2fd8533c59bf62d8e9e5c2c845796f4259e8846fc7f0876
 docs/developer-guide/dev-archive.md         | 151 ++++++++++++++++++++++++++++
 docs/developer-guide/documentation-index.md |   5 +
 tests/dev_archive/test_docs.py              |  47 +++++++++
 3 files changed, 203 insertions(+)

diff --git a/docs/developer-guide/dev-archive.md b/docs/developer-guide/dev-archive.md
new file mode 100644
index 0000000000..55404b3b44
--- /dev/null
+++ b/docs/developer-guide/dev-archive.md
@@ -0,0 +1,151 @@
+# Using `superclaude dev-archive`
+
+`superclaude dev-archive` packs old folders under `.dev/` into weekly `.zip` archives, reads them back, and deletes old log files after writing a summary of each (issue 1442, part 01). The archive format and why it is `.zip` are in [Archive Format for Packed `.dev` Data](dev-archive-format.md).
+
+Two rules hold for every subcommand:
+
+- Nothing is written or removed without `--write`. The only exceptions are the files you name yourself with `plan --list-out`, `clean --list-out` and `clean --hits-out`.
+- A real run (`pack --write`, `clean --write`) needs the list file of its dry run and that file's sha256. The real run does only what the list names, and checks everything again first.
+
+## The subcommands
+
+| Subcommand | What it does | Needs `--write` to change anything |
+|---|---|---|
+| (none) | The bare command is `plan` with its defaults | never changes anything |
+| `plan` | Shows what a pack of a folder would do | changes nothing except the `--list-out` file |
+| `pack` | Packs the old items of a folder into weekly parts | yes |
+| `list` | Prints the member names of an archive | read-only |
+| `read` | Writes one member of an archive to standard output | read-only |
+| `search` | Searches the text of archive members | read-only |
+| `restore` | Shows the files of a packed item; puts them back | yes |
+| `clean` | Shows which log files would be deleted; deletes them | yes |
+
+### `superclaude dev-archive plan`
+
+```bash
+superclaude dev-archive                      # the same as: plan .dev/tasks/done --age-days 30
+superclaude dev-archive plan .dev/reflect --age-days 14 --list-out .dev/evidence/dev-archive/pack-reflect.list
+sha256sum .dev/evidence/dev-archive/pack-reflect.list
+```
+
+An item is one folder directly inside the folder you name. `plan` prints each item with its status (`pack`, `packed`, `young` or `skip`), its week, the reason for a `young` or `skip`, and, for an item that is already packed, the part that holds it. Below the items it prints, per week, how many parts a pack would write. A loose file in the folder is printed as `left` with the reason `not a folder`. `--list-out` writes the exact list a real run needs.
+
+### `superclaude dev-archive pack`
+
+```bash
+superclaude dev-archive pack .dev/reflect --age-days 14 --write --remove-originals --stage \
+  --list .dev/evidence/dev-archive/pack-reflect.list --list-sha256 <sha256 of the list file>
+```
+
+- Without `--write`, `pack` only shows the plan.
+- `--write` needs `--list` and `--list-sha256`, and the same folder and `--age-days` as the dry run. Only an item that has a row in the list, whose content still has the digest the row records, and that no skip rule skips now, is packed. Any other item is left alone and counted as `not on the list` or `changed since the dry run`.
+- `--remove-originals` adds the removal of each packed item from the working tree. An item is removed only after its part was written, read back with the same sha256 for every file, and recorded in the index. Without it the originals stay.
+- `--stage` stages exactly the paths the run removed and wrote, never a whole folder. `--no-stage-under <folder>` leaves the paths under that folder unstaged and prints them.
+
+### `superclaude dev-archive list`, `superclaude dev-archive read` and `superclaude dev-archive search`
+
+```bash
+superclaude dev-archive list 2026-W23.zip
+superclaude dev-archive read 2026-W23.zip .dev/tasks/done/TASK-X/progress.md
+superclaude dev-archive search 'verdict=compliant' 2026-W23.zip
+```
+
+An archive is named by its path or by its file name in `.dev/tasks/done-archive/`. All three read the archive in memory and write nothing to disk. `search` takes a regular expression; with no archive named it searches every archive.
+
+### `superclaude dev-archive restore`
+
+```bash
+superclaude dev-archive restore TASK-X            # shows the files and the archive that holds them
+superclaude dev-archive restore TASK-X --write    # puts them back
+```
+
+The item is named by its full path (`.dev/tasks/done/TASK-X`) or by its bare name. `restore --write` refuses when any of the files already exists, and never writes over a file.
+
+### `superclaude dev-archive clean`
+
+```bash
+superclaude dev-archive clean --list-out .dev/evidence/dev-archive/clean.list --hits-out .dev/evidence/dev-archive/clean-hits.tsv
+superclaude dev-archive clean --class run-logs --write --stage \
+  --list .dev/evidence/dev-archive/clean.list --list-sha256 <sha256 of the list file>
+```
+
+Without `--write`, `clean` prints, per class, the files it would delete and the files it keeps, each kept file with its reason. `clean --write` needs one named `--class`, `--list` and `--list-sha256`, and the same `--min-age-days`, `--shared-ref` and `--not-a-record` values as the dry run.
+
+There are two classes: `run-logs` (`*.log`, any size) and `jsonl-streams` (`*.jsonl` of 1,000,000 bytes or more).
+
+Before a file is deleted, a row is appended to `CLEANUP-SUMMARY.md` in the file's own folder: path, class, bytes, sha256, line count, the last commit that changed the file, and a short mechanical summary of the content. The file is deleted only after that row was read back. A summary file stays under 1,000 lines and at or under 200,000 bytes; further rows go to `CLEANUP-SUMMARY-2.md`, and so on.
+
+## Finding a packed item and restoring it
+
+Archives are in `.dev/tasks/done-archive/`. Each week has one or more parts (`2026-W23.zip`, `2026-W23-2.zip`) and a per-week index (`2026-W23.index.tsv`) with one row per packed item: the item's path, the part, the part's sha256, the item's digest, its file count, its bytes and its age date.
+
+```bash
+grep -l 'TASK-X' .dev/tasks/done-archive/*.index.tsv .dev/tasks/done-archive/INDEX.tsv
+superclaude dev-archive restore TASK-X --write
+```
+
+The seven older archives (`2026-W44.tgz` to `2026-W50.tgz`) were written before the weekly `.zip` parts existed. Their items are listed in `.dev/tasks/done-archive/INDEX.tsv` (package name, archive). `list`, `read`, `search` and `restore` work on them too.
+
+## Getting a deleted log file back
+
+A deleted file stays in the history of the repository. Its row in a summary file of its folder (`CLEANUP-SUMMARY.md`, or `CLEANUP-SUMMARY-2.md` and later files once the first is full) gives the commit:
+
+```bash
+grep 'out.log' .dev/runs/r1/CLEANUP-SUMMARY*.md      # the row: path, class, bytes, sha256, lines, commit, summary
+git show <commit>:.dev/runs/r1/out.log > .dev/runs/r1/out.log
+sha256sum .dev/runs/r1/out.log                       # equals the sha256 of the row
+```
+
+## Size rules
+
+- A part stays under 100 MB: the items of one part hold at most 95,000,000 bytes before compression.
+- An item is never split over two parts.
+- An item larger than one part is skipped (`larger than one part`).
+- An index file stays under 1,000 lines and at or under 200,000 bytes; a further index file is started for the same week when needed.
+
+## Source folders that are refused
+
+`plan` and `pack` refuse a source folder that is a symbolic link, is not inside `.dev/`, or is not a folder. `.dev/tasks/to-do` and `.dev/tasks/done-archive` are never packed, and neither is a folder inside them or a folder that holds them.
+
+## Why `pack` skips an item
+
+| Reason text | Meaning |
+|---|---|
+| `younger than N days`, `no commit added a file at this path` | The item is not old enough by the date of the commit that added it, or has no such commit |
+| `a name holds a tab or a line break` | The name would break a row of the index |
+| `holds a file git does not track`, `holds an ignored file` | The history could not bring that file back |
+| `holds a tracked file that differs from the index` | The item has changes that are not staged |
+| `holds a symbolic link or another entry that is not a regular file or folder` | Only regular files and folders are packed |
+| `larger than one part` | See the size rules |
+| `on the keep list (<file:line>)` | A test, script or hook reads this path; the place is named |
+| `a file has a secret hit` | The secret redactor would change a file of the item |
+| `already indexed with other content`, `in a part without an index row` | An earlier run packed something under this name; nothing is overwritten |
+
+## Why `clean` keeps a file
+
+The rules are checked in this order, and the first that holds is printed:
+
+| Reason text | Meaning |
+|---|---|
+| `its name holds a tab or a line break` | The name would break a row of the list |
+| `git does not track the file (untracked or ignored)` | The history could not bring it back |
+| `under .dev/tasks/`, `under .dev/decide/shadow/` | These folders are never cleaned |
+| `inside a frozen study (<folder>)` | A folder above the file holds `freeze.json`, `frozen.sha256` or a folder named `frozen` |
+| `a frozen record names it (<record>)` | A `freeze.json`, a `frozen.sha256` or a file under a `frozen` folder holds the file's path or bare name |
+| `on the keep list (<file:line>)` | A test, script or hook names the file or a folder that holds it. A string that names only `.dev` or a folder directly under it, such as `.dev/issues`, keeps nothing here (it does keep an item in `pack`); the fixed entries in the code (`EXTRA_KEEP` in `core.py`) always count |
+| `its content differs from the blob HEAD holds` | The file has changes that are not committed |
+| `younger than N days`, `no commit added a file at this path` | Not old enough (`--min-age-days`, default 7) |
+| `its last change (<commit>) is not on <ref>` | The last commit that changed it is not yet on the shared branch (`--shared-ref`, default `origin/integration`) |
+| `has a secret hit` | The secret redactor would change the file |
+| `a record names it (<place>)` | Another tracked file, a file on the shared branch or a member of an archive holds the file's full path or a shorter ending of it with two or more parts (`r1/out.log`); or a tracked file in the file's own `.dev/<area>/<entry>/` folder holds its bare file name |
+
+A real run also leaves a file alone as `not on the list` or `changed since the dry run`.
+
+### What `--not-a-record` does
+
+The last rule keeps a file when any tracked text names it, by its path, by an ending of its path or, inside its own entry folder, by its bare name. Some files name it without needing it: a report of the dry run itself, for example. `--not-a-record <path>` tells `clean` that a hit in a file under that path is ignored and keeps nothing. Hits in `CLEANUP-SUMMARY.md` files are always ignored. The output gives the count of ignored hits beside the count of counted hits, and `--hits-out` writes every hit of both kinds.
+
+## Two limits
+
+- The Read, Glob and Grep tools do not see inside an archive. Use `superclaude dev-archive list`, `read` and `search`, or `restore` the item.
+- Packing with `--remove-originals`, or deleting, makes a checkout smaller (packing without it adds the archives and keeps the originals). It does not shrink the stored history of the repository: every packed or deleted file is still in the history, and the archives are added to it.
diff --git a/docs/developer-guide/documentation-index.md b/docs/developer-guide/documentation-index.md
index e246e83c90..669a04f4bb 100644
--- a/docs/developer-guide/documentation-index.md
+++ b/docs/developer-guide/documentation-index.md
@@ -39,6 +39,11 @@ This index provides comprehensive access to all SuperClaude Framework developmen
 **Purpose**: The measured answer to "can one file be read from a `.zip` without unpacking the rest" (yes), the format the `.dev` archive workflow will produce (`.zip`), what agent tools can and cannot do with an archive, and the commands to repeat the measurement (issue 1442)  
 **Target Audience**: Maintainers working on `.dev` storage and anyone who needs to read a packed task package
 
+### 🗃️ [Using `superclaude dev-archive`](dev-archive.md)
+
+**Purpose**: How to pack old `.dev` folders into weekly archives, find and restore a packed item, delete old log files after a summary of each was written, and get a deleted file back from history; the skip and keep rules with their reason texts, the size rules and two limits (issue 1442)  
+**Target Audience**: Maintainers who run the `.dev` archive workflow and anyone who needs a file that was packed or deleted
+
 ### 🔒 [Branch Protection](branch-protection.md)
 
 **Purpose**: The three rulesets that make `master` and `integration` pull-request-only (with one approving review, and code-owner review for the approvers lists) and protect `v*` release tags: what they do, how to apply and check them, how to break glass (a fourth, `protect-staging`, is applied when the staging branch is created)  
diff --git a/tests/dev_archive/test_docs.py b/tests/dev_archive/test_docs.py
new file mode 100644
index 0000000000..8918952fd3
--- /dev/null
+++ b/tests/dev_archive/test_docs.py
@@ -0,0 +1,47 @@
+"""The usage page names every subcommand that ``superclaude dev-archive --help`` lists."""
+
+from __future__ import annotations
+
+from pathlib import Path
+
+from click.testing import CliRunner
+
+from superclaude.cli.main import main
+
+ROOT = Path(__file__).resolve().parents[2]
+PAGE = ROOT / "docs/developer-guide/dev-archive.md"
+INDEX = ROOT / "docs/developer-guide/documentation-index.md"
+
+
+def subcommands() -> list[str]:
+    out = CliRunner().invoke(main, ["dev-archive", "--help"]).output
+    rows = out.split("Commands:\n", 1)[1].splitlines()
+    return [row.split()[0] for row in rows if row.startswith("  ")]
+
+
+def missing(page: str) -> list[str]:
+    """The subcommands that the page never names as ``superclaude dev-archive <name>``."""
+    return [n for n in subcommands() if f"`superclaude dev-archive {n}`" not in page]
+
+
+def test_the_page_documents_every_subcommand():
+    assert sorted(subcommands()) == [
+        "clean",
+        "list",
+        "pack",
+        "plan",
+        "read",
+        "restore",
+        "search",
+    ]
+    assert missing(PAGE.read_text(encoding="utf-8")) == []
+
+
+def test_a_subcommand_removed_from_the_page_is_reported():
+    page = PAGE.read_text(encoding="utf-8")
+    for name in subcommands():
+        assert missing(page.replace(f"`superclaude dev-archive {name}`", "")) == [name]
+
+
+def test_the_documentation_index_lists_the_page():
+    assert "(dev-archive.md)" in INDEX.read_text(encoding="utf-8")
