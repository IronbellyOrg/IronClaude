# Hypothesis: the contract uses "empty prompt" at five send gates but never says how to judge it, so a coordinator cannot show that a visible Claude Code suggestion is not a draft and the input veto correctly holds it back

**Agent**: root-cause-analyst
**Tier**: 1
**Timestamp**: 2026-11-30T13:09:48Z
**Cause class**: Other (missing definition in a written contract; applied by model judgement, not code)
**Claim class**: `doc_contract` (the gap is in the document, and the screen behaviour is `environment_dependent`)
**Evidence class**: `doc_static` plus `source_static`. No terminal evidence exists, and rows D1-D6 are all pending.
**Verdict direction**: AFFIRM
**Consistency with docs**: aligned (doc-context.md: the reported holding-back is what the written veto produces, "a gap in the rules, not a violation of them")
runs-in=unknown

## Claim

WORKER-CONTRACT.md requires "an empty prompt" at S3, A3, S12 and both continuation bullets. It never says what evidence shows a prompt is empty. A grey suggestion appears in the input box while nothing has been typed. A coordinator that reads the screen cannot tell it from a real unsent draft, so it falls back on the veto and does not prompt the worker. The fix is a bounded definition in the contract: the only evidence that counts as "empty" is one that separates the two cases. Where no such evidence exists, the veto stays and the limit is written down. This card's confidence is capped at 0.65.

## Evidence

- `src/superclaude/core/WORKER-CONTRACT.md:124` (P1): S3 needs "the screen shows an empty prompt with no tool running". The contract gives no test for "empty".
- `WORKER-CONTRACT.md:139` and `:141` (P3, P4): A3 types only "when the probe positively shows an idle, empty prompt". The veto says "Without a positive idle identification, skip to A4". An unclassifiable box therefore gets no send. `:132` (P2): "no typed input while S11".
- `WORKER-CONTRACT.md:174` (P5), `:321` (read via the Wake order) and `:323-324` (P6) repeat the same "empty prompt" or "idle, empty prompt" wording without defining it. `:173` already says "Empty input ... alone is never permission to type."
- `tests/skills/test_worker_contract.py:4007` asserts only the phrase "idle-prompt probe shows an idle, empty prompt". Lines 220, 241 and 245 pin S11 and the S12 conjunction. No test mentions a suggestion or ghost text.
- behaviour-definition: row 1 (fetched). A suggestion "shows only while the prompt box is empty", "start typing to dismiss it", and Enter before accepting "doesn't send it". Text typed by a person therefore replaces the suggestion. So when a suggestion is visible, no person has typed anything, but the screen alone does not show which of the two it is.
- behaviour-definition: row 2 (recalled, not load-bearing). `orca help terminal read` says only "draft is UI-only composer text excluded from tail". It does not say whether `draft` holds a suggestion. The repo reader keeps only `tail` as plain text (`orca_worktree.py:1611-1620`, per tier1-observation.md), so no style or dim attribute reaches the coordinator.

## Proposed Fix

Add one defined term to `src/superclaude/core/WORKER-CONTRACT.md`, placed next to the A3/veto text and referenced by S3, A3, S12 and `:323-324`.

- "Empty prompt" means that no unsent text is positively identified in the input box.
- A grey suggestion is accepted as not-a-draft only when the probe's fields show a difference from a draft. Examples are the suggestion appearing in `tail` only while `draft` is absent, or Claude Code's documented behaviour that Enter does not send it. This holds only if rows D2/D4/D5 later confirm it.
- If the fields are unclassifiable or contradictory, the state is S11: send nothing and report the missing evidence through L5.
- Recognising a suggestion is never by itself permission to type. Every other S3/A3/S12 conjunct and the pre-send recheck still apply.
- Record the limit: with no reliable plain-text distinction, the veto stands and a coordinator may not guess.

Files that change:
- `src/superclaude/core/WORKER-CONTRACT.md`
- `tests/skills/test_worker_contract.py`

Tests:
- New: pin the defined-term sentence.
- New: pin the "unclassifiable means S11, send nothing" clause.
- New: assert the unchanged veto text (`:141`), S11 (`:132`) and the S12 sentences (`:173-177`).
- Existing: the `:4007` phrase stays satisfied.

## Confidence

Self-reported confidence: 0.60. This is self-capped at 0.65 because evidence is `doc_static`/`source_static` on an `environment_dependent` claim, with no terminal capture.
- Evidence grounding: 0.5. The gap is in the cited lines, but the incident screen text was never captured.
- Runtime check: 0.0. Nothing was executed, D1-D6 are pending, and `runs-in=unknown` caps this at 0.5 anyway.
- Symptom coverage: 0.5. It explains the refusal. It cannot show that the reporter's session actually read the suggestion as a draft.
- Reproducibility fit: 0.0. There is no reproducer.
- Fix directness: 0.5. The edit is contract-only and bounded, but its content depends on D5.
- Domain coherence: 1.0. The edit stays inside the contract and its test file.

## Risks

- A definition that is too permissive would weaken the veto at `:141` and the S12 protections at `:173-177`. That would be a safety regression, so every conjunct and the pre-send recheck are kept.
- If D5 shows no reliable plain-text distinction, the fix reduces to "record the limit". The coordinator would then still hold back in the reported case, and the symptom would stay as a documented limit.

## If I'm wrong, it's probably because...

The coordinator is reading `draft` or `tail` correctly, and the reported behaviour is a model misjudgement under rules that were already sufficient. In that case the fix is prompt wording or turning suggestions off, not a new definition.

## Falsification standard

If the disposable-session captures show no differing field, the plain-text distinction does not exist, so the definition cannot be written and the veto must stay. Specifically, D2 and D4 (same `orca terminal read --screen --json` command) would both put identical text in the same field. That outcome refutes D5 and reduces this fix to "record the limit". If instead D5 finds one field that reliably separates them, the claim and fix are supported.

## Evidence classification

- **Claim class**: `doc_contract`. The defect is a missing definition in a written contract.
- **Evidence class**: `doc_static` plus `source_static`.
- **Runtime check performed?**: no. Reading and searching only; D1-D6 are pending in diagnosability-tasklist.md and none executed.
- **If REFUTE verdict, coverage statement**: not applicable (AFFIRM).

## Alternatives considered

- Turn suggestions off for worker sessions with `promptSuggestionEnabled:false` or `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false`. It would remove the confusion at the source, but it is outside this issue's stated scope (contract guidance and its tests), so it is not proposed.
- Treat any grey text as a suggestion. Rejected, because it would break the veto at `:141` and S11 (`:132`) and allow typing over a real draft.
- Change `orca_worktree.py` or the sweep to classify the prompt. Rejected, because it is outside the allowed scope and no code here classifies the prompt.

## Grounding gaps

- Diagnosability verdict: insufficient. See `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/diagnosability-context.md`. Rows D1-D6 in diagnosability-tasklist.md are pending and none executed. What `tail` or `draft` hold for a suggestion is unobserved, and so is the incident screen text.
- Row 1 describes the desktop, VS Code and interactive-mode UI. It is not shown to match this repo's Claude Code version or Orca's rendering.
- Producer-citation check: P1-P6 are cited above by id and line.
- The orca help and `orca_worktree.py:1611-1620` facts were taken from the parent's brief and tier1-observation.md, not re-read by the worker.

Parent note: the worker's returned Timestamp (2026-11-30T13:20:00Z) was later than the real time and was replaced with the `date -u` value above before persisting; no other field was changed.
