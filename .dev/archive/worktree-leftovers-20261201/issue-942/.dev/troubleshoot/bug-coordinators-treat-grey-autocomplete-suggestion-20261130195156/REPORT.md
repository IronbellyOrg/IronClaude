# Troubleshoot Report

**Target**: Coordinators treat the grey autocomplete suggestion in a worker input box as unsent user text and do not prompt the worker (scope: src/superclaude/core/WORKER-CONTRACT.md)
**Type**: bug (auto)
**Tier reached**: 2
**Confidence**: 0.58
**Status**: partial
**Escalation reason**: low_confidence
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: .dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/doc-context.md
**Duration**: 1120
**Date**: 2026-11-30T20:10:36Z

---

## Summary

Status is partial: the incident itself was never captured, so that the incident session behaved like the captured Claude Code 2.1.332 and Orca 1.4.245 pair is an inference, and one preregistered check (D6) and a true permission dialog are untested. With the coordinator's captures (run 2) the cause is now supported, not just suspected: on that pair, `orca terminal read --screen --json` returns a grey suggestion and a typed, unsent draft as the same plain text after `❯`, with no `draft` field and no style data, and the contract never defines "an empty prompt" at the six gates that need one. A coordinator therefore cannot show an empty prompt while any text is in the box, and its input veto sends nothing. The conditional fix is to define "empty prompt" once in the contract and write down the limit; it makes the hold-back deterministic and reported, and does not make coordinators prompt a worker whose box shows a suggestion.

## Documentation Context

- **Relevant refs**: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (currency unknown), docs/designs/issue-watcher-status-pipelines.md, WORKER-CONTRACT.md constraint rows (reused from run 1; source unchanged)
- **Documented behavior**: the contract requires an empty, positively identified prompt before typing and defines nothing about suggestion text; Claude Code documents that a suggestion shows only while the prompt box is empty, typing dismisses it and Enter does not send it
- **Restrictions honored**: input veto (:141), S11 (:132), :173, :200, S12 protections (:175-177); observer and sweep stay read-only
- **Restrictions overridden**: None
- **Card path**: .dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/doc-context.md

## Diagnosability Context

**Verdict**: partial
**Complexity classification**: trivial
**Captured-bytes (failing run)**: n/a (the incident was never captured; 8 raw screen reads from other sessions are the observation corpus)

Existing instrumentation: none for the decision itself; what the coordinator read and why it held back is not recorded anywhere (a held-back message leaves no required record). The gap that run 1 named (what the read returns for each input-box state) is now filled for one version pair. Remaining gap: the incident's own screen text and versions, a suggestion followed by typing in one session (D6), a true permission dialog. Implication: the mechanism is supported for the captured pair, and confidence is held to 0.58 by the incident not being captured.

(Full card: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/diagnosability-context.md)
(Tasklist (informational): /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/diagnosability-tasklist.md)

## Diagnosis

**Root cause**: Six send gates in the contract (S3 :124, S11 :132, A3 :139, the input veto :141, the S12 eligibility :174, the issue-pipeline continuation :323-324) depend on "an empty prompt", which is defined nowhere. The only input a coordinator has, `orca terminal read --terminal <handle> --screen --json`, shows an unaccepted suggestion, a placeholder and a typed, unsent draft all as plain text after `❯` (observed on Claude Code 2.1.332 and Orca 1.4.245), so no coordinator can positively show "empty" while the box has text, and the veto sends nothing. That the incident session matched this pair, and which gate fired there, are inferred, not observed.

**Cause class**: Other (specification gap in a shared contract, with a substituted primitive: the Orca screen read drops the style Claude Code draws)

