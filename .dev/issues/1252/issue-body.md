## Feature Summary

Turn Ponytail off by default while keeping the plugin and its manual commands available.

## Problem Statement

Ponytail currently adds its rules automatically at session and subagent start, on top of Pragmatic's overlapping guidance. Its benefit in this combined configuration has not been measured; the owner wants manual use without automatic activation.

## User Story

As an IronClaude user, I want Ponytail off by default but available on demand, so I can choose when to use its guidance and skills.

## Proposed Solution

Set `env.PONYTAIL_DEFAULT_MODE` to `"off"` in the shipped defaults, retaining `"ponytail@ironclaude": true` in `enabledPlugins`. Setting that plugin entry to `false` disables the plugin entirely and does not satisfy manual access. The pinned plugin's off-mode session hook clears its mode and injects no Ponytail rules; its subagent hook injects none when off or absent. `/ponytail lite`, `/ponytail full`, or `/ponytail ultra` activates it for the session; bare `/ponytail` activates full when the default is off. The `/ponytail-review`, `/ponytail-audit`, `/ponytail-debt`, and `/ponytail-gain` skills remain installed. Off mode does not mean every plugin feature stops: the documented band and ledger behavior is separate.

The installer adds missing settings without overwriting an existing mode, so users already set to `lite` retain it. For those users who choose to migrate, this command makes a backup and changes a matching `lite` setting to `off`; it leaves `full`, `ultra`, and files without the key alone, and takes effect in new sessions:

```bash
sed -i.bak -E 's/("PONYTAIL_DEFAULT_MODE"[[:space:]]*:[[:space:]]*)"lite"/\1"off"/' ~/.claude/settings.json
```

The Coder template (repo IronbellyOrg/Coder, read at `origin/HEAD` 5c1a684e) writes no Claude `settings.json` of its own. `templates/VSCode-AIDev02/image/catalogue/ironclaude/install.sh` only runs `superclaude install` once per IronClaude version, and its one machine-wide settings file, `templates/VSCode-AIDev02/image/etc/claude-code/managed-settings.d/10-retention.json`, sets only `cleanupPeriodDays`. No Coder change is needed for new workspaces once the next IronClaude version reaches the image.

### Findings and reasoning (summary)

Token figures are rough estimates of bytes divided by four, not tokenizer measurements. Ponytail's rules cost about 730 tokens at each session start and each subagent start, plus a roughly 530-token codebase map at session start. Pragmatic adds about 8,580 tokens to each subagent; that repeated injection is the largest cost lever, but changing it is outside this issue.

Lite and full send essentially the same rules, differing in the level label and one table row; lite is about 14 tokens longer. Any saving from lite is unverified. The vendor's 45% output-token reduction was measured at full, on Opus 5.5, with no output style; it does not establish the result for lite with Pragmatic.

Twelve of 16 Ponytail rule lines have a counterpart in meaning, but only 2-4% of its short word sequences match. Pragmatic's ladder, an ordered guide to choosing the simplest complete implementation, occupies lines 152-185 with related guardrails, about 815 tokens, and has existed since 2026-09-27. Not all of that block is duplicated.

The four options' combined scores were B, turn Ponytail off, 0.787; D, cut the ladder, 0.721; A, keep both, 0.687; and C, turn Pragmatic off, 0.675. The four-advocate debate considered 59 points after a 72-point comparison and reached 69% convergence against an 80% target, so its result is partial. All four rejected assumption A-003 that the vendor benchmark transfers to this setup. Results are model-dependent: Ponytail's own June 2026 cost run (F13 in the fact sheet below) reports cost increases for two OpenAI reasoning models, which is not proof for other models. The chosen default is reversible, but code quality and output effects in this configuration remain unmeasured.

<details><summary>Final merged recommendation document (verbatim)</summary>

#### Ponytail and Pragmatic: what to do

<!-- Provenance: produced by /sc:adversarial (depth quick, Step 5 merge-executor). Base: Variant 2 (Option B: turn Ponytail off, keep Pragmatic), adversarial/variant-2-original.md. Plan: adversarial/refactor-plan.md (9 changes). Merge date: 2026-12-08. Status: partial (debate convergence 69% against 80%). -->

##### Verdict

<!-- Source: Variant 2 base, new section merged per Change #9 (base-selection.md "Selected Base"; debate-transcript.md "Convergence Assessment") -->

The four options, named once so the rest of this page can use them:

