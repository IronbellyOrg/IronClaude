# Tier 1 card: UC-1 audit of TASK-WF-designReport-20261130-195848 (issue 949)

Evidence base: Read of source.md (1-299), the tasklist (1-259), the unmapped matrix rows (Grep) and the code files named in the findings. Grep and Read were used; codegraph was not needed.

## Coverage

Matrix: 59 rows, 41 matched, 18 unmapped (coverage_pct_union 0.6949, coverage-matrix.yaml:1-27). The matcher does not scan the Constraints block of the tasklist and matches content words only, so most unmapped rows are false negatives.

| Row | Requirement | Verdict | Carrier |
|---|---|---|---|
| INF-003 | OD-2 closure by recorded identity, else `cleanup-blocked` | FALSE-NEGATIVE | Task 3 (closure outcomes AC), Task 15 (closure clause), Task 12 (`claim-handle-unknown`) |
| INF-008 | `enforce` subcommand | FALSE-NEGATIVE | Task 10 |
| INF-014 | Wave 7 failure writes `failed` | FALSE-NEGATIVE | Task 2 AC, Task 12 |
| INF-022 | Orca wins on disagreement | FALSE-NEGATIVE | Task 15 identity rule (order of authority) |
| INF-023 | Claim reaches the package only via the `superclaude` CLI | FALSE-NEGATIVE | Task 5, Task 12 ("name the CLI"), Task 18 |
| INF-025 | Malformed record, hash mismatch, `failed/blocked` reported, no start | REAL (partial) | Malformed and `failed/blocked` are covered (Task 1, Task 15). The check that each `inputs` hash equals the file on disk (H2, replaces `stale_prompt`) is in no task. See T1-F5. |
| INF-027 | `blocked:foreign-agent` | FALSE-NEGATIVE (weak) | Task 15 step "count agents"; the refusal word is not named |
| INF-028 | `W-ENFORCEMENT-ABSENT` leaves handoff unchanged | FALSE-NEGATIVE | Task 10 AC |
| INF-029 | `pending` once per start | FALSE-NEGATIVE | Task 15 AC |
| INF-031 | Zero or several Dispatches: a person decides | REAL (minor) | Task 15 says "read back the Dispatch and Run from Orca" but never states the zero/several rule |
| INF-032 | Count of 2 reported with handles, nothing closed (AC-1) | REAL (minor) | Task 15 says "verify and mark" only; no AC-1 text |
| INF-033 | Coordinator down: records wait | FALSE-NEGATIVE | Task 6 two-coordinator race; behaviour is inherent |
| INF-038 | `cmd_launch` shares the helper | FALSE-NEGATIVE | Task 10 |
| INF-039 | Rollout condition OB-H1 stays | FALSE-NEGATIVE | Task 12 ship-gate line |
| INF-046 | Second attempt writes a new file | FALSE-NEGATIVE | Task 2 AC (AC-11) |
| INF-047 | H3 refuses `full-submit` | FALSE-NEGATIVE | Task 19, Task 15 last sentence |
| INF-056 | Never stage `.claude/` | FALSE-NEGATIVE | Constraints, tasklist line 21 |
| INF-058 | Gates `uv run pytest`, `make lint`, `make verify-sync` | REAL | No task runs lint, verify-sync or the full suite. Constraints mention only `make sync-dev`. Task 9 runs two test files. |

Totals: 4 real (INF-025 part, 031, 032, 058, all minor) and 14 false negatives. No named requirement is wholly uncarried; the real ones are procedure details.

## Findings

