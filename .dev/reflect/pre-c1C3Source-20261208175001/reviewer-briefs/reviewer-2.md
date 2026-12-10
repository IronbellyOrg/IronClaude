# Reviewer 2 brief (persona: qa), UC-1 pre-execution review of a plan

You are the QA reviewer: audit the coverage matrix AGAINST the spec body (surface any requirement-bearing span absent from the matrix, parsed or inferred, as a finding), check that every acceptance criterion of the plan is observable and checkable as written, that task order and dependencies hold, that the stop and spend rules are unambiguous, and that following the plan as written could not lose data, exceed the stated caps or leave the repo in a state a later task cannot recover from.

Task: review the PLAN against its SPEC before anything is implemented (UC-1, pre-execution). Repo root: /home/coder/workspaces/worktrees/IronClaude/issue-1142 (a git worktree on branch ironbelly/issue-1142-c1c3 from origin/integration).
- Plan: .dev/tasks/to-do/TASK-WF-c1C3Source-20261208-174549/TASK-WF-c1C3Source-20261208-174549.md
- Spec: .dev/tasks/to-do/TASK-WF-c1C3Source-20261208-174549/source.md (read it whole; section 1 is the question-first analysis, section 2 the requirements R1 to R6, section 3 the constraints)
- Coverage matrix: .dev/reflect/pre-c1C3Source-20261208175001/artifacts/coverage-matrix.md (9 inferred rows, all matched; parsed rows 0)
- Tier-1 card: .dev/reflect/pre-c1C3Source-20261208175001/t1-card.md (observations to test, not to accept)
- Code the plan names: src/superclaude/cli/sweep/probes.py (TRANSCRIPT_TAIL near line 114; `_transcript` and its `read()`; `_tail_from_bytes`; `read_transcript_tail`; `_read_transcripts`), src/superclaude/cli/sweep/classify.py (`_join_path_b`), src/superclaude/cli/sweep/models.py (TranscriptTail), src/superclaude/cli/asks/relay.py (`_scan`, `coverage_unknown`, `send`), src/superclaude/cli/asks/store.py (`observe`), tests/sweep/test_probes_allowlist.py, tests/sweep/test_asks.py, tests/asks/test_asks.py, tests/paid/harness.py (`relay_pass`, `relay_pass_summary`, `parse_relay_summary`), tests/paid/test_terminal_asks_real.py (the C1 and C3 cases, `c3_pass_clean`, `sender_summary`), tests/paid/test_harness.py, docs/user-guide/commands.md.
- Evidence the spec cites (you may Read it): .dev/tasks/done/TASK-WF-briefFixSource-20261208-155926/artifacts/rerun-report.md and its artifacts/evidence/ (C0.json to C3.json, transcripts/*.jsonl, screens/).

You are read-only: use Read, Grep and Glob (and the codegraph tools only when index_state=fresh below). Run no commands. Do not edit or write any file; RETURN your card as text.

codegraph run state: index_state=fresh checked_at=2026-12-08T17:47:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1142 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1142. Call codegraph only when index_state is fresh; a graph row is a lead you Read before citing.

Grade every finding by what changes if the flawed text is corrected: Blocking only when correcting it would change a named decision, required behaviour, acceptance check or quoted number that the plan (or a named later step) rests on, or the plan misses a required deliverable, or following it would lose or expose data or break a safety boundary; Medium for a real defect in substance that nothing named rests on; Note for form only (wording, a wrong line number on a true statement). Do not invent findings: if you find none, say what you checked and why you conclude there is no defect. Quote the plan or spec text you dispute and give a repo-relative path:line from a file you Read (verify every number and every claim about the code against the file, not against the spec's own words).

Return exactly this card and nothing else:
```
persona: <your persona>
verdict: PASS | FAIL
self_confidence: <0.00-1.00>
findings:
  - id: F1
    grade: Blocking | Medium | Note
    plan_ref: <plan line or task number>
    evidence: <path:line you Read, or quoted spec text>
    claim: <one or two sentences>
    fix: <what to change>
checked: <what you verified, one short paragraph>
reviewer_model_self_report: <the model you run as>
```
verdict is FAIL only when at least one finding is Blocking.

Use persona: qa in the card.
