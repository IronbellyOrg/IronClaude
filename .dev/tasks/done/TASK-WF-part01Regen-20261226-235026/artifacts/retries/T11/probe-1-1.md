9a22ec1e2e4378e5c7aaf54e6a26827c58c8b633

## family plan-output
defect form: a sentence of the page about what plan or pack prints that the printing code does not do
command: grep -n -E 'prints|never changes anything' docs/developer-guide/dev-archive.md
before:
  14:| (none) | The bare command is `plan` with its defaults | never changes anything |
  15:| `plan` | Shows what a pack of a folder would do | never changes anything |
  31:An item is one folder directly inside the folder you name. `plan` prints each item with its status (`pack`, `packed`, `young` or `skip`), the reason for a `young` or `skip`, and the weekly part it would go to. `--list-out` writes the exact list a real run needs.
  43:- `--stage` stages exactly the paths the run removed and wrote, never a whole folder. `--no-stage-under <folder>` leaves the paths under that folder unstaged and prints them.
  72:Without `--write`, `clean` prints, per class, the files it would delete and the files it keeps, each kept file with its reason. `clean --write` needs one named `--class`, `--list` and `--list-sha256`, and the same `--min-age-days`, `--shared-ref` and `--not-a-record` values as the dry run.
coupled sites: the plan section; the subcommand table
after:
  14:| (none) | The bare command is `plan` with its defaults | never changes anything |
  31:An item is one folder directly inside the folder you name. `plan` prints each item with its status (`pack`, `packed`, `young` or `skip`), its week, the reason for a `young` or `skip`, and, for an item that is already packed, the part that holds it. Below the items it prints, per week, how many parts a pack would write. A loose file in the folder is printed as `left` with the reason `not a folder`. `--list-out` writes the exact list a real run needs.
  43:- `--stage` stages exactly the paths the run removed and wrote, never a whole folder. `--no-stage-under <folder>` leaves the paths under that folder unstaged and prints them.
  72:Without `--write`, `clean` prints, per class, the files it would delete and the files it keeps, each kept file with its reason. `clean --write` needs one named `--class`, `--list` and `--list-sha256`, and the same `--min-age-days`, `--shared-ref` and `--not-a-record` values as the dry run.

## family record-rule
defect form: a sentence of the page that describes the reference rule of clean more narrowly than the code applies it
command: grep -n -E 'record names it|names its path|holds the file' docs/developer-guide/dev-archive.md
before:
  134:| `a frozen record names it (<record>)` | A `freeze.json`, a `frozen.sha256` or a file under a `frozen` folder holds the file's path or bare name |
  140:| `a record names it (<place>)` | Another tracked file, a file on the shared branch or a member of an archive holds the file's path |
  146:The last rule keeps a file when any tracked text names its path. Some files name it without needing it: a report of the dry run itself, for example. `--not-a-record <path>` tells `clean` that a hit in a file under that path is ignored and keeps nothing. Hits in `CLEANUP-SUMMARY.md` files are always ignored. The output gives the count of ignored hits beside the count of counted hits, and `--hits-out` writes every hit of both kinds.
coupled sites: the keep-rule table; the --not-a-record section
after:
  134:| `a frozen record names it (<record>)` | A `freeze.json`, a `frozen.sha256` or a file under a `frozen` folder holds the file's path or bare name |
  140:| `a record names it (<place>)` | Another tracked file, a file on the shared branch or a member of an archive holds the file's full path or a shorter ending of it with two or more parts (`r1/out.log`); or a tracked file in the file's own `.dev/<area>/<entry>/` folder holds its bare file name |

## family keep-list
defect form: a sentence of the page about the keep list that leaves out the strings clean does not use
command: grep -n -E 'keep list' docs/developer-guide/dev-archive.md
before:
  120:| `on the keep list (<file:line>)` | A test, script or hook reads this path; the place is named |
  135:| `on the keep list (<file:line>)` | A test, script or hook reads the file or a folder that holds it |
coupled sites: the keep-rule table of clean; the skip table of pack, where every string counts
after:
  120:| `on the keep list (<file:line>)` | A test, script or hook reads this path; the place is named |
  135:| `on the keep list (<file:line>)` | A test, script or hook names the file or a folder that holds it. A string that names only `.dev` or a folder directly under it, such as `.dev/issues`, keeps nothing here (it does keep an item in `pack`); the fixed entries in the code (`EXTRA_KEEP` in `core.py`) always count |

## family summary-overflow
defect form: a recovery step of the page that names only the first summary file
command: grep -n -E 'CLEANUP-SUMMARY' docs/developer-guide/dev-archive.md
before:
  76:Before a file is deleted, a row is appended to `CLEANUP-SUMMARY.md` in the file's own folder: path, class, bytes, sha256, line count, the last commit that changed the file, and a short mechanical summary of the content. The file is deleted only after that row was read back. A summary file stays under 1,000 lines and at or under 200,000 bytes; further rows go to `CLEANUP-SUMMARY-2.md`, and so on.
  91:A deleted file stays in the history of the repository. Its row in `CLEANUP-SUMMARY.md` gives the commit:
  94:grep 'out.log' .dev/runs/r1/CLEANUP-SUMMARY.md       # the row: path, class, bytes, sha256, lines, commit, summary
  146:The last rule keeps a file when any tracked text names its path. Some files name it without needing it: a report of the dry run itself, for example. `--not-a-record <path>` tells `clean` that a hit in a file under that path is ignored and keeps nothing. Hits in `CLEANUP-SUMMARY.md` files are always ignored. The output gives the count of ignored hits beside the count of counted hits, and `--hits-out` writes every hit of both kinds.
coupled sites: the section on getting a deleted file back; the clean section
after:
  76:Before a file is deleted, a row is appended to `CLEANUP-SUMMARY.md` in the file's own folder: path, class, bytes, sha256, line count, the last commit that changed the file, and a short mechanical summary of the content. The file is deleted only after that row was read back. A summary file stays under 1,000 lines and at or under 200,000 bytes; further rows go to `CLEANUP-SUMMARY-2.md`, and so on.
  91:A deleted file stays in the history of the repository. Its row in a summary file of its folder (`CLEANUP-SUMMARY.md`, or `CLEANUP-SUMMARY-2.md` and later files once the first is full) gives the commit:
  94:grep 'out.log' .dev/runs/r1/CLEANUP-SUMMARY*.md      # the row: path, class, bytes, sha256, lines, commit, summary
  146:The last rule keeps a file when any tracked text names it, by its path, by an ending of its path or, inside its own entry folder, by its bare name. Some files name it without needing it: a report of the dry run itself, for example. `--not-a-record <path>` tells `clean` that a hit in a file under that path is ignored and keeps nothing. Hits in `CLEANUP-SUMMARY.md` files are always ignored. The output gives the count of ignored hits beside the count of counted hits, and `--hits-out` writes every hit of both kinds.

## family pack-size
defect form: a sentence of the page about the size of a checkout that does not hold for every way of running the command
command: grep -n -E 'smaller|shrink|bigger' docs/developer-guide/dev-archive.md
before:
  151:- Packing or deleting makes a checkout smaller. It does not shrink the stored history of the repository: every packed or deleted file is still in the history, and the archives are added to it.
coupled sites: the two limits; the pack section
after:
  151:- Packing with `--remove-originals`, or deleting, makes a checkout smaller (packing without it adds the archives and keeps the originals). It does not shrink the stored history of the repository: every packed or deleted file is still in the history, and the archives are added to it.
