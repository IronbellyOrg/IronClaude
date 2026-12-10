# Review 3: the headless correction (design.md and summary.md)

Scope: only the changed parts (`git diff HEAD`): design D5.2, D5.3 rows G10 and G12, D5.8, D5.9, section 13 item 2, section 15 row 28, section 16 row 13, section 17; summary section 2 bullets "Three tiers" and "Time", the new cost paragraph, question 13, section 9. Read-only apart from this file.

## Result in one line

The owner's correction itself is carried out (question 13 is No in both files, the flip and the conflict with the 16 Nov ruling are stated, no place lets a runner use `claude -p`). Two of the "headless" claims it rests on are false against the source, so the list of dropped steps and the numbers built on it have a wrong premise. 2 blocking.

## BLOCKING

**B1. D06 Steps 7 to 9 are not headless; the guide runs them in an interactive session.**
- Source: `docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md` line 117 heads Tier C "interactive Claude Code sessions", and line 119 says "Steps 7-9 also run in an interactive session but start many subagents and take tens of minutes to hours, so they carry `[API-LONG]`". Each Do block is `cd /tmp/d06/proj && claude` and a typed `/sc:` line (lines 186 to 190, 217 to 221, 273 to 275). There is no `claude -p` or `--print` in the file.
- The label "headless" comes from `research/guides.md` (line 69 "7-9 headless `[API-LONG]`", line 97, line 124), which misreads the cost tag. The 5.0.0 testers also parked Step 9 "under the headless ruling" (guides.md line 36), but the ruling text names sprint, cli-portify, roadmap, tasklist, reflect and eval, not `/sc:implement`.
- Consequence: D5.2 drops three interactive steps with a reason that is false, marks them `[NOT RUN: headless]`, and states "an end-to-end `/sc:implement` run is covered only by the cheap checks" as a coverage consequence. The 57 (Tier C), the 3.5 h subtracted in D5.9, the "up to about 11.5" hours and the cost paragraph's "14 to 18 / 9 to 13" all move if these steps stay. With them kept: 60 Tier C steps, high end about 15 h, cost about 14 to 22 h one after another (9 to 17 elapsed).
- Fix, owner's choice: (a) keep D06 Steps 7 to 9 as interactive Tier C steps and drop only the truly headless ones (D12 Steps 17 and 18, RB5 six calls), or (b) keep them dropped but on the owner's other stated ground (less token-heavy, long run), say so, do not call them headless, and put the choice to the owner as its own flip. As written, the design tells the owner the ruling forces something it does not.

**B2. `superclaude eval run --suite real` does not start headless `claude` (and in this tree starts no `claude` at all).**
- Source: `src/superclaude/cli/eval/suites/real.yaml` header says every eval "drives a Claude Code subprocess through the vendored PTY harness", that is the interactive REPL, not `claude -p`. `src/superclaude/cli/eval/commands.py` lines 1386 to 1402: `_resolve_executor_factory()` always returns `_NullLifecycleExecutor` ("production wiring ... lands with the vendored PTY harness (M5 / M6)"), and line 1881 prints a WARNING that results are not authoritative. `ClaudeProcessAdapter` (the `claude --print` path) is defined but not wired. The 5.0.0 guide D15 (lines 22 and 23) says the same: the null executor "starts no Claude process".
- Consequence: the G10 edit "(the `real` eval suite is not run: it starts headless `claude`, D5.2)" and the clause "and the `real` eval suite" in section 15 row 28 and in summary "Three tiers" give a false reason. The true position is: a run of `real` today proves nothing (null executor), and D15 Step 8 (`--no-pty`, all SKIPPED, Tier B) still runs. G10 must say that instead; the "cut" row 28 should not list the suite as a headless cut. Also the cross-reference is broken: D5.2 does not name the `real` suite at all, so "D5.2" in G10 and row 28 points at text that does not make the claim.

## MEDIUM

**M1. D14 Step 17 is a proxy run, not headless, and carries no `claude`.** `D14-swarm.md` lines 536 to 550: `superclaude swarm run --transport openai_compat` with proxy credentials; no `claude -p`. It is dropped under the "swarm in backlog" ruling or the proxy credentials, not the headless ruling. The marker `[NOT RUN: headless]` is a misnomer for it (D12 Step 18 mixes three proxy calls and one headless scorer session, so "headless" is right only in part). Nothing else rests on it; rename the marker (for example `[NOT RUN: 16 Nov ruling]`) in D5.2, section 13 item 2 and row 28 together.

**M2. The new test in section 13 item 2 is too narrow.** It checks the literal `claude -p`. The only real headless call in the kept guides is written `claude --print` (D12 Step 17, line 578; also the printed command text in D12 Steps 7 and 8). The test would pass on an unmarked D12 Step 17, and the printed `claude --print ...` lines in D12 Steps 7 and 8 (Tier B, stub, expected output, legitimate) would need an exemption. Define the pattern as `claude (-p|--print)` and say the Tier B expected-output lines are excluded.

## NOTE

