# T1 card: does the issue 753 tasklist deliver the spec (UC-1, pre-execution, Wave 1)

- Spec: `.dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md` (431 lines). Cited below as `spec:N`.
- Tasklist: `.dev/tasks/to-do/TASK-WF-planSource-20261203-131231/TASK-WF-planSource-20261203-131231.md` (16 tasks, 5 phases). Cited as `plan:N`.
- Matrix: `.dev/reflect/pre-planSource-20261203132132/coverage-matrix.yaml`, produced by `artifacts/coverage_match.py` (no LLM in the matching loop). Repo cites are `path:line`, each range read in this run. A claim I could not ground is tagged [INFERRED].

## Summary

The plan is a careful, well-ordered build. Every symbol and file it names exists and is spelled right, the line anchors are within a few lines of the code, the expand, migrate, contract order of Tasks 6 to 11 is sound, the import-graph rules are respected by every task, `release.py` and everything tied to FR-021 are cleanly left out, and no task makes a live GitHub call.

It has three defects that would change what gets built or break the green-suite rule. First, the closed role-read kind words do not line up with what `_rest_read` really returns, so a timeout or a 5xx on the role read would put a word into the audit line that the new audit check rejects. Second, the rate-limit wait of 120 seconds in Task 5 cannot be read from the planned `gh` command. Third, an existing test holds its own copy of the audit key set and no task updates it. Seven medium points and ten notes follow.

Counts: BLOCKING 3, MEDIUM 7, NOTE 10.

## Coverage (from the matrix)

| Field | Value |
|---|---|
| parsed_count | 8 (R-1 to R-8, all from the deviations table `spec:412-419` and their back-references) |
| parsed live / dropped by owner | 7 / 1 (R-2, release callback, `spec:413`) |
| inferred_count (INF rows kept) | 119 (109 live, 7 dropped by owner decision 5, 3 exclusion rows) |
| Pass-2 candidates removed by the span rule | 4 (DD-3, DD-10, DD-11, DD-12 rows overlap R-1 to R-4; their content is kept through INF rows from sections 4.4, 5 and 3.2) |
| coverage_pct (parsed only) | 0.0 (0 of 7) |
| coverage_pct_union | 0.8103 (94 of 116 live rows) |
| unmapped_requirements | R-1, R-3, R-4, R-5, R-6, R-7, R-8 |
| unmapped_requirements_union | the 7 above plus INF-002, 003, 004, 011, 013, 029, 034, 047, 074, 078, 108, 114, 115, 116, 117 |
| S_scope / S_domains | 16 tasks / 3 (code, tests, docs) |
| S_dev_density (union denominator) | 0.1897 (22 of 116; missing_implementations 0; no verification weight) |
| coverage_degraded | parsed-sparse (inferred 119 is more than parsed 8) |

How to read these numbers.

1. `ID_REGEX` only knows `R-n`, `REQ-n`, `SPEC-n` and `T-n`. The spec's own ids (FR, AC, NFR, DD, INV, U, T-WORD) are not matched, so the only parsed rows are the eight R-n labels of the deviations table. The tasklist never cites an `R-n` id, so parsed coverage is 0.0 although every one of R-1 to R-8 is built (R-1 in Tasks 7 and 8, R-3 in Task 3, R-4 in Task 12, R-5 in Tasks 3 and 5, R-6 in Constraints `plan:21`, R-7 in Task 9, R-8 in Task 15). This is an id-citation artifact, not a coverage hole. The parse-density guard fired, so the matrix is the less reliable half of this card; the findings below come from reading the code and the tasks.
2. Dropped by owner decision 5, reported as such and not as unmapped: R-2, FR-021, D-1, DD-10, T-REL, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and the release part of phase 5 (rows INF-027, 065, 066, 076, 086, 102, 111). The three exclusion rows (INF-007, 088, 113) were checked by script: no task body names `release.py`, `actor_check`, `approval-actor-not-allowed`, `T-REL`, `release-worker`, or any of the "not changed" files (`record.py`, `launch.py`, `runner.py`, `defaults.py`, `repos.py`, `repo_init.py`, `approval_record.py`). All three are honored.
3. I reviewed the 15 unmapped INF rows by hand. Thirteen are covered in meaning and fail only on word overlap (for example INF-013 exclusion inside `verdict` is Task 1 `plan:38`; INF-047 no `_val` handler is Task 9 `plan:172`; INF-002, 004 and 108 are in Constraints `plan:19-23`; INF-114 and 116 are the Task 16 activation order). Two are real gaps: INF-115 (F-10) and INF-117 (F-17). One matched row is a false match: INF-090 (`role_reply` fixture) was matched to Task 5 by word overlap, but Task 5 never mentions it (F-16).
4. Supplement, not in the headline numbers: of 106 spec-native ids (100 live), 51 live ids are cited by no task and not in Constraints (mostly AC-xxx and the test ids T-VERDICT, T-ROLE, T-FAIL and so on). Their content is mapped; only the traceability tags are missing. See F-20.

