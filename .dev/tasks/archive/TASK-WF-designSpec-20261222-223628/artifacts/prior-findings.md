# Medium findings of the review of TASK-WF-designSpec-20261222-223220's predecessor (machine-readable copy for the Medium pass)

These twelve Medium findings come from the reflect report `/home/coder/workspaces/worktrees/IronClaude/issue-1456/.dev/reflect/pre-designSpec-20261222220233/REPORT.md` (R-03 to R-14) and are listed here with an anchor copied exactly from the plan under repair. No finding in this file is blocking; the two blocking findings (R-01, R-02) were repaired in the first fix cycle and the re-review `rereview-1/REPORT.md` found both resolved.

### R-03 Medium: Task 1 `plan:35-40`

`reopen_guard` keeps its output "byte for byte", but the golden test covers only the reopened and not-reopened cases; the code has a third path: a failed timeline read or a malformed line calls `issue_out escalated why=issue_lookup_failed already_there`. A wrapper that maps the new lookup-failed status to anything else passes every listed check. Repair: add a golden case for the lookup-failed path (printed line, exit code, recorded `gh` argv).
Evidence: `plan:35`, `plan:38`, `plan:40`; `settle.sh:424-428`. Sources: V1 row 2, probe INV-015

### R-04 Medium: Task 6 `plan:119`; Task 12 `plan:217`

Task 6 creates `scripts/precedent_lookup.py` and `templates/precedent.md` in the issue skill; their Files-table rows arrive only in Task 12, so `test_every_named_path_exists_and_every_file_is_named` (`test_issue_protocol.py:154-164`, `on_disk - named == []`) is red from Task 6 to Task 12. Task 2 avoids the same problem for the closeout skill. Repair: add the two Files-table rows in Task 6 and keep the Wave 1c line in Task 12.
Evidence: `plan:49`, `plan:119`, `plan:217`; `tests/skills/test_issue_protocol.py:154-164`. Sources: V1 row 3, probe INV-016

### R-05 Medium: Task 9 `plan:172`; Task 11 `plan:200`, `plan:204`, `plan:205`

The text-safety bullet that names `<D>/issue-body.md` and `<D>/issue-summary.md` sits in Task 9, which writes only `precedent.md` and `precedent.json`; those two files are written by `render` and `append` in Task 11, whose bullets check the body only and have no summary-text or unsafe-path clause for the `append` block. Repair: move the two names to Task 11's bullets and add a clause that the `append` block holds no summary text and no unsafe path.
Evidence: `plan:168`, `plan:172`, `plan:200`, `plan:204`, `plan:205`; `source:274`. Sources: V1 row 4, probe INV-017

### R-06 Medium: Task 14 `plan:250`, `plan:254`

The existence check asserts that each named test function exists in four files, but the plan does not say the names are the section 5 names (`source:188-197`), so the table can be filled with any existing names and pass. Repair: state that the table carries the section 5 names and have the test compare them with that list.
Evidence: `plan:250`, `plan:254`; `source:188-197`, `source:269`. Sources: V1 row 5, probe INV-018

### R-07 Medium: Task 2 `plan:49`; Task 6 `plan:119`

`deleted` is taken from `changeType` `DELETED` (section 10 M4) but the plan gives it no safe-path rule and no cap of 100 (the rule at `source:103` covers `files` and `tests` only), and Task 6's validator pattern list has no `deleted`. Medium and not Safety: the paths are the pull request's own, built with `jq` and under the 48 KiB cap. Repair: apply the safe-path rule and the cap to `deleted` in Task 2 and give it a validator pattern in Task 6.
Evidence: `plan:49`, `plan:119`; `source:103`, `source:105`, `source:283`. Sources: V1 row 6, probe INV-019

### R-08 Medium: Task 2 `plan:49`; Tasks 1 to 5

Task 2 says it raises the file-count pin "so no test is red between tasks"; the plugin mirror test (`test_closeout_command.py:159-175`) compares the whole closeout skill folder with the plugin copy and is red from Task 1 (it edits `settle.sh`) until Task 5 runs `make build-plugin`. The Error-table test may also be red from Task 2 to Task 4 (unverified: the probe did not read the test). Repair: say the claim is about the file-inventory test only and that the mirror test is green again after Task 5.
Evidence: `plan:35`, `plan:49`, `plan:104`; `tests/commands/test_closeout_command.py:159-175`. Sources: V3 row 2, advocate 3 round 2, probe INV-008, INV-020

