# Diagnosability Tasklist
**Issue**: Both guards miss the program name orca-ide, and recognising it the simple way would allow a quoted-message send that the launch guard refuses today
**Verdict**: partial at emission, sufficient after the rows below were observed  **Complexity**: trivial  **failing_component**: src/superclaude/hooks/scripts/launch-level-guard.sh, src/superclaude/hooks/scripts/require-orca-worktree-agent.sh  **Round**: 1 of 3  **re-run permitted**: yes  **discriminator-required**: yes  **capability-verdict**: n/a
**branch**: ironbelly/issue-1853  **repro-venue-id**: uv run python probe.py

## Emitter search
emitters-found: 2
already-read-files: 0
usable-capture-routes: 1
- Predicates: the guard decision for one command (exit code 0 or 2), a single value at a known site for each producer (launch-level-guard.sh:600, :645; require-orca-worktree-agent.sh:145).
- Emitters found in the containing code: `src/superclaude/hooks/scripts/launch-level-guard.sh:139` (refusal text to stderr) and `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:351` (refusal text to stderr). Both are production source and are not edit sites.
- Usable route: the exit code of each script, read by a test-side harness (`probe.py` in this folder, which calls the helpers of `tests/hooks/`), same-shell, authorized, already used. No production edit is needed.

## Discriminator rows
core-rows=7, pack-rows=0, total-rows=7. Environment: one (local); comparator for each pair is the same command with the name `orca`. All rows were run once in this invocation; captured output is in tier1-observation.md (run 1, command `PYTHONPATH=. timeout 120 uv run python <output-dir>/probe.py`).

| id | role | claim | observable | probe (command given to the guard) | value-if-claim-true | value-if-false | outcome mapping | observed |
|---|---|---|---|---|---|---|---|---|
| P1-exact | core | the launch guard's word loop does not classify a call whose program word is `orca-ide` | launch guard exit code | `orca-ide agent launch` | 0 | 2 | 0 consistent, 2 refuted | 0 (consistent) |
| P1-ref | core | same call under `orca` is classified ESCAPE | launch guard exit code | `orca agent launch` | 2 | 0 | 2 consistent, 0 refuted | 2 (consistent) |
| P2-exact | core | the raw-command pattern rejects a send that starts with `orca-ide` once a word `orca` in the quoted body has set the message flag | launch guard exit code | `orca-ide orchestration send --body "orca orchestration send"` | 2 | 0 | 2 consistent, 0 refuted | 2 (consistent) |
| P2-ref | core | the same send starting with `orca` passes the pattern | launch guard exit code | `orca orchestration send --body "orca orchestration send"` | 0 | 2 | 0 consistent, 2 refuted | 0 (consistent) |
| P3-exact | core | the worktree guard does not see a create whose command word is `orca-ide` | worktree guard exit code | `orca-ide worktree create --name x` | 0 | 2 | 0 consistent, 2 refuted | 0 (consistent) |
| P3-ref | core | the same create under `orca` is blocked | worktree guard exit code | `orca worktree create --name x` | 2 | 0 | 2 consistent, 0 refuted | 2 (consistent) |
| control | core | the harness reports an allowed read-only call as allowed under both names | launch guard exit code | `orca status` and `orca-ide status` | 0 and 0 | any 2 | both 0 consistent | 0 and 0 (consistent) |

comparator: the `orca` form of each command in the same environment (a single-environment name differential, not a two-environment 2x2; the claims are not about an environment property).

Extra row observed, relevant to P2: `orca-ide orchestration send --from term_1 --type heartbeat --subject alive --to dispatch:x` gives 0 while the `orca` form gives 2 (the address check does not run for `orca-ide`).

## Fix candidate
Proposal only (no diff written): teach P1 and P3 the second name; for P2 keep today's pattern whenever a word `orca` set the message flag and use an `orca-ide`-first pattern only when no word `orca` set it. Paired verification: the rows above with the expected values after the fix, P1-exact = 2, P3-exact = 2, P2-exact stays 2, every `-ref` row unchanged, plus old-against-new comparison over the existing refuse and allow lists.

## Hard Constraints
- INVOCATION SITES only; ADDITIVE only; each task is annotated `# Diagnosability-tasklist instrumentation: revert after defect closed.`

## Implementation tasks
None needed: the measurement route is a test-side harness that already exists in this folder and changes no source file.

## Verification
The seven rows are observed; see tier1-observation.md.

## Rollback
Nothing to roll back; `probe.py` lives only in this output folder.

## Patch-round counter
Identity: branch `ironbelly/issue-1853`, venue `uv run python probe.py`. Authoritative value in `.dev/troubleshoot/diagnosability-rounds.json`: 1. Snapshot: `diagnosability-rounds.json` in this folder.
