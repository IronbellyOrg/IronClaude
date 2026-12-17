# Hypothesis: the contract never defines "empty prompt", and the screen read it relies on shows a suggestion and an unsent draft as the same text after `❯`, so every gate that needs an empty prompt holds back

**Agent**: root-cause-analyst (run as troubleshoot-analyst, analytical lens only)
**Tier**: 1
**Timestamp**: 2026-11-30T19:56:58Z
**Cause class**: Other (specification gap, with a Substituted-primitive element: the Orca screen read drops the style that Claude Code draws)
**Claim class**: `mixed`. This is a `doc_contract` gap (the term is undefined) plus an `environment_dependent` read shape (Claude Code 2.1.332 and Orca 1.4.245 only).
**Evidence class**: `runtime_trace`. The evidence is captured reads of real sessions, but the incident itself was never captured.
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned. No document defines "empty prompt" (doc-context.md "Re-frame signals"). The hold-back matches :141, :173 and :200, and the proposed fix keeps all of them.
runs-in=coordinator-claude-session reading orca terminal output (capture venue: capture-942, Claude Code 2.1.332, Orca 1.4.245)

## Claim

Six gates in WORKER-CONTRACT.md send nothing unless the prompt is idle and empty: P1 (:124), P3 (:139), P5 (:174) and P6 (:323, :321 and :324 repeat it), plus the vetoes P2 (:132) and P4 (:141). The contract never says how a coordinator judges "empty". The only input is `orca terminal read --screen --json`, which returns no `draft` field and no style field. A suggestion and a typed, unsent draft both arrive as plain text after `❯` (observed). A coordinator therefore cannot satisfy "positively shows an empty prompt" while any text follows `❯`, and it holds back. This is the reported symptom. Inferred, not observed: the incident session behaved like the captured pair.

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | `source_citation` | P1 `WORKER-CONTRACT.md:124`, P3 `:139`, P4 `:141`, P5 `:174`, P6 `:323` | Each gate needs an "empty prompt" or "idle, empty prompt". P2 (`:132`) and P4 (`:141`) are the vetoes. Per the brief's verified line facts, :173 says empty input alone never permits typing and :200 says screen text alone never authorizes the listed actions. None of the six rows defines the term. |
| E2 | `log_artifact` | `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/D2real-891-grey-suggestion.raw.json:82` and `D4-typed-draft.raw.json:19` | The suggestion read has `❯ Close issue 891` and the draft read has `❯ MARKER-942-DRAFT`. Both sit between the two rule lines above the footer. `tailRows` holds only `wrapped` and `trailingSpaces` in both. Neither read has a `draft` key (D4 lines 5-84; D2real-891 lines 5-399). |
| E3 | `log_artifact` | `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/D7-busy-tool-running.raw.json:17,21,23` | While busy, the box row is an empty `❯`, with a `Tinkering… (0s)` spinner line and `esc to interrupt` in the footer. An empty row alone therefore does not mean idle. The busy markers are what separate the states. |
| E4 | `log_artifact` | tier1-observation.md rows D1, D2real-766 and D8, plus the footer note | D1 shows a placeholder `❯ Try "refactor ccsession"`. D8 shows `❯ 1. Brief acknowledgement` with `Enter to select · ↑/↓ to navigate · Esc to cancel`, an option dialog only. Only D4's footer lacks `· ← 1 agent` (single capture, cause unknown, not a rule). |
| E5 | behaviour | behaviour-definition: row 1 | Claude Code shows a suggestion only while the box is empty, typing dismisses it, and Enter before accepting does not send it. This is documented for the interactive, desktop and VS Code UIs. It is not established for this version pair, but E2 is consistent with it. |
| E6 | behaviour | behaviour-definition: row 2 | `draft` is documented only as "UI-only composer text excluded from tail". It is now observed absent in all 7 reads, including the typed one. |

## Proposed Fix

Define "empty prompt" once in the contract, in terms of fields the captures prove:
- A fresh `--screen` read whose box row (the `❯` row between the two rule lines above the footer) has nothing after `❯`.
- No busy marker (spinner line or `esc to interrupt`) and no dialog text.
- Text after `❯` is never empty, including a placeholder or a suggestion.
- An absent `draft` field is not evidence.

P1 (:124), P3 (:139), P5 (:174) and P6 (:321-324) then use that term. P2 (:132), P4 (:141), :173 and :200 stay unchanged. State the limit: the read cannot tell a suggestion from a draft, so with text after `❯` the coordinator sends nothing and reports through L5. It never types, clears or accepts anything to find out.

Files:
- `/home/coder/workspaces/worktrees/IronClaude/issue-942/src/superclaude/core/WORKER-CONTRACT.md`
- `/home/coder/workspaces/worktrees/IronClaude/issue-942/tests/skills/test_worker_contract.py`

