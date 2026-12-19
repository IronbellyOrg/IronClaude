# Round 1: Advocate for Variant 4 (Option D: keep both, refactor Pragmatic to drop the duplicated engineering rules)

Persona: refactoring (remove duplication without losing behaviour). Depth: quick, Round 1 only. Written 2026-12-08.

Source checks I made (read-only, this round):
- `src/superclaude/output-styles/pragmatic.md` lines 145-193 read in full. The block is 152-185: intro (152-156), the 7 rungs (158-166), the reading paragraph (168), root-cause paragraph (172), six guardrail bullets (176-181), one never-simplify bullet (185).
- `src/superclaude/cli/user_settings_defaults.json` lines 58-75: Ponytail is declared "pinned by IronClaude" at `ref: v5.3.3`, `sha: 7801d061243d7b753bad0e0b3c057cd250b11755`. So the "pinned" half of V4's claim is verified. "Maintained upstream" is not verified.
- Case-sensitive grep over `src` and `tests` for the block's own phrases ("first rung", "Simplicity guardrails", "Root-cause fixes", "never be simplified", "The ladder"): hits are only `pragmatic.md` itself, `WORKER-CONTRACT.md`, `sc-implement-protocol/refs/retry.md` and `tests/cli/reflect/test_ensemble_fallback_engage.py`. The last three use "ladder" for an unrelated retry or fallback concept. `tests/commands/test_pragmatic_plain_english.py` has no "ladder" hit. No file I found quotes or depends on lines 152-185.

## Position summary

The cheapest honest fix for a duplicate is to delete one copy, not to delete the layer that carries it. Lines 152-185 of Pragmatic repeat, almost line for line, rules that the pinned Ponytail plugin already injects into the main session and every subagent. Cutting them (and leaving a short fallback stub, which I add as an amendment) saves about 725-815 tokens in every Pragmatic injection, removes no capability, touches one source file, and does not depend on the unmeasured lite benchmark.

## Steelman of each opposing variant

**V1 (keep both as is).** The strongest version: the only change that cannot regress anything. Nobody has measured the combination (F12 has no output style; lite was never measured), so any edit is a bet on an unmeasured system. Ponytail is only about 8% of subagent style tokens (F6), the two files overlap by 2-4% word for word (F8), and the one visible cost (F11) is a few lines per reply. It is also the only variant that states the benchmark caveat correctly: the 45% saving is "of full" and "had no output style installed". Repeating a rule in two places is also a plausible defence in depth if one copy is disabled. What V1 gets right: caution, the correct benchmark caveat, and that the Pragmatic file has a large unique part (F10).

**V2 (turn Ponytail off).** The strongest version: Ponytail is an external, user-disableable plugin; Pragmatic is the IronClaude-owned file that 19 files and tests depend on. Turning the external layer off removes the duplicate rules (12 of 16 lines, F8), removes the closing-line clash (F11), removes the cross-model cost risk (F13), removes a 730-token subagent injection and a 1,260-token session start (F1, F2), and gives the cleanest A/B experiment, because Ponytail has a documented off switch (F14). V2 also has the best epistemic hygiene: the only UNVERIFIED tag, and the only statement that "Nobody has measured it on top of Pragmatic". What V2 gets right: F11 and F13 are real, the benchmark does not transfer, and the owner-facing file should not depend on a plugin.

**V3 (turn Pragmatic off).** The strongest version: the only option whose saving is material. Pragmatic is about 92% of the style tokens in every subagent (F6) and about 8,580 tokens per injection; every other option changes the total by under 15%. Ponytail has published numbers (F12) and Pragmatic has none. Much of Pragmatic is process text that could live in the skills that use it (F10). V3 also alone notices that changing `outputStyle` is not enough because `hooks.json:173` still injects the file into subagents (F14, verified), and it alone names concrete dependants and an executable breakage check. What V3 gets right: size, the hook trap, and the dependants list.

## Strengths claimed

