# Scoring pass 1 (forward order V1, V2, V3, V4), Step 3 qualitative rubric

Evaluator: independent, no advocate or other scoring files read. Inputs: rubric.md, facts.md, diff-analysis.md, variant-1-original.md .. variant-4-original.md.
Mapping: V1 = Option A (keep both), V2 = Option B (Ponytail off), V3 = Option C (Pragmatic off), V4 = Option D (cut Pragmatic's duplicate ladder).
Standard applied to all variants: MET needs a quote from the variant; hedges ("may", "could") count against Clarity 1; a check without a stated pass condition does not count as a success criterion (Completeness 4); Correctness 1 fails if any of X-001..X-021 that touch the variant is a real factual error; F-numbers resolve against facts.md, "option B/C" in V4 does not resolve inside V4.

## Completeness

| Dimension | # | Variant | Verdict | Evidence (quote or section, or "none found: searched ...") |
|---|---|---|---|---|
| Completeness | 1 | V1 | MET | R-1: "Lite versus full: no difference in tokens sent (F1, lite is 14 tokens longer)"; R-2: "12 of 16 Ponytail rule lines have a Pragmatic counterpart (F8). About 815 tokens"; R-3: "Nothing."; R-4 and R-5 sections present ("No file is edited and nobody is affected."). |
| Completeness | 1 | V2 | MET | R-1: "Saves about 730 tokens per subagent start and about 1,260 per session start ... The lite-versus-full question stops mattering."; R-2: "the ladder block is 3,260 B (815 tokens)"; R-3 lists map, levels, four skills, badge, `shortcut:`; R-5 names `~/.claude/settings.json` and `user_settings_defaults.json`. |
| Completeness | 1 | V3 | NOT MET | R-1 does not answer the lite-versus-full question: "The lite-versus-full question stays open (F1)." (no content); R-5 never says who is affected (only "Both are IronClaude source changes, plus updates to the 19 files"). R-2 gives only the 815 figure, not the 12-of-16 overlap. |
| Completeness | 1 | V4 | NOT MET | R-1: "The lite-versus-full question is unchanged (F1)." gives no content, so R-1 is half met; R-2 holds only "the 505-word ladder block (F7)", with no token figure or 12-of-16. R-3, R-4, R-5 are present. |
| Completeness | 2 | V1 | MET | R-4: "replies end with a table and then a 'Skipped:' line. This is a cosmetic cost of a few lines per reply." (a concrete failure scenario and its impact, though thin). |
| Completeness | 2 | V2 | MET | "reversed on OpenAI reasoning models (F13). IronClaude's defaults list GPT-class models, so the saving may be negative"; "Existing users keep `true` until they edit their file." |
| Completeness | 2 | V3 | MET | "remove the SubagentStart entry in `hooks.json:173`, or subagents still receive Pragmatic (F14)"; "the sweep tests fail". |
| Completeness | 2 | V4 | MET | "a user or workspace that opts out of Ponytail, or a model where Ponytail's hook does not run, loses the ladder entirely." |
| Completeness | 3 | V1 | NOT MET | none found: searched Position, Evidence, Rollout for prerequisites or dependants; only "No change." |
| Completeness | 3 | V2 | MET | "keep the one file that the rest of IronClaude depends on (F10)"; "(do not delete the key, F14)"; the shipped default in `user_settings_defaults.json` must also change. |
| Completeness | 3 | V3 | MET | "`sc-sweep-protocol` points to, and at least 19 files in IronClaude name the style"; "remove the SubagentStart entry in `hooks.json:173`". |
| Completeness | 3 | V4 | MET | "Pragmatic's other 90% (F10) is unique and other files depend on it"; "Subagents get Ponytail's rules too (F3), so they are covered while it is on"; "run `make sync-dev`". |
| Completeness | 4 | V1 | NOT MET | none found: searched R-4 and Rollout. Check is "read ten recent replies and count how often the 'Skipped:' line adds a fact", with no pass threshold or completion condition. |
| Completeness | 4 | V2 | NOT MET | none found: searched R-4. "compare lines of code and output tokens" has no pass condition (no stated acceptable size or token difference). |
| Completeness | 4 | V3 | NOT MET | none found: searched R-4. "run `uv run pytest tests/commands tests/skills -q` with the style removed and list what fails" lists breakage and does not define when the change counts as done. |
| Completeness | 4 | V4 | NOT MET | none found: searched R-4 and Rollout. "`grep -rn "ladder" src tests docs` and run `uv run pytest ... after the cut`" gives checks but no stated pass or done condition. |
| Completeness | 5 | V1 | NOT MET | none found: searched all sections for an exclusion; "Change nothing" and "No file is edited" define the option, not a scope boundary. |
| Completeness | 5 | V2 | MET | "Existing users keep `true` until they edit their file." (existing users explicitly outside the change); title "keep Pragmatic as it is". |
| Completeness | 5 | V3 | NOT MET | none found: searched Position, Lost, Rollout. No statement of what is left alone; the replacement style is not named or scoped. |
| Completeness | 5 | V4 | MET | "Keep every communication and process rule in Pragmatic."; "Workers need no change." |

## Correctness

| Dimension | # | Variant | Verdict | Evidence (quote or section, or "none found: searched ...") |
|---|---|---|---|---|
| Correctness | 1 | V1 | NOT MET | X-001: "The saving from removing either side is small and the risk of removing it is real." while the same text gives Pragmatic at 8,580 tokens. X-003: "Lite was chosen to avoid a heavy second layer" has no support in F4 (and lite is 14 tokens longer than full). |
| Correctness | 1 | V2 | NOT MET | X-010: R-2 says "the ladder block is 3,260 B (815 tokens) and is the duplicate" although turning Ponytail off removes Ponytail's 730 tokens, not that block. X-017: "Ponytail repeats them" overstates 12 of 16. X-015/X-016 also touch it. |
| Correctness | 1 | V3 | NOT MET | X-011: "Ponytail is 2,916 B" (lite) next to "490 words" (full figure; lite is 505). X-012: "Pragmatic has no measurement of what its 8,580 tokens buy" has no source. X-005: "-45%, cost -26%" cited with no note that it was measured at full without an output style. |
| Correctness | 1 | V4 | NOT MET | X-006: "Smaller than option C, no larger than option B" is false per subagent (815 vs 730). X-018: "the plugin is pinned and maintained upstream" is not in facts.md. X-008: "nothing safety-related is lost" is not shown (F8 matches 12 of 16). |
| Correctness | 2 | V1 | MET | "Change nothing." and "No file is edited and nobody is affected." (nothing to be infeasible). |
| Correctness | 2 | V2 | MET | "Set `"ponytail@ironclaude": false` under `enabledPlugins` in `~/.claude/settings.json` (do not delete the key, F14)"; the key exists at `user_settings_defaults.json:38` per diff-analysis. |
| Correctness | 2 | V3 | NOT MET | "Switch to a lighter output style" and "Set `outputStyle` ... to another style": no style is named or shown to exist, and its cost is not shown (X-013), so feasibility within constraints is not established. |
| Correctness | 2 | V4 | MET | "Edit `src/superclaude/output-styles/pragmatic.md` in IronClaude, remove lines 152-185, run `make sync-dev`, and ship through a pull request." (matches repo rule; lines confirmed in diff-analysis). |
| Correctness | 3 | V1 | NOT MET | X-002: "The overlap costs about 730 tokens of Ponytail rules" in Position, but R-2 "Overlap" says "About 815 tokens of the ladder block repeat in meaning"; "overlap" names two different things. |
| Correctness | 3 | V2 | NOT MET | X-010: "duplicate" is used for the 815-token Pragmatic block ("is the duplicate") in an option that removes Ponytail's text, so the term points to the wrong object. |
| Correctness | 3 | V3 | NOT MET | X-011: lite figure ("2,916 B") and full figure ("490 words") are mixed as if one version of Ponytail; R-2 "duplicate meaning in Ponytail" is applied to an 815-token block that is Pragmatic's. |
| Correctness | 3 | V4 | MET | "ladder block" is used for lines 152-185 throughout: "the ladder, root-cause and simplicity blocks (lines 152-185 ...)", "The ladder block is a duplicate in meaning", "the 505-word ladder block"; "duplicate in meaning" is used the same way each time. |
| Correctness | 4 | V1 | NOT MET | X-001: "saving from removing either side is small" vs "against 8,580 for Pragmatic" in the same Position paragraph. |
| Correctness | 4 | V2 | MET | Cost "Saves about 730 tokens per subagent start and about 1,260 per session start" matches Evidence "about 730 tokens off each subagent and about 1,260 off each session start"; "Gives up the measured 45% ... (UNVERIFIED)" is consistent with "Nobody has measured it on top of Pragmatic". (X-010 is a mismatch of R-2 with the option, not a direct contradiction.) |
| Correctness | 4 | V3 | MET | Position "Switch to a lighter output style and keep Ponytail" matches Cost "Saves about 8,580 tokens" and Rollout "Set `outputStyle` ... to another style"; Lost and Rollout both name the 19 files. No pair of statements conflicts (X-011 is a figure mismatch, not a contradiction). |
| Correctness | 4 | V4 | NOT MET | X-007: Cost says "no capability is lost" while R-3 says "If Ponytail is off (a user opt-out, F14), the session has no ladder at all." |
| Correctness | 5 | V1 | NOT MET | "which reinforces the rule instead of fighting it" and "Lite was chosen to avoid a heavy second layer" have no support in the document or F4 (X-003, X-004). |
| Correctness | 5 | V2 | MET | Claims carry sources or flags: "(F13)", "(F14)", "(UNVERIFIED)", "Nobody has measured it on top of Pragmatic." |
| Correctness | 5 | V3 | NOT MET | "Pragmatic has no measurement of what its 8,580 tokens buy" is asserted with no source (X-012); "largest saving" is gross, no replacement style netted (X-013). |
| Correctness | 5 | V4 | NOT MET | "the plugin is pinned and maintained upstream" has no source (X-018); "Ponytail's rules are the better-measured copy (F12)" ignores that F12 was measured at full with no output style (X-005). |

## Structure

| Dimension | # | Variant | Verdict | Evidence (quote or section, or "none found: searched ...") |
|---|---|---|---|---|
| Structure | 1 | V1 | MET | Order is Position, Evidence, Cost (R-1), Overlap (R-2), Lost (R-3), Risk and check (R-4), Rollout (R-5); the position is stated before the evidence that supports it, and rollout last. |
| Structure | 1 | V2 | MET | Same order: "## Position", "## Evidence", "## Cost (R-1)", "## Overlap (R-2)", "## Lost (R-3)", "## Risk and check (R-4)", "## Rollout (R-5)". |
| Structure | 1 | V3 | MET | Same order: "## Position" through "## Rollout (R-5)"; Lost (what breaks) precedes Risk and check, which precedes Rollout. |
| Structure | 1 | V4 | MET | Same order: "## Position" through "## Rollout (R-5)". (The unresolved option B and C references are scored under Structure 4.) |
| Structure | 2 | V1 | MET | One H1 and seven H2 sections; bullets only inside Evidence and Cost; no H3 orphans. |
| Structure | 2 | V2 | MET | One H1 and seven H2 sections; bullets only inside Evidence and Cost; no H3 orphans. |
| Structure | 2 | V3 | MET | One H1 and seven H2 sections; bullets only inside Evidence; no H3 orphans. |
| Structure | 2 | V4 | MET | One H1 and seven H2 sections; bullets only inside Evidence; no H3 orphans. |
| Structure | 3 | V1 | MET | Each section carries one concern: "## Overlap (R-2)" holds only the overlap figures, "## Lost (R-3)" only "Nothing.", "## Risk and check (R-4)" only the clash and its check. |
| Structure | 3 | V2 | NOT MET | "## Overlap (R-2)" is only "See F7 and F8: the ladder block is 3,260 B (815 tokens) and is the duplicate." The overlap count (12 of 16) and the full cost figures ("about 730 tokens off each subagent and about 1,260 off each session start") sit under Evidence and repeat under Cost (R-1). |
| Structure | 3 | V3 | MET | "## Cost (R-1)" holds the saving, "## Overlap (R-2)" the ladder block, "## Lost (R-3)" the lost rules and dependants, "## Risk and check (R-4)" the test breakage and the command. |
| Structure | 3 | V4 | MET | "## Cost (R-1)" holds the 815-token saving, "## Overlap (R-2)" the cut itself ("removes the duplicate itself"), "## Lost (R-3)" the coupling to Ponytail, "## Risk and check (R-4)" the opt-out and the checks. |
| Structure | 4 | V1 | MET | Section titles carry the R-number ("## Cost (R-1)" .. "## Rollout (R-5)") and claims cite F-numbers that exist in facts.md (F1, F4, F6, F7, F8, F9, F10, F11, F12). |
| Structure | 4 | V2 | MET | "(R-1)" .. "(R-5)" in headings; "(F1, F2)", "(F3)", "(F11)", "(F12)", "(F13)", "(F14)" all resolve in facts.md. |
| Structure | 4 | V3 | MET | "(R-1)" .. "(R-5)" in headings; "(F5, F6)", "(F7)", "(F10)", "(F12)", "(F14)" all resolve in facts.md. |
| Structure | 4 | V4 | NOT MET | "Smaller than option C, no larger than option B" points to options that are not defined anywhere in this document (S-001). The F and R numbers themselves resolve. |
| Structure | 5 | V1 | MET | Has position, evidence, cost, overlap, lost, risk and check, rollout ("## Rollout (R-5)": "No change."). |
| Structure | 5 | V2 | MET | Has position, evidence, cost, risk and check ("Risk: code quality or code size gets worse"), rollout with file and key. |
| Structure | 5 | V3 | MET | Has position, evidence, cost, risk and check, rollout ("Set `outputStyle` in `~/.claude/settings.json` ..."). |
| Structure | 5 | V4 | MET | Has position, evidence, cost, risk and check, rollout ("Edit `src/superclaude/output-styles/pragmatic.md` ..."). |

## Clarity

| Dimension | # | Variant | Verdict | Evidence (quote or section, or "none found: searched ...") |
|---|---|---|---|---|
| Clarity | 1 | V1 | MET | none found of "may", "might", "could", "should consider", "as appropriate": searched all sections. Imperative form: "Change nothing."; "No change." |
| Clarity | 1 | V2 | NOT MET | "so the saving may be negative for part of the workload" (hedged, Evidence bullet on F13). |
| Clarity | 1 | V3 | NOT MET | "that could live in the skills that use it" (Evidence); "Switch to a lighter output style" and "another style" leave the target unnamed. |
| Clarity | 1 | V4 | NOT MET | "Pragmatic's text may also be quoted by tests and docs." (Risk and check). |
| Clarity | 2 | V1 | MET | "read ten recent replies and count how often the 'Skipped:' line adds a fact that the table did not already carry." |
| Clarity | 2 | V2 | MET | "Set `"ponytail@ironclaude": false` under `enabledPlugins` in `~/.claude/settings.json`"; "run the same three small coding tasks with and without Ponytail". |
| Clarity | 2 | V3 | NOT MET | Rollout step one is abstract: "Set `outputStyle` in `~/.claude/settings.json` to another style"; no style is named, and "the 19 files" are not listed. (The `hooks.json:173` and pytest steps are concrete.) |
| Clarity | 2 | V4 | MET | "Edit `src/superclaude/output-styles/pragmatic.md` ..., remove lines 152-185, run `make sync-dev`"; "`grep -rn "ladder" src tests docs`". |
| Clarity | 3 | V1 | MET | Each heading states its purpose ("Overlap (R-2)", "Lost (R-3)", "Rollout (R-5)"); each section is one to two sentences or bullets. |
| Clarity | 3 | V2 | MET | Each heading states its purpose; each section can be summarised in one sentence (R-3: list of lost items; R-5: set the key false). |
| Clarity | 3 | V3 | MET | Each heading states its purpose; Lost can be summarised as "owner communication rules and their dependants". |
| Clarity | 3 | V4 | MET | Each heading states its purpose; Lost can be summarised as "Pragmatic no longer carries the ladder alone". |
| Clarity | 4 | V1 | NOT MET | none found: searched all sections for a definition of "ladder", "lite", "the closing line" or the F-numbers; "The ladder has sat in Pragmatic since 2026-09-27" uses the term as known. |
| Clarity | 4 | V2 | NOT MET | none found: "the ladder, the root-cause rule, the simplicity guardrails and the never-simplify list (F7)" names the parts but does not say what the ladder is; "SessionStart", "SubagentStart", "enabledPlugins" are not explained. |
| Clarity | 4 | V3 | NOT MET | none found: "the ladder block", "SubagentStart entry", "DONE / NEXT table" and "sweep chat-summary exception" are used with no definition. |
| Clarity | 4 | V4 | NOT MET | none found: "the ladder, root-cause and simplicity blocks (lines 152-185 ...)" locates the text but never says what the ladder is; "lite", "SubagentStart" and the F-numbers are not defined. |
| Clarity | 5 | V1 | MET | "Change nothing."; "Check: read ten recent replies and count ..." |
| Clarity | 5 | V2 | MET | "Set `"ponytail@ironclaude": false` ..."; "For new workspaces change `user_settings_defaults.json` so the shipped default is `false`." |
| Clarity | 5 | V3 | MET | "remove the SubagentStart entry in `hooks.json:173`"; "run `uv run pytest tests/commands tests/skills -q` with the style removed". |
| Clarity | 5 | V4 | MET | "remove lines 152-185, run `make sync-dev`, and ship through a pull request."; "run `uv run pytest tests/commands tests/skills -q` after the cut". |


## Risk coverage

| Dimension | # | Variant | Verdict | Evidence (quote or section, or "none found: searched ...") |
|---|---|---|---|---|
| Risk coverage | 1 | V1 | NOT MET | none found: searched R-4. One risk ("the closing-line clash (F11)"), impact "a cosmetic cost of a few lines per reply", no probability and no second or third risk. |
| Risk coverage | 1 | V2 | NOT MET | none found: searched R-4 and Evidence. Main risk "code quality or code size gets worse" plus the F13 model risk, no probabilities, fewer than three rated risks. |
| Risk coverage | 1 | V3 | NOT MET | none found: searched R-4 and Lost. "the owner's explicit communication rules stop applying" and test failures, no probability, fewer than three rated risks. |
| Risk coverage | 1 | V4 | NOT MET | none found: searched R-4 and Lost. Two risks (opt-out or hook not running; text quoted by tests and docs), no probability or impact rating. |
| Risk coverage | 2 | V1 | NOT MET | none found: searched R-4. The clash is accepted ("cosmetic cost") and only detected, not mitigated. |
| Risk coverage | 2 | V2 | NOT MET | none found: searched R-4 and Rollout. The check detects worse quality but no response (such as flipping the key back) is stated. |
| Risk coverage | 2 | V3 | NOT MET | none found: searched R-4 and Rollout. "the owner's explicit communication rules stop applying" has no replacement or fallback; only the test updates are planned ("plus updates to the 19 files and their tests"). |
| Risk coverage | 2 | V4 | NOT MET | none found: searched Lost and R-4. "loses the ladder entirely" for opt-out users has no fix; "they are covered while it is on" covers subagents only while Ponytail is on. |
| Risk coverage | 3 | V1 | NOT MET | none found: searched R-4 and Rollout for failure handling, rollback, revert or recovery. |
| Risk coverage | 3 | V2 | NOT MET | none found: searched R-4 and Rollout for rollback or recovery. "do not delete the key" is prevention, not recovery. |
| Risk coverage | 3 | V3 | NOT MET | none found: searched R-4 and Rollout for rollback or recovery. "or subagents still receive Pragmatic" names a failure mode and the removal step, but no way back if the change goes wrong. |
| Risk coverage | 3 | V4 | NOT MET | none found: searched R-4 and Rollout for rollback or recovery. The failure mode is named ("loses the ladder entirely") with no recovery. |
| Risk coverage | 4 | V1 | NOT MET | none found: searched all sections for plugin, model or installer failure; only "Ponytail was added on top of it on 2026-11-04". |
| Risk coverage | 4 | V2 | MET | "Ponytail's cost saving is Claude-specific and reversed on OpenAI reasoning models (F13)"; "(do not delete the key, F14)" (the installer adds the key back). |
| Risk coverage | 4 | V3 | NOT MET | none found: searched all sections for an external dependency failure. The replacement output style is a dependency that is not examined. |
| Risk coverage | 4 | V4 | MET | "a model where Ponytail's hook does not run, loses the ladder entirely"; "If Ponytail is off (a user opt-out, F14), the session has no ladder at all." |
| Risk coverage | 5 | V1 | MET | "Check: read ten recent replies and count how often the 'Skipped:' line adds a fact that the table did not already carry." |
| Risk coverage | 5 | V2 | MET | "Check: run the same three small coding tasks with and without Ponytail on the models you use and compare lines of code and output tokens." |
| Risk coverage | 5 | V3 | MET | "Check: run `uv run pytest tests/commands tests/skills -q` with the style removed and list what fails." |
| Risk coverage | 5 | V4 | MET | "Check: `grep -rn "ladder" src tests docs` and run `uv run pytest tests/commands tests/skills -q` after the cut." |


## Invariant and edge case coverage

| Dimension | # | Variant | Verdict | Evidence (quote or section, or "none found: searched ...") |
|---|---|---|---|---|
| Invariant | 1 | V1 | NOT MET | none found: searched Position, Cost, Rollout for users with no Ponytail, a single subagent or many subagents. "per session start and per subagent" gives a per-unit cost with no case analysis. |
| Invariant | 1 | V2 | MET | "Existing users keep `true` until they edit their file." and "For new workspaces change `user_settings_defaults.json`" (mixed population of users with and without Ponytail). |
| Invariant | 1 | V3 | NOT MET | none found: searched Cost, Lost, Rollout. "per subagent start and per main-session prompt prefix" gives per-unit costs, with no case for users or subagents that differ. |
| Invariant | 1 | V4 | MET | "If Ponytail is off (a user opt-out, F14), the session has no ladder at all. Subagents get Ponytail's rules too (F3), so they are covered while it is on." |
| Invariant | 2 | V1 | NOT MET | none found: searched all sections for a settings, hook, plugin or output-style interaction. The only mention is "Ponytail was added on top of it ... at lite". |
| Invariant | 2 | V2 | MET | "Set `"ponytail@ironclaude": false` under `enabledPlugins` ... (do not delete the key, F14). For new workspaces change `user_settings_defaults.json`" (user settings vs shipped defaults vs installer). |
| Invariant | 2 | V3 | MET | "Set `outputStyle` in `~/.claude/settings.json` ..., and remove the SubagentStart entry in `hooks.json:173`, or subagents still receive Pragmatic (F14)." |
| Invariant | 2 | V4 | MET | "a model where Ponytail's hook does not run, loses the ladder entirely"; Ponytail (plugin, SubagentStart) becomes the only carrier of rules that Pragmatic (output style, hook) used to carry. |
| Invariant | 3 | V1 | MET | "Lite versus full ... The measured output saving of full is 45% on code tasks, but that benchmark had no output style installed (F12)." (names an unguarded assumption). |
| Invariant | 3 | V2 | MET | "Nobody has measured it on top of Pragmatic."; "(UNVERIFIED)"; "(do not delete the key, F14)". |
| Invariant | 3 | V3 | MET | "or subagents still receive Pragmatic (F14)" (names the unguarded path through the hook). |
| Invariant | 3 | V4 | MET | "a user or workspace that opts out of Ponytail, or a model where Ponytail's hook does not run" (a guard the option now needs). |
| Invariant | 4 | V1 | MET | "that benchmark had no output style installed (F12)" flags that the measured token saving may not equal the saving in this setup; "no difference in tokens sent (F1, lite is 14 tokens longer)". |
| Invariant | 4 | V2 | MET | "(UNVERIFIED)" on the 45% saving; "compare lines of code and output tokens" replaces the estimate with a measured run. |
| Invariant | 4 | V3 | NOT MET | none found: searched Evidence and Cost for any caveat on the token figures. "about 8,580 tokens" and "output tokens -45%, cost -26%" are used as exact; "at least 19 files" is used as "the 19 files" in Rollout. |
| Invariant | 4 | V4 | NOT MET | none found: searched Evidence, Cost, R-4. "about 815 tokens" and "lines 152-185" carry no caveat for estimate vs actual; "Ponytail's rules are the better-measured copy (F12)" ignores the full-level, no-style conditions. |
| Invariant | 5 | V1 | MET | "The risk is the closing-line clash (F11): replies end with a table and then a 'Skipped:' line." |
| Invariant | 5 | V2 | MET | "The two disagree on how a reply ends (F11). Removing Ponytail removes the clash."; "Nobody has measured it on top of Pragmatic." |
| Invariant | 5 | V3 | MET | "The sweep chat-summary exception defined in `pragmatic.md` is the rule that `sc-sweep-protocol` points to" (removing one component breaks another that relies on it). |
| Invariant | 5 | V4 | MET | "If Ponytail is off (a user opt-out, F14), the session has no ladder at all." (the cut makes Pragmatic depend on Ponytail). |


## Subtotals (MET count out of 5)

| Dimension | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| Completeness | 2 | 4 | 2 | 3 |
| Correctness | 1 | 3 | 1 | 2 |
| Structure | 5 | 4 | 5 | 4 |
| Clarity | 4 | 3 | 2 | 3 |
| Risk coverage | 1 | 2 | 1 | 2 |
| Invariant and edge case coverage | 3 | 5 | 3 | 4 |
| Total (of 30) | 16 | 21 | 14 | 18 |

Floor rule (Invariant and edge case coverage below 1 of 5 is ineligible as base): no variant is below 1; all four are eligible.
