# Adversarial Debate Transcript

## Metadata

- Generated: 2026-12-08T18:37:39
- Depth: quick (Round 1 only; Round 2, Round 2.5 invariant probe and Round 3 skipped by the depth rule)
- Rounds completed: 1 (parallel advocate statements) plus 0 forced rounds (all three taxonomy levels covered)
- Convergence achieved: 69% (41 of 59 diff points with a unanimous or at-least-2/3 winner, counting 'no variant is right' as an outcome)
- Convergence threshold: 80% (default)
- Focus areas: all
- Advocate count: 4 (one per variant; no model override, persona analyzer, architect, performance, refactoring)
- Diff points debated: 59 (S 12, C 14, X 21, A 12). Taxonomy: L1 9, L2 27, L3 23; every level had judged points, so the taxonomy coverage gate passed.
- Failures: none. Omissions: none (all four advocates answered all 11 promoted shared assumptions and all 59 points).

## Round 1: Advocate Statements

Full statements, unedited, from the four advocate files in this folder.

### Variant 1 Advocate (keep both as is), source: round1-v1-advocate.md

Persona: analyzer. Depth: quick, Round 1 only. Sources read: facts.md, diff-analysis.md, variant-1..4-original.md. Read-only spot checks: `pragmatic.md` lines 148-190, `user_settings_defaults.json` head, `installed_plugins.json`, grep of `test_pragmatic_plain_english.py` for "ladder".

### Position summary

