# Round 1, advocate for Variant 1 (reviewer 1 card: analyzer, sonnet)

Plan = /home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md (PLAN). Code root = /home/coder/workspaces/worktrees/IronClaude/issue-954. Every file:line below was Read by me in this round.

Grading rule applied: Blocking only if the correction changes a named decision, required behaviour, acceptance check or number the plan rests on (Decision), or a required deliverable is absent (Missing), or following the text loses data or breaks a safety boundary (Safety). A real defect in substance that nothing named rests on is Medium. A defect of form is a Note. My working test for "acceptance check" is strict but fair: the plan's own acceptance checks cannot all hold if the text is followed literally, and no plan-owned fail-safe (a stop-blocked branch, an "authorized only" clause) already routes the problem.

## Summary table

| DP | My grade | Real? | V1 grade vs mine | Evidence (file:line, all Read) |
|---|---|---|---|---|
| DP-1 | Blocking (Decision) | Real | V1 agrees | PLAN:101, 104, 112, 119; tests/sweep/test_probes_allowlist.py:2540-2548; tests/sweep/test_readonly.py:130-142 |
| DP-2 | Medium | Real (V1 missed it) | V1 silent | PLAN:171, 175, 27; src/superclaude/core/WORKER-CONTRACT.md:95-99; .dev/issues/954/issue-body.md:72 |
| DP-3 | Medium (INFERRED) | Real but narrow; V2's Blocking is too high | V1 agrees | PLAN:94, 101; probes.py:2004-2012, 2030-2041, 542-550; test_probes_allowlist.py:2551-2570 |
| DP-4 | Medium | Real (V1 missed it) | V1 silent | PLAN:96, 98; probes.py:1251-1266 |
| DP-5 | Medium | Real (V1 missed it) | V1 silent | PLAN:96, 98, 102 |
| DP-6 | Medium | Real | V1 agrees | PLAN:52, 155; WORKER-CONTRACT.md:291; models.py:42-55, 75-91; probes.py:1251-1266 |
| DP-7 | Medium | Real | V1 agrees (V1's own finding) | PLAN:127, 129; classify.py:359-366, 129-131, 169-173, 457-479 |
| DP-8 | Note | Real as a test-construction trap, not a plan defect | V1 silent | PLAN:52, 98, 142; tests/sweep/conftest.py:170-172; test_readonly.py:130-142 |
| DP-9 | Note (not a defect) | Not real as stated | V1 agrees it is a gate | PLAN:27, 110, 117, 138, 169, 171 |
| DP-10 | Note | Real (all three) | V1 agrees on one | PLAN:35, 26, 159; probes.py:824-836; tests/skills/test_run_use_procedure.py:18 |

## Per diff point

### DP-1 Task 6 label vs Task 5 exact text. Grade: Blocking (Decision). Real.

Steelman of V2 (calls Task 6 intentional, raises nothing): Task 6 exists to fix B1 and B2. Changing the coverage text for a missing `dispatch_ended` is the whole point (PLAN:112), and a later task changing earlier behaviour is ordinary sequencing. The executor of Task 6 will see its own pytest run fail and will fix the older tests. A reviewer should not charge a plan for something an executor resolves in one edit.

Why it still fails: the contradiction is between two acceptance checks, not a design choice. Task 5 requires an accepted copy to show coverage exactly `read (kept copy)` (PLAN:101) and its tests to use the `_read` helper style (PLAN:98). That helper builds an `OrcaObservation` with no dispatch times (test_probes_allowlist.py:2540-2548). Task 6 gives every such row the text `read (kept copy; window check skipped: dispatch_ended absent)` (PLAN:112) and requires the same test file to pass (PLAN:119). A Task 5 accept test written as instructed therefore fails in Task 6. Nothing in Task 6 allows editing Task 5's tests or says which one wins. The canned Orca shows in tests/sweep/test_readonly.py:130-142 also carry no `completedAt`, so the Task 8 run takes the same skip label. Fixing this means changing Task 5's acceptance wording or adding an instruction to Task 6, which is a change to a named acceptance check. V2 is wrong that Task 6 is untouched by this; it only looked at the B1 intent. Blocking stands (V1 and V3 agree).

### DP-2 Task 10 "a Run created after Tasks 1 to 9" vs the one-Run rule. Grade: Medium. Real. V1 missed it.

Steelman of V3 (Blocking): the Run rule says a second Run is made only on the owner's decision in chat, after the owner has recorded three test results, and never while the old Run has open workers (WORKER-CONTRACT.md:98-99). `run-create` runs only when the person's live instruction names it (:96). A worker never runs `run-create` (:102). Task 10 requires a new Run and does not say who decides, so the step is either impossible for the executor or invites a breach that no hook blocks (:103). The plan lists its other owner decisions at PLAN:27 and omits this one.

Why Medium and not Blocking: the new Run is not the plan's invention. The issue's own acceptance line says "a live run on a new Run, started after the change" (.dev/issues/954/issue-body.md:72). Task 10 also says "authorized coordinator and worktree operations only" and has an explicit stop-blocked branch when Orca or a coordinator session is not available (PLAN:171). A literal executor therefore stops instead of creating a Run on its own. Following the text does not break the safety line. The defect is that the plan does not surface the conflict between the issue and WORKER-CONTRACT.md:95-99 in its owner-decision list (PLAN:27), and acceptance text at PLAN:175 repeats "on the new Run". V3 is right that it is real; the plan's own fail-safe keeps it below Blocking. If the panel counts any wording change to PLAN:175 as a changed acceptance check, this is the one DP where I would accept an upgrade, because the owner decision is missing from the list.

### DP-3 Fallback only for WORKTREE_GONE_REASON. Grade: Medium (INFERRED). Real but narrow.

Steelman of V2 (Blocking): the fallback runs only when a candidate's reason is `WORKTREE_GONE_REASON` (PLAN:94). That reason needs a known `obs.worktree_path` and a candidate inside it (probes.py:2004-2012). A candidate inside an allowed root that does not exist is classed "absent" and skipped with no row (probes.py:2030-2041), so no copy is ever tried. Task 5's acceptance promises recovery "with a valid copy and the original's worktree gone" (PLAN:101) and no case covers a missing path or a removed folder under an allowed root.

Why not Blocking: three facts weaken it. (1) The worktree path does not come from the terminal. `_worker_worktree_path` reads `worker.worktreeId` (`<id>::<absolute path>`), and its docstring says it was added because `terminal.worktreePath` is empty once a terminal has gone, so ended workers keep a path (probes.py:542-550). The existing test for a removed worktree already exercises `WORKTREE_GONE_REASON` for an ended worker (test_probes_allowlist.py:2551-2570). (2) A removed worktree sits in Orca's default folder outside the checkout, so it is not "beneath an allowed root" in practice. `_worktree_paths` puts the sweep root first and then the listed worktrees (probes.py:1754-1763). (3) The failure is closed: with no fallback the row stays as today (unscanned), and Task 10 has a stop-blocked branch for an unfinished removed row (PLAN:171). Whether Orca keeps `worktreeId` after `orca worktree rm` is unverified, so the defect stays INFERRED and the grade Medium. The cheap fix is one test case with `worktree_path` None plus a stated activation rule. V1 and V3 graded it correctly; V2's Blocking over-reads.

### DP-4 "Source path named in the brief" is tested against `_contract_candidates(obs)`. Grade: Medium. Real. V1 missed it.

Steelman of V2 (Blocking): `_contract_candidates` reads `obs.task_spec_text` and `obs.body_text` (probes.py:1251-1266). `body_text` is the worker's own result body. PLAN:96 calls the check "named in the brief" and Task 9 says the source path comes from the brief, never from `reportPath` (PLAN:155). A path present only in the worker's result body would pass. The planned negative test (PLAN:98) does not separate "absent everywhere" from "present only in the body".

Why Medium: the check is only one of many. The receipt is written by the coordinator, the dispatch id and run id come from Orca and must match, and the hash must match (PLAN:96). A worker cannot make a copy appear. The sweep already treats a body-named path as a contract candidate for originals, so the plan reuses existing semantics. The defect is that the label ("brief") is narrower than the code ("brief or result body"), and the test is weak. No named decision or number rests on body_text being excluded. Fix: either say "task spec text or result body" or filter to `task_spec_text` and add the separating test.

### DP-5 "Own distinct reason" vs shared reason constants. Grade: Medium. Real. V1 missed it.

Steelman of V2 (Blocking): PLAN:96 maps invalid YAML, a non-mapping and a missing status all to "copy has no usable worker_status", and a wrong-dispatch receipt and a prior dispatch's copy both to "dispatch id mismatch" (it says so). PLAN:98 lists them as separate test cases and PLAN:102 requires "exactly one source row with its own distinct `kept copy refused:` reason" for every refusal. A literal executor cannot satisfy both. A symlinked folder and a folder outside the root also share "outside root" (PLAN:96).

Why Medium: the controlling sentence in PLAN:96 is "each refusal is its own fixed constant", and the quoted strings are one per check, not per test case. Read that way, "distinct" means distinct per check, and every case still gives a working and testable result. An executor who adds extra constants for the shared cases breaks nothing; one who keeps the shared ones writes a test that asserts the shared string. No number or decision changes. It is a real wording contradiction, so it is not a Note, but it does not need a plan change to be executable. V2's own label was Medium.

### DP-6 Task 9 `--from` "exactly as the brief names it" vs Task 2. Grade: Medium. Real.

Steelman of V1 and V3 (both Medium): Task 2 refuses a relative `--from` and any file not named `return-contract.yaml` (PLAN:52). Briefs name a report folder (`--report-dir`), and the sweep builds `<folder>/return-contract.yaml` or `normpath(join(worktree, rel))` (models.py:42-55, 75-91; probes.py:1262-1265). A child's brief gets an absolute report directory (WORKER-CONTRACT.md:291), so the coordinator would copy "exactly" a folder, which Task 2 refuses.

Why Medium and not Blocking: the failure is loud and closed. Keep refuses, `--check` then fails, and the gate stops the removal (PLAN:155). Nothing is lost. The fix is one sentence in Task 9: pass the absolute `<report folder>/return-contract.yaml`, resolved against the worker's worktree when the brief is relative. M13 is half fixed, as V1 said. Note that the child case (absolute folder, per :291) is the common one, so the wording is the main defect, not the logic.

### DP-7 Conflict force vs the guard-refused finish. Grade: Medium. Real. This is V1's own finding and it is correct.

Steelman of V2/V3 (not raised): the plan already says the guard-refused branch "finishes a row before the contract is read" and "its evidence names the guard rule" (PLAN:127), and it has a test for that (PLAN:129). So the order is stated for the tested case, a kept `blocked` copy. A blocked copy maps to Orca `failed` (classify.py:123-128), so with a guard-refused Orca `failed` there is no disagreement and the test passes as written.

Why it is still real: `classify` runs the rules, then adds notes (classify.py:457-479). The plan adds the conflict force there for any kept copy that disagrees with a settled outcome (PLAN:127) and says nothing about a guard-refused row. The realistic shape is a kept `succeeded` copy with Orca `failed`: that is exactly the commit-refused shape the code already knows (classify.py:129-131, 169-173). For a guard-refused row with that shape the rule finishes the row (classify.py:361-365) and the new force then makes it could not determine. That contradicts the plan's own statement that the guard rule wins and the constraint at PLAN:24. The test at PLAN:129 does not catch it. Medium because the result is fail-closed (unknown) and nothing named in the plan rests on the corner, but the order should be stated and the second case tested.

### DP-8 Real-clock `kept_at` vs fixed-clock tests. Grade: Note. Real only as a test trap. V1 silent, V3 Medium.

Steelman of V3: the writer stamps `kept_at` from the real clock with no option (PLAN:52). Sweep tests use a fixed 2026-11-08 clock (tests/sweep/conftest.py:170-172). If a row carries `dispatch_ended`, a real-clock `kept_at` falls outside the window and the accept tests fail. The Task 5 round trip and Task 8 accepted run both use the real writer (PLAN:98, 142).

Why Note: the rows these tests build carry no `dispatch_ended`. The `_read` helper has none (test_probes_allowlist.py:2540-2548) and the canned worker show in test_readonly.py:130-142 has no `completedAt`, so the window check is skipped and a real-clock `kept_at` is accepted. The risk appears only if the executor adds dispatch times to those rows, and then the executor sets them relative to now or writes the receipt directly (the Task 6 tests must do the latter anyway to put `kept_at` before `dispatch_started`). No named decision changes. A one-line hint in Task 6 or 8 would be nice; it is not a plan defect.

### DP-9 Slack can only come from the owner. Grade: Note (not a defect). Not real as stated.

Steelman of V3 (Medium): the only task that records an admit time is Task 10, and it depends on Task 6 (PLAN:169, 171), so the "measured admit time" route in PLAN:110 can never run before Task 6; only the owner can unblock it, and Tasks 8 and 10 then wait.

Why not a defect: this is the source's own B1 requirement ("the task stops and asks the owner for the slack when no recorded admit time exists", source.md:36). The plan flags it as an owner decision at PLAN:27, gives the exact question (PLAN:110), makes the evidence file the gate (PLAN:117), and has Task 10 test the stated value against the measured delay and stop on a contradiction (PLAN:171, 176). An admit time can also exist from earlier coordinator run notes before Task 10, so the route is not provably dead. V1 called it a gate and V2 called it intentional; both are right. At most a Note could say the measured route is only reachable through Task 10.

### DP-10 Notes. Grade: Note. Real, all three.

- `contract_status` wording (PLAN:35): `_yaml_top` returns `{}` for invalid YAML or a non-mapping and never a non-dict (probes.py:824-836), so "only when `_yaml_top(text)` is a mapping" is always true. Behaviour is right because `{}` has no `worker_status`. Form only.
- Artifacts folder missing from the edit constraint (PLAN:26): Tasks 6 and 10 write `./artifacts/` files (PLAN:117, 174); PLAN:23 already calls them plan artifacts but PLAN:26 does not list them. Form only.
- Task 9's dependent-test list (PLAN:159) is incomplete: tests/skills/test_run_use_procedure.py:18 also reads the file, and a repo search finds 23 test files naming it. The new bullets add text only, and the pinned phrases in test_worker_contract.py are checked by plan, so nothing is expected to break. Note.

## Real defects missed by all three variants

1. Unspecified key for the kept record in `_read_contracts` (Note, INFERRED). The function returns `tuple(records.values())` keyed by candidate path (probes.py:2024, 2042-2043, 2058). Two dispatches that share one worktree have the same original candidate path. The plan's own test "two Runs sharing one worktree path each look up only their own dispatch's folder" (PLAN:98) needs one record per dispatch, so the kept record must be keyed by its own path or dispatch id. The plan does not say so; the executor will find it when that test fails. Form/precision, not graded higher.
2. How the new CLI reaches the Coordinator checkout for Task 10 (Note, INFERRED). Task 10 runs `superclaude contract keep` and `superclaude sweep run` from the Coordinator checkout (PLAN:171), but the code lives on this feature branch; no task says to merge or install it first. The stop-blocked clause (PLAN:171) catches a missing command, so this fails closed. I could not read the Coordinator checkout to confirm which build it runs.
3. Task 7's stricter kept-copy rule (no commit-refused exemption) is flagged inside Task 7 (PLAN:127) but is absent from the owner-decision list at PLAN:27 that the Constraints promise to "flag for the owner". Note.

I found no new Blocking, Missing or Safety defect. The checks that held: `_check_root`, the `.gitignore` anchor at line 256 and the comment/negation lines at 83-85, the `main.py` registration anchor at 585-587, and the forbidden-verb test, which compares whole strings (test_probes_allowlist.py:563-572) against names the plan does not use.

## Position for the debate

- Keep DP-1 Blocking. Move V2's DP-3 Blocking down to Medium (INFERRED), and V2's DP-4 down to Medium. Hold DP-5 at Medium.
- DP-2 is real and V1 should concede it; Medium, with a note that the missing owner decision in PLAN:27 is the edit to make.
- DP-7 and DP-6 stand as V1 graded them (Medium).
- DP-8 and DP-9 are not Medium; DP-8 is a Note and DP-9 is an intended gate.
