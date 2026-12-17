# Diff Analysis: Ponytail vs Pragmatic options

## Metadata

- Generated: 2026-12-08 (Step 1 diff-analysis, /sc:adversarial --depth quick)
- Variants: 4. Mapping used throughout: V1 = Option A (keep both as is), V2 = Option B (turn Ponytail off), V3 = Option C (turn Pragmatic off), V4 = Option D (keep both, cut Pragmatic's duplicate ladder). V4 refers to V2 and V3 as "option B" and "option C".
- Inputs read in full: facts.md, variant-1-original.md .. variant-4-original.md (all under /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261208-ponytail-vs-pragmatic/).
- Source checks made (read-only): `pragmatic.md` lines 152-185 read; block measures 505 words / 3,259 B (matches F7). Whole file measures 34,310 B and 5,521 words by `wc -w` (F5 says 5,458 words: 63 words off, bytes match). `hooks.json:173` runs `pragmatic-subagent.js` (matches F6/F14). `user_settings_defaults.json` holds `"PONYTAIL_DEFAULT_MODE": "lite"` (line 15) and `"ponytail@ironclaude": true` under `enabledPlugins` (lines 31-38), so V2's rollout target exists. The same file has an unrelated uncommitted change (`verbose` true to false) in this worktree. `grep -rl ladder tests` returns 23 files and `src/superclaude/core/WORKER-CONTRACT.md:194` uses "The ladder" for an unrelated retry concept. This analysis agent's own start context carried both "PRAGMATIC MODE ACTIVE" and "PONYTAIL MODE ACTIVE - level: lite" injections, which confirms F3/F6 for at least one subagent type.
- Counts per category:

| Category | Rows | High | Medium | Low |
|---|---|---|---|---|
| Structural Differences | 12 | 1 | 8 | 3 |
| Content Differences | 14 | 8 | 6 | 0 |
| Contradictions | 21 | 4 | 12 | 5 |
| Unique Contributions | 13 | 5 | 5 | 3 |
| Shared Assumptions | 12 | 4 | 8 | 0 |
| Total | 72 | 22 | 39 | 11 |

Taxonomy levels: L1 = surface wording, L2 = structural (architecture, rollout, components), L3 = state/guard/boundary (what breaks, invariants, failure behaviour).

## Structural Differences

| # | Area | V1 | V2 | V3 | V4 | Severity | Level |
|---|---|---|---|---|---|---|---|
| S-001 | Label and cross-reference style | "Option A: keep both installed as they are" | "Option B: turn Ponytail off, keep Pragmatic as it is" | "Option C: turn Pragmatic off, keep Ponytail" | "Option D: keep both, refactor Pragmatic..."; the only one that names other options ("option B", "option C") | Low | L1 |
| S-002 | Section skeleton | Position, Evidence, Cost (R-1), Overlap (R-2), Lost (R-3), Risk and check (R-4), Rollout (R-5) | Same skeleton | Same skeleton | Same skeleton | Low | L1 |
| S-003 | Evidence bullets | 4 bullets, F9, F10, F8, F4/F7 | 5 bullets, F8, F3/F6/F1/F2, F11, F13, F12 | 4 bullets, F6, F12, F7, F10 | 4 bullets, F7/F8/F6, F12, F10, F8 | Low | L1 |
| S-004 | Depth of R-2 (overlap numbers) | Gives "12 of 16" and "About 815 tokens" in R-2 | "See F7 and F8: the ladder block is 3,260 B (815 tokens)"; a pointer, not the F8 numbers | Only "the 815-token ladder block (F7) disappears"; no 12-of-16, no 2-4% | Only "the 505-word ladder block (F7)"; no token figure and no 12-of-16 in R-2 | Medium | L2 |
| S-005 | Form of R-3 (capability lost) | One word: "Nothing." | Six named items (map, levels, four skills, badge, `shortcut:` form) | Six named rule groups plus dependants (sweep exception, 19 files, test) | Conditional loss: "If Ponytail is off ... no ladder at all" | Medium | L2 |
| S-006 | Use of an UNVERIFIED tag | None | One use: "(UNVERIFIED)" on the 45% saving "only where Pragmatic's ladder does not already deliver it" | None | None | Medium | L2 |
| S-007 | Form of the R-4 check | Read ten replies and count "Skipped:" lines that add a fact; no pass threshold | Run the same three small coding tasks with and without Ponytail, compare lines of code and output tokens; no threshold, N = 3 | `uv run pytest tests/commands tests/skills -q` with the style removed; checks breakage, not output quality | `grep -rn "ladder" src tests docs` plus the same pytest run | Medium | L2 |
| S-008 | Rollout detail (R-5) | "No file is edited and nobody is affected." | Two edits: user `~/.claude/settings.json` key and shipped `user_settings_defaults.json`; says existing users keep `true` | `outputStyle` in user settings, `hooks.json:173` removal, "updates to the 19 files and their tests"; affected users not stated | One file, delete lines 152-185, `make sync-dev`, PR; "Workers need no change" | Medium | L2 |
| S-009 | Unit in which the saving is quoted | Ponytail 730 "per session start and per subagent" | 730 "per subagent start", 1,260 "per session start" | 8,580 "per subagent start and per main-session prompt prefix" | 815 "per Pragmatic injection (main session and each subagent)" | Medium | L2 |
| S-010 | Cross-option comparison | None | None | "the largest saving of the four options" | "Smaller than option C, no larger than option B" | Medium | L2 |
| S-011 | New dependency introduced | None | None (removes Ponytail) | None (removes Pragmatic) | Pragmatic (IronClaude-owned) would rely on Ponytail (external plugin, user-disableable) as the only copy of the ladder | High | L3 |
| S-012 | Replacement named for the removed piece | n/a | n/a (Pragmatic stays) | "Switch to a lighter output style"; no style named, no token cost given | n/a (nothing removed outright; 815 tokens cut) | Medium | L2 |

## Content Differences

| # | Topic | V1 approach | V2 approach | V3 approach | V4 approach | Severity | Level |
|---|---|---|---|---|---|---|---|
| C-001 | Token saving claimed | None. "Keeping everything as is costs nothing new." Ponytail called "about 8% of the style overhead" | "about 730 tokens per subagent start and about 1,260 per session start" | "about 8,580 tokens per subagent start and per main-session prompt prefix ... the largest saving" | "about 815 tokens per Pragmatic injection ... about as much as Ponytail's own 730" | High | L2 |
| C-002 | Share of overhead | Ponytail "about 8%" | Not stated (uses absolute figures) | Pragmatic "about 92% of the style tokens in every subagent" | Not stated | Medium | L1 |
| C-003 | What is lost | "Nothing" | Map, levels, `/ponytail-review`, `-audit`, `-debt`, `-gain`, badge, `shortcut:` form (F9). Does not list the closing line or "comment only the why" | Plain-English rules, DONE / NEXT table, reply templates, decision-request, evidence and delegation rules (F10) | Not the capability itself: independence. "If Ponytail is off ... the session has no ladder at all." Elsewhere: "no capability is lost" | High | L3 |
| C-004 | What depends on Pragmatic | "the other 90% of its file ... unique" (F10) | "the one file that the rest of IronClaude depends on (F10)" | Names `sc-sweep-protocol` sweep exception, `tests/commands/test_pragmatic_plain_english.py`, "at least 19 files" | "other files depend on it, so it stays"; "Pragmatic's text may also be quoted by tests and docs" | High | L3 |
| C-005 | Lite versus full question | No difference in tokens sent; lite 14 tokens longer; full's 45% saving measured without any output style | "The lite-versus-full question stops mattering" | "The lite-versus-full question stays open (F1)"; no content | "The lite-versus-full question is unchanged (F1)"; no content. No variant states the behaviour gap (full "The rules above. Default." versus lite "Name the smaller option in one line and let the user pick") or that lite's saving is UNVERIFIED | High | L2 |
| C-006 | Rollout mechanism | None | Flip `"ponytail@ironclaude"` to `false`; do not delete key; also flip the shipped default | Change `outputStyle`; remove hook entry; edit 19 files and tests | Edit `pragmatic.md`, `make sync-dev`, PR; next install | High | L2 |
| C-007 | Main risk named | Closing-line clash: table then "Skipped:" line, "a cosmetic cost of a few lines per reply" | Code quality or code size gets worse without Ponytail wording | Owner communication rules stop applying; plain-English test and sweep tests fail | A user or workspace that opts out of Ponytail, or a model where the hook does not run, loses the ladder; text quoted by tests | High | L3 |
| C-008 | Treatment of the reply-ending clash (F11) | Accepted as cosmetic | Reason to remove Ponytail ("Removing Ponytail removes the clash") | Not mentioned | Not mentioned (clash persists and is not addressed) | Medium | L3 |
| C-009 | Use of the Ponytail benchmark (F12) | Notes "that benchmark had no output style installed" | Notes no output style and that "Nobody has measured it on top of Pragmatic" | Cites -45% / -26% as evidence for keeping Ponytail, no caveat | "better-measured copy (F12)", no caveat | High | L3 |
| C-010 | Use of the OpenAI-model cost reversal (F13) | Omitted | Used: saving "may be negative for part of the workload" | Omitted | Omitted | Medium | L3 |
| C-011 | Meaning of the overlap | "say the same thing in different words, which reinforces the rule" | "The model gets the same instruction twice" (redundant) | Ladder block "disappears together with its duplicate meaning in Ponytail" | Ladder block is "a duplicate in meaning" to be cut | Medium | L2 |
| C-012 | Which file is the single source for engineering rules | Both | Pragmatic | Ponytail (Pragmatic gone) | Ponytail ("let Ponytail be the single source for how to size a code change") | High | L2 |
| C-013 | Who is affected by the rollout | Nobody | New workspaces only; "Existing users keep `true` until they edit their file" | Everyone with Pragmatic, plus every dependent file | Everyone at next install | Medium | L2 |
| C-014 | Gross versus net saving | Zero | Gross 730 / 1,260, offset by lost map and skills | Gross 8,580; replacement style cost not netted | Gross 815; no net view of what the cut ladder carried beyond Ponytail | Medium | L2 |

## Contradictions

| # | Point of conflict | positions | Impact | Level |
|---|---|---|---|---|
| X-001 | Size of the saving from removing "either side" | V1 Position: "The saving from removing either side is small and the risk of removing it is real." V1 itself gives Pragmatic at "8,580" tokens. V3: "Saves about 8,580 tokens ... the largest saving of the four options." Facts F5/F6: Pragmatic is about 92% of subagent style tokens. Removing Pragmatic is not a small saving. | High | L2 |
| X-002 | Ponytail's share and per-session cost | V1: "The overlap costs about 730 tokens of Ponytail rules per session start and per subagent ... Ponytail is about 8% of the style overhead (F1, F6)." V2: "about 1,260 off each session start (rules plus the 530-token map, F1, F2)." F2: map is appended at SessionStart. 730 / 9,310 = 7.8% holds for subagents only. At session start Ponytail is 1,260 against 8,580, about 12.8%. V1 also calls the whole 730 "the overlap", but F8 says only 12 of 16 rule lines overlap. | Medium | L1 |
| X-003 | Why lite was chosen | V1: "Lite was chosen to avoid a heavy second layer (F4, F7)." F1: "Lite is 55 B (about 14 tokens) LONGER than full" and both inject the same text. F4 records only the date and commit (2026-11-04, 9b9497e64), no rationale. Lite is not a lighter layer in tokens, and the stated intent is not in facts.md. | Medium | L2 |
| X-004 | Do the two styles reinforce or collide | V1 Evidence: "which reinforces the rule instead of fighting it." V1 R-4: "replies end with a table and then a 'Skipped:' line." V2: "The two disagree on how a reply ends (F11)." F11: "In this session the result is both, one after the other." Reinforcement of the ladder is asserted without evidence, and the collision on endings is real. | Medium | L3 |
| X-005 | The 45% benchmark applied to the installed configuration | V2: "Gives up the measured 45% output-token saving on code tasks." V3: "Ponytail's rules have a published benchmark: output tokens -45%, cost -26% on code tasks (F12)." V4: "Ponytail's rules are the better-measured copy (F12)." F12: measured at default `full`, vendor data, "Lite was not measured. No run combined it with an output style such as Pragmatic." F4: IronClaude runs `lite`. facts.md says the lite saving is UNVERIFIED. Only V1 states the caveat correctly ("measured output saving of full"). | High | L3 |
| X-006 | V4 cost against option B | V4: "Smaller than option C, no larger than option B." V4 also: "about 815 tokens ... about as much as Ponytail's own 730." V2: 730 per subagent, 1,260 per session start. Per subagent V4 saves 85 tokens (about 12%) MORE than B; per session start V4 saves 445 tokens LESS than B. The claim is false for subagents and true only for the main session. | High | L2 |
| X-007 | Is anything lost in V4 | V4 Cost: "no capability is lost." V4 R-3: "Pragmatic would no longer carry the engineering rules on its own. If Ponytail is off (a user opt-out, F14), the session has no ladder at all." V4's Cost and Lost sections disagree. | High | L3 |
| X-008 | Is the safety content fully duplicated | V4 Evidence: "The never-simplify rule and the edge-case rules are in both, so nothing safety-related is lost when one copy goes (F8, Ponytail's 'never cut' line)." F8: only 12 of 16 Ponytail lines have a Pragmatic counterpart. `pragmatic.md` lines 152-185 read directly: line 156 ("does not override explicit requirements, authorize partial work"), line 168 ("If two rungs fully satisfy the requirement, take the higher one") and line 178 ("Optimize for the developer who must understand it during an incident") have no confirmed Ponytail counterpart, and V4 maps no line of the block to a Ponytail line. Ponytail's never-cut list also carries "the calibration real hardware needs", which Pragmatic's list (line 185) lacks. | Medium | L3 |
| X-009 | Whole block treated as the duplicate | V1: "About 815 tokens of the ladder block repeat in meaning (F7)." V2: "the ladder block is 3,260 B (815 tokens) and is the duplicate." V4: "the 505-word ladder block." F7 defines the 815 tokens as ladder plus root-cause fixes plus simplicity guardrails plus never-simplify rules (lines 152-185, confirmed: 7 rungs, one root-cause paragraph, 6 guardrail bullets, one never-simplify bullet). F8 gives 12 of 16 as the matched share, so the duplicated part of the 815 tokens is below 815 and unmeasured. | Medium | L2 |
| X-010 | V2's duplicate is the wrong block | V2 Position: "Turn Ponytail off." V2 R-2: "the ladder block is 3,260 B (815 tokens) and is the duplicate." Turning Ponytail off removes Ponytail's 730 tokens, not the 815-token Pragmatic block, which stays. R-2 describes V4's cut, not V2's. | Medium | L2 |
| X-011 | Ponytail word count | V3: "Ponytail is 2,916 B" and "Ponytail covers the engineering rules in 490 words." F1: lite is 2,916 B / 505 words; full is 2,861 B / 493 words. 490 matches full, 2,916 B matches lite. | Low | L1 |
| X-012 | Absence-of-measurement claim | V3: "Pragmatic has no measurement of what its 8,580 tokens buy." facts.md neither supports nor contradicts this; it is asserted without a source and drives the V3 recommendation. | Medium | L3 |
| X-013 | V3 saving is gross, not net | V3 Position: "Switch to a lighter output style and keep Ponytail." V3 Cost: "Saves about 8,580 tokens ... the largest saving." No lighter style is named and its tokens are not subtracted; the "main-session prompt prefix" saving also has no caching data in facts.md. | Medium | L2 |
| X-014 | Whose change is V3's rollout | V3 R-5: "Set `outputStyle` in `~/.claude/settings.json` to another style, and remove the SubagentStart entry in `hooks.json:173` ... Both are IronClaude source changes, plus updates to the 19 files." The first is a user-settings key (F14), the second is source. F10 says "at least 19 files ... name the style"; naming is not proof of needing an edit. | Medium | L2 |
| X-015 | V2's 1,260 is not all tied to the on/off decision | V2 Cost: "about 1,260 off each session start (rules plus the 530-token map)." F2: "`PONYTAIL_MAP=0` switches it off." The 530-token map can be dropped without disabling Ponytail, so only 730 of the 1,260 depends on V2's decision. V2 does not mention the switch. | Medium | L2 |
| X-016 | V2 uses the clash but omits the closing line as lost | V2 Evidence: "Removing Ponytail removes the clash" (F11). V2 R-3 lists map, levels, four skills, badge, `shortcut:` form. F9 also lists "comment only the why" and "a required closing line". The closing line (the F11 item) is removed by V2 but not in its Lost list. | Medium | L3 |
| X-017 | "Repeats them" versus 12 of 16 | V2 Position: "Ponytail repeats them." V2 Evidence: "12 of 16 rule lines have a counterpart (F8)." Four Ponytail lines have no counterpart, so "repeats" overstates. | Low | L1 |
| X-018 | V4's claim about plugin upkeep | V4 Evidence: "the plugin is pinned and maintained upstream." facts.md says nothing about a pin or upstream maintenance (F4 covers only IronClaude's default level). `user_settings_defaults.json` lists a marketplace repo entry, but no pin was verified here. | Low | L3 |
| X-019 | V4's grep check cannot isolate the risk | V4 R-4: "`grep -rn "ladder" src tests docs`." Verified: `grep -rl ladder tests` hits 23 test files and `WORKER-CONTRACT.md:194` ("The ladder. A lineage is ...") uses the word for an unrelated retry concept. The check is noisy, and the file named in F10 (`test_pragmatic_plain_english.py`) is not shown to contain the word. | Medium | L3 |
| X-020 | V2's reading of F13 | V2: "Ponytail's cost saving is Claude-specific and reversed on OpenAI reasoning models ... IronClaude's defaults list GPT-class models, so the saving may be negative." F13 measured gpt-5.4-mini and gpt-5.5; the defaults list `gpt-6-sol` and others. Extrapolation across model versions, with no check that Ponytail runs on those models. Hedged ("may"), so the claim is weak, not false. | Low | L3 |
| X-021 | facts.md against disk | facts F5: "5,458 words". `wc -w` on the file gives 5,521. V3's "another 4,900" words of process rules is derived from 5,458 minus 505; with 5,521 it is about 5,016. Bytes (34,310) and the block (505 words, 3,259 B) match. | Low | L1 |