1. **It removes the duplicate itself, and I can map it line by line.** A refactoring is behaviour-preserving only if each removed line has a home. Mapping lines 152-185 to the Ponytail rules text that is injected at SessionStart and SubagentStart (F3):
   - 152-154 "The best code is the code that does not need to exist" is Ponytail's opening ("The best code is the code never written").
   - 156 "does not override explicit requirements, authorize partial work" is Ponytail's "Be lazy about the solution, never about the change itself: finish every part the task needs" plus "Never cut: ... anything the user asked for".
   - 158-166 the seven rungs are Ponytail's six-step "Take the first option that fully works" list (Ponytail merges stdlib and platform feature into one step).
   - 168 "read first ... take the higher one" is Ponytail's "Before you write: Read the task and the code it touches" plus "Take the first option that fully works".
   - 172 root-cause paragraph is Ponytail's "Bug fix: before you edit, grep every caller ... fix the root cause once in the shared code".
   - 176-177 no unrequested abstractions is Ponytail's "No abstraction, wrapper, ... or 'for later' code nobody asked for".
   - 179 "smallest correct diff only after understanding ... smallest change in the wrong place is a second bug" is Ponytail's "The shortest working diff wins, once you know everything it must touch" plus "List every place your change must reach".
   - 180 edge-case tie-break is Ponytail's "Between options of equal size, take the one that is correct on edge cases".
   - 181 ceiling documentation is Ponytail's `shortcut: <the limit>, <when to upgrade>` rule.
   - 185 never-simplify is Ponytail's "Never cut" list, which is a superset (it adds "the calibration real hardware needs").
   - Only 178 ("prefer boring, direct code ... the developer who must understand it during an incident") has no clean Ponytail twin (nearest: "A one-liner that needs decoding is not short"). That is one sentence, about 25 tokens, and it is the residue I keep.
2. **The saving sits where the cost multiplies.** `pragmatic-subagent.js` injects the whole file into every subagent (F6, `hooks.json:173`), and the session style carries it too. The block is about 815 tokens (F7). A cut of about 725-815 tokens per injection is per subagent, so it grows with every agent a skill spawns. V2's equal-sized cut (730) removes capability to get it; V4 does not.
3. **Smallest blast radius of the four.** One source file (`src/superclaude/output-styles/pragmatic.md`), then `make sync-dev`, which is the repo's own source-of-truth rule in CLAUDE.md. No `hooks.json` change (unlike V3), no user-settings key (unlike V2), no split between existing users and new workspaces (V2: "Existing users keep `true`"). Nobody cites the block (grep above), so there is nothing to repair.
4. **No capability is lost.** The codebase map, the levels, the four skills, the badge, the `shortcut:` form and the closing line (all F9) stay. So do the 90% of Pragmatic that is unique (F10) and the sweep exception that `sc-sweep-protocol` depends on. V2 loses six listed items; V3 loses the owner's communication rules and breaks tests; V4 loses none that I can find, once the stub is added.
5. **The single source is pinned, so it cannot drift silently.** Ponytail is held at `v5.3.3`, sha `7801d06...` in `user_settings_defaults.json:61-70`. Today the same rule lives in two places that change on different clocks: Pragmatic's copy has been edited by IronClaude since 2026-09-27 (F7), Ponytail's copy by the pin. Duplicated rules are a drift hazard; one pinned source plus a reviewed bump is not.
6. **It does not depend on the unmeasured benchmark.** V2, V3 and the V4 text itself lean on F12, but V4's benefit is an input-token cut of text that is already present twice. It holds at lite or full (F1: identical text), for Claude or GPT-class models (F13), and with or without the F12 saving. V2's case rests partly on F13 and V3's on F12; V4's does not.
7. **It is the cheapest correct experiment on A-011.** Nobody has tested whether duplicate rules change adherence. V4 is one commit, trivially revertible, and checkable with V2's own method (same three small coding tasks, compare code size and output tokens) plus the pytest run V3 proposes. It also does not foreclose B or C later; it makes C cheaper because the Pragmatic block is already gone.
8. **It is composable.** `PONYTAIL_MAP=0` (F2) is a separate lever for the 530-token map and can be applied on top of V4 or any option; it is not a reason to prefer V2 (X-015).

## Weaknesses identified in other variants

