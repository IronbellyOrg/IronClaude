```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 1
confidence_calibrated: 0.81
citations_total: 37
citations_revalidated: 37
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review of a work plan before it is carried out. The plan makes the session name cleanup (`--prune` of the session launcher skill) remove nothing while a linked project folder is present, print the size of what it really deleted, and makes the session-start hook write the session id as a quoted `export` line. The review checks that the plan covers everything its source text asks for.
What each answer does: No answer needed. The plan has no blocking fault.
Risks: one reference document describes the line the hook writes, and the plan does not update it; if that is left as it is, that one sentence becomes wrong after the change.

Review depth: quick (one reviewer). All 37 citations were re-read by an independent checker (the 20-citation sampling rule was not used: every citation was checked). WARN: the source has no labelled requirement ids, which normally sends a review to the larger second tier (`coverage_degraded: parsed-sparse`); the caller's `--depth quick` overrides that rule. WARN: the blind re-grade of the review card gave 0.81, below the 0.85 at which a standard-depth review would stop at one reviewer; `--depth quick` pins this review to one reviewer all the same.

## Coverage

- Plan: `.dev/tasks/to-do/TASK-WF-plan02NameCleanu-20261225-125956/TASK-WF-plan02NameCleanu-20261225-125956.md` (4 tasks).
- Source: `.dev/tasks/to-do/TASK-WF-plan02NameCleanu-20261225-125956/source.md`.
- Labelled requirement ids found: 0. Inferred requirement rows: 25. Matched to a task by the matcher: 18. Union coverage 0.72. Parsed-only coverage: undefined (null).
- Matcher: `artifacts/containment.py` (word overlap, threshold 0.6); full numbers in `artifacts/coverage-matrix.json`.
- The 7 rows the matcher left unmapped were read against the plan by hand; each is in the plan in other words (see the list under the table). No requirement of the source is missing from the plan.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "a linked, non-hidden entry in the projects folder marks the inventory as incomplete in `transcripts` (line 416) and `copies_of` (line 451), and makes `has_conversation` (line 471) answer yes." | source.md:13 | none by the matcher (0.56); in the plan at lines 59-61 (Task 2) |
| INF-002 | "Links are not followed." | source.md:13 | Task 2 (1.00) |
| INF-003 | "The message at lines 1002-1006 names the cause and the linked folders: "Some saved conversations could not be read (an unreadable or linked project folder), so nothing was called old or gone", followed by the folder names." | source.md:14 | Task 2 (0.95) |
| INF-004 | "The words "could not be read" stay, because existing tests check them." | source.md:14 | Task 2 (0.75) |
| INF-005 | "A new field `deleted_size` in the result (`Pruned`), raised beside the deleted count (line 853)." | source.md:15 | Task 3 (0.73) |
| INF-006 | "After an apply, lines 997 and 1215 print "Deleted N agent sessions (size)" with that figure." | source.md:15 | Task 3 (0.82) |
| INF-007 | "The preview and the question before deletion keep the planned total." | source.md:15 | Task 3 (0.83) |
| INF-008 | "The word "freed" is not used" | source.md:15 | Task 3 (0.67) |
| INF-009 | "line 30 writes `export CLAUDE_SESSION_ID=<value>`, with the value quoted by `printf %q` so it stays plain text when a shell reads the file." | source.md:16 | Task 4 (0.69) |
| INF-010 | "One sentence about linked folders in the `--prune` section of `src/superclaude/skills/ccsession-tag/README.md`." | source.md:17 | Task 2 (0.71) |
| INF-011 | "With one saved name whose conversation is only in a linked folder, a preview lists no stale entry and says why." | source.md:21 | Task 1 (0.69) |
| INF-012 | "After an apply that skips one of two sessions, the printed size is that of the deleted one." | source.md:22 | Task 3 (0.71) |
| INF-013 | "A program started after reading the hook's output file sees the session id." | source.md:23 | none by the matcher (0.56); in the plan at line 39 (Task 1) |
| INF-014 | "For every folder tree in the tests, the set of files deleted after the change is the same as before or smaller." | source.md:24 | none by the matcher (0.56); in the plan at line 24 (Constraints) |
| INF-015 | "The new tests were seen failing on the unfixed code for the finding's own reason." | source.md:25 | Task 1 (0.67) |
| INF-016 | "`tests/unit/test_session_keep.py` passes, then `make lint`, then `make sync-dev && make verify-sync`." | source.md:25 | Task 4 (0.86) |
| INF-017 | "The hook tests give the hook, and the shell that reads its output file, a fixed environment of `PATH`, the temporary home and the temporary `CLAUDE_ENV_FILE` only, never the inherited one" | source.md:29 | none by the matcher (0.56); in the plan at line 22 (Constraints) |
| INF-018 | "Inventory incomplete, no stale name, the output names the link; after apply the name file and the linked conversation are unchanged" | source.md:33 | Task 2 (0.75) |
| INF-019 | "Plan first, then add the link, then apply: a planned agent session and a planned stale name are both still there" | source.md:34 | Task 1 (0.77) |
| INF-020 | "A link whose target is missing (it may be a disk that is not mounted) makes the inventory incomplete" | source.md:35 | none by the matcher (0.44); in the plan at line 37 (Task 1) |
| INF-021 | "Two candidates of different sizes, one held back: the printed size is the other one's. When every candidate is skipped, no size above zero is printed" | source.md:36 | Task 1 (0.60) |
| INF-022 | "After the hook runs, a new shell that reads its output file starts a child program that sees the id" | source.md:37 | none by the matcher (0.58); in the plan at line 39 (Task 1) |
| INF-023 | "Session id `x$(touch MARK)`: reading the file creates no `MARK` anywhere in the temporary folder" | source.md:38 | Task 1 (0.70) |
| INF-024 | "A hidden link changes nothing; the existing test at line 136 stays as it is" | source.md:39 | Task 2 (0.89) |
| INF-025 | "Following linked folders. Detecting a real folder that is empty because its disk is not mounted. The `classify` command of the same file, which also skips linked lists" | source.md:55 | none by the matcher (0.44); in the plan at line 20 (Constraints) |

Plan citations for the seven rows the matcher left unmapped (plan = the plan file named under Coverage):

- plan lines 59-61 (INF-001): "`transcripts` (line 404): a non-hidden entry of the projects folder that is a link sets `found.complete = False`", "`copies_of` (line 441): a non-hidden linked entry sets `found.complete = False` and is skipped.", "`has_conversation` (line 466): a non-hidden linked entry returns true."
- plan line 39 (INF-013, INF-022): "Then run `bash -c '. "$CLAUDE_ENV_FILE"; python3 -c "import os; print(os.environ.get(\"CLAUDE_SESSION_ID\", \"\"))"'` with the same environment. Its output is the session id."
- plan line 24 (INF-014): "For every folder tree in the tests, the set of files deleted after the change is the same as before or smaller: no existing test in `tests/unit/test_session_keep.py` is changed or removed."
- plan line 22 (INF-017): "The hook tests give the hook, and the shell that reads its output file, a fixed environment of `PATH`, `HOME` (the temporary home) and `CLAUDE_ENV_FILE` (a temporary file) only, never the inherited one."
- plan line 37 (INF-020): "`test_a_dangling_project_link_makes_the_inventory_incomplete`: a link in `projects` whose target does not exist."
- plan line 20 (INF-025): "Out of scope: following linked folders; detecting a real folder that is empty because its disk is not mounted; the `classify` command and the `lists` function of the same file, which also skip linked lists."

## Findings

| Id | Label | Grade | Finding | Evidence |
|---|---|---|---|---|
| F1 | MAJOR | Medium: | After Task 4 the hook writes `export CLAUDE_SESSION_ID=<quoted id>`, but a reference document still says it appends `CLAUDE_SESSION_ID=<id>`. No task names that document and the plan's list of files that may change leaves it out, so an implementer who follows the plan leaves one wrong sentence in it. No test and no requirement of the source rests on that sentence, so it does not block. | `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1569`: "`session-start.sh` appends `CLAUDE_SESSION_ID=<id>` to it (`session-start.sh:29-31`)"; `src/superclaude/skills/ccsession-tag/hooks/session-start.sh:30`: "echo "CLAUDE_SESSION_ID=$SESSION_ID" >> "$CLAUDE_ENV_FILE" 2>/dev/null \|\| true"; plan line 19: "Change only these files:" |
| F2 | MINOR | Note: | In the size test, the check that the printed text contains the first candidate's size is already true for `print_prune` on the unfixed code, because `print_prune` lists each candidate with its own size. The test still fails before the fix through the missing `deleted_size` field and through the check that the text does not contain the planned total, so nothing in the plan needs to change. | plan line 38: "contains `keep.human_size(<first candidate's size>)` and does not contain `keep.human_size(result.total_size)`"; `src/superclaude/skills/ccsession-tag/session_keep.py:984`: "human_size(cand.size)," |

Blocking findings: none. What was checked: every line number the plan cites in `session_keep.py` (397, 404, 441, 466, 524, 631, 766, 853, 860, 884, 903, 997, 1002-1006, 1077, 1188, 1215), in the hook (lines 6-7, 20, 30), in the README (320-326) and in the test file (136, 1019, 1066) against the files; each new test's expected result on the code as it is today and after the planned change (including that a dangling link counts as a link, that a name aged 10 days is older than the two-day grace period, and that a transcript changed at the plan's own time is held back at the delete); that no existing test puts a non-hidden linked entry directly in the projects folder and then expects a deletion; that the texts existing tests check stay; and every other place that reads or describes the line the hook writes (search over `src/`, `tests/`, `scripts/` and `docs/`).