### R-09 Medium: Task 11 `plan:205`; Task 13 `plan:233`, `plan:236`

The third Task 11 bullet ends "and claim starts from the matching precedent's files and tests through that block"; claim is wired only in Task 13, so the bullet cannot be observed when Task 11 is checked. Repair: reword to "the appended block holds the matching precedent's surviving files and tests" and leave the claim wiring to Task 13's bullet.
Evidence: `plan:205`, `plan:233`, `plan:236`. Sources: V3 row 3, probe INV-021

### R-10 Medium: Task 2 `plan:49`; Task 4 `plan:87`, `plan:90`

The command form in Task 2 and in `source:63` shows `--verdict <F> --dir <D>` without brackets, while Task 4 tells the closeout session to pass no verdict file for Form M. The copied argument loop (`settle.sh:905-918`) leaves `OPT_VERDICT` and `OPT_DIR` empty and never requires them, so the call works, but the documented form is unclear and Task 2 has no Form M-only fixture. Repair: bracket `[--verdict <F>] [--dir <D>]` in Task 2 and Task 4, and add a Form M-only fixture to Task 2.
Evidence: `plan:49`, `plan:56`, `plan:87`, `plan:90`; `settle.sh:905-918`; `source:63`, `source:72`. Sources: probe INV-002 (resolved at merge)

### R-11 Medium: Task 2 `plan:49`; Task 3 `plan:69`, `plan:76`

`read_failed` lists the reads of the pull request, the issue, the files list and the permission lookup but not the comment-page reads that Form M (`scan_marker`) and Task 3's repeat scan make; the plan names no token for them, so repeat safety can fail open and the Task 3 token list is not closed. Repair: add the comment-page reads to `read_failed` (status `failed`) and to its fixtures.
Evidence: `plan:49`, `plan:69`, `plan:76`. Sources: probe INV-003

### R-12 Medium: Task 2 `plan:49`

`mode` is taken "from the issue type" with no read named and no `unknown` default (`source:101`: `bug` for type Bug, else `feature`, `unknown` if unread); `settle.sh` has no issue-type read (grep of `issueType` finds none), so a wrong `feature` default could later let `flags` skip the chooser. Repair: name the read (or extend `read_issue`) and the `unknown` fallback, with a fixture.
Evidence: `plan:49`, `plan:200`; `source:101`. Sources: probe INV-004

### R-13 Medium: Task 8 `plan:152`

The `like <M>` limit names the end of the text, a comma or a full stop; a trailing newline in `description.md`, a closing bracket, a semicolon or a question mark is not covered, while the real acceptance pair adds "like 926" to a frozen description. Repair: say that surrounding whitespace is stripped and add fixtures for a trailing newline and the end-of-phrase marks.
Evidence: `plan:152`, `plan:250`; `source:134`, `source:294`. Sources: probe INV-005

### R-14 Medium: Task 2 `plan:52-61`; Tasks 11 and 12 `plan:204`, `plan:205`, `plan:224`

No Task 2 bullet fixtures `changedFiles` above the number of listed files giving `files_truncated` true; Tasks 11 and 12 test the `(partial)` label only from a ready precedent. A writer that always writes false would present a cut-short list as complete (`source:144`). Repair: add a writer-side fixture in Task 2.
Evidence: `plan:52-61`, `plan:204`, `plan:205`, `plan:224`; `settle.sh:811`, `settle.sh:820`; `source:144`. Sources: probe INV-007

## Findings block