- Option A: keep both as they are (Ponytail at lite, Pragmatic unchanged).
- Option B: turn Ponytail off, keep Pragmatic.
- Option C: turn Pragmatic off, keep Ponytail.
- Option D: keep both, cut the duplicate ladder block out of Pragmatic.

###### The answer

Option B is the best-supported choice, with moderate confidence. Run the check in "Risk and check" first. If it passes, turn Ponytail off.

###### Why the confidence is only moderate

- Option B scored highest. Combined score 0.787 against 0.721 for Option D, a margin of 6.6 points (base-selection.md, "Combined Scoring"). It won 16 debate points against 8, 8 and 6 for the others (base-selection.md, "Combined Scoring").
- The debate did not reach agreement. 69% of the 59 points were settled (41 of 59), against a target of 80%. Depth quick runs one round only (debate-transcript.md, "Convergence Assessment").
- The vendor benchmark does not carry over. Its -45% output tokens was measured at the full level with no output style installed (F12). All four advocates rejected assumption A-003, which says it does carry over (debate-transcript.md, "Shared assumption responses"). Nobody has measured lite plus Pragmatic.
- So Option B rests on structure, not on a measured saving. Pragmatic is the file that at least 19 files name, and the sweep protocol and some tests rely on it, while Ponytail is an optional plugin (F10; base-selection.md, "Strengths to preserve"). The two disagree on how a reply ends (F11). The change is one key and can be reversed (F14). The token saving itself is small: about 730 tokens per subagent against about 9,310 of style rules (F1, F6; estimates, bytes divided by 4).

###### Next action

Run the three-task check in "Risk and check": same tasks, Ponytail on and off, on each model you use. That measurement settles the question, because it tests lite plus Pragmatic, which the vendor benchmark did not. The pass margin is your decision. This page does not pick one.

###### What each answer would do

- Option A (keep both): changes nothing. Keeps about 730 tokens per subagent and the closing-line clash (F1, F11), and loses nothing. It is the control in the check.
- Option B (Ponytail off): saves about 730 tokens per subagent and about 1,260 per session start, both estimates (F1, F2). Loses the Ponytail extras listed under "Lost" (F9). One key, reversible (F14).
- Option C (Pragmatic off): the biggest gross saving, about 8,580 tokens per subagent (F5, F6). But at least 19 files name the style and tests such as `tests/commands/test_pragmatic_plain_english.py` rely on it, and the owner's communication rules go with it (F10). No replacement style is named (Variant 3, Rollout). Not recommended.
- Option D (cut the ladder block): saves about 815 tokens per Pragmatic injection (F7). Pragmatic would then depend on an optional plugin for the ladder, and the closing-line clash stays (F11). Fallback only, see "If Ponytail stays".
- Map off only (`PONYTAIL_MAP=0`, Ponytail stays on): saves about 530 tokens per session start and nothing per subagent (F2). It is not one of the four options and was not debated.

##### Position

<!-- Source: Base (original, modified) - "Ponytail repeats them" narrowed to 12 of 16 lines per Change #1 (X-017); the ladder is explained in plain words -->

Pragmatic already carries the ladder, the root-cause rule, the simplicity guardrails and the never-simplify list (F7). The ladder is a fixed order of questions to ask before writing code: does it need to exist, is it already here, can the standard library do it, and so on (F7). Ponytail says 12 of its 16 rule lines again in other words (F8). Turn Ponytail off and keep the one file that the rest of IronClaude depends on (F10).

##### Evidence

<!-- Source: Base (original, modified) - bullets 1 and 2 aligned with Changes #1 and #2 (X-017, X-015); bullets 3 to 5 Base (original) -->

- Ponytail's rules say what Pragmatic already says: 12 of 16 rule lines have a counterpart (F8). For those 12 the model gets the same instruction twice. The other 4 are Ponytail's own (F8).
- Ponytail injects its rules at SessionStart and again into every subagent (F3), on top of Pragmatic's 8,580 tokens (F6). Removing it takes about 730 tokens off each subagent and about 1,260 off each session start. Of the 1,260, the 530-token map has its own switch (F1, F2).
- The two disagree on how a reply ends (F11). Removing Ponytail removes the clash.
- Ponytail's cost saving is Claude-specific and reversed on OpenAI reasoning models (F13). IronClaude's defaults list GPT-class models, so the saving may be negative for part of the workload.
- Ponytail's benchmark was run with no output style installed (F12). Nobody has measured it on top of Pragmatic.

##### Cost (R-1)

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

###### Lite versus full