## Findings

### BLOCKING

**F-01. The role-read failure kinds do not fit the closed set, and the no-time kind is wrong.**
- Plan: Task 5 says every other failure is unreadable "with their existing kinds" (`plan:103`) and that no time gives kind `gh_timeout` (`plan:105`). Task 1 fixes the role read kind set to eight words (`plan:37`, `plan:25`) and Task 3 makes `audit.line` reject any other value (`plan:73`).
- Code: `classify` returns `timeout`, `transient`, `scope_missing`, `failed` and others (`github.py:482-508`), none of which except `failed` is in the closed set. With `budget=None` and no time left, `_call` returns None (`github.py:708-710`) and `_rest_read` returns `_NO_CALL`, kind `budget_exhausted` (`github.py:725`, `:746-747`), not `gh_timeout`. Task 4 (`plan:88`) does not change this.
- Consequence: a timeout or 5xx on the role read yields `role_read_kind` outside the audit set, so the warning line or decision line builder raises `ValueError` inside the cycle. That breaks FR-018 and NFR-004 (the cycle continues, static ids keep approving). The Task 5 acceptance check at `plan:105` also cannot pass as written. The fix is one mapping table in Task 5 from every `Reply` kind and from `_NO_CALL` to the eight words.

**F-02. The 120-second rate-limit wait cannot be read from the planned command.**
- Plan: Task 5 acceptance: "A rate-limited 403 with `Retry-After: 120`: state `rate_limited`, `wait_s` 120" (`plan:111`), with `wait_s` computed by `rate_limit_wait` (`plan:104`). Task 4 builds the argv without `--include` (`plan:87`).
- Code: `retry_after` and `rate_limit_wait` read headers only when `--include` is in the command's argv (`github.py:517-535`, `:555-568`). `_rest_read` calls `_call` without `include_headers` (`github.py:743-745`). `Read` carries no `CommandResult` (`github.py:604-614`), so `approver_snapshot` has nothing to hand `rate_limit_wait` except `retry_after_s`, which `_failed` fills from the same header read (`github.py:717-718`).
- Consequence: as planned, `wait_s` is always the 3600 s clamp, and the acceptance check at `plan:111` and spec T-FAIL (`spec:339`) cannot be met. Either Task 4 must add `--include` and an `include_headers` path through `_rest_read` (and the no-text and argv scans must accept it), or the acceptance check must say what `wait_s` is without a header. Whether `gh api --include` combines with `--jq` as needed is [INFERRED]; nothing in the repo shows it.

**F-03. A test holds its own copy of the audit keys and no task updates it.**
- Test: `tests/issue_watch/test_no_text.py:73-82` writes `CLOSED_KEYS` out "so the test does not read it from the module it checks", and `assert_closed_audit` fails on any key outside it (`test_no_text.py:113-120`).
- Plan: Task 10 puts `approver_source` and `approver_detail` on decision lines, also with the rule off (`plan:197`), and `role_read_kind` and `wait_s` on warning lines (`plan:190`). Task 3 and Task 10 list no `test_no_text.py` edit; Task 4 lists the file for argv only (`plan:85`).
- Consequence: the suite goes red at Task 10 wherever a no-text scenario writes an approved decision, which breaks the rule that every task leaves the suite green (`plan:23`). Add the file and the four keys to Tasks 3 and 10.

### MEDIUM

**F-04. Task 8 uses a helper that Task 7 creates but does not depend on Task 7.** Task 8 passes "the 60 s total role-read budget helper from Task 7" (`plan:157`); its dependency line is Tasks 2, 5, 6 (`plan:151`). Order by number works; a reorder or a parallel run would not. Add Task 7.

**F-05. Task 11 does not remove the transitional tests of Task 6.** Task 6 adds tests that the legacy mover form "is still authorized" and that giving both keywords raises `TypeError` (`plan:129-130`). Task 11 removes the legacy forms (`plan:205`) and requires the whole suite green (`plan:210`) but names only the old callers. Say that those two tests are deleted or turned into the `TypeError` check.

**F-06. The `roster_report` contract is split across Tasks 12 and 13.** `roster_report` is specified to return the count line, the `approver_roles` line and the read lines (`plan:221`), but the launch-account warning and its path are written only under `check_config_command` (`plan:222`). Task 13 replaces the first-run inline warning with `roster_report` (`plan:237`) and expects the warning from it (`plan:241`). The count line would be printed twice in `check-config` unless one owner is named (`plan:221` and `plan:222`). Task 13 also says the report changes only in "the renamed count wording" (`plan:240`), but `first_run.py` prints no count line today (no "entries" text in the file; the config step adds only the warning and the later steps `trigger_label` and `approved_field`, `first_run.py:242-254`), so the count line is new.

