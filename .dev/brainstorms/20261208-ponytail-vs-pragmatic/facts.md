# Fact sheet: Ponytail vs Pragmatic (verified 2026-12-08)

Token figures use bytes / 4 as a rough estimate (no tokenizer installed). Every row was read from disk in this session.

## Requirements every variant must meet

- R-1: State the token cost of the option, including the lite-versus-full question.
- R-2: State what the two overlap on, with the verified numbers below.
- R-3: Name the capability that is lost.
- R-4: Name the main risk and how to check it.
- R-5: Give a concrete rollout (which file, which key, who is affected).

## Verified facts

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

## Lite versus full, answer

- Rules text sent to the model: no difference (F1). Lite is about 14 tokens longer.
- Reply and code size: the only behaviour difference is one table row. Lite says "Build what was asked. Name the smaller option in one line and let the user pick." Full says "The rules above. Default."
- Measured saving of `full` against no skill: output tokens -45%, cost -26%, on code-writing tasks (F12). The saving for lite and for the lite-to-full step is UNVERIFIED.
- Estimate (UNVERIFIED, not measured): because Pragmatic already carries the ladder (F7), the extra saving from full over lite is small for this workload, which is mostly coordination, reading and prose, not new code.