<!-- Source: Variant 1 "Cost (R-1)" with facts.md F1, F4, F12 and "Lite versus full, answer" - merged per Change #5 (C-005) -->

- Tokens sent: no difference. Lite is 2,916 B, full is 2,861 B, so lite is about 14 tokens longer (F1).
- Behaviour: the levels differ in line 1 and in one table row. Lite says "Build what was asked. Name the smaller option in one line and let the user pick." Full says "The rules above. Default." (F1). Ponytail's own default is full. IronClaude sets lite for every workspace (F4).
- What is measured: full against no skill gave output tokens -45% and cost -26% on code tasks, with no output style installed (F12). The saving of lite, and of the step from lite to full, is UNVERIFIED. Estimate, UNVERIFIED: the extra saving of full over lite is small here, because Pragmatic already carries the ladder (F7) and the work is mostly coordination, reading and prose. Under Option B the question stops mattering, because Ponytail is off.

##### Where the real cost is

<!-- Source: Variant 3, Position and Rollout step 2, with facts.md F5, F6 - merged per Change #3 -->

Pragmatic is the bigger cost, not Ponytail. The hook `pragmatic-subagent.js` injects the whole of `pragmatic.md` into every subagent at SubagentStart (`hooks.json:173`, F6). The file is 34,310 B, 252 lines and 5,521 words by `wc -w` (facts.md F5 says 5,458, which came from a different tokenizer), about 8,580 tokens (F5). That is about 12 times Ponytail's 730 (F1, F6), and it is paid again for every subagent.

Variant 3 saw this. Its own advocate defended only one part of it: stop the per-subagent injection (debate-transcript.md, Variant 3 advocate, "Position summary").

This is a separate, optional follow-up. It needs an owner decision and is not part of the Ponytail decision. Trimming or stopping the injection changes how every worker is instructed, so workers could lose rules. The risk is medium if acted on. The figure is gross: nobody has netted what the removed text carries (C-014), and prompt caching may shrink the real cost (A-001; debate-transcript.md, Variant 2 and Variant 3 advocates). This page does not recommend a cut. It recommends that the owner decide whether to evaluate one.

##### Overlap (R-2)

<!-- Source: Variant 1 "Overlap (R-2)" with facts.md F7, F8 - replaces the base section per Change #1 (X-010, X-009, X-017) -->

There are two overlap numbers, and they measure different things.

- By meaning: 12 of Ponytail's 16 rule lines have a Pragmatic counterpart. The other 4 do not (F8).
- By words: only 2 to 4% of Ponytail's 4-to-6-word sequences appear in Pragmatic (F8).
- Where the duplicate sits in Pragmatic: the ladder block, lines 152 to 185, 505 words, 3,260 B, about 815 tokens, 9.5% of the file (F7). It has been there since 2026-09-27, before Ponytail was installed on 2026-11-04 (F7). The block also holds the root-cause, simplicity and never-simplify rules, and not all of it is duplicate. Nobody has mapped it line by line (A-008).

What each option removes:

- Option B (this page) removes Ponytail's rule text, about 730 tokens (F1). The 815-token block stays in Pragmatic. After Option B the ladder is written once, in Pragmatic.
- Option D removes the 815-token block and leaves Ponytail's text (F7).
- Option A removes nothing. Option C removes all of Pragmatic.

##### Lost (R-3)

<!-- Source: Base (original, modified) - list extended per Change #4 (X-016) with facts.md F9 and F11 -->

The codebase map, the levels, the `/ponytail-review`, `-audit`, `-debt` and `-gain` skills, the status line badge, and the `shortcut:` comment form (F9). Also lost: the required closing line ("what you skipped or did not check, and any risk") and the rule "comment only the why" (F9).

Which of these the owner might want to keep:

- The closing line is the one most likely to be missed. It is also the one that clashes with Pragmatic, which ends a reply with a DONE / NEXT table and a recommended action and does not ask for a line on what was skipped (F11). Removing the clash is a reason for Option B, so losing the line is intended. The ten-reply count in "Risk and check" shows whether the line ever adds a fact.
- "Comment only the why" is a coding habit. It does not clash with anything in F11. If it matters, it would have to be kept some other way.

##### Risk and check (R-4)

<!-- Source: Base (original) risk and check, extended by two blocks below -->

Risk: code quality or code size gets worse without Ponytail's wording.

<!-- Source: Variant 1 evidence bullets with facts.md F12, F13 - merged per Change #6 (X-005, A-003, A-010) -->

