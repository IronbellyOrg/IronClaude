# Ponytail and Pragmatic: what to do

<!-- Provenance: produced by /sc:adversarial (depth quick, Step 5 merge-executor). Base: Variant 2 (Option B: turn Ponytail off, keep Pragmatic), adversarial/variant-2-original.md. Plan: adversarial/refactor-plan.md (9 changes). Merge date: 2026-12-08. Status: partial (debate convergence 69% against 80%). -->

## Verdict

<!-- Source: Variant 2 base, new section merged per Change #9 (base-selection.md "Selected Base"; debate-transcript.md "Convergence Assessment") -->

The four options, named once so the rest of this page can use them:

- Option A: keep both as they are (Ponytail at lite, Pragmatic unchanged).
- Option B: turn Ponytail off, keep Pragmatic.
- Option C: turn Pragmatic off, keep Ponytail.
- Option D: keep both, cut the duplicate ladder block out of Pragmatic.

### The answer

Option B is the best-supported choice, with moderate confidence. Run the check in "Risk and check" first. If it passes, turn Ponytail off.

### Why the confidence is only moderate

- Option B scored highest. Combined score 0.787 against 0.721 for Option D, a margin of 6.6 points (base-selection.md, "Combined Scoring"). It won 16 debate points against 8, 8 and 6 for the others (base-selection.md, "Combined Scoring").
- The debate did not reach agreement. 69% of the 59 points were settled (41 of 59), against a target of 80%. Depth quick runs one round only (debate-transcript.md, "Convergence Assessment").
- The vendor benchmark does not carry over. Its -45% output tokens was measured at the full level with no output style installed (F12). All four advocates rejected assumption A-003, which says it does carry over (debate-transcript.md, "Shared assumption responses"). Nobody has measured lite plus Pragmatic.
- So Option B rests on structure, not on a measured saving. Pragmatic is the file that at least 19 files name, and the sweep protocol and some tests rely on it, while Ponytail is an optional plugin (F10; base-selection.md, "Strengths to preserve"). The two disagree on how a reply ends (F11). The change is one key and can be reversed (F14). The token saving itself is small: about 730 tokens per subagent against about 9,310 of style rules (F1, F6; estimates, bytes divided by 4).

### Next action

Run the three-task check in "Risk and check": same tasks, Ponytail on and off, on each model you use. That measurement settles the question, because it tests lite plus Pragmatic, which the vendor benchmark did not. The pass margin is your decision. This page does not pick one.

### What each answer would do

- Option A (keep both): changes nothing. Keeps about 730 tokens per subagent and the closing-line clash (F1, F11), and loses nothing. It is the control in the check.
- Option B (Ponytail off): saves about 730 tokens per subagent and about 1,260 per session start, both estimates (F1, F2). Loses the Ponytail extras listed under "Lost" (F9). One key, reversible (F14).
- Option C (Pragmatic off): the biggest gross saving, about 8,580 tokens per subagent (F5, F6). But at least 19 files name the style and tests such as `tests/commands/test_pragmatic_plain_english.py` rely on it, and the owner's communication rules go with it (F10). No replacement style is named (Variant 3, Rollout). Not recommended.
- Option D (cut the ladder block): saves about 815 tokens per Pragmatic injection (F7). Pragmatic would then depend on an optional plugin for the ladder, and the closing-line clash stays (F11). Fallback only, see "If Ponytail stays".
- Map off only (`PONYTAIL_MAP=0`, Ponytail stays on): saves about 530 tokens per session start and nothing per subagent (F2). It is not one of the four options and was not debated.

## Position

<!-- Source: Base (original, modified) - "Ponytail repeats them" narrowed to 12 of 16 lines per Change #1 (X-017); the ladder is explained in plain words -->

Pragmatic already carries the ladder, the root-cause rule, the simplicity guardrails and the never-simplify list (F7). The ladder is a fixed order of questions to ask before writing code: does it need to exist, is it already here, can the standard library do it, and so on (F7). Ponytail says 12 of its 16 rule lines again in other words (F8). Turn Ponytail off and keep the one file that the rest of IronClaude depends on (F10).

## Evidence

<!-- Source: Base (original, modified) - bullets 1 and 2 aligned with Changes #1 and #2 (X-017, X-015); bullets 3 to 5 Base (original) -->

