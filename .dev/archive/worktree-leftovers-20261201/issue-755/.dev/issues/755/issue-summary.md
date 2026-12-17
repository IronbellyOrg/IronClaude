# Summary: #755 Coordinator created multiple Orca Runs by default; find why, set a Run rule, compare one Run per project vs many

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/755
- Type: bug
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — Complex, and the Run policy (one Run per project or several) is an open owner decision before any design

## What the issue asks for

On 2026-11-23 the standing coordinator created two Orca Runs on its own, and a claim agent made a third. A session can read only the inbox of the Run it is bound to, so a worker's question sat unread for about 10 hours. The issue asks for the cause, a written comparison of one Run per project against many, a rule in the coordinator contract for when a Run is created, reused or switched (with a test that keeps it), a disposable test of the `run-use` switch, and an owner decision on the three existing Runs.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md` | Where the missing Run rule goes; only "one Run inbox" (line 110) exists today. |
| `tests/skills/test_worker_contract.py` | Phrase-pinned checks (`RULE_PHRASES`); needs a Run-rule phrase and a negative case. |
| `src/superclaude/cli/sweep/probes.py` (lines 49-60) | 10-entry read-only Orca allowlist; single Run, no message reads. |
| `src/superclaude/cli/sweep/ledger.py` (`build_ledger`, line 310) | New Run ledger (PR #907): lists every Run's workers and tasks; no messages. |
| `src/superclaude/hooks/scripts/run-ledger-record.sh` | New hook that records a Run on `run-create` or `worker-start`; never blocks. |
| `src/superclaude/cli/observe/commands.py` (lines 75, 491) | Question list reads one named Run only. |
| Orca orchestration (`run-create`, `run-use`, `run-current`, `run-list`, `consumer_fenced`) | The binding behaviour the rule must work with; outside this repo. |
| Runs `run_c6c0e8864967`, `run_3c5063203944`, `run_71871571be85` | The three split Runs needing an owner decision. |

## Analysis

- [analyze-sweep.md](.dev/issues/755/analysis/analyze-sweep.md)
