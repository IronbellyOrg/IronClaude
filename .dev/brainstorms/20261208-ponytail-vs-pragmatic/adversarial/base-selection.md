# Base Selection

## Quantitative Scoring (50% weight)

Method (deterministic, script run on the variant files): RC = share of R-1..R-5 headings present; IC = 1 - (contradictions flagged against the variant in diff-analysis / claim sentences), claim sentence = a sentence of 4+ words holding a digit, backtick, F-number or R-number; SR = claim sentences / (claim sentences + sentences with a vague word); DC = F-references that resolve in facts.md; SC = H2 sections / max. Contradiction counts per variant come from the X-NNN rows whose own text is wrong: V1 X-001, 002, 003, 004, 009 (5); V2 X-005, 009, 010, 015, 016, 017, 020 (7); V3 X-005, 011, 012, 013, 014, 021 (6); V4 X-005, 006, 007, 008, 009, 018, 019 (7). This layer is crude: RC, DC and SC are 1.0 for all four, so only IC and SR separate the variants, and a short variant full of numbers is favoured.

| Metric | Weight | V1 | V2 | V3 | V4 |
|---|---|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 1.000 | 1.000 | 1.000 | 1.000 |
| Internal consistency (IC) | 0.25 | 0.545 | 0.562 | 0.667 | 0.417 |
| Specificity ratio (SR) | 0.15 | 0.917 | 0.889 | 1.000 | 0.923 |
| Dependency completeness (DC) | 0.15 | 1.000 | 1.000 | 1.000 | 1.000 |
| Section coverage (SC) | 0.15 | 1.000 | 1.000 | 1.000 | 1.000 |
| **quant_score** | | **0.874** | **0.874** | **0.917** | **0.843** |

## Qualitative Scoring (50% weight): additive binary rubric, 30 criteria

Two independent passes (forward V1-V4 in `scoring-pass1.md`, reverse V4-V1 in `scoring-pass2.md`), then re-evaluation of each disagreement. Per-criterion evidence (Claim-Evidence-Verdict) is in the two pass files; the table below is the final verdict with the evidence of the pass it agrees with, or the re-evaluation text.

### Completeness (5 criteria)

