# Hypothesis: the contract has no definition of "empty prompt" and its six gates share that one term, so a suggestion, a placeholder and a typed draft all fail the gates alike; one definition outside the API-error section, with the six gate lines left unchanged, makes the hold-back deterministic and costs no existing assertion

**Agent**: quality-engineer (run as troubleshoot-analyst, analytical lens only)
**Tier**: 2
**Timestamp**: 2026-11-30T20:02:27Z
**Cause class**: Other (specification gap, with a Substituted-primitive element: Orca's screen read drops the style that Claude Code draws)
**Claim class**: `mixed`. A `doc_contract` gap (the term is undefined) plus an `environment_dependent` read shape (Claude Code 2.1.332 with Orca 1.4.245 only).
**Evidence class**: `runtime_trace`. The captures come from the parent. I ran nothing, and the incident itself was never captured.
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned. No document defines "empty prompt" (doc-context.md "Re-frame signals"). The fix keeps :132, :141, :173 and :200 unchanged.
runs-in=coordinator-claude-session reading orca terminal output (capture venue: capture-942, Claude Code 2.1.332, Orca 1.4.245)

## Claim

Producers P1 (`WORKER-CONTRACT.md:124`), P3 (:139), P5 (:174) and P6 (:323; :321 and :324 repeat it) gate typing on an empty or idle prompt. P2 (:132) and P4 (:141) are the vetoes. None defines "empty". The read returns a suggestion, a placeholder and a typed draft all as plain text after `❯`, with no `draft` key and no style data (observed, 7 of 7 reads). I agree with Tier 1's cause and keep its definition, with the refinements below. The refined fix adds one definition bullet and edits none of the six gate lines. That keeps all existing pins intact and gives the new rule exactly one place to live. It does not make a coordinator prompt a worker whose box shows text. The owner must accept that limit or choose the launch-setting remedy.

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | `source_citation` | P1 :124, P2 :132, P3 :139, P4 :141, P5 :174, P6 :323 and :324 | I re-read these lines this turn. The terms are "an empty prompt" (:124, :174) and "an idle, empty prompt" (:139, :323, :324). Line :174 pins the phrase "an empty prompt, no running tool and no pending ask". |
| E2 | `log_artifact` | tier1-observation.md rows D1, D2, D2real-766, D2real-891, D4, D7, D8 | Prompt rows: D1 `❯ Try "refactor ccsession"`. D2 `❯` (empty, after one finished turn). D2real `❯ Refresh result.md now` and `❯ Close issue 891`. D4 `❯ MARKER-942-DRAFT`. D7 `❯` plus a `Tinkering… (0s)` spinner and `esc to interrupt`. D8 `❯ 1. Brief acknowledgement` (dialog). All have `source: screen`, `status: running` and no `draft` key. |
| E3 | `source_citation` | `tests/skills/test_worker_contract.py:241, 311, 345, 3916, 4007` | Pins and ordering that the wording must respect (section "Test impact" below). |
| E4 | behaviour | behaviour-definition: row 1 | A suggestion shows only while the box is empty, typing dismisses it, and Enter before accepting does not send it. This is documented for the interactive, desktop and VS Code UIs. It is not established for this version pair. |
| E5 | behaviour | behaviour-definition: row 2 | `draft` is documented only as "UI-only composer text excluded from tail". It is observed absent, including in D4. |

## Edge-case walk (Tier 1 definition plus my refinements)

Observed means a capture shows the read. UNVERIFIED means no capture shows it.

| State | What the coordinator must do | Read proof |
|---|---|---|
| Unaccepted suggestion | Text after `❯`, so not empty. Send nothing and report through L5 with "input box not empty, suggestion or draft, cannot tell". Never Tab, Esc or type. | Observed for text after `❯` (D2real-766, D2real-891). "Grey suggestion" comes from the coordinator's meta.json, not the read, so it is UNVERIFIED as a classification. |
| Real unsent draft | The same as above. | Observed once, one session (D4). |
| Draft plus a suggestion | The same as above. Row 1 says a suggestion shows only in an empty box, so the two should not coexist. A Tab-accepted suggestion becomes plain text. | UNVERIFIED (D6 not captured). |
| Busy | Not idle. Markers: a spinner line or `esc to interrupt` in the footer. An empty `❯` alone is never idle. Match the footer text, not the spinner verb, because the verb is likely to vary. | Observed for a running Bash tool only (D7; D7b was not clean). Thinking, streaming and compaction busy forms are UNVERIFIED. |
| Person prompt or dialog | Hold. :125 (S4) and :141 already forbid answering. Refinement: if the two-rule-line box cannot be found, treat the read as not empty (fail closed). | Observed for an AskUserQuestion dialog (D8, `❯` on an option row). A true permission dialog is UNVERIFIED (capture session in bypass mode). |
| Uncertain or stale evidence | Use S11 (:132): re-read once under L1, type nothing. The read must be taken for this decision and refreshed before sending, as :174 already requires. | The `limited` and `truncated` keys exist (observed). Their values on a clipped box are UNVERIFIED. |
| D1 placeholder on a fresh session | Text after `❯`, so not empty. I advise no carve-out: the placeholder text varies, and a `Try "` prefix test would let a coordinator type over a person's draft that starts with those characters. | Observed (D1). |
| Missing `draft` field | Not evidence of empty. Refinement: a present, non-empty `draft` also means not empty. A present, empty `draft` is not proof of empty either. | Absence observed. Presence UNVERIFIED on any version. |
| `source: screen-unavailable` or `status` other than `running` | Unknown, so S11. This is a refinement, because Tier 1's definition is silent on `source` and `status`. | UNVERIFIED. Every capture had `source: screen`. |
| Wrapped long suggestion or draft | The box is every row between the two rule lines, not one row. A second row of text with no `❯` also means not empty. | `tailRows[].wrapped` exists (observed). A wrapped box is UNVERIFIED. |

## Proposed Fix

Add one bullet, immediately after the S-table and before "Answers and acks", so it sits outside `**API-error continuation.**` … `**The resume note.**`. Leave the six gate lines unchanged. Proposed wording (inert text):

> **Empty prompt.** In this contract, "an empty prompt" and "an idle, empty prompt" are judged from one fresh `orca terminal read --terminal <handle> --screen --json` taken for this decision. All of these must hold: `source` is `screen` and `status` is `running`; the input box (every row between the two rule lines above the footer) holds only a lone `❯`; there is no spinner line, no `esc to interrupt` in the footer and no option or permission dialog text; and `draft` is absent or empty. Any text after `❯`, whether a placeholder, a grey suggestion or typed text, means the prompt is not empty. The read cannot tell a suggestion from an unsent draft, and an absent `draft` field proves nothing. The coordinator therefore never types, clears, tabs or accepts anything to find out. It sends nothing and reports through L5 that the input box is not empty. A box row that is missing, clipped, stale or unreadable is unknown (S11). An empty prompt is a required condition of the gates that name it, never a reason to type by itself.

Files:
- `/home/coder/workspaces/worktrees/IronClaude/issue-942/src/superclaude/core/WORKER-CONTRACT.md`
- `/home/coder/workspaces/worktrees/IronClaude/issue-942/tests/skills/test_worker_contract.py`

## Test impact

Existing assertions:
- None breaks, because no gate line changes. Tier 1's plan to edit P1, P3, P5 and P6 would put these at risk:
  - `:241` pins "including W, transcript age, no `worker_done`, an empty prompt, no running tool and no pending ask", which must stay verbatim in :174.
  - `:4007` pins "idle-prompt probe shows an idle, empty prompt" in the "Continuation of a person's move out of In review" bullet (:323).
  - `:3916` requires `_WO_STEP2_NO_SEND` (defined at :3778) to come before the first "the idle-prompt probe" in the Wake order bullet. Do not add that phrase earlier in :321.
- The line-311 and line-345 pins stay valid:
  - `:311` ("These observations are not a screen-text classifier or proof of real worker recovery") sits in `api-error-boundaries`.
  - `:345` ("On silence, a passed deadline, `unverifiable` liveness or screen text alone, the coordinator never:") is in `liveness-never-on-silence`.
  - Do not repeat `:311`'s or `:247`'s phrases in the new bullet. `test_api_error_check_fails_when_individual_clause_removed` (:1201) requires `body.count(phrase) == 1` within the API-error section only, and the new bullet sits outside it.
- Name the new rule without the `api-error-` prefix. The prefix routes `_check_rule` (:856) into the API-error subsection.

New checks, copying the existing `RULE_PHRASES` pattern:
- Add a `RULE_PHRASES` entry, for example `"prompt-empty-definition": (None, [...sentence fragments...])`. This auto-parametrizes `test_rule_check_fails_when_rule_removed` (:1241) and the presence test (:1012).
- Add exact-line pins for the six unchanged gates, in the style of `_WO_STEP2_NO_SEND` (:3778) and the `_bullet(...)` tests (:4001-4010). The new text must not touch :132, :141, :173 or :200.
- Add negative pins that fail on permissive wording ("treat a suggestion as empty", "placeholder counts as empty"). Pin "not empty" and "never types, clears, tabs or accepts" instead.
- Add an order or position check that the definition appears once, before "**Answers and acks.**" and outside the API-error section (copy the `text.count(heading) == 1` style at :859).
- UNVERIFIED: whether any size or line-count cap tests exist for the contract file. I did not search for them.

## Wording risks

- "Empty prompt" appears with three phrasings at six gates. One definition covers all of them, but the S3 and A3 gates also say "idle". The bullet defines both terms and the busy markers.
- Too permissive: typing over a person's draft would append to it (inferred, UNVERIFIED) and Enter would submit both. Hence no placeholder or suggestion carve-out.
- Too strict: row 1 says Claude Code can suggest a next prompt after any response. Two of the three post-turn reads (D2real-766 and D2real-891, both from worker sessions) showed one. Idle workers with a suggestion will therefore be held and reported through L5. This is the reported symptom, now made explicit. A fresh worker that never got its brief shows the D1 placeholder, and :121 does not gate its L2 on an empty prompt. Whether S0 is affected is UNVERIFIED, and this fix does not change S0.
- Tier 1 cites "D5" as its reference-context value, but tier1-observation.md has no D5 row. That cell is unsupported. (Orchestrator note: the D5 row exists in diagnosability-tasklist.md as a comparison of D2real and D4, not in tier1-observation.md.)

## Confidence

Self-reported: 0.55 (`mixed` claim and no incident capture, so the 0.65 cap applies).
- Evidence grounding: 0.5. Six source lines I re-read and seven captures from another session pair.
- Runtime check: 0.5. Captured reads only; D6, a true permission dialog, wrapped boxes and `screen-unavailable` are untested.
- Symptom coverage: 0.5. It explains the hold-back but not which gate fired in the incident.
- Reproducibility fit: 0.5. The captures stand in for the incident.
- Fix directness: 0.5. It removes the ambiguity and the test risk, but does not restore prompting.
- Domain coherence: 1.0. The wording matches the contract, the read shape and the documented UI.

## Risks

- If the owner reads the issue as "coordinators should prompt despite a suggestion", this fix does not deliver that, and the hold-back stays.
- A later Orca or Claude Code version may fill `draft` or add style data, which makes the "cannot tell" sentence stale.
- The two-rule-line box layout is untested for dialogs and wrapped text; the fail-closed clause covers that.
- Docs mirror: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842` restates S3 and defines nothing. Whether a copy of the contract exists under `.claude/` or `plugins/` is UNVERIFIED (the system-architect card found none).

## If I'm wrong, it's probably because...

The incident's hold-back came from a stale-evidence S11 hold or from a different Claude Code and Orca pair whose read did carry a distinguishing field.

## Falsification standard

No discriminating falsifier established for the incident mechanism: the incident's screen text and the gate that fired were never captured, so no two mechanisms predict different observables. For the fix's factual premise, Tier 1's probe stands: in one session, read once with a suggestion shown, type text without pressing Enter, and read again. If any field other than the prompt-row text differs in 2 same-session pairs, the "cannot tell" sentence is false and the definition must change. Missing or errored reads count as unobserved, not false.

## Evidence classification

- **Claim class**: `mixed`. A contract gap plus a read shape seen on one version pair.
- **Evidence class**: `runtime_trace`. The captures come from the parent; I ran nothing.
- **Runtime check performed?**: no. This worker has no shell, and the launch guard blocks reading other terminals.
- **Coverage statement**: not applicable (AFFIRM). Not inspected, and capable of flipping the verdict: the incident screen, D6, a true permission dialog, thinking or streaming busy states, `screen-unavailable`, wrapped boxes and other versions.

## Runtime check needed (inert plan for the parent, disposable session only)

The prerequisite is a disposable Claude Code session with bypass mode off. The commands are `orca terminal read --terminal <handle> --screen --json` and, for typing in the disposable session only, `orca terminal send --terminal <handle> --text "<t>"`. The `send` form without `--enter` is UNVERIFIED, so confirm it with `orca help terminal send` first. Record the `❯` rows, the key sets, the footer, and the `limited` and `truncated` values for each read.
1. Suggestion: finish a turn until a grey suggestion shows, then read twice 5 seconds apart.
2. D6: with a suggestion shown, type one character and read. Expected: the suggestion is gone and the box shows `❯ x`.
3. Draft plus append: type `abc`, send `x` without Enter, and read. Expected `❯ abcx`, which confirms the append hazard.
4. Busy: read during a long model turn with no tool, during a tool, and during compaction. Note the footer text and whether the verb varies.
5. Permission dialog: trigger a Bash permission request outside bypass mode and read. Check whether the box row and rule lines exist.
6. Uncertain evidence: read an exited terminal, and read immediately after a send. Record `source`, `status`, `limited` and `truncated`.
7. Wrapped box: send a draft longer than the terminal width and read it.
8. Fresh session: repeat D1 twice and note whether the placeholder text changes.

## Alternatives considered

- Disable suggestions at worker launch (`promptSuggestionEnabled: false` or `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false`, behaviour-definition: row 1). This is probably the stronger remedy, but the launch site is outside the scoped file and its effect on workers is UNVERIFIED.
- The `· ← 1 agent` footer difference as a draft marker (D4 only). Rejected: one capture, cause unknown.
- A `Try "` placeholder carve-out. Rejected as too permissive.

## Grounding gaps

- The incident's screen, versions and frequency are unknown, so "the incident looks like the captures" is an inference.
- Diagnosability verdict: partial (see `/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/diagnosability-context.md`). D6, a true permission dialog and a suggestion in the disposable session are untested.
- I did not read the test body at :1012. Its role as the presence test is inferred from the grep.
- I did not run codegraph or Augment, as instructed.

Files read:
- `/home/coder/workspaces/worktrees/IronClaude/issue-942/src/superclaude/core/WORKER-CONTRACT.md`
- `/home/coder/workspaces/worktrees/IronClaude/issue-942/tests/skills/test_worker_contract.py`
- `/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/tier1-hypothesis.md`
- `/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/tier1-observation.md`
- `/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/behaviour-definitions.md`
- `/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/execution-locus.md`
- `/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/doc-context.md`
