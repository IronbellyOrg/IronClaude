# Diagnosability Tasklist (run 2)

**Issue**: Coordinators treat the grey autocomplete suggestion in a worker input box as unsent user text and do not prompt the worker
**Verdict**: partial  **Complexity**: trivial  **failing_component**: src/superclaude/core/WORKER-CONTRACT.md  **Round**: 2 of 3  **re-run permitted**: unknown  **discriminator-required**: yes  **capability-verdict**: n/a
**branch**: ironbelly/issue-942  **repro-venue-id**: isolated-terminal-suggestion-vs-draft-capture

## Emitter search

emitter-search: n/a (no single-expression predicate; the datum is what a terminal read returns for each input-box state)
emitters-found: 0
already-read-files: 3 (WORKER-CONTRACT.md, orca_worktree.py, sweep/probes.py)
usable-capture-routes: 1
Route: `orca terminal read --terminal <handle> --screen --json` on a disposable Claude Code session. Executed for this run by the coordinator (not by this session) and saved as raw JSON with provenance at /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/ (OBSERVE-VIA: artifact-file). Permission for new probes from this session: pending, `could-not-run: artifact-only; re-run permitted: unknown`.

## Discriminator rows

core-rows=8, pack-rows=0, total-rows=8. Rows were captured by the coordinator (run_194a4f5c4a71, Claude Code 2.1.332, Orca 1.4.245-aidev02.5fa1a6608658); outcomes below were derived by the orchestrator from the raw.json files. A "grey suggestion" label comes from the coordinator's meta.json statement; no field in the read confirms it.

| ID | Role | Claim tested | Probe | value-if-true | value-if-false | Executed? | Observed | Outcome |
|---|---|---|---|---|---|---|---|---|
| D1 | core (control) | An empty, idle prompt reads with no composer text | screen read, idle session | `draft` present and empty | unknown | yes (D1, D2) | `draft` ABSENT; empty prompt row `❯` (D2) or Claude Code's own placeholder `❯ Try "refactor ccsession"` on a fresh session (D1) | inconclusive for the `draft` test, as preregistered (absent is not empty); and a new fact: the "empty" prompt is not always empty text, since a placeholder shows in `tail` |
| D2 | core | A grey, unaccepted suggestion appears in `draft` | same, while a suggestion is shown | `draft` equals the suggestion | `draft` absent/empty | yes (D2real-766, D2real-891) | `draft` ABSENT in both; text `Refresh result.md now` and `Close issue 891` in `tail` | refuted for this version pair |
| D3 | core | The suggestion appears in `tail` as ordinary text | same | suggestion text in `tail` | absent from `tail` | yes (same two) | present as `❯ <text>` | consistent (classification as suggestion is the coordinator's statement, UNVERIFIED by the read) |
| D4 | core | A real unsent draft appears in `draft` | typed `MARKER-942-DRAFT`, no Enter | `draft` equals marker | `draft` absent/empty | yes (D4) | `draft` ABSENT; `❯ MARKER-942-DRAFT` in `tail` | refuted for this version pair: a draft is visible only in `tail` |
| D5 | core (discriminating) | A field differs reliably between a suggestion (D2real) and a draft (D4) | compare JSON | at least one field differs reliably | indistinguishable in every returned field | yes (comparison) | same key set, same `❯ <text>` prompt-row shape, no style data. One footer difference: D4's footer lacks `· ← 1 agent`, which D1, D2, D2real-766, D2real-891 and D7 show | refuted for `draft`, `tail` prompt row and `tailRows`; the footer difference is one observation from one session with unknown cause, an unverified lead, not a distinction a coordinator may rely on |
| D6 | core | A suggestion cannot coexist with typed text, or stays distinguishable | typed text while a suggestion was shown | suggestion disappears once typed | still shown | NOT tested | the disposable session never showed a suggestion before typing (SUMMARY.md "Not covered") | inconclusive; either outcome keeps the veto, so it cannot change the contract text |
| D7 | core (veto case) | A busy session never reads as an idle, empty prompt | read during a running tool | busy visible and no empty prompt shown | reads as idle empty prompt | yes (D7; D7b not a clean busy capture) | spinner `Tinkering… (0s)` and `esc to interrupt` present, AND an empty `❯` row is shown | refuted as an idle test: an empty prompt row also appears while busy; the busy markers are what separate them |
| D8 | core (veto case) | A person prompt is distinguishable and never reads as an empty prompt | read with a dialog open | dialog text in `tail`, no empty prompt shown | reads as empty prompt | yes (D8, an AskUserQuestion dialog, not a permission dialog) | `Enter to select · ↑/↓ to navigate · Esc to cancel` and `❯ 1. Brief acknowledgement` on an option row | consistent for an option dialog; a permission dialog is untested (bypass-mode session) |

Observations from an empty, errored or `source: screen-unavailable` read are `unobserved`, never false. Consistency is not proof.

## Bracket

Not triggered (no measured threshold in play).

## Fix candidate

Proposal only, no authorization implied (applies only under `--fix` and an explicit run of `/sc:implement` by a person):
1. Define once in src/superclaude/core/WORKER-CONTRACT.md what "empty prompt" means: a fresh `--screen` read whose last prompt row holds no text after `❯`, with no busy marker (spinner line, `esc to interrupt`) and no dialog text. Text after `❯` is never empty, whatever it is or looks like; Claude Code's placeholder text counts as text. A missing `draft` field is not evidence of anything.
2. S3 (:124), A3 (:139), S12 (:174) and the continuation bullets (:321-324) use that term; the veto (:141), S11 (:132), :173 and :200 stay as written.
3. State the limit: with text after `❯` the read cannot tell a suggestion from a draft, so a coordinator sends nothing and reports L5; it never types or clears the box to find out.
4. Pin the sentence in tests/skills/test_worker_contract.py.
Paired verification: contract tests pin the new definition and the unchanged veto text; the D rows are the runtime check.

## Hard Constraints

- INVOCATION SITES only; ADDITIVE only; annotated `# Diagnosability-tasklist instrumentation: revert after defect closed.` Production source is not edited by any row.

## Implementation tasks

### Task 1 (optional, remaining evidence): extend the capture on a disposable session

- Invocation site: a throwaway Orca terminal created by a person or an authorized coordinator (never a worker or person session). Current code: none.
- Captures still missing: D6 (a suggestion shown, then text typed); a suggestion in the disposable session itself; a true permission dialog (non-bypass session); the incident's own screen text and versions.
- Operational verification: each artifact parses as JSON with `terminal.status` and `source`. Rollback: close the disposable terminal; delete the artifact folder.

## Verification

Measurement evidence: D1-D5, D7, D8 captured (artifact-file); D6 not tested. Task 1 is verified when the extra artifacts exist with provenance.

## Rollback

Task 1: close the throwaway terminal; delete the extra capture files.

## Patch-round counter

Identity: ironbelly/issue-942 : isolated-terminal-suggestion-vs-draft-capture. Authoritative value after this emission: 2 of 3 (/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/diagnosability-rounds.json). Snapshot: diagnosability-rounds.json in this output directory.
