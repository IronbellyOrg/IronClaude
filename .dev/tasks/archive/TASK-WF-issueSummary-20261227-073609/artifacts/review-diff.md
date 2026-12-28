6c6
< slug: TASK-WF-issueSummary-20261227-072942
---
> slug: TASK-WF-issueSummary-20261227-073609
62,64c62,63
< - `collect`: the only producer of saved review inputs. It runs `git` itself, holds the output in memory, masks it, and only then writes each file, atomically, inside a `.dev/evidence/` folder: the diff (also the comparison diff), the numbered copies with their `manifest.tsv` lines in today's format, and the name search. A failed `git` call writes nothing and exits non-zero.
< - `files --list <file> --root <dir>`: scan working tree files for local and snapshot reviews; never writes to them.
< - `outputs --dir <output-dir>`: re-reads the reviewed sources named in the report to get the values in memory, replaces every exact value in the output files, and scans those files once more.
---
> - `collect`: the only producer of saved review inputs. It runs `git` itself, holds the output in memory, masks it, and only then writes each file, atomically, inside a `.dev/evidence/` folder: the diff (also the comparison diff), the numbered copies with their `manifest.tsv` lines in today's format, and the name search. Local and snapshot reviews use `collect` too: it copies and searches the working tree and never writes to it (M1). A failed `git` call writes nothing and exits non-zero.
> - `outputs --dir <output-dir>`: scans every file in the output folder, changes none and reads no source (M7); exit 0 only when every file was scanned and nothing was found (M2).
66c65
< Hits come from scanning each whole source file (new side, and old side for deleted or removed lines). The same values, and the same path and line numbers, are then used to mask diff hunks and `git grep -C` blocks, so a fragment of a private key with no header is still masked. `redact()` from `src/superclaude/cli/evidence/secrets.py` runs as an extra safeguard one line at a time, so an unclosed key header cannot blank later text. Masking keeps every line break.
---
> Hits come from scanning each whole source file (new side, and old side for deleted or removed lines). Before the name search is written, every file shown in it is scanned the same way (M4). The same values, and the same path and line numbers, are then used to mask diff hunks and `git grep -C` blocks, so a fragment of a private key with no header is still masked. A value is matched whole, by each non-blank line and in its JSON-escaped form, so indented copies are covered too (M1). Every later `collect` call scans the reviewed files again for their values, and writes nothing when one no longer has the fingerprint the first call recorded (M8). `redact()` from `src/superclaude/cli/evidence/secrets.py` runs as an extra safeguard one line at a time, so an unclosed key header cannot blank later text. Masking keeps every line break.
68c67
< Each call merges into one `--report` JSON: state, scanned files, expected files, and per hit path, line, rule id and label (added, context, removed, or file for a snapshot). Hits are kept across calls and de-duplicated. States: completed, not available, failed, incomplete (an expected file not scanned: unusual name, too large, unreadable, outside the root, symbolic link). When the library is missing or fails, `collect` still writes its files, with only the per-line `redact()`, and records the state. Errors name the file and exception class only. Exit codes for the states differ from click's usage error code.
---
> Each call merges into one `--report` JSON: state, scanned files, expected files, and per hit path, line, rule id and label (added, context, removed, or file for a snapshot). Hits are kept across calls and de-duplicated. States: completed, not available, failed, incomplete (an expected file not scanned: unusual name, too large, unreadable, outside the root, symbolic link). When the library is missing or a scan fails, `collect` puts a placeholder for each line of every file it could not scan (in copies, diff and search), keeps the hits already found and records the state; if it cannot do that, it writes nothing (M3). Errors name the file and exception class only. Exit codes for the states differ from click's usage error code.
75a75,79
> - Replacing or deleting a reviewed file between two calls makes the later call write nothing and save no value (M8).
> - A planted value in an unchanged file shown by the name search is masked (M4).
> - A value found before the scanner raises is saved nowhere, and an unscanned file shows only placeholders (M3).
> - `outputs` changes no file and exits non-zero on a planted value, a scanner failure and a file it cannot scan (M2).
> - Each line, the JSON-escaped form and an indented copy of a multiline value are masked (M1).
93c97,98
< - Local and snapshot modes run `files`, with the diff for labels in local mode. Pull requests pass the diff labels too.
---
> - In every mode the lead reads files and checks cited lines only in the numbered copies, without `codegraph_node`. The reviewer brief passes `manifest_path` and `checkout_is_reviewed: no` and says the same, also for local and snapshot reviews (M1).
> - Every later text search by the lead, answers to reviewer questions included, runs through `collect`: no `git grep`, `git show` or content Grep on the checkout. The Wave 1 impact call is skipped, because it reads the checkout (M5).
95c100
< - Before the report is final or posted, run `outputs` over the output folder, including `inputs/` metadata and every inline comment file.
---
> - Before the report is final or posted, run `outputs` over the output folder, including `inputs/` metadata and every inline comment file. Unless it exits 0, post nothing and set the run `partial` (M2).
103c108
< - Tests read the skill text and check: the collection order, that `collect` makes later copies, that scan hits skip the excerpt match, that `outputs` runs before posting, the four header forms and their status rules, and that review continues without the scanner.
---
> - Tests read the skill text and check: the collection order, that `collect` makes later copies, that scan hits skip the excerpt match, that `outputs` runs before posting, that searches go through `collect` (M5), that nothing is posted unless it exits 0 (M2), that every mode reads only copies (M1), the four header forms and their status rules, and that review continues without the scanner.
105c110
< - An end-to-end test runs `collect`, writes a report quoting a planted value, runs `outputs`, and finds the value in no file of the output or evidence folder.
---
> - An end-to-end test runs `collect`, interrupted and not, and finds no planted value in the evidence folder; a report made to quote one makes `outputs` exit non-zero (M7).
107a113
> - Before landing, `/sc:auggie-review --snapshot tests/commands/test_auggie_review_secret_scan.py --no-post-pr --no-remediation-offer`, then the same on a temporary file inside the worktree holding one fake secret made at run time, run from this worktree's project copies (`make sync-dev`, no install, its environment first on `PATH`). `./artifacts/t4-live.md` records that the project copies were the ones loaded (a run on the `~/.claude` copies does not count), a Secret scan line in both, one hit with the right line in the second, no Augment or Kingfisher program launch and no planted value in either report (M6).
114c120
< Create `docs/developer-guide/auggie-review-secret-scan.md`: the Task 2 results; what issue 1793's live runs showed and did not show for database injection, browser injection and layering violations (read PR 1872's text and the issue 1793 comment of 2026-12-26), with a recommendation and no tool chosen; the three commit-hook choices (keep detect-secrets, replace it, run both), each one's effect on `.secrets.baseline` entries, a recommendation, and the owner's choice as recorded or "not yet decided". Send the three choices and the recommendation to the owner through the coordinator and record when it was sent. State the known limits: without the scanner the input copies are saved as today; in local and snapshot reviews the model reads the working tree unmasked, and its chat text is held back by instruction only; values the scanner misses are not masked; the `.github/workflows/test.yml` jobs install only the `dev` extra, so real-library tests are skipped there; the custom secret hook runs on YAML files only. Add the scan and the optional install to the `/sc:auggie-review` section of `docs/user-guide/commands.md` and one entry to `CHANGELOG.md`.
---
> Create `docs/developer-guide/auggie-review-secret-scan.md`: the Task 2 results; what issue 1793's live runs showed and did not show for database injection, browser injection and layering violations (read PR 1872's text and the issue 1793 comment of 2026-12-26), with a recommendation and no tool chosen; the three commit-hook choices (keep detect-secrets, replace it, run both), each one's effect on `.secrets.baseline` entries, a recommendation, and the owner's choice as recorded or "not yet decided". Send the three choices and the recommendation to the owner through the coordinator and record when it was sent. State the known limits: without the scanner the input copies are saved as today; that the lead and reviewer read only the copies rests on instruction, not tool permissions; code search and `codegraph_search` results are not masked (M1); values the scanner misses are not masked; the `.github/workflows/test.yml` jobs install only the `dev` extra, so real-library tests are skipped there; the custom secret hook runs on YAML files only. Add the scan and the optional install to the `/sc:auggie-review` section of `docs/user-guide/commands.md` and one entry to `CHANGELOG.md`.
122,125d127
< 
< ## After merge
< 
< - Task 4: a live snapshot review reports a real scan status with safe locations; why after merge: the installed skill and command come from the merged branch, and installing needs the owner's word; runs: coordinator; check: `/sc:auggie-review --snapshot tests/commands/test_auggie_review_secret_scan.py --no-post-pr --no-remediation-offer`, then the same on a temporary file holding one fake secret made at run time; expected: a Secret scan line in both, one hit with the right line in the second, no Augment or Kingfisher program launch, no planted value in either report.