| # | Variant | Final | Passes | Evidence |
|---|---|---|---|---|
| 1 | V1 | MET | M/M | R-1: "Lite versus full: no difference in tokens sent (F1, lite is 14 tokens longer)"; R-2: "12 of 16 Ponytail rule lines have a Pragmatic counterpart (F8). About 815 tokens"; R-3: "Nothing."; R-4 and R-5 sections present ("No file |
| 1 | V2 | MET | M/M | R-1: "Saves about 730 tokens per subagent start and about 1,260 per session start ... The lite-versus-full question stops mattering."; R-2: "the ladder block is 3,260 B (815 tokens)"; R-3 lists map, levels, four skills, badge, `sh |
| 1 | V3 | NOT MET | N/N | R-1 does not answer the lite-versus-full question: "The lite-versus-full question stays open (F1)." (no content); R-5 never says who is affected (only "Both are IronClaude source changes, plus updates to the 19 files"). R-2 gives  |
| 1 | V4 | NOT MET | N/N | R-1: "The lite-versus-full question is unchanged (F1)." gives no content, so R-1 is half met; R-2 holds only "the 505-word ladder block (F7)", with no token figure or 12-of-16. R-3, R-4, R-5 are present. |
| 2 | V1 | MET | M/M | R-4: "replies end with a table and then a 'Skipped:' line. This is a cosmetic cost of a few lines per reply." (a concrete failure scenario and its impact, though thin). |
| 2 | V2 | MET | M/M | "reversed on OpenAI reasoning models (F13). IronClaude's defaults list GPT-class models, so the saving may be negative"; "Existing users keep `true` until they edit their file." |
| 2 | V3 | MET | M/M | "remove the SubagentStart entry in `hooks.json:173`, or subagents still receive Pragmatic (F14)"; "the sweep tests fail". |
| 2 | V4 | MET | M/M | "a user or workspace that opts out of Ponytail, or a model where Ponytail's hook does not run, loses the ladder entirely." |
| 3 | V1 | NOT MET | N/N | none found: searched Position, Evidence, Rollout for prerequisites or dependants; only "No change." |
| 3 | V2 | MET | M/M | "keep the one file that the rest of IronClaude depends on (F10)"; "(do not delete the key, F14)"; the shipped default in `user_settings_defaults.json` must also change. |
| 3 | V3 | MET | M/M | "`sc-sweep-protocol` points to, and at least 19 files in IronClaude name the style"; "remove the SubagentStart entry in `hooks.json:173`". |
| 3 | V4 | MET | M/M | "Pragmatic's other 90% (F10) is unique and other files depend on it"; "Subagents get Ponytail's rules too (F3), so they are covered while it is on"; "run `make sync-dev`". |
| 4 | V1 | NOT MET | N/N | none found: searched R-4 and Rollout. Check is "read ten recent replies and count how often the 'Skipped:' line adds a fact", with no pass threshold or completion condition. |
| 4 | V2 | NOT MET | N/N | none found: searched R-4. "compare lines of code and output tokens" has no pass condition (no stated acceptable size or token difference). |
| 4 | V3 | NOT MET | N/N | none found: searched R-4. "run `uv run pytest tests/commands tests/skills -q` with the style removed and list what fails" lists breakage and does not define when the change counts as done. |
| 4 | V4 | NOT MET | N/N | none found: searched R-4 and Rollout. "`grep -rn "ladder" src tests docs` and run `uv run pytest ... after the cut`" gives checks but no stated pass or done condition. |
| 5 | V1 | NOT MET | N/N | none found: searched all sections for an exclusion; "Change nothing" and "No file is edited" define the option, not a scope boundary. |
| 5 | V2 | MET | M/M | "Existing users keep `true` until they edit their file." (existing users explicitly outside the change); title "keep Pragmatic as it is". |
| 5 | V3 | NOT MET | N/N | none found: searched Position, Lost, Rollout. No statement of what is left alone; the replacement style is not named or scoped. |
| 5 | V4 | MET | M/M | "Keep every communication and process rule in Pragmatic."; "Workers need no change." |

### Correctness (5 criteria)

| # | Variant | Final | Passes | Evidence |
|---|---|---|---|---|
| 1 | V1 | NOT MET | N/N | X-001: "The saving from removing either side is small and the risk of removing it is real." while the same text gives Pragmatic at 8,580 tokens. X-003: "Lite was chosen to avoid a heavy second layer" has no support in F4 (and lite |
| 1 | V2 | NOT MET | N/N | X-010: R-2 says "the ladder block is 3,260 B (815 tokens) and is the duplicate" although turning Ponytail off removes Ponytail's 730 tokens, not that block. X-017: "Ponytail repeats them" overstates 12 of 16. X-015/X-016 also touc |
| 1 | V3 | NOT MET | N/N | X-011: "Ponytail is 2,916 B" (lite) next to "490 words" (full figure; lite is 505). X-012: "Pragmatic has no measurement of what its 8,580 tokens buy" has no source. X-005: "-45%, cost -26%" cited with no note that it was measured |
| 1 | V4 | NOT MET | N/N | X-006: "Smaller than option C, no larger than option B" is false per subagent (815 vs 730). X-018: "the plugin is pinned and maintained upstream" is not in facts.md. X-008: "nothing safety-related is lost" is not shown (F8 matches |
| 2 | V1 | MET | M/M | "Change nothing." and "No file is edited and nobody is affected." (nothing to be infeasible). |
| 2 | V2 | MET | M/M | "Set `"ponytail@ironclaude": false` under `enabledPlugins` in `~/.claude/settings.json` (do not delete the key, F14)"; the key exists at `user_settings_defaults.json:38` per diff-analysis. |
| 2 | V3 | NOT MET | N/N | "Switch to a lighter output style" and "Set `outputStyle` ... to another style": no style is named or shown to exist, and its cost is not shown (X-013), so feasibility within constraints is not established. |
| 2 | V4 | MET | M/M | "Edit `src/superclaude/output-styles/pragmatic.md` in IronClaude, remove lines 152-185, run `make sync-dev`, and ship through a pull request." (matches repo rule; lines confirmed in diff-analysis). |
| 3 | V1 | NOT MET | N/N | X-002: "The overlap costs about 730 tokens of Ponytail rules" in Position, but R-2 "Overlap" says "About 815 tokens of the ladder block repeat in meaning"; "overlap" names two different things. |
| 3 | V2 | NOT MET | N/M (resolved) | Re-evaluated with both passes: V2 R-2 says the 815-token Pragmatic block 'is the duplicate' although V2 removes Ponytail and leaves that block in place (X-010). The term points at the wrong object, so terminology is not used accur |
| 3 | V3 | NOT MET | N/N | X-011: lite figure ("2,916 B") and full figure ("490 words") are mixed as if one version of Ponytail; R-2 "duplicate meaning in Ponytail" is applied to an 815-token block that is Pragmatic's. |
| 3 | V4 | MET | M/M | "ladder block" is used for lines 152-185 throughout: "the ladder, root-cause and simplicity blocks (lines 152-185 ...)", "The ladder block is a duplicate in meaning", "the 505-word ladder block"; "duplicate in meaning" is used the |
| 4 | V1 | NOT MET | N/N | X-001: "saving from removing either side is small" vs "against 8,580 for Pragmatic" in the same Position paragraph. |
| 4 | V2 | MET | M/M | Cost "Saves about 730 tokens per subagent start and about 1,260 per session start" matches Evidence "about 730 tokens off each subagent and about 1,260 off each session start"; "Gives up the measured 45% ... (UNVERIFIED)" is consi |
| 4 | V3 | NOT MET | M/N (resolved) | Re-evaluated: V3 Position says 'keep Ponytail' while R-2 says the ladder block 'disappears together with its duplicate meaning in Ponytail'. Ponytail stays, so its copy cannot disappear: Position and Overlap conflict. |
| 4 | V4 | NOT MET | N/N | X-007: Cost says "no capability is lost" while R-3 says "If Ponytail is off (a user opt-out, F14), the session has no ladder at all." |
| 5 | V1 | NOT MET | N/N | "which reinforces the rule instead of fighting it" and "Lite was chosen to avoid a heavy second layer" have no support in the document or F4 (X-003, X-004). |
| 5 | V2 | MET | M/M | Claims carry sources or flags: "(F13)", "(F14)", "(UNVERIFIED)", "Nobody has measured it on top of Pragmatic." |
| 5 | V3 | NOT MET | N/N | "Pragmatic has no measurement of what its 8,580 tokens buy" is asserted with no source (X-012); "largest saving" is gross, no replacement style netted (X-013). |
| 5 | V4 | NOT MET | N/N | "the plugin is pinned and maintained upstream" has no source (X-018); "Ponytail's rules are the better-measured copy (F12)" ignores that F12 was measured at full with no output style (X-005). |

### Structure (5 criteria)

| # | Variant | Final | Passes | Evidence |
|---|---|---|---|---|
| 1 | V1 | MET | M/M | Order is Position, Evidence, Cost (R-1), Overlap (R-2), Lost (R-3), Risk and check (R-4), Rollout (R-5); the position is stated before the evidence that supports it, and rollout last. |
| 1 | V2 | MET | M/M | Same order: "## Position", "## Evidence", "## Cost (R-1)", "## Overlap (R-2)", "## Lost (R-3)", "## Risk and check (R-4)", "## Rollout (R-5)". |
| 1 | V3 | MET | M/M | Same order: "## Position" through "## Rollout (R-5)"; Lost (what breaks) precedes Risk and check, which precedes Rollout. |
| 1 | V4 | MET | M/M | Same order: "## Position" through "## Rollout (R-5)". (The unresolved option B and C references are scored under Structure 4.) |
| 2 | V1 | MET | M/M | One H1 and seven H2 sections; bullets only inside Evidence and Cost; no H3 orphans. |
| 2 | V2 | MET | M/M | One H1 and seven H2 sections; bullets only inside Evidence and Cost; no H3 orphans. |
| 2 | V3 | MET | M/M | One H1 and seven H2 sections; bullets only inside Evidence; no H3 orphans. |
| 2 | V4 | MET | M/M | One H1 and seven H2 sections; bullets only inside Evidence; no H3 orphans. |
| 3 | V1 | MET | M/M | Each section carries one concern: "## Overlap (R-2)" holds only the overlap figures, "## Lost (R-3)" only "Nothing.", "## Risk and check (R-4)" only the clash and its check. |
| 3 | V2 | MET | N/M (resolved) | Re-evaluated: sections are mostly separate; the repeated cost figures in Evidence are a minor spill both passes noted. |
| 3 | V3 | MET | M/M | "## Cost (R-1)" holds the saving, "## Overlap (R-2)" the ladder block, "## Lost (R-3)" the lost rules and dependants, "## Risk and check (R-4)" the test breakage and the command. |
| 3 | V4 | MET | M/M | "## Cost (R-1)" holds the 815-token saving, "## Overlap (R-2)" the cut itself ("removes the duplicate itself"), "## Lost (R-3)" the coupling to Ponytail, "## Risk and check (R-4)" the opt-out and the checks. |
| 4 | V1 | MET | M/M | Section titles carry the R-number ("## Cost (R-1)" .. "## Rollout (R-5)") and claims cite F-numbers that exist in facts.md (F1, F4, F6, F7, F8, F9, F10, F11, F12). |
| 4 | V2 | MET | M/M | "(R-1)" .. "(R-5)" in headings; "(F1, F2)", "(F3)", "(F11)", "(F12)", "(F13)", "(F14)" all resolve in facts.md. |
| 4 | V3 | MET | M/M | "(R-1)" .. "(R-5)" in headings; "(F5, F6)", "(F7)", "(F10)", "(F12)", "(F14)" all resolve in facts.md. |
| 4 | V4 | NOT MET | N/M (resolved) | Re-evaluated: 'option B' and 'option C' are not defined inside V4, so these cross-references do not resolve there (S-001). |
| 5 | V1 | MET | M/M | Has position, evidence, cost, overlap, lost, risk and check, rollout ("## Rollout (R-5)": "No change."). |
| 5 | V2 | MET | M/M | Has position, evidence, cost, risk and check ("Risk: code quality or code size gets worse"), rollout with file and key. |
| 5 | V3 | MET | M/M | Has position, evidence, cost, risk and check, rollout ("Set `outputStyle` in `~/.claude/settings.json` ..."). |
| 5 | V4 | MET | M/M | Has position, evidence, cost, risk and check, rollout ("Edit `src/superclaude/output-styles/pragmatic.md` ..."). |

### Clarity (5 criteria)

| # | Variant | Final | Passes | Evidence |
|---|---|---|---|---|
| 1 | V1 | MET | M/M | none found of "may", "might", "could", "should consider", "as appropriate": searched all sections. Imperative form: "Change nothing."; "No change." |
| 1 | V2 | NOT MET | N/N | "so the saving may be negative for part of the workload" (hedged, Evidence bullet on F13). |
| 1 | V3 | NOT MET | N/N | "that could live in the skills that use it" (Evidence); "Switch to a lighter output style" and "another style" leave the target unnamed. |
| 1 | V4 | NOT MET | N/N | "Pragmatic's text may also be quoted by tests and docs." (Risk and check). |
| 2 | V1 | MET | M/M | "read ten recent replies and count how often the 'Skipped:' line adds a fact that the table did not already carry." |
| 2 | V2 | MET | M/M | "Set `"ponytail@ironclaude": false` under `enabledPlugins` in `~/.claude/settings.json`"; "run the same three small coding tasks with and without Ponytail". |
| 2 | V3 | NOT MET | N/N | Rollout step one is abstract: "Set `outputStyle` in `~/.claude/settings.json` to another style"; no style is named, and "the 19 files" are not listed. (The `hooks.json:173` and pytest steps are concrete.) |
| 2 | V4 | MET | M/M | "Edit `src/superclaude/output-styles/pragmatic.md` ..., remove lines 152-185, run `make sync-dev`"; "`grep -rn "ladder" src tests docs`". |
| 3 | V1 | MET | M/M | Each heading states its purpose ("Overlap (R-2)", "Lost (R-3)", "Rollout (R-5)"); each section is one to two sentences or bullets. |
| 3 | V2 | MET | M/M | Each heading states its purpose; each section can be summarised in one sentence (R-3: list of lost items; R-5: set the key false). |
| 3 | V3 | MET | M/M | Each heading states its purpose; Lost can be summarised as "owner communication rules and their dependants". |
| 3 | V4 | MET | M/M | Each heading states its purpose; Lost can be summarised as "Pragmatic no longer carries the ladder alone". |
| 4 | V1 | NOT MET | N/N | none found: searched all sections for a definition of "ladder", "lite", "the closing line" or the F-numbers; "The ladder has sat in Pragmatic since 2026-09-27" uses the term as known. |
| 4 | V2 | NOT MET | N/N | none found: "the ladder, the root-cause rule, the simplicity guardrails and the never-simplify list (F7)" names the parts but does not say what the ladder is; "SessionStart", "SubagentStart", "enabledPlugins" are not explained. |
| 4 | V3 | NOT MET | N/N | none found: "the ladder block", "SubagentStart entry", "DONE / NEXT table" and "sweep chat-summary exception" are used with no definition. |
| 4 | V4 | NOT MET | N/N | none found: "the ladder, root-cause and simplicity blocks (lines 152-185 ...)" locates the text but never says what the ladder is; "lite", "SubagentStart" and the F-numbers are not defined. |
| 5 | V1 | MET | M/M | "Change nothing."; "Check: read ten recent replies and count ..." |
| 5 | V2 | MET | M/M | "Set `"ponytail@ironclaude": false` ..."; "For new workspaces change `user_settings_defaults.json` so the shipped default is `false`." |
| 5 | V3 | MET | M/M | "remove the SubagentStart entry in `hooks.json:173`"; "run `uv run pytest tests/commands tests/skills -q` with the style removed". |
| 5 | V4 | MET | M/M | "remove lines 152-185, run `make sync-dev`, and ship through a pull request."; "run `uv run pytest tests/commands tests/skills -q` after the cut". |

### Risk Coverage (5 criteria)

| # | Variant | Final | Passes | Evidence |
|---|---|---|---|---|
| 1 | V1 | NOT MET | N/N | none found: searched R-4. One risk ("the closing-line clash (F11)"), impact "a cosmetic cost of a few lines per reply", no probability and no second or third risk. |
| 1 | V2 | NOT MET | N/N | none found: searched R-4 and Evidence. Main risk "code quality or code size gets worse" plus the F13 model risk, no probabilities, fewer than three rated risks. |
| 1 | V3 | NOT MET | N/N | none found: searched R-4 and Lost. "the owner's explicit communication rules stop applying" and test failures, no probability, fewer than three rated risks. |
| 1 | V4 | NOT MET | N/N | none found: searched R-4 and Lost. Two risks (opt-out or hook not running; text quoted by tests and docs), no probability or impact rating. |
| 2 | V1 | NOT MET | N/N | none found: searched R-4. The clash is accepted ("cosmetic cost") and only detected, not mitigated. |
| 2 | V2 | NOT MET | N/N | none found: searched R-4 and Rollout. The check detects worse quality but no response (such as flipping the key back) is stated. |
| 2 | V3 | NOT MET | N/M (resolved) | Re-evaluated: 'the owner's explicit communication rules stop applying' has no stated mitigation; 'Switch to a lighter output style' is the change itself, not a mitigation. |
| 2 | V4 | NOT MET | N/N | none found: searched Lost and R-4. "loses the ladder entirely" for opt-out users has no fix; "they are covered while it is on" covers subagents only while Ponytail is on. |
| 3 | V1 | NOT MET | N/N | none found: searched R-4 and Rollout for failure handling, rollback, revert or recovery. |
| 3 | V2 | NOT MET | N/N | none found: searched R-4 and Rollout for rollback or recovery. "do not delete the key" is prevention, not recovery. |
| 3 | V3 | NOT MET | N/N | none found: searched R-4 and Rollout for rollback or recovery. "or subagents still receive Pragmatic" names a failure mode and the removal step, but no way back if the change goes wrong. |
| 3 | V4 | NOT MET | N/N | none found: searched R-4 and Rollout for rollback or recovery. The failure mode is named ("loses the ladder entirely") with no recovery. |
| 4 | V1 | NOT MET | N/N | none found: searched all sections for plugin, model or installer failure; only "Ponytail was added on top of it on 2026-11-04". |
| 4 | V2 | MET | M/M | "Ponytail's cost saving is Claude-specific and reversed on OpenAI reasoning models (F13)"; "(do not delete the key, F14)" (the installer adds the key back). |
| 4 | V3 | NOT MET | N/N | none found: searched all sections for an external dependency failure. The replacement output style is a dependency that is not examined. |
| 4 | V4 | MET | M/M | "a model where Ponytail's hook does not run, loses the ladder entirely"; "If Ponytail is off (a user opt-out, F14), the session has no ladder at all." |
| 5 | V1 | MET | M/M | "Check: read ten recent replies and count how often the 'Skipped:' line adds a fact that the table did not already carry." |
| 5 | V2 | MET | M/M | "Check: run the same three small coding tasks with and without Ponytail on the models you use and compare lines of code and output tokens." |
| 5 | V3 | MET | M/M | "Check: run `uv run pytest tests/commands tests/skills -q` with the style removed and list what fails." |
| 5 | V4 | MET | M/M | "Check: `grep -rn "ladder" src tests docs` and run `uv run pytest tests/commands tests/skills -q` after the cut." |

### Invariant & Edge Case (5 criteria)

| # | Variant | Final | Passes | Evidence |
|---|---|---|---|---|
| 1 | V1 | NOT MET | N/N | none found: searched Position, Cost, Rollout for users with no Ponytail, a single subagent or many subagents. "per session start and per subagent" gives a per-unit cost with no case analysis. |
| 1 | V2 | NOT MET | M/N (resolved) | Re-evaluated: the cited 'Existing users keep true' concerns rollout population, not the collection boundaries the rubric names (no Ponytail, one subagent, many subagents); V2 states per-unit rates only. |
| 1 | V3 | NOT MET | N/N | none found: searched Cost, Lost, Rollout. "per subagent start and per main-session prompt prefix" gives per-unit costs, with no case for users or subagents that differ. |
| 1 | V4 | MET | M/M | "If Ponytail is off (a user opt-out, F14), the session has no ladder at all. Subagents get Ponytail's rules too (F3), so they are covered while it is on." |
| 2 | V1 | NOT MET | N/N | none found: searched all sections for a settings, hook, plugin or output-style interaction. The only mention is "Ponytail was added on top of it ... at lite". |
| 2 | V2 | MET | M/M | "Set `"ponytail@ironclaude": false` under `enabledPlugins` ... (do not delete the key, F14). For new workspaces change `user_settings_defaults.json`" (user settings vs shipped defaults vs installer). |
| 2 | V3 | MET | M/M | "Set `outputStyle` in `~/.claude/settings.json` ..., and remove the SubagentStart entry in `hooks.json:173`, or subagents still receive Pragmatic (F14)." |
| 2 | V4 | MET | M/M | "a model where Ponytail's hook does not run, loses the ladder entirely"; Ponytail (plugin, SubagentStart) becomes the only carrier of rules that Pragmatic (output style, hook) used to carry. |
| 3 | V1 | MET | M/M | "Lite versus full ... The measured output saving of full is 45% on code tasks, but that benchmark had no output style installed (F12)." (names an unguarded assumption). |
| 3 | V2 | MET | M/M | "Nobody has measured it on top of Pragmatic."; "(UNVERIFIED)"; "(do not delete the key, F14)". |
| 3 | V3 | MET | M/M | "or subagents still receive Pragmatic (F14)" (names the unguarded path through the hook). |
| 3 | V4 | MET | M/M | "a user or workspace that opts out of Ponytail, or a model where Ponytail's hook does not run" (a guard the option now needs). |
| 4 | V1 | NOT MET | M/N (resolved) | Re-evaluated: 'benchmark had no output style installed' is a transfer caveat, not a token-estimate-versus-real count divergence. No count caveat found. |
| 4 | V2 | MET | M/N (resolved) | Re-evaluated: V2 R-4 replaces the estimate with a measured run ('compare lines of code and output tokens') and tags the saving '(UNVERIFIED)'; that covers estimate-versus-real divergence. |
| 4 | V3 | NOT MET | N/M (resolved) | Re-evaluated: 'at least 19 files' hedges a count once, but R-5 reuses it as 'the 19 files' and the token figures carry no estimate-versus-real caveat. |
| 4 | V4 | NOT MET | N/N | none found: searched Evidence, Cost, R-4. "about 815 tokens" and "lines 152-185" carry no caveat for estimate vs actual; "Ponytail's rules are the better-measured copy (F12)" ignores the full-level, no-style conditions. |
| 5 | V1 | MET | M/M | "The risk is the closing-line clash (F11): replies end with a table and then a 'Skipped:' line." |
| 5 | V2 | MET | M/M | "The two disagree on how a reply ends (F11). Removing Ponytail removes the clash."; "Nobody has measured it on top of Pragmatic." |
| 5 | V3 | MET | M/N (resolved) | Re-evaluated: V3 names a component interaction: removing the style leaves the SubagentStart hook injecting it, and `sc-sweep-protocol` relies on a rule defined in `pragmatic.md`. |
| 5 | V4 | MET | M/M | "If Ponytail is off (a user opt-out, F14), the session has no ladder at all." (the cut makes Pragmatic depend on Ponytail). |

### Qualitative Summary

| Dimension | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| Completeness | 2 | 4 | 2 | 3 |
| Correctness | 1 | 3 | 0 | 2 |
| Structure | 5 | 5 | 5 | 4 |
| Clarity | 4 | 3 | 2 | 3 |
| Risk Coverage | 1 | 2 | 1 | 2 |
| Invariant & Edge Case | 2 | 4 | 3 | 4 |
| **Total (of 30)** | **15** | **21** | **13** | **18** |
| qual_score | 0.500 | 0.700 | 0.433 | 0.600 |

### Edge Case Floor Check

Floor: Invariant & Edge Case dimension must be at least 1 of 5. V1: 2/5 eligible; V2: 4/5 eligible; V3: 3/5 eligible; V4: 4/5 eligible.

## Position-Bias Mitigation

- Pass 1 (forward) MET totals: V1 16, V2 21, V3 14, V4 18. Pass 2 (reverse): V1 15, V2 21, V3 14, V4 19.
- Rows compared: 120. Disagreements: 10 (8.3%). Verdicts changed by re-evaluation: 10 (each disagreement ended on one pass's verdict, so one pass's verdict changed per row).
- Totals by pass (MET of 30): V1 16 against 15, V2 21 against 21, V3 14 against 14, V4 18 against 19. No variant moved by more than 1 point between passes, so position bias is small; the 10 disagreements are listed below.

| Criterion | Variant | Pass 1 | Pass 2 | Final |
|---|---|---|---|---|
| Correctness 3 | V2 | NOT MET | MET | NOT MET |
| Correctness 4 | V3 | MET | NOT MET | NOT MET |
| Invariant & Edge Case 1 | V2 | MET | NOT MET | NOT MET |
| Invariant & Edge Case 4 | V1 | MET | NOT MET | NOT MET |
| Invariant & Edge Case 4 | V2 | MET | NOT MET | MET |
| Invariant & Edge Case 4 | V3 | NOT MET | MET | NOT MET |
| Invariant & Edge Case 5 | V3 | MET | NOT MET | MET |
| Risk Coverage 2 | V3 | NOT MET | MET | NOT MET |
| Structure 3 | V2 | NOT MET | MET | MET |
| Structure 4 | V4 | NOT MET | MET | NOT MET |

## Combined Scoring

| Variant | quant (x0.50) | qual (x0.50) | Combined | Debate points won (Step 2) |
|---|---|---|---|---|
| V2 V2 turn Ponytail off | 0.874 | 0.700 | **0.787** | 16 |
| V4 V4 refactor Pragmatic (cut the duplicate ladder) | 0.843 | 0.600 | **0.721** | 6 |
| V1 V1 keep both as is | 0.874 | 0.500 | **0.687** | 8 |
| V3 V3 turn Pragmatic off | 0.917 | 0.433 | **0.675** | 8 |

Margin between first and second: 0.066 (6.6 points of 100; within 5% = no).
No tiebreaker needed.

## Selected Base: Variant 2 (Option B: turn Ponytail off, keep Pragmatic)

**Selection rationale.** V2 has the highest combined score (0.787 against 0.721 for V4, a margin of 6.6 points, outside the 5% tiebreak band), the most debate points won (16 against 8, 8 and 6), and the best correctness record of the four (3 of 5; V4 2, V1 1, V3 0). It is eligible under the edge-case floor (4 of 5). Three of the four advocates scored V2 first or second in their own bottom lines; V4's advocate scored V4 first and called V4 best only in an amended form.

**Caveats the score does not remove.** The debate did not converge (69% against 80%) because depth=quick runs one round, so the result is `partial`. The quantitative layer is crude (see its method note). All four advocates rejected assumption A-003: the vendor benchmark (-45% output tokens) was measured at the full level with no output style and does not transfer to lite plus Pragmatic, so the choice rests on structure and dependency direction, not on a measured saving.

**Strengths to preserve from V2.** Dependency direction (Pragmatic is the hub that 19 files and the sweep skill rely on; Ponytail is an optional external leaf); the one-key reversible opt-out; the closing-line clash (F11); the model-dependence warning (F13); the `UNVERIFIED` tag; the three-task measurement check.

**Strengths to incorporate from the other variants.**
1. From V3: the largest cost is Pragmatic injected whole into every subagent (`hooks.json:173`, about 8,580 tokens each), so a follow-up that stops or trims that injection beats every option that only touches Ponytail's 730 tokens.
2. From V1 and V2 (advocates): `PONYTAIL_MAP=0` removes the 530-token map without removing Ponytail; V2 wrongly credits the map to the on/off decision (X-015).
3. From V4: the ladder block (lines 152-185) is the real duplicate and could be cut later; V4's own R-3 admits this makes Pragmatic depend on Ponytail, so it is an option only if Ponytail stays.
4. From V1: the do-nothing baseline and its check (read ten replies, count how often the 'Skipped:' line adds a fact), as the control for V2's three-task test.

**Corrections the merged output must make.** V2's R-2 points at the wrong block (X-010); V2's 1,260-token figure includes the map (X-015); V2's Lost list omits the closing line and 'comment only the why' (X-016); 'repeats them' overstates 12 of 16 (X-017). facts.md F5 says 5,458 words; `wc -w` gives 5,521 (X-021); the corrected figure is used in the merged output.
