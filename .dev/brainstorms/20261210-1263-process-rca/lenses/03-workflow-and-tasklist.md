# Lens 03: workflow and tasklist granularity (issue 1263 process RCA)

Tags: V verified (opened), I inferred, U unverified, M missing. Plans: 980 = `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322`, 755 = `.../TASK-WF-remediationSourc-20261201-052014`, 1094 = `.../TASK-WF-planTheFixForIss-20261202-184542`.

## 1. Stage and scope

Source to phased tasklist, one pre-execution review, then execution. Files: `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (Waves 2-4, :73-95), `refs/00_mdtm_template_simple_task.md:9-23`, `refs/quality-gates.md:22-42`; `/sc:reflect --mode pre` (`sc-reflect-protocol/SKILL.md:39`, `refs/reviewer-spec.md`); the executor, which defines "final verification" (`sc-implement-protocol/refs/qa.md:309-311`, `refs/managed-workspace.md:44`).

## 2. Evidence reviewed

The three tasklists, ledgers and contracts in full; for 980 the decision record, the pre reflect (`.dev/reflect/pre-planTheFixForIss-20261202-175500/`), `artifacts/retries/T11/`, `artifacts/paid-run-1/summary.md`, `tests/paid/` and `e60c45170:tests/paid/`; for 755 `source.md`, its reflect report and `docs/developer-guide/orca-run-use-test*.md`; for 1094 its artifacts and its reflect report from `origin/integration`.

## 3. What this stage should have caught, and why that is fair

The stage's own text promised three things (all V):

- F1. Criteria "describe observable outcomes" (`00_mdtm_template_simple_task.md:11`) and "name the real callers and dependents" (`SKILL.md:77`); the automation session running `relay --send` is a real caller. A phase Checkpoint becomes "the last task's `Acceptance criteria:`" (`SKILL.md:75`).
- F2. Reflect UC-1 is "grounded in real code" and grades coverage and best-practice compliance (`sc-reflect-protocol/SKILL.md:3,39`).
- F3. The 980 source demanded a safety net independent of one session's memory and a test with real sessions; 755 Constraints line 23 claims "duties a coordinator can follow today".

Limit: no skill text promises fresh-session, unbound or several-Run scenarios (grep over `sc-workflow-protocol`, V). The fair claim is narrow: an entry point a plan ships is exercised as shipped, by the actor that runs it.

## 4. What it actually checked

980 plan (15 tasks, V):
- The relay command, ledger and installer have no task. `brainstorm-decision.md:59` says the plan "does not task" them; owner option A (:70), plus the hash pin, folded them into "named parts of existing tasks" (:72-77). The host is Task 11, "Make the sweep re-arm itself and make a lapsed sweep visible", with three criteria about a lapse line and a simulated expiry (tasklist lines 141-150).
- T11's ledger line lists 16 files including `src/superclaude/cli/asks/{relay,net,store,commands,__init__}.py` but `ac=T11.AC1,T11.AC2,T11.AC3` only (`progress.md:25`). Its reviewer was told to read the package "in full" (`retries/T11/prompt-1-1.md:9`); its one finding is a footer time. No criterion names `--run` or an unbound start.
- Task 13/14 criteria are overlay hashes, case names and "C1, C2, C4 and C6 pass": observable, but they grade a suite the plan designs, and none requires the production command line. At the 980 merge commit the pilot sender typed `superclaude asks relay --send --run {suite.run_id}` (`e60c45170:tests/paid/test_terminal_asks_real.py:150`) and the harness says "The relay shell is not bound to the Run ... `--run <id>` names the Run instead" (`harness.py:275-276`). The authors saw the unbound case and removed it from the test.
- A fresh session appeared once, pilot C0 (`brainstorm-decision.md:43`); it graded permission prompts and start time (`paid-run-1/summary.md`), not Run discovery.
- The 980 tasklist has no hit for fresh session, unbound or restart (grep), so the case had no home in T11, T13 or T14.

755 plan (4 tasks, V):
- Task 2 says "After every restart or resume the coordinator runs `run-current` first and rebinds to the project's existing Run with `run-use`" and names no lookup. Task 3's criteria are a phrase pin and a removal case. Constraint line 22 forbids any Orca call, so "if `run-list` shows exactly one Run" was never observed.
- A repo doc said otherwise: "A Run belongs to the runtime, not to a project" (`docs/developer-guide/orca-run-use-test.md:13`); the live `run-list` held 68 Runs (`orca-run-use-test-result.md:20`, commit `d5307d7af`, 2026-12-02 06:28Z), before the 980 plan began. The 980 reviewer brief hunks are contract and sweep files only.
- Task 4's criterion is that the file "names all six INV items": INV-003 (coordinator bound to no Run after a restart) is recorded, not resolved.
- Reflect: Tier 1 inline, "NOT run (low-effort session)", `coverage_pct: 1.0 (9 of 9 items)` (`artifacts/reflect/REPORT.md:5,21`), plan rows against the source's rule text only.

1094 plan (7 tasks, V):
- Task 2 is the only live probe (`run-current`, inbox, `worker-list`). Its first criterion accepts "or `not run` with a reason" (tasklist line 50); the session's guard blocked `orca`, all five rows say `not run` (`live-listing-fields.md:3,13-19`), and the ledger marks T2 `compliant`.
- Task 7 criterion 3 requires open points "as questions, not as decisions" (line 117); the artifact asks whether the Run is "guaranteed" bound at launch (`coder-launch-prompt-requirements.md`). The criterion rewards leaving it open.
- Its pre reflect (`origin/integration:.dev/reflect/pre-planthefixforiss-20261202-185500/REPORT.md`; the enrichment file lists it MISSING) was Tier 1 by "the same session that wrote the plan". Its M2 predicted Task 2 would record `not run` ("Medium, not blocking").

Reflect on 980 (V): the Tier 2 review ran about 17:54Z, before the decision record (about 20:50Z) created the relay and automation; re-reviews cover "changed lines plus prior blockers" and "The spec was not re-read" (`re-review-3.md:3,5`). The job's design therefore never met a plan review. No post-execution reflect exists for any of the three (`ls .dev/reflect`); `sc-implement-protocol/SKILL.md:219` says `/sc:reflect` is not a required step.

## 5. Why it missed (causal chain)

- C1 (V text, I effect). Template line 18 and `quality-gates.md:22` ban a verification-only final task and hand "final whole-plan verification" to the executor, whose FINAL reads plan, ledger, files and logs and runs nothing (`qa.md:311`). A weak cause: 980 got an end-to-end task (Task 14) because the issue demanded it. The effect is on 755 and 1094, where no task owned the interaction with the relay.
- C2 (V). Criteria check artifacts in the diff (phrase present, file exists, tests pass), never the actor's start state; 755 Task 3 and 1094 Tasks 5-6 are wording pins.
- C3 (V text, I effect). Sizing is "by blast radius: a symbol with many dependents gets its own task" (`SKILL.md:77`); a new package has no dependents. With the hash pin (`managed-workspace.md:44`) and no add-task path (grep of `sc-implement-protocol/SKILL.md`), 980's largest component entered as an unreviewed part of a mis-titled task.
- C4 (V). UC-1 reviewers are read-only and "audit supplied evidence only" (`reviewer-spec.md:9-15`): the spec plus hunks of files the plan names. A doc the plan does not name (68 host-wide Runs) is outside their input.
- C5 (V). Reflect was independent only for 980; 755 and 1094 got same-session Tier 1 checks, and reflect is advisory (`SKILL.md:95`).
- C6 (V for the deferrals, U for the 755 test content). Each plan deferred the unbound case elsewhere: 755 to Task 4's pending items (INV-003) and a restart test that, per the enrichment file, used plain shell workers (U); 1094 to the Coder owner (Task 7); 980 to `--run` in the harness. No step makes anyone own "which Run does a session with no binding use" (M).

## 6. Deficient characteristics

Never asked:
- N1 (I). No template field or gate asks for the start state of the actor that runs a new or changed command.
- N2 (I). No Wave 1 step lists the actors and entry points a plan touches (the automation session, `net.PROMPT`).
- N3 (V). No path to add a task after the first `T<id>: start`; added scope hides in existing tasks.
- N4 (V). The size rule counts dependents of existing symbols, so new components weigh zero.
- N5 (I). UC-1 gets no runtime-facts input and UC-2 is not required.
- N6 (V). 755's troubleshoot verdict `not_applicable` (`source.md:35-37`, "no runtime ... boundary") is never read by `sc-workflow-protocol` (grep "hardening": 0).

Asked and got wrong (V): A1, 980 C0 designed as a fresh-session case, then given `--run`. A2, 1094 T2 accepts `not run` and T7 keeps a question a question. A3, 755 coverage graded 1.0 on plan-versus-spec text. A4, 755 line 23 asserts followability no task tests.

"Granular": the skills never define it (grep, 0 hits, V). In practice one file or component and one pytest criterion per task (V). For the relay it went the wrong way: 15 tasks for sweep, contract and wording, none for the package that moves asks.

## 7. Refactor proposals (ranked)

Template question: line 18 is a weak cause (C1); lifting it alone would not have helped 755 or 1094, but a narrow carve-out belongs in P1.

**P1. Start-state criterion gate, plus a carve-out in template line 18.**
- Change: in `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` (Full list), a task whose delivery files add or change a CLI verb, automation prompt, hook or agent-followed rule needs, in it or a named later task, a criterion with a `Start state:` clause from a fixed list (fresh session, restarted, no Run bound, several Runs, several projects) and an evidence file. Amend `refs/00_mdtm_template_simple_task.md:18`: a final task running the shipped command unchanged in that state is delivery evidence, not "verification-only". Re-run the check at archive time over `artifacts/*decision*.md` (covers N3).
- Cost: one gate paragraph, one sentence, a small script. Risk: a pasted `Start state: normal`; the fixed list and evidence file limit it.
- Replay test (I, not run): extract `superclaude <group> <verb>` and `orca orchestration <verb>` strings from each plan and its `artifacts/*decision*.md`; each must appear in a criterion with `Start state:`. 980: `superclaude asks relay` is at `brainstorm-decision.md:59,76`, in no criterion: FAIL. 755 Task 2 and 1094 Task 3 name `run-current`, no clause: FAIL.

**P2. Reflect UC-1 actor table with runtime-facts input.**
- Change: in the Wave 4 pre-check (`sc-workflow-protocol/SKILL.md:89`) and the qa brief of `sc-reflect-protocol/refs/reviewer-spec.md`, require a table per agent-run command or rule: actor, how it starts (cite the launcher line), binding at that moment, the line where it obtains it. An empty or uncited cell is Blocking. Add `docs/developer-guide/*orca*` as a hunk when the plan names `orca`; require Tier 2.
- Cost: medium. Risk: model-judged filler; the cited-line rule limits it.
- Replay test (I): run it on the 755 and 1094 plans. 755 Task 2 (coordinator after restart, binding none, no source line) and 1094 Task 3 (filter by `run-current`, no source) both give Blocking.

**P3. Added scope gets ledger parts and criteria.**
- Change: `sc-implement-protocol/refs/ledger.md`: a `Ruling:` that adds scope appends `part=<name> ac=<ids>` lines; the validator rejects a `complete` line whose `files=` has a new package no part covers; the reviewer prompt gets those criteria. Cost medium (grammar change); risk: ceremony.
- Replay test (I): validate 980 `progress.md`; line 25 lists `cli/asks/relay.py` under `ac=T11.AC1-3` only: FAIL.

**P4. Real-suite tasks list harness divergences.**
- Change: workflow template comment: a task building a live suite lists each flag or argument the harness sets that production does not, with one case (or a free collect-only assertion) where each is absent. Cost low; narrow.
- Replay test (I): 980 Task 13 criteria (tasklist lines 171-177) list no divergence while the harness adds `--run` (`e60c45170:tests/paid/harness.py:371,377`): FAIL.

## 8. Open questions and what I could not verify

- U: whether the T11 reviewer opened `relay.py`; reviewer-2's brief (hunk list verified for reviewer 1 only); whether 755's restart test (PR #1063) saw a session with no Run; whether the C5 PASS in PR #1257 used `--run`; whether an Orca automation session inherits a Run binding (outside the repo).
- V: template line 18 is unchanged since 2026-10-17 (`git log -S`); other SKILL.md lines were not checked by commit.
- M: no criterion in any plan names an unbound or fresh start state; no post-execution reflect for any of the three; no owner for the cross-plan question (C6).
- Correction to the enrichment file: the 1094 pre reflect exists on `origin/integration` (Tier 1, same-session), not in this checkout.