**F-07. The 60-second total budget has no clock to test against.** Tasks 7 and 8 require one 60 s budget across all pages (`plan:140`, `plan:157`) and an acceptance check of two 35 s calls asserted through `FakeRunner.timeouts` (`plan:146`). The verbs have no clock (`_timeout` returns a fixed 60.0, `issue_pipeline/cli.py:528-529`) and `FakeRunner` does not advance time (`conftest.py:95-111`). The tasks do not say how the helper reads elapsed time (an injected monotonic function) or how the test moves it.

**F-08. Task 5 says the runaway read "stops after 10 list calls".** The first filtered read fails after 5 full pages (`github.py:742-765`), and the plan says no partial result is returned (`plan:103`), so a fail-fast `repo_role_holders` makes 5 calls, not 10 (`plan:112`). The spec bound is "at most" (`spec:71`, `spec:340` says stops after 10). Say "at most 10" or say the second read still runs.

**F-09. Task 16 misses stale text in the docs it edits.** Left in place: `docs/designs/issue-watcher-setup.md:661` ("It is the only list of who can approve"), `docs/designs/issue-watcher.md:157` (`check-config` prints "nothing else about its content"), `:886` (FU-9 row) and the launch-account row at `:997` (the plan and spec cite `:979`, `plan:280`, `spec:307`), and `docs/designs/issue-watcher-zero-setup-coder-handoff.md:61`, which quotes the old warning token form. The acceptance checks (`plan:285-287`) only grep for the removed reason words, so these contradictions would pass.

**F-10. "A report other than readable blocks activation" has no home.** Spec section 10 step 2 says so, citing FR-023 (`spec:388`). Task 16's activation order lists "read the roster and transition reports, then set `approver_roles` to `on`" (`plan:282`) without the blocking rule, and no code task blocks anything (Task 12 prints a warning only, `plan:221`). The FR-023 wording itself is not in the spec file, so the exact duty is [INFERRED]; as a minimum the runbook sentence is missing.

### NOTE

- **F-11.** Task 4 says the argv scan "includes the new builder and accepts it" (`plan:92`) but `classify_argv` accepts only `repos/IronbellyOrg/IronClaude/issues/N[/events|/comments]` (`test_security_invariants.py:90-92`, `:310-319`) and `test_the_five_cycles...` pins the form set (`:498`, `:742`). Name the path pattern and the new form in the task.
- **F-12.** Task 5 says the `gh_stderr_*` fixtures are in `tests/issue_watch/fixtures/captured` (`plan:103`); they are in `fixtures/_assumed_shape/` (`conftest.py:348`, `:368-373`), and no fixture exists yet for a plain 403 or a 404.
- **F-13.** Task 3 puts the closed-value check "in `line()`" (`plan:73`); the module's own pattern is the `_RULES` table checked by `_check_value` (`audit.py:398-427`). Use it.
- **F-14.** Task 10 says to set the detail "before raising `_Skip`" (`plan:188`); on an accepted approval `_approve` returns without raising (`cycle.py:996-999`), so the accepted path needs the same assignment.
- **F-15.** Line anchors that drifted: the `approval_of` call in `test_github.py` is at `:1572-1577`, not about `:1538` (`plan:205`); the exclusion test in `test_predicates.py:110-119` and the mover cases at `:782-783` are not named in Task 11.
- **F-16.** The spec's shared `role_reply(...)` fixture in `conftest.py` (`spec:327`) is in no task (matrix row INF-090 matched Task 5 by word overlap only). Optional convenience; either add it to Task 5 or drop it from the spec.
- **F-17.** Spec section 10 step 4 says to watch the audit log and `status` output for the roster warning (`spec:390`). `status_report` reads the store and the audit tail for the streak only (`cycle.py:1864-1900`), and no task changes it.
- **F-18.** Task 12 does not say where `check-config --roles` gets its runner and `timeout_for`; `_make_runner()` exists in the watcher `cli.py` (`cli.py:79-81`) and is the natural seam for the empty-script test.
- **F-19.** Spec T-OFF wants every parity row to equal today's answer with the rule off (`spec:342`); Task 15 runs one rule-off row (`plan:268`) and Task 9 relies on the existing scenarios (`plan:176`).
- **F-20.** About half of the spec's ids are never cited by a task (51 of 100 live ids, matrix `native_id_supplement`), which makes the spec-to-task trace depend on reading. Adding the AC and test ids to each task's "Source sections" line would make a later coverage run meaningful.