```findings-v1
{"id": "R-03", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "for a reopened issue and an unreopened one and compares the printed line, exit code and recorded `gh` argv with the pre-change golden values", "refs": ["R-03"], "claim": "`reopen_guard` keeps its output \"byte for byte\", but the golden test covers only the reopened and not-reopened cases; the code has a third path: a failed timeline read or a malformed line calls `issue_out escalated why=issue_lookup_failed already_there`"}
{"id": "R-04", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "Create `tests/skills/test_issue_precedent.py` loading the script by path as `tests/skills/test_issue_criteria.py:47` does.", "refs": ["R-04"], "claim": "Task 6 creates `scripts/precedent_lookup.py` and `templates/precedent.md` in the issue skill; their Files-table rows arrive only in Task 12, so `test_every_named_path_exists_and_every_file_is_named` (`test_issue_protocol.py:154-164`, `on_disk - named == []`) is red from Task 6 to Task 12"}
{"id": "R-05", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "never reaches `precedent.md`, `<D>/issue-body.md`, `<D>/issue-summary.md` or stdout", "refs": ["R-05"], "claim": "The text-safety bullet that names `<D>/issue-body.md` and `<D>/issue-summary.md` sits in Task 9, which writes only `precedent.md` and `precedent.json`; those two files are written by `render` and `append` in Task 11, whose bullets check the body only and have no summary-text or unsafe-path"}
{"id": "R-06", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "a table of the design's requirement ids R1 to R19 (`./source.md` section 5) and the test function names that pin them", "refs": ["R-06"], "claim": "The existence check asserts that each named test function exists in four files, but the plan does not say the names are the section 5 names (`source:188-197`), so the table can be filled with any existing names and pass"}
{"id": "R-07", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "`deleted` is the list of paths whose per-file `changeType` in that same `--json files` read is `DELETED`", "refs": ["R-07"], "claim": "`deleted` is taken from `changeType` `DELETED` (section 10 M4) but the plan gives it no safe-path rule and no cap of 100 (the rule at `source:103` covers `files` and `tests` only), and Task 6's validator pattern list has no `deleted`"}
{"id": "R-08", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "so no test is red between tasks", "refs": ["R-08"], "claim": "Task 2 says it raises the file-count pin \"so no test is red between tasks\"; the plugin mirror test (`test_closeout_command.py:159-175`) compares the whole closeout skill folder with the plugin copy and is red from Task 1 (it edits `settle.sh`) until Task 5 runs `make build-plugin`"}
{"id": "R-09", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "and claim starts from the matching precedent's files and tests through that block", "refs": ["R-09"], "claim": "The third Task 11 bullet ends \"and claim starts from the matching precedent's files and tests through that block\"; claim is wired only in Task 13, so the bullet cannot be observed when Task 11 is checked"}
{"id": "R-10", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "`settle.sh precedent <PR> --issue <N> --verdict <F> --dir <D> --match <M>", "refs": ["R-10"], "claim": "The command form in Task 2 and in `source:63` shows `--verdict <F> --dir <D>` without brackets, while Task 4 tells the closeout session to pass no verdict file for Form M"}
{"id": "R-11", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "any read of the pull request, the issue, the files list or the permission lookup that fails gives `read_failed`", "refs": ["R-11"], "claim": "`read_failed` lists the reads of the pull request, the issue, the files list and the permission lookup but not the comment-page reads that Form M (`scan_marker`) and Task 3's repeat scan make; the plan names no token for them, so repeat safety can fail open and the Task 3 token list is not"}
{"id": "R-12", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "`mode` from the issue type", "refs": ["R-12"], "claim": "`mode` is taken \"from the issue type\" with no read named and no `unknown` default (`source:101`: `bug` for type Bug, else `feature`, `unknown` if unread); `settle.sh` has no issue-type read (grep of `issueType` finds none), so a wrong `feature` default could later let `flags` skip the choo"}
{"id": "R-13", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "a bare integer after `like` counts only when `like <M>` ends the phrase", "refs": ["R-13"], "claim": "The `like <M>` limit names the end of the text, a comma or a full stop; a trailing newline in `description.md`, a closing bracket, a semicolon or a question mark is not covered, while the real acceptance pair adds \"like 926\" to a frozen description"}
{"id": "R-14", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "at most 100 safe paths from the files read with `files_truncated`", "refs": ["R-14"], "claim": "No Task 2 bullet fixtures `changedFiles` above the number of listed files giving `files_truncated` true; Tasks 11 and 12 test the `(partial)` label only from a ready precedent"}
```