The benchmark does not settle this. It used Opus 5.5, headless code tasks, the full level and no output style (F12). Lite was not measured, and no run combined Ponytail with an output style such as Pragmatic (F12). The saving also depends on the model: on OpenAI reasoning models cost went up 26% (gpt-5.4-mini) and 39% (gpt-5.5), and IronClaude's defaults list GPT-class models (F13). That result covers two models, so it is a reason to check and not a reason to decide (X-020). All four advocates rejected A-003, and three of four rejected A-010, the assumption that the saving does not depend on the model (debate-transcript.md, "Shared assumption responses").

<!-- Source: Variant 1 "Risk and check (R-4)" (do-nothing control) - merged per Change #7 (U-001, S-007) -->

Check: run the same three small coding tasks with Ponytail on and with Ponytail off, on each model you use, GPT-class models included (F13). Ponytail on is today's setup, lite plus Pragmatic, and it is the control (F4). Compare lines of code and output tokens.

Pass condition: Ponytail off passes if lines of code and output tokens on the three tasks are within an agreed margin of Ponytail on, and the replies carry no fewer verified risks. The margin is an owner decision. This page does not set one.

Second, cheaper check on the closing-line clash (F11): read ten recent replies and count how often the closing "Skipped:" line adds a fact that the table did not already carry.

##### If Ponytail stays: the ladder cut

<!-- Source: Variant 4, Position, Cost, Lost and Risk and check, with debate-transcript.md Variant 4 advocate amendment - merged per Change #8 (U-012, S-011, X-006) -->

Option D is kept here as the option to revisit. It is not recommended now.

- What it is: remove lines 152 to 185 of `src/superclaude/output-styles/pragmatic.md` (3,260 B, about 815 tokens, F7), keep Ponytail at lite as the one ladder, run `make sync-dev` and ship by pull request (Variant 4, Position and Rollout). Its advocate proposed an amendment: leave a stub of about 60 words (about 90 tokens) that says what to do when Ponytail is off, for a net saving of about 725 tokens per injection (adversarial/round1-v4-advocate.md, "Amendment").
- Why not now: Pragmatic would depend on an optional plugin that a user can turn off (F14, S-011). Without the stub, a user who opts out has no ladder at all (U-012; Variant 4, Lost). Variant 4's claim "no larger than option B" is wrong per subagent: it saves 815 against 730, an 85-token gap that a bytes divided by 4 estimate cannot settle, and at session start Option B saves more, 1,260 against 815 (X-006, A-002). The closing-line clash (F11) also stays.
- When to revisit: if the check fails and Ponytail stays, Option D is the way to remove the true duplicate.

##### Rollout (R-5)

<!-- Source: Base (original) -->

Set `"ponytail@ironclaude": false` under `enabledPlugins` in `~/.claude/settings.json` (do not delete the key, F14). For new workspaces change `user_settings_defaults.json` so the shipped default is `false`. Existing users keep `true` until they edit their file.

</details>

<details><summary>Fact sheet the recommendation cites (F1 to F14, verbatim)</summary>

Correction made later in the merge: F5 words is 5,521 by `wc -w`, not 5,458. Bytes (34,310) are unchanged.

#### Fact sheet: Ponytail vs Pragmatic (verified 2026-12-08)

Token figures use bytes / 4 as a rough estimate (no tokenizer installed). Every row was read from disk in this session.

##### Requirements every variant must meet

- R-1: State the token cost of the option, including the lite-versus-full question.
- R-2: State what the two overlap on, with the verified numbers below.
- R-3: Name the capability that is lost.
- R-4: Name the main risk and how to check it.
- R-5: Give a concrete rollout (which file, which key, who is affected).

##### Verified facts

