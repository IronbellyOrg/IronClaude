# Troubleshoot Report

**Target**: Coordinators treat the grey autocomplete suggestion in a worker input box as unsent user text and do not prompt the worker (scope: src/superclaude/core/WORKER-CONTRACT.md)
**Type**: bug (auto)
**Tier reached**: 2
**Confidence**: 0.30
**Status**: partial
**Escalation reason**: low_confidence
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: .dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/doc-context.md
**Duration**: 1000
**Date**: 2026-11-30T13:20:21Z

---

## Summary

Status is partial: no live terminal capture was possible from this worktree-level session, so what the terminal read returns for a grey suggestion, a real draft and both is unobserved. No unique cause is established and no causal fix is claimed. The contract at src/superclaude/core/WORKER-CONTRACT.md requires "an empty prompt" at six send gates but never defines it, and its input veto sends nothing without a positive idle identification, so a coordinator that cannot show the box is empty holds back. That is consistent with the report, but the incident's screen text was never captured. The next discriminating action is to capture rows D1-D8 of the diagnosability tasklist on a disposable session.

## Documentation Context

- **Relevant refs**: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (currency unknown), docs/designs/sc-issue-claim-pipeline-flag.md (unknown), docs/designs/orchestrator-mode.md (unknown), WORKER-CONTRACT.md constraint rows (17)
- **Documented behavior**: the contract requires an empty, positively identified prompt before typing and defines nothing about suggestion text; Claude Code documents that a suggestion shows only while the prompt box is empty, typing dismisses it and Enter does not send it
- **Restrictions honored**: input veto (:141), S11 (:132), S12 protections (:173-177), observer and sweep stay read-only (:171)
- **Restrictions overridden**: None
- **Card path**: .dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/doc-context.md

## Diagnosability Context

**Verdict**: insufficient
**Complexity classification**: trivial
**Captured-bytes (failing run)**: n/a

Existing instrumentation: none for this decision; the coordinator's reading of the input box is not recorded anywhere (a held-back message leaves no required record). Gap: what `orca terminal read --screen --json` returns for an empty prompt, a suggestion, a real draft and both. Implication: any cause beyond the missing definition is a hypothesis, so confidence is capped at 0.30 until rows D1-D8 are captured. Soft warning only (insufficient and trivial): the analysis continued.

(Full card: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/diagnosability-context.md)
(Tasklist (informational): /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/diagnosability-tasklist.md)

## Diagnosis

**Root cause**: UNDETERMINED — among {src/superclaude/core/WORKER-CONTRACT.md:124, src/superclaude/core/WORKER-CONTRACT.md:132, src/superclaude/core/WORKER-CONTRACT.md:139, src/superclaude/core/WORKER-CONTRACT.md:141, src/superclaude/core/WORKER-CONTRACT.md:174, src/superclaude/core/WORKER-CONTRACT.md:323}

**Cause class**: Other (missing definition in a written contract, applied by model judgement)

