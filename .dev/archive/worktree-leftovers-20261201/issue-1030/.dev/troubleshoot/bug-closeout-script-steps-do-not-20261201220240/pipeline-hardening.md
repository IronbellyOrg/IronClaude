# Pipeline Hardening Closure (Wave 4.5)

## HC0 applicability and mechanism

pipeline_hardening_applicable: true

| boundary_type | producer / transformers / consumer | evidence_source | risk | decision | rationale |
|---|---|---|---|---|---|
| CLI/subprocess | `gh pr view` / settle.sh jq reads / each step's printer and writes | settle.sh :763, :956, :1116, :1202, :1247 | the script trusts a caller flag instead of the PR it reads | applicable | the fix adds a PR read to entry and task and a merge test everywhere |
| gate-status-enum | refs/settle.md closed `why` rows / `check` / step printers | settle.sh :127-158, refs/settle.md:32 | a new token must be in every closed set or `check` rejects the run | applicable | `not_merged` is a new member of a closed set read at run time |
| duplicate-evaluator | `branch-landed.sh` (authoritative) / SKILL.md:62 / settle.sh `--match` | contract-ledger.md | the merge decision lives in three places, one of them a model instruction | applicable | the script must hold its own test |
| sibling-pipeline | plugins/superclaude/skills/sc-closeout-protocol/ (hand-maintained mirror) | Makefile, tests/commands/test_closeout_command.py:135 | the twin drifts from src (5 files differ today) | applicable | the fix must reach both |

Mechanism statement: the escape lives at a status boundary where a step trusts an adjacent proof (a caller-supplied `match` word and a model instruction elsewhere) instead of reading the fact at the point of use, so a hand-run bypasses the proof and prints a success-like line. The closure must prove the fact is checked at the point of use, at the real entrypoint, for every consumer.

## Wave statuses

| Wave | Status | Basis |
|---|---|---|
| HC1 | PENDING (NOT PROVEN) | runtime-entrypoint-card.md; neither witness exists until the remediation runs the matrix |
| HC2 | PASS | contract-ledger.md |
| HC3 | N/A with rationale (sweep pending) | unmask-sweep.md |
| HC4 | N/A with rationale | effective-input.md |
| HC5 | PENDING (NOT PROVEN) | off_path_review_decision: required. Triggers present: a mock (fake gh/orca) substitutes for runtime I/O in the tests, and the change controls whether a write happens. The off-path review is the later `/sc:reflect --mode post` run against `--diff <baseline_ref>`; it has not happened. |

## Verdict

pipeline_hardening_verdict: blocked
waiver_status: none
backtest_status: not_run
off_path_review_decision: required
known_escapes_caught: [] (no escape ID is earned: no wave has PASSed against an E1-E5 replay)
Report language: NOT PROVEN — HC1 (runtime-entrypoint negative and positive witness) and HC5 (off-path review) have not been produced. This is expected for a diagnosis: those proofs are outputs of the remediation, so the plan must carry them as required steps. The `blocked` verdict does not change the report status (only `blocked-on-authorization` does).
