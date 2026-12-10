reviewer: 2
persona: qa
model_class: opus             # slot resolved to claude-gw-tier1a
model: claude-gw-tier1a
reviewer_model_self_report: claude-gw-tier1a
verdict: FAIL
findings:
  - id: R2-F1
    grade: "Blocking (Safety: the Task 1 and Task 4 CLI tests write into the developer's real run ledger)"
    claim: "Task 1 says --ledger means nothing outside tmp_path is written. --ledger only moves the ask ledger. The run ledger path is always run_ledger.ledger_path(None) (SUPERCLAUDE_RUN_LEDGER, or XDG_STATE_HOME / ~/.local/state/superclaude/run-ledger.json). On a complete scan send and check call record_scan on that path, which writes last_scan_at into an existing file. net-status reads that value to decide whether the safety net lapsed, so a test run can hide a real lapse. tests/asks/ has no conftest; tests/sweep/conftest.py:49,188 isolates it."
    evidence: ["plan:30,34,87", "commands.py:51,83", "relay.py:233-234", "ledger.py:388,402-408,538-550", "tests/asks/test_asks.py:44-56"]
    if_corrected: "Task 1 and the shared fixture for Task 4 set SUPERCLAUDE_RUN_LEDGER (or HOME and XDG_STATE_HOME) under tmp_path; the acceptance line checks the real ledger is untouched."
  - id: R2-F2
    grade: "Blocking (Missing: the p5 validation step)"
    claim: "No task runs the default suite or whole-repo make lint, and nothing records unrelated failures."
    evidence: ["source.md:16", "plan:72,93-94,108-111"]
    if_corrected: "Add the default suite and make lint to Task 5's acceptance criteria, output under ./artifacts/."
  - id: R2-F3
    grade: "Medium"
    claim: "Task 5's new restart lookup (find the Run by COORD-<RepoName> prefix, then run-use) is not reconciled with the existing bullet that says several listed Runs with none bound means stop and report. It never says what to do on zero or several prefix matches."
    evidence: ["WORKER-CONTRACT.md:102-103", "plan:102"]
    if_corrected: "Say which rule wins on restart and give the outcome for zero or several matches (stop and report)."
  - id: R2-F4
    grade: "Medium"
    claim: "The Constraint says Orca is reached only through orca_runner, but Task 3 calls probes.bind_run, which uses its own subprocess seam; bind_run raises one BindingError for both 'no Run bound' and 'Orca unavailable'."
    evidence: ["plan:20 vs :64", "probes.py:290-292,472-482"]
    if_corrected: "Reword the Constraint to allow probes.bind_run and state what an unavailable binding call does."
  - id: R2-F5
    grade: "Medium"
    claim: "Task 1's sweep recorder returns a payload whose scope.runs always holds the one matching id, so delivery passes even when the wrong or no id reaches the sweep; Task 4's same-id check is weak in the same way."
    evidence: ["plan:30,85", "relay.py:128-132"]
    if_corrected: "The recorder returns several Runs without the id and only the given id with it."
  - id: R2-F6
    grade: "Medium"
    claim: "Task 4's boundary mutation check leaves no artifact."
    evidence: ["plan:92"]
    if_corrected: "Save the failing output under ./artifacts/t4-boundary-mutation.log."
  - id: R2-F7
    grade: "Note"
    claim: "Spec spans source.md:35, :41 and :44 have no INF row; the plan covers each in substance."
    evidence: ["source.md:35,41,44", "plan:20,22,88,93"]
    if_corrected: "Matrix completeness only."
  - id: R2-F8
    grade: "Note"
    claim: "Task 5's .claude status check can never fail, 'near 300 changed lines' has no threshold, and Task 5 has no Depends on line."
    evidence: ["plan:110-111,98-100"]
    if_corrected: "Wording and ordering only."
