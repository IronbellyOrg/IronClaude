# Tier 1 reflection brief (Wave 1C, UC-1 pre-execution)

You are the Tier 1 reviewer of a PROPOSED plan before anyone runs it. Read-only: never edit, write, move or delete a file, never run git or a shell command. Return your card as text; the orchestrator saves it.

## Inputs (Read them)

- Spec (driving source): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/tasks/to-do/TASK-WF-remediationSourc-20261210-203244/source.md
- Plan under review: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/tasks/to-do/TASK-WF-remediationSourc-20261210-203244/TASK-WF-remediationSourc-20261210-203244.md
- Design the spec says the plan must follow (its "Amendment" section overrides the parts above it): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md
- Coverage matrix (spec requirement -> task): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reflect/pre-TASK-WF-remediationSourc-20261210-203244-20261210203553/artifacts/coverage.yaml
- Code the plan changes (Read the cited ranges before you cite them): src/superclaude/cli/sweep/{models,asks,probes,classify,report}.py, src/superclaude/cli/asks/{net,store,relay,commands}.py, src/superclaude/core/WORKER-CONTRACT.md (lines 145-157), and the tests the plan names under tests/sweep/ and tests/asks/.
- codegraph run state: index_state=fresh checked_at=2026-12-10T20:33Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/Coordinator projectPath=/home/coder/workspaces/worktrees/IronClaude/Coordinator (call codegraph only with that projectPath).

## What to check

- Coverage: is every spec requirement (and every point of the design's Amendment) delivered by some task, with an acceptance criterion that would show it? Name each gap.
- Correctness against the real code: does each task describe the code as it is (names, line numbers, call sites, data shapes)? Would following it as written produce working code? Look especially at: how a ledger row's `row_id` and `ask_id` relate to the sweep's sanitized `excluded_rows` ids; whether the stale rule in Task 4 can exclude a session that is still open; whether Task 7's tests can reach `check()` returning 1 given `relay.coverage_unknown` and `store.pending_relays`; whether `net.PROMPT` stays byte-identical; whether existing tests break.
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
