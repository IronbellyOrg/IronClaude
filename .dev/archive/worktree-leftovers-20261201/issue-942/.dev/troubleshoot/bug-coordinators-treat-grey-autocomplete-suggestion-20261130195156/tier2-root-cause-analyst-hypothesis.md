# Hypothesis: the contract's "empty prompt" gates are undefined, and the only screen read a coordinator has shows a suggestion and an unsent draft as the same text after `❯`; the hold-back is a contract gap and also a correct use of the veto

**Agent**: root-cause-analyst (run as troubleshoot-analyst, analytical lens only)
**Tier**: 2 (independent)
**Timestamp**: 2026-11-30T20:00:39Z
**Cause class**: Other (specification gap with a substituted-primitive element: the Orca screen read drops the style Claude Code draws)
**Claim class**: `mixed` (a `doc_contract` gap plus an `environment_dependent` read shape for Claude Code 2.1.332 and Orca 1.4.245)
**Evidence class**: `runtime_trace` (captured reads; the incident itself was never captured)
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned. No document defines "empty prompt", and the hold-back is what :141, :173 and :200 produce.
runs-in=coordinator-claude-session reading orca terminal output (capture venue: capture-942, Claude Code 2.1.332, Orca 1.4.245)

## Claim

I agree with Tier 1. WORKER-CONTRACT.md has six gates that need an idle, empty prompt: P1 (:124), P2 (:132, the veto), P3 (:139), P4 (:141, the veto), P5 (:174) and P6 (:323, with :321 and :324 repeating it). None of them says how a coordinator judges "empty". The screen read gives a suggestion and a typed, unsent draft as identical text after `❯`. A coordinator therefore cannot say it "positively" sees an empty prompt, and it holds back. The hold-back is both a contract gap (the term is undefined, so the behaviour is unreported and varies by coordinator) and a correct use of the veto (nothing here lets a coordinator type over unknown text).

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | `source_citation` | P1 `WORKER-CONTRACT.md:124`, P3 `:139`, P4 `:141`, P5 `:174`, P6 `:321-324` (re-read this run) | Every gate needs an "empty prompt" or "idle, empty prompt". :141 says "Without a positive idle identification, skip to A4". :173 says "Empty input ... alone is never permission to type". No row defines the term. |
| E2 | `log_artifact` | `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/D2real-766-grey-suggestion.raw.json:89` and `D4-typed-draft.raw.json:19` | Suggestion: `❯ Refresh result.md now`. Draft: `❯ MARKER-942-DRAFT`. Both sit between two rule lines above the footer. `tailRows` holds only `wrapped` and `trailingSpaces`. There is no `draft` key and no style field (D4 lines 5-84, D2real-766 lines 5-434). |
| E3 | `log_artifact` | `D1-idle-empty.raw.json:16`, `D8-question-dialog.raw.json:11,25,29,36` | D1's placeholder `❯ Try "refactor ccsession"` is text after `❯`, so a fresh idle session is also non-empty. D8 shows `❯` on submitted history rows (lines 11, 25) and on a selected option (line 29), with the dialog text `Enter to select · ↑/↓ to navigate · Esc to cancel` (line 36). So `❯` alone does not mark the input box. |
| E4 | `source_citation` | `docs/designs/issue-watcher-status-pipelines.md:178,193`; `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842,864` | Both restate "idle empty prompt" with no definition. |
| E5 | behaviour | behaviour-definition: row 1 and row 2 | A suggestion shows only while the box is empty, and typing dismisses it (documented for other UIs). `draft` is absent in all captures, including the typed one. |

## Proposed Fix

I agree with Tier 1's fix and refine it. Define "empty prompt" once in WORKER-CONTRACT.md, near the S3 row, and have P1, P3, P5 and P6 point to it.

- Empty means a fresh `--screen` read where the input-box row has nothing after `❯`. The input-box row is the last `❯` row, between the two rule lines directly above the footer.
- `❯` on earlier rows is submitted history (D4 line 13, D8 lines 11 and 25), and `❯ 1.` with dialog text is a dialog (D8). Neither is the input box.
- Text after `❯` is never empty, including a placeholder (D1) or a suggestion (D2real).
- The empty box must come with no spinner line and no `esc to interrupt`, because D7 shows an empty box while busy.
- An absent `draft` field is not evidence of anything.
- State the limit: the read cannot tell a suggestion from a draft. With text after `❯`, send nothing and report through L5. Never type, clear or accept anything to find out.

P2, P4, :173 and :200 stay unchanged, and the literal phrase `idle-prompt probe shows an idle, empty prompt` stays in P6 for `tests/skills/test_worker_contract.py:4007`. The fix makes the hold-back deterministic and reported. It does not make a coordinator prompt a worker whose box shows a suggestion.

Files:
- `/home/coder/workspaces/worktrees/IronClaude/issue-942/src/superclaude/core/WORKER-CONTRACT.md`
- `/home/coder/workspaces/worktrees/IronClaude/issue-942/tests/skills/test_worker_contract.py`

## Confidence

