# Summary: #789 Coordinator C8: Record the issue body hash at handoff and re-read the issue on every status pass

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/789
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`)
- Effort estimate: 2 hours
- spec-route: design — Simple, and the issue states its acceptance criterion (one Wake order sentence plus one test)

## What the issue asks for

After the 2026-12-03 shrink, one thing: when the coordinator's `claim-status` read at a wake shows that an issue with a live worker is closed, assigned to someone other than the own login, or edited since approval, the coordinator reports it to the person once and stops further sends and advances for that issue. Add that sentence to the Wake order in `WORKER-CONTRACT.md`, and make sure a test with a fake `gh` shows `claim-status` ok is false for a closed, a reassigned and an edited issue (those three cases mostly exist already). Do not add a body hash or a per-issue state file: both were dropped.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md:453` | Wake order: the new sentence goes here |
| `src/superclaude/cli/issue_pipeline/claim_status.py` | The read that reports state, assignee and `edited_since_approval`; no change expected |
| `tests/issue_pipeline/test_claim_status.py:170, 238, 258` | Existing closed, reassigned and edited cases; check they assert `ok` is false, add what is missing |
| `tests/skills/test_worker_contract.py` | Pins contract sentences; a pin for the new sentence belongs here |
| `src/superclaude/skills/sc-coordinator-protocol/` | Coordinator skill text that may need to agree with the new Wake order sentence |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.