- Ponytail's rules say what Pragmatic already says: 12 of 16 rule lines have a counterpart (F8). For those 12 the model gets the same instruction twice. The other 4 are Ponytail's own (F8).
- Ponytail injects its rules at SessionStart and again into every subagent (F3), on top of Pragmatic's 8,580 tokens (F6). Removing it takes about 730 tokens off each subagent and about 1,260 off each session start. Of the 1,260, the 530-token map has its own switch (F1, F2).
- The two disagree on how a reply ends (F11). Removing Ponytail removes the clash.
- Ponytail's cost saving is Claude-specific and reversed on OpenAI reasoning models (F13). IronClaude's defaults list GPT-class models, so the saving may be negative for part of the workload.
- Ponytail's benchmark was run with no output style installed (F12). Nobody has measured it on top of Pragmatic.

## Cost (R-1)

<!-- Source: Base (original, modified) - replaced per Change #2 (X-015, X-002, A-002); the closing line also names the measurement conditions (F12) -->

Token figures are bytes divided by 4. They are estimates, because no tokenizer was run (facts.md, header; A-002). They are good enough for a ratio such as 730 against 8,580. They are not good enough to rank 815 against 730.

| Item | Tokens (estimate) | What switches it off |
|---|---|---|
| Ponytail rules, each subagent start | about 730 (F1, F3) | Turn Ponytail off: set `"ponytail@ironclaude": false` (F14) |
| Ponytail rules, each session start | about 730 (F1, F3) | The same switch |
| Ponytail codebase map, session start only | about 530 (F2) | `PONYTAIL_MAP=0`, which keeps Ponytail on (F2) |
| Pragmatic, each subagent start | about 8,580 (F5, F6) | Not touched by this option |

- Only the 730 depends on the on/off decision. Turning Ponytail off removes about 1,260 at session start (730 plus 530), but the map can be switched off alone (X-015).
- Ponytail is about 8% of the style rules in a subagent (730 of about 9,310, F6) and about 13% at session start (X-002, from F1, F2, F5).
- Gives up the vendor-measured 45% output-token saving on code tasks, which was measured at the full level (F12). It is given up only where Pragmatic's ladder does not already deliver it (UNVERIFIED).

### Lite versus full

<!-- Source: Variant 1 "Cost (R-1)" with facts.md F1, F4, F12 and "Lite versus full, answer" - merged per Change #5 (C-005) -->

- Tokens sent: no difference. Lite is 2,916 B, full is 2,861 B, so lite is about 14 tokens longer (F1).
- Behaviour: the levels differ in line 1 and in one table row. Lite says "Build what was asked. Name the smaller option in one line and let the user pick." Full says "The rules above. Default." (F1). Ponytail's own default is full. IronClaude sets lite for every workspace (F4).
- What is measured: full against no skill gave output tokens -45% and cost -26% on code tasks, with no output style installed (F12). The saving of lite, and of the step from lite to full, is UNVERIFIED. Estimate, UNVERIFIED: the extra saving of full over lite is small here, because Pragmatic already carries the ladder (F7) and the work is mostly coordination, reading and prose. Under Option B the question stops mattering, because Ponytail is off.

## Where the real cost is

<!-- Source: Variant 3, Position and Rollout step 2, with facts.md F5, F6 - merged per Change #3 -->

Pragmatic is the bigger cost, not Ponytail. The hook `pragmatic-subagent.js` injects the whole of `pragmatic.md` into every subagent at SubagentStart (`hooks.json:173`, F6). The file is 34,310 B, 252 lines and 5,521 words by `wc -w` (facts.md F5 says 5,458, which came from a different tokenizer), about 8,580 tokens (F5). That is about 12 times Ponytail's 730 (F1, F6), and it is paid again for every subagent.

Variant 3 saw this. Its own advocate defended only one part of it: stop the per-subagent injection (debate-transcript.md, Variant 3 advocate, "Position summary").

This is a separate, optional follow-up. It needs an owner decision and is not part of the Ponytail decision. Trimming or stopping the injection changes how every worker is instructed, so workers could lose rules. The risk is medium if acted on. The figure is gross: nobody has netted what the removed text carries (C-014), and prompt caching may shrink the real cost (A-001; debate-transcript.md, Variant 2 and Variant 3 advocates). This page does not recommend a cut. It recommends that the owner decide whether to evaluate one.

## Overlap (R-2)

<!-- Source: Variant 1 "Overlap (R-2)" with facts.md F7, F8 - replaces the base section per Change #1 (X-010, X-009, X-017) -->

There are two overlap numbers, and they measure different things.

- By meaning: 12 of Ponytail's 16 rule lines have a Pragmatic counterpart. The other 4 do not (F8).
- By words: only 2 to 4% of Ponytail's 4-to-6-word sequences appear in Pragmatic (F8).
- Where the duplicate sits in Pragmatic: the ladder block, lines 152 to 185, 505 words, 3,260 B, about 815 tokens, 9.5% of the file (F7). It has been there since 2026-09-27, before Ponytail was installed on 2026-11-04 (F7). The block also holds the root-cause, simplicity and never-simplify rules, and not all of it is duplicate. Nobody has mapped it line by line (A-008).

