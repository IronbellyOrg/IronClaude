# Diagnosability Tasklist

**Issue**: Coordinators treat the grey autocomplete suggestion in a worker input box as unsent user text and do not prompt the worker
**Verdict**: insufficient  **Complexity**: trivial  **failing_component**: src/superclaude/core/WORKER-CONTRACT.md  **Round**: 1 of 3  **re-run permitted**: unknown  **discriminator-required**: yes  **capability-verdict**: n/a
**branch**: ironbelly/issue-942  **repro-venue-id**: isolated-terminal-suggestion-vs-draft-capture

## Emitter search

emitter-search: n/a (no single-expression predicate; the missing datum is what a terminal read returns for four input-box states, not a boolean at a code line)
emitters-found: 0
already-read-files: 3 (WORKER-CONTRACT.md, orca_worktree.py, sweep/probes.py)
usable-capture-routes: 1
Route: `orca terminal read --terminal <handle> --screen --json` on an isolated, disposable Claude Code session (not a person's session), saving the raw JSON (fields `tail`, `tailRows`, `draft`, `source`, `status`) to a file under .dev/troubleshoot/<run>/artifacts/ for each state, with run/arm/command provenance. Source: orca help terminal read ("draft is UI-only composer text excluded from tail"). Existing captured artifacts: none (the incident was never captured). Excluded: sweep/probes.py (no screen, tail or draft field: it reads agentWait and terminal_state only); orca_worktree.py `behind_ccsession` (keeps only `tail`, returns a bool; changing it would edit production source, which is not an authorized site). Permission: this worktree-level session may not message or type into another session (launch-level guard), so execution is pending with reason `could-not-run: artifact-only; re-run permitted: unknown`.

## Discriminator rows

core-rows=8, pack-rows=0, total-rows=8 (D7 and D8 added after Wave 3 by the parent from the quality-engineer card's edge cases; D1's wording corrected so an absent `draft` is never counted as empty). Every row is a read-only capture on a disposable session. Provenance for each: run id, terminal handle, Claude Code version, Orca version, exact command, timestamp from `date -u`. All rows pending; none executed.

| ID | Role | Claim tested | Observable | Probe | value-if-true | value-if-false | Outcome mapping |
|---|---|---|---|---|---|---|---|
| D1 | core (control) | An empty, idle prompt reads with no composer text | `draft` and the last non-blank `tail` line, idle session, no suggestion shown | `orca terminal read --screen --json` | `draft` present and empty (record separately whether `draft` is absent: an absent field is NOT evidence of an empty prompt, because Orca documents that fields other than handle, status, tail, truncated and nextCursor may be absent) | unknown: not derivable without a first capture | consistent if `draft` is present and empty; refuted if `draft` holds text; inconclusive if `draft` is absent or on an error/empty read |
| D2 | core | A grey, unaccepted suggestion appears in `draft` | `draft` while a suggestion is visible and nothing was typed | same | `draft` equals the suggestion text | `draft` absent/empty | consistent / refuted / inconclusive by `draft` |
| D3 | core | A grey, unaccepted suggestion appears in `tail` as ordinary text | `tail` last lines while a suggestion is visible | same | suggestion text present in `tail` | suggestion text absent from `tail` | by presence in `tail` |
| D4 | core | A real unsent draft (text typed, not submitted) appears in `draft` | `draft` after typing a known marker string without Enter | same | `draft` equals the marker | `draft` absent/empty (draft only in `tail`) | by `draft` |
| D5 | core (discriminating) | `draft` or `tail` differs between D2 and D4 in a way a coordinator can test without styling | the field-by-field difference of D2 vs D4 captures | compare D2/D4 JSON | at least one field differs reliably (e.g. suggestion in `tail` only, draft in `draft` only) | the two captures are indistinguishable in every returned field | consistent = a reliable plain-text distinction exists; refuted = none exists, so the veto must stay; inconclusive until D2-D4 all observed |
| D6 | core | A real draft plus a visible suggestion cannot coexist, or is still distinguishable | `draft`/`tail` while typed text is present and a suggestion was shown before typing | same | suggestion disappears once text is typed | suggestion still shown | by `tail`/`draft` |
| D7 | core (veto case) | A busy session (tool or model running) never reads as an idle, empty prompt, whatever the suggestion state | `tail`, `draft`, `status` while a long command runs in the disposable session | same | the busy state is visible in `tail` or `status` and no empty prompt is shown | the busy session reads as an idle, empty prompt | by what the fields show; any "empty prompt" reading on a busy session refutes the probe as an idle test |
| D8 | core (veto case) | A person prompt or permission dialog is distinguishable and never reads as an empty prompt | `tail`, `draft` while a permission dialog is open in the disposable session | same | the dialog text is in `tail` and no empty prompt is shown | the dialog reads as an empty prompt | by what the fields show |

Equal predictions are allowed where marked; D1, D5 values are `unknown` where no evidence derives them. Observations from an empty, errored or `source: screen-unavailable` read are `unobserved`, never false. Consistency is not proof. Busy-session, person-prompt and stale-evidence veto cases (issue acceptance list) are covered by the existing contract text and are checked after the D-rows, not here.

## Bracket

Not triggered (no measured threshold in play).

## Fix candidate

Proposal only, no authorization implied: define once in WORKER-CONTRACT.md what an "empty prompt" means in terms of the fields D1-D6 prove reliable (for example "`draft` absent or empty AND no tool running"), apply it by reference from S3, A3, S12 and the continuation bullets, and state that unclassifiable or contradictory fields keep S11 (send nothing). If D5 is refuted, record that no reliable plain-text distinction exists and leave the veto unchanged. Paired verification: contract tests pin the new sentence and the unchanged veto text; the D-rows are the runtime check.

## Hard Constraints

- INVOCATION SITES only; ADDITIVE only; each task is annotated `# Diagnosability-tasklist instrumentation: revert after defect closed.` Production source (WORKER-CONTRACT.md, orca_worktree.py, sweep) is not edited by any row.

## Implementation tasks

### Task 1: Capture D1-D6 on a disposable, positively idle Claude Code session

- Invocation site: a throwaway Orca terminal created by a person or an authorized coordinator for this purpose (never a worker or person session). Current code: none.
- Type: telemetry / artifact capture (type 4); each capture saved as raw JSON with provenance. Links measurements D1-D6.
- Rationale: answers "Where" and "Why" for the coordinator's judgment: what the read returns for each input-box state.
- Operational verification: each artifact file parses as JSON and carries `terminal.status` and `source`. Rollback: close the disposable terminal and delete the artifact folder.

## Verification

Measurement evidence: pending. Enabling task 1 is verified when six JSON artifacts exist with provenance.

## Rollback

Task 1: close the throwaway terminal; delete .dev/troubleshoot/<run>/artifacts/.

## Patch-round counter

Identity: ironbelly/issue-942 : isolated-terminal-suggestion-vs-draft-capture. Authoritative value after this emission: 1 of 3 (/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/diagnosability-rounds.json). Snapshot: diagnosability-rounds.json in this output directory.