## Unique Contributions

| # | Variant | Contribution | Value | Level |
|---|---|---|---|---|
| U-001 | V1 | The do-nothing baseline with a concrete cheap check (read ten recent replies, count how often "Skipped:" adds a fact the table lacked). A control the other three can be compared against. | Medium | L2 |
| U-002 | V1 | Timeline: the ladder sat in Pragmatic from 2026-09-27 and Ponytail was layered on 2026-11-04 (F4, F7). Gives order of adoption, though the "mildest level" reading is unsupported (X-003). | Low | L1 |
| U-003 | V2 | Only variant to raise model dependence: saving is Claude-specific and reversed on OpenAI reasoning models (F13). | High | L3 |
| U-004 | V2 | Only variant to separate session-start cost (1,260 with map) from subagent cost (730). Exposes that the map is a separate cost lever (see X-015). | Medium | L2 |
| U-005 | V2 | Rollout names the key and the trap: "do not delete the key" (F14), shipped default versus existing users. Verified: the key exists at `user_settings_defaults.json:38`. | Medium | L2 |
| U-006 | V2 | Only variant to mark a claim UNVERIFIED and to state that "Nobody has measured it on top of Pragmatic." | High | L3 |
| U-007 | V3 | Only variant to state that removing the style alone is not enough: the SubagentStart hook at `hooks.json:173` would still inject it (F14). Verified at that line. | High | L3 |
| U-008 | V3 | Names concrete dependants and an executable breakage check: `sc-sweep-protocol` sweep exception, `test_pragmatic_plain_english.py`, `uv run pytest tests/commands tests/skills -q`. | High | L3 |
| U-009 | V3 | Suggests moving process text (delegation, artifacts, review grading) into the skills that use it instead of a global style. Unverified and unscoped. | Low | L2 |
| U-010 | V4 | Only hybrid that cuts tokens without removing a user-facing capability class, and notes subagents are covered while Ponytail is on (F3). | Medium | L2 |
| U-011 | V4 | Implementation path that follows the repo rule of editing the source and syncing (`make sync-dev`, PR) and states "Workers need no change." | Medium | L2 |
| U-012 | V4 | Names the residual failure mode of coupling: Ponytail opt-out, hook not running, or a model not covered leaves no ladder. This is the invariant the option puts at risk. | High | L3 |
| U-013 | V4 | Puts the saving on a common axis with the other options (even though the comparison to B is wrong, X-006). | Low | L1 |

