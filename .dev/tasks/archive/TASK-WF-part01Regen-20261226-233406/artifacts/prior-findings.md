```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.71
citations_total: 123
citations_revalidated: 120
citations_dropped: 3
citations_inferred: 8
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Review of the rebuilt plan for issue 1442 part 01 (pre-execution, Tier 2)

## In plain words

Background: This is the review of the rebuilt plan for part 01 of issue 1442: a command that packs old `.dev` data (plans, task records and reports) into weekly `.zip` files, a first packing run on this repository, and a clean-up pass that deletes log spam after writing a summary of each deleted file. The first plan failed its review with 12 blocking findings and was rebuilt once from its source text plus those findings. Two independent reviewers read the rebuilt plan against its source text, two advocates debated their cards, and a separate fault-finding pass looked for gaps neither reviewer raised. The plan and the source text are `.dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md` and `source.md` beside it.
What each answer does: No answer needed. The verdict is FAIL with 7 blocking findings. A rebuilt plan is not rebuilt a second time: the blocking findings are repaired on a copy of the plan, the repaired plan is placed as a new package and reviewed again, for at most two more rounds, before anyone is asked to approve it.
Risks: Nothing was run, so every finding rests on reading the plan, the source text and the code they name. No file was packed or deleted. Two of the blocking findings are about losing data if the plan were followed as written (N2, N3), and one (N1) would let the first packing run remove folders that tests and scripts still read; a repaired plan that misses one of them must not be executed.

## Inferred requirements (Pass 2)

The source text labels its criteria `P01-01` to `P01-15` and the earlier findings `M1` to `M21`, which the review's fixed id pattern (`R-`, `REQ-`, `SPEC-`, `T-`) does not read, so no requirement was parsed by label and all 59 rows below are inferred, each quoted word for word from the cited line.

| Id | Quote | Citation | Match |
|---|---|---|---|
| INF-001 | "Q3 archive period: Weekly. Still check the size, because one large week could pass GitHub's 100 MB limit." | source.md:20 | none by the string rule |
| INF-002 | "`superclaude dev-archive` with `plan` (the default, a dry run), `pack`, `list`, `read`, `search` and `restore`." | source.md:46 | Task 3 (0.909) |
| INF-003 | "One `.zip` per ISO week, split into numbered parts before a part passes 100 MB. A per-week index beside each archive." | source.md:46 | Task 1 (0.714) |
| INF-004 | "Nothing is written or removed without `--write`; originals are removed only with `--write --remove-originals`, and only after every member was read back with the same size and sha256." | source.md:46 | Task 1 (0.833) |
| INF-005 | "Items a test or hook still reads are skipped and reported. The archives must pass the ignore rules and the large-file hook." | source.md:46 | Task 1 (0.615) |
| INF-006 | "A dry run with counts and sizes per folder and per week goes to the coordinator first. The real run needs the go that follows it." | source.md:50 | Task 5 (0.643) |
| INF-007 | "First target: `.dev/tasks/done`. Further folders (`.dev/tasks/archive`, `.dev/archive`, old `.dev/reflect` records) only as the go names them." | source.md:50 | none by the string rule |
| INF-008 | "The seven existing `.tgz` files stay as they are: converting them to `.zip` would make them about 60% larger, which works against "minimize disk space"." | source.md:50 | none by the string rule |
| INF-009 | "An inventory lists candidate classes with counts and sizes. Starting classes: (a) raw event and transcript streams, `*.jsonl` of 1 MB or more; (b) raw run logs, `*.log`." | source.md:54 | none by the string rule |
| INF-010 | "Another class is added only when the inventory shows it and the coordinator approves it by name." | source.md:54 | none by the string rule |
| INF-011 | "Never touched, whatever the class: anything under `.dev/tasks/`; a frozen study (a folder that holds `freeze.json`, `frozen.sha256` or a `frozen/` folder, and every file such a record names); a file whose path a committed record names; a file a test or hook reads; an untracked or ignored file; `.dev/decide/shadow/`." | source.md:55 | Task 7 (0.808) |
| INF-012 | "For each class, the reference search is shown: the search commands, and every hit, saved as a file. A file with a hit is kept and listed with the record that names it." | source.md:56 | Task 9 (0.714) |
| INF-013 | "Before any delete, a summary is written and read back: per removed file its path, size, sha256, line count, what it was, and the commit that still holds it (so `git show <commit>:<path>` brings it back)." | source.md:57 | Task 1 (0.842) |
| INF-014 | "A dry run with counts and sizes per class goes to the coordinator. No real delete happens before the go for that class." | source.md:58 | none by the string rule |
| INF-015 | "Creating a repository, adding a submodule, changing the "always staged" rule, the worktree tests, and the migration of other projects: all part 02." | source.md:62 | none by the string rule |
| INF-016 | "P01-01: `superclaude dev-archive plan <folder>`, `pack <folder>` without `--write` and `restore <item>` without `--write` change nothing on disk (a test compares a tree hash before and after each)." | source.md:66 | Task 3 (0.938) |
| INF-017 | "P01-02: `pack --write --remove-originals` removes an original only after its member was read back with matching size and sha256; a test that damages the archive between write and read-back shows nothing removed and an error that names the member." | source.md:67 | Task 1 (0.909) |
| INF-018 | "P01-03: one archive per ISO week; a part never passes 100 MB (a test with a low limit shows the split and the index naming the part); a second run into the same week never overwrites the first run's archive or index rows." | source.md:68 | Task 1 (0.913) |
| INF-019 | "P01-04: `list`, `read` and `search` work on one member without unpacking the archive to disk; a test reads one member from a small and a large archive and fails when the large read takes more than ten times as long." | source.md:69 | Task 3 (0.947) |
| INF-020 | "P01-05: `restore <item> --write` brings the item back to its old path with matching sha256 and refuses when the path exists. Lookups also find packages listed in the existing `INDEX.tsv` inside the existing `.tgz` files." | source.md:70 | Task 1 (0.619) |
| INF-021 | "P01-06: an item's age is the date of the commit that first added it at its path, never a file time (a test sets file times that disagree)." | source.md:71 | Task 1 (1.000) |
| INF-022 | "P01-07: an item that holds an untracked or ignored file, or a secret-scan hit, is skipped with the reason and nothing in it is packed or removed. Paths a test or hook requires are skipped, each listed with the file and line that requires it." | source.md:72 | Task 1 (0.900) |
| INF-023 | "P01-08: `git check-ignore -q <archive folder>/<week>.zip` exits 1 (not ignored) while a `.zip` elsewhere stays ignored; in a throwaway repository the large-file hook accepts a staged archive in the archive folder and refuses an equally large staged file elsewhere, and the test fails when the exclusion is removed." | source.md:73 | Task 4 (0.889) |
| INF-024 | "P01-09: the dry run of the first packing run is saved with counts and sizes per folder and week for packing ages 7, 14 and 30 days, and sent to the coordinator; the real run has a recorded go that names the folders and the age." | source.md:74 | Task 5 (0.826) |
| INF-025 | "P01-10: after the real run, the tracked file count and the bytes on disk are lower than before, both recorded with their commands, the file count taken after staging; `uv run pytest tests/test_precommit_evidence_exclusions.py -v` still passes." | source.md:75 | Task 6 (0.864) |
| INF-026 | "P01-11: the clean-up inventory names each class with its file pattern, count and size, and shows the reference search (commands and hits) for each class." | source.md:76 | Task 9 (1.000) |
| INF-027 | "P01-12: no file under `.dev/tasks/`, no frozen study file, no file a committed record names, no file a test or hook reads and no untracked file is deleted (a test builds one of each in a fixture and shows each kept, with the reason)." | source.md:77 | Task 7 (0.947) |
| INF-028 | "P01-13: the summary of a removed file exists and was read back before the file is deleted (a test makes the summary write fail and shows nothing deleted), and it names the commit that still holds the file." | source.md:78 | Task 8 (0.895) |
| INF-029 | "P01-14: the clean-up changes nothing without `--write`; its dry run with counts and sizes per class is sent to the coordinator, and each real delete has a recorded go that names the class." | source.md:79 | Task 9 (0.833) |
| INF-030 | "P01-15: a usage page documents every command, which ones need `--write`, how to find and restore a packed item, and how to get back a deleted file from history." | source.md:80 | Task 11 (0.944) |
| INF-031 | "A second run into the same week must not overwrite the first (earlier finding M1)." | source.md:84 | none by the string rule |
| INF-032 | "Untracked files and secret-scan hits inside an item stop that item from being packed (M3)." | source.md:85 | none by the string rule |
| INF-033 | "`restore` writes nothing without `--write` (M10)." | source.md:86 | Task 3 (0.800) |
| INF-034 | "The ignore check is tested by exit code, and the large-file hook is tested on a staged file in a throwaway repository, because the hook does not check unstaged files (M4, M6)." | source.md:87 | none by the string rule |
| INF-035 | "Archives are never written under an `artifacts/` or `retries/` folder, and each index stays under 1,000 lines, because the Evidence guard (`src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`) limits generated files there." | source.md:88 | Task 1 (0.750) |
| INF-036 | "A governed worker's push is refused when it changes ignore rules (`src/superclaude/hooks/scripts/launch-level-pre-push.sh`), so the coordinator pushes the `.gitignore` change." | source.md:89 | none by the string rule |
| INF-037 | "No task creates a repository or adds a submodule." | source.md:93 | Task 2 (0.600) |
| INF-038 | "No task packs or deletes a tracked `.dev` file before its dry run reached the coordinator and the go for that exact step is recorded with the answering person's words, the date and the question." | source.md:93 | Task 1 (0.600) |
| INF-039 | "`.dev/tasks/` stays always staged." | source.md:93 | Task 1 (0.600) |
| INF-040 | "M1 (data loss): a frozen study is the whole folder that directly holds `freeze.json`, `frozen.sha256` or a `frozen/` folder, with everything below it, so a file beside a `frozen/` folder is kept. A file that a frozen record names (by path, by a path ending of two or more parts, or by bare file name, also from another folder) is kept too. A test builds the layout "a file beside a `frozen/` folder" (the real case is `.dev/eval-workspaces/shadow-model-combos`)." | source.md:101 | Task 7 (0.771) |
| INF-041 | "M2 (data loss): the reference search also reads the records inside the new `.zip` archives and inside the seven `.tgz` files, so a file that a packed record names is kept, whether or not the packing is committed yet." | source.md:102 | Task 7 (0.652) |
| INF-042 | "M3: the plan's own lists (dry-run files, lists of candidates) and the rows of `CLEANUP-SUMMARY.md` never count as records that name a file. Hits found only in them are reported apart and keep nothing." | source.md:103 | Task 7 (0.727) |
| INF-043 | "M4 (data loss): a dry run saves the exact list it showed (each item or file with its sha256), and the go names the sha256 of that list. A real packing run and a real clean-up run act only on entries of that list that are unchanged and still pass every rule. A test makes a file eligible after the dry run and shows it untouched by the real run." | source.md:104 | Task 2 (0.600) |
| INF-044 | "M5 (exposure): after a real run only the exact paths the run removed or wrote are staged. No folder is staged as a whole. A test puts an untracked file beside a removed one and shows it still untracked afterwards." | source.md:105 | Task 2 (0.800) |
| INF-045 | "M6 (data loss): no source folder can lead to `.dev/tasks/to-do` or `.dev/tasks/done-archive` being packed or removed. A source folder that is one of them, lies inside one of them or contains one of them (such as `.dev/tasks` or `.dev`) is refused, with a test for the parent folders." | source.md:106 | Task 1 (0.810) |
| INF-046 | "M7: the clean-up shows an untracked or ignored file that matches a class as kept, with its own reason, so the test of criterion P01-12 can pass." | source.md:107 | Task 7 (0.867) |
| INF-047 | "M8: every check of the form "nothing else changed" compares with a state recorded at the start of that task, never with a clean checkout." | source.md:108 | none by the string rule |
| INF-048 | "M9: the secret check has a defined result for a file that already holds a redaction marker, for which the scanner returns no count (`src/superclaude/cli/evidence/secrets.py:235`): the run does not crash, and a file with a secret is still skipped or kept." | source.md:109 | Task 1 (0.625) |
| INF-049 | "M10: an answer of "do not pack" is a recorded answer that completes the packing step with the originals left alone, and the clean-up goes on after it." | source.md:110 | Task 6 (0.615) |
| INF-050 | "M11: `superclaude dev-archive` with no subcommand is the dry run `plan`; the plan says which folder and age a bare run uses, and a test covers it." | source.md:111 | Task 7 (0.733) |
| INF-051 | "M12: every hit of the reference search is saved in a file, with no cap, and the plan says where that full file goes, because raw listings are not placed in a plan's `artifacts/` folder." | source.md:112 | none by the string rule |
| INF-052 | "M13: the check that a summary row holds no secret must test the summary writer directly, because a file with a secret hit is kept and gets no row." | source.md:116 | Task 1 (0.600) |
| INF-053 | "M14: an interrupted packing run: the index row is written and read back before an original is removed, and a rerun does not pack an item twice." | source.md:117 | Task 1 (0.933) |
| INF-054 | "M15: the packing dry run also gives counts for old review records under `.dev/reflect`." | source.md:118 | Task 5 (0.727) |
| INF-055 | "M16: a package too large for one archive part has a defined handling and a test." | source.md:119 | none by the string rule |
| INF-056 | "M17: the keep list also covers paths that tests build from pieces, not only literal paths." | source.md:120 | Task 1 (0.900) |
| INF-057 | "M18: the recovery commit in a summary row is the last commit that changed the file and must already be in shared history; a branch tip that a rebase or squash can drop is not used." | source.md:121 | none by the string rule |
| INF-058 | "M19: checks that ask for three samples or for lower counts must hold when fewer than three items qualify or nothing qualifies." | source.md:122 | Task 6 (0.692) |
| INF-059 | "M20: the archive index: one row per item, a sha256 per row, a clear rule for a rerun, and the ISO year in the week name (1 to 3 January 2027 belong to 2026-W53)." | source.md:123 | Task 1 (0.737) |

Summary: parsed 0 of 0 (coverage_pct undefined for the parsed set); union 44 of 59 (coverage_pct_union 0.7458); unmapped_requirements_union: INF-001, INF-007, INF-008, INF-009, INF-010, INF-014, INF-015, INF-031, INF-032, INF-034, INF-036, INF-047, INF-051, INF-055, INF-057; S_dev_density 0.2542; coverage_degraded: parsed-sparse, which is why two reviewers were used.

The fifteen unmatched rows are unmatched by the string rule only (a row counts as matched when 60% of its words appear in one task). Reading the plan: INF-047 (checks compare with a recorded start state) is met only in part, which is finding N6. These rows have a place in the plan: INF-001 (weekly parts, none over 100 MB) at plan line 165; INF-007 (further folders only as a go names them) at plan lines 151 and 163; INF-008 (the seven `.tgz` files stay) at plan line 167; INF-014 (no real run before the go) at plan lines 21 and 22; INF-015 (nothing of part 02) at plan line 19; INF-031 (a second run into one week does not overwrite the first) at plan line 63; INF-032 (untracked files and secret hits stop an item) at plan lines 51 and 66; INF-055 (an item larger than one part) at plan line 62; INF-057 (the recovery commit is the last commit that changed the file and is already in shared history) at plan lines 209 and 181. The orchestrator did not trace INF-009, INF-010, INF-034, INF-036 and INF-051 line by line; reviewer 2 states that it checked all 59 rows against the plan and it reported no gap for them [INFERRED].

## Deviations and findings (merged review)

Grading rule used for every finding: a finding is blocking when correcting the plan text would change a named task step, acceptance check or outcome that a later step rests on (Decision), when a required behaviour or deliverable is absent in substance (Missing), or when following the text could lose or expose data (Safety). A real weakness that nothing named rests on is Medium. A fault of form only is a Note. A reviewer's label (CRITICAL, MAJOR, MINOR) is information, not the grade.

### Verdict

FAIL. There are 15 findings: 7 blocking, 6 Medium and 2 Notes.

### What was checked

One reviewer (Variant 1) read the whole plan against the spec and the 21 problems from the first plan review that the spec says must be fixed. That reviewer also read the commit size check (`src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`), the commit hook settings and the secret redaction function (which blanks out keys and tokens), the tests that build `.dev` paths from pieces, and where the files that mark frozen studies (studies whose files must not change) sit under `.dev`.

The other reviewer (Variant 2) read the complete plan and spec, all 15 acceptance criteria, all 20 required revision findings, the 59 rows of the coverage table (which maps spec requirements to the plan), and every requirement under Scope, Lessons and Hard limits. The two cards give different counts for the fixes the spec requires (21 and 20), and this merge did not check which is right.

Two advocates then debated the two cards, and a separate fault-finding pass looked for gaps that neither reviewer had raised. Nothing was run. This reviews the proposed steps and checks, not a working program.

In the entries below, "plan" means `TASK-WF-part01Regen-20261226-225414.md` and "spec" means `source.md` beside it.

### Findings

#### Blocking

**N1. Blocking (Decision): the keep list misses folders that tests and scripts read.** The keep list (the paths that must not be packed or deleted) collects only strings that start with `.dev/`, and its extra list is filled only after a removal has already broken a test (plan line 53; spec lines 72 and 120). Paths built from pieces, such as the 13 review folders in `tests/review/test_review_manifest.py:176-177`, are therefore on the list the owner approves and are packed first; the test comparison (plan line 169) notices only afterwards, and the repair then runs into N2. Folders scanned by wildcard (a name pattern that matches many folders), as in `scripts/reflect_verdict_replay.py:92`, are not kept either, and no test fails for them: the script and its test go on with fewer records. The acceptance lines (plan line 68) test neither case. A repair must make the keep list cover paths built from pieces and folders scanned by wildcard before anything is removed.
<!-- Source: Variant 1 F1 + INV-001 -> Target N1, Change #4, Disposition: merged-from-multiple, Decision basis: U-001 and INV-001 -->

**N2. Blocking (Safety): a restored file is still staged as deleted.** Both real runs stage the deletions (mark them for the next commit), then run the tests and put a needed file back on disk; no step cancels its staged deletion (plan lines 155 and 250). In the clean-up the commit would still remove the file while the checks pass (plan line 263), and adding the file again is not a reliable repair there, because `*.log` files are ignored outside `.dev/tasks` (`.gitignore:86`); the repair must cancel the staged deletion. In packing, the plan's two staging rules disagree on a restored item (plan line 23 stages exact paths only, plan line 32 stages all of `.dev/tasks`), and a restored item then fails the check that packed items are gone from the working tree (plan line 165).
<!-- Source: Variant 1 F2 + Variant 2 finding 3 + INV-003 -> Target N2, Change #2, Disposition: merged-from-multiple, Decision basis: C-002 and INV-003 -->

**N3. Blocking (Safety): a log that a packed frozen record names by file name can be deleted.** A bare file name (a name with no folder path) is searched in frozen records that are tracked files on disk and in the candidate's own folder. A frozen record inside a `.zip` part or a `.tgz` file (both compressed archives) is searched for full paths and path endings only, and archive members that are not text are skipped (plan lines 183-187; spec lines 101-102). The archive tests cover full paths only (plan lines 194-195). No frozen record sits in the four folders to be packed today, but the contents of the `.tgz` files are unknown.
<!-- Source: Variant 1 F6 + Variant 2 finding 1 -> Target N3, Change #2, Disposition: merged-from-multiple, Decision basis: C-001 -->

**N4. Blocking (Decision): the weekly index ignores the byte limit of the commit check.** The index (a `.tsv` table with one row for each packed item) is limited by lines only, to fewer than 1,000 (plan line 47). The commit check also refuses a generated `.tsv` file over 200,000 bytes (`src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:18` and `:193-194`). At about 220 bytes a row, that limit is reached at about 900 rows. An index can therefore pass the line rule (plan line 125) and still be refused after the originals are removed.
<!-- Source: Variant 1 F4 + Variant 2 finding 2 -> Target N4, Change #2, Disposition: merged-from-multiple, Decision basis: C-003 -->

**N5. Blocking (Decision): a stopped run can pack the same items twice.** A part (one archive file) gets its final name before its index rows are appended (plan line 47), and a rerun recognises a packed item only by its index row (plan line 49). A stop between the two leaves a part with no rows, and the next run packs the same items again, which the spec forbids (spec line 117). The rerun test starts from an item that is already indexed (plan line 64), so it misses this case.
<!-- Source: Variant 2 finding 4 -> Target N5, Change #3, Disposition: added-from-variant-2, Decision basis: C-004 -->

**N6. Blocking (Decision): the "nothing newly added" checks have no usable starting state.** The packing task's check that no file is newly added names no recorded starting state (plan line 168), although the spec requires one (spec line 108). The clean-up task's check names one (plan line 261), and plan line 24 tells each task to record one. That record is only a sha256 (a fingerprint of the content) and a line count of the git status output (git's list of changed files). Both change in a run that deletes and stages, and neither shows which files are new.
<!-- Source: Variant 1 F5 -> Target N6, Change #5, Disposition: kept-from-base, Decision basis: U-002 -->

**N7. Blocking (Decision): the lower-count check fails for a very small run.** When at least one item was packed, the check requires a lower tracked file count and fewer bytes on disk (plan line 166). A run that packs one item with one small file removes one file and adds a part and an index, so the check cannot pass. The spec requires such checks to hold when fewer than three items qualify (spec line 122).
<!-- Source: Variant 2 finding 5 -> Target N7, Change #6, Disposition: added-from-variant-2, Decision basis: U-004 -->

#### Medium

None of the findings under this heading fails the review.

**N8. Medium: a run stopped while removing originals cannot be finished as promised.** The rerun rule promises to finish an interrupted run (plan line 49), but the half-removed item is skipped as changed (plan line 51), restore refuses it (plan line 99), and no step says to bring the files back from version control. The list of paths to stage is written after a real run (plan line 81), and no rule covers a run that stopped before that point. The fault-finding pass also noted that a fresh list may omit an item that is indexed but not yet removed (plan line 77), so its removal cannot finish. The files are tracked and can be brought back from version control, and nothing is lost or packed twice.
<!-- Source: Variant 1 F3 + INV-004 + INV-005 -> Target N8, Change #3, Disposition: regraded, Decision basis: C-004 -->

**N9. Medium: a restarted run can overwrite the "tests before" record.** The record is written before any packing or delete (plan lines 155 and 250), and no rule covers a run that is stopped and started again. Followed as written, the record is taken again after files are already gone, and the before and after comparison loses its starting point.
<!-- Source: Variant 1 F7 -> Target N9, Change #7, Disposition: kept-from-base, Decision basis: U-003 -->

**N10. Medium: no check looks for the file and line in the keep report.** The plan requires a kept item to be reported with the file and line that requires it (plan line 53; spec line 72). No test or acceptance line asserts that file and line (plan lines 66-68), so an implementation that leaves them out passes.
<!-- Source: Variant 1 F8 + Variant 2 finding 6 -> Target N10, Change #7, Disposition: regraded, Decision basis: X-001 -->

**N11. Medium: one wide folder name can keep everything below it.** This comes from the fault-finding pass, not from a reviewer. The clean-up keeps a file when a folder that holds it is on the keep list (plan lines 181 and 53). Read literally, one string that names a wide folder such as `.dev/issues` keeps every file below it, so the clean-up deletes nothing there, and the acceptance lines accept that outcome (plan line 259).
<!-- Source: INV-002 -> Target N11, Change #8, Disposition: added-from-probe, Decision basis: INV-002 -->

**N12. Medium: the clean-up summary may escape any size check.** This comes from the debate, not from a reviewer. `CLEANUP-SUMMARY.md` is limited by lines only (plan line 209). The commit check measures its size only when over half of its lines look like raw output (`src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:134-135`), which depends on a row layout the plan does not fix.
<!-- Source: A-002 -> Target N12, Change #8, Disposition: added-from-probe, Decision basis: A-002 (raised in the debate, not by the fault-finding pass) -->

**N13. Medium: records added on the shared branch during the wait are not searched.** This comes from the fault-finding pass, not from a reviewer. The reference search reads only this branch's working tree (the files checked out now), and the shared branch is used only to check commit ancestry (plan lines 187 and 181). A test or record added there while the owner's go is awaited can name a file this branch removes, and the merge stays clean.
<!-- Source: INV-006 -> Target N13, Change #8, Disposition: added-from-probe, Decision basis: INV-006 -->

#### Notes

**N14. Note: two measuring gaps.** This comes from the fault-finding pass, not from a reviewer. The size measure `du -sb .dev` (total bytes on disk) includes the ignored spool folder (the scratch folder git does not track), which grows with lists and test output, so it understates the saving (plan lines 136 and 157). Archives nested inside `.dev` folders are binary files, which the working tree search skips (plan line 187).
<!-- Source: INV-007 + INV-008 -> Target N14, Change #8, Disposition: added-from-probe, Decision basis: INV-007 and INV-008 -->

**N15. Note: the coverage table omits the archive format rule.** The review's coverage table has no row for the fixed deflate format (the zip compression method) and standard-library rule of spec line 24. Plan line 29 carries the rule, so only the coverage record is affected.
<!-- Source: Variant 2 finding 7 -> Target N15, Change #6, Disposition: added-from-variant-2, Decision basis: U-005 -->

### Dropped

Rejected by both advocates:

- A-001, the assumption that a restored file may be in a path the worker may not stage, so the repair would fail. Such a path never had its deletion staged (plan lines 23 and 209), so it is not a finding. The different problem with ignored paths (INV-003) is kept inside N2.

Notes that the first reviewer (Variant 1) considered and dropped, because none changes an outcome:

- Missing shared branch.
- Oversized part.
- Missing list file.
- Symlink order (the order in which links to other files are handled).
- Wording about the artifacts folder.
- Keep list shipping with the package.

### Not checked

- Nothing was run.
- No commit dates were read.
- The seven old `.tgz` archives were not opened.
- The secret scan of the 13 folders was not done.

### Origin of each finding

| Finding | Came from |
|---|---|
| N1 | reviewer-1:F1 + U-001 + INV-001 |
| N2 | reviewer-1:F2 + reviewer-2:F3 + INV-003 |
| N3 | reviewer-1:F6 + reviewer-2:F1 |
| N4 | reviewer-1:F4 + reviewer-2:F2 |
| N5 | reviewer-2:F4 |
| N6 | reviewer-1:F5 |
| N7 | reviewer-2:F5 |
| N8 | reviewer-1:F3 + INV-004 + INV-005 |
| N9 | reviewer-1:F7 |
| N10 | reviewer-1:F8 + reviewer-2:F6 |
| N11 | INV-002 |
| N12 | A-002 |
| N13 | INV-006 |
| N14 | INV-007 + INV-008 |
| N15 | reviewer-2:F7 |

Here `reviewer-1` is the analyzer card and `reviewer-2` the qa card (`reviewer-cards/`), `INV-` ids are the fault-finding pass (`adversarial/adversarial/invariant-probe.md`), and `A-` and `U-` ids are points of the comparison of the two cards (`adversarial/adversarial/diff-analysis.md`). N11, N13 and N14 come from the fault-finding pass alone and N12 from the debate alone; they have no reviewer behind them.

### Findings block


```findings-v2
{"id": "N1", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "lens": "reflect-pre", "claim": "The keep list collects only strings that start with .dev/, and its extra list is filled only after a removal broke a test, so paths built from pieces (13 review folders, tests/review/test_review_manifest.py:176-177) are packed first. Folders scanned by wildcard (scripts/reflect_verdict_replay.py:92) are not kept; no test fails.", "refs": ["P01-07"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 53, "line_end": 53}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 68, "line_end": 68}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 169, "line_end": 169}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/source.md", "line_start": 72, "line_end": 72}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/source.md", "line_start": 120, "line_end": 120}]}
{"id": "N2", "severity": "CRITICAL", "blocking": true, "category": "data-loss", "lens": "reflect-pre", "claim": "Both real runs stage the deletions, then run the tests and put a needed file back on disk; no step cancels its staged deletion. In the clean-up the commit still removes the file while the checks pass (*.log is ignored outside .dev/tasks, .gitignore:86). In packing, the two staging rules disagree on a restored item.", "refs": ["P01-10"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 155, "line_end": 155}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 250, "line_end": 250}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 263, "line_end": 263}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 23, "line_end": 23}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 32, "line_end": 32}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 165, "line_end": 165}]}
{"id": "N3", "severity": "CRITICAL", "blocking": true, "category": "data-loss", "lens": "reflect-pre", "claim": "A bare file name is searched in frozen records on disk and in the candidate's own folder. A frozen record inside a .zip part or a .tgz file is searched for full paths and path endings only, and members that are not text are skipped, so a log it names by file name can be deleted. The archive tests cover full paths only.", "refs": ["P01-12"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 183, "line_end": 187}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 194, "line_end": 195}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/source.md", "line_start": 101, "line_end": 102}]}
{"id": "N4", "severity": "MAJOR", "blocking": true, "category": "contradiction", "lens": "reflect-pre", "claim": "The per-week index is limited by lines only (fewer than 1,000), but the commit check also refuses a generated .tsv over 200,000 bytes (src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:18 and :193). An index can pass the line rule and still be refused, after the originals are removed.", "refs": ["P01-03"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 47, "line_end": 47}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 125, "line_end": 125}]}
{"id": "N5", "severity": "MAJOR", "blocking": true, "category": "contradiction", "lens": "reflect-pre", "claim": "A part gets its final name before its index rows are appended, and a rerun recognises a packed item only by its index row. A stop between the two leaves a part with no rows, and the next run packs the same items again, which the spec forbids. The rerun test starts from an item that is already indexed.", "refs": ["P01-03"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 47, "line_end": 47}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 49, "line_end": 49}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 64, "line_end": 64}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/source.md", "line_start": 117, "line_end": 117}]}
{"id": "N6", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "lens": "reflect-pre", "claim": "The packing task's check that no file is newly added names no recorded starting state, as the spec requires. The clean-up task's check names one, but the baseline rule records only a sha256 and a line count of the status output: both change in a run that deletes and stages, and neither shows which files are new.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 168, "line_end": 168}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 261, "line_end": 261}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 24, "line_end": 24}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/source.md", "line_start": 108, "line_end": 108}]}
{"id": "N7", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "lens": "reflect-pre", "claim": "When at least one item was packed, the check requires a lower tracked file count and fewer bytes on disk. A run that packs one item with one small file removes one file and adds a part and an index, so the check cannot pass; the spec requires such checks to hold when fewer than three items qualify.", "refs": ["P01-10"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 166, "line_end": 166}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/source.md", "line_start": 122, "line_end": 122}]}
{"id": "N8", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "A run stopped while removing originals cannot be finished as the rerun rule promises: the half-removed item is skipped as changed and restore refuses it, and no step says to bring the files back from version control. The list of paths to stage is written after a real run, and no rule covers a run that stopped before that point.", "refs": ["P01-03"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 49, "line_end": 49}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 51, "line_end": 51}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 99, "line_end": 99}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 81, "line_end": 81}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 77, "line_end": 77}]}
{"id": "N9", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "The tests-before record is written before any packing or delete, and no rule covers a run that is stopped and started again: followed as written, the record is taken again after files are already gone, and the comparison loses its starting point.", "refs": ["P01-10"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 155, "line_end": 155}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 250, "line_end": 250}]}
{"id": "N10", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "lens": "reflect-pre", "claim": "The plan requires a kept item to be reported with the file and line that requires it, but no test or acceptance line asserts the file and line, so an implementation without it passes.", "refs": ["P01-07"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 53, "line_end": 53}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 66, "line_end": 68}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/source.md", "line_start": 72, "line_end": 72}]}
{"id": "N11", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "The clean-up keeps a file when a folder that holds it is on the keep list. Read literally, one string that names a wide folder such as .dev/issues keeps every file below it, so the clean-up deletes nothing there, and the acceptance lines accept that outcome.", "refs": ["P01-12"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 181, "line_end": 181}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 53, "line_end": 53}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 259, "line_end": 259}]}
{"id": "N12", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "CLEANUP-SUMMARY.md is limited by lines only. The commit check measures it only when over half of its lines look like raw output (src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:134-135), which depends on a row layout the plan does not fix.", "refs": ["P01-13"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 209, "line_end": 209}]}
{"id": "N13", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "The reference search reads this branch's working tree only; the shared branch is used only to check commit ancestry. A test or record added there while the go is awaited can name a file this branch removes, and the merge stays clean.", "refs": ["P01-12"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 187, "line_end": 187}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 181, "line_end": 181}]}
{"id": "N14", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Two measuring gaps: du -sb .dev includes the ignored spool folder, which grows with lists and test output, so it understates the saving; and archives nested inside .dev folders are binary files the working-tree search skips.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 136, "line_end": 136}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 157, "line_end": 157}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 187, "line_end": 187}]}
{"id": "N15", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "The review's coverage table has no row for the fixed deflate format and standard-library rule of spec line 24; plan line 29 carries the rule, so only the coverage record is affected.", "refs": [], "citations": [{"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/source.md", "line_start": 24, "line_end": 24}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md", "line_start": 29, "line_end": 29}]}
```

## Evidence check

An independent validator re-read 123 citations: the 59 quotes of the inferred-requirement table, the 45 citations the findings block held at that time, 7 code citations and 12 plan lines named in the prose. All 59 quotes appear word for word on their cited lines. No finding fell. Three citations did not support the sentence they were attached to, and those sentences were removed or rewritten before this report was published:

- N1: "their test then skips" (`tests/cli/reflect/test_verdict_replay_script.py:184-190`). The test skips only when no review record at all is left; with fewer records it passes over fewer runs. The sentence was removed. The validator also showed that the test comparison of plan line 169 does catch the 13 folders a test builds from pieces, after they were packed. N1 now says so: those folders are packed first and noticed afterwards, and for folders scanned by wildcard no test fails. The repair named in N1 was changed to match (cover both kinds of path before anything is removed).
- N3: "a bare file name is searched only in frozen records" (plan lines 183 to 187). Plan line 187 also searches it in the tracked files of the candidate's own folder. The sentence was corrected; the gap for frozen records inside archives holds.
- The placement of INF-007 at plan line 136 under the inferred-requirement table. That line only runs the dry run; the restriction is at plan lines 151 and 163. The paragraph was corrected, and plan line 181 was added for the second half of INF-057.

The validator narrowed four more findings, and their text was rewritten to what the cited lines say:

- N2: the clean-up half holds as written. For packing, a restored item under `.dev/tasks` could be staged again by the always-staged rule of plan line 32, which disagrees with the exact-staging rule of plan line 23, and a restored item fails the check of plan line 165 that packed items are gone from the working tree. N2 now says this; its citations in the findings block changed from plan lines 155, 169, 250, 263 to 155, 250, 263, 23, 32, 165.
- N8: plan line 81 says the list of paths to stage is written "after a real run", not only after a complete one. N8 now says no rule covers a run that stopped before that point.
- N9: plan lines 155 and 250 do not say a restarted run writes the record again; they have no restart rule. N9 now says so.
- N11: the literal reading is possible but not the only one. Plan line 53 also says a string that names only a parent folder of an item keeps nothing. Whether one wide folder name keeps everything below it depends on whether the clean-up treats the file or its holding folder as the item. N11 stays Medium and a repair should settle that reading.

Supported as written: N4, N5, N6, N7, N10, N12, N13, N14 and N15. The validator confirmed by reading `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` lines 18, 62 and 193 to 194 (a generated `.tsv` over 200,000 bytes is refused) and lines 134 to 135, `.gitignore` line 86, `tests/review/test_review_manifest.py` lines 176 to 177 and `scripts/reflect_verdict_replay.py` line 92.

Not checked by the validator: it ran no commands, and it did not check the grades, the origin table, the match scores in the table or reviewer 2's statement that it checked all 59 rows. The five corrected claims were not sent to a second validation; each correction narrows a sentence to what the validator itself reported.

## Inferred-claim audit

- `citations_inferred: 8`
- Inferred-fraction: `8 / 123` = 0.07

Eight findings contain a statement that no cited line can prove, because nothing is built or run: N2 (how git treats an ignored path when a file is added again), N3 (no frozen record sits in the four folders to be packed today), N4 (about 220 bytes a row, about 900 rows), N7 (the worked example of one small item), N8 (what stays unstaged after a stopped run), N9 (the record is taken a second time), N13 (the merge stays clean) and N14 (the spool folder grows with test output). They are counted in the totals and not subtracted.

## Recommendations

### Recommendation R-001: Repair the 7 blocking findings on a copy of the plan

- **File:** .dev/tasks/to-do/TASK-WF-part01Regen-20261226-225414/TASK-WF-part01Regen-20261226-225414.md (repaired on a copy and placed as a new package; this one is archived, never edited)
- **Change:** One edit per finding N1 to N7, each limited to the task steps and acceptance lines the finding names.
- **Verifier:** A review of the repaired plan reports none of N1 to N7; `remediate.py route` prints `none` or `medium`.
- **Linked deviation(s):** N1, N2, N3, N4, N5, N6, N7
- **Priority:** P0

### Recommendation R-002: Make the test safety net able to see what packing removes

- **File:** the repaired plan (keep list of Task 1, real-run tasks 6 and 10)
- **Change:** Make the keep list cover, before anything is removed, the paths a test or script builds from pieces and the folders it scans by wildcard; when a file is put back, cancel its staged deletion and say which staging rule applies to a restored item.
- **Verifier:** The repaired plan's acceptance lines include a test with a path built from pieces, a test with a wildcard scan, and a check that a restored file is no longer staged as deleted.
- **Linked deviation(s):** N1, N2
- **Priority:** P0

### Recommendation R-003: Repair the Medium findings in the one Medium pass

- **File:** the repaired plan
- **Change:** After no blocking finding is open, one pass for N8 to N13 (a run stopped during removal, the tests-before record on a resumed run, a test of the file-and-line report, the folder-wide keep rule, the size of the clean-up summary, records added on the shared branch during the wait).
- **Verifier:** The final review does not report them again.
- **Linked deviation(s):** N8, N9, N10, N11, N12, N13
- **Priority:** P1
