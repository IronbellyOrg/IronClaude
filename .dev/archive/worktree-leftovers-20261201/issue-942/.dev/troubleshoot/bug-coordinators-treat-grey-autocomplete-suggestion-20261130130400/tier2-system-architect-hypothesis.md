# Hypothesis: WORKER-CONTRACT.md is the only place that tells a coordinator how to read a worker's prompt, and it never defines "empty prompt", so a coordinator holding a visible suggestion falls back on the input veto

**Agent**: system-architect (Tier 2, Wave 3, multi-component lens)
**Tier**: 2
**Timestamp**: 2026-11-30T13:13:08Z
**Cause class**: Other (missing definition in a written contract, applied by model judgement)
**Claim class**: `mixed` (`doc_contract` for the missing definition, `environment_dependent` for what the terminal read returns)
**Evidence class**: `source_static` plus `doc_static`. Nothing was executed and D1-D6 are pending.
**Verdict direction**: AFFIRM
**Consistency with docs**: aligned (doc-context.md: the holding-back is what the written veto produces, a gap in the rules and not a violation of them)
runs-in=unknown

## Claim

The chain from worker session to coordinator decision has exactly one place where "empty prompt" is judged: the coordinator model's reading of an `orca terminal read --screen --json` result. No repo code classifies the prompt. The one canonical document is `src/superclaude/core/WORKER-CONTRACT.md`, and it uses "empty prompt" at S3, A3, S12 and the continuation bullets without a definition. A coordinator that sees a suggestion cannot show it is not a draft, so the input veto holds. The fix belongs in that one file.

## Evidence