Self-reported: 0.6. I apply the 0.65 cap for a `mixed` claim with no incident capture.
- Evidence grounding: 0.5. Source lines and captures are cited, but the captures come from other sessions.
- Runtime check: 0.5. I ran nothing and relied on supplied captures.
- Symptom coverage: 0.5. It explains the hold-back but not which gate fired in the incident.
- Reproducibility fit: 0.5. The captures stand in for the incident.
- Fix directness: 0.5. It removes the ambiguity but does not restore prompting.
- Domain coherence: 1.0. The contract text, the read shape and the documented UI behaviour fit.

## Risks

- A fresh worker showing the D1 placeholder would count as non-empty and be held, where a coordinator may prompt it today (UNVERIFIED).
- If a later Orca or Claude Code version fills `draft` or adds style data, the "cannot tell" sentence becomes stale.
- The box-row definition depends on this layout. A true permission dialog was not captured.

## If I'm wrong, it's probably because...

The incident session ran a version pair whose read did carry a distinguishing field, or the hold-back came from another rule (for example a stale-evidence S11 hold) than the six rows listed.

## Falsification standard

No discriminating falsifier established. The only probe that would separate the mechanisms (a same-session read of a suggestion, then of typed text) needs a new capture. This session cannot read or type into another terminal. Tier 1's D4-versus-D2real comparison is across two sessions, so it is not a same-session control. Missing evidence: D6 (suggestion then typing in one session) and the incident's own screen text.

## Evidence classification

- **Claim class**: `mixed`. A contract gap plus a read shape seen for one version pair.
- **Evidence class**: `runtime_trace`. Real reads, but not from the incident.
- **Runtime check performed?**: no. I could not run commands, and the captures are data.
- **Coverage statement**: not applicable (AFFIRM). Not inspected, and able to change the verdict: the incident screen, D6, a real permission dialog, other Claude Code or Orca versions, and the Orca worker-launch code (outside this repo).

## Findings on the four questions

**(a) Other rules.** In `src/superclaude`, "empty prompt" and "idle-prompt probe" appear only in WORKER-CONTRACT.md. No rule, playbook or skill tells a coordinator to treat a suggestion as empty, and none tells it to type over text. A search for "ghost" and "grey suggestion" in src found nothing relevant. `promptSuggestionEnabled` and `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` appear nowhere in the repo outside `.dev/`.

**(b) Other consumers.**
- `docs/designs/issue-watcher-status-pipelines.md:178,193` repeat the probe rule for continuations.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842,864` repeat S3 and A3.
- Tier 1 missed one thing: those two docs cite stale contract lines. The design doc says "lines 136 to 138" and the reference says `:143` and `:135`, but A3 is now at :139. This is cosmetic. Neither doc defines the term.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` and `src/superclaude/hooks/scripts/launch-level-guard.sh` mention terminal reads. I did not open them beyond file-level matches. Tier 1 reported that `orca_worktree.py:1611-1620` keeps only `tail`.

**(c) Captures.** I re-read D1, D2real-766, D4 and D8. Nothing contradicts Tier 1, and four details extend it.
- D4 is the only footer lacking `· ← 1 agent`. It is a single capture, and D8 has no footer to compare. The text is consistent with Tier 1's rejection of it as a rule.
- `❯` also starts submitted history rows (D4 line 13, D8 lines 11 and 25), so a "last `❯`" shortcut is unsafe. The definition should name the box row by position.
- D8 ends on a rule line with no footer.
- D2real-766's "grey" label comes only from meta.json, not from any field in the read.

**(d) Gap or correct veto.** Both. The veto is correct, because :173 and :200 forbid acting on screen text alone and the read cannot tell the cases apart. The gap is the missing definition, which leaves each coordinator to improvise. The incident phrasing "mistook it for unsent user text" is only inference.

## Alternatives considered

- Turn suggestions off at worker launch. This is the better root remedy for restoring prompting, but I give it only as an alternative, not a second fix. In this repo I found no site that builds worker launch settings: `promptSuggestionEnabled` and `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` have no match outside `.dev/`. `src/superclaude/skills/ccsession-tag/ccsession-orca` only passes `--claude-args` to `ccsession` (lines 186, 189, 261, 263), and `worker-start` is Orca's code. UNVERIFIED: whether setting the variable or setting in either place reaches workers. It would also need a per-worker or user-level settings change outside this contract.
- Use the footer difference as a draft marker. Rejected: one capture, unknown cause, and it would breach :173 and :200.

## Grounding gaps

- The incident's screen text, versions and frequency were not captured.
- D6, a true permission dialog and a suggestion in the disposable session are untested.
- I did not open the full `orca_worktree.py` or `launch-level-guard.sh` read paths.
- Diagnosability verdict is partial (see `/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/diagnosability-context.md`). Calibration should treat this as a Tier 2 agreement, not an independent confirmation, because it shares Tier 1's captures.

Skipped or unchecked: I did not read D2real-891 or D7 directly (Tier 1 and SUMMARY.md cover them), and I did not open `tests/skills/test_worker_contract.py:4007` myself.
