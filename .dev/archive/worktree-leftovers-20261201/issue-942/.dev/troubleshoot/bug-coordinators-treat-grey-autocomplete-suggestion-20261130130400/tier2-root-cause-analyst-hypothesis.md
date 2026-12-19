# Hypothesis: the contract never names the screen read that the "empty prompt" test depends on, so a grey suggestion has no defined reading. The veto then holds back, and typing over it is not provably safe.

**Agent**: root-cause-analyst (lens: root-cause-analyst, Tier 2, Wave 3)
**Tier**: 2
**Timestamp**: 2026-11-30T13:12:27Z
**Cause class**: Other (missing definition in a written contract, applied by model judgement)
**Claim class**: `mixed` (doc_contract for the gap, environment_dependent for the screen behaviour)
**Evidence class**: `source_static` plus `doc_static`
**Verdict direction**: AFFIRM (extends the Tier 1 card)
**Consistency with docs**: aligned (doc-context.md: the holding-back follows from the written veto, "a gap in the rules, not a violation of them")
runs-in=unknown

## Claim

I agree with Tier 1 that "empty prompt" is undefined. I found a stronger and more specific gap behind it. WORKER-CONTRACT.md never names the read that produces the evidence, and it never names a field of that read. A grep of the contract for `terminal read` and `draft` finds no match. The contract says only "the screen shows" (:124), "the probe" (:139) and "a screen read" (:155). The default `orca terminal read` returns accumulated output with escapes stripped, not the rendered screen. Only `--screen` returns what the terminal renders. So a coordinator may read the wrong source or the wrong field, and a visible suggestion then never meets the positive-identification bar of the veto at :141.

## Evidence

- `WORKER-CONTRACT.md:124` (P1): S3 needs "the screen shows an empty prompt with no tool running". `:139` (P3) says "only when the probe positively shows an idle, empty prompt". `:141` (P4) says "Without a positive idle identification, skip to A4". These three use the word "screen" or "probe" and never name a command, a flag or a field.
- `WORKER-CONTRACT.md:321` (Wake order) says "the idle-prompt probe". `:323` and `:324` (P6) say "the idle-prompt probe shows an idle, empty prompt". Nothing defines the probe.
- `WORKER-CONTRACT.md:132` (P2): "no typed input while S11". `:174` (P5) repeats "an empty prompt" and sends S11 for "stale or unknown". `:173` already says "Empty input ... alone is never permission to type."
- Grep of the contract for `terminal read` and `\bdraft\b` returns no match. Grep of `tests/skills/test_worker_contract.py` for `empty prompt|suggestion|ghost` finds only `:241` and `:4007` (`assert "idle-prompt probe shows an idle, empty prompt" in b`). No test covers a suggestion.
- `orca_worktree.py:1611-1620` is the repo's only reader. It runs `orca terminal read ... --screen --json` and keeps only `tail`, joined as plain text. It drops `draft`. The coordinator's own reader is not shown anywhere.
- behaviour-definition: row 1 (fetched). A suggestion shows only while the box is empty. Typing dismisses it. Enter before accepting it does not send it. So a typed copy would replace a suggestion, and typing is safe only if the text is a suggestion. If it is a person's real draft, a typed send would mix with it. Nothing on screen separates the two cases yet.
- behaviour-definition: row 2 (recalled, not load-bearing). `draft` is "UI-only composer text excluded from tail", and what it holds for a suggestion is not defined.

## Proposed Fix

Add one bullet to `src/superclaude/core/WORKER-CONTRACT.md`, beside A3 and the input veto. Reference it from S3, A3, S12 (`:174`) and `:321-324`. It says the following.
- The idle-prompt probe is `orca terminal read --terminal <handle> --screen --json`. Evidence is the last prompt row of `result.terminal.tail` and `result.terminal.draft`. The default read does not count.
- "Empty prompt" means no unsent text is positively identified. A grey suggestion counts as not-a-draft only when those fields show a difference from a draft, and only after the disposable-session captures confirm it (rows D2, D4 and D5). Otherwise the state is unclassifiable.
- Unclassifiable or contradictory fields mean S11: send nothing and report the missing evidence through L5.
- Recognising a suggestion is never by itself permission to type. Every other S3, A3 and S12 conjunct and the pre-send recheck still apply.
- Limit: with no reliable plain-text distinction, the veto stands and a coordinator may not guess.

