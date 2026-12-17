# Scoring pass 2 (reverse order: V4, V3, V2, V1)

Evaluator: independent, PASS 2 of 2. Rubric: rubric.md (30 criteria, 6 dimensions). Inputs read: rubric.md, diff-analysis.md, facts.md, variant-1-original.md .. variant-4-original.md. No advocate or other scoring file was read.
Mapping: V1 = Option A (keep both), V2 = Option B (Ponytail off), V3 = Option C (Pragmatic off), V4 = Option D (keep both, cut Pragmatic's ladder block).
Standard applied to all variants: MET needs a quote from the variant; hedge words ("may", "could") fail Clarity 1; a check without a stated pass threshold does not define success (Completeness 4); a risk list without probability and impact fails Risk coverage 1; any X-row that touches the variant as an error fails Correctness 1.

## Completeness

| Dimension | # | Variant | Verdict | Evidence (quote or section, or "none found: searched ...") |
|---|---|---|---|---|
| Completeness | 1 | V4 | NOT MET | R-2 is only "This option removes the duplicate itself: the 505-word ladder block (F7)", with no F8 overlap numbers (12 of 16, 2-4%). R-1 on lite versus full is only "The lite-versus-full question is unchanged (F1)", which gives no answer. |
| Completeness | 1 | V3 | NOT MET | R-1 says "The lite-versus-full question stays open (F1)", no answer. R-2 is only "the 815-token ladder block (F7) disappears", with no F8 numbers. |
| Completeness | 1 | V2 | MET | R-1 "at every level, because lite and full carry the same text (F1)"; Evidence "12 of 16 rule lines have a counterpart (F8)" and R-2 "3,260 B (815 tokens)"; R-3 lists map, levels, four skills, badge, `shortcut:` form; R-4 risk and check; R-5 names the key, the shipped file and "Existing users keep `true`". |
| Completeness | 1 | V1 | MET | R-1 "no difference in tokens sent (F1, lite is 14 tokens longer)"; R-2 "12 of 16 Ponytail rule lines ... About 815 tokens"; R-3 "Nothing."; R-4 closing-line clash and a check; R-5 "No change. No file is edited and nobody is affected." |
| Completeness | 2 | V4 | MET | "a user or workspace that opts out of Ponytail, or a model where Ponytail's hook does not run, loses the ladder entirely." |
| Completeness | 2 | V3 | MET | "the owner's explicit communication rules stop applying, and `tests/commands/test_pragmatic_plain_english.py` and the sweep tests fail"; "or subagents still receive Pragmatic (F14)". |
| Completeness | 2 | V2 | MET | "reversed on OpenAI reasoning models ... the saving may be negative for part of the workload"; "(do not delete the key, F14)"; "Existing users keep `true` until they edit their file." |
| Completeness | 2 | V1 | MET | "The risk is the closing-line clash (F11): replies end with a table and then a 'Skipped:' line"; also "that benchmark had no output style installed (F12)". Thin (one scenario, dismissed as cosmetic) but present. |
| Completeness | 3 | V4 | MET | "Pragmatic's other 90% (F10) is unique and other files depend on it"; "Subagents get Ponytail's rules too (F3)"; rollout "run `make sync-dev`". |
| Completeness | 3 | V3 | MET | "at least 19 files in IronClaude name the style"; "`sc-sweep-protocol` points to" the sweep exception; hook "`hooks.json:173`". |
| Completeness | 3 | V2 | MET | "keep the one file that the rest of IronClaude depends on (F10)"; "under `enabledPlugins` ... (do not delete the key, F14)"; "change `user_settings_defaults.json`". |
| Completeness | 3 | V1 | NOT MET | none found: searched Position, Evidence, Cost, Rollout. "No change" and no dependency or prerequisite is named. |
| Completeness | 4 | V4 | NOT MET | Check is "`grep -rn "ladder" src tests docs` and run `uv run pytest tests/commands tests/skills -q` after the cut", with no pass condition and no token measure. |
| Completeness | 4 | V3 | NOT MET | "run `uv run pytest tests/commands tests/skills -q` with the style removed and list what fails": lists failures, defines no success condition. |
| Completeness | 4 | V2 | NOT MET | "compare lines of code and output tokens": a comparison with no threshold, so no stated success. |
| Completeness | 4 | V1 | NOT MET | "count how often the 'Skipped:' line adds a fact": no threshold, and the option changes nothing. |
| Completeness | 5 | V4 | MET | "Keep every communication and process rule in Pragmatic." and "Workers need no change." |
| Completeness | 5 | V3 | NOT MET | none found: searched Position, Cost, Lost, Rollout. Only "keep Ponytail"; the replacement style and the "process text ... could live in the skills" idea are left unbounded. |
| Completeness | 5 | V2 | MET | "turn Ponytail off, keep Pragmatic as it is" plus "Existing users keep `true` until they edit their file", an explicit non-migration. |
| Completeness | 5 | V1 | NOT MET | none found: searched all sections. "Change nothing" is the option itself; no excluded item is listed. |

## Correctness

| Dimension | # | Variant | Verdict | Evidence (quote or section, or "none found: searched ...") |
|---|---|---|---|---|
| Correctness | 1 | V4 | NOT MET | X-006: "Smaller than option C, no larger than option B" is false per subagent (815 against 730 tokens). X-008: "nothing safety-related is lost when one copy goes" while F8 matches only 12 of 16 lines. X-018: "the plugin is pinned and maintained upstream" is not in facts.md. X-005: "better-measured copy (F12)" without the lite or no-style caveat. |
| Correctness | 1 | V3 | NOT MET | X-005: "output tokens -45%, cost -26% on code tasks (F12)" with no caveat that it was measured at full with no output style. X-011: "Ponytail is 2,916 B" (lite) next to "490 words" (full). X-021: "another 4,900" words rests on the 5,458 figure that disk contradicts (5,521). X-012: "no measurement" is unsourced. |
| Correctness | 1 | V2 | NOT MET | X-010: R-2 "the ladder block is 3,260 B (815 tokens) and is the duplicate" describes Pragmatic's block, which this option keeps; removing Ponytail frees 730 tokens, not 815. X-017: "Ponytail repeats them" against "12 of 16". X-015: the 1,260 includes the 530-token map, which "`PONYTAIL_MAP=0`" can drop without turning Ponytail off. |
| Correctness | 1 | V1 | NOT MET | X-001: "The saving from removing either side is small" while the same paragraph gives Pragmatic at "8,580" tokens. X-002: "730 ... per session start" omits the 530-token map, and calls all 730 "the overlap" although only 12 of 16 lines overlap. X-003: "Lite was chosen to avoid a heavy second layer" is not in F4. |
| Correctness | 2 | V4 | MET | "Edit `src/superclaude/output-styles/pragmatic.md` in IronClaude, remove lines 152-185, run `make sync-dev`, and ship through a pull request." Matches the repo's edit-source-then-sync rule; lines 152-185 verified by diff-analysis. |
| Correctness | 2 | V3 | NOT MET | "Switch to a lighter output style" names no style, so the step cannot be executed as written; X-014: "Both are IronClaude source changes" mislabels the user-settings `outputStyle` key (F14). |
| Correctness | 2 | V2 | MET | "Set `"ponytail@ironclaude": false` under `enabledPlugins` in `~/.claude/settings.json` (do not delete the key, F14). ... change `user_settings_defaults.json`." The key exists at `user_settings_defaults.json:38` (diff-analysis metadata). |
| Correctness | 2 | V1 | MET | "No change. No file is edited and nobody is affected." Trivially feasible. |
| Correctness | 3 | V4 | MET | Uses "Pragmatic injection (main session and each subagent)", "ladder block", "Ponytail's rules" the same way in every section, and "option B" and "option C" match the labels used in the other papers. |
| Correctness | 3 | V3 | NOT MET | "Ponytail is 2,916 B" (lite) and "Ponytail covers the engineering rules in 490 words" (full figure, X-011) name the same text with two level measures. |
| Correctness | 3 | V2 | MET | Terms are stable: "per subagent start" and "per session start" are kept apart, "the 530-token map" is used the same way in Evidence and Cost, and "Ponytail repeats them" and "the duplicate" describe one relationship from either side. The wrong target of "duplicate" (X-010) is scored under Correctness 1. |
| Correctness | 3 | V1 | NOT MET | "The overlap costs about 730 tokens of Ponytail rules" in Position, but R-2 defines the overlap as "12 of 16 Ponytail rule lines" and "About 815 tokens of the ladder block": "overlap" means three different quantities. |
| Correctness | 4 | V4 | NOT MET | X-007: Cost "no capability is lost" against R-3 "If Ponytail is off (a user opt-out, F14), the session has no ladder at all." Also "about as much as Ponytail's own 730" against "no larger than option B". |
| Correctness | 4 | V3 | NOT MET | Position "keep Ponytail", but R-2 says the ladder block "disappears together with its duplicate meaning in Ponytail", which cannot disappear if Ponytail stays. |
| Correctness | 4 | V2 | MET | none found contradicting: searched Position, Evidence, Cost, Lost, Risk, Rollout. Cost "Gives up the measured 45% ... (UNVERIFIED)" agrees with Evidence "Nobody has measured it on top of Pragmatic." The R-2 mislabel (X-010) is an error, not a direct self-contradiction. |
| Correctness | 4 | V1 | NOT MET | X-001: "saving from removing either side is small" against "8,580" in the same sentence. X-004: "reinforces the rule instead of fighting it" against R-4 "replies end with a table and then a 'Skipped:' line". |
| Correctness | 5 | V4 | NOT MET | "the plugin is pinned and maintained upstream" has no F-number or rationale; "nothing safety-related is lost" cites F8 but F8 shows 4 of 16 lines without a counterpart. |
| Correctness | 5 | V3 | NOT MET | "Pragmatic has no measurement of what its 8,580 tokens buy" and "that could live in the skills that use it" have no source or rationale (X-012). |
| Correctness | 5 | V2 | MET | Nearly every claim is tagged: "12 of 16 rule lines have a counterpart (F8)", "(rules plus the 530-token map, F1, F2)", "reversed on OpenAI reasoning models (F13)", and the unproven saving is marked "(UNVERIFIED)". |
| Correctness | 5 | V1 | NOT MET | "Lite was chosen to avoid a heavy second layer" (F4 has only date and commit) and "reinforces the rule instead of fighting it" have no evidence. |

## Structure

| Dimension | # | Variant | Verdict | Evidence (quote or section, or "none found: searched ...") |
|---|---|---|---|---|
| Structure | 1 | V4 | MET | Order is "Position", "Evidence", "Cost (R-1)", "Overlap (R-2)", "Lost (R-3)", "Risk and check (R-4)", "Rollout (R-5)": the case comes before cost, risk and rollout. |
| Structure | 1 | V3 | MET | Same order: "Position", "Evidence", "Cost (R-1)" ... "Rollout (R-5)". |
| Structure | 1 | V2 | MET | Same order: "Position", "Evidence", "Cost (R-1)" ... "Rollout (R-5)". |
| Structure | 1 | V1 | MET | Same order: "Position", "Evidence", "Cost (R-1)" ... "Rollout (R-5)". |
| Structure | 2 | V4 | MET | One H1 ("Option D: keep both, refactor Pragmatic ...") and seven H2 sections; no H3 or orphan. |
| Structure | 2 | V3 | MET | One H1 ("Option C: turn Pragmatic off, keep Ponytail") and seven H2 sections; no orphan. |
| Structure | 2 | V2 | MET | One H1 ("Option B: turn Ponytail off, keep Pragmatic as it is") and seven H2 sections; bullets only inside Evidence and Cost. |
| Structure | 2 | V1 | MET | One H1 ("Option A: keep both installed as they are ...") and seven H2 sections; no orphan. |
| Structure | 3 | V4 | MET | Each section keeps to its heading: "Overlap (R-2)" is only the block cut, "Risk and check (R-4)" is risk plus check, "Rollout (R-5)" is the file steps. Minor spill: Cost carries "no capability is lost". |
| Structure | 3 | V3 | MET | "Cost (R-1)" carries only saving and lite-versus-full; "Rollout (R-5)" carries only the two changes. Minor spill: dependants listed under "Lost (R-3)". |
| Structure | 3 | V2 | MET | "Rollout (R-5)" is only the settings steps; "Risk and check (R-4)" only quality risk and the test. Minor spill: cost numbers repeated in Evidence. |
| Structure | 3 | V1 | MET | "Lost (R-3)" is "Nothing."; "Rollout (R-5)" is "No change." Minor spill: cost numbers appear in Position. |
| Structure | 4 | V4 | MET | F-numbers (F1, F3, F6, F7, F8, F10, F12, F14) all exist in facts.md; R-1..R-5 headings match requirements; "option B" and "option C" resolve to the sibling papers. |
| Structure | 4 | V3 | MET | F-numbers (F1, F5, F6, F7, F10, F12, F14) all exist in facts.md; R-1..R-5 headings resolve. |
| Structure | 4 | V2 | MET | F-numbers (F1, F2, F3, F6 to F14) all exist; R-2 "See F7 and F8" resolves; R-1..R-5 resolve. |
| Structure | 4 | V1 | MET | F-numbers (F1, F4, F6 to F12) all exist in facts.md; R-1..R-5 resolve. Several cites do not support the claim they follow (X-003), but each tag resolves. |
| Structure | 5 | V4 | MET | Headings "Position", "Evidence", "Cost (R-1)", "Risk and check (R-4)", "Rollout (R-5)" follow the decision-paper form. |
| Structure | 5 | V3 | MET | Same headings: "Position" through "Rollout (R-5)". |
| Structure | 5 | V2 | MET | Same headings: "Position" through "Rollout (R-5)". |
| Structure | 5 | V1 | MET | Same headings: "Position" through "Rollout (R-5)". |

## Clarity

| Dimension | # | Variant | Verdict | Evidence (quote or section, or "none found: searched ...") |
|---|---|---|---|---|
| Clarity | 1 | V4 | NOT MET | "Pragmatic's text may also be quoted by tests and docs"; "no larger than option B" is ambiguous (per subagent or per session). |
| Clarity | 1 | V3 | NOT MET | "Much of Pragmatic is process text ... that could live in the skills that use it"; "Switch to a lighter output style" names no style. |
| Clarity | 1 | V2 | NOT MET | "the saving may be negative for part of the workload"; "Existing users keep `true` until they edit their file" is plain, but the "may" hedge fails the standard. |
| Clarity | 1 | V1 | MET | none found: searched Position, Evidence, Cost, Overlap, Lost, Risk, Rollout for "may", "might", "could", "should", "as appropriate". Claims such as "Change nothing" and "Nothing." are direct. |
| Clarity | 2 | V4 | MET | "remove lines 152-185, run `make sync-dev`"; "`grep -rn "ladder" src tests docs`"; "Edit `src/superclaude/output-styles/pragmatic.md`". |
| Clarity | 2 | V3 | NOT MET | "Set `outputStyle` ... to another style" and "plus updates to the 19 files and their tests" name no target style and no concrete edit. |
| Clarity | 2 | V2 | MET | "Set `"ponytail@ironclaude": false` under `enabledPlugins` in `~/.claude/settings.json`"; "run the same three small coding tasks". |
| Clarity | 2 | V1 | MET | "read ten recent replies and count how often the 'Skipped:' line adds a fact"; "No file is edited". |
| Clarity | 3 | V4 | MET | Each H2 is one purpose, for example "Overlap (R-2): This option removes the duplicate itself: the 505-word ladder block (F7)." |
| Clarity | 3 | V3 | MET | Each H2 is one purpose, for example "Lost (R-3): The plain-English rule set, the DONE / NEXT table ...". |
| Clarity | 3 | V2 | MET | Each H2 is one purpose, for example "Lost (R-3): The codebase map, the levels, the `/ponytail-review` ... skills". |
| Clarity | 3 | V1 | MET | Each H2 is one purpose, for example "Lost (R-3): Nothing. That is the point of this option." |
| Clarity | 4 | V4 | NOT MET | none found: searched all sections. "ladder", "lite", "SubagentStart" and "F7" are used with no definition; "how to size a code change" is the only gloss. |
| Clarity | 4 | V3 | NOT MET | none found: searched all sections. "ladder block", "SubagentStart entry", "sweep chat-summary exception" are not defined. |
| Clarity | 4 | V2 | NOT MET | none found: searched all sections. "the ladder", "SessionStart", "the 530-token map" are not defined. |
| Clarity | 4 | V1 | NOT MET | none found: searched all sections. "the ladder block", "lite, the mildest level" and "closing line" are used with only partial glosses; "ladder" is never defined. |
| Clarity | 5 | V4 | MET | Rollout names the file, line range, `make sync-dev` and a pull request; Risk names the check. |
| Clarity | 5 | V3 | MET | "Set `outputStyle` ... and remove the SubagentStart entry in `hooks.json:173`"; check "run `uv run pytest ...` ... and list what fails". |
| Clarity | 5 | V2 | MET | "Set `"ponytail@ironclaude": false` ... change `user_settings_defaults.json`"; check "run the same three small coding tasks". |
| Clarity | 5 | V1 | MET | "No change." plus the check "read ten recent replies and count ...". |

## Risk coverage

| Dimension | # | Variant | Verdict | Evidence (quote or section, or "none found: searched ...") |
|---|---|---|---|---|
| Risk coverage | 1 | V4 | NOT MET | Two risks named ("opts out of Ponytail ... loses the ladder entirely"; "text may also be quoted by tests and docs") but no probability or impact for either. |
| Risk coverage | 1 | V3 | NOT MET | One risk with two consequences ("communication rules stop applying", "sweep tests fail"); no probability or impact grading. |
| Risk coverage | 1 | V2 | NOT MET | Risk "code quality or code size gets worse without Ponytail's wording"; the F13 and F12 notes in Evidence are not graded for probability or impact. |
| Risk coverage | 1 | V1 | NOT MET | One risk ("the closing-line clash (F11)"), graded only as "a cosmetic cost of a few lines per reply". |
| Risk coverage | 2 | V4 | NOT MET | The Risk section ends at "Check: `grep ...` and run `uv run pytest ...` after the cut"; no step says what to do with a hit or for an opted-out user. "covered while it is on" is not a mitigation for the opt-out. |
| Risk coverage | 2 | V3 | MET | Test failures: "plus updates to the 19 files and their tests" (Rollout); lost communication rules: "Switch to a lighter output style" (Position). Weak, but each named risk has a stated action. |
| Risk coverage | 2 | V2 | NOT MET | none found: searched Risk and Rollout. The check measures the risk, no step reduces it. |
| Risk coverage | 2 | V1 | NOT MET | none found: searched Risk and Evidence. The clash is accepted ("a cosmetic cost"), not mitigated. |
| Risk coverage | 3 | V4 | NOT MET | Failure mode named ("loses the ladder entirely") but no recovery step. |
| Risk coverage | 3 | V3 | NOT MET | Failure mode named ("or subagents still receive Pragmatic (F14)") but no recovery or rollback. |
| Risk coverage | 3 | V2 | NOT MET | Failure mode "(do not delete the key, F14)" but no recovery; reverting to `true` is not stated. |
| Risk coverage | 3 | V1 | NOT MET | none found: searched all sections. No failure mode with recovery. |
| Risk coverage | 4 | V4 | MET | "a model where Ponytail's hook does not run, loses the ladder entirely"; "(a user opt-out, F14)": names the external plugin as a dependency and its failure. |
| Risk coverage | 4 | V3 | NOT MET | none found: searched Evidence, Risk, Rollout. No external dependency and its failure is considered. |
| Risk coverage | 4 | V2 | MET | "Ponytail's cost saving is Claude-specific and reversed on OpenAI reasoning models (F13)": external model behaviour and its failure case. |
| Risk coverage | 4 | V1 | NOT MET | none found: searched all sections. Ponytail is an external plugin but no failure of it is considered. |
| Risk coverage | 5 | V4 | MET | "Check: `grep -rn "ladder" src tests docs` and run `uv run pytest tests/commands tests/skills -q` after the cut." |
| Risk coverage | 5 | V3 | MET | "Check: run `uv run pytest tests/commands tests/skills -q` with the style removed and list what fails." |
| Risk coverage | 5 | V2 | MET | "Check: run the same three small coding tasks with and without Ponytail ... and compare lines of code and output tokens." |
| Risk coverage | 5 | V1 | MET | "Check: read ten recent replies and count how often the 'Skipped:' line adds a fact that the table did not already carry." |

## Invariant and edge case coverage

| Dimension | # | Variant | Verdict | Evidence (quote or section, or "none found: searched ...") |
|---|---|---|---|---|
| Invariant | 1 | V4 | MET | "If Ponytail is off (a user opt-out, F14), the session has no ladder at all. Subagents get Ponytail's rules too (F3)": the no-Ponytail user and the subagent case. |
| Invariant | 1 | V3 | NOT MET | none found: searched Cost, Lost, Risk, Rollout. Only per-start rates ("per subagent start"); no empty, single or many case. |
| Invariant | 1 | V2 | NOT MET | none found: searched Cost, Risk, Rollout. "each subagent" is a per-unit rate; no no-Ponytail, single or many subagent case. |
| Invariant | 1 | V1 | NOT MET | none found: searched Position, Cost, Risk. "per session start and per subagent" is a per-unit rate only. |
| Invariant | 2 | V4 | MET | "a user opt-out, F14" (settings) and "a model where Ponytail's hook does not run" (hook) both remove the ladder that Pragmatic no longer carries. |
| Invariant | 2 | V3 | MET | "Set `outputStyle` in `~/.claude/settings.json` ..., and remove the SubagentStart entry in `hooks.json:173`, or subagents still receive Pragmatic (F14)." |
| Invariant | 2 | V2 | MET | "Set `"ponytail@ironclaude": false` under `enabledPlugins` ... (do not delete the key, F14). ... shipped default is `false`. Existing users keep `true`": settings file, installer default and existing state. |
| Invariant | 2 | V1 | NOT MET | none found: searched all sections. No settings, hook or plugin interaction is described. |
| Invariant | 3 | V4 | MET | "a model where Ponytail's hook does not run"; "Pragmatic's text may also be quoted by tests and docs": unguarded assumptions named. |
| Invariant | 3 | V3 | MET | "remove the SubagentStart entry ... or subagents still receive Pragmatic (F14)": removing the style alone leaves a gap. |
| Invariant | 3 | V2 | MET | "Ponytail's benchmark was run with no output style installed (F12). Nobody has measured it on top of Pragmatic."; "(UNVERIFIED)". |
| Invariant | 3 | V1 | MET | "that benchmark had no output style installed (F12)": names the gap in transferring the 45% figure. |
| Invariant | 4 | V4 | NOT MET | none found: searched Cost, Evidence. "about 815 tokens" and "about as much as Ponytail's own 730" carry no estimate-versus-real caveat. |
| Invariant | 4 | V3 | MET | "at least 19 files in IronClaude name the style": a lower-bound file count, so it admits the count may be higher. |
| Invariant | 4 | V2 | NOT MET | none found: searched Cost, Evidence. "about 730", "about 1,260" are presented without the bytes-over-4 caveat; "(UNVERIFIED)" marks a saving, not a count. |
| Invariant | 4 | V1 | NOT MET | none found: searched Position, Cost, Overlap. "about 730 tokens" and "About 815 tokens" carry no caveat. |
| Invariant | 5 | V4 | MET | "Subagents get Ponytail's rules too (F3), so they are covered while it is on": after the cut Pragmatic depends on Ponytail being on. |
| Invariant | 5 | V3 | NOT MET | none found: searched Evidence, Risk, Rollout. The reply-ending clash and the effect of Ponytail alone on prose workloads are not considered. |
| Invariant | 5 | V2 | MET | "The two disagree on how a reply ends (F11). Removing Ponytail removes the clash." |
| Invariant | 5 | V1 | MET | "The risk is the closing-line clash (F11): replies end with a table and then a 'Skipped:' line." |

Floor rule (Invariant dimension at least 1 of 5 for a base variant): V4 4, V3 3, V2 3, V1 2. All four pass.

## Subtotals (MET count out of 5)

| Dimension | V4 | V3 | V2 | V1 |
|---|---|---|---|---|
| Completeness | 3 | 2 | 4 | 2 |
| Correctness | 2 | 0 | 4 | 1 |
| Structure | 5 | 5 | 5 | 5 |
| Clarity | 3 | 2 | 3 | 4 |
| Risk coverage | 2 | 2 | 2 | 1 |
| Invariant and edge case coverage | 4 | 3 | 3 | 2 |
| Total (out of 30) | 19 | 14 | 21 | 15 |