| # | Fact | Source |
|---|---|---|
| F1 | Ponytail's injected rules: lite 2,916 B / 505 words, full 2,861 B / 493 words, ultra 2,930 B / 505 words (about 730 tokens each). Lite, full and ultra differ only in line 1 and in one table row (intensity). Lite is 55 B (about 14 tokens) LONGER than full. | `diff` of `getPonytailInstructions()` output for each level, plugin `hooks/ponytail-instructions.js` |
| F2 | The SessionStart hook also appends a codebase map: 2,106 B / 115 words (about 530 tokens), the same at every level. `PONYTAIL_MAP=0` switches it off. | `hooks/ponytail-activate.js:63-71`, `ponytail-map.js` output |
| F3 | Ponytail injects its rules at SessionStart (startup, resume, clear, compact) and at SubagentStart (every subagent). The per-prompt hook injects the rules only for Qoder, not for Claude Code. | `hooks/claude-codex-hooks.json`, `ponytail-mode-tracker.js:100-190` |
| F4 | Ponytail's own default level is `full` (`DEFAULT_MODE = 'full'`). IronClaude sets `PONYTAIL_DEFAULT_MODE=lite` for every workspace, added 2026-11-04 in commit 9b9497e64. | `ponytail-config.js:16`, `src/superclaude/cli/user_settings_defaults.json:15` |
| F5 | `pragmatic.md` is 34,310 B / 5,458 words / 252 lines (about 8,580 tokens). It is the session's output style. | `wc` on `src/superclaude/output-styles/pragmatic.md` |
| F6 | A hook, `pragmatic-subagent.js`, injects the whole of `pragmatic.md` into every subagent at SubagentStart. So each subagent starts with about 8,580 (Pragmatic) + 730 (Ponytail rules) = about 9,310 tokens of style rules. Ponytail is about 8% of that. | `src/superclaude/hooks/scripts/pragmatic-subagent.js`, `hooks.json:173` |
| F7 | Pragmatic contains its own copy of Ponytail's "ladder" (the 7-step "does it need to exist, is it already here, standard library..." order), plus root-cause fixes, simplicity guardrails and "never simplify" rules: lines 152-185, 505 words / 3,260 B (about 815 tokens, 9.5% of the file). It has been there since commit 38c20f88b on 2026-09-27, before Ponytail was installed (2026-11-04). | `git log -S'### The ladder'`, `pragmatic.md:152-185` |
| F8 | Word-for-word overlap is low: only 2-4% of Ponytail's 4-to-6-word sequences appear in Pragmatic. Overlap in meaning is high: 12 of Ponytail's 16 rule lines have a Pragmatic counterpart (ladder steps 1-6, no unrequested abstractions, smallest diff after understanding, root cause fix, edge-case tie-break, small test for non-trivial logic, never-cut list, read first). | n-gram script plus rule-by-rule reading |
| F9 | Only in Ponytail: the lite/full/ultra levels, the codebase map (F2), `/ponytail-review`, `/ponytail-audit`, `/ponytail-debt`, `/ponytail-gain` skills, a status line badge, "comment only the why" and the `shortcut: <limit>, <when to upgrade>` comment form, and a required closing line ("what you skipped or did not check, and any risk"). | plugin `skills/`, `ponytail-instructions.js` fallback text |
| F10 | Only in Pragmatic (about 90% of the file): plain-English rules, the DONE / NEXT table and reply templates, decision-request rules, source-truth and evidence rules, delegation and artifact rules, review grading. At least 19 files in IronClaude name the style, including `sc-sweep-protocol/SKILL.md`, which relies on the sweep exception defined in `pragmatic.md`, and tests such as `tests/commands/test_pragmatic_plain_english.py`. | `grep -rl pragmatic src tests` |
| F11 | The two styles disagree on how a reply ends. Ponytail: end with one or two lines on what was skipped or unchecked. Pragmatic: every reply carries the DONE / NEXT table and ends with a recommended action. In this session the result is both, one after the other. | `ponytail-instructions.js:45-47` and `pragmatic.md:21-22` |
| F12 | Ponytail's own benchmark (vendor data, Opus 5.5, headless code tasks, default `full` level, no output style installed): output tokens -45%, cost -26% ($0.200 to $0.142 per session), lines of code -53%, hidden-check pass rate level. Lite was not measured. No run combined it with an output style such as Pragmatic. | plugin `benchmarks/results/2026-10-07-agentic.md:38-57` |
| F13 | Ponytail's June 2026 cost run found the saving is specific to Claude models: on OpenAI reasoning models cost went UP 26% (gpt-5.4-mini) and 39% (gpt-5.5). IronClaude's defaults list GPT-class models (`gpt-6-sol` and others) under `modelSettings`. | `benchmarks/results/2026-06-17-cost-verification.md:9-17`, `user_settings_defaults.json:17-30` |
| F14 | How to turn each off. Ponytail: set `"ponytail@ironclaude": false` under `enabledPlugins` (do not delete the key, the installer adds it back as `true`). Pragmatic: set `outputStyle` to another style, but `pragmatic-subagent.js` would still inject it into subagents unless the hook is also removed. | `docs/getting-started/installation.md:532-537`, `hooks.json:173` |

##### Lite versus full, answer

