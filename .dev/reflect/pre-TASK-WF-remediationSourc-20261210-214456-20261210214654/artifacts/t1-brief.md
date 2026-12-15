# Tier 1 reflection brief (Wave 1C, UC-1 pre-execution)

You are the Tier 1 reviewer of a PROPOSED plan before anyone runs it. Read-only: never edit, write, move or delete a file, never run git or a shell command. Return your card as text; the orchestrator saves it.

## Inputs (Read them)

- Spec (driving source): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md
- Plan under review: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md
- Design the spec says the plan must follow (its "Amendment" section overrides the parts above it; its relay-job parts are out of scope here): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md
- Why the scope was narrowed (re-measure on integration code): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/recheck-integration.md
- Coverage matrix (spec requirement -> task): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reflect/pre-TASK-WF-remediationSourc-20261210-214456-20261210214654/artifacts/coverage.yaml
- CODE OF RECORD: the plan targets origin/integration commit f4aa02101, and every line number in it is an integration line. This checkout is older and differs (for example relay.py and probes.py). Read the integration copy, exported verbatim to /tmp/integ-src: /tmp/integ-src/src/superclaude/cli/sweep/{models,probes,classify,report}.py, /tmp/integ-src/src/superclaude/cli/asks/{store,relay,commands}.py, /tmp/integ-src/src/superclaude/core/WORKER-CONTRACT.md (lines 145-158), and tests under /tmp/integ-src/tests/sweep/ and /tmp/integ-src/tests/asks/ (plus /tmp/integ-src/tests/paid/test_terminal_asks_real.py). Cite those paths with their line numbers.
- codegraph run state: index_state=fresh checked_at=2026-12-10T20:33Z worktree_root=projectPath=/home/coder/workspaces/worktrees/IronClaude/Coordinator. That index is of the older checkout, so treat any graph row as a lead only and confirm in /tmp/integ-src.

## What to check

- Coverage: is every spec requirement delivered by some task, with an acceptance criterion that would show it? Name each gap.
- Correctness against the integration code: does each task describe the code as it is (names, line numbers, call sites, data shapes)? Would following it as written produce working code and passing tests? Look especially at: whether the sanitized ids in `excluded_rows` (report.py `sanitize`) can equal the ledger's `row_id`/`ask_id` forms that Task 5 matches; whether `transcript:<sid>` matching through `ask1:<sid>:...` is sound; whether Task 6's `check()` can return 1 given `coverage_unknown`, `single_run(payload)` and `store.pending_relays`; whether the stale rule in Task 3 can exclude a session that is still open; whether existing tests (exact-dict tests, CLI contract shape, positional `observe` callers) break or are all named; whether Task 1's stop rule and the contract tests are correct.
- Order and dependencies between tasks; any task that cannot be done as written.
- Risks the plan leaves out.

## Card format (return exactly this)

```yaml
card: t1
coverage_assessment: <one paragraph>
findings:
  - id: T1-F1
    grade: Blocking (Decision|Missing|Safety) | Medium | Note
    task: Task N | plan-wide
    claim: <one or two sentences>
    evidence: <file:line ranges you Read>
    recommendation: <file + change + how to verify>
risks: [<one line each>]
self_confidence: <0.00-1.00>
```

Grade a finding Blocking only when following the plan as written would give a wrong result, leave a required deliverable out, or break safety; say which. Wording problems are Notes. A zero-finding card is valid if you say what you checked.