## Shared Assumptions

| # | Assumption | Source agreement | Impact | Status | Level |
|---|---|---|---|---|---|
| A-001 | Token count is the right cost metric. No variant considers answer quality, latency, prompt caching of the system-prompt output style, or the cost of an instruction that is present but ignored. | All four use tokens as the only cost. | High | UNSTATED | L2 |
| A-002 | bytes / 4 approximates tokens closely enough for ranking (facts.md header: "rough estimate (no tokenizer installed)"). Variants print "about 8,580 tokens" without the caveat. Markdown tables and code-like text can tokenise differently from prose. | All four quote token figures with no caveat. | Medium | UNSTATED | L1 |
| A-003 | The Ponytail benchmark (Opus 5.5, headless code tasks, `full`, no output style, vendor data) transfers to IronClaude's lite setting and its coordination, reading and prose workload. | V2 partly doubts it; V1 notes the missing style; V3 and V4 rely on it. facts.md: lite unmeasured, no combined run, workload is "mostly coordination, reading and prose". | High | CONTRADICTED | L3 |
| A-004 | Every subagent receives both injections at start (Pragmatic via `pragmatic-subagent.js`, Ponytail via SubagentStart). | All four. Supported by F3, F6, `hooks.json:173`, and by this agent's own start context. | Medium | STATED | L2 |
| A-005 | Overlap in meaning equals functional redundancy: Pragmatic's 7-rung "Stop at the first rung" ladder acts the same as Ponytail's 6-step ladder. At lite, Ponytail says "Build what was asked. Name the smaller option in one line and let the user pick", which is softer than Pragmatic's rule. F8 counts lines, not behaviour. | V1, V2, V4 depend on it; V3 uses it for the ladder block. | High | UNSTATED | L3 |
| A-006 | Ponytail is enabled and working for every user, model and client the options reach (opt-out, hook runs, CLI covered). F3 notes the per-prompt hook does not inject for Claude Code. | V1, V2, V3 silent; V4 names only opt-out. | Medium | UNSTATED | L3 |
| A-007 | The two styles are meant to coexist, and it does not matter which closing rule wins (table with recommended action versus "what you skipped" line). | V1 says "cosmetic"; V2 wants it gone; V3 and V4 silent. | Medium | UNSTATED | L3 |
| A-008 | Lines 152-185 are the right unit of "the duplicate". No variant maps block lines to Ponytail lines. | V1, V2, V3, V4 all take F7's block as the duplicate. | Medium | UNSTATED | L2 |
| A-009 | "Names the style" (F10, 19 files) means "depends on its content". Naming a file is not proof an edit is needed, and the ladder block specifically is not shown to be referenced. | V2, V3, V4. | Medium | UNSTATED | L3 |
| A-010 | The saving is model-independent (Claude models only in use). F13 shows a cost rise on OpenAI reasoning models and IronClaude lists GPT-class models. | V1, V3, V4 assume it; V2 does not. | High | CONTRADICTED | L3 |
| A-011 | Duplicate instructions do not change adherence: V1 treats repetition as helpful, V2 as waste, none test it. | All four, with opposite readings. | Medium | UNSTATED | L3 |
| A-012 | The upstream Ponytail text stays stable, so a single copy of the ladder in Ponytail (V4) or the lite-mode wording (V1, V3) does not drift. | V4 "pinned and maintained upstream"; others silent. | Medium | UNSTATED | L2 |