Files that change:
- `src/superclaude/core/WORKER-CONTRACT.md`
- `tests/skills/test_worker_contract.py`

Tests, all new except the last:
- Pin the probe sentence (`--screen`, `tail`, `draft`).
- Pin the "unclassifiable means S11, send nothing" clause.
- Pin the "never by itself permission to type" clause.
- Assert the unchanged text at `:141`, `:132` and `:173-177`.
- The existing `:4007` assertion must still pass.

## Confidence

Self-reported confidence: 0.50. This is capped at 0.65 because the evidence is `doc_static` and `source_static` on an `environment_dependent` claim.
- Evidence grounding: 0.5. The gap is verified by Read and grep. The incident screen text was never captured.
- Runtime check: 0.0. Nothing was executed, D1-D6 are pending, and `runs-in=unknown`.
- Symptom coverage: 0.5. It explains why nothing is sent. It cannot show which source or field the incident coordinator read.
- Reproducibility fit: 0.0. There is no reproducer.
- Fix directness: 0.5. The edit is bounded to the contract and its test, but its wording depends on D5.
- Domain coherence: 1.0. The change stays inside the contract and its test file.

## Risks

- Naming a source and a field could be wrong if `draft` or `tail` behave differently in the incident's Orca version. The wording must therefore stay conditional on D5.
- A definition that is too permissive would weaken `:141` and `:173-177`. Every conjunct is kept to prevent that.
- If D5 shows no plain-text distinction, the fix is only "name the probe and record the limit", and the coordinator still holds back. That is the stated acceptable outcome.

## If I'm wrong, it's probably because...

The coordinator already reads `--screen`, and the model judges "empty" wrongly under rules that were sufficient. In that case the fix is prompt wording, or turning suggestions off with `promptSuggestionEnabled=false`, which is outside this scope.

## Falsification standard

A captured incident transcript showing that the coordinator ran `--screen --json` and received a `tail` or `draft` that already distinguished the suggestion from a draft would refute the missing-probe claim. The captures for D2 and D4 putting identical text in identical fields would refute the idea that the distinction can be defined, and would reduce the fix to recording the limit.

## Evidence classification

- **Claim class**: `mixed`. The gap is in a document, and the screen behaviour is environment-dependent.
- **Evidence class**: `source_static` plus `doc_static`. They back the gap only, not the screen behaviour.
- **Runtime check performed?**: no. Read and search tools only, and rows D1-D6 are pending.
- **If REFUTE verdict, coverage statement**: not applicable (AFFIRM).

## Alternatives considered

- Typing is safe because the typed copy replaces the suggestion (row 1). Rejected: this holds only when the text really is a suggestion, which is the unproven part. A person's real draft would be mixed with the typed copy.
- The "positive idle identification" at :141 can never be met when the box shows suggestion text. Not established. It can be met if a field differs (D5), so the fix is conditional.
- Turn suggestions off for worker sessions. Out of scope for contract guidance and its tests.

## Grounding gaps

- Diagnosability verdict: insufficient (see diagnosability-context.md in this directory). D1-D6 are pending and none were executed.
- What `tail` and `draft` hold for a suggestion, and which read the incident coordinator used, are both unobserved.
- Row 1 describes the desktop and VS Code UI and is not shown to match this Claude Code version or Orca's rendering.
- The `orca help terminal read` text and the default-versus-`--screen` difference come from the parent's brief; the worker did not re-run `orca help`.
- The worker verified test lines :241 and :4007 only (not 220 or 245).

Parent note: the worker's returned Timestamp (2026-11-30T13:30:00Z, which it flagged for replacement) was replaced with the `date -u` value above. The card's behaviour-definition row 2 and row 1 citations are the shared Wave 3 rows; no new row was needed.
