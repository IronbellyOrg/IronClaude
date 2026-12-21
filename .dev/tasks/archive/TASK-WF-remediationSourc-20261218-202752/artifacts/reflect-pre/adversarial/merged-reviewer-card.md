<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 2 (reviewer 2, qa) -->
<!-- Merge date: 2026-12-18 -->

# Merged reviewer card: second plan for issue 1452 (pre-execution review, Tier 2)

- Verdict: FAIL, because 2 Blocking findings (M1, M2) remain in the plan.
- Counts: Blocking 2, Medium 4, Note 4 (findings M1 to M10).
- Merge basis: variant 2 (reviewer 2, qa lens, opus class) as the base; incorporated from variant 1 (reviewer 1, analyzer lens, haiku class) its F1 (the diff is not counted again after Task 5), from the Round 2.5 invariant probe the items INV-003 to INV-007, INV-009, INV-012 and INV-013, and from the Tier 1 card (`reflection-card-t1.md`) its F2, F4 and F5. Dropped: variant 2 F7 (the coverage matrix is the review's own artifact, not a plan defect); the reviewers' self-reported model names are telemetry only.
- Path shorthand: `plan:N` is line N of `.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md`; `spec:N` is line N of `.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md`. The `evidence` lists below use full repo-relative paths, and absolute paths for the installed files under `/home/coder/.claude/`.
- Field `verified_by_orchestrator`: true means the merge step re-read every cited line in this run and each says what the claim says; partly means some cited facts were re-read and the rest come from a reviewer, the probe or an orchestrator check that was not repeated; false means not verified. Field `unverified_lead` is true when the claim rests on a reading that nobody traced at runtime.
- Limitations: no reviewer, probe or evaluator ran a test or a build; the probe agent and the orchestrator ran read-only git commands only (their results are quoted in M5). M6, the cap-estimate part of M10 (the guess that the real diff is above 460 to 530 lines) and INV-004 (all five tasks end in one uncommitted tree, part of M2) are unverified leads. Every file:line kept below was re-read in this merge and confirmed. Facts without a file:line were not repeated here and are quoted from the probe or the orchestrator: the `git rev-list` counts (245, 248) and the 4,425-line size of `.dev/issues/1452/` in M5, and the 31-test line-size extrapolation in M10.

```yaml merged-findings
# <!-- Source: variant-1 F1 and variant-2 F1 (same finding, restructured into one); refactor-plan Change #1 -->
- id: M1
  grade: Blocking
  basis: Decision
  claim: >-
    plan:112 counts the diff after Task 4 and keeps Task 5 in the same pull request when the
    sum is under 400; nothing counts again after Task 5 (plan:132), so the total can pass 400
    and break the source check "The diff stays under 400 changed lines" (spec:41). The plan
    followed the earlier review's M4 (spec:71, "decides the split before the decision-ledger
    guard task starts") word for word, and M4 conflicts with spec:41; plan:23 repeats the stale
    rule ("decides before Task 5 starts").
  evidence:
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:23"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:112"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:132"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md:41"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md:71"
  consequence: |-
    The diff is counted once, after Task 5, and the plan says spec:41 overrides M4. Single fix,
    shared with M2 (M2 adds the fourth Edit). Apply these three Edit calls to the plan file:

    Edit 1 (plan:23, last sentence of the Size rule bullet).
    old_string: The closing acceptance of Task 4 counts the lines and decides before Task 5 starts.
    new_string: The closing acceptance of Task 5 counts the whole diff of all five tasks once and writes the count to ./artifacts/diff-count.md; the delivery rule below acts on that count after the executor has finished. Source line 41 overrides the earlier review's M4 (source line 71), which put the count before Task 5.

    Edit 2 (plan:112, remove the split rule from Task 4's closing acceptance; the new_string is empty, and the old_string includes the end-of-line break after the sentence).
    old_string: - Count the diff: add the added and deleted lines of the numstat view of the diff against the integration branch for every file outside .dev/tasks. If the sum reaches 400, Task 5 goes to a second pull request and the first pull request description says so; otherwise Task 5 stays in this one.
    new_string: (empty)

    Edit 3 (plan:132, Task 5's closing acceptance gets the one count).
    old_string: - Run uv run pytest tests/asks -q, then make test, make lint and make verify-sync; all pass, and the changed files outside .dev/tasks are all named in this plan.
    new_string: the same line, then a new line: - Count the whole diff of Tasks 1 to 5 by the count rule of the Size rule constraint and write the number to ./artifacts/diff-count.md. This step only records the count; it moves, restores and opens nothing.

    After these edits one rule remains: one count, after Task 5, written to ./artifacts/diff-count.md (task-owned evidence belongs under ./artifacts). The count rule itself (base and pathspec) is changed by M5.
  source: "variant-1 F1; variant-2 F1; debate-round-2-v2 (spec:41 overrides M4); refactor-plan Change #1"
  verified_by_orchestrator: true
  unverified_lead: false
# <!-- Source: variant-2 F2 with invariant-probe INV-003, INV-004, INV-005, INV-013; refactor-plan Change #2 -->
- id: M2
  grade: Blocking
  basis: Missing
  claim: >-
    plan:112 says a split happens but no step carries it out: the executor runs every task in
    order on a plan that is frozen after the first task starts and archives only when every task
    is complete (managed-workspace.md:44-48), so Task 5 cannot be deferred, and a restore step
    placed inside Task 5's acceptance would fail the final review of that task
    (managed-workspace.md:55, :70; INV-003). Also missing: a remedy when the first pull request
    alone reaches 400 (INV-005), and a base for the second pull request (it needs Task 1's
    `_marker_key`, so basing it on integration would fail, INV-013). The reading that all five
    tasks end in one uncommitted tree (commit-step.md:3, INV-004) is an unverified lead and
    does not carry the grade.
  evidence:
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:112"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:119"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:121"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:130"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md:41"
    - "/home/coder/.claude/skills/sc-implement-protocol/refs/managed-workspace.md:44"
    - "/home/coder/.claude/skills/sc-implement-protocol/refs/managed-workspace.md:48"
    - "/home/coder/.claude/skills/sc-implement-protocol/refs/managed-workspace.md:55"
    - "/home/coder/.claude/skills/sc-implement-protocol/refs/managed-workspace.md:70"
    - "/home/coder/.claude/skills/sc-implement-protocol/refs/commit-step.md:3"
    - "/home/coder/.claude/skills/sc-pr-submit-protocol/SKILL.md:234"
  consequence: |-
    The split becomes a delivery rule in the Constraints, run by the worker after the executor
    finishes; it is not a task and sits in no acceptance check. Single fix, shared with M1; apply
    it after M1's three Edit calls.

    Edit 4 (insert a new Constraints bullet between the Size rule bullet (plan:23) and the Phase numbering bullet (plan:24)).
    old_string: - Phase numbering: the source calls
    new_string: the new bullet below, then a line break, then the same old_string text unchanged.

    The new bullet:
    - Delivery rule (run by the worker after the executor has finished and archived the package; it is not a task and sits in no acceptance check): read the count in `./artifacts/diff-count.md`. Under 400: open one pull request. At 400 or more: split by file. The first pull request holds every changed file except src/superclaude/cli/asks/decision_ingest.py and tests/asks/test_decision_cursor.py. The second holds those two files and is based on the first branch, not on integration, because Task 5 imports `_marker_key` of Task 1. Each pull request is counted against its own base with the count rule above; if the first pull request alone reaches 400, the worker stops and reports the count to the coordinator instead of opening it. The executor commits nothing unless asked, so all five tasks end in one uncommitted tree: the worker builds the first branch from it without the two Task 5 files, reruns make test, make lint and make verify-sync there, and only then opens the first pull request. Both descriptions carry the split notice and the phase numbering above.

    No task text changes; Task 5's "Depends on: Task 4" (plan:119) stays.
  source: "variant-2 F2; invariant-probe INV-003, INV-004, INV-005, INV-013; debate-round-2-v1 (variant 1 withdraws Note, accepts Blocking Missing); debate-round-2-v2 (the five additions); refactor-plan Change #2"
  verified_by_orchestrator: partly
  unverified_lead: false
# <!-- Source: variant-2 F3 (grade kept; citation plan line 198 replaced by plan:84 and plan:132); refactor-plan Change #3 -->
- id: M3
  grade: Medium
  basis: null
  claim: >-
    The constraint at plan:25 says new tests are run by their ids, but only Task 4 does it
    (plan:111). Tasks 1, 2, 3 and 5 run whole folders with -q (plan:52, plan:73, plan:84,
    plan:132), and "every test that passed before still passes, apart from the rewritten one"
    (plan:52) holds even when a new test is missing or the rewritten repair test fails; this
    repeats the earlier review's M12 (spec:79).
  evidence:
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:25"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:52"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:73"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:84"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:111"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:132"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md:79"
  consequence: >-
    In the run step of Task 1 (plan:52), Task 2 (plan:73), Task 3 (plan:84) and Task 5 (plan:132),
    add a run with -v of the files that hold the new tests and the requirement that each new test
    id named in that task is listed as passed; for Task 1 this includes the rewritten
    test_a_repair_links_to_the_latest_of_many_identical_failing_asks. The behaviour bullets of each
    task already state the results, so no outcome changes.
  source: "variant-2 F3"
  verified_by_orchestrator: true
  unverified_lead: false
# <!-- Source: variant-2 F4 with invariant-probe INV-012; refactor-plan Change #4 -->
- id: M4
  grade: Medium
  basis: null
  claim: >-
    Task 4's sweep-payload test (plan:104) goes in tests/asks/test_asks.py but is told to use the
    fixture of tests/sweep/test_relay_contract.py lines 46 to 97. That fixture needs `sweep_root`,
    `patch_orca`, `patch_git` and `fixed_now` (test_relay_contract.py:47), defined only in
    tests/sweep/conftest.py (lines 112, 160, 170, 358), and the autouse fixtures at conftest.py:22
    and :45 would not apply under tests/asks; the fixture also hard-codes the record time to 10
    minutes before now (test_relay_contract.py:71), so a 73-hour-old transcript needs a variant.
  evidence:
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:104"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:111"
    - "tests/sweep/test_relay_contract.py:47"
    - "tests/sweep/test_relay_contract.py:71"
    - "tests/sweep/conftest.py:22"
    - "tests/sweep/conftest.py:45"
    - "tests/sweep/conftest.py:112"
    - "tests/sweep/conftest.py:160"
    - "tests/sweep/conftest.py:170"
    - "tests/sweep/conftest.py:358"
  consequence: >-
    Task 4 (plan:104) puts test_stale_transcript_older_than_72_hours_from_a_real_sweep_payload_is_not_relayed
    in tests/sweep/test_relay_contract.py (already on the file list), with a fixture variant that
    sets the last activity 73 hours before now. The "ten tests" of plan:111 become nine in
    tests/asks/test_asks.py plus this one, so the run step of plan:111 also runs and checks that
    one test by id in tests/sweep/test_relay_contract.py.
  source: "variant-2 F4; invariant-probe INV-012"
  verified_by_orchestrator: true
  unverified_lead: false
# <!-- Source: invariant-probe INV-006 and INV-007 with reflection-card-t1 F4; refactor-plan Change #5 -->
- id: M5
  grade: Medium
  basis: null
  claim: >-
    The count has no unambiguous base or pathspec. "The integration branch" (plan:112) can mean
    the local `integration` branch, which the probe found 245 commits behind `origin/integration`
    (the orchestrator's check printed 248), and spec:41 exempts only `.dev/tasks` while
    `.dev/issues/1452/` (about 4,425 lines, untracked) lies outside it.
  evidence:
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:23"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:112"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md:41"
  consequence: |-
    The count rule is stated once, in the Size rule constraint (plan:23), and the count step that
    M1 puts in Task 5 uses it. Edit plan:23:
    old_string: the diff stays under 400 changed lines, deleted lines included, not counting files under .dev/tasks.
    new_string: the diff stays under 400 changed lines, deleted lines included. The count rule: add the added and deleted lines printed by `git diff --numstat origin/integration -- . ':(exclude).dev'`. The base is `origin/integration`, never the local `integration` branch, which can be far behind it. Everything under `.dev` is left out because the plan package and the issue records (for example `.dev/issues/1452/`) are never part of the code change; the source exempts only `.dev/tasks` (source line 41), and this plan widens that to `.dev` for that reason.
    The M1 edits touch other sentences of the same bullet, so the three edits do not overlap.
  source: "invariant-probe INV-006, INV-007; reflection-card-t1 F4"
  verified_by_orchestrator: partly
  unverified_lead: false
# <!-- Source: reflection-card-t1 F5 (calibrator's missing risk); refactor-plan Change #6 -->
- id: M6
  grade: Medium
  basis: null
  claim: >-
    The merge keeps the earliest copy, so the surviving ask keeps that copy's `record_ts` and
    `moved_on`; the report ages an ask from `record_ts` (report.py:345-350) and the detector sets
    `moved_on` for any copy that has a later assistant record (sweep/asks.py:110). This is an
    unverified lead: it was read from the code lines and not traced at runtime.
  evidence:
    - "src/superclaude/cli/sweep/report.py:345"
    - "src/superclaude/cli/sweep/report.py:350"
    - "src/superclaude/cli/sweep/asks.py:110"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:26"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:35"
  consequence: >-
    Task 1's five-copy test (plan:35) also asserts the `record_ts` of the earliest copy, and the
    pull request description duties (plan:26) add one limit that names the aging of a merged ask
    from the earliest copy's `record_ts`.
  source: "reflection-card-t1 F5"
  verified_by_orchestrator: partly
  unverified_lead: true
# <!-- Source: variant-2 F5 (regraded Medium to Note in the debate) with reflection-card-t1 F1; refactor-plan Change #7, M7 -->
- id: M7
  grade: Note
  basis: null
  claim: >-
    `_marker_key(ask)` takes an ask (it reads `ask.question` through `_block_text`,
    sweep/asks.py:153-157) but Task 5 compares plain dictionary views whose question is the
    key "question" (decision_ingest.py:818-820); plan:121 leaves the signature to the
    implementer, although it already tells them to read `_block_text`.
  evidence:
    - "src/superclaude/cli/sweep/asks.py:153"
    - "src/superclaude/cli/sweep/asks.py:157"
    - "src/superclaude/cli/asks/decision_ingest.py:818"
    - "src/superclaude/cli/asks/decision_ingest.py:820"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:32"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:121"
  consequence: >-
    Task 1 (plan:32) defines the key over the question text, and Task 5 (plan:121) calls it with
    the view's "question" value. Nothing else changes.
  source: "variant-2 F5; reflection-card-t1 F1; debate-round-2-v2 (conceded to Note)"
  verified_by_orchestrator: true
  unverified_lead: false
# <!-- Source: variant-2 F6 (regraded Medium to Note in the debate); refactor-plan Change #7, M8 -->
- id: M8
  grade: Note
  basis: null
  claim: >-
    The pull request description duties at plan:26 leave out limits M18 (the owner's ruling says a
    question "may still be re-asked", while the plan targets one relay message) and M21 (the guard
    and `_settle` treat a question-mark reply differently) of the first review; spec:83-86 lists
    them as notes to take when cheap. M21 appears only as a code comment in Task 5 (plan:121).
  evidence:
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:26"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:121"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md:83"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md:86"
    - ".dev/tasks/archive/TASK-WF-remediationSourc-20261218-194539/artifacts/reflect-pre/adversarial/merged-reviewer-card.md:332"
    - ".dev/tasks/archive/TASK-WF-remediationSourc-20261218-194539/artifacts/reflect-pre/adversarial/merged-reviewer-card.md:381"
  consequence: >-
    Two more sentences in the "known limits" of the pull request description duties at plan:26,
    one for M18 and one for M21; no task changes.
  source: "variant-2 F6; debate-round-2-v2 (conceded to Note)"
  verified_by_orchestrator: true
  unverified_lead: false
# <!-- Source: variant-2 F8; refactor-plan Change #7, M9 -->
- id: M9
  grade: Note
  basis: null
  claim: >-
    Two test descriptions leave out a condition they need. The repair-link test (plan:44) needs a
    refusal record between the two copies, because `_annotate` links a repair only across a
    refusal (sweep/asks.py:656); the five-copy relay test (plan:103) must turn the evidence
    objects into payload dictionaries carrying `project_key` or an `orca:` row id, or
    `own_project_asks` drops them (relay.py:181-187).
  evidence:
    - "src/superclaude/cli/sweep/asks.py:656"
    - "src/superclaude/cli/asks/relay.py:181"
    - "src/superclaude/cli/asks/relay.py:187"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:44"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:103"
  consequence: >-
    Task 1 (plan:44) adds "with a refusal record between the two copies" to the repair-link test,
    and Task 4 (plan:103) adds how the payload dictionaries get their `project_key` or `orca:` row
    id; no behaviour changes.
  source: "variant-2 F8"
  verified_by_orchestrator: true
  unverified_lead: false
# <!-- Source: reflection-card-t1 F2 with invariant-probe INV-009; refactor-plan Change #7, M10 -->
- id: M10
  grade: Note
  basis: null
  claim: >-
    The estimate "460 to 530 lines" (plan:23) has no recorded basis (spec:9 says 410 to 470 before
    the new tests) and is probably low, because the plan holds about 31 new tests (11, 6, 0, 10 and
    4 in Tasks 1 to 5); the size of those tests per test is the probe's extrapolation and was not
    measured. The size rule does not depend on the estimate.
  evidence:
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md:23"
    - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md:9"
  consequence: >-
    When plan:23 is rewritten for M1 and M5, the 460 to 530 figure is either given its basis or
    marked as an unmeasured guess; no task changes, because the count after Task 5 (M1) decides
    the split, not the estimate.
  source: "reflection-card-t1 F2; invariant-probe INV-009"
  verified_by_orchestrator: partly
  unverified_lead: true
```
