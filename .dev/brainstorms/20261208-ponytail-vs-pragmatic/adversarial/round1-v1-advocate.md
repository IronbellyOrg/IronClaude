# Round 1 - Advocate for Variant 1 (Option A: keep both installed as they are)

Persona: analyzer. Depth: quick, Round 1 only. Sources read: facts.md, diff-analysis.md, variant-1..4-original.md. Read-only spot checks: `pragmatic.md` lines 148-190, `user_settings_defaults.json` head, `installed_plugins.json`, grep of `test_pragmatic_plain_english.py` for "ladder".

## Position summary

Keep both as they are. The only thing on the table is a duplicate worth at most about 730 tokens (Ponytail) or 815 tokens (Pragmatic's ladder block) in a roughly 9,310-token per-subagent style load (F6), and every way of collecting it either loses a measured or tested capability (V2, V3) or adds a new failure mode and rests on a wrong comparison (V4). No variant has shown that the duplicate does harm, so the do-nothing baseline is the only option whose downside is zero by construction.

## Steelman of each opposing variant

**V2 (turn Ponytail off).** Strongest version: Pragmatic has carried the ladder since 2026-09-27 (F7), so for Claude Code's coding work Ponytail is mostly a second copy. It costs 730 tokens per subagent and 1,260 per session start with the map (F1, F2), it clashes with Pragmatic on how a reply ends (F11), its vendor benchmark never ran with an output style (F12), and its saving reverses on OpenAI reasoning models (F13) while IronClaude lists GPT-class models. V2 is also the only variant that tags a claim UNVERIFIED and the only one that names the session-start versus subagent split (U-004, U-006). What it gets right: nobody has measured Ponytail on top of Pragmatic, and the clash is real. Its rollout is the most precise (key name, "do not delete the key", shipped default versus existing users, U-005, verified at `user_settings_defaults.json:38`).

**V3 (turn Pragmatic off).** Strongest version: Pragmatic is 92% of the style tokens in every subagent (F6) and about 8,580 tokens in the main session. If any option is a real saving, it is this one, by an order of magnitude. V3 is also the only variant that notices that changing `outputStyle` alone is not enough because `hooks.json:173` still injects the file into subagents (U-007, F14), and the only one that names a bounded, executable breakage check (U-008). What it gets right: size matters, and a process-heavy global style could in principle move into the skills that use it (U-009).

**V4 (keep both, cut Pragmatic's duplicate ladder).** Strongest version: do the cut that removes duplicate meaning without removing any user-facing capability, in the one file IronClaude owns, with a normal PR path (`make sync-dev`, U-011), saving 815 tokens in every Pragmatic injection including subagents. V4 is the only variant that names the coupling invariant it puts at risk (U-012: opt-out or a non-running hook leaves no ladder). What it gets right: it is the only option that attacks the duplicate itself rather than a whole file.

## Strengths claimed

1. **The duplicate is small against what is at stake.** Ponytail is 730 of about 9,310 style tokens per subagent (7.8%, F1, F6). The whole 815-token ladder block is 9.5% of Pragmatic (F7). Even the best case for any dedup option is under 10% of the load, and it is a gross figure (C-014): none of V2, V3, V4 nets out what the removed text carried.
2. **Each file carries things the other cannot replace (F9, F10).** Ponytail alone: levels, the map, review/audit/debt/gain skills, badge, `shortcut:` comment form, the required closing line. Pragmatic alone: about 90% of its file, with 19 or more IronClaude files naming it, including `sc-sweep-protocol/SKILL.md` which relies on the sweep exception defined in `pragmatic.md`. Keeping both is the only option that loses none of this.
3. **The overlap is not functional redundancy.** F8 gives 2-4% word-for-word overlap and 12 of 16 lines of semantic overlap, not 16 of 16. I read `pragmatic.md:152-185` directly. Pragmatic's block holds things Ponytail's text does not carry in the same form: line 156 ("does not override explicit requirements, authorize partial work, or replace understanding the system"), line 168 ("If two rungs fully satisfy the requirement, take the higher one"), line 178 ("Optimize for the developer who must understand it during an incident"). Ponytail has things Pragmatic lacks (hardware calibration in "never cut", the `shortcut:` form, the closing line). Cutting either side removes non-duplicate content.
4. **V1 is the only variant that states the benchmark caveat correctly (X-005).** Its Cost section says the 45% output saving is "of full" and that "that benchmark had no output style installed (F12)". V3 and V4 cite -45% / -26% as support for keeping Ponytail at lite with no caveat.
5. **V1 is robust to the facts nobody can verify.** If Ponytail is off for a user (F14), Pragmatic's ladder still applies. If Pragmatic is swapped, Ponytail still applies. V4's option alone converts the first case into "no ladder at all" (V4 R-3).
6. **The risk V1 carries is cosmetic and cheaply checkable.** F11: a table and then a "Skipped:" line. V1's check (read ten recent replies, count lines that add a fact) is cheap, needs no code change, and can be run before anything is touched. Every other option changes shipped files first and tests afterwards.
7. **Zero rollout surface.** No file edit, no user affected, no `make sync-dev` drift risk, no test-file churn, no hook-removal risk.
8. **Nothing in the evidence shows harm from the duplicate.** F12 shows Ponytail helps on its own (at full); F7 and F8 show Pragmatic's ladder predates it. No fact says the pair performs worse than either alone. A change needs a demonstrated problem; the one demonstrated problem (F11) is cosmetic.

## Weaknesses identified in other variants

**V2**
1. **Its duplicate is the wrong block (X-010).** V2 R-2 says "the ladder block is 3,260 B (815 tokens) and is the duplicate", but turning Ponytail off removes Ponytail's 730 tokens and leaves the 815-token block in place. The R-2 text describes V4's cut, not V2's.
2. **The 1,260 is not all V2's to claim (X-015).** F2: `PONYTAIL_MAP=0` switches the 530-token map off without disabling Ponytail. Only 730 tokens depend on the on/off decision.
3. **Its "lost" list omits the closing line (X-016)**, which is the thing V2 itself cites as the clash it removes (F11, F9).
4. **The F13 argument is an extrapolation (X-020).** F13 measured gpt-5.4-mini and gpt-5.5; the defaults list other GPT-class ids. It is hedged ("may be negative"), so it is a weak point, not a false one.
5. **"Existing users keep `true`" means V2's rollout does not do what its Position says** for every current workspace.

**V3**
1. **Gross saving presented as net (X-013, C-014).** No replacement style is named or costed; the "largest saving of the four options" assumes the replacement is free.
2. **"Pragmatic has no measurement" is unsourced (X-012)** and carries the recommendation. The existence of `tests/commands/test_pragmatic_plain_english.py` and the sweep dependence (F10) shows Pragmatic's rules are enforced and relied on, even if their value was never benchmarked.
3. **It uses -45% / -26% for Ponytail without the caveat (X-005)** while criticising Pragmatic for lacking measurement. Lite is unmeasured (F12 and facts.md).
4. **It proposes to drop the owner-facing communication contract (plain-English rules, DONE / NEXT table, F10)** for an unnamed style, with unscoped edits to "the 19 files" (X-014). Naming is not dependence (A-009), but the sweep exception and the plain-English test are named dependants V3 itself admits.
5. **Word-count mix-up (X-011, X-021).** "490 words" is the full-level count; lite is 505. Low severity, but it shows the "same ground" claim is not carefully matched.

**V4**
1. **False comparison with B (X-006).** "No larger than option B": per subagent V4 saves 815 against B's 730; per session start V4 saves 445 tokens less than B's 1,260.
2. **Self-contradiction on loss (X-007).** Cost: "no capability is lost". R-3: "If Ponytail is off ... the session has no ladder at all."
3. **Overclaims duplication of safety rules (X-008).** F8 matches 12 of 16 lines; I verified that lines 156, 168 and 178 have no confirmed counterpart in Ponytail's list, and Pragmatic's line 185 lacks the hardware-calibration clause, so the two "never simplify" lists differ in both directions.
4. **New coupling (S-011).** Pragmatic is IronClaude-owned and tested; it would depend on an external plugin that a user can disable (F14). The failure case is a quality drop with no signal.
5. **Unsupported upkeep claim (X-018).** "Pinned and maintained upstream" is not in facts.md. `installed_plugins.json` shows a versioned cache path (`.../ponytail/5.3.3`), which is consistent with a pin, but no pin policy was verified.
6. **Noisy check (X-019).** `grep -rn "ladder"` hits 23 test files and an unrelated "The ladder" retry concept in `WORKER-CONTRACT.md:194`; and `test_pragmatic_plain_english.py` does not contain the word (my grep returned no match), so the grep does not isolate the risk it names.
7. **Leaves the F11 clash untouched** and does not even mention it (C-008).

## Concessions (own weaknesses)

1. **"Nothing" lost is true, but it hides the opportunity cost.** Keeping both forgoes 730 to 1,545 tokens per subagent (Ponytail alone, or both blocks in the worst case) and 1,260 per session start. V1's R-3 should say that.
2. **"The saving from removing either side is small" is wrong as written (X-001).** Removing Pragmatic is about 8,580 tokens, which is large. The defensible claim is that the saving from removing Ponytail or from cutting the ladder block is small, and that Pragmatic's removal saves a lot but costs tested functions.
3. **"Lite was chosen to avoid a heavy second layer" is not in the facts (X-003).** F4 gives a date and a commit only, and F1 shows lite is not lighter in tokens. This sentence should be struck.
4. **"Reinforces the rule instead of fighting it" is asserted, not shown (X-004, A-011).** The F11 closing clash is real, and no evidence says repetition helps adherence.
5. **"Ponytail is about 8%" holds for subagents only (X-002).** At session start, with the map, Ponytail is 1,260 against 8,580 (about 12.8%).
6. **R-2 overstates the overlap (X-009).** 815 tokens is the whole block (ladder, root cause, guardrails, never-simplify). Only a share matches (F8), and that share was not measured.
7. **The R-4 check has no pass threshold and does not test the lite behaviour.** It reads ten replies for the clash only. It does not test whether lite plus Pragmatic changes code size or quality, and lite's saving is unverified (facts.md).
8. **It does not state that lite is unmeasured**, only that the benchmark had no output style.

## Response to contradictions that touch Variant 1

- **X-001 (size of saving from removing "either side"): ACCEPT.** The wording is wrong for Pragmatic. Corrected claim: removing Ponytail saves 730 (subagent) to 1,260 (session) and cutting the ladder saves 815; removing Pragmatic saves about 8,580 but breaks tested, depended-on rules (F10). The conclusion survives, the sentence does not.
- **X-002 (8% and 730 as "the overlap"): ACCEPT, in part.** 7.8% is right for subagents (730 / 9,310) and 12.8% at session start with the map. And 730 is Ponytail's whole rule text, of which only 12 of 16 lines overlap (F8). V1 should have written "at most 730".
- **X-003 (why lite was chosen): ACCEPT.** The rationale is not in the facts and lite is not lighter (F1: 14 tokens longer). Withdrawn.
- **X-004 (reinforce versus collide): ACCEPT, in part.** The collision on endings is real (F11). I rebut only the severity: the "Skipped:" line is one or two lines, and V2 offers no measurement that it hurts. "Reinforces" is withdrawn as unproven.
- **X-005 (benchmark applied to the installed config): REBUT in V1's favour.** V1 is the one variant that states the caveat correctly ("measured output saving of full ... no output style installed"). I concede only that V1 should also say lite is unmeasured.
- **X-007 / X-008 (is anything lost; safety duplicated): not about V1.** They support V1 because V1 is the only option where "nothing is lost" is true as written.
- **X-009 (whole block as duplicate): ACCEPT.** V1 R-2 shares the fault; V1 does not act on it, whereas V2 and V4 build their rollouts on it.
- **X-016 and S-005 ("Nothing" versus named losses): ACCEPT.** One word is too thin for R-3.

## Shared assumption responses

| id | ACCEPT / REJECT / QUALIFY | reason |
|---|---|---|
| A-001 | QUALIFY | Tokens are the only metric all four use, but the harm of a change (quality, adherence, breakage) is also unmeasured; that hurts the change options more than the baseline. Prompt caching could shrink the real cost of both blocks. |
| A-002 | QUALIFY | bytes / 4 is fine for 12-to-1 ratios (8,580 versus 730). It is not fine for 815 versus 730, an 85-token (12%) gap, which is inside the estimate's error. |
| A-003 | REJECT | The benchmark was `full`, no output style, Opus 5.5, vendor data (F12); lite and the pair are unmeasured, so it does not transfer. V1 does not rely on it. |
| A-005 | REJECT | Line overlap is not behavioural equivalence: lite's "Name the smaller option ... let the user pick" is softer than Pragmatic's "Stop at the first rung", and Pragmatic line 156 adds an explicit-requirements guard Ponytail lacks. |
| A-006 | QUALIFY | Not guaranteed (opt-out, F14). That is the reason to keep both: V1 still has a ladder if either side is missing. |
| A-007 | QUALIFY | The clash is real (F11) and V1's "cosmetic" is unmeasured; it should be checked, not assumed. |
| A-008 | REJECT | Lines 152-185 mix the ladder, root-cause, guardrails and never-simplify rules; lines 156, 168, 178 have no confirmed counterpart, and nobody mapped the block line by line. |
| A-009 | REJECT | 19 files naming the style is not 19 files depending on the ladder. `test_pragmatic_plain_english.py` does not contain "ladder" (grep returned none). The sweep exception (F10) is a different part of the file. |
| A-010 | REJECT | F13 shows a cost rise on OpenAI reasoning models and `modelSettings` lists GPT-class ids, so model independence is unproven. V1 does not assume it. |
| A-011 | QUALIFY | Untested in both directions. V1's "reinforces" has the same status as V2's "waste"; neither is evidence. |
| A-012 | QUALIFY | `installed_plugins.json` shows a versioned cache path (5.3.3), but no pin policy was verified. It matters most for V4, least for V1, which keeps its own copy. |

## Point judgments

Winner column: V1..V4 or none/unresolved. Confidence is 50-100. "Winner" means the variant whose treatment of the point is best supported, not the variant that wins the whole debate. I give points to other variants where they earn them.

| point | winner | conf | evidence |
|---|---|---|---|
| S-001 | none/unresolved | 90 | Labels only; no substance. |
| S-002 | none/unresolved | 90 | All four use the same R-1..R-5 skeleton. |
| S-003 | none/unresolved | 85 | Evidence bullet counts differ; no variant is wrong for citing fewer. |
| S-004 | V1 | 55 | Only V1 puts both "12 of 16" and 815 tokens in R-2, though it overstates the overlap (X-009). |
| S-005 | V3 | 65 | V3's R-3 names concrete dependants (sweep exception, 19 files, a test); V1's "Nothing" is too thin. |
| S-006 | V2 | 70 | Only V2 tags a claim UNVERIFIED; lite's saving really is unverified (facts.md). |
| S-007 | V3 | 60 | `uv run pytest tests/commands tests/skills -q` has a deterministic pass/fail; V1, V2 have no threshold; V4's grep is noisy (X-019). |
| S-008 | V2 | 60 | Names the key, the do-not-delete trap and the shipped-default versus existing-user split (verified at `user_settings_defaults.json:38`). |
| S-009 | V2 | 65 | Only V2 separates 730 per subagent from 1,260 per session; V1's 8% is subagent-only (X-002). |
| S-010 | V3 | 70 | "Largest saving of the four" is correct; V4's comparison to B is false (X-006). |
| S-011 | V1 | 70 | V1 adds no coupling; V4 makes Pragmatic depend on a user-disableable plugin. |
| S-012 | none/unresolved | 70 | A V3 gap (no replacement style named or costed), not a win for any other variant. |
| C-001 | V2 | 60 | Splits subagent versus session cost; V3's 8,580 is gross (X-013); V4's 815 is also gross. |
| C-002 | none/unresolved | 80 | 8% (V1) and 92% (V3) are the same subagent fact seen from either side; at session start the shares differ (X-002). |
| C-003 | V3 | 70 | Names what is lost in checkable terms (F10); V1 "Nothing" hides the forgone saving; V4's answer contradicts itself (X-007). |
| C-004 | V3 | 65 | Names `sc-sweep-protocol` and the plain-English test, though "names" is not "depends on" (A-009). |
| C-005 | V1 | 65 | V1 alone gives the token fact, the 14-token difference and the full-only benchmark caveat; nobody states the behaviour gap or that lite is unmeasured. |
| C-006 | V2 | 60 | Most precise mechanism with a verified key; V3 correctly adds the hook, V4 follows the `src/` then `make sync-dev` rule. |
| C-007 | V4 | 60 | Names the real invariant risk (opt-out, hook not running); V1's risk is milder but real; V3's breakage is real but it is a certain cost, not a risk. |
| C-008 | V2 | 65 | Treats the F11 clash as a reason to act; V1 calls it cosmetic without evidence; V3 and V4 ignore it. |
| C-009 | V1 | 65 | V1 states "of full" and "no output style"; V2 is close but says "the measured 45%" without "full"; V3 and V4 give no caveat (X-005). |
| C-010 | V2 | 70 | Only V2 uses F13; hedged, extrapolated from two model ids (X-020). |
| C-011 | none/unresolved | 75 | "Reinforces" versus "redundant" is untested (A-011). |
| C-012 | V1 | 60 | Keeping both is the only option with no single point of failure; of the single-source options Pragmatic (V2, IronClaude-owned, tested) is sturdier than Ponytail (V4, external). |
| C-013 | V2 | 65 | Names the user-versus-default distinction; V1's "nobody" is trivially true. |
| C-014 | none/unresolved | 70 | No variant nets what the removed text carried; V1 avoids the issue by changing nothing. |
| X-001 | V3 | 75 | V1's "small saving from removing either side" is wrong for Pragmatic (8,580); I accept. |
| X-002 | V2 | 70 | V1's 8% is subagent-only; with the map Ponytail is 12.8% at session start; V1's 730 is "at most", not exactly "the overlap". |
| X-003 | none/unresolved | 80 | V1's rationale is unsupported and lite is 14 tokens longer (F1); no other variant had to address it. |
| X-004 | V2 | 65 | The collision in endings is real (F11); V1's "reinforces" is unproven. |
| X-005 | V1 | 85 | Only V1 states "of full" and "no output style" (F12). V3 and V4 cite -45% / -26% without it. |
| X-006 | V2 | 85 | V4 saves 85 more than B per subagent and 445 less per session start; "no larger than B" is false for subagents. |
| X-007 | V1 | 65 | V4's Cost and R-3 disagree; V1's "nothing lost" is the only consistent claim. |
| X-008 | V1 | 65 | Lines 156, 168, 178 of `pragmatic.md` have no confirmed Ponytail counterpart; V4's "nothing safety-related is lost" is over-claimed. V1 cuts nothing. |
| X-009 | V1 | 60 | V1 shares the over-statement but is the only one that does not build a rollout on it; V2 and V4 do. |
| X-010 | none/unresolved | 70 | V2's R-2 describes V4's cut; no other variant is helped by it. |
| X-011 | none/unresolved | 85 | A 490/505-word mix-up in V3; trivial. |
| X-012 | none/unresolved | 70 | V3's "no measurement" claim is unsourced; there are tests but no benchmark. |
| X-013 | none/unresolved | 70 | V3's saving is gross; V2 and V4 are also gross (C-014). |
| X-014 | V4 | 60 | V4 has one file, one `make sync-dev`, one PR; V3 mixes user-setting and source changes. |
| X-015 | none/unresolved | 75 | `PONYTAIL_MAP=0` is a separate lever no variant tests; it weakens V2's 1,260 claim. |
| X-016 | V1 | 60 | V1 loses nothing so it needs no list; V2 omits the closing line it cites as the clash. |
| X-017 | none/unresolved | 80 | V2's "repeats" versus 12 of 16; Low. |
| X-018 | none/unresolved | 60 | A versioned install path (5.3.3) is consistent with a pin, but no pin policy was verified. |
| X-019 | V3 | 65 | V4's grep hits 23 test files plus an unrelated "ladder"; `test_pragmatic_plain_english.py` has no match (checked); V3's pytest run is deterministic. |
| X-020 | V2 | 60 | The F13 point stands as a hedged risk; the extrapolation from two models is the weak part. |
| X-021 | none/unresolved | 85 | F5 word count is 63 words off; no variant's recommendation depends on it. |
| A-001 | none/unresolved | 70 | All four share it; a quality or caching view would help only the baseline. |
| A-002 | none/unresolved | 75 | Fine for ratios; unreliable for V4 versus V2 (815 versus 730). |
| A-003 | V1 | 75 | V1 alone does not lean on the benchmark for its recommendation. |
| A-004 | none/unresolved | 90 | Verified by F3, F6, `hooks.json:173` and the analyst's own start context. |
| A-005 | V1 | 60 | If overlap is not functional equivalence, removing either side removes something. |
| A-006 | V1 | 65 | V1 is the only option that holds whether or not Ponytail is on. |
| A-007 | none/unresolved | 65 | Only V1 and V2 take a position, with no measurement either way. |
| A-008 | V1 | 60 | V1 does not cut the block, so the line-mapping gap costs it nothing. |
| A-009 | none/unresolved | 60 | "Names" is not "depends on"; this weakens V3 and V4 more than V1, but V1 also cites the 19 files. |
| A-010 | V2 | 70 | Only V2 raises model dependence (F13). |
| A-011 | none/unresolved | 80 | Nobody tested adherence under duplicate rules. |
| A-012 | V1 | 55 | V1 does not depend on upstream stability: Pragmatic still holds the ladder if the plugin changes. |

## Bottom line

After weighing the contradictions I still think V1 is best overall, with a narrower claim than its original text. On the evidence in facts.md, the options that change something save between 730 and 8,580 tokens per subagent, and none shows that the duplicate hurts. Two of them (V2, V3) give up a capability, and V4 adds a coupling plus two self-inconsistencies (X-006, X-007). V1's weaknesses are wording errors (X-001, X-003, X-004, X-002, X-009) that I accept, not a flaw in the choice. V2 is the strongest challenger, because of F11, F13 and its honesty about what is unmeasured. A cheap follow-up that keeps V1 intact is the unclaimed lever in F2 (`PONYTAIL_MAP=0` saves 530 tokens without turning Ponytail off), and V1's check should be extended to compare lite plus Pragmatic against Pragmatic alone on a few small coding tasks.

Scores (0-100, overall merit on the evidence in this round):

| variant | score | reason |
|---|---|---|
| V1 (keep both) | 70 | Zero risk and correct benchmark caveat; loses points for the opportunity cost, the unsupported "lite chosen" and "reinforces" claims, and a thin R-3. |
| V2 (Ponytail off) | 58 | Best use of F11, F13 and the UNVERIFIED tag, and a precise rollout; loses points for citing the wrong block (X-010), the map over-attribution (X-015), and giving up measured and unmeasured capabilities. |
| V3 (Pragmatic off) | 20 | Largest saving, honest about dependants; but it is a gross figure, names no replacement, breaks tested rules, and uses the benchmark without the caveat. |
| V4 (cut the ladder) | 52 | Only variant that removes the duplicate itself and names the coupling risk; loses points for the false "no larger than B", the "no capability lost" contradiction, the overclaimed safety duplication and the noisy check. |
