# Summary: #818 [FEATURE] Issue watcher W10: Permissions of launched sessions (FU-6)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/818
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 12 hours
- spec-route: brainstorm — Complex always goes to brainstorm; the "block a second approver" half conflicts with the built approver defaults, open #753 and #722, so the owner must choose block, flag or drop before a design.

## What the issue asks for

Read the permission mode of the session the watcher's poll launches during the live test, and write it into the go/no-go record. Also refuse or flag a second approver until per-actor permission checks exist. The issue says nothing is built yet, and that is still true. Two parts are out of date: the "S17 record" does not exist (the real home is `docs/designs/issue-watcher-live-test.md`, also missing), and a refusal would reject the generated approver list. The ship gate is now open (PR #851), so the mode record matters more.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/issue_watch/launch.py` | `launch_argv` (line 144) builds the 12-element launch argv with no permission flag; `GOVERNED_LEVELS_ALLOWED = True` (line 48). |
| `src/superclaude/cli/issue_watch/cli.py` | `check-config` (lines 203-224) reads the approvers file; the natural place for a flag. |
| `src/superclaude/cli/issue_watch/cycle.py` | `validate_approvers` (line 323) accepts any number of approver ids. |
| `src/superclaude/cli/issue_watch/defaults.py`, `generate.py` | Built-in approvers `ironbelly` and `clayphi` plus maintainers; already more than one approver. |
| `tests/issue_watch/test_launch.py`, `test_security_invariants.py` | Pin the argv at 12 elements with no permission flag (T10); a fix must not add one. |
| `docs/designs/issue-watcher-setup.md` (14.2, lines 621-629) | Holds the "Record the mode you saw" and "Do not add a second approver before FU-6" rules and the owner's 2026-11-14 acceptance. |
| `docs/designs/issue-watcher-live-test.md` | The record the owner commits after the live test; does not exist yet. |
| #753, #722, #823, #717 | Open: approver rule, shared login, runbook update (could absorb the record), umbrella. |

## Analysis

- `.dev/issues/818/analysis/analyze-issue_watch.md`