1. **V1 contradicts itself on size (X-001).** "The saving from removing either side is small" sits beside its own 8,580-token figure. Removing Pragmatic is not small, and removing the 815-token duplicate is not nothing. "Keeping everything costs nothing new" is true only for new spend; the 815 tokens are paid again at every subagent start, forever.
2. **V1's "reinforces the rule" has no evidence (A-011, X-004).** The same page that says "reinforces" also lists the closing-line clash (F11), which is a case where two copies of style rules fight. The better-supported reading of F11 is that two overlapping style layers are not free.
3. **V1's rationale for lite is unsupported (X-003).** "Lite was chosen to avoid a heavy second layer" is not in facts.md; F1 says lite is 14 tokens longer than full and sends the same text.
4. **V2's R-2 points at the wrong block (X-010).** Turning Ponytail off removes Ponytail's 730 tokens; the 815-token block it names as "the duplicate" stays in Pragmatic. V2 therefore removes the copy that is pinned, measured and carries the tooling, and keeps the copy that is neither.
5. **V2 loses real capability to save about what V4 saves.** Of the 1,260 it claims at session start, 530 is the map, which `PONYTAIL_MAP=0` can drop without disabling Ponytail (X-015); the decision-dependent part is 730 per start, about the same as V4's 725-815. For that, V2 gives up F9 items and splits the rollout (existing users keep `true`).
6. **V2 extrapolates F13 (X-020).** The measured models are gpt-5.4-mini and gpt-5.5; the defaults list `gpt-6-sol` and others. It is hedged ("may"), so weak rather than false, but it is a reason to qualify, not to remove.
7. **V3's saving is gross (X-013, C-014).** "Another output style" is not named and its cost is not subtracted. "Pragmatic has no measurement" is asserted without a source (X-012). The rollout mixes a user-settings key with a source edit (X-014), and "updates to the 19 files" assumes naming means depending (A-009), which my grep does not support for the ladder block, though it may for other parts of the file.
8. **V3 puts the owner-facing rules at risk for a saving that V4 mostly captures.** Of V3's 8,580 tokens, the engineering part (the block) is 815. The remaining 7,700 are the plain-English, table, sweep and decision rules that tests and skills use (F10). V4 takes the part that is duplicated and leaves the part that is not.
9. **V3's rollout is incomplete in the other direction.** It removes the hook entry for all subagents, so every subagent also loses the process and evidence rules (F10) that `sc-sweep-protocol` and review skills rely on; none of that is netted.

## Concessions (own weaknesses)

1. **X-006 is right.** "No larger than option B" is false per subagent: 815 tokens against 730, and at session start V2's 1,260 beats V4. With the stub I propose below, the net is about 725 per injection, which is level with V2 per subagent and below it per session start. V4's honest claim: about the same size as B per subagent, without B's loss.
2. **X-007 is right.** "No capability is lost" in Cost contradicts R-3. The honest statement is: no capability is lost while Ponytail is on; if Ponytail is off, the ladder is gone. The coupling is real (S-011).
3. **Not all 815 tokens are duplicate (X-009).** My line map finds one thin line (178), and "no clean twin" is judged by me, not tested. I could not confirm F8's 12-of-16 maps one-to-one onto this block. The duplicated part is below 815.
4. **The `grep -rn "ladder"` check is noisy (X-019).** I confirmed 23 hits in tests are unrelated. The right check is the block's own headings and phrases (done above: no dependants), plus pytest.
5. **"Maintained upstream" is unverified (X-018).** "Pinned" is verified; "maintained" is not, and it does not matter: a pin means IronClaude controls when the text changes.
6. **V4 does not address F11 (C-008).** The closing-line clash remains. V2 is better on that point.
7. **V4 cites F12 without the caveat (X-005).** My strength 6 stands without F12, but the V4 text should drop "better-measured copy".
8. **Lite is softer than Pragmatic's rung 1 in one respect.** Lite's table row says "Build what was asked. Name the smaller option in one line and let the user pick." Pragmatic's rung 1 says skip speculative work. Ponytail's step 1 ("Skip features, options and flexibility nobody asked for, and name them in one line") is the same text at every level (F1), so the ladder is unchanged, but the lite row would govern vague requests once Pragmatic no longer states it. This is the one behaviour change I can name.
9. **Token figures are bytes/4 (A-002).** The 815 vs 730 ordering is within estimation error.