- N1. Arithmetic checks out. Tier C count: 63 less 6 is 57 (D06 7, 8, 9; D12 17, 18; D14 17 is six steps; they are exactly the guides' 6 `[API-LONG]` or `[PROXY]` steps, guides.md line 109). The RB5 six `claude -p` calls are not among the 63 (they are an RB measurement), so they are rightly not subtracted from 63. Hours: guides' high end 745 min = 12.4 h; D06 Steps 7 and 8 (120) plus Step 9 (90) = 210 min = 3.5 h; 12.4 less 3.5 = 8.9; plus 2.6 = 11.5. Low end 4.6 + 2.6 = 7.2, "about 7". The text correctly says D12 and D14 proxy steps stay in the 12.4, so it is an upper bound. Per B1, these numbers are right for the premise, not for the truth.
- N2. Cost paragraph: 7 + 7 = 14 and 7 + 11.5 = 18.5 (stated "about 14 to 18"; say "about 14 to 19"); 2 + 7 = 9 and 2 + 11.5 = 13.5 ("9 to 13", say "9 to 14"). 49 rows = 13 + 18 + 18 matches D6.9. The 10-minute reviewer wait matches `refs/augment-poll.md` line 118 (timeout default 600 s). Three passes matches D6.6. The paragraph is long and uses "pr-submit run"; it is one paragraph, plain enough.
- N3. The Tier C high end includes D07 Steps 6 to 13 (3 h), which D5.9 also lists as work "a person must do" (2 to 3 hours on top). The cost paragraph counts it in the live-session figure and again in the person figure. Say once that D07 is a person doing it inside the live session.
- N4. The RB5 six `claude -p` calls rest only on `research/guides.md` (lines 40 and 124); no step file in the repo holds them, so I could not check them against a guide. Accept as sourced from the 5.0.0 ledger.
- N5. Item (5) checks: no em or en dashes in design.md or summary.md (counted by byte, 0 and 0); no `integration` or `master` anywhere in either file; new text uses "staging" only as the design already does; plain English holds.

## Check (1): places that still assume headless or `claude -p`

Grepped design.md, summary.md and the research files. Every remaining hit is in the edited text or is a source quote: design.md lines 137 (D5.2), 152 (G10), 194 (D5.8, says never), 198 (D5.9), 332 (test), 406 (row 28), 426 (question 13, says No); summary.md lines 18, 21, 77. Research files (`research/guides.md` lines 30, 36, 40, 42, 45, 46, 69, 87, 97, 101, 122, 124) are the 5.0.0 sources and are not to be edited. No place says a runner may use `claude -p`. The Tier C smoke rules (D5.5 and D5.6: "in a live session"), D6.9 case 4 (18 `GnnC` rows MISSING, waiver with a reason still follows), section 16 row 9 and the section 17 line about no agent being able to drive an interactive session are consistent with the new answer. Gaps are only B1, B2 and M1 (wrong "headless" labels) and M2.

## Check (4) consistency

- Question 13 is No in design section 16 (row 13) and summary section 8 (item 13); the flip is Yes with the conflict with the 16 Nov ruling and the API cost stated in both. Good.
- `[NOT RUN: headless]` is defined in D5.2 and used the same way in section 13 item 2 and row 28; the summary says "not run: headless" in prose. Consistent, but the word is wrong for D14 Step 17 (M1) and, via B1 and B2, for D06 Steps 7 to 9 and the `real` suite.
- D6.9 case 4 still follows: with no interactive session all 18 `GnnC` rows are MISSING and only a waiver with a reason clears them; D5.8 now says this in the same words.

Verdict (first review): FAIL (2 blocking)

## Second review (cycle 1 of 2, checked from `git diff HEAD` of the current files)

Confirmed fixed, from the current text:
- B1: D5.2 keeps D06 Steps 7 to 9 (interactive, `[API-LONG]` means long), drops only D12 Steps 17 and 18, D14 Step 17 and the RB5 calls; 63 less 3 is 60. D5.9 high end 12.4 + 2.6 = 15 (the 12.4 already holds D06 Steps 7 to 9). Cost paragraph: 7 + 7 = 14 and 7 + 15 = 22; 2 + 7 = 9 and 2 + 15 = 17; both match the text. New question 17 (assumed Yes) agrees with D5.2, D5.9 and the cost paragraph; section 16 heading "5 added" is right (13 to 17); summary item 17 exists. No leftover 57 or 11.5, no leftover `[NOT RUN: headless]`.
- B2: G10, D5.2, row 28 and the summary now give the same reason (executor not wired, `commands.py:1386-1402`, checked earlier); D5.2 now names the suite, so the "D5.2" cross-reference holds; D15 Step 8 (`--no-pty`) stays.
- M1 and M2: marker `[NOT RUN: 16 Nov ruling]` is the same in D5.2, section 13 item 2 and row 28 (summary uses "not run: 16 Nov ruling"); the test covers `claude -p` and `claude --print` with the D12 Steps 7 and 8 expected-output exclusion.
- No em or en dashes in either file (byte count 0 and 0); no typed `integration` or `master`.

Blocking findings: none.

Contradictions the edits introduced (neither blocks; nothing rests on them):
- C1. Question 13's flip column (design section 16 row 13) says that with headless runs "the D06 long run and the RB5 token measurement could run". The D06 long run now runs under the assumed answer anyway (question 17). Summary item 13 has the same slip ("the long runs and the token measurement could run"). Say only "D12 Steps 17 and 18, D14 Step 17 and the RB5 token measurement could run".
- C2. Person time is stated two ways. D5.9 line "A person must do" (design line 199) still ends "About 2 to 3 hours of a person's time on top", while the Tier C bullet says D07 is "counted here once" and the cost paragraph says the person's hours are "partly inside those figures, not on top". The summary Time bullet is silent. Change the D5.9 sentence to say D07 is counted in the Tier C figure and the 2 to 3 hours cover the rest of the person's work, or drop "on top".

Verdict: PASS
