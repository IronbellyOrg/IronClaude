persona: qa
model_class: opus
verdict: FAIL
confidence_self: 0.88
findings:
  - {id: F1, ruling: holds, grade: "Blocking (Decision)", claim: "tests/vcs/test_stage_plan_bulky_evidence.py:97 has a column-0 '@@ raw ' line and no header, so the new rule refuses it and Task 1's own check fails.", fix: "Task 1 changes the fixture to a valid summary."}
  - {id: F2, ruling: holds, grade: "Blocking (Safety)", claim: "Real token payloads also start with eyJ; cutting at the second one leaves two parts that secrets.py:50 never matches, so payload and signature are saved.", fix: "Cut at the earliest uncovered eyJ; require eyJ payloads in the tests (test_redaction.py:25 has a g payload)."}
  - {id: F3, ruling: holds, grade: "Blocking (Decision)", claim: "With an intact raw: line a named rerun is reused and never rewrites the file (spool.py:249,326; cli.py:288).", fix: "Repair by capturing without the two options; separate route for --from files."}
  - {id: F4, ruling: partly holds, grade: Medium, claim: "Only URL-safe base64 over the cap is affected, since + and / end a run (secrets.py:64).", fix: "Say that in the code comment."}
  - {id: F5, ruling: holds, grade: Medium, claim: "tests/skills/test_task_workspace_lifecycle.py:573 pins the command string.", fix: "Add options after --owner; list the test in Task 3."}
  - {id: F6, ruling: holds, grade: Medium, claim: "After the fallback, reuse is lost (spool.py:332-351, cli.py:255-268).", fix: "State it."}
  - {id: F7, ruling: holds, grade: Note, claim: "Only sanitize calls _pieces (secrets.py:207)."}
  - {id: F8, ruling: holds, grade: Note, claim: "A planning-style name is never checked (vcs_evidence.py:29,35)."}
  - {id: Q1, ruling: new, grade: "Blocking (Decision)", claim: "SKILL.md:145,158, refs/evidence.md:23-43, refs/retry.md:83 and refs/commit-step.md:150 still repair a refused file by --from move or copy; on a damaged summary that writes a valid header around the broken file, so the check passes and the real result is lost.", fix: "Repair section says H1 is never repaired by move or copy, only by capturing the original command again; the other three files defer to it; update plugin copies."}
  - {id: Q2, ruling: new, grade: Medium, claim: "Task 1 tests do not cover each sign separately, nor attempt-<k>.md and extras-<k>-<j>.md without a header (test_evidence_policy.py:155-166).", fix: "One refused row per sign and per always-checked name."}
coverage: "INF-001 to INF-011 all have a matching task."