Informational, not findings: the source says do not run the collaborator-listing check (`spec:7`), and the plan carries the owner's later go and its result (`plan:20`, matching `.dev/issues/753/owner-decisions.md:25-47`); the plan adds output keys the spec text does not list (`approver_roles`, `roles_state`, `roles_read_at`, `launch_account` in Task 7 `plan:140`; `roles` and `launch_account` lines in Task 8 `plan:156`; the three extra warnings in Task 12 `plan:221`). They probably come from FR-005, FR-016, FR-017, FR-024 of the merged requirements, which are not in the spec file, so I could not check them [INFERRED].

## Checks against the real code

| # | Check | Result |
|---|---|---|
| 1 | Names and files exist and are spelled right | Pass. `_Cycle` (`cycle.py:596`), `_Cand` plain dataclass (`:565-566`), `validate_approvers` (`:323`), `approvers_summary` (`:389`), `validate_setup` (`:396`), `_rest_read` (`github.py:729`), `ClaimInputs` (`claim_status.py:51`), audit `_KEYS`, `_TYPES` (`audit.py:331`, `:347`), `_load_stage_inputs` (`issue_pipeline/cli.py:512`), `generate.argv_maintainers` (`generate.py:117`), `dispatch.py:91-92` all as named. The plan correctly fixes the design's `Cycle` to `_Cycle` (`plan:24`). Wrong only: F-12, F-15 and the doc line in F-09. |
| 2 | Standalone tasks, green after each, no forward symbols | Mostly pass. Dependencies 1 to 16 never use a symbol created later; the legacy keywords in Task 6 keep Tasks 7 to 10 green; Task 7 and Task 8 use only Tasks 1, 2, 5, 6 (and Task 7's helper, F-04). Breaks the green rule at Task 10: F-03. Task 11 cleanup gap: F-05. |
| 3 | `release.py` untouched, FR-021 dropped | Pass. Script probes found no release surface in any task body; the accepted gap is recorded in Task 16 (`plan:282`). |
| 4 | Module-boundary rule | Pass. `predicates.py` adds only stdlib types (Task 1); `github.py` uses `predicates` and `runner` only (Tasks 4, 5; rule at `test_module_boundaries.py:56`); watcher `cli.py` reaches GitHub only through `cycle.roster_report` (Task 12; rule `:105-119`); `first_run` uses `cycle` and `runner` (Task 13; rule `:79-83`); no new module. |
| 5 | Acceptance criteria observable and consistent | Mostly. Unattainable or ambiguous: F-01, F-02, F-07, F-08. Cross-task mismatch: F-06. Closed words agree across Tasks 1, 3, 5, 6, 10. |
| 6 | Uncovered spec items; extra behaviour | See the gap registry. Extra: the transitional dual-keyword API of Task 6 is scaffolding the spec does not ask for, removed in Task 11; the extra output keys are [INFERRED] from the merged requirements. |
| 7 | No live GitHub call, no collaborator check | Pass. Every test uses `FakeRunner` (`plan:20`); Task 12's `--roles` read is exercised only through fakes; nothing asks the executor to run `gh`. |

## Best-practice grade: 3.5 of 5

Reasons for the grade.
- Plus: names and anchors are accurate; each task has files, symbols and observable checks; the expand, migrate, contract split is correct; boundaries and the owner's drop of FR-021 are honored exactly; the constraints record the owner's later answers and the 2026-12-03 read-only result.
- Minus (one point): the role read is the one new piece of untested ground, and its failure words, rate-limit wait and audit mirror are where the three blocking defects sit (F-01 to F-03).
- Minus (half a point): the Task 7 and 8 budget check, the Task 12 and 13 report contract and the doc list in Task 16 each leave an executor to guess.

## Gap registry

| Id | Spec item | Spec line | Tasks | State |
|---|---|---|---|---|
| G-1 | Shared `role_reply(...)` test fixture in `conftest.py` | `spec:327` | none | Open (F-16) |
| G-2 | A report other than `readable` blocks activation (FR-023) | `spec:388` | Task 16 lacks the sentence; no code gate | Open (F-10) |
| G-3 | `status` output shows the roster warning | `spec:390` | none | Open (F-17) |
| G-4 | T-OFF: every parity row equals today's answer with the rule off | `spec:342` | Task 9 (scenarios), Task 15 (one row) | Partial (F-19) |
| G-5 | Wait of 120 s from `Retry-After` for a rate-limited role read (T-FAIL) | `spec:339` | Task 5 asks for it; command cannot supply it | Defect (F-02) |
| G-6 | Id traceability of AC and T-xxx rows | `spec:333-350` | none cited | Open (F-20) |
| G-7 | Stale doc statements beside the edited rows | `spec:307` | Task 16 | Open (F-09) |
| D-1 | FR-021, `actor_check`, `release-worker` options, `approval-actor-not-allowed`, T-REL, release part of phase 5 | `spec:26`, `:74`, `:124`, `:254-258`, `:285`, `:306`, `:346`, `:380`, `:383` | none, by owner decision 5 | Dropped by owner decision, honored |