### Promoted [SHARED-ASSUMPTION] points (UNSTATED or CONTRADICTED only)

- [SHARED-ASSUMPTION] A-001: token count is treated as the only cost; no quality, latency or caching view. (UNSTATED, High)
- [SHARED-ASSUMPTION] A-002: bytes / 4 is shown as tokens without the facts.md caveat. (UNSTATED, Medium)
- [SHARED-ASSUMPTION] A-003: the full-level, no-style Opus benchmark is taken to transfer to lite plus Pragmatic. (CONTRADICTED by F12 and F4, High)
- [SHARED-ASSUMPTION] A-005: Pragmatic's ladder and Ponytail's ladder are taken as behaviourally equal. (UNSTATED, High)
- [SHARED-ASSUMPTION] A-006: Ponytail is assumed on and working everywhere. (UNSTATED, Medium)
- [SHARED-ASSUMPTION] A-007: the closing-rule clash is assumed not to matter. (UNSTATED, Medium)
- [SHARED-ASSUMPTION] A-008: lines 152-185 as a whole are taken to be the duplicate. (UNSTATED, Medium)
- [SHARED-ASSUMPTION] A-009: "names the style" is taken to mean "depends on it". (UNSTATED, Medium)
- [SHARED-ASSUMPTION] A-010: the saving is assumed model-independent. (CONTRADICTED by F13 for V1, V3, V4, High)
- [SHARED-ASSUMPTION] A-011: duplicate rules are assumed neutral, or helpful, or harmful for adherence, with no test. (UNSTATED, Medium)
- [SHARED-ASSUMPTION] A-012: Ponytail's upstream text is assumed stable. (UNSTATED, Medium)