Tests:
- Existing: the assert at `test_worker_contract.py:4007` requires the literal `idle-prompt probe shows an idle, empty prompt` in P6's text, so keep that phrase.
- New: pin the definition sentence, the limit sentence, and that :132, :141, :173 and :200 are unchanged.

Stated plainly, this fix makes the hold-back deterministic and reported. It does not make a coordinator prompt a worker whose box shows a suggestion.

## Confidence

Self-reported: 0.6. The card is `mixed` and the incident was never captured, so I apply the 0.65 cap voluntarily.
- Evidence grounding: 0.5. Source lines and 7 captures are cited, but the captures come from a different session pair.
- Runtime check: 0.5. This rests on captured reads only; I ran nothing, and D6 (suggestion, then typing) is untested.
- Symptom coverage: 0.5. It explains the hold-back but does not show which gate fired in the incident.
- Reproducibility fit: 0.5. The captures are a stand-in for the incident, not a reproduction of it.
- Fix directness: 0.5. The fix removes the ambiguity but does not restore prompting in the suggestion case.
- Domain coherence: 1.0. The mechanism fits the contract text, the read shape and the documented UI behaviour.

## Risks

- A fresh worker showing the D1 placeholder would also count as non-empty and be held, where it may be prompted today. S0 workers are briefed by `worker-start`, not typed to, so this is likely low, but it is UNVERIFIED.
- If a later Orca or Claude Code version fills `draft` or adds style data, the "cannot tell" sentence becomes stale and over-restrictive.
- Defining the box row by the two rule lines depends on this UI layout; D8 and a true permission dialog are not covered.

## If I'm wrong, it's probably because...

The incident session ran a version pair where the read did carry a distinguishing field, or the hold-back came from a different gate (for example a stale-evidence S11 hold) than the six rows listed.

## Falsification standard

# Discriminator: does the read separate a suggestion from a draft
Hypothesis A: in one session on one version pair, no field of the read other than the prompt-row text differs reliably between a shown suggestion and an unsent draft.
Hypothesis B: some field (`draft`, a style field, or the footer hint) differs reliably, and the coordinator ignored or misjudged it.
Observable that differs: "a field other than the prompt-row text differs between the suggestion read and the draft read in at least 2 same-session pairs" (boolean). It is read from `.result.terminal` of `orca terminal read --terminal <handle> --screen --json` (provenance: tier1-observation.md).
Exact probe: in one session, read once while a suggestion is shown, type text (Enter not pressed), read again, and compare key sets, `tailRows` and footer. A complete pair reduces to true or false. An empty, errored or `screen-unavailable` read is unobserved.
Primitive under dispute, fetched verbatim: `orca help terminal read`: "When present, draft is UI-only composer text excluded from tail; never treat it as terminal output or a submitted instruction." and "Fields other than handle, status, tail, truncated, and nextCursor may be absent." Claude Code (row 1): "Start typing to dismiss it".
Reference-context value: false. This is from D5 and compares two different sessions, so it is not a same-session control.

| Probe result | A | B |
|---|---|---|
| true | refuted (for that version pair) | consistent |
| false | consistent, not confirmed | inconclusive for the incident (version pair unknown) |

Falsifier sentence: "If a field other than the prompt-row text differs between the suggestion read and the draft read in 2 same-session pairs, A is false and the 'cannot tell' limit sentence must be rewritten."

## Evidence classification

- **Claim class**: `mixed`. A contract gap plus a read shape that was observed for one version pair.
- **Evidence class**: `runtime_trace`. Real reads were captured, but from a disposable session and two worker sessions, not the incident.
- **Runtime check performed?**: no. I ran no command; the coordinator's captures are consumed as data.
- **Coverage statement**: not applicable (AFFIRM). Not inspected, and capable of changing the verdict: the incident screen text, D6, a true permission dialog, and other Claude Code or Orca versions.

## Alternatives considered

- Disable suggestions at worker launch (`promptSuggestionEnabled: false` or `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false`, behaviour-definition: row 1). This is probably the better root remedy, because the box would then be empty and coordinators could prompt. I offer it as an alternative, not a second fix, because the launch config site is outside the scoped file and its effect on workers is UNVERIFIED.
- Use the `· ← 1 agent` footer difference as a draft marker. Rejected: it is a single capture with an unknown cause, and relying on it would breach :173 and :200.

## Grounding gaps

- The incident's screen text, versions and frequency were never captured; "the incident behaves like the captured pair" is an inference.
- The Diagnosability verdict is partial (see `/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/diagnosability-context.md`). D6, a true permission dialog and a suggestion in the disposable session are untested.
- The "grey" label on D2real comes from the coordinator's meta.json, not from any read field.
- I did not re-Read :132, :173, :200 and :321; they are cited from the brief's verified line facts. I did re-Read :124, :139, :141, :174, :323 and :324.
- The codegraph and Augment tools were not used, as instructed.