| id | claim | evidence | grade |
|---|---|---|---|
| T1-F1 | Task 7 needs a template section that Task 8 creates. Task 7 assembles `sections["launch"]` and its AC requires a governed brief to be returned. Task 8 depends on Task 7, so the order is backwards. Today `_sections()` only reads sections found in the template and `build` indexes `sections[row]`, so `sections["launch"]` raises KeyError until the template has it. | brief.py:31-46, 76-80; tasklist Task 7 and Task 8 | Medium: Task 7 fails its own QA when run first. Merge 7 and 8, or put the template edit first. |
| T1-F2 | Task 7 leaves the repo with a failing test. `test_the_brief_has_no_level_slot` pins the parameter list to four names. Adding `level` breaks it, and Task 7 defers the rewrite to Task 9. | test_brief.py:228-239; Task 7 last AC | Medium: red suite between tasks 7 and 9. Move the rewrite into Task 7. |
| T1-F3 | Task 2's AC needs Task 3's `mark` ("set to settled written through the Task 3 mark path") but Task 2 depends only on Task 1. | Task 2 AC 4, Task 3 | Medium: forward dependency. Have the test write the file directly, or move the AC to Task 3. |
| T1-F4 | Scope contradiction. Constraints say edit only under `src/superclaude/`, `tests/` and `docs/designs/`. Task 14 edits `docs/user-guide/commands.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`. Source A6 names only claim.md, issue.md and one design doc. | tasklist line 21 vs Task 14; source.md:256 | Medium: an implementer must break one of the two. Either widen the constraint or drop those two files. |
| T1-F5 | Nothing implements the H2 hash recheck (each `inputs` sha256 equals the file now on disk). Source says it replaces `stale_prompt`, which only `launch` runs. Task 5 reads hashes at create time only. `handoff-show` is specified without a recheck, and Task 15's "validate" is unspecific. The tasklist never mentions `stale_prompt` in a task body except Task 10's note that it has one caller. | source.md:144; orca_worktree.py:1709, 1771; Task 5; Task 15 | Medium: a stale or edited `launch-prompt.md` would now start a work agent unchecked, which is a safety check lost from the old path. Add the recheck to `handoff-show` or to the Task 15 H2 text with an AC. |
| T1-F6 | `mark` allows a same-state write only for `error_code`. Yet `approval_event_id` (H3), `cleanup.*` (H5) and `execution.nonce` (H7) are all written before `start-reserved`. They must all ride the single transition call, and the `cleanup.claim` precondition must read the `sets` of that same call. Task 3 does not say so. The source table has the same gap. | Task 3; source.md:110, 113; approval_record.py:268-298 (analogous row model) | Medium: ambiguity in the core state machine. State that `sets` apply atomically with the transition and are validated after applying. |
| T1-F7 | The intent file is created inside `mark(start-reserved)` (Task 4), but `pending` must already have run so that the nonce can be passed in the same `--set`. A crash between `pending` and `mark` leaves a published nonce with no intent, and the next wake calls `pending` again. This contradicts "pending is never retried" (Task 15 AC). The source order (pending, then intent, then mark, H7) has the same window. | source.md:149; orca_worktree.py:1531-1555 (a new nonce per call) | Medium: add a text rule that an orphan pending record is tolerated and that a retry before the intent exists is allowed, or reorder. |
| T1-F8 | `full-submit` is refused only inside `mark(start-reserved)` (Task 19). By then the coordinator has already run `enforce`, `adopt-create` (reservation row) and `pending` (H6, H7). A refused `full-submit` therefore leaves an adoption row `reserved`. The next wake gets `uncertain-launch` from `adopt-create` and can never be re-run once A5 is approved. Source puts the refusal at H3, before any reservation. | approval_record.py:246-253; source.md:145, 201; Task 19 | Medium: put the `full-submit` refusal at H3 in the Task 15 text with an AC, or have the check run before `adopt-create`. Not Blocking only because the level is refused by default. |
| T1-F9 | Head lines of the brief say `Local commit: not authorized`, `Outward actions: none`, and "run every Command: line". The launch row says to follow a prompt that, at level `full`, runs `/sc:implement`. Task 8 keeps the head lines unchanged and rewrites only the file comment. The agent receives contradictory instructions about commits. | worker-brief.txt:9-16; Task 8 | Medium: the governed agent may stall or ignore the head lines. Add a head-override sentence in the `[launch]` row, and extend the Task 16 definition to say which head lines apply. |
| T1-F10 | Task 7 cites "the 16 tests of test_brief.py". The file has 18 test definitions. | test_brief.py:64-322 (grep) | Note: wording only. |
| T1-F11 | Task 5 expects `lock-held, retry` / exit 75 for a held lock, but `_Guard` raises `ApprovalError("lock-held")`, not `HandoffError`. `_run_record` catches only `ApprovalError`. The plan does not say that `handoff.py` re-raises the lock error as `HandoffError`. | approval_record.py:108-123; cli.py:37-47 | Note: tests in Task 5 AC will catch it. |
| T1-F12 | Plan claims verified: `copy_issue_dir` 450 and skip test 477, `finish` 538, `close_first_tab` 579, `IR7_REFUSE` 865, `enforcement_preflight` 998, `publish_no_replace` 1166, `cmd_launch` enforcement block 1779-1807, `build_parser` 1906, `pending` 1936-1943, `main` guard 1950, brief.py 19/49/52/79-80, template head 8-17 / marker 18-19 / debug 29-30, WC lines 309/314/262/263, claim.md 99/101/122/139/143, guard case at 459 with comment 445-458, cli.py `adopt-*` 110-133. Hook test names exist at 333 and 338. | files as cited | Note: line numbers are accurate. |
| T1-F13 | Watcher gate: `GOVERNED_LEVELS_ALLOWED = True`, so the watcher will keep claiming `full` and `full-submit` issues. After the change a `full --submit` claim writes a handoff that the coordinator refuses, silently ending the pipeline for that issue until A5. This is owner-decided (OD-3 b and safe default), but Task 12 must say so in the final output. | launch.py:49; cycle.py:1172; Task 12 | Note: make Task 12's final-output text state "full-submit handoffs wait for A5". |

