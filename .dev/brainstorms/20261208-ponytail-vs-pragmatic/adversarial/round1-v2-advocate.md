# Round 1: Advocate for Variant 2 (Option B: turn Ponytail off, keep Pragmatic)

Persona: architect. Depth: quick. Round 1 only.

## Position summary

Pragmatic is the hub that IronClaude depends on (F10); Ponytail is an optional external leaf that nothing in `src/` needs. Turning the leaf off is the one option that cuts tokens (730 per subagent, F1/F6), removes the F11 clash and adds no new coupling, and it is a reversible one-key change that the installer tests already treat as a supported choice. The saving is small, so the case rests on dependency direction and reversibility, not on the token number.

## Steelman of each opposing variant

**V1 (keep both).** Strongest form: nobody has measured harm from the overlap, Ponytail is only about 8% of subagent style tokens (F6), it carries things Pragmatic lacks (map, review/audit skills, closing "skipped" line, F9), and the repeated ladder may even help adherence (A-011 is untested both ways). When cost is small and evidence is thin, the do-nothing baseline has zero rollout risk. V1 is also the only variant that states the F12 caveat cleanly ("measured output saving of full ... no output style installed"). What it gets right: the saving from dropping Ponytail really is small, and V1's R-4 check is the cheapest in the set.

Critique: V1 contradicts itself on magnitude (X-001): "removing either side is small" sits next to its own 8,580-token Pragmatic figure. "Reinforces the rule" has no evidence, while the F11 clash is real and V1 itself describes it ("a table and then a 'Skipped:' line"). "Lite was chosen to avoid a heavy second layer" is not in facts.md (X-003), and F1 shows lite is the same text, 14 tokens longer, so lite is not lighter. "Lost: Nothing" is true of any no-op and does not answer R-3 for a decision where Ponytail's marginal value is unmeasured. The cost is not zero: 730 tokens repeat in every subagent of a coordination-heavy fan-out (F3, F6).

**V3 (turn Pragmatic off).** Strongest form: Pragmatic is about 92% of the style tokens in every subagent (F6) and is a 34 KB mixed file (communication, delegation, artifacts, review grading) that could be split into the skills that use each part. Ponytail has a published benchmark (-45% output tokens, -26% cost, F12) and Pragmatic has none. V3 is the only variant that sees the SubagentStart hook trap (`hooks.json:173`, U-007) and the only one that names concrete dependants and an executable breakage check (U-008). What it gets right: it has by far the largest saving (S-010), and an architect should dislike a god-file.

Critique: the saving is gross, not net (X-013): no replacement style is named (S-012), and "no measurement" of Pragmatic (X-012) is unsourced and equally true of Ponytail on top of Pragmatic. The benchmark it leans on is `full`, no output style, Opus, code tasks (F12), while IronClaude runs lite on mostly coordination and prose. What V3 removes is not a preference but policy. I read `pragmatic.md:22-25`: the sweep chat-summary exception is defined there, `sc-sweep-protocol` depends on it, and tests pin the plain-English rules. V3's own R-3 and R-4 list those breakages. The blast radius is 19+ files and a hook, against one settings key for V2. It also makes Ponytail the only holder of engineering rules, and Ponytail is the external, user-disableable copy.