**Falsifiers** (from the tasklist's Discriminator rows; outcomes derived from the coordinator's captures; consistency is not proof):
- Core D1: observed (D1, D2); predictions true = `draft` present and empty, false = unknown; outcome inconclusive for the `draft` test (the key is absent, which is not evidence of empty); new fact: a fresh session shows a placeholder `❯ Try "refactor ccsession"` in `tail`.
- Core D2: observed (D2real-766, D2real-891); true = `draft` equals the suggestion, false = `draft` absent or empty; outcome refuted for this pair (`draft` absent).
- Core D3: observed; true = suggestion text in `tail`, false = absent; outcome consistent (the "suggestion" label is the coordinator's statement, UNVERIFIED by the read).
- Core D4: observed (D4); true = `draft` equals the typed marker, false = `draft` absent or empty; outcome refuted for this pair: the draft is visible only in `tail`.
- Core D5 (discriminating): observed (comparison of D2real and D4); true = a field differs reliably, false = indistinguishable in every field; outcome refuted for `draft`, the prompt row and `tailRows`; one footer difference (D4 lacks `· ← 1 agent`) is a single capture of unknown cause and is not a usable distinction.
- Core D6: pending, not tested; true = the suggestion disappears once text is typed, false = still shown; the disposable session never showed a suggestion before typing; inconclusive. Either outcome keeps the veto and the fix text.
- Core D7: observed (D7); an empty `❯` row appears while busy, with a spinner line and `esc to interrupt`; outcome refuted as an idle test: the busy markers, not the empty row, separate busy from idle.
- Core D8: observed (D8, a question dialog, not a permission dialog); the dialog text is in `tail` and `❯` marks an option row; outcome consistent for an option dialog; a true permission dialog is untested.

Equal or unknown predictions are non-discriminating; unobserved is not false, and consistent is not confirmed.

**Detailed explanation**: the four calibrated cards (Tier 1 and three Tier 2 lenses) agree on one mechanism and one fix, but they share one capture set, so the agreement counts once. The hold-back is both a gap in the written rules (the term is undefined, so each coordinator improvises and nothing is recorded) and a correct application of the veto (:141, :173 and :200 forbid acting on screen text alone, and the read cannot separate the cases). No gate is shown to have fired in the incident.

## Evidence

1. `src/superclaude/core/WORKER-CONTRACT.md:124` — S3 requires "the screen shows an empty prompt with no tool running"; no test for "empty" is given.
2. `src/superclaude/core/WORKER-CONTRACT.md:132` — "S11 unknown | The deciding evidence is stale or unknown | L1, then as the resulting state; no typed input while S11".
3. `src/superclaude/core/WORKER-CONTRACT.md:139` — "A3, at 5 minutes, only when the probe positively shows an idle, empty prompt".
4. `src/superclaude/core/WORKER-CONTRACT.md:141` — "Without a positive idle identification, skip to A4."
5. `src/superclaude/core/WORKER-CONTRACT.md:173` — "Empty input, an old error, a proxy failure count, a retry event or elapsed silence alone is never permission to type."
6. `src/superclaude/core/WORKER-CONTRACT.md:174` — S12 eligibility lists "an empty prompt, no running tool and no pending ask".
7. `src/superclaude/core/WORKER-CONTRACT.md:200` — "On silence, a passed deadline, `unverifiable` liveness or screen text alone, the coordinator never:".
8. `src/superclaude/core/WORKER-CONTRACT.md:323` — continuation "only when the idle-prompt probe shows an idle, empty prompt".
9. `tests/skills/test_worker_contract.py:4007` — `assert "idle-prompt probe shows an idle, empty prompt" in b`.
10. `tests/skills/test_worker_contract.py:3916` — `assert wake.index(_WO_STEP2_NO_SEND) < wake.index("the idle-prompt probe")`.
11. `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/D2real-891-grey-suggestion.raw.json:82` — `"❯ Close issue 891",` (a suggestion, per the coordinator's meta.json).
12. `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/D4-typed-draft.raw.json:19` — `"❯ MARKER-942-DRAFT",` (typed text, Enter not pressed): the same row shape as item 11.
13. `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/D7-busy-tool-running.raw.json:17` — `"✢ Tinkering… (0s)",` while `:21` holds an empty `"❯",` row: an empty prompt row also appears while busy.
14. Command: `grep -c '"draft"'` over the eight `*.raw.json` files in `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/` (run this turn) → `0` for every file, including the capture with typed text: the `draft` key is absent in all of them.
15. `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1611` — `["orca", "terminal", "read", "--terminal", handle, "--screen", "--json"],` and `:1617` `tail = terminal.get("tail") if isinstance(terminal, dict) else None`: this reader keeps `tail` and does not read `draft` (no repository-wide search for other readers was made in this run).
16. `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/tier1-observation.md:28` — `orca help terminal read`: "When present, draft is UI-only composer text excluded from tail".
17. `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/behaviour-definitions.md:11` — Claude Code documentation (fetched through context7, run 1): "Pressing **Enter** before you accept the suggestion doesn't send it."
18. `src/superclaude/cli/install_core.py:28` — `"WORKER-CONTRACT.md",` in the core file list, and `:59` `core_files = sorted(core_source.glob("*.md"))`: the contract reaches `~/.claude` through `superclaude install`.

## Proposed Fix

Not offered as a plan: the status is partial. The proposal below is conditional and is the merged result of the four cards (candidate-fixes.md, one consensus cluster); it applies only if a person accepts the limit stated at the end.

**Files to change**:
- `src/superclaude/core/WORKER-CONTRACT.md`: add one paragraph, "Empty prompt", immediately before the S-state table header at :119 (after the "Starting values" bullet at :117), so it precedes every gate that uses the term (both cards' "after the table" placement would follow P1 at :124 and P2 at :132). Content: judged from one fresh `--screen` read taken for this decision; `source` is `screen` and `status` is `running`; the input box (every row between the two rule lines above the footer) holds only a lone `❯`; no spinner line, no `esc to interrupt`, no dialog text; any text after `❯`, a placeholder or a suggestion included, means not empty; an absent `draft` proves nothing; the coordinator never types, clears, tabs or accepts anything to find out, sends nothing and reports through L5; a missing, clipped, stale or unreadable box row is S11. The six gate lines and :173 and :200 stay verbatim.
- `tests/skills/test_worker_contract.py`: a new `RULE_PHRASES` key (name without the `api-error-` prefix) for the definition and limit sentences; exact-line pins for :132, :141, :173 and :200; negative pins against permissive wording; a check that the paragraph appears once and before the state table. The existing pins at :241, :3916 and :4007 stay valid because no gate line changes.
- A fixture test that loads the captured reads (D1, D2, D2real-766, D2real-891, D4, D7, D8) and asserts the written definition treats each as not empty or busy is proposed as the pinning witness for hardening wave HC1; UNVERIFIED.

**Test to verify**:
- `uv run pytest tests/skills/test_worker_contract.py -v` after the edit (not run in this diagnosis).

**What this does not do**: a coordinator still cannot prompt a worker whose box shows a suggestion. Restoring prompting needs turning suggestions off for worker sessions (`promptSuggestionEnabled: false` or `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false`) or a capture that shows a reliable separator; no site that sets this for workers was found in this repository (UNVERIFIED for Orca's `worker-start` and the ccsession-orca wrapper). That choice belongs to the owner.

## Alternative Fixes Considered

No adversarial debate ran (one consensus cluster).

- **Turn suggestions off for worker sessions** (from root-cause-analyst, system-architect and quality-engineer).
  - Not chosen as the fix because it is outside the issue's stated scope ("tell a suggestion from a draft only when reliable evidence permits; otherwise send nothing"), it does not cover person-started or already-running sessions, and its launch site is unverified. It is the stronger remedy for restoring prompting and is an owner decision.
- **Edit each of the six gate sentences** (considered by system-architect and quality-engineer).
  - Rejected: it multiplies the edit surface and puts the pins at :241, :3916 and :4007 at risk.
- **Use the footer difference (`· ← 1 agent` missing in the typed-draft capture) as a draft marker**.
  - Rejected: one capture, unknown cause, and it would breach :173 and :200.
- **Treat the fresh-session placeholder (`Try "..."`) as empty**.
  - Rejected: the placeholder text varies, and a prefix test would let a coordinator type over a person's draft that starts with those characters.
- **Put the definition in the architecture or design docs**.
  - Rejected: both are Draft with unknown currency and are not installed to `~/.claude`, where coordinators read the contract.

## Risk + Rollback

- **Likelihood of regression**: medium in the input veto: a definition that is too permissive would let a coordinator type over a person's unsent draft. The definition is deliberately strict (any text after `❯` is not empty) and every existing conjunct and the pre-send recheck stay.
- **Test coverage of the changed code**: partial. String pins prove the clauses exist, not that a coordinator obeys them or how Orca and Claude Code render a box on other versions. Idle workers showing a suggestion will be held and reported through L5; that is the reported symptom, now explicit.
- **Rollback**: documentation and test only; revert the commit.

## Follow-up tasks

- Optional one-line pointer in docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842 and :864 and docs/designs/issue-watcher-status-pipelines.md:178 and :193 (the latter cites the contract by stale line numbers 136 to 138). Suggested type: docs.
- A held-back message leaves no required record (WORKER-CONTRACT.md logs sends, not holds). Suggested type: observability.
- Owner decision, separate from this fix: turn off Claude Code prompt suggestions for worker sessions. Suggested type: bug (launch settings; site not yet found).

## Grounding Gaps

- The incident's own screen text, the Claude Code and Orca versions in that session, the gate that fired and the frequency were never captured; "the incident behaves like the captured pair" is an inference.
- The "grey suggestion" label on the two worker-session captures comes from the coordinator's meta.json, not from any field in the read; the read has no style data.
- D6 (a suggestion shown, then text typed, in one session) was not tested; a true permission dialog was not captured (the capture session ran in bypass mode); wrapped boxes, thinking or streaming busy states and `source: screen-unavailable` reads are not observed. D6 was judged not to change the diagnosis or the fix text (both outcomes keep the veto), but it stays a pending core row.
- The footer observation (only the typed-draft capture lacks `· ← 1 agent`) is one capture of unknown cause.
- Codegraph's index state was unverified for this worktree and Augment returned unrelated files; Grep and Read were used. Wave 1.5 and Wave 1.6 branch outputs were reused from run 1 because `git diff --stat HEAD -- src tests docs` is empty (documentation currency verdicts stay `unknown`).
- Three worker-supplied card timestamps were in the future or missing and were replaced with `date -u` values (audit.log).
- Behavior-is-documented stays false: the hold-back follows from the written veto, but the link from the incident to a specific gate is unobserved, so no documented-behaviour conclusion is inferred.
- Validation (evidence-validation.md): 18 of 18 citations verified, none dropped. Structural rule A5 was judged not fired: the system-architect card declares `source_static` plus consumed `log_evidence`, and its one dynamic sentence cites captures the validator re-read; read literally, A5 would also give `partial`. The validator did not search the repository for other `terminal read` readers (citation 15), and citations 16 and 17 are documentation, not observations.
- Hardening: HC1 and HC5 did not pass (see below). Confidence: calibrated 0.50 to 0.67 across the four cards, all escalating on `low_confidence`; the reported 0.58 is the Tier 1 value and the quality-engineer card's strict-reading value.

## Next Steps

- Core D6: the report stays `partial` until D6=true (the suggestion disappears once text is typed, then the veto text is unchanged and the claim holds) or D6=false (the suggestion stays, then the "cannot tell" sentence must say so); it needs a same-session capture on a disposable session, which this session cannot take (launch-level guard).
- Enabling task 1 (tasklist): extend the capture on a disposable session (D6, a suggestion in the disposable session itself, a true permission dialog, the incident's own screen text and versions), saved as raw JSON with provenance; verified when each file parses as JSON and carries `terminal.status` and `source`; rollback: close the throwaway terminal and delete the extra files. A person or an authorized coordinator runs it.
- Owner decision: accept the fix's limit (a suggestion still blocks prompting), or choose turning suggestions off for worker sessions.
- The remediation chain (`--fix`) is not offered: status is `partial`, and the offer needs a `success` report. Any plan must be requested by a person, and `/sc:reflect --mode post` is the required off-path review after implementation.

## Audit

- **Hypothesis cards**: .dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/tier1-hypothesis.md, tier2-root-cause-analyst-hypothesis.md, tier2-system-architect-hypothesis.md, tier2-quality-engineer-hypothesis.md (calibrations beside each: 0.58, 0.50, 0.67, 0.67)
- **Adversarial artifacts** (Tier 2 only): Not invoked — single proposal (consensus)
- **Self-review** (Tier 2 only): Not run (Wave 4 skipped)
- **Task file** (Tier 3 only): none
- **Audit log**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/audit.log

## Pipeline Hardening Closure

**Applicable**: true
**Closure verdict**: blocked
**Waiver status**: none
**Backtest status**: not_run
**Off-path review**: required

**Wave statuses**:

- **HC0 Applicability + Boundary Scan**: PASS — prompt delivery to a worker input box, a subprocess read and a duplicated predicate are applicable; the rest are not, with reasons (run 1 scan, source unchanged)
- **HC1 Runtime-Entrypoint Verification**: FAIL — the producer and transformer legs now reach the production boundary through 8 real reads, but the coordinator-judgement leg has no replay and the negative witnesses for a suggestion treated as a draft and the reverse do not exist
- **HC2 Contract Enumeration**: PASS — 21-row ledger, every live consumer of the predicate classified, siblings swept (reused, source unchanged)
- **HC3 Unmask + Sweep**: N/A — no parser or classifier is added; text matching is forbidden as evidence by the proposed rule
- **HC4 Effective-Input Proof**: N/A — no review or audit selector involved
- **HC5 Off-Path Reviewer + Waiver**: FAIL — off-path review is required and has not been performed

**Evidence cards**:

- Runtime-entrypoint card: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/runtime-entrypoint-card.md
- Contract ledger: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/contract-ledger.md
- Unmask/sweep card: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/unmask-sweep.md
- Effective-input card: —

**Known escapes caught**: None claimed

**Closure blockers**:

- NOT PROVEN — failed hardening wave: HC1
- NOT PROVEN — failed hardening wave: HC5
