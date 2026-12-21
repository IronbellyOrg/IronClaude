# Wave 1.6 branch A: log-call inspection (analyst result, persisted by the parent on receipt; hits condensed, every `file:line` is the analyst's read)

Scope searched: `src/superclaude/pr_submit/*.py` and `contract_setup/`, `SKILL.md`, `refs/merge-guard.md`, `refs/conflict-mechanical.md`, `scripts/set-draft-state.sh`. Codegraph not used (index stale).

## Negative evidence

- Zero Python logger calls, `print()` calls or error-reporter inits in `src/superclaude/pr_submit/`; zero in the skill's scripts (`set-draft-state.sh` writes errors through its own `die()` at line 45).
- `merge_guard.py` has no pre-push decision function. `HALT_PR_NOT_OPEN` is returned only by `engage_decision` (`merge_guard.py:515-516`) and `_open_gate` (`:578-579`), both behind `_inert` (`:488-495`), which returns `"mode_off"` first when the mode is OFF. `checkpoint_decision` (`:679-694`) also returns a NOOP in off mode, and that NOOP is not logged.
- The Wave 6 pre-push OPEN check exists only as prose (`SKILL.md:339`, `refs/merge-guard.md` section 3). No Python code runs it.

## Hits (run-log events and prose signals)

| Where | Kind | What it records |
|---|---|---|
| `fsm.py:362-377` (`build_push_triad`) | run_log_event x3 | `push_decision` (predicates p1 to p5 only), `push_initiated`, `push_completed`. No field is PR state. |
| `fsm.py:220-251` (`evaluate_push_decision`) | pure function | Five inputs, none is PR state, so `authorized` can be True for a merged PR. |
| `fsm.py:665-689` (`pr_head_ok`) | pure function | No state parameter; returns a bare bool; a pass leaves no record. |
| `run_log.py:115,123,150` | writer | Validates `event_type` only; never the `terminal_halted` reason string, never a PR-state field. |
| `recovery.py:128,166,176,219` | run_log_event | Recovery events record a remote SHA, no PR state. |
| `conflicts.py:151-178` | closed list | `HALT_REASONS` has no `pr_not_open`. |
| `SKILL.md:338` | prose | Head guard reads `headRefName,headRefOid,isCrossRepository`; a pass appends nothing. |
| `SKILL.md:339` | prose | The only PR-state check before a push; scoped to "L3 with `--merge-guard draft` only". |
| `SKILL.md:329` | console print | Off mode prints "Remediation is unprotected: --merge-guard off." once; not a run-log event; says nothing about PR state. |
| `SKILL.md:327` | prose | Wave 0 head binding: same three fields, no state. |
| `SKILL.md:394-396` | error table | Rows for `pr_head_mismatch`, `push_range_mismatch`, `fix_commit_failed`; none for a merged, closed or branch-deleted PR. |
| `refs/merge-guard.md:153-159`, `:349` | prose | Section 3 promises the OPEN read "whatever the guard phase is"; the exit table names `pr_not_open` "The live state" for the draft flow only. |
| `refs/conflict-mechanical.md:158-207` | prose | Sync push path: no OPEN check and no state read, in any mode. |
| `scripts/set-draft-state.sh:108,141,155,156` | script | The only code that reads `state` (`--json state,isDraft,headRefOid,autoMergeRequest`); called only by the draft flow. |

## Answer to the brief's question

In off mode, a push to a MERGED (closed, or branch-deleted) PR leaves the fix-cycle events, then `push_decision` with `authorized: true`, `push_initiated`, and `push_completed` (or `push_aborted_or_not_landed{rejected: true}` if git refuses). None records PR state at push time, so the run log cannot show that the state was never checked. The only off-mode signal is the console line of `SKILL.md:329`. A push to a deleted branch name normally recreates the branch on the remote (general behaviour, analyst did not observe it); that would also show only as `push_completed`.

Pending observations named by the analyst (not measured): what `gh pr view --json headRefName,headRefOid,isCrossRepository` returns for a MERGED PR whose head branch was deleted (the parent's reproduction used the assumption that both fields are still returned, as the issue's incident implies); whether any test pins `SKILL.md:339` against `refs/merge-guard.md:157` (the parent searched `tests/pr_submit` for `pr_not_open` and `pre-push` and found `test_merge_guard_protocol.py:175,719` pinning the section 3 wording, nothing pinning the draft-only scope against the ref).
