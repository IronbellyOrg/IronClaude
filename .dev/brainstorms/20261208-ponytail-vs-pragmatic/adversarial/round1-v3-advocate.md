# Round 1: Advocate for Variant 3 (Option C: turn Pragmatic off, keep Ponytail)

Persona: performance. Depth: quick, Round 1 only.

## Position summary

On efficiency, V3 is the only option that touches the real cost: Pragmatic is about 8,580 tokens, injected whole into every subagent (F5, F6; I confirmed `pragmatic-subagent.js` reads the whole file and my own start context carried it), against 730 for Ponytail and 815 for the ladder block. As written, though, V3 is not shippable: its saving is gross, it names no replacement, and it breaks pinned tests and owner-facing rules. The part of V3 worth keeping is its rollout step 2 (stop the per-subagent injection), which is where the cost is multiplied.

## Steelman of each opposing variant

**V1 (keep both).** Strongest version: nothing is measured on the combined setup (F12), the ladder has coexisted with Ponytail since 2026-11-04, and the two files reinforce each other. Any change trades a known, working setup for an unmeasured one, and the cheapest control is to read ten replies and count whether "Skipped:" ever adds a fact. It also carries the one correct benchmark caveat ("that benchmark had no output style installed", F12). What it gets right: risk-free, and honest that nobody has data that justifies a change. Critique: it asserts "the saving from removing either side is small" while printing 8,580 tokens in the same paragraph (X-001), it says reinforcement without evidence (X-004, A-011), and "lite was chosen to avoid a heavy second layer" is not in facts.md and is contradicted by F1 (lite is 14 tokens longer than full, X-003). A do-nothing option cannot answer the question asked, which is whether the overlap is worth its cost.

**V2 (turn Ponytail off).** Strongest version: Pragmatic is the file the rest of IronClaude depends on (F10), Ponytail repeats 12 of 16 rule lines (F8), Ponytail's own benchmark has no output style and reversed sign on OpenAI reasoning models (F12, F13), the two disagree on how a reply ends (F11), and the only thing lost is optional tooling (F9). It is the most careful variant on evidence: the only one that tags a claim UNVERIFIED, separates session-start (1,260) from subagent (730) cost, and spells out the `enabledPlugins` trap (F14). What it gets right: low blast radius, one key. Critique: it removes the smallest piece (730 of about 9,310 subagent tokens, 7.8%) and leaves 8,580 in place; R-2 describes the 815-token Pragmatic block, which V2 does not remove (X-010); 530 of its 1,260 is the map, which `PONYTAIL_MAP=0` removes without disabling Ponytail (X-015, F2); and its Lost list omits the closing line that is its own reason for acting (X-016).