Follow-up candidates: F1.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 37` = 0.00

## Recommendations

### Recommendation R-001: Update the reference document's sentence about the hook's line

- **File:** `.dev/tasks/to-do/TASK-WF-plan02NameCleanu-20261225-125956/TASK-WF-plan02NameCleanu-20261225-125956.md` (Task 4 and the Constraints list of files)
- **Change:** Add `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` to the files that may change, and in Task 4 say that its line 1569 is corrected to the new form of the line (`export CLAUDE_SESSION_ID=<quoted id>`).
- **Verifier:** after Task 4, line 1569 of that document holds `export CLAUDE_SESSION_ID=`, and `uv run pytest tests/docs -q` passes.
- **Linked deviation(s):** F1
- **Priority:** P2

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","anchor":"Nothing else in the hook changes, and the installed copy under the home folder is not touched.","claim":"A reference document describes the line the hook writes and no task updates it.","refs":["INF-009"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02NameCleanu-20261225-125956/TASK-WF-plan02NameCleanu-20261225-125956.md","line_start":99,"line_end":99,"quote":"Nothing else in the hook changes, and the installed copy under the home folder is not touched."},{"role":"spec","path":"docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md","line_start":1569,"line_end":1569}]}
{"id":"F2","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","anchor":"contains `keep.human_size(<first candidate's size>)` and does not contain `keep.human_size(result.total_size)`","claim":"One positive check of the size test is already true on the unfixed code for print_prune.","refs":["INF-021"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02NameCleanu-20261225-125956/TASK-WF-plan02NameCleanu-20261225-125956.md","line_start":38,"line_end":38},{"role":"spec","path":"src/superclaude/skills/ccsession-tag/session_keep.py","line_start":984,"line_end":984}]}
```