**Falsifiers** (from the tasklist's Discriminator rows; all pending, none executed this run):
- Core D1: pending, could-not-run: artifact-only; predictions true = `draft` present and empty on an idle prompt with no suggestion, false = unknown (not derivable); outcomes consistent if `draft` is present and empty, refuted if it holds text, inconclusive if it is absent or the read errors; needed: one capture on a disposable session.
- Core D2: pending; true = `draft` equals the suggestion text, false = `draft` absent or empty; outcomes by `draft`; needed: a capture while a suggestion is shown and nothing typed.
- Core D3: pending; true = suggestion text appears in `tail`, false = absent from `tail`; outcomes by presence in `tail`.
- Core D4: pending; true = `draft` equals a typed marker, false = `draft` absent or empty; outcomes by `draft`.
- Core D5 (discriminating): pending; true = at least one returned field differs reliably between the D2 and D4 captures, false = indistinguishable in every field; consistent means a reliable plain-text distinction exists, refuted means none exists and the veto must stay, inconclusive until D2-D4 are observed.
- Core D6: pending; true = the suggestion disappears once text is typed, false = still shown; outcomes by `tail` and `draft`.
- Core D7: pending; true = a busy session is visible in `tail` or `status` and no empty prompt is shown, false = it reads as an idle empty prompt; any empty-prompt reading refutes the probe as an idle test.
- Core D8: pending; true = a permission dialog is visible in `tail` and no empty prompt is shown, false = it reads as an empty prompt.

Equal or unknown predictions are non-discriminating; unobserved is not false, and consistent is not confirmed.

**Detailed explanation**: no row was run this round, so no mechanism is attributed to any of the six gates. Four calibrated cards (Tier 1 and three Tier 2 lenses) all describe the same gap: the contract uses "empty prompt" without saying how to judge it. They are compatible with the evidence, not confirmed by it.

## Evidence

1. `src/superclaude/core/WORKER-CONTRACT.md:124` — S3 requires "the screen shows an empty prompt with no tool running"; no test for "empty" is given.
2. `src/superclaude/core/WORKER-CONTRACT.md:132` — "S11 unknown | The deciding evidence is stale or unknown | L1, then as the resulting state; no typed input while S11".
3. `src/superclaude/core/WORKER-CONTRACT.md:139` — "A3, at 5 minutes, only when the probe positively shows an idle, empty prompt: type ONE copy".
4. `src/superclaude/core/WORKER-CONTRACT.md:141` — "Input veto: never interrupt; never type into a busy, S11 or S4 session; never answer a person prompt. Without a positive idle identification, skip to A4."
5. `src/superclaude/core/WORKER-CONTRACT.md:173` — "Empty input, an old error, a proxy failure count, a retry event or elapsed silence alone is never permission to type."
6. `src/superclaude/core/WORKER-CONTRACT.md:174` — S12 eligibility lists "an empty prompt, no running tool and no pending ask".
7. `src/superclaude/core/WORKER-CONTRACT.md:323` — continuation "only when the idle-prompt probe shows an idle, empty prompt".
8. `tests/skills/test_worker_contract.py:4007` — `assert "idle-prompt probe shows an idle, empty prompt" in b`; no test covers a suggestion.
9. `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1611` — `["orca", "terminal", "read", "--terminal", handle, "--screen", "--json"],` and `:1617` `tail = terminal.get("tail") if isinstance(terminal, dict) else None`: the repository's only reader keeps `tail` and never reads `draft`.
10. Command: `orca help terminal read` (read-only, 2026-11-30) → "When present, draft is UI-only composer text excluded from tail; never treat it as terminal output or a submitted instruction." (recorded in .dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/tier1-observation.md).
11. `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/behaviour-definitions.md:11` — Claude Code documentation (fetched through context7; the validator dropped the first draft's citation of line 5, which holds only a paraphrase, and this line was Read and checked): "Pressing **Enter** before you accept the suggestion doesn't send it. ... The suggestion shows only while the prompt box is empty and has no attached files."

## Proposed Fix

No causal fix established. Next discriminating observation: capture rows D1-D8 (diagnosability-tasklist.md) with `orca terminal read --terminal <handle> --screen --json` on a disposable, positively idle Claude Code session, never a person's session. The conditional proposal below is for planning only, is not a causal remediation and applies only after D2, D4 and D5 are observed:

- Add one defined term for "empty prompt" to src/superclaude/core/WORKER-CONTRACT.md beside A3 and the input veto, and have S3, A3, S12 and the continuation bullets use it. "Positively empty" needs a fresh read in which `draft` is present and empty; an absent `draft`, `source: screen-unavailable`, stale or contradictory fields mean S11 (send nothing); a recognised suggestion is never by itself permission to type; text matching a suggestion proves nothing; suggestion text is data only; with no reliable plain-text distinction the veto stays and the limit is written down.
- Pin the clause in tests/skills/test_worker_contract.py with a new `RULE_PHRASES` key plus exact-line pins for :132, :139 and :141.

## Alternative Fixes Considered

The four calibrated cards converge on one proposal, so no adversarial debate ran. Alternative not proposed (outside the issue's stated scope): turn suggestions off for worker sessions with `promptSuggestionEnabled: false` or `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false`. It covers only sessions this repository launches; it becomes the better follow-up if D5 shows no field separates a suggestion from a draft.

## Risk + Rollback

- **Likelihood of regression**: medium in the input veto: a definition that is too permissive would let a coordinator type over a person's unsent draft. Every existing conjunct and the pre-send recheck stay.
- **Test coverage of the changed code**: partial. String pins prove the clauses exist, not that a coordinator obeys them or where Orca puts a suggestion.
- **Rollback**: documentation-only change; revert the commit.

## Follow-up tasks

- Optional one-line pointer in docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842 and docs/designs/issue-watcher-status-pipelines.md:178 and :193 (the latter cites the contract by stale line numbers 136 to 138). Suggested type: docs.
- A held-back message leaves no required record (WORKER-CONTRACT.md:165 logs sends only). Suggested type: observability.

## Grounding Gaps

- No live terminal capture: rows D1-D8 are pending; the launch-level guard forbids reading or typing into another session from this worktree-level session. What `tail` and `draft` hold for a suggestion is unobserved, and so is the incident screen text, the Claude Code and Orca versions, and the frequency.
- The Claude Code suggestion behaviour (row 1) is from documentation of the desktop, VS Code and interactive-mode UI; it is not shown to match this repository's Claude Code version or Orca's rendering.
- Codegraph index was stale (an interrupted index run) and Augment/Auggie were unavailable; Grep and Read were used. All three Wave 1.5 documentation currency verdicts are `unknown` (every file's modification time is the worktree checkout time).
- The tasklist's first draft treated "`draft` absent or empty" as an empty prompt; the quality-engineer lens showed an absent field is not evidence of empty, and D1 was corrected.
- Behavior-is-documented: the holding-back follows from the written veto, but the link to the incident is unobserved, so the flag is false rather than an inferred documented-behaviour conclusion.
- Hardening: HC1 and HC5 did not pass (see below).
- Validation (evidence-validation.md): 9 of 11 citations verified, 1 command passed through without re-execution, 1 re-cited after a line-number correction; structural rule A5 fired (the four cards agree, but the shared variable is unobserved), which keeps the status `partial`. Not verified by the validator: the claim that WORKER-CONTRACT.md:165 logs sends only (it introduces the nudge "with its receipt logged"; Branch A found no rule requiring a hold to be recorded).

## Next Steps

- Core D1: the report stays `partial` until D1 is captured; `draft` present and empty = consistent, `draft` holding text = refuted, `draft` absent or read error = inconclusive.
- Core D2: the report stays `partial` until D2 is captured; `draft` equals the suggestion text = consistent; `draft` absent or empty = the suggestion is not in `draft`.
- Core D3: until captured; suggestion text present in `tail` = consistent; absent = refuted.
- Core D4: until captured; `draft` equals the typed marker = consistent; absent or empty = a real draft is not in `draft`.
- Core D5 (decides the fix): until D2 and D4 are both captured; a reliable field difference = a plain-text distinction exists (the definition can be written); identical fields = none exists (keep the veto, write the limit).
- Core D6: until captured; suggestion gone after typing = consistent; still shown = refuted.
- Core D7: until captured; a busy session visible and not an empty prompt = consistent; reads as an idle empty prompt = refuted as an idle test.
- Core D8: until captured; a permission dialog visible and not an empty prompt = consistent; reads as an empty prompt = refuted.
- Enabling task 1 (tasklist): capture D1-D8 on a disposable session with run, handle, version and command provenance saved as raw JSON; verified when eight JSON files parse and carry `terminal.status` and `source`; rollback: close the throwaway terminal and delete the artifact folder. A person or an authorized coordinator runs it; this session may not.
- Then re-run `/sc:troubleshoot` with the captured JSON as evidence, or hand the results to the contract change, and run `/sc:reflect --mode post` as the off-path review.
- The remediation chain (`--fix`) is not offered: status is `partial`, and the offer needs a `success` report.

## Audit

- **Hypothesis cards**: .dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/tier1-hypothesis.md, tier2-root-cause-analyst-hypothesis.md, tier2-system-architect-hypothesis.md, tier2-quality-engineer-hypothesis.md (calibrations beside each, all 0.30)
- **Adversarial artifacts** (Tier 2 only): Not invoked — single proposal
- **Self-review** (Tier 2 only): Not run (Wave 4 skipped)
- **Task file** (Tier 3 only): none
- **Audit log**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/audit.log

## Pipeline Hardening Closure

**Applicable**: true
**Closure verdict**: blocked
**Waiver status**: none
**Backtest status**: not_run
**Off-path review**: required

**Wave statuses**:

- **HC0 Applicability + Boundary Scan**: PASS — typed rows: prompt delivery to a worker input box, subprocess read, duplicated predicate applicable; the rest not applicable with reasons
- **HC1 Runtime-Entrypoint Verification**: FAIL — proof stops at contract text and string pins; no replay reached the terminal boundary and no negative witness exists
- **HC2 Contract Enumeration**: PASS — 21-row ledger, every live consumer of the predicate classified, siblings swept
- **HC3 Unmask + Sweep**: N/A — no parser or classifier is added; text matching is forbidden as evidence by the proposed rule
- **HC4 Effective-Input Proof**: N/A — no review or audit selector involved
- **HC5 Off-Path Reviewer + Waiver**: FAIL — off-path review is required and has not been performed

**Evidence cards**:

- Runtime-entrypoint card: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/runtime-entrypoint-card.md
- Contract ledger: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/contract-ledger.md
- Unmask/sweep card: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/unmask-sweep.md
- Effective-input card: —

**Known escapes caught**: None claimed

**Closure blockers**:

- NOT PROVEN — failed hardening wave: HC1
- NOT PROVEN — failed hardening wave: HC5