**V4 (keep both, cut Pragmatic's ladder).** Strongest version: a surgical, repo-conformant change (edit `src/`, `make sync-dev`, PR), no user-visible capability class removed, no owner rule touched, saves 815 tokens in the main session and in every subagent, and it names the exact failure it creates (Ponytail opt-out, U-012). What it gets right: it is the only hybrid that cuts something without gambling the communication contract. Critique: "no larger than option B" is false per subagent, 815 against 730 (X-006); "no capability is lost" contradicts its own R-3 (X-007); it claims nothing safety-related is lost although `pragmatic.md` lines 156, 168 and 178 have no mapped Ponytail counterpart (X-008); it makes an IronClaude-owned style depend on an external plugin that a user can disable (S-011); its 815 is about 8.8% of the subagent injection, so it leaves 92% of the cost untouched; and "pinned and maintained upstream" is not in facts.md (X-018).

## Strengths claimed

1. **It targets the cost that matters.** Pragmatic is about 92% of the style tokens in every subagent (F6) and 34,310 B against Ponytail's 2,916 B (F1, F5). V1, V2 and V4 move 730 to 815 tokens; V3 is an order of magnitude larger (about 8,580). Ranking by size is robust to the bytes/4 error (A-002) because the ratio is roughly 10 to 1.
2. **The saving is paid N times.** The SubagentStart hook (`hooks.json:173`, `pragmatic-subagent.js`, which strips the front matter and injects the entire file as `additionalContext`) fires for every subagent. Any fan-out, such as this four-advocate debate, a Tier-2 reflect or a sweep, multiplies the 8,580. Only V3 addresses the multiplier at its source; U-007 records that V3 alone noticed that switching the style is not enough without removing this hook.
3. **Best-evidenced rules win by default.** Ponytail has a published result (output tokens -45%, cost -26%, F12). Pragmatic has no result I could find in facts.md. (Caveat conceded below: the Ponytail number is at `full`, without an output style, vendor data.)
4. **Removes the reply-ending clash (F11) and the double ladder** without having to decide which lines of the 815-token block are duplicated (A-008, X-009). V1, V2 and V4 all have to assume the block equals the duplicate; V3 does not.
5. **Output tokens as well as input.** Pragmatic requires a DONE / NEXT table on every response (`pragmatic.md:22`) plus a recommended action (`:21`). That is recurring output, which is priced above input. Pragmatic also caps replies at about 10 short lines (`:29`), so the net is unmeasured; I claim only that no variant measured it (A-001).
6. **Concrete dependants and an executable check (U-008).** V3 is the only variant that names `sc-sweep-protocol`, the plain-English test and a command to list what breaks. I verified the footprint: `grep -rl pragmatic src tests` returns 19 non-cache files, `tests/commands/test_pragmatic_plain_english.py` pins the plain-English bullets in `pragmatic.md` byte for byte, and `tests/skills/test_review_severity_mapping.py` and `test_review_severity_rule.py` pin the S1-S5 review-severity bullets.

## Weaknesses identified in other variants

1. **V1 leaves the dominant cost alone and contradicts itself** (X-001): "the saving from removing either side is small" sits next to its own 8,580 figure. Its "reinforces" claim has no evidence (A-011). Its lite rationale is unsupported (X-003).
2. **V2 optimises the wrong 8%.** Turning Ponytail off removes 730 tokens per subagent and keeps 8,580. Its R-2 points at a block it does not remove (X-010). Its "1,260" mixes an on/off decision with a separate switch (X-015). It argues from "measured 45%" while admitting it is unmeasured on top of Pragmatic.
3. **V4 is the same size as V2 and adds coupling.** Per subagent it saves 815 against V2's 730, not "no larger" (X-006); it also makes Pragmatic rely on a user-disableable plugin for the only ladder (S-011), and removes a block whose duplicate share is unmeasured (X-008, X-009).
4. **All three assume the benchmark transfers** (X-005, A-003) or that saving is model independent (A-010). V3 shares the first error (see Concessions); V2 alone partly avoids it.
5. **None of V1, V2 or V4 states the multiplier.** They quote tokens "per subagent start" but never say that the subagent hook is the single mechanism that makes Pragmatic expensive (S-009).

## Concessions (own weaknesses)

1. **Gross, not net (X-013, C-014).** V3 names no replacement style and subtracts nothing. `src/superclaude/output-styles/` holds only `pragmatic.md`, so "lighter style" is an empty slot unless a Claude Code built-in is meant.
2. **Largest risk of the four.** Pragmatic is test-pinned (plain-English bullets; S1-S5 severity bullets), is the rule source for `sc-sweep-protocol`'s sweep exception, and carries the owner's communication contract (F10). Removing it fails tests and silently drops owner-mandated behaviour. That is a requirements conflict, not a tuning choice, and V3 treats it as a footnote.
3. **Input-side saving is probably smaller than 8,580.** facts.md has no prompt-caching data (A-001). A style in the system prompt is plausibly re-read from cache at a fraction of price on every turn, and subagents that share an identical prefix may hit cache too. I cannot quantify this, so "largest saving" is a token count, not a cost.
4. **Benchmark misuse (X-005, A-003).** I cited -45% / -26% without saying it is `full`, vendor data, no output style, Opus 5.5; lite is unmeasured and IronClaude runs lite. It is a weak reason to prefer Ponytail's rules.
5. **"Pragmatic has no measurement" is unsupported (X-012).** The repo records `modes` such as `["pragmatic", "ponytail"]` in issue-estimate records (`tests/skills/test_issue_estimate_record.py`), so a measurement path may exist; I did not check it.
6. **Smaller errors:** 490 words versus 505 (X-011), "another 4,900" words should be about 5,016 (X-021), and my rollout mixes a user key with source edits (X-014). "Updates to the 19 files" overstates, since naming is not depending (A-009), though several do depend on content as shown above.
7. **The hook removal also touches `src/superclaude/cli/install_hooks.py` and `tests/cli/test_install_hooks.py:100`**, which V3 did not list.

## Response to contradictions that touch Variant 3

- **X-001:** REBUT in V3's favour. 8,580 is not small; V1 contradicts itself.
- **X-005:** ACCEPT. V3 relied on the benchmark without the lite, no-style and vendor caveats.
- **X-011:** ACCEPT (Low). 490 words is full, 2,916 B is lite; I mixed them.
- **X-012:** ACCEPT. The claim is unsourced. Partly mitigated: facts.md does not show a measurement either way, and the modes field suggests one could be built, but I did not verify.
- **X-013:** ACCEPT. The saving is gross and no replacement is named.
- **X-014:** ACCEPT. The user-settings key and the source hook removal are different owners and should be separated.
- **X-021:** ACCEPT (Low). About 5,016 words, not 4,900; it does not change the argument.
- **X-009 / X-008** (not aimed at V3): V3 is immune because it does not depend on the block being the duplicate.

## Shared assumption responses

| id | ACCEPT / REJECT / QUALIFY | reason |
|---|---|---|
| A-001 | QUALIFY | Tokens are the right first metric, but input may be cached while output tokens, latency and adherence are unmeasured; this hurts V3's headline most. |
| A-002 | ACCEPT | bytes/4 is rough but the Pragmatic-to-Ponytail ratio is about 10 to 1, so ranking holds. |
| A-003 | REJECT | The benchmark is `full`, vendor, no output style; lite and combined use are unmeasured (F12, F4). |
| A-005 | QUALIFY | The ladder rungs match in meaning, but lite Ponytail softens the rule to "name the smaller option and let the user pick". |
| A-006 | QUALIFY | Ponytail may be off or not run in some clients; this matters most for V3 and V4, which make it the only ladder. |
| A-007 | REJECT | The clash decides every reply's ending and costs output tokens; not cosmetic. |
| A-008 | REJECT | Lines 152-185 mix ladder, root-cause, guardrails and never-simplify; only 12 of 16 lines match (F8). |
| A-009 | QUALIFY | Naming is not depending in general, but here tests pin content (plain-English bullets, S1-S5) and the hook name, so the dependency is real. |
| A-010 | REJECT | F13 shows cost rising on OpenAI reasoning models and defaults list GPT-class models. |
| A-011 | QUALIFY | No test of whether duplication helps or hurts; I treat it as unknown, not as "reinforcing" or "wasteful". |
| A-012 | QUALIFY | Upstream stability is unverified; V3 and V4 both depend on it. |

## Point judgments

| point | winner | confidence | evidence |
|---|---|---|---|
| S-001 | none/unresolved | 90 | Label style only. |
| S-002 | none/unresolved | 90 | Same skeleton in all four. |
| S-003 | none/unresolved | 80 | Evidence choice differs but no variant is better on form. |
| S-004 | V1 | 65 | Gives 12 of 16 and 815 tokens in R-2; others point or omit. |
| S-005 | V3 | 55 | Longest, most consequential Lost list with dependants; V1 "Nothing" is weakest. |
| S-006 | V2 | 85 | Only variant to tag UNVERIFIED. |
| S-007 | V2 | 60 | Checks behaviour (lines and tokens); V3 checks breakage only, V4's grep is noisy (X-019). |
| S-008 | V2 | 70 | Names key, trap and who keeps the old value (F14, U-005). |
| S-009 | V2 | 65 | Only variant that separates subagent from session-start units. |
| S-010 | none/unresolved | 60 | V3 compare is right on size; V4 compare is false (X-006). |
| S-011 | V1 | 65 | Adds no new dependency; V4's coupling is the real structural risk. |
| S-012 | V4 | 70 | Needs no replacement; V3's lighter style does not exist in the tree. |
| C-001 | V2 | 65 | Most carefully unit-tagged saving; V3's is bigger but gross. |
| C-002 | V3 | 60 | Only variant that quantifies Pragmatic's share (about 92%, F6). |
| C-003 | V3 | 65 | Names the lost capability class with dependants; V4 contradicts itself (X-007). |
| C-004 | V3 | 75 | Names `sc-sweep-protocol`, the plain-English test; I verified pinned tests exist. |
| C-005 | none/unresolved | 80 | No variant states the one-row behaviour gap or that lite is unmeasured. |
| C-006 | V2 | 70 | Precise key, trap, shipped default; V3 mixes owners (X-014). |
| C-007 | V3 | 60 | Most consequential risk named (owner rules stop applying, tests fail). |
| C-008 | V2 | 70 | Only variant to use the F11 clash as a reason. |
| C-009 | V2 | 85 | Only one that flags that no one measured Ponytail on top of Pragmatic; V1 close behind. |
| C-010 | V2 | 65 | Only user of F13, though extrapolated (X-020). |
| C-011 | none/unresolved | 60 | Reinforce versus redundant is untested (A-011). |
| C-012 | none/unresolved | 55 | Depends on a decision about who owns the engineering rules. |
| C-013 | V2 | 65 | States who is and is not affected. |
| C-014 | V2 | 60 | Acknowledges the offset from lost map and skills. |
| X-001 | V3 | 90 | V1 prints 8,580 and still calls the saving small. |
| X-002 | V2 | 75 | 730 against 1,260 depends on subagent versus session start; V1's 8% holds only for subagents. |
| X-003 | none/unresolved | 70 | V1's rationale is not in facts.md and F1 contradicts "lighter"; no one else asserted it. |
| X-004 | V2 | 75 | The collision is real (F11); V1's reinforcement is unevidenced. |
| X-005 | V1 | 85 | Only variant with the caveat; V3 concedes. |
| X-006 | V2 | 90 | V4's "no larger than B" is false per subagent (815 vs 730). |
| X-007 | none/unresolved | 85 | V4 contradicts itself; R-3 is right, Cost is wrong. |
| X-008 | V1 | 65 | Cutting nothing avoids V4's unmapped lines 156, 168, 178. |
| X-009 | V3 | 60 | Removing all of Pragmatic does not need the duplicate size. |
| X-010 | V4 | 70 | V4 removes the block V2's R-2 describes. |
| X-011 | none/unresolved | 90 | Low; both numbers are right, from different levels. |
| X-012 | none/unresolved | 70 | Unsupported either way; I concede. |
| X-013 | V2 | 65 | V2 at least nets out the lost map and skills. |
| X-014 | V4 | 70 | Single-file source change, no mixed owners. |
| X-015 | none/unresolved | 60 | Map is a separate lever (F2) for V2, but also for V1, V3, V4. |
| X-016 | none/unresolved | 60 | V2's Lost list is incomplete; no other variant is cleaner on it. |
| X-017 | none/unresolved | 80 | Low wording issue. |
| X-018 | none/unresolved | 75 | "Pinned and maintained upstream" has no source. |
| X-019 | V3 | 65 | V3's pytest check is executable; V4's grep is noisy. |
| X-020 | none/unresolved | 60 | Hedged extrapolation, weak but not false. |
| X-021 | none/unresolved | 85 | Low; disk 5,521 vs F5 5,458 does not change any ranking. |
| A-001 | none/unresolved | 80 | All four use tokens only; caching and output cost unmeasured. |
| A-002 | none/unresolved | 85 | Ranking holds at 10 to 1. |
| A-003 | V2 | 75 | V2 (and V1) flag the missing combined run; V3 and V4 rely on it. |
| A-004 | none/unresolved | 95 | Verified by `hooks.json:173` and my own start context. |
| A-005 | none/unresolved | 70 | Lite softer than Pragmatic's ladder; behaviour unmeasured. |
| A-006 | V4 | 60 | Only variant that names opt-out as a failure path. |
| A-007 | V2 | 70 | Only variant that treats the clash as a defect. |
| A-008 | none/unresolved | 75 | No one maps block lines to Ponytail lines. |
| A-009 | V3 | 60 | Names concrete dependants; I verified several pinned-content tests. |
| A-010 | V2 | 80 | Only variant that uses F13. |
| A-011 | none/unresolved | 80 | Duplication effect on adherence is untested. |
| A-012 | none/unresolved | 70 | Upstream stability is unverified for everyone. |

## Bottom line

On the merits, V2 is the best-evidenced and lowest-regret option today, and I do not defend V3 as written: its saving is gross, it breaks pinned tests and owner rules, and it names no replacement. What V3 gets right is where the cost sits. The one move I would take from V3 into a follow-up is its rollout step 2: stop injecting the full 8,580-token style into every subagent via `hooks.json:173`, and keep the style in the main session. That targets the multiplied cost without removing the owner's rules. Open items for that follow-up: confirm that subagent output never reaches the owner unfiltered, update `install_hooks.py` and `tests/cli/test_install_hooks.py:100`, and measure caching before claiming dollar savings.

Scores (0-100, risk-adjusted): V1 52, V2 66, V3 38, V4 58.
