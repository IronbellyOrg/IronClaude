# Documentation Context Card

**Generated**: 2026-11-30T13:06:30Z
**Wave**: 1.5
**Scope**: src/superclaude/core/WORKER-CONTRACT.md

## Release context

- **Release**: None found
- **Artifacts**: none
- **Summary**: No PRD, TDD, spec or roadmap under .dev/releases/current or complete scopes prompt observation or the input veto.
- **Confidence**: n/a

## Architectural docs consulted

- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` — verdict: `unknown` — restates S3 (line 842) with "an empty prompt" and does not define how an empty prompt is judged; cites `orca terminal read --screen` reading `result.terminal.tail` (lines 528, 1413). Status: Draft.
- `docs/designs/sc-issue-claim-pipeline-flag.md` — verdict: `unknown` — uses `orca terminal read --screen` only for the launch-time ccsession shim check.
- `docs/designs/orchestrator-mode.md` — verdict: `unknown` — design for issue 339 Phase 1; WC-16 wording approved; not read for the idle-prompt probe.

> CAUTION: all three docs are `unknown` per the Section 2 currency check (file times are the checkout time); treat their claims as advisory, not authoritative.

## Restrictions / decisions that constrain the fix

- `src/superclaude/core/WORKER-CONTRACT.md:141` (input veto) — "Input veto: never interrupt; never type into a busy, S11 or S4 session; never answer a person prompt. Without a positive idle identification, skip to A4."
- `src/superclaude/core/WORKER-CONTRACT.md:132` (S11) — "no typed input while S11"
- `src/superclaude/core/WORKER-CONTRACT.md:139` (A3) — "only when the probe positively shows an idle, empty prompt"
- `src/superclaude/core/WORKER-CONTRACT.md:173` (S12) — "These observations are not a screen-text classifier ... Empty input ... alone is never permission to type."
- `src/superclaude/core/WORKER-CONTRACT.md:175,177` (S12) — protected sessions and pre-send recheck.
- `src/superclaude/core/WORKER-CONTRACT.md:200` — "screen text alone" never authorizes the listed actions.
- `src/superclaude/core/WORKER-CONTRACT.md:171` — observer and sweep stay read-only, no send verb.
- `src/superclaude/core/WORKER-CONTRACT.md:156` (L2) — "1 per incident, 2 per lineage; a nudge with no turn start still counts"

## Re-frame signals

- No documentation says how to judge "an empty prompt", so the contract does not state that the coordinator should treat unaccepted suggestion text as an empty prompt, nor forbid it; the reported behaviour (holding back) is what the written veto produces when the input box is not provably empty. It is a gap in the rules, not a violation of them.
- Any fix must keep line 141, 132, 173 and 175 intact: recognising a suggestion is never by itself permission to type.

## Run 2 note (reuse, 2026-11-30T19:55Z)

Wave 1.5 branch outputs and this card are reused unchanged from run 1 (/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/doc-context.md, generated 2026-11-30T13:06:30Z). Reason: `git diff --stat HEAD -- src tests docs` is empty and HEAD is still aa48fb18e, so the documents and contract lines they cite are byte-identical; re-dispatching three branches would repeat the same retrieval. Currency verdicts stay `unknown`.

Updated re-frame signal (from captures D1-D8, see tier1-observation.md): the reported hold-back is not only a gap in the rules. On Claude Code 2.1.332 with Orca 1.4.245 the screen read returns a grey suggestion and a typed, unsent draft as the same plain text after `❯`, with no `draft` field and no style field, so the written veto (:141) cannot be satisfied by any text-only judgement while the box is non-empty. A fix that tries to tell the two apart from this read would contradict :173 and :200 (screen text alone never authorizes typing).
