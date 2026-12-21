# Reviewer 3 card (persona refactorer, model class opus). Saved by the orchestrator on receipt (HTML escapes turned back into plain characters; PKG = .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-224049).
reviewer: 3
persona: refactorer
model_class: opus
verdict: FAIL
calibration_hint: 0.7
findings:
  - id: R3-1
    grade: Blocking
    blocking_reason: Decision
    claim: >
      One of Task 3's acceptance checks cannot be run in the order the plan sets. The check
      says "Run against the code before Tasks 1 and 2, the None cases fail". Task 3 depends on
      Task 2, so by the time Task 3 runs, both code fixes are already in place. No step keeps
      or restores the old code. The only ways to show the old behaviour are to revert
      classify.py, stash it, or open a temporary checkout. The plan authorizes none of these,
      and the project rules restrict stash and worktree use. As written, the person running
      the plan must either skip the check without evidence or change files outside the plan.
      The claim itself is true: probe_before.txt shows all nine of those rows as frozen before
      the fix. So the problem is only that the check cannot be run, not that the expected
      result is wrong.
    evidence:
      - PKG/TASK-WF-remediationSourc-20261220-224049.md:62
      - PKG/TASK-WF-remediationSourc-20261220-224049.md:68
      - .dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_before.txt:1-12
    consequence_if_corrected: >
      The Task 3 acceptance check changes from a run nobody can perform to evidence that
      already exists, or the order changes so the tests are written before the fix.
      Affected action: the Task 3 compliance check in /sc:implement.
    suggested_fix: >
      Option 1: reword the bullet to "the None cases correspond to rows that
      probe_before.txt shows as policy=frozen before the fix; against the current code
      `uv run pytest ... -k test_policy_of_follows_the_contract_freeze_exemption` passes".
      Option 2: move Tasks 3 and 4 ahead of Tasks 1 and 2, with an expected-fail run recorded
      in ./artifacts/.
  - id: R3-2
    grade: Medium
    blocking_reason: null
    claim: >
      Task 5's second test gives no file path for D2's contract. The contract() helper's
      default path is /sweep-root/.dev/reports/run/return-contract.yaml. The code that
      matches contracts to rows (_contract_for) only attaches a contract through the folder
      named after --report-dir, the path named in the brief text, or, when a worktree has
      exactly one row, a contract found under that worktree. Here /w1 has two rows (D1 and
      D2), so the last route is closed. If D2's contract is not placed at
      /w1/.dev/reports/run2/return-contract.yaml, D2 gets no contract, its policy is None,
      and the "D2 frozen" assertion fails. The person running the plan would notice and
      repair it, but the task does not stand on its own here.
    evidence:
      - PKG/TASK-WF-remediationSourc-20261220-224049.md:92
      - tests/sweep/test_classify.py:154-159
      - src/superclaude/cli/sweep/classify.py:723-742
    consequence_if_corrected: Task 5's second test can be written from the task text alone.
    suggested_fix: >
      State that D2's contract has path="/w1/.dev/reports/run2/return-contract.yaml".
  - id: R3-3
    grade: Medium
    blocking_reason: null
    claim: >
      The rule "compare whole codes, never match by substring" has no test to enforce it.
      All the new cases use the four exact codes, or freezing codes that share no part with
      them. A substring or prefix version of the `refused` check would pass every planned
      case, for example `any(r in text for r in _REFUSAL_CODES)` over the raw reason text.
      The plan does spell out the equality form, which lowers the risk, so this is a gap in
      the tests rather than a design fault.
    evidence:
      - PKG/TASK-WF-remediationSourc-20261220-224049.md:20
      - PKG/TASK-WF-remediationSourc-20261220-224049.md:64
      - src/superclaude/cli/sweep/classify.py:109
    consequence_if_corrected: A substring implementation would fail a test.
    suggested_fix: >
      Add one near-miss case to Task 3 that must stay frozen, for example a failed record
      with reason "E-NO-SOURCES" or "E-LEGACY-X". The token pattern reads either one as a
      single code that is not in the exempt list.
checked:
  - >
    The design is the smallest correct change. The list of four exempt codes lives in one
    place (_REFUSAL_CODES). Both _freeze_codes and the `refused` check read that constant,
    so there is no second copy of the list to drift. The blocked branch cannot be derived
    from _freeze_codes alone. An empty _freeze_codes result cannot tell "no code at all"
    apart from "only E-RESUME-NEEDED". So any derivation such as `implement and not
    _stop_codes` would stop freezing a blocked /sc:implement record that names only
    E-RESUME-NEEDED, which the plan pins as frozen (Task 3, line 64). A shared helper
    `_refused()` would have one caller and adds nothing. (classify.py:104-105, 184-190, 533-539; plan:47, 64)
  - >
    Every line number and symbol cited exists in the current code: _RULING_HALT_CODES at :105, _freeze_codes at
    :189-190, the rule-4 block at :304-311 with its _freeze_codes call at :305, the policy_of other_codes line at
    :533, its failed branch at :534-535 and its blocked branch at :536-539.
  - >
    _freeze_codes is called only by _rule_waiting_signal, policy_of and the read-only probe (codegraph callers).
    policy_of is called by classify_all, test_report.py:209 and the tests. No existing test under tests/sweep uses
    any of the four codes (grep returned no match), so Task 1 alone keeps the existing suite green.
  - >
    The rows Task 2's acceptance names all exist in the probe: the four failed rows, blocked E-PLAN-NOT-REVIEWED,
    blocked E-NO-SOURCE, E-NO-RULING, failed and blocked E-HALT-QA, E-NO-SOURCE E-QA-FAIL, E-RESUME-NEEDED, and
    blocked with no code (probe_policy.py:44-57). The planned command uses -p no:cacheprovider, so it writes no
    pytest cache.
  - >
    The case counts in Task 3 are right: 9 cases expect None and 8 expect frozen. Every expected value matches the
    planned code, including the E-RESUME-NEEDED case and the case where E-PLAN-NOT-REVIEWED is named only in
    blocked_question (_stop_codes reads reason and blocked_question, classify.py:185).
  - >
    Task 4's second test works as described. A failed row with E-NO-SOURCE E-QA-FAIL and no Orca row reaches rule
    4, its freeze codes come out as ('E-QA-FAIL',), and the evidence starts with "frozen plan" (classify.py:304-311).
  - >
    Task 5's first test works as described. wtree() defaults frozen=None, and _prepare_worktrees keeps the existing
    value when the path is not in the frozen set (test_classify.py:2055; classify.py:1015).
  - >
    Tests sit beside the right existing tests and use the existing helpers: row, contract, make_ctx, orca, run,
    sweep_input, wtree, by_id and UNKNOWN (test_classify.py:137-175, 246-261, 444-462, 2045-2058, 2207-2230).
  - >
    Order and size: each task is small and can be reviewed alone. No task only verifies. The dependencies are
    correct: Task 3 needs Task 2 for the blocked cases; Task 4 needs only Task 1, because rule 4 handles failed
    records only; Task 5 needs only Task 1 for its tests and waits for Tasks 3 and 4 only so the final suite runs last.
  - >
    Nothing off-limits is touched. The constraints exclude WORKER-CONTRACT.md, report.py, contract.py, models.py,
    coord_watch, observe and the docs, and no task edits any of them (plan:19). The probe artifacts are left
    unedited (plan:22).
  - Not run by the reviewer: make lint and the probe, so whether the repository already has lint errors is unknown.
reviewer_model_self_report: Claude, running as claude-gw-tier1a (Opus class)