What each option removes:

- Option B (this page) removes Ponytail's rule text, about 730 tokens (F1). The 815-token block stays in Pragmatic. After Option B the ladder is written once, in Pragmatic.
- Option D removes the 815-token block and leaves Ponytail's text (F7).
- Option A removes nothing. Option C removes all of Pragmatic.

## Lost (R-3)

<!-- Source: Base (original, modified) - list extended per Change #4 (X-016) with facts.md F9 and F11 -->

The codebase map, the levels, the `/ponytail-review`, `-audit`, `-debt` and `-gain` skills, the status line badge, and the `shortcut:` comment form (F9). Also lost: the required closing line ("what you skipped or did not check, and any risk") and the rule "comment only the why" (F9).

Which of these the owner might want to keep:

- The closing line is the one most likely to be missed. It is also the one that clashes with Pragmatic, which ends a reply with a DONE / NEXT table and a recommended action and does not ask for a line on what was skipped (F11). Removing the clash is a reason for Option B, so losing the line is intended. The ten-reply count in "Risk and check" shows whether the line ever adds a fact.
- "Comment only the why" is a coding habit. It does not clash with anything in F11. If it matters, it would have to be kept some other way.

## Risk and check (R-4)

<!-- Source: Base (original) risk and check, extended by two blocks below -->

Risk: code quality or code size gets worse without Ponytail's wording.

<!-- Source: Variant 1 evidence bullets with facts.md F12, F13 - merged per Change #6 (X-005, A-003, A-010) -->

The benchmark does not settle this. It used Opus 5.5, headless code tasks, the full level and no output style (F12). Lite was not measured, and no run combined Ponytail with an output style such as Pragmatic (F12). The saving also depends on the model: on OpenAI reasoning models cost went up 26% (gpt-5.4-mini) and 39% (gpt-5.5), and IronClaude's defaults list GPT-class models (F13). That result covers two models, so it is a reason to check and not a reason to decide (X-020). All four advocates rejected A-003, and three of four rejected A-010, the assumption that the saving does not depend on the model (debate-transcript.md, "Shared assumption responses").

<!-- Source: Variant 1 "Risk and check (R-4)" (do-nothing control) - merged per Change #7 (U-001, S-007) -->

Check: run the same three small coding tasks with Ponytail on and with Ponytail off, on each model you use, GPT-class models included (F13). Ponytail on is today's setup, lite plus Pragmatic, and it is the control (F4). Compare lines of code and output tokens.

Pass condition: Ponytail off passes if lines of code and output tokens on the three tasks are within an agreed margin of Ponytail on, and the replies carry no fewer verified risks. The margin is an owner decision. This page does not set one.

Second, cheaper check on the closing-line clash (F11): read ten recent replies and count how often the closing "Skipped:" line adds a fact that the table did not already carry.

## If Ponytail stays: the ladder cut

<!-- Source: Variant 4, Position, Cost, Lost and Risk and check, with debate-transcript.md Variant 4 advocate amendment - merged per Change #8 (U-012, S-011, X-006) -->

Option D is kept here as the option to revisit. It is not recommended now.

- What it is: remove lines 152 to 185 of `src/superclaude/output-styles/pragmatic.md` (3,260 B, about 815 tokens, F7), keep Ponytail at lite as the one ladder, run `make sync-dev` and ship by pull request (Variant 4, Position and Rollout). Its advocate proposed an amendment: leave a stub of about 60 words (about 90 tokens) that says what to do when Ponytail is off, for a net saving of about 725 tokens per injection (adversarial/round1-v4-advocate.md, "Amendment").
- Why not now: Pragmatic would depend on an optional plugin that a user can turn off (F14, S-011). Without the stub, a user who opts out has no ladder at all (U-012; Variant 4, Lost). Variant 4's claim "no larger than option B" is wrong per subagent: it saves 815 against 730, an 85-token gap that a bytes divided by 4 estimate cannot settle, and at session start Option B saves more, 1,260 against 815 (X-006, A-002). The closing-line clash (F11) also stays.
- When to revisit: if the check fails and Ponytail stays, Option D is the way to remove the true duplicate.

## Rollout (R-5)

<!-- Source: Base (original) -->

Set `"ponytail@ironclaude": false` under `enabledPlugins` in `~/.claude/settings.json` (do not delete the key, F14). For new workspaces change `user_settings_defaults.json` so the shipped default is `false`. Existing users keep `true` until they edit their file.