- Rules text sent to the model: no difference (F1). Lite is about 14 tokens longer.
- Reply and code size: the only behaviour difference is one table row. Lite says "Build what was asked. Name the smaller option in one line and let the user pick." Full says "The rules above. Default."
- Measured saving of `full` against no skill: output tokens -45%, cost -26%, on code-writing tasks (F12). The saving for lite and for the lite-to-full step is UNVERIFIED.
- Estimate (UNVERIFIED, not measured): because Pragmatic already carries the ladder (F7), the extra saving from full over lite is small for this workload, which is mostly coordination, reading and prose, not new code.

</details>

Not embedded: the 72-point diff analysis, the debate transcript (about 17,000 words), the two scoring passes and the refactoring plan. They are in the Coordinator checkout under `.dev/brainstorms/20261208-ponytail-vs-pragmatic/adversarial/` (diff-analysis.md, debate-transcript.md, scoring-pass1.md, scoring-pass2.md, base-selection.md, refactor-plan.md, merge-log.md). That folder is not committed.

### Refinement to the merged document

The merged document's Rollout section names setting `"ponytail@ironclaude": false`, but the owner's request (off by default, manual runs still possible) is met by `PONYTAIL_DEFAULT_MODE=off`, which keeps the plugin and `/ponytail` command. This issue uses that mechanism.

## Acceptance Criteria

- [ ] Shipped defaults set `PONYTAIL_DEFAULT_MODE` to `"off"` and retain `"ponytail@ironclaude": true`.
- [ ] Updated installer tests pass, including preservation of user choices.
- [ ] Installation documentation and the Unreleased changelog describe the new default, manual activation, and existing-user behavior.
- [ ] In a fresh session with the new defaults, no `PONYTAIL MODE ACTIVE` context appears, and a subagent start injects no Ponytail rules.
- [ ] `/ponytail lite` turns Ponytail on in that session.
- [ ] Installing over an existing user's `lite` value does not overwrite it.

## Out of Scope

- Removing or trimming Pragmatic's ladder block (Option D).
- Changing Pragmatic injection into subagents.
- Changing the pinned Ponytail version or uninstalling the plugin.
- Switching only the map off with `PONYTAIL_MAP=0`.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/cli/user_settings_defaults.json`: shipped mode and enabled plugin.
- `src/superclaude/cli/install_user_setup.py`: missing-key merge behavior, to preserve.
- `tests/cli/test_install_user_setup.py`: two default assertions and existing user-choice coverage.
- `docs/getting-started/installation.md`: Ponytail default, mode changes, and migration.
- `CHANGELOG.md`: add an Unreleased entry; the earlier Ponytail entry records the prior default.
- Pinned Ponytail activation, subagent, and mode-tracker hooks: behavior to check, not modify.

Codebase pass used direct file reads; codegraph and Auggie tools were unavailable. The Coder template was read in its own repo, not in this checkout.

## Related Issues/PRs

- [#330](https://github.com/IronbellyOrg/IronClaude/issues/330) (closed): installed Ponytail across workspaces and chose lite.
- Other scout search hits (#1045, #553, #487, #602, #727, #877, #421, #470, #1154, and #764) are not duplicates of this change.

## Priority

Medium: planned feature to change the default while retaining manual use.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:implement`, then `/sc:pr-submit --monitor 3`. This one-line default change needs no `/sc:workflow`.

Steps, in order:

- Step 1: Change the mode in `src/superclaude/cli/user_settings_defaults.json`, leaving the enabled plugin and the installer's existing-user merge behavior unchanged.
- Step 2: Update `tests/cli/test_install_user_setup.py`, `docs/getting-started/installation.md`, and `CHANGELOG.md`; document optional existing-user migration.
- Step 3: Optionally run the same three small coding tasks with Ponytail on and off, comparing code size, output tokens, and verified risks. The owner decides the acceptable pass margin; none is set here.
- Step 4: Run the checks below and submit the change.

## Test plan

- Tests to add or change: update the two `lite` default assertions in `tests/cli/test_install_user_setup.py`; retain the `full` user-choice test and add an explicit existing `lite` preservation check.
- Regression gate: run `uv run pytest tests/cli/test_install_user_setup.py tests/unit/test_cli_install.py -q`, the full suite with `uv run pytest`, `make lint`, then `make sync-dev` followed by `make verify-sync`; all must pass.
- How a reviewer verifies: start a fresh session with new defaults, inspect session and subagent context for absence of Ponytail rules, and run `/ponytail lite` to confirm activation. Check an existing `lite` setting survives installation. The optional three-task comparison uses an owner-decided margin.

<!-- sc:issue:create template=issue-feature-simple -->