**V4 (cut Pragmatic's ladder block).** Strongest form: remove the duplicate at its source, keep Ponytail's extras (map, skills, closing line), follow the repo rule (edit `src/`, `make sync-dev`, PR), and save about 815 tokens in every Pragmatic injection with no change for workers. V4 is the only variant to name the residual failure mode of its own design (U-012). A new point in V4's favour that I verified: the plugin really is pinned (`user_settings_defaults.json:63-68`, "Ponytail v5.3.3, pinned by IronClaude", and `tests/cli/test_install_user_setup.py:111` pins a SHA), so X-018 is largely rebutted for "pinned". Drift risk is lower than the diff analysis assumed.

Critique: V4 inverts the dependency direction (S-011). The IronClaude-owned hub would rely on an external plugin for the ladder, and opt-out of that plugin is a first-class, tested path (`test_settings_defaults_keep_user_ponytail_choices`, lines 239-253; old opt-out carry at line 256). V4's own R-3 admits "no ladder at all" when Ponytail is off, contradicting its Cost line "no capability is lost" (X-007). Its "no larger than option B" is false per subagent (815 vs 730, X-006). It also downgrades rule strength: after the cut the only ladder is Ponytail lite, "Build what was asked. Name the smaller option in one line and let the user pick" (F1 table row), which is softer than `pragmatic.md:158-168` ("Stop at the first rung ... If two rungs fully satisfy the requirement, take the higher one"). V4 leaves the F11 clash untouched. And `pragmatic.md:152-185` is not a pure duplicate (X-008, X-009: the matched share is 12 of 16 lines, the rest unmeasured).

## Strengths claimed

1. **Dependency direction is right.** Pragmatic has 19+ dependants including the sweep exception at `pragmatic.md:23` and `test_pragmatic_plain_english.py` (F10). Ponytail has none that need it: `src/superclaude/skills/sc-implement-protocol/refs/qa.md:91` says "The protocol never invokes the `ponytail-review` plugin, so its absence changes nothing", and `tests/skills/test_implement_severity_static.py:149` pins that sentence. The other `src/` hits are installer config and `# ponytail:` plain comments in two shell scripts. Removing the leaf cannot break a consumer.
2. **Smallest blast radius with a real saving.** V2 is the only option that cuts tokens by flipping one key (`"ponytail@ironclaude": false`, F14) with no edit to a 34 KB shared file. It saves about 730 tokens per subagent and about 1,260 per session start (F1, F2, with the map caveat conceded below).
3. **Opt-out is a supported, tested path.** `test_settings_defaults_keep_user_ponytail_choices` (lines 239-253) asserts a user's `false` survives an install, and a test at line 256 carries an old opt-out forward. V2 uses a path the installer already guarantees.
4. **Reversible.** A reverse flip restores everything. V3 and V4 edit shared source and need a revert PR across tests.
5. **Removes the F11 clash and the double ladder with no new rule.** Pragmatic keeps the ladder at full strength (`pragmatic.md:152-185`), including the shortcut-ceiling rule at line 181 ("document the ceiling and the concrete condition that would justify replacing it"), which is the substance of Ponytail's `shortcut:` form. So V2's real loss in R-3 is smaller than listed: the exact format, the map, the levels and four skills.
6. **Honest about evidence.** V2 is the only variant that marks a claim UNVERIFIED (U-006) and says nobody has measured Ponytail on top of Pragmatic. It is also the only one that raises model dependence (F13, U-003).
7. **Single owner of engineering rules.** Pragmatic is in the IronClaude repo, tested and versioned with it. At lite Ponytail is the softer copy of the same ladder, so Pragmatic loses nothing by being the sole source.
8. **Makes the lite-versus-full question moot** (F1: same text, lite 14 tokens longer, and neither level's saving is measured with Pragmatic installed). A question no one can answer is removed rather than argued.

## Weaknesses identified in other variants

1. V1 X-001: "saving from removing either side is small" contradicts its own 8,580 figure (diff-analysis X-001).
2. V1 X-003: "Lite was chosen to avoid a heavy second layer" is unsupported; lite is 55 B longer than full (F1) and F4 records no rationale.
3. V1 X-004: "reinforces the rule instead of fighting it" has no evidence; F11 is a documented collision.
4. V1 ignores F13 and counts a zero-cost baseline while 730 tokens repeat in every subagent (F3, F6).
5. V3 X-013 and S-012: gross 8,580 saving, no replacement style, no net figure. V3's saving is the largest only if the owner accepts losing the plain-English rule set, the sweep exception and their tests (V3's own R-3).
6. V3 X-012: "Pragmatic has no measurement" is unsourced; the same is true of Ponytail at lite on top of Pragmatic. V3 also quotes F12 without the `full`/no-style caveat (X-005, C-009).
7. V3 X-014: R-5 mixes a user key with source edits to hooks and 19 files; "naming is not proof of edit" (A-009), yet the sweep exception and the plain-English test are real dependants, so the work is both large and risky.
8. V4 S-011/U-012: new coupling from IronClaude-owned Pragmatic to an external, user-disableable plugin.
9. V4 X-006: "no larger than option B" is wrong per subagent (815 > 730); correct only for the main session (V2 1,260 > 815).
10. V4 X-007: Cost ("no capability is lost") contradicts R-3 ("no ladder at all" when Ponytail is off).
11. V4 X-008/A-005: softens the rule from Pragmatic's stricter wording to Ponytail lite's "let the user pick".
12. V4 X-019: its grep check is noisy (23 test files contain "ladder"; `WORKER-CONTRACT.md:194` uses it for an unrelated retry concept), so it cannot isolate the risk.

## Concessions (own weaknesses)

1. **Small saving.** 730 tokens per subagent is about 8% of the style overhead (F6). V2 does not make the system cheap; V3 would. I claim V2 on risk and structure, not on size.
2. **R-2 points at the wrong block (X-010).** "The ladder block is 3,260 B (815 tokens) and is the duplicate" describes V4's cut. Under V2 that block stays. The V2-relevant overlap is F8: 12 of 16 Ponytail lines, with an unmeasured unique remainder.
3. **The 1,260 figure is partly separable (X-015).** `PONYTAIL_MAP=0` (F2) drops the 530-token map without disabling Ponytail. Only 730 tokens depend on V2's decision. That also exposes an option nobody proposed: keep Ponytail and switch the map off (saves 530 at session start only). It is not in the debate and I do not score it, but I admit V2's number is inflated.
4. **R-3 omits the closing line and "comment only the why" (X-016), and "repeats" overstates (X-017).** The four unmatched Ponytail lines are real loss.
5. **"Gives up the measured 45%" is loose (X-005).** The 45% was measured at `full`, no style, Opus, code tasks (F12). V2 hedged with UNVERIFIED but the phrasing should say "the vendor-measured saving of full".
6. **Shipped-default rollout is incomplete.** I read `tests/cli/test_install_user_setup.py:119,130,191,197`: they assert `ponytail@ironclaude` is `true` and `PONYTAIL_DEFAULT_MODE` is `lite`. Flipping `user_settings_defaults.json` needs those tests edited, which V2 does not say. A pure user-level opt-out needs no source edit, and the key stays in the pinned catalog.
7. **The R-4 check is weak.** Three tasks, no pass threshold, noisy. It is cheap because the change is reversible, but it is not evidence.
8. **The F11 clash is an aesthetic cost until shown otherwise.** I have no data that it costs the owner anything beyond a few lines.
9. **V2 loses a possible upside** (the code-size saving, the review/audit skills) that is unmeasured in this setting either way.

## Response to contradictions that touch Variant 2

| X | Verdict | Response |
|---|---|---|
| X-002 | Rebut for V2, accept for V1 | V2 splits session (1,260) from subagent (730), which is the corrected view. V1's single "8%" holds for subagents only. Residual: the 1,260 includes the map (see X-015). |
| X-005 | Accept in part | V2's Evidence bullet is correct (no style, nobody measured the combination). Its Cost wording "measured 45%" should say full-level, vendor data. Fix the wording; the position does not change. |
| X-009 | Rebut | V2's decision does not rely on the size of the duplicate: Pragmatic keeps every line. V4's does. |
| X-010 | Accept | R-2 cites the wrong block, as conceded above. |
| X-012 | Rebut | V2 is the only variant that says the missing measurement cuts both ways. |
| X-013 | Rebut | V2 states gross and says it is offset by the lost map and skills (C-014). |
| X-015 | Accept | Only 730 tokens depend on the decision; map-off is a cheaper separate lever. |
| X-016 | Accept | The closing line is removed by V2 and should be in R-3. |
| X-017 | Accept | "Repeats" should read "repeats 12 of 16 lines". |
| X-020 | Qualify | F13 measured gpt-5.4-mini and gpt-5.5, and defaults list `gpt-6-sol`; I hedged with "may". Treat it as a reason to check, not a reason to decide. |

## Shared assumption responses

| id | ACCEPT/REJECT/QUALIFY | reason |
|---|---|---|
| A-001 | QUALIFY | Tokens are the only metric used; quality, latency and prompt caching of a stable output style are unexamined, so real billed savings are likely smaller than 730 tokens times calls. |
| A-002 | ACCEPT | bytes / 4 is rough, but the ranking (730 vs 8,580 vs 815) is far outside the error band. |
| A-003 | REJECT | F12 is vendor data at `full`, no output style, Opus, code tasks; lite and the Pragmatic combination are unmeasured. |
| A-005 | QUALIFY | Overlap in meaning is not equal behaviour; Pragmatic's ladder (`pragmatic.md:158-168`) is stricter than Ponytail lite's "let the user pick", so for V2 the ladder survives at full strength, but the four unmatched lines do not. |
| A-006 | QUALIFY | Ponytail on-ness is not guaranteed (opt-out is tested, per-prompt hook does not inject for Claude Code, F3); Pragmatic is injected by IronClaude's own hook, so it is the dependable layer. |
| A-007 | REJECT | The closing rules do collide (F11: table and recommended action, then a "skipped" line, every reply); it is small but not ignorable. |
| A-008 | QUALIFY | Lines 152-185 mix duplicate and unique rules (156, 178, 181); the real duplicate is below 815 tokens and unmeasured. |
| A-009 | QUALIFY | Naming equals dependence for the sweep exception (`pragmatic.md:23`, `sc-sweep-protocol`) and the plain-English test, not for all 19 files; for Ponytail no `src/` primitive depends on it (`qa.md:91`). |
| A-010 | REJECT | F13 shows reversal on OpenAI reasoning models and the defaults list GPT-class models. |
| A-011 | QUALIFY | Untested both ways; there is no evidence that a duplicate helps, and it is pure cost on every subagent. |
| A-012 | QUALIFY | The plugin is pinned at v5.3.3 with a SHA (`user_settings_defaults.json:63-68`, test line 111), so text drift is low; the pin does not stop a user opting out, which is V4's real risk. |

## Point judgments

| point | winner | confidence | evidence |
|---|---|---|---|
| S-001 | none/unresolved | 60 | Label style is cosmetic. |
| S-002 | none/unresolved | 90 | Identical R-1..R-5 skeleton in all four. |
| S-003 | V2 | 60 | Five bullets including counter-evidence (F11, F12, F13). |
| S-004 | V1 | 65 | V1 puts both "12 of 16" and 815 tokens into R-2; V2 only points to F7/F8. |
| S-005 | V3 | 58 | V3 names the lost rule groups and the dependants; V2 omits the closing line. |
| S-006 | V2 | 85 | Only variant to mark a claim UNVERIFIED, as facts.md requires. |
| S-007 | V3 | 60 | A runnable pytest command; V2's N=3 has no threshold, V4's grep is noisy (X-019). |
| S-008 | V2 | 55 | Names the key, the do-not-delete trap and who is affected, but misses the test edits (conceded); V4 is concrete on process. |
| S-009 | V2 | 68 | Only variant separating per-subagent from per-session cost (map caveat applies). |
| S-010 | V3 | 65 | V3's "largest saving" is right (8,580 vs 730/815); V4's comparison to B is false (X-006). |
| S-011 | V2 | 68 | V2 removes an optional leaf; V4 adds a hub-to-plugin dependency; V1 and V3 add none. |
| S-012 | V2 | 60 | Needs no replacement; V3 leaves the replacement unnamed and uncosted. |
| C-001 | V2 | 55 | 730/1,260 are the most granular, with the X-015 inflation; V3's 8,580 is gross. |
| C-002 | none/unresolved | 55 | V1's 8% holds for subagents only (X-002); V3's 92% is the complement. |
| C-003 | V3 | 55 | V3 ties the loss to files and tests; V2's list is accurate but incomplete (X-016). |
| C-004 | V3 | 75 | Verified `pragmatic.md:23` and the sweep skill; this also supports V2's keep-Pragmatic claim. |
| C-005 | V1 | 58 | V1 gives 14 tokens longer plus the no-style benchmark caveat; V2 only says "stops mattering". |
| C-006 | V2 | 55 | One key, trap named; V3 and V4 need source edits. |
| C-007 | V3 | 58 | Concrete and checkable breakage; V2's quality risk is real but unmeasured. |
| C-008 | V2 | 60 | Only V2 treats the F11 clash as a decision input; V1's "cosmetic" is unproven. |
| C-009 | V1 | 60 | V1 states the F12 caveat correctly; V2's Evidence bullet is also right but its Cost wording is loose. |
| C-010 | V2 | 65 | Only variant to use F13, hedged. |
| C-011 | none/unresolved | 55 | "Reinforcing" or "wasteful" is untested (A-011). |
| C-012 | V2 | 68 | The repo-owned, tested file should own the engineering rules, not an external plugin. |
| C-013 | V2 | 58 | States who gets the change and who keeps `true`. |
| C-014 | V2 | 55 | Notes the gross figure is offset by lost map and skills. |
| X-001 | V3 | 80 | V1's "small" collides with the 8,580 figure; V3 is right on size. |
| X-002 | V2 | 65 | V2's session/subagent split matches the 730/1,260 vs 8,580 arithmetic. |
| X-003 | V2 | 65 | Same text, lite longer (F1); no rationale in F4. |
| X-004 | V2 | 65 | F11 documents the collision; "reinforces" is unevidenced. |
| X-005 | V1 | 62 | V1 states the F12 caveat correctly; V2 partly. |
| X-006 | V2 | 72 | V2's 730 per subagent beats V4's "no larger than B" claim by 85 tokens. |
| X-007 | V2 | 75 | V4's Cost and R-3 disagree; V2's are consistent. |
| X-008 | V2 | 62 | Under V2 no Pragmatic line is lost; the diff analysis overstates since Ponytail's "Take the first option that fully works" matches line 168 in spirit. |
| X-009 | V2 | 58 | V2's decision does not depend on the unmeasured duplicate share. |
| X-010 | V1 | 55 | Diff-analysis point stands against V2; V1's R-2 matches its option. |
| X-011 | none/unresolved | 60 | Low severity, affects only V3's wording. |
| X-012 | V2 | 62 | The measurement gap is symmetric; V3 states only half of it. |
| X-013 | V2 | 68 | V2 nets gross against loss; V3 does not. |
| X-014 | V2 | 58 | V2 separates user key from shipped default. |
| X-015 | none/unresolved | 75 | The point stands against V2; the map is a separate lever. |
| X-016 | none/unresolved | 72 | The point stands against V2; the closing line is lost. |
| X-017 | V1 | 55 | V1 quotes "12 of 16" without "repeats". |
| X-018 | V4 | 66 | I verified "pinned" at `user_settings_defaults.json:63-68` and test line 111; "maintained upstream" stays unverified. |
| X-019 | V3 | 58 | V3's pytest check is not noisy; V4's grep hits 23 test files. |
| X-020 | V2 | 52 | Hedged and an extrapolation; weak either way. |
| X-021 | none/unresolved | 80 | A facts.md count error (5,458 vs 5,521) that changes no recommendation. |
| A-001 | none/unresolved | 70 | All four use tokens only. |
| A-002 | none/unresolved | 75 | Ranking is robust to the bytes/4 error. |
| A-003 | V2 | 60 | V2 flags the caveat and F13 together with UNVERIFIED. |
| A-004 | none/unresolved | 90 | All agree, F3/F6 verified. |
| A-005 | none/unresolved | 62 | Nobody tested behaviour; V2 depends on it least. |
| A-006 | V4 | 66 | V4 alone names opt-out. |
| A-007 | V2 | 58 | V2 alone treats the clash as relevant. |
| A-008 | V2 | 55 | V2's decision is independent of the block boundary. |
| A-009 | V3 | 65 | V3 names the real dependants (sweep exception, plain-English test). |
| A-010 | V2 | 68 | V2 alone applies F13. |
| A-011 | none/unresolved | 70 | No test either way. |
| A-012 | V4 | 60 | V4 states the pin; verified in source. |

## Bottom line

V2 is best overall, with V1 a close second. All four options save little except V3, and V3's saving is gross and buys the largest blast radius (hub removal, a hook, 19+ files, a skill that depends on a Pragmatic exception). V4 is a clever cut but couples the IronClaude hub to an optional external plugin, contradicts itself on capability loss, and weakens the rule to lite wording. V1 is a safe baseline but pays 730 tokens for a layer whose marginal value over Pragmatic is unmeasured and which causes the F11 clash. V2 removes the optional leaf, keeps the dependable hub, and uses an installer-tested opt-out, and the change can be reversed with one key. Before rollout, fix the three concessions: R-2 wording, the map lever and the shipped-default test edits (do a user-level flip first).

Scores (0-100):

- V1 (keep both): 64
- V2 (Ponytail off): 72
- V3 (Pragmatic off): 38
- V4 (cut Pragmatic's ladder): 55