## Best-practice grade

Grade: 3.5 of 5, rounded to 3.

Met: tasks are standalone with named files and line numbers; there are no checkbox or numbered lines; acceptance criteria are mostly observable (file bytes, exit codes, reasons); no bulk tasks except Task 14 (about 20 doc locations, borderline); dependencies are declared and mostly correct; the scope is bounded with an explicit out-of-scope list; the source's errors are corrected (the `publish_no_replace` import problem, the standalone script).

Missed: three ordering defects (T1-F1, F2, F3); test-only tasks split from their implementation (Tasks 6, 9, 18), which causes the red-suite gap; Task 14 is a bulk multi-file documentation task that also breaks the Constraints (T1-F4); no task runs the repository gates; Task 19 is tiny and could be folded into Task 4 or Task 15.

## Risk surface

- Regression candidates: `brief.build` golden output (byte-identity of level `none`); `cmd_launch` after the helper extraction (Task 10 AC lists the test lines; line 1950 `--submit` guard is untouched); `copy_issue_dir` skip test; the launch-level guard TAMPER pattern, which already over-matches (guard.sh:448-458), and the new patterns could block a bound worker that merely names `handoff-create` in a grep.
- Blast radius: the contract text (WORKER-CONTRACT.md:314 flips a rule that other tests read), installed docs, and the claim skill, which is the only entry point for `worktree` and `full` claims. All of those levels change owner of the start.
- Untested invariants: the guard's acceptance of a coordinator-started agent at stage `implement` and level `full`. The source admits it is unobserved (source.md:170, 217), and the plan only fail-closes it in prose. No task adds an end-to-end test of `worker-start` with the real guard; Task 9 covers `pending` plus `build` binding only. The `worker_done` fit with the `result` block (RK-2) is unchecked. Claim-terminal retirement will be `blocked` in nearly every run (no handle source), so the INV-001 residual is accepted rather than closed.

## Recommendations

1. Tasklist, Tasks 7 and 8: merge them, or run the template edit first, and move the `test_the_brief_has_no_level_slot` rewrite into Task 7. Verify by `uv run pytest tests/issue_pipeline/test_brief.py` after that task.
2. Tasklist, Task 2: replace the "via Task 3" AC with a direct file write. Verify by running only Task 2's tests.
3. Task 3: add a sentence that `sets` apply together with the transition and that the `cleanup.claim` precondition reads the merged state. Verify with a test where cleanup and nonce arrive in one call.
4. Task 15: add H2 hash recheck (or add it to `handoff-show` in Task 5 with an AC that a changed `launch-prompt.md` yields `outcome` refused), the zero/several Dispatch rule, the AC-1 report wording, and a `full-submit` refusal at H3 before `adopt-create` (T1-F8). Verify by a text-agreement assertion in Task 18.
5. Task 8 and Task 16: add an override sentence for the head lines that conflict with the launch chain (T1-F9). Verify by a brief test asserting the sentence.
6. Constraints and Task 14: resolve the scope contradiction (T1-F4). Verify by a diff of touched paths against the allowed list.
7. Add the gates (`make lint`, `make verify-sync`, `uv run pytest`) to the final task's acceptance criteria. Verify at the end of the run.