**Amendment that fixes 1, 2, 3 and 8.** Do not delete 152-185 outright. Replace them with a stub of about 60 words (about 90 tokens): "Engineering rules (size of a code change, the ladder, root cause, what must never be cut) come from Ponytail while it is on. If it is off: make the smallest complete change that fully meets the requirement; fix defects where callers converge; never cut input validation, data-loss error handling, security, accessibility or anything explicitly requested; prefer boring direct code that can be read during an incident." Net saving about 725 tokens per injection, the one unique sentence (178) is kept, and the opt-out failure mode (U-012) degrades to a short fallback instead of nothing.

## Response to contradictions that touch Variant 4

| X | Accept or rebut | Reason |
|---|---|---|
| X-005 | Accept (for V4's wording) | V4 says "better-measured copy (F12)" with no caveat. Drop it. V4's case rests on duplication, not on the benchmark (strength 6). |
| X-006 | Accept | See Concession 1. |
| X-007 | Accept | See Concession 2. The stub narrows the loss. |
| X-008 | Rebut in part | I mapped every line of 152-185 to Ponytail text (strength 1). Lines 156, 168 and 179 do have Ponytail twins; the "calibration real hardware needs" is extra in Ponytail, so safety goes up, not down. Only line 178 is thin, and I keep it in the stub. |
| X-009 | Accept in part | The block is not 100% duplicate. The unduplicated part is about one sentence, so the real duplicate is about 90% of 815 tokens. Unmeasured, so say "about 700-800". |
| X-010 | Rebut (in V4's favour) | V2's R-2 names V4's block, which confirms that the block is the duplicate and that V4 is the option that removes it. |
| X-015 | Rebut (in V4's favour) | The map can be turned off under any option, so only 730 of V2's 1,260 depends on its decision. |
| X-018 | Rebut in part | Pin is verified (`user_settings_defaults.json:61-70`, sha 7801d06). "Maintained" remains unverified. |
| X-019 | Accept | See Concession 4. |
| C-008 / X-004 | Accept | V4 leaves the F11 clash. A one-line precedence rule in Pragmatic could settle it, but that is a behaviour change outside a pure refactor, so I list it as a follow-up and do not claim it. |
| S-011 / U-012 | Accept | A real coupling. The stub is the mitigation. |

## Shared assumption responses

| id | ACCEPT / REJECT / QUALIFY | reason |
|---|---|---|
| A-001 | QUALIFY | Tokens are the only measured axis, but V4 changes no behaviour except the one named in Concession 8, so tokens are the right metric for a refactor; V2's A/B on code size is the check for quality. |
| A-002 | QUALIFY | bytes/4 ranks 8,580 vs 815 vs 730 reliably but cannot separate V4 (815) from V2 (730); do not claim an order between them. |
| A-003 | REJECT | The benchmark was full, no output style, Opus, vendor data (F12); lite and combined runs were not measured. V4's case does not need it. |
| A-005 | QUALIFY | The ladder text is the same at every level (F1), so the rungs match; the lite row and line 178 differ. My line map shows 10 of 11 content lines have a Ponytail twin. |
| A-006 | QUALIFY | V4 depends on it most. The installer adds `ponytail@ironclaude: true` (F14) and the plugin is pinned, but opt-out, client and model coverage are unchecked (F3). The stub is the guard. |
| A-007 | REJECT | The clash is real (F11) and V2 is right to count it. It should be settled, though not inside this refactor. |
| A-008 | QUALIFY | Lines 152-185 are the right unit, but not every line is duplicate; line 178 is residue. |
| A-009 | REJECT | Naming is not depending. A case-sensitive grep for the block's own headings and phrases finds no test or skill that quotes it; unrelated "ladder" uses are in `WORKER-CONTRACT.md`, `retry.md` and one reflect test. |
| A-010 | QUALIFY | The output-token saving of Ponytail is model-dependent (F13). V4's input-token saving is not. |
| A-011 | QUALIFY | Untested in both directions; V4 is the cheapest, most reversible way to test it. |
| A-012 | QUALIFY | The text is pinned (v5.3.3, sha 7801d06), so it cannot drift until IronClaude bumps it. A bump then needs a check of the ladder wording. |

## Point judgments

| point | winner | conf | evidence |
|---|---|---|---|
| S-001 | none | 50 | Label style only; no effect on the decision. |
| S-002 | none | 60 | Same R-1..R-5 skeleton in all four. |
| S-003 | V2 | 60 | Five evidence bullets covering F3, F6, F11, F12, F13, the widest base. |
| S-004 | V1 | 70 | Only R-2 that states both 12 of 16 and 815 tokens. V4 is weakest here (my concession). |
| S-005 | V3 | 65 | Names six rule groups and the dependants (sweep exception, 19 files, test). V4's conditional loss is more honest than V1's "Nothing". |
| S-006 | V2 | 80 | Only variant to tag UNVERIFIED, as facts.md requires for lite. |
| S-007 | V2 | 60 | Only check that measures output quality; V3's pytest and V4's grep test breakage only. V4 should add V2's check. |
| S-008 | V4 | 60 | One file, `make sync-dev`, PR, uniform for all users; V2 splits existing and new users and V3 mixes user and source edits. |
| S-009 | V2 | 70 | Separates per-subagent (730) from per-session (1,260); the others quote one number. |
| S-010 | V3 | 65 | "Largest of the four" is true gross; V4's "no larger than B" is false per subagent (X-006). |
| S-011 | V1 | 65 | V1 (also V2, V3) adds no coupling; V4 adds one and names it (U-012). The stub reduces it. |
| S-012 | V4 | 70 | V4 needs no replacement artefact; V3 leaves "another style" unnamed and unpriced. |
| C-001 | V2 | 65 | Gives subagent and session-start savings separately and tied to F1 and F2; V4's 815 is gross and V3's 8,580 has no replacement netted. |
| C-002 | none | 55 | V1's 8% and V3's 92% are the same F6 fact from two sides; correct for subagents only. |
| C-003 | V3 | 62 | Fullest, checkable list of what is lost (F10, named files). V4's R-3 is honest on independence but conflicts with its Cost line. |
| C-004 | V3 | 80 | Only variant that names concrete dependants (`sc-sweep-protocol`, the plain-English test). |
| C-005 | V1 | 65 | Only variant that connects lite and full to the benchmark caveat; none states the one-row behaviour gap or that lite is unmeasured. |
| C-006 | V4 | 58 | Source edit plus `make sync-dev` needs no hook or user-key change; V2's mechanism leaves existing users on `true`. |
| C-007 | V4 | 60 | Names the specific failure (opt-out, hook not running) with a check; V1's cosmetic clash is real but minor, V2's risk is generic. |
| C-008 | V2 | 80 | Only variant that treats the F11 clash as a reason to act. |
| C-009 | V2 | 85 | States "no output style installed" and "Nobody has measured it on top of Pragmatic"; V1 also caveats; V3 and V4 do not. |
| C-010 | V2 | 65 | Only variant that uses F13, hedged; extrapolation caveat X-020. |
| C-011 | none | 55 | "Reinforces" (V1) vs "waste" (V2) is untested (A-011). |
| C-012 | V4 | 62 | A pinned, level-controlled, tool-bearing plugin is a better single source than a file that is edited in place; V3 agrees, V2 disagrees. |
| C-013 | V4 | 60 | One uniform change at next install; V2 leaves a mixed population. |
| C-014 | V2 | 60 | Only variant that offsets the gross saving with what is lost (map, skills). |
| X-001 | V3 | 85 | 8,580 tokens is not small; V1 contradicts its own figure. |
| X-002 | V2 | 70 | V2 separates 730 and 1,260 correctly; V1's 8% holds for subagents only. |
| X-003 | none | 70 | The reason for lite is not in facts.md; F1 says lite is 14 tokens longer. |
| X-004 | V2 | 70 | F11 shows a real collision; V1's "reinforces" is asserted. |
| X-005 | V1 | 85 | V1 alone states the F12 caveat correctly (full, no output style, lite unmeasured). |
| X-006 | V2 | 85 | 815 vs 730 per subagent, 1,260 vs 815 per session; V4's wording is false (conceded). |
| X-007 | none | 85 | V4's Cost and R-3 contradict; R-3 is the true one. |
| X-008 | V4 | 62 | My line map: every line but 178 has a Ponytail twin; Ponytail's never-cut list is a superset. |
| X-009 | none | 65 | The 815 tokens are not all duplicate; the real share is about 90% and unmeasured. |
| X-010 | V4 | 70 | V2's R-2 describes the block that V4 cuts, not what V2 removes. |
| X-011 | none | 90 | 490 words matches full, 2,916 B matches lite (F1); trivial. |
| X-012 | none | 60 | No source either way. |
| X-013 | V4 | 60 | V3's saving needs a replacement style that is not named or priced; V4 needs none (stub is about 90 tokens). |
| X-014 | V4 | 65 | One source file; V3 mixes a user-settings key and source edits. |
| X-015 | V4 | 60 | The map can be dropped under any option, so it is not a V2 benefit. |
| X-016 | V1 | 60 | F9 lists the closing line as Ponytail-only value; V1 counts it, V2 omits it from Lost. |
| X-017 | none | 60 | Low; "repeats" is loose, 12 of 16 is the fact. |
| X-018 | V4 | 75 | The pin is verified at `user_settings_defaults.json:61-70` (v5.3.3, sha 7801d06); only "maintained upstream" is not. |
| X-019 | V3 | 65 | V3's pytest check works; V4's grep is noisy (conceded). My narrower grep finds no dependants. |
| X-020 | none | 60 | Hedged extrapolation from gpt-5.4-mini and gpt-5.5 to the defaults list. |
| X-021 | none | 90 | `wc -w` gives 5,521 against facts.md 5,458; bytes match; no effect on a decision. |
| A-001 | none | 65 | Everyone uses tokens only; a refactor with no behaviour change needs only tokens. |
| A-002 | none | 70 | bytes/4 cannot separate 815 from 730. |
| A-003 | V1 | 80 | Only variant that states the full, no-style, vendor-data caveat. |
| A-004 | none | 90 | Stated by all four and verified (F3, F6, `hooks.json:173`). |
| A-005 | none | 60 | Rung text equal at every level (F1), but the lite row and line 178 differ; unmeasured behaviour. |
| A-006 | V4 | 65 | Only variant that names opt-out, hook not running and model coverage as the failure. |
| A-007 | V2 | 65 | Only variant that acts on the clash. |
| A-008 | none | 60 | Block is the right unit; my line map is the first mapping, not a test. |
| A-009 | V4 | 65 | A grep for the block's headings and phrases finds no test or skill that quotes it. |
| A-010 | V2 | 70 | Only variant that does not assume model independence. |
| A-011 | none | 55 | Untested in all four. |
| A-012 | V4 | 70 | The pin is verified, so the single source is stable until a bump. |

## Bottom line

V4 as written is not yet best: its Cost line is wrong against B (X-006), its Cost and Lost sections disagree (X-007), it sells a benchmark it does not need, and it cuts one sentence (line 178) that has no twin. V4 amended (replace 152-185 with a 60-word fallback stub, drop the benchmark claim, run V2's three-task check plus pytest) is the best of the four. It captures about as many tokens as V2 per subagent (about 725 against 730), loses no capability, has the smallest blast radius, and is the only option that stays correct if the benchmark, the model mix or the lite setting turn out differently than assumed. V1 is the safe fallback if the owner will not accept an unmeasured edit. V2 is the right answer only if the owner values the F11 fix and the model-risk point over the map and skills. V3 is the largest saving by far, but it is gross, unpriced and breaks the owner-facing rules and their tests.

Scores (0-100):
- V1 (keep both as is): 60
- V2 (Ponytail off): 52
- V3 (Pragmatic off): 36
- V4 (refactor Pragmatic): 74 as written, 80 with the amendment