## Summary

- Totals: 12 structural, 14 content, 21 contradictions, 13 unique contributions, 12 shared assumptions (72 rows). 22 High, 39 Medium, 11 Low. 11 of the 12 shared assumptions are UNSTATED (9) or CONTRADICTED (2), and are promoted above; only A-004 (both injections reach subagents) is stated and verified.
- All four variants are consistent with each other on the headline facts (F6 8% / 92% for subagents, F7 815 tokens, F8 12 of 16). The conflicts sit in four places: the benchmark, the V4 comparison to B, "lost" claims, and what the 815-token block really duplicates.
- Highest-severity items:
  1. X-005 and A-003: V2, V3 and V4 lean on the -45% / -26% benchmark, which F12 measured at `full` with no output style, while IronClaude runs `lite` (unmeasured). Only V1 states the caveat correctly.
  2. X-006 / X-007: V4's "no larger than option B" is false per subagent (815 against 730) and its "no capability is lost" contradicts its own R-3 (no ladder if Ponytail is off).
  3. X-001: V1's "saving from removing either side is small" contradicts the 8,580-token Pragmatic figure that V1 and V3 both give.
  4. X-009 / A-005 / A-008: every variant treats the whole 815-token block (ladder, root-cause, guardrails, never-simplify) as a duplicate, while F8 matches only 12 of 16 lines and lite Ponytail is softer than Pragmatic's ladder. The size of the real duplicate is unmeasured.
  5. C-005: none of the four answers the lite-versus-full question beyond "tokens equal"; lite's saving is UNVERIFIED and the one-row behaviour difference is not discussed.
  6. S-011 / U-012: only V4 adds a coupling (Pragmatic relies on an external, user-disableable plugin for the ladder); its own risk row names the failure.
- facts.md discrepancy to fix before synthesis: F5 says 5,458 words, disk gives 5,521 (X-021, Low). No other fact-sheet figure was contradicted by the files checked.
- Not supported by facts.md and to be treated as unverified in the debate: V1 "Lite was chosen to avoid a heavy second layer", V3 "Pragmatic has no measurement", V4 "pinned and maintained upstream", V3 "updates to the 19 files".
