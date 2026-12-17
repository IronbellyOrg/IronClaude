# Summary: #1108 Route floor follow-ups from PR 1107: Medium review findings

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1108
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`)
- Effort estimate: 8 hours
- spec-route: design — Medium with a stated acceptance criterion ("Done when"); item 1 has two named options and the issue's pick-up note proposes a rendered marker line.
- Symptom: A no-stage claim whose launch prompt holds a `Stage:` line skips the route floor, and the coordinator start path never runs the floor check at all.

## What the issue asks for

Seven Medium review findings left open when PR 1107 (the route floor for `/sc:issue --claim`) merged. Items 2 to 6 are small test and wording fixes. Item 1 needs a decision: either the check ignores a `Stage:` line unless the render step wrote it (for example through a marker line), or the guarantee text says plainly that an edited launch prompt exempts the claim. Item 7 asks that the route floor check also run from `enforce` (or a shared pre-start check), because the coordinator path (H6 to H8) calls `enforce` then `worker-start` and never `launch`. The accuracy check found every code claim still true on origin/integration.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/issue_pipeline/route_floor.py` | `_STAGE_BLOCK` (line 94), `stage_of_prompt` (line 206) and `decide` (line 297): item 1 |
| `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` | `cmd_launch` runs `route_floor_refusal` (line 2081); `cmd_enforce` (line 2006) does not: item 7 |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md` | Step 2a (line 104, item 3) and step 4a "result line" (line 109, item 5); the guarantee text for item 1 |
| `src/superclaude/core/WORKER-CONTRACT.md` | H6 to H8 coordinator start path (item 7) |
| `tests/skills/test_issue_protocol.py` | Add a wiring test for the step 2a Feature complex clause (item 3) |
| `tests/issue_pipeline/test_handoff_cli.py` | `test_handoff_create_makes_no_network_call` (line 443): assert the refusal text (item 6) |
| `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, `templates/next-steps.md` | Stage text must stay unchanged for stage claims (owner decision 1 of issue 1083) |
| `.dev/tasks/done/TASK-WF-designSpec-20261202-201552/` | Plan package for items 2 and 4 (not checked) |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.