- **Canonical source.** `src/superclaude/core/WORKER-CONTRACT.md:124` (S3: "the screen shows an empty prompt"), `:139` (A3: "positively shows an idle, empty prompt"), `:141` (input veto), `:174` (S12), `:321`, `:323` and `:324` (the continuation bullets "only when the idle-prompt probe shows an idle, empty prompt"). `:321` names "the idle-prompt probe" without defining it. A repo-wide Grep of `src/superclaude` outside this file for "idle-prompt probe" or "idle prompt" returned no match.
- **Mirrors.** `Glob **/WORKER-CONTRACT.md` finds one live copy, `src/superclaude/core/WORKER-CONTRACT.md`. The other three hits are frozen snapshots under `.dev/experiments` and `.dev/research`. Grep for "WORKER-CONTRACT" under `plugins/`, `Makefile`, `pyproject.toml` and `scripts/` found nothing in this checkout, so no repo mirror to sync was found here. `make sync-dev` copies only skills, agents, commands, hooks and templates (project CLAUDE.md). The core file reaches `~/.claude/` through `superclaude install`.
- **Restating docs.** `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842` restates S3 with "empty prompt" and gives no definition. It is Draft and advisory; it may take one cross-reference sentence but is not the canonical source. `:528` and `:1413` were not re-read (from doc-context.md).
- **No repo code classifies a prompt.** Grep for `terminal read` in `src` hits only `launch-level-guard.sh:500` (an allow-list entry for the read verb) and a timeout comment at `orca_worktree.py:14`. `orca_worktree.py:1611-1620` (`behind_ccsession`) reads `--screen --json`, joins `tail` lines and searches for shim markers; it never inspects `draft` and returns a bool, so it is not an idle-prompt check. Grep for `promptSuggestionEnabled`, `PROMPT_SUGGESTION`, "ghost text", "grey suggestion" and "grayed" across the repo outside `.dev` and `.git` found no match.
- **Skills.** Under `~/.claude/skills`, `--screen` or "screen read" appears only in the installed copy of `orca_worktree.py` and in `computer-use/SKILL.md` (unrelated). No `orchestration` or `orca-cli` skill teaching terminal reading was found in that search (they appear in the session's skill list; their text was not read).
- behaviour-definition: row 1. A suggestion shows only while the prompt box is empty, typing dismisses it, and Enter before accepting does not send it. Row 2 is recalled and not load-bearing: nothing says what `draft` or `tail` hold for a suggestion.

## Proposed Fix

The single fix is the Tier 1 fix narrowed to the one canonical file. Add one definition sentence next to the A3/veto text in `src/superclaude/core/WORKER-CONTRACT.md` and reference it from S3, A3 and the continuation bullets (S12 already inherits S3's conjuncts):

- "Empty prompt" means no unsent text is positively identified in the input box.
- A visible suggestion counts as not-a-draft only on evidence the D-rows confirm, such as a field difference between suggestion and draft in the read result (D2/D4/D5).
- Where the fields cannot separate the two, the state is S11: send nothing and report through L5.
- Keep `:141`, `:132` and `:173-177` unchanged. Recognising a suggestion is never by itself permission to type.

Files that change: `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`. The tests pin the new sentence and the unclassifiable-means-S11 clause, and assert the veto, S11 and S12 text are unchanged. The existing assertion at `:4007` stays valid. An optional one-line pointer in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842` keeps the reference doc in step.

## Confidence

Self-reported confidence: 0.55, under the 0.65 cap because this is `source_static` evidence on an `environment_dependent` claim.
- Evidence grounding: 0.5. The citations are read, but the incident screen text is missing.
- Runtime check: 0.0. Nothing was executed, D1-D6 are pending, and `runs-in=unknown`.
- Symptom coverage: 0.5. It explains the holding-back; it cannot show the reporter's session read the suggestion as a draft.
- Reproducibility fit: 0.0. No reproducer.
- Fix directness: 0.5. One file plus tests, but the wording depends on D5.
- Domain coherence: 1.0. Contract and tests only.

## Risks

- A loose definition weakens the veto at `:141` or the S12 protections at `:173-177`. Every conjunct and the pre-send recheck stay.
- If D5 finds no field that separates a suggestion from a draft, the fix reduces to writing down that limit; the coordinator would still hold back in the reported case.
- Turning suggestions off at the source is not part of this fix; its cost is below.

## If I'm wrong, it's probably because...

The coordinator sees a real draft and `tail` correctly, and the rules already suffice. The fault is then model misjudgement, which points to the source-side option below or to prompt wording.

## Falsification standard

Run D2 and D4 (`orca terminal read --terminal <h> --screen --json` on a disposable session) and compare. If every returned field (`tail`, `tailRows`, `draft`, `source`) is identical for a visible suggestion and for typed-but-unsent text, no plain-text distinction exists, the definition cannot be written and the fix reduces to recording the limit. If D1 shows `draft` or `tail` carrying composer text on an idle, suggestion-free prompt, the "empty" definition is also wrong.

## Evidence classification

- **Claim class**: `mixed`. The missing definition is `doc_contract`; what the read returns is `environment_dependent`.
- **Evidence class**: `source_static` plus `doc_static`.
- **Runtime check performed?**: no. No shell, and D1-D6 are pending.
- **If REFUTE verdict, coverage statement**: not applicable (AFFIRM).

## Alternatives considered

- **Suggestions off for worker sessions** (`promptSuggestionEnabled=false` in settings, or `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false` in the worker environment; row 1 names both). This removes the ambiguity at the source and the evidence supports it as the more reliable remedy. It would not touch the veto. Costs: it needs a settings or launch-environment change outside the issue scope (contract guidance and tests); it covers only workers this repo launches, not person-started sessions; a coordinator reading a session that still shows a suggestion has no rule; and no worker environment configuration was found in this repo by the search. Not proposed, because the scoped fix has not been shown unable to work (D5 unobserved). If D5 refutes a plain-text distinction, this becomes the better follow-up.
- **Change `orca_worktree.py`, the sweep or the guard to classify prompts.** There is no classifier to change, and `behind_ccsession` serves a different purpose.
- **Treat any grey text as a suggestion.** It would break the veto and risk typing over a real draft.

## Grounding gaps

- Diagnosability verdict: insufficient; see diagnosability-context.md and diagnosability-tasklist.md in this directory (the worker did not read the context card). D1-D6 are not executed, so what `tail` or `draft` hold for a suggestion is unobserved.
- The codegraph index is stale, so everything above is from Grep and Read. `docs/architecture/...:528` and `:1413` and HOW-WE-WORK.md were not read. Absence of an installed `orchestration` or `orca-cli` skill teaching terminal reads is not proven.
- Row 1 describes the desktop, VS Code and interactive UI, not this repo's Claude Code version or Orca's rendering.
- Producer check: surviving rows P1-P6 in producers.md are cited by their lines above (`:124`, `:132`, `:139`, `:141`, `:174`, `:321-324`).

Parent note: the worker's Timestamp (13:30:00Z, flagged for replacement) was replaced with the `date -u` value above. The worker's grounding-gaps path to the context card omitted the `issue-942` worktree segment; it is replaced here by the correct relative reference.