Keep both as they are. The only thing on the table is a duplicate worth at most about 730 tokens (Ponytail) or 815 tokens (Pragmatic's ladder block) in a roughly 9,310-token per-subagent style load (F6), and every way of collecting it either loses a measured or tested capability (V2, V3) or adds a new failure mode and rests on a wrong comparison (V4). No variant has shown that the duplicate does harm, so the do-nothing baseline is the only option whose downside is zero by construction.

### Steelman of each opposing variant

**V2 (turn Ponytail off).** Strongest version: Pragmatic has carried the ladder since 2026-09-27 (F7), so for Claude Code's coding work Ponytail is mostly a second copy. It costs 730 tokens per subagent and 1,260 per session start with the map (F1, F2), it clashes with Pragmatic on how a reply ends (F11), its vendor benchmark never ran with an output style (F12), and its saving reverses on OpenAI reasoning models (F13) while IronClaude lists GPT-class models. V2 is also the only variant that tags a claim UNVERIFIED and the only one that names the session-start versus subagent split (U-004, U-006). What it gets right: nobody has measured Ponytail on top of Pragmatic, and the clash is real. Its rollout is the most precise (key name, "do not delete the key", shipped default versus existing users, U-005, verified at `user_settings_defaults.json:38`).

**V3 (turn Pragmatic off).** Strongest version: Pragmatic is 92% of the style tokens in every subagent (F6) and about 8,580 tokens in the main session. If any option is a real saving, it is this one, by an order of magnitude. V3 is also the only variant that notices that changing `outputStyle` alone is not enough because `hooks.json:173` still injects the file into subagents (U-007, F14), and the only one that names a bounded, executable breakage check (U-008). What it gets right: size matters, and a process-heavy global style could in principle move into the skills that use it (U-009).

**V4 (keep both, cut Pragmatic's duplicate ladder).** Strongest version: do the cut that removes duplicate meaning without removing any user-facing capability, in the one file IronClaude owns, with a normal PR path (`make sync-dev`, U-011), saving 815 tokens in every Pragmatic injection including subagents. V4 is the only variant that names the coupling invariant it puts at risk (U-012: opt-out or a non-running hook leaves no ladder). What it gets right: it is the only option that attacks the duplicate itself rather than a whole file.

### Strengths claimed

1. **The duplicate is small against what is at stake.** Ponytail is 730 of about 9,310 style tokens per subagent (7.8%, F1, F6). The whole 815-token ladder block is 9.5% of Pragmatic (F7). Even the best case for any dedup option is under 10% of the load, and it is a gross figure (C-014): none of V2, V3, V4 nets out what the removed text carried.
2. **Each file carries things the other cannot replace (F9, F10).** Ponytail alone: levels, the map, review/audit/debt/gain skills, badge, `shortcut:` comment form, the required closing line. Pragmatic alone: about 90% of its file, with 19 or more IronClaude files naming it, including `sc-sweep-protocol/SKILL.md` which relies on the sweep exception defined in `pragmatic.md`. Keeping both is the only option that loses none of this.
3. **The overlap is not functional redundancy.** F8 gives 2-4% word-for-word overlap and 12 of 16 lines of semantic overlap, not 16 of 16. I read `pragmatic.md:152-185` directly. Pragmatic's block holds things Ponytail's text does not carry in the same form: line 156 ("does not override explicit requirements, authorize partial work, or replace understanding the system"), line 168 ("If two rungs fully satisfy the requirement, take the higher one"), line 178 ("Optimize for the developer who must understand it during an incident"). Ponytail has things Pragmatic lacks (hardware calibration in "never cut", the `shortcut:` form, the closing line). Cutting either side removes non-duplicate content.
4. **V1 is the only variant that states the benchmark caveat correctly (X-005).** Its Cost section says the 45% output saving is "of full" and that "that benchmark had no output style installed (F12)". V3 and V4 cite -45% / -26% as support for keeping Ponytail at lite with no caveat.
5. **V1 is robust to the facts nobody can verify.** If Ponytail is off for a user (F14), Pragmatic's ladder still applies. If Pragmatic is swapped, Ponytail still applies. V4's option alone converts the first case into "no ladder at all" (V4 R-3).
6. **The risk V1 carries is cosmetic and cheaply checkable.** F11: a table and then a "Skipped:" line. V1's check (read ten recent replies, count lines that add a fact) is cheap, needs no code change, and can be run before anything is touched. Every other option changes shipped files first and tests afterwards.
7. **Zero rollout surface.** No file edit, no user affected, no `make sync-dev` drift risk, no test-file churn, no hook-removal risk.
8. **Nothing in the evidence shows harm from the duplicate.** F12 shows Ponytail helps on its own (at full); F7 and F8 show Pragmatic's ladder predates it. No fact says the pair performs worse than either alone. A change needs a demonstrated problem; the one demonstrated problem (F11) is cosmetic.

### Weaknesses identified in other variants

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

### Concessions (own weaknesses)

1. **"Nothing" lost is true, but it hides the opportunity cost.** Keeping both forgoes 730 to 1,545 tokens per subagent (Ponytail alone, or both blocks in the worst case) and 1,260 per session start. V1's R-3 should say that.
2. **"The saving from removing either side is small" is wrong as written (X-001).** Removing Pragmatic is about 8,580 tokens, which is large. The defensible claim is that the saving from removing Ponytail or from cutting the ladder block is small, and that Pragmatic's removal saves a lot but costs tested functions.
3. **"Lite was chosen to avoid a heavy second layer" is not in the facts (X-003).** F4 gives a date and a commit only, and F1 shows lite is not lighter in tokens. This sentence should be struck.
4. **"Reinforces the rule instead of fighting it" is asserted, not shown (X-004, A-011).** The F11 closing clash is real, and no evidence says repetition helps adherence.
5. **"Ponytail is about 8%" holds for subagents only (X-002).** At session start, with the map, Ponytail is 1,260 against 8,580 (about 12.8%).
6. **R-2 overstates the overlap (X-009).** 815 tokens is the whole block (ladder, root cause, guardrails, never-simplify). Only a share matches (F8), and that share was not measured.
7. **The R-4 check has no pass threshold and does not test the lite behaviour.** It reads ten replies for the clash only. It does not test whether lite plus Pragmatic changes code size or quality, and lite's saving is unverified (facts.md).
8. **It does not state that lite is unmeasured**, only that the benchmark had no output style.

### Response to contradictions that touch Variant 1

- **X-001 (size of saving from removing "either side"): ACCEPT.** The wording is wrong for Pragmatic. Corrected claim: removing Ponytail saves 730 (subagent) to 1,260 (session) and cutting the ladder saves 815; removing Pragmatic saves about 8,580 but breaks tested, depended-on rules (F10). The conclusion survives, the sentence does not.
- **X-002 (8% and 730 as "the overlap"): ACCEPT, in part.** 7.8% is right for subagents (730 / 9,310) and 12.8% at session start with the map. And 730 is Ponytail's whole rule text, of which only 12 of 16 lines overlap (F8). V1 should have written "at most 730".
- **X-003 (why lite was chosen): ACCEPT.** The rationale is not in the facts and lite is not lighter (F1: 14 tokens longer). Withdrawn.
- **X-004 (reinforce versus collide): ACCEPT, in part.** The collision on endings is real (F11). I rebut only the severity: the "Skipped:" line is one or two lines, and V2 offers no measurement that it hurts. "Reinforces" is withdrawn as unproven.
- **X-005 (benchmark applied to the installed config): REBUT in V1's favour.** V1 is the one variant that states the caveat correctly ("measured output saving of full ... no output style installed"). I concede only that V1 should also say lite is unmeasured.
- **X-007 / X-008 (is anything lost; safety duplicated): not about V1.** They support V1 because V1 is the only option where "nothing is lost" is true as written.
- **X-009 (whole block as duplicate): ACCEPT.** V1 R-2 shares the fault; V1 does not act on it, whereas V2 and V4 build their rollouts on it.
- **X-016 and S-005 ("Nothing" versus named losses): ACCEPT.** One word is too thin for R-3.

### Shared assumption responses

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

### Point judgments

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

### Bottom line

After weighing the contradictions I still think V1 is best overall, with a narrower claim than its original text. On the evidence in facts.md, the options that change something save between 730 and 8,580 tokens per subagent, and none shows that the duplicate hurts. Two of them (V2, V3) give up a capability, and V4 adds a coupling plus two self-inconsistencies (X-006, X-007). V1's weaknesses are wording errors (X-001, X-003, X-004, X-002, X-009) that I accept, not a flaw in the choice. V2 is the strongest challenger, because of F11, F13 and its honesty about what is unmeasured. A cheap follow-up that keeps V1 intact is the unclaimed lever in F2 (`PONYTAIL_MAP=0` saves 530 tokens without turning Ponytail off), and V1's check should be extended to compare lite plus Pragmatic against Pragmatic alone on a few small coding tasks.

Scores (0-100, overall merit on the evidence in this round):

| variant | score | reason |
|---|---|---|
| V1 (keep both) | 70 | Zero risk and correct benchmark caveat; loses points for the opportunity cost, the unsupported "lite chosen" and "reinforces" claims, and a thin R-3. |
| V2 (Ponytail off) | 58 | Best use of F11, F13 and the UNVERIFIED tag, and a precise rollout; loses points for citing the wrong block (X-010), the map over-attribution (X-015), and giving up measured and unmeasured capabilities. |
| V3 (Pragmatic off) | 20 | Largest saving, honest about dependants; but it is a gross figure, names no replacement, breaks tested rules, and uses the benchmark without the caveat. |
| V4 (cut the ladder) | 52 | Only variant that removes the duplicate itself and names the coupling risk; loses points for the false "no larger than B", the "no capability lost" contradiction, the overclaimed safety duplication and the noisy check. |

### Variant 2 Advocate (turn Ponytail off), source: round1-v2-advocate.md

Persona: architect. Depth: quick. Round 1 only.

### Position summary

Pragmatic is the hub that IronClaude depends on (F10); Ponytail is an optional external leaf that nothing in `src/` needs. Turning the leaf off is the one option that cuts tokens (730 per subagent, F1/F6), removes the F11 clash and adds no new coupling, and it is a reversible one-key change that the installer tests already treat as a supported choice. The saving is small, so the case rests on dependency direction and reversibility, not on the token number.

### Steelman of each opposing variant

**V1 (keep both).** Strongest form: nobody has measured harm from the overlap, Ponytail is only about 8% of subagent style tokens (F6), it carries things Pragmatic lacks (map, review/audit skills, closing "skipped" line, F9), and the repeated ladder may even help adherence (A-011 is untested both ways). When cost is small and evidence is thin, the do-nothing baseline has zero rollout risk. V1 is also the only variant that states the F12 caveat cleanly ("measured output saving of full ... no output style installed"). What it gets right: the saving from dropping Ponytail really is small, and V1's R-4 check is the cheapest in the set.

Critique: V1 contradicts itself on magnitude (X-001): "removing either side is small" sits next to its own 8,580-token Pragmatic figure. "Reinforces the rule" has no evidence, while the F11 clash is real and V1 itself describes it ("a table and then a 'Skipped:' line"). "Lite was chosen to avoid a heavy second layer" is not in facts.md (X-003), and F1 shows lite is the same text, 14 tokens longer, so lite is not lighter. "Lost: Nothing" is true of any no-op and does not answer R-3 for a decision where Ponytail's marginal value is unmeasured. The cost is not zero: 730 tokens repeat in every subagent of a coordination-heavy fan-out (F3, F6).

**V3 (turn Pragmatic off).** Strongest form: Pragmatic is about 92% of the style tokens in every subagent (F6) and is a 34 KB mixed file (communication, delegation, artifacts, review grading) that could be split into the skills that use each part. Ponytail has a published benchmark (-45% output tokens, -26% cost, F12) and Pragmatic has none. V3 is the only variant that sees the SubagentStart hook trap (`hooks.json:173`, U-007) and the only one that names concrete dependants and an executable breakage check (U-008). What it gets right: it has by far the largest saving (S-010), and an architect should dislike a god-file.

Critique: the saving is gross, not net (X-013): no replacement style is named (S-012), and "no measurement" of Pragmatic (X-012) is unsourced and equally true of Ponytail on top of Pragmatic. The benchmark it leans on is `full`, no output style, Opus, code tasks (F12), while IronClaude runs lite on mostly coordination and prose. What V3 removes is not a preference but policy. I read `pragmatic.md:22-25`: the sweep chat-summary exception is defined there, `sc-sweep-protocol` depends on it, and tests pin the plain-English rules. V3's own R-3 and R-4 list those breakages. The blast radius is 19+ files and a hook, against one settings key for V2. It also makes Ponytail the only holder of engineering rules, and Ponytail is the external, user-disableable copy.

**V4 (cut Pragmatic's ladder block).** Strongest form: remove the duplicate at its source, keep Ponytail's extras (map, skills, closing line), follow the repo rule (edit `src/`, `make sync-dev`, PR), and save about 815 tokens in every Pragmatic injection with no change for workers. V4 is the only variant to name the residual failure mode of its own design (U-012). A new point in V4's favour that I verified: the plugin really is pinned (`user_settings_defaults.json:63-68`, "Ponytail v5.3.3, pinned by IronClaude", and `tests/cli/test_install_user_setup.py:111` pins a SHA), so X-018 is largely rebutted for "pinned". Drift risk is lower than the diff analysis assumed.

Critique: V4 inverts the dependency direction (S-011). The IronClaude-owned hub would rely on an external plugin for the ladder, and opt-out of that plugin is a first-class, tested path (`test_settings_defaults_keep_user_ponytail_choices`, lines 239-253; old opt-out carry at line 256). V4's own R-3 admits "no ladder at all" when Ponytail is off, contradicting its Cost line "no capability is lost" (X-007). Its "no larger than option B" is false per subagent (815 vs 730, X-006). It also downgrades rule strength: after the cut the only ladder is Ponytail lite, "Build what was asked. Name the smaller option in one line and let the user pick" (F1 table row), which is softer than `pragmatic.md:158-168` ("Stop at the first rung ... If two rungs fully satisfy the requirement, take the higher one"). V4 leaves the F11 clash untouched. And `pragmatic.md:152-185` is not a pure duplicate (X-008, X-009: the matched share is 12 of 16 lines, the rest unmeasured).

### Strengths claimed

1. **Dependency direction is right.** Pragmatic has 19+ dependants including the sweep exception at `pragmatic.md:23` and `test_pragmatic_plain_english.py` (F10). Ponytail has none that need it: `src/superclaude/skills/sc-implement-protocol/refs/qa.md:91` says "The protocol never invokes the `ponytail-review` plugin, so its absence changes nothing", and `tests/skills/test_implement_severity_static.py:149` pins that sentence. The other `src/` hits are installer config and `# ponytail:` plain comments in two shell scripts. Removing the leaf cannot break a consumer.
2. **Smallest blast radius with a real saving.** V2 is the only option that cuts tokens by flipping one key (`"ponytail@ironclaude": false`, F14) with no edit to a 34 KB shared file. It saves about 730 tokens per subagent and about 1,260 per session start (F1, F2, with the map caveat conceded below).
3. **Opt-out is a supported, tested path.** `test_settings_defaults_keep_user_ponytail_choices` (lines 239-253) asserts a user's `false` survives an install, and a test at line 256 carries an old opt-out forward. V2 uses a path the installer already guarantees.
4. **Reversible.** A reverse flip restores everything. V3 and V4 edit shared source and need a revert PR across tests.
5. **Removes the F11 clash and the double ladder with no new rule.** Pragmatic keeps the ladder at full strength (`pragmatic.md:152-185`), including the shortcut-ceiling rule at line 181 ("document the ceiling and the concrete condition that would justify replacing it"), which is the substance of Ponytail's `shortcut:` form. So V2's real loss in R-3 is smaller than listed: the exact format, the map, the levels and four skills.
6. **Honest about evidence.** V2 is the only variant that marks a claim UNVERIFIED (U-006) and says nobody has measured Ponytail on top of Pragmatic. It is also the only one that raises model dependence (F13, U-003).
7. **Single owner of engineering rules.** Pragmatic is in the IronClaude repo, tested and versioned with it. At lite Ponytail is the softer copy of the same ladder, so Pragmatic loses nothing by being the sole source.
8. **Makes the lite-versus-full question moot** (F1: same text, lite 14 tokens longer, and neither level's saving is measured with Pragmatic installed). A question no one can answer is removed rather than argued.

### Weaknesses identified in other variants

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

### Concessions (own weaknesses)

1. **Small saving.** 730 tokens per subagent is about 8% of the style overhead (F6). V2 does not make the system cheap; V3 would. I claim V2 on risk and structure, not on size.
2. **R-2 points at the wrong block (X-010).** "The ladder block is 3,260 B (815 tokens) and is the duplicate" describes V4's cut. Under V2 that block stays. The V2-relevant overlap is F8: 12 of 16 Ponytail lines, with an unmeasured unique remainder.
3. **The 1,260 figure is partly separable (X-015).** `PONYTAIL_MAP=0` (F2) drops the 530-token map without disabling Ponytail. Only 730 tokens depend on V2's decision. That also exposes an option nobody proposed: keep Ponytail and switch the map off (saves 530 at session start only). It is not in the debate and I do not score it, but I admit V2's number is inflated.
4. **R-3 omits the closing line and "comment only the why" (X-016), and "repeats" overstates (X-017).** The four unmatched Ponytail lines are real loss.
5. **"Gives up the measured 45%" is loose (X-005).** The 45% was measured at `full`, no style, Opus, code tasks (F12). V2 hedged with UNVERIFIED but the phrasing should say "the vendor-measured saving of full".
6. **Shipped-default rollout is incomplete.** I read `tests/cli/test_install_user_setup.py:119,130,191,197`: they assert `ponytail@ironclaude` is `true` and `PONYTAIL_DEFAULT_MODE` is `lite`. Flipping `user_settings_defaults.json` needs those tests edited, which V2 does not say. A pure user-level opt-out needs no source edit, and the key stays in the pinned catalog.
7. **The R-4 check is weak.** Three tasks, no pass threshold, noisy. It is cheap because the change is reversible, but it is not evidence.
8. **The F11 clash is an aesthetic cost until shown otherwise.** I have no data that it costs the owner anything beyond a few lines.
9. **V2 loses a possible upside** (the code-size saving, the review/audit skills) that is unmeasured in this setting either way.

### Response to contradictions that touch Variant 2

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

### Shared assumption responses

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

### Point judgments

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

### Bottom line

V2 is best overall, with V1 a close second. All four options save little except V3, and V3's saving is gross and buys the largest blast radius (hub removal, a hook, 19+ files, a skill that depends on a Pragmatic exception). V4 is a clever cut but couples the IronClaude hub to an optional external plugin, contradicts itself on capability loss, and weakens the rule to lite wording. V1 is a safe baseline but pays 730 tokens for a layer whose marginal value over Pragmatic is unmeasured and which causes the F11 clash. V2 removes the optional leaf, keeps the dependable hub, and uses an installer-tested opt-out, and the change can be reversed with one key. Before rollout, fix the three concessions: R-2 wording, the map lever and the shipped-default test edits (do a user-level flip first).

Scores (0-100):

- V1 (keep both): 64
- V2 (Ponytail off): 72
- V3 (Pragmatic off): 38
- V4 (cut Pragmatic's ladder): 55

### Variant 3 Advocate (turn Pragmatic off), source: round1-v3-advocate.md

Persona: performance. Depth: quick, Round 1 only.

### Position summary

On efficiency, V3 is the only option that touches the real cost: Pragmatic is about 8,580 tokens, injected whole into every subagent (F5, F6; I confirmed `pragmatic-subagent.js` reads the whole file and my own start context carried it), against 730 for Ponytail and 815 for the ladder block. As written, though, V3 is not shippable: its saving is gross, it names no replacement, and it breaks pinned tests and owner-facing rules. The part of V3 worth keeping is its rollout step 2 (stop the per-subagent injection), which is where the cost is multiplied.

### Steelman of each opposing variant

**V1 (keep both).** Strongest version: nothing is measured on the combined setup (F12), the ladder has coexisted with Ponytail since 2026-11-04, and the two files reinforce each other. Any change trades a known, working setup for an unmeasured one, and the cheapest control is to read ten replies and count whether "Skipped:" ever adds a fact. It also carries the one correct benchmark caveat ("that benchmark had no output style installed", F12). What it gets right: risk-free, and honest that nobody has data that justifies a change. Critique: it asserts "the saving from removing either side is small" while printing 8,580 tokens in the same paragraph (X-001), it says reinforcement without evidence (X-004, A-011), and "lite was chosen to avoid a heavy second layer" is not in facts.md and is contradicted by F1 (lite is 14 tokens longer than full, X-003). A do-nothing option cannot answer the question asked, which is whether the overlap is worth its cost.

**V2 (turn Ponytail off).** Strongest version: Pragmatic is the file the rest of IronClaude depends on (F10), Ponytail repeats 12 of 16 rule lines (F8), Ponytail's own benchmark has no output style and reversed sign on OpenAI reasoning models (F12, F13), the two disagree on how a reply ends (F11), and the only thing lost is optional tooling (F9). It is the most careful variant on evidence: the only one that tags a claim UNVERIFIED, separates session-start (1,260) from subagent (730) cost, and spells out the `enabledPlugins` trap (F14). What it gets right: low blast radius, one key. Critique: it removes the smallest piece (730 of about 9,310 subagent tokens, 7.8%) and leaves 8,580 in place; R-2 describes the 815-token Pragmatic block, which V2 does not remove (X-010); 530 of its 1,260 is the map, which `PONYTAIL_MAP=0` removes without disabling Ponytail (X-015, F2); and its Lost list omits the closing line that is its own reason for acting (X-016).

**V4 (keep both, cut Pragmatic's ladder).** Strongest version: a surgical, repo-conformant change (edit `src/`, `make sync-dev`, PR), no user-visible capability class removed, no owner rule touched, saves 815 tokens in the main session and in every subagent, and it names the exact failure it creates (Ponytail opt-out, U-012). What it gets right: it is the only hybrid that cuts something without gambling the communication contract. Critique: "no larger than option B" is false per subagent, 815 against 730 (X-006); "no capability is lost" contradicts its own R-3 (X-007); it claims nothing safety-related is lost although `pragmatic.md` lines 156, 168 and 178 have no mapped Ponytail counterpart (X-008); it makes an IronClaude-owned style depend on an external plugin that a user can disable (S-011); its 815 is about 8.8% of the subagent injection, so it leaves 92% of the cost untouched; and "pinned and maintained upstream" is not in facts.md (X-018).

### Strengths claimed

1. **It targets the cost that matters.** Pragmatic is about 92% of the style tokens in every subagent (F6) and 34,310 B against Ponytail's 2,916 B (F1, F5). V1, V2 and V4 move 730 to 815 tokens; V3 is an order of magnitude larger (about 8,580). Ranking by size is robust to the bytes/4 error (A-002) because the ratio is roughly 10 to 1.
2. **The saving is paid N times.** The SubagentStart hook (`hooks.json:173`, `pragmatic-subagent.js`, which strips the front matter and injects the entire file as `additionalContext`) fires for every subagent. Any fan-out, such as this four-advocate debate, a Tier-2 reflect or a sweep, multiplies the 8,580. Only V3 addresses the multiplier at its source; U-007 records that V3 alone noticed that switching the style is not enough without removing this hook.
3. **Best-evidenced rules win by default.** Ponytail has a published result (output tokens -45%, cost -26%, F12). Pragmatic has no result I could find in facts.md. (Caveat conceded below: the Ponytail number is at `full`, without an output style, vendor data.)
4. **Removes the reply-ending clash (F11) and the double ladder** without having to decide which lines of the 815-token block are duplicated (A-008, X-009). V1, V2 and V4 all have to assume the block equals the duplicate; V3 does not.
5. **Output tokens as well as input.** Pragmatic requires a DONE / NEXT table on every response (`pragmatic.md:22`) plus a recommended action (`:21`). That is recurring output, which is priced above input. Pragmatic also caps replies at about 10 short lines (`:29`), so the net is unmeasured; I claim only that no variant measured it (A-001).
6. **Concrete dependants and an executable check (U-008).** V3 is the only variant that names `sc-sweep-protocol`, the plain-English test and a command to list what breaks. I verified the footprint: `grep -rl pragmatic src tests` returns 19 non-cache files, `tests/commands/test_pragmatic_plain_english.py` pins the plain-English bullets in `pragmatic.md` byte for byte, and `tests/skills/test_review_severity_mapping.py` and `test_review_severity_rule.py` pin the S1-S5 review-severity bullets.

### Weaknesses identified in other variants

1. **V1 leaves the dominant cost alone and contradicts itself** (X-001): "the saving from removing either side is small" sits next to its own 8,580 figure. Its "reinforces" claim has no evidence (A-011). Its lite rationale is unsupported (X-003).
2. **V2 optimises the wrong 8%.** Turning Ponytail off removes 730 tokens per subagent and keeps 8,580. Its R-2 points at a block it does not remove (X-010). Its "1,260" mixes an on/off decision with a separate switch (X-015). It argues from "measured 45%" while admitting it is unmeasured on top of Pragmatic.
3. **V4 is the same size as V2 and adds coupling.** Per subagent it saves 815 against V2's 730, not "no larger" (X-006); it also makes Pragmatic rely on a user-disableable plugin for the only ladder (S-011), and removes a block whose duplicate share is unmeasured (X-008, X-009).
4. **All three assume the benchmark transfers** (X-005, A-003) or that saving is model independent (A-010). V3 shares the first error (see Concessions); V2 alone partly avoids it.
5. **None of V1, V2 or V4 states the multiplier.** They quote tokens "per subagent start" but never say that the subagent hook is the single mechanism that makes Pragmatic expensive (S-009).

### Concessions (own weaknesses)

1. **Gross, not net (X-013, C-014).** V3 names no replacement style and subtracts nothing. `src/superclaude/output-styles/` holds only `pragmatic.md`, so "lighter style" is an empty slot unless a Claude Code built-in is meant.
2. **Largest risk of the four.** Pragmatic is test-pinned (plain-English bullets; S1-S5 severity bullets), is the rule source for `sc-sweep-protocol`'s sweep exception, and carries the owner's communication contract (F10). Removing it fails tests and silently drops owner-mandated behaviour. That is a requirements conflict, not a tuning choice, and V3 treats it as a footnote.
3. **Input-side saving is probably smaller than 8,580.** facts.md has no prompt-caching data (A-001). A style in the system prompt is plausibly re-read from cache at a fraction of price on every turn, and subagents that share an identical prefix may hit cache too. I cannot quantify this, so "largest saving" is a token count, not a cost.
4. **Benchmark misuse (X-005, A-003).** I cited -45% / -26% without saying it is `full`, vendor data, no output style, Opus 5.5; lite is unmeasured and IronClaude runs lite. It is a weak reason to prefer Ponytail's rules.
5. **"Pragmatic has no measurement" is unsupported (X-012).** The repo records `modes` such as `["pragmatic", "ponytail"]` in issue-estimate records (`tests/skills/test_issue_estimate_record.py`), so a measurement path may exist; I did not check it.
6. **Smaller errors:** 490 words versus 505 (X-011), "another 4,900" words should be about 5,016 (X-021), and my rollout mixes a user key with source edits (X-014). "Updates to the 19 files" overstates, since naming is not depending (A-009), though several do depend on content as shown above.
7. **The hook removal also touches `src/superclaude/cli/install_hooks.py` and `tests/cli/test_install_hooks.py:100`**, which V3 did not list.

### Response to contradictions that touch Variant 3

- **X-001:** REBUT in V3's favour. 8,580 is not small; V1 contradicts itself.
- **X-005:** ACCEPT. V3 relied on the benchmark without the lite, no-style and vendor caveats.
- **X-011:** ACCEPT (Low). 490 words is full, 2,916 B is lite; I mixed them.
- **X-012:** ACCEPT. The claim is unsourced. Partly mitigated: facts.md does not show a measurement either way, and the modes field suggests one could be built, but I did not verify.
- **X-013:** ACCEPT. The saving is gross and no replacement is named.
- **X-014:** ACCEPT. The user-settings key and the source hook removal are different owners and should be separated.
- **X-021:** ACCEPT (Low). About 5,016 words, not 4,900; it does not change the argument.
- **X-009 / X-008** (not aimed at V3): V3 is immune because it does not depend on the block being the duplicate.

### Shared assumption responses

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

### Point judgments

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

### Bottom line

On the merits, V2 is the best-evidenced and lowest-regret option today, and I do not defend V3 as written: its saving is gross, it breaks pinned tests and owner rules, and it names no replacement. What V3 gets right is where the cost sits. The one move I would take from V3 into a follow-up is its rollout step 2: stop injecting the full 8,580-token style into every subagent via `hooks.json:173`, and keep the style in the main session. That targets the multiplied cost without removing the owner's rules. Open items for that follow-up: confirm that subagent output never reaches the owner unfiltered, update `install_hooks.py` and `tests/cli/test_install_hooks.py:100`, and measure caching before claiming dollar savings.

Scores (0-100, risk-adjusted): V1 52, V2 66, V3 38, V4 58.

### Variant 4 Advocate (refactor Pragmatic), source: round1-v4-advocate.md

Persona: refactoring (remove duplication without losing behaviour). Depth: quick, Round 1 only. Written 2026-12-08.

Source checks I made (read-only, this round):
- `src/superclaude/output-styles/pragmatic.md` lines 145-193 read in full. The block is 152-185: intro (152-156), the 7 rungs (158-166), the reading paragraph (168), root-cause paragraph (172), six guardrail bullets (176-181), one never-simplify bullet (185).
- `src/superclaude/cli/user_settings_defaults.json` lines 58-75: Ponytail is declared "pinned by IronClaude" at `ref: v5.3.3`, `sha: 7801d061243d7b753bad0e0b3c057cd250b11755`. So the "pinned" half of V4's claim is verified. "Maintained upstream" is not verified.
- Case-sensitive grep over `src` and `tests` for the block's own phrases ("first rung", "Simplicity guardrails", "Root-cause fixes", "never be simplified", "The ladder"): hits are only `pragmatic.md` itself, `WORKER-CONTRACT.md`, `sc-implement-protocol/refs/retry.md` and `tests/cli/reflect/test_ensemble_fallback_engage.py`. The last three use "ladder" for an unrelated retry or fallback concept. `tests/commands/test_pragmatic_plain_english.py` has no "ladder" hit. No file I found quotes or depends on lines 152-185.

### Position summary

The cheapest honest fix for a duplicate is to delete one copy, not to delete the layer that carries it. Lines 152-185 of Pragmatic repeat, almost line for line, rules that the pinned Ponytail plugin already injects into the main session and every subagent. Cutting them (and leaving a short fallback stub, which I add as an amendment) saves about 725-815 tokens in every Pragmatic injection, removes no capability, touches one source file, and does not depend on the unmeasured lite benchmark.

### Steelman of each opposing variant

**V1 (keep both as is).** The strongest version: the only change that cannot regress anything. Nobody has measured the combination (F12 has no output style; lite was never measured), so any edit is a bet on an unmeasured system. Ponytail is only about 8% of subagent style tokens (F6), the two files overlap by 2-4% word for word (F8), and the one visible cost (F11) is a few lines per reply. It is also the only variant that states the benchmark caveat correctly: the 45% saving is "of full" and "had no output style installed". Repeating a rule in two places is also a plausible defence in depth if one copy is disabled. What V1 gets right: caution, the correct benchmark caveat, and that the Pragmatic file has a large unique part (F10).

**V2 (turn Ponytail off).** The strongest version: Ponytail is an external, user-disableable plugin; Pragmatic is the IronClaude-owned file that 19 files and tests depend on. Turning the external layer off removes the duplicate rules (12 of 16 lines, F8), removes the closing-line clash (F11), removes the cross-model cost risk (F13), removes a 730-token subagent injection and a 1,260-token session start (F1, F2), and gives the cleanest A/B experiment, because Ponytail has a documented off switch (F14). V2 also has the best epistemic hygiene: the only UNVERIFIED tag, and the only statement that "Nobody has measured it on top of Pragmatic". What V2 gets right: F11 and F13 are real, the benchmark does not transfer, and the owner-facing file should not depend on a plugin.

**V3 (turn Pragmatic off).** The strongest version: the only option whose saving is material. Pragmatic is about 92% of the style tokens in every subagent (F6) and about 8,580 tokens per injection; every other option changes the total by under 15%. Ponytail has published numbers (F12) and Pragmatic has none. Much of Pragmatic is process text that could live in the skills that use it (F10). V3 also alone notices that changing `outputStyle` is not enough because `hooks.json:173` still injects the file into subagents (F14, verified), and it alone names concrete dependants and an executable breakage check. What V3 gets right: size, the hook trap, and the dependants list.

### Strengths claimed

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

### Weaknesses identified in other variants

1. **V1 contradicts itself on size (X-001).** "The saving from removing either side is small" sits beside its own 8,580-token figure. Removing Pragmatic is not small, and removing the 815-token duplicate is not nothing. "Keeping everything costs nothing new" is true only for new spend; the 815 tokens are paid again at every subagent start, forever.
2. **V1's "reinforces the rule" has no evidence (A-011, X-004).** The same page that says "reinforces" also lists the closing-line clash (F11), which is a case where two copies of style rules fight. The better-supported reading of F11 is that two overlapping style layers are not free.
3. **V1's rationale for lite is unsupported (X-003).** "Lite was chosen to avoid a heavy second layer" is not in facts.md; F1 says lite is 14 tokens longer than full and sends the same text.
4. **V2's R-2 points at the wrong block (X-010).** Turning Ponytail off removes Ponytail's 730 tokens; the 815-token block it names as "the duplicate" stays in Pragmatic. V2 therefore removes the copy that is pinned, measured and carries the tooling, and keeps the copy that is neither.
5. **V2 loses real capability to save about what V4 saves.** Of the 1,260 it claims at session start, 530 is the map, which `PONYTAIL_MAP=0` can drop without disabling Ponytail (X-015); the decision-dependent part is 730 per start, about the same as V4's 725-815. For that, V2 gives up F9 items and splits the rollout (existing users keep `true`).
6. **V2 extrapolates F13 (X-020).** The measured models are gpt-5.4-mini and gpt-5.5; the defaults list `gpt-6-sol` and others. It is hedged ("may"), so weak rather than false, but it is a reason to qualify, not to remove.
7. **V3's saving is gross (X-013, C-014).** "Another output style" is not named and its cost is not subtracted. "Pragmatic has no measurement" is asserted without a source (X-012). The rollout mixes a user-settings key with a source edit (X-014), and "updates to the 19 files" assumes naming means depending (A-009), which my grep does not support for the ladder block, though it may for other parts of the file.
8. **V3 puts the owner-facing rules at risk for a saving that V4 mostly captures.** Of V3's 8,580 tokens, the engineering part (the block) is 815. The remaining 7,700 are the plain-English, table, sweep and decision rules that tests and skills use (F10). V4 takes the part that is duplicated and leaves the part that is not.
9. **V3's rollout is incomplete in the other direction.** It removes the hook entry for all subagents, so every subagent also loses the process and evidence rules (F10) that `sc-sweep-protocol` and review skills rely on; none of that is netted.

### Concessions (own weaknesses)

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

### Response to contradictions that touch Variant 4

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

### Shared assumption responses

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

### Point judgments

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

### Bottom line

V4 as written is not yet best: its Cost line is wrong against B (X-006), its Cost and Lost sections disagree (X-007), it sells a benchmark it does not need, and it cuts one sentence (line 178) that has no twin. V4 amended (replace 152-185 with a 60-word fallback stub, drop the benchmark claim, run V2's three-task check plus pytest) is the best of the four. It captures about as many tokens as V2 per subagent (about 725 against 730), loses no capability, has the smallest blast radius, and is the only option that stays correct if the benchmark, the model mix or the lite setting turn out differently than assumed. V1 is the safe fallback if the owner will not accept an unmeasured edit. V2 is the right answer only if the owner values the F11 fix and the model-risk point over the map and skills. V3 is the largest saving by far, but it is gross, unpriced and breaks the owner-facing rules and their tests.

Scores (0-100):
- V1 (keep both as is): 60
- V2 (Ponytail off): 52
- V3 (Pragmatic off): 36
- V4 (refactor Pragmatic): 74 as written, 80 with the amendment

## Round 2: Rebuttals

Skipped: depth=quick.

## Round 3: Final Arguments

Skipped: depth=quick.

## Scoring Matrix

Winner = the variant named by the most advocates; 'none' means the advocates agreed the point is a factual correction or a shared gap that no variant owns. Confidence = mean of the confidences of the advocates who voted for the winner; 100 is never assigned; a unanimous point with no concession is capped at 95.

| Diff point | Level | Winner | Votes | Agreement | Confidence | Evidence summary |
|---|---|---|---|---|---|---|
| A-001 | L2 | none | 4/4 | unanimous | 71% | All four share it; a quality or caching view would help only the baseline. |
| A-002 | L1 | none | 4/4 | unanimous | 76% | Fine for ratios; unreliable for V4 versus V2 (815 versus 730). |
| A-003 | L3 | V1 | 2/4 | plurality | 78% | V1 alone does not lean on the benchmark for its recommendation. |
| A-004 | L2 | none | 4/4 | unanimous | 91% | Verified by F3, F6, `hooks.json:173` and the analyst's own start context. |
| A-005 | L3 | none | 3/4 | majority | 64% | Nobody tested behaviour; V2 depends on it least. |
| A-006 | L3 | V4 | 3/4 | majority | 64% | V4 alone names opt-out. |
| A-007 | L3 | V2 | 3/4 | majority | 64% | V2 alone treats the clash as relevant. |
| A-008 | L2 | none | 2/4 | plurality | 68% | No one maps block lines to Ponytail lines. |
| A-009 | L3 | V3 | 2/4 | plurality | 62% | V3 names the real dependants (sweep exception, plain-English test). |
| A-010 | L3 | V2 | 4/4 | unanimous | 72% | Only V2 raises model dependence (F13). |
| A-011 | L3 | none | 4/4 | unanimous | 71% | Nobody tested adherence under duplicate rules. |
| A-012 | L2 | V4 | 2/4 | plurality | 65% | V4 states the pin; verified in source. |
| C-001 | L2 | V2 | 4/4 | unanimous | 61% | Splits subagent versus session cost; V3's 8,580 is gross (X-013); V4's 815 is also gross. |
| C-002 | L1 | none | 3/4 | majority | 63% | 8% (V1) and 92% (V3) are the same subagent fact seen from either side; at session start the shares differ (X-002). |
| C-003 | L3 | V3 | 4/4 | unanimous | 63% | Names what is lost in checkable terms (F10); V1 "Nothing" hides the forgone saving; V4's answer contradicts itself (X-007). |
| C-004 | L3 | V3 | 4/4 | unanimous | 74% | Names `sc-sweep-protocol` and the plain-English test, though "names" is not "depends on" (A-009). |
| C-005 | L2 | V1 | 3/4 | majority | 63% | V1 alone gives the token fact, the 14-token difference and the full-only benchmark caveat; nobody states the behaviour gap or that lite is unmeasured. |
| C-006 | L2 | V2 | 3/4 | majority | 62% | Most precise mechanism with a verified key; V3 correctly adds the hook, V4 follows the `src/` then `make sync-dev` rule. |
| C-007 | L3 | V4 | 2/4 | plurality | 60% | Names the real invariant risk (opt-out, hook not running); V1's risk is milder but real; V3's breakage is real but it is a certain cost, not a risk. |
| C-008 | L3 | V2 | 4/4 | unanimous | 69% | Treats the F11 clash as a reason to act; V1 calls it cosmetic without evidence; V3 and V4 ignore it. |
| C-009 | L3 | V1 | 2/4 | plurality | 62% | V1 states "of full" and "no output style"; V2 is close but says "the measured 45%" without "full"; V3 and V4 give no caveat (X-005). |
| C-010 | L3 | V2 | 4/4 | unanimous | 66% | Only V2 uses F13; hedged, extrapolated from two model ids (X-020). |
| C-011 | L2 | none | 4/4 | unanimous | 61% | "Reinforces" versus "redundant" is untested (A-011). |
| C-012 | L2 | V1 | 1/4 | split | 60% | Keeping both is the only option with no single point of failure; of the single-source options Pragmatic (V2, IronClaude-owned, tested) is sturdier than Ponytail (V4, exte |
| C-013 | L2 | V2 | 3/4 | majority | 63% | Names the user-versus-default distinction; V1's "nobody" is trivially true. |
| C-014 | L2 | V2 | 3/4 | majority | 58% | Notes the gross figure is offset by lost map and skills. |
| S-001 | L1 | none | 4/4 | unanimous | 72% | Labels only; no substance. |
| S-002 | L1 | none | 4/4 | unanimous | 82% | All four use the same R-1..R-5 skeleton. |
| S-003 | L1 | none | 2/4 | plurality | 82% | Evidence bullet counts differ; no variant is wrong for citing fewer. |
| S-004 | L2 | V1 | 4/4 | unanimous | 64% | Only V1 puts both "12 of 16" and 815 tokens in R-2, though it overstates the overlap (X-009). |
| S-005 | L2 | V3 | 4/4 | unanimous | 61% | V3's R-3 names concrete dependants (sweep exception, 19 files, a test); V1's "Nothing" is too thin. |
| S-006 | L2 | V2 | 4/4 | unanimous | 80% | Only V2 tags a claim UNVERIFIED; lite's saving really is unverified (facts.md). |
| S-007 | L2 | V3 | 2/4 | plurality | 60% | `uv run pytest tests/commands tests/skills -q` has a deterministic pass/fail; V1, V2 have no threshold; V4's grep is noisy (X-019). |
| S-008 | L2 | V2 | 3/4 | majority | 62% | Names the key, the do-not-delete trap and the shipped-default versus existing-user split (verified at `user_settings_defaults.json:38`). |
| S-009 | L2 | V2 | 4/4 | unanimous | 67% | Only V2 separates 730 per subagent from 1,260 per session; V1's 8% is subagent-only (X-002). |
| S-010 | L2 | V3 | 3/4 | majority | 67% | "Largest saving of the four" is correct; V4's comparison to B is false (X-006). |
| S-011 | L3 | V1 | 3/4 | majority | 67% | V1 adds no coupling; V4 makes Pragmatic depend on a user-disableable plugin. |
| S-012 | L2 | V4 | 2/4 | plurality | 70% | Needs no replacement; V3's lighter style does not exist in the tree. |
| X-001 | L2 | V3 | 4/4 | unanimous | 82% | V1's "small saving from removing either side" is wrong for Pragmatic (8,580); I accept. |
| X-002 | L1 | V2 | 4/4 | unanimous | 70% | V1's 8% is subagent-only; with the map Ponytail is 12.8% at session start; V1's 730 is "at most", not exactly "the overlap". |
| X-003 | L2 | none | 3/4 | majority | 73% | V1's rationale is unsupported and lite is 14 tokens longer (F1); no other variant had to address it. |
| X-004 | L3 | V2 | 4/4 | unanimous | 69% | The collision in endings is real (F11); V1's "reinforces" is unproven. |
| X-005 | L3 | V1 | 4/4 | unanimous | 79% | Only V1 states "of full" and "no output style" (F12). V3 and V4 cite -45% / -26% without it. |
| X-006 | L2 | V2 | 4/4 | unanimous | 83% | V4 saves 85 more than B per subagent and 445 less per session start; "no larger than B" is false for subagents. |
| X-007 | L3 | none | 2/4 | plurality | 85% | V4 contradicts itself; R-3 is right, Cost is wrong. |
| X-008 | L3 | V1 | 2/4 | plurality | 65% | Lines 156, 168, 178 of `pragmatic.md` have no confirmed Ponytail counterpart; V4's "nothing safety-related is lost" is over-claimed. V1 cuts nothing. |
| X-009 | L2 | V1 | 1/4 | split | 60% | V1 shares the over-statement but is the only one that does not build a rollout on it; V2 and V4 do. |
| X-010 | L2 | V4 | 2/4 | plurality | 70% | V4 removes the block V2's R-2 describes. |
| X-011 | L1 | none | 4/4 | unanimous | 81% | A 490/505-word mix-up in V3; trivial. |
| X-012 | L3 | none | 3/4 | majority | 67% | V3's "no measurement" claim is unsourced; there are tests but no benchmark. |
| X-013 | L2 | V2 | 2/4 | plurality | 66% | V2 nets gross against loss; V3 does not. |
| X-014 | L2 | V4 | 3/4 | majority | 65% | V4 has one file, one `make sync-dev`, one PR; V3 mixes user-setting and source changes. |
| X-015 | L2 | none | 3/4 | majority | 70% | `PONYTAIL_MAP=0` is a separate lever no variant tests; it weakens V2's 1,260 claim. |
| X-016 | L3 | V1 | 2/4 | plurality | 60% | V1 loses nothing so it needs no list; V2 omits the closing line it cites as the clash. |
| X-017 | L1 | none | 3/4 | majority | 73% | V2's "repeats" versus 12 of 16; Low. |
| X-018 | L3 | none | 2/4 | plurality | 68% | A versioned install path (5.3.3) is consistent with a pin, but no pin policy was verified. |
| X-019 | L3 | V3 | 4/4 | unanimous | 63% | V4's grep hits 23 test files plus an unrelated "ladder"; `test_pragmatic_plain_english.py` has no match (checked); V3's pytest run is deterministic. |
| X-020 | L3 | V2 | 2/4 | plurality | 56% | The F13 point stands as a hedged risk; the extrapolation from two models is the weak part. |
| X-021 | L1 | none | 4/4 | unanimous | 85% | F5 word count is 63 words off; no variant's recommendation depends on it. |

## Shared assumption responses (AD-2)

| A-NNN | V1 | V2 | V3 | V4 | Reading |
|---|---|---|---|---|---|
| A-001 | QUALIFY | QUALIFY | QUALIFY | QUALIFY | Token count is not the only cost: all four qualify. |
| A-002 | QUALIFY | ACCEPT | ACCEPT | QUALIFY | bytes/4 is a rough ranking tool: accepted by two, qualified by two. |
| A-003 | REJECT | REJECT | REJECT | REJECT | REJECTED by all four: the full-level, no-style benchmark does not transfer to lite plus Pragmatic. |
| A-005 | REJECT | QUALIFY | QUALIFY | QUALIFY | Pragmatic ladder and Ponytail ladder are not behaviourally equal: rejected or qualified by all. |
| A-006 | QUALIFY | QUALIFY | QUALIFY | QUALIFY | Ponytail is not on everywhere: all qualify. |
| A-007 | QUALIFY | REJECT | REJECT | REJECT | The closing clash matters: V2, V3, V4 reject, V1 qualifies. |
| A-008 | REJECT | QUALIFY | REJECT | QUALIFY | Lines 152-185 are not all duplicate: split reject/qualify. |
| A-009 | REJECT | QUALIFY | QUALIFY | REJECT | Naming a style is not depending on it: split. |
| A-010 | REJECT | REJECT | REJECT | QUALIFY | Saving is model-dependent: rejected by three, qualified by one. |
| A-011 | QUALIFY | QUALIFY | QUALIFY | QUALIFY | Duplicate rules are neutral on adherence is untested: all qualify. |
| A-012 | QUALIFY | QUALIFY | QUALIFY | QUALIFY | Upstream stability is unproven: all qualify. |

## Convergence Assessment

- Points resolved: 41 of 59
- Alignment: 69%; threshold: 80%
- By level: L1 8/9, L2 19/27, L3 14/23
- Status: NOT_CONVERGED (below threshold after the only round that depth=quick runs). Per the error matrix: force-select by combined score, document non-convergence, return status partial.
- Invariant probe gate: not applied (Round 2.5 skipped at depth=quick).
- Unresolved points (split or plurality only): A-003, A-008, A-009, A-012, C-007, C-009, C-012, S-003, S-007, S-012, X-007, X-008, X-009, X-010, X-013, X-016, X-018, X-020
- Winner tally on agreed or plurality points: none 19, V2 16, V1 8, V3 8, V4 6
