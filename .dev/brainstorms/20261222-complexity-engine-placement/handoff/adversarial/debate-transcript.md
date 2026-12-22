# Adversarial Debate Transcript

> **Reading note:** These are competing arguments, not results of an issue-scoring experiment. For the reconciled design see [the proposed comparison](../scoring.md). The adaptive advocate's second rebuttal incorrectly claims that neither earlier scorer returned Simple. The [original results](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/docs/reference/complexity-rescore-evidence.md#L203-L221) show one Simple from the first scorer and none from the second. The argument is preserved for audit. The proposal does not rely on that assumption.

## Metadata
- Depth: deep
- Rounds completed: 3
- Convergence achieved: 100.00%
- Convergence threshold: 80% (0.80)
- Focus areas: complexity scoring, accuracy, severe underestimates, shared errors, latency, maintenance, review engine reuse
- Advocate count: 5
- Papers in input order:
  1. Single reviewer (V1, variant-1-sonnet-architect)
  2. Parallel three-reader consensus (V2, variant-2-haiku-analyzer)
  3. Adaptive pair plus blind tiebreaker (V3, variant-3-sonnet-performance)
  4. Factor specialists (V4, variant-4-sonnet-qa)
  5. Adversarial challenge and adjudication (V5, variant-5-sonnet-analyzer)

## Round 1: Independent openings

### V1 (Single reviewer, sonnet architect), Round 1: independent statement

**Position**

V1 is the baseline every other design must beat: code counts, one reader answers fixed yes/no questions, and anything missing or unproven withholds the level (V1 sections 1 and 3, lines 11-22). It is the only paper whose cost and failure modes are small enough to attribute any gain to adding readers, changing who reads or combining answers (R-005; V1 section 5, lines 34-38). It is not the best on every point, and the votes below say where another paper handles a rule better.

**Steelmen of the other four papers**

- **V2, parallel three-reader consensus.** The strongest case: three concurrent readers cost one wait (V2 section 4, line 25), and accepting two-of-three per factor only after three valid, quote-checked answers lets one reader's slip be outvoted. It keeps a high dissent rather than outvoting it, and withholds when cited evidence shows a severe condition (V2 line 21). It also states plainly that this majority rule changes the prior policy experimentally (line 7). It gets right that a factor vote and a final-level vote are different things (line 9).
- **V3, adaptive pair plus blind tiebreaker.** The strongest case: most items need only two calls. Its argument that, for the same models and packet, the settled values equal a parallel per-factor vote (V3 section 2, line 15) makes the comparison cheap and honest: verify equal output first, then compare cost. It also names the guard that sends a counted-fact-versus-judged-factor conflict to the third reader (line 27) and replays stored answers to separate the three effects (lines 43-46).
- **V4, factor specialists.** The strongest case: it is the only design that tests whether role ownership, apart from model choice, helps. Swapping models between roles and running a matched undifferentiated pair (V4 section 3, lines 26-28) separates role benefit from reader identity. It targets Unknowns (8 of 17 differed) and Breadth (7 of 17) where the earlier re-score was least stable (line 30), and the consequence floor never lets an owner-cited 3 finish as Simple (line 22).
- **V5, adversarial challenge.** The strongest case: it is the only design that preserves each original answer beside any revision (V5 section 1, line 15), bounds the challenge to one round, and measures anchoring (correct answers flipped to wrong) against a blind tiebreaker on identical disputes (section 5, line 56). It also checks quote negation ("do not publish") and discloses the 12-200 character quote limit (section 3, line 31).

**Key strengths claimed for V1**

1. **Executable rule with concrete content.** Five fixed yes/no questions, counts by code, quote check, fixed cutoffs (V1 section 1, lines 11-12). The rivals leave the judged factors abstract (for example V2's "two difficulty flags", line 9).
2. **Withholding list that never turns abstention into "no".** Missing, duplicate, stale, extra, abstained, twice-failed quote, unreadable evidence and unproven serving model all withhold (V1 line 20).
3. **Smallest cost, stated honestly.** Best 1 call, worst 2, one code path, no combiner (V1 line 26). Only V1 lets an added reader's benefit be measured against nothing but a script (all-negative arm, V1 line 34; diff-analysis U-001).
4. **Delivery and identity evidence.** Records requested model, served model and a fingerprint of the delivered evidence and questions (V1 line 28), and notes that the Anthropic-only stand-ins make Ember and Luna duplicates (line 20). Selection alone proves neither (diff-analysis C-005).
5. **No hidden policy change.** One reader cannot tie, so the prior no-majority policy is untouched; any second read is experimental only (V1 line 22).
6. **Explicit loss conditions.** No beat of the script beyond repeat noise, consequence-concentrated misses, or a net-positive escalation design (V1 line 38).

**Weaknesses identified in the rivals**

1. **Against V2:** it requires three valid answers per judged factor (V2 line 7) and withholds on any unavailable reader (line 19), so one failing reader blocks the level. Hypothesis, unmeasured: its missing-rating rate is at least the union of three readers' failure rates, and a two-of-three majority still passes a shared error, which V2 itself concedes ("shared errors remain possible even with unanimity", line 21).
2. **Against V3:** the blind third reader receives "only the disputed questions" yet "never sees ... that a dispute exists" (V3 line 8). A reduced question set is itself a signal of which factors split, the same channel diff-analysis X-006 flags for V4. V3 also admits it is "not a separate accuracy hypothesis" (line 15), so it adds a rule and a cost-trigger conflict (X-004, X-005) without a new accuracy claim.
3. **Against V4:** its roles own Authority and Options (V4 line 12), two factors the latest worked example dropped because most real issues landed on the lowest score (ENGINE-EXPLAINED line 38). The design depends on an unsettled rubric, labelled a hypothesis in its own line 11, and a recheck that passes "the other owner's quotation" contradicts "no role sees another's output" (X-006, V4 lines 13 and 46).
4. **Against V5:** the fourth, stronger adjudicator (V5 line 16) confounds the challenge effect with a stronger-model effect, so a gain cannot be credited to challenge alone (diff-analysis C-006). Its worst case is 7 calls and 3 waits (line 44), and it claims replay of round-1 answers "with no new calls" (line 56) while revisions and the final pick need later records (X-007).

**Concessions**

- "A 'no' needs no quote" (V1 line 12) leaves a wrong negative unguarded; V1's own counterexample shows it crossing a cutoff, and V2's rule on decisive answers is stricter (X-001).
- One reader has no internal check on shared or individual error (V1 lines 7 and 22). Flagged conflicts do not say whether they block (diff-analysis C-003).
- V1 has no zero-call case when no judgment is needed (V2 line 25) and its "worst 2" retry differs from the "1 / 1" in V3 and V4 (diff-analysis shared assumption on comparable single-reader costs).
- Claim carry-over, abstention at filing, and the reduction of three repeats to one per-case result are not specified (A-001, A-002). "Beyond repeat noise" (V1 line 38) has no frozen margin, which V4 supplies (line 50).
- V1 has no separate reversal section and does not map each kind of changed evidence to its factors (V2 lines 13-15 does so).

**Votes**

| Point | Winner | Reason and citation |
|---|---|---|
| S-001 | V1 | One numbered section per requirement in brief order, after a plain-words block, with no separate reversal section (a gap V3 and V4 fill); V5 is nearly equal (V1 lines 3-39; diff-analysis S-001). |
| S-002 | V1 | Each heading prints exactly one requirement from R-001 to R-006, so a reader finds a topic directly; V5 is equal (V1 headings; diff-analysis S-002). |
| C-001 | V1 | Names the five fixed questions, counts and cutoffs so the rule is executable and unchanged across readers; V3 and V5 give better combination counterexamples (V1 lines 11-12; V3 line 18; V5 line 21). |
| C-002 | V2 | Maps added, removed and edited evidence to every affected factor, keeps old answers and reasons, and checks creation separately from the failed comment (V2 section 2, lines 13-15). |
| C-003 | V2 | Lists withhold conditions for duplicates, stale rows, negation, abstention, unavailable or duplicate models and unresolved contradictions, and blocks on substantiated severe dissent (V2 lines 19-21). |
| C-004 | V2 | Covers a zero-call best case, one wait for the slowest reader or deadline with timeout giving no level, summed token work and one combiner (V2 section 4, lines 25-27). |
| C-005 | V1 | Only paper that names a concrete delivery artifact, a fingerprint of delivered evidence and questions, plus served identity and a read-only reader; denial testing remains open for all (V1 line 28; diff-analysis C-005). |
| C-006 | V3 | Replays stored answers to separate adding readers, changing who reads and combining answers, after verifying equal output before comparing cost (V3 section 6, lines 43-46). |
| C-007 | V4 | Freezes the gain margin and withholding limit before comparison and names role and model effects as reversal evidence, where V1 leaves repeat noise undefined (V4 line 50; V1 line 38). |
| C-008 | V2 | Resolves rater differences from verified evidence or records them as unresolved before scoring, and treats insufficient coverage as no success (V2 section 6, lines 37-39). |
| X-001 | V2 | Withholds on unsupported decisive answers, so an unquoted negative passes only when it cannot change the level; V1's "no needs no quote" is the weakest rule here (V2 line 19; V1 line 12). |
| X-002 | V2 | Accepts an exact two-of-three factor score, labels it an experimental change to the prior policy and keeps a severe dissent that can withhold (V2 lines 7 and 21). |
| X-003 | V2 | Requires three valid answers and retains dissent, so a skipped third answer cannot hide a severe condition; V3 records no dissent when the pair agrees (V2 lines 7 and 21; V3 line 15). |
| X-004 | V2 | Applies frozen cross-factor consistency rules to assembled scores and says a majority cannot settle a contradiction, with no conflicting restriction on who is asked (V2 line 19). |
| X-005 | V3 | Names trigger frequency as the cost driver, tests both triggers as arms and says to switch to plain parallel if the any-split trigger fires on most items (V3 lines 38 and 56). |
| X-006 | V2 | Sends identical cleaned evidence to isolated contexts with no shared replies, so no selected passage or subset crosses between readers (V2 lines 5 and 27). |
| X-007 | V3 | Replays stored answers through fixed combination rules only, so no later record is required to reproduce a result (V3 lines 43-46). |
| A-001 | V4 | QUALIFY: carry-over holds only for factors with a valid settled answer; an abstained factor stays unsettled and withholds the level, never defaults or triggers an out-of-scope reread (V4 lines 15 and 22). |
| A-002 | V2 | QUALIFY: fix before scoring how repeats reduce to one per-case result, and never pick favorable runs; V2 forbids favorable selection but none specifies the reduction (V2 line 31). |

First comparison worth running (unscored):

Compare **V1 single readers against replayed V2 and V3 combinations**: the all-negative script, a strong single reader, each of Haiku, Ember and Luna alone, then stored independent answers from those same three readers run through per-factor majority, final-level vote, withhold-on-disagreement and the adaptive pair rule. Fixed: development cases only, factor definitions, cutoffs, evidence, repeat count, a pre-frozen rule for reducing repeats to one result per case, and the reference ratings from two independent blind human raters. This tests the cheap, replayable arms first and defers live challenge, roles and anchoring. My view would change if the best combination beats the strong single reader by more than the frozen margin on corrections minus regressions without raising severe underestimates, or if the three small readers err on different cases (so extra readers help). It would also change if single-reader results fall inside repeat noise of the script, since then a single reader adds nothing to test against.

### Parallel three-reader consensus advocate (haiku analyzer), Round 1

**Position**: Collecting three independent answers first gives the cleanest initial test of whether combining readers helps, because the same sealed answers support singles, factor voting, final-level voting and withholding without new judgments. This is a case for a development comparison, not deployment: the usable result must still pass evidence, identity and severe-dissent checks (parallel paper, sections 1, 3 and 5).

**Steelmen of the other four papers**

- **Single reader (V1):** It supplies a direct control with no combining machinery and exposes a concrete unsupported negative that moves a level. Its explicit all-negative script control and repeated individual readers help show whether judgment adds anything at all (single paper, sections 1, 4 and 5).
- **Adaptive pair (V3):** It avoids buying a third answer when the first two agree, while preserving blind judgment on disputes. Rotating all starting pairs and separating the majority value from scheduling costs is the right comparison for conditional escalation (adaptive paper, sections 1, 2 and 6).
- **Factor specialists (V4):** Its matched generalist pair, role swapping and same-model role split can distinguish the effect of a focused assignment from the effect of choosing a different model. Explicit interaction checks recognize that individually plausible factors can conflict (specialist paper, sections 1 and 3).
- **Evidence challenge (V5):** It preserves original answers, bounds exposure to other arguments and gives a final reader permission to reject every offered position. Measuring correct answers changed to wrong after exposure is essential for detecting persuasion rather than improvement (challenge paper, sections 1 and 5).

**Key strengths claimed**

1. **Combination effects stay separable.** Fixed independent answers can be passed through different deterministic combining rules without changing the evidence or asking a reader again. This does not claim that challenge or specialist behavior can be replayed from those answers (parallel paper, section 5; diff, X-007).
2. **The minority can reveal a serious omission.** Requiring all three valid replies retains a severe, evidence-supported dissent even when two readers agree. A majority value alone is not necessarily a usable rating (parallel paper, sections 1 and 3; diff, X-003).
3. **Failure is counted honestly.** The slowest call or deadline controls completion; timeout means no level, not a fast successful prediction. Requiring distinct observed models and trusted delivery prevents three seat names from masquerading as three independent readers (parallel paper, section 4).
4. **Claim changes propagate explicitly.** Added, edited and removed evidence reaches every affected factor, while untouched scores retain their evidence and change history. Failed posting remains unresolved rather than being hidden by a stop (parallel paper, section 2).

**Weaknesses identified in the other papers**

1. Against V1: Its worked example correctly exposes an unsupported negative, but its rule still treats that negative as complete, and factor conflicts are merely flagged. This can return a level after the paper has identified a reason that level is unsupported. Require evidence support for decisive negatives and withhold unresolved conflicts before comparing accuracy (single paper, sections 1 and 3; diff, X-001 and C-003).
2. Against V3: Equal majority values do not prove equal usable results. Two agreeing low answers can skip a third reader whose supported severe warning would block the parallel result. The claim that this is not a separate accuracy hypothesis is therefore too broad under the parallel safety rule (adaptive paper, section 2; parallel paper, section 3; diff, X-003).
3. Against V4: Sending the other owner's selected quotation on a recheck violates the blanket claim that no role sees another's output. Treat the recheck as an exposed second stage and measure its influence separately from blind specialization; otherwise the claimed independence is false (specialist paper, sections 1 and 4; diff, X-006).
4. Against V5: First-round replay cannot create the later revisions or stronger reader's judgment. Those require new calls, and the stronger final reader also changes who decides. Separate fixed-rule replay from a live challenge comparison with a matched final-reader control before attributing gains to argument (challenge paper, sections 1 and 5; diff, X-007 and C-006).

**Concessions**

- Parallel voting spends three calls even when one reader would suffice, and any invalid required reply withholds the result. It must lose to a strong single reader that is equally accurate and safe with less work (parallel paper, sections 3-5).
- The paper names frozen consistency and severe-risk conditions but does not define their full rules. They must be specified before scored calls; they cannot be improvised to rescue a majority afterward (parallel paper, section 3; brief, R-001 and R-003).
- Carry-over must preserve unresolved status, not invent an unchanged score. A filing abstention followed by an unrelated edit leaves the claim without a usable level; it neither authorizes a default nor a full reread (diff, A-001; parallel paper, sections 2-3).
- No paper fixes how repeats become comparable ranking evidence. Freeze equal repeat counts and matched repeat indices; report mean exact-match credit over all scheduled runs per case, with missing runs scoring zero, and show stability separately. Do not replace repeat evidence with a majority prediction. This is a proposed clarification, not an existing rule (diff, A-002).

**Point-by-point ballot**

| Point | Winner | Reason and citation |
|---|---|---|
| S-001 | V2 | Separates mechanism, evidence, failure, resources, comparison and confirmation, making the usable-result rule easy to trace (parallel paper, sections 1-6). |
| S-002 | V1 | One requirement label per numbered section is the clearest lookup aid, without changing substance (single paper, sections 1-6; diff, S-002). |
| C-001 | V5 | Explicitly forbids re-judging counted facts and keeps judged factors and mapping identical across arms (challenge paper, section 1, steps 1-2). |
| C-002 | V2 | Maps added, removed and edited evidence to every affected factor and independently checks creation while preserving posting failure (parallel paper, section 2). |
| C-003 | V2 | A supported severe dissent or unresolved assembled-score conflict blocks a level rather than merely becoming a warning (parallel paper, section 3). |
| C-004 | V2 | States zero-call cases, the one concurrent wave, deadline failure, slowest-call completion and total token work without claiming measurements (parallel paper, section 4). |
| C-005 | V2 | Requires distinct observed identities and trusted delivery records and explicitly marks access-denial controls unverified (parallel paper, sections 3-4). |
| C-006 | V2 | Reusing sealed replies isolates deterministic combination effects before funding role or challenge behavior; those later behaviors still need live controls (parallel paper, section 5; diff, paragraph after C-008). |
| C-007 | V4 | Frozen gain and withholding limits plus role swaps give the sharpest stated conditions for rejecting the extra machinery (specialist paper, section 5). |
| C-008 | V2 | Resolves human disagreement from verified evidence or records it before scoring, and refuses to certify insufficient coverage (parallel paper, section 6). |
| X-001 | V2 | Unsupported decisive answers cannot enter the majority, including decisive negative answers; a bare negative cannot establish absence (parallel paper, section 3; single paper, section 1). |
| X-002 | V2 | Accept a valid two-to-one factor split only after support and severe-dissent checks; challenge is a separate experimental arm, not mandatory repair (parallel paper, sections 1 and 3). |
| X-003 | V2 | All three valid replies retain severe dissent, so equality of majority values alone cannot establish equal usable predictions (parallel paper, sections 1 and 3; adaptive paper, section 2). |
| X-004 | V2 | Its assembled-score conflict check applies without a split-only restriction that could suppress a required check (parallel paper, section 3; adaptive paper, section 4). |
| X-005 | V2 | Its fixed call accounting avoids equating frequent escalation with equal aggregate calls; adaptive saves a call whenever no third is needed (parallel paper, section 4; adaptive paper, sections 5 and 8). |
| X-006 | V2 | Independent replies remain sealed rather than receiving selected peer passages under a blanket independence claim (parallel paper, sections 4-5; specialist paper, sections 1 and 4). |
| X-007 | V2 | Replay is limited to fixed combinations of independent replies, not invented revisions or adjudication (parallel paper, section 5; challenge paper, sections 1 and 5). |
| A-001 | V4 | QUALIFY Carry only settled factors; a prior abstention must remain unresolved and withhold the claim level when unrelated evidence changes (specialist paper, section 2; diff, A-001). |
| A-002 | V2 | QUALIFY Repeats measure stability, not favorable selection; freeze matched repeat counts and a per-case reduction before scoring because none is supplied yet (parallel paper, section 5; diff, A-002). |

First comparison worth running (unscored): Parallel factor majority against the strong single-reader control, alongside script-only and each panel member singly. Hold cases, contemporaneous evidence, rubric, mapping, reply checks and retry policy fixed; use identical sealed panel replies for the deterministic combining controls (parallel paper, section 5). If the strong single reader matches exact accuracy and severe-miss protection within a pre-frozen tolerance while using fewer resources, I would prefer it and stop expanding the panel experiment. No comparison, implementation, network lookup or live test was performed in this round.

### V3, Adaptive pair plus blind tiebreaker (performance advocate), Round 1

**Position**
The adaptive design is worth testing as a cost arm, not as an accuracy arm: for the same three models it gives the same settled factor values as a parallel vote (V3 section 2, line 15) with two calls instead of three when the pair agrees (V3 line 36). Its extra value is a blind third reader that cannot be anchored (V3 line 8), plus a test of whether a trigger on any split or only on a level-changing split saves anything (V3 line 38). Its accuracy claims are weak: on the points about severe dissent, conflicts and cost it loses to other papers, and I vote that way below.

**Steelman of V1, V2, V4 and V5**
- **V1 (single reader).** Every other design must justify itself against the cheapest control. V1 has one code path and no combining rule, one to two calls (V1 line 26), and repeat runs that measure the reader's own noise (V1 line 34), so a gain is only real if it beats that noise (V1 line 38). It is the most concrete on delivery proof: requested model, served model with evidence, and a fingerprint of the delivered evidence and questions (V1 lines 28-30). It admits its main weakness, no internal check (V1 line 30).
- **V2 (parallel three).** One concurrent wave, so one wait whatever happens (V2 line 25). All three answers exist for every judged factor, so dissent is retained, a substantiated severe dissent withholds the level (V2 line 21), and every combiner can be replayed on the same frozen replies (V2 line 31). It also gives zero calls when counting suffices (V2 line 25). Nothing depends on a trigger rule that could misfire.
- **V4 (specialists).** Each factor has one accountable owner, a model-free pair list flags contradictory factor combinations (V4 line 13), and a Consequence floor stops a high-consequence issue finishing as Simple (V4 line 22). Its matched generalist-versus-specialist test with swapped models separates role benefit from model choice (V4 lines 26-28), and it freezes loss margins in advance (V4 line 50).
- **V5 (challenge).** The only design that seals original answers, appends revisions and measures correct answers flipped to wrong (V5 lines 13-15, 56). It tests the brief's question of whether a bounded evidence challenge adds anything beyond a blind tiebreak, with the blind tiebreaker as a named arm on identical disputes (V5 lines 19, 54-56). Its adjudicator can reject a false quote, which a blind reader cannot do.

**Key strengths claimed (V3)**
1. Same factor outcome as a parallel vote, fewer calls on agreement: best case 2 calls against 3 (V3 lines 15, 36).
2. The tiebreaker is blind by construction (V3 line 8), the contrast V5 itself draws (V5 line 19).
3. Two trigger arms, any split versus only a split that could change the level, isolate the cost of non-decisive disputes (V3 line 38; diff-analysis U-003). The earlier data motivates it: two readers matched on 58 of 84 factor values but on 11 of 12 bands (evidence document, "Totals for all 12 holdout items").
4. A checkable precondition: verify equal output against the parallel arm before comparing cost (V3 lines 15, 43-46).
5. The counterexample (A (3,3,0), B (3,0,3), C (0,3,3)) shows factor majority gives Complex while a final-level vote gives Medium, as the brief requires (V3 line 18).
6. Loss and reversal conditions are stated (V3 lines 50, 56).

**Weaknesses identified in rivals**
1. Against V1: its own counterexample shows a wrong "no" total 6 and Simple, and "a 'no' needs no quote" so no check fires (V1 line 12). With one reader nothing can catch it, and it declares the combining effect nonexistent (V1 line 36), so R-005's third effect goes untested.
2. Against V2: three calls on every judged item even when two readers would agree (V2 line 25), and no way to test whether the third read earns its cost. It also needs three distinct served models, which the paper admits the Anthropic-only stand-ins can collapse (V2 line 27).
3. Against V4: each factor has one owner, so the paper's own counterexample ends with "no second look" on a misread Options answer (V4 line 18). Filing can take 4 calls, above any other design except V5 (V4 line 41), and the cross-role re-read sends the other owner's quotation, which weakens its "no role sees another's output" claim (V4 lines 13, 46).
4. Against V5: worst case 7 calls and 3 waits (V5 line 44). The fourth reader is stronger, so a result changes with who decides as well as with the challenge (V5 line 54 admits a stronger final reader). The paper names anchoring as a risk (V5 line 19). Its replay of round-1 answers cannot reproduce round 2 or the final judgment (V5 lines 15-16, 56).

**Concessions**
- My equivalence claim holds for the majority value only. A parallel design can withhold on a severe dissent that an adaptive pair never sees (V3 line 15 concedes the dissent is never recorded; diff-analysis X-003). The usable rating may differ.
- V3 contradicts itself at claim: "C only their splits" (V3 line 21) versus a counted-fact conflict that "also triggers C" (V3 line 27); diff-analysis X-004.
- "Cost then equals parallel" (V3 line 56) is wrong when the trigger fires: same three calls but two waits, not one (V3 line 36). I have no expected-cost figure, only best and worst.
- "Blind" is weaker than stated: C gets only the disputed questions, so the subset reveals that a dispute exists (V3 line 8).
- The offline replay of every combining rule needs C's answer on every development case, which is the parallel collection (V3 lines 44-46).
- Adding readers (single versus pair plus C) mixes reader count with model diversity (V5 line 56).
- No rule for disagreement between human raters (V3 line 53), and the loss threshold "most items" is not frozen (V3 line 56).

**Vote table**
| Point | Winner | Reason and citation |
|---|---|---|
| S-001 | V1 | Seven sections in the order of R-001 to R-006, one requirement each, so a reader checks them one by one (V1 lines 9-39); V3 splits R-001 over three sections and joins R-002 with R-003 (V3 lines 3-20). |
| S-002 | V1 | One requirement number per heading, R-001 to R-006, none repeated or merged (V1 lines 9-39); V3 prints R-001 twice and pairs R-002 with R-003 (V3 lines 3, 17, 20). |
| C-001 | V2 | Every reader gets identical cleaned evidence and the same judgment questions, counts made once, per-factor majority then one frozen mapping, with a counterexample against a final-level vote (V2 lines 5-9); V3's third reader gets a reduced question set (V3 line 8). |
| C-002 | V2 | Added, removed and edited evidence mapped to every affected factor, old answers and reasons kept, creation established separately from the comment failure (V2 lines 13-15). |
| C-003 | V2 | Fullest check list: duplicate, stale, extra, negation, cross-factor consistency, abstention, ties, duplicate models, and substantiated severe dissent withholds (V2 lines 19-21). |
| C-004 | V2 | States the zero-call and three-call cases, one wave, time as slowest call plus checks with a deadline that gives no level, summed tokens and one combiner (V2 lines 25-27); V3 lacks the claim zero-call case (V3 line 36). |
| C-005 | V1 | Records requested model, served model with evidence and a fingerprint of delivered evidence and questions, the only proof of what arrived (V1 lines 28-30). |
| C-006 | V5 | Separates adding readers (one model read three times against three models), changing who reads and combining by replay, and adds the blind-tiebreak arm on identical disputes (V5 lines 54-56); V3 compares single with pair plus C, which mixes count and diversity (V3 line 44). |
| C-007 | V4 | Loss margins and withholding limits frozen before scoring, plus worsening severe misses and role-versus-model checks (V4 line 50); V3 says "most items" with no threshold (V3 line 56). |
| C-008 | V2 | Rater disagreement resolved from verified evidence or recorded unresolved before scoring, and insufficient coverage is not success (V2 lines 37-39); V3 has no such rule (V3 line 53). |
| X-001 | V5 | Every answer carries a quote that code checks is in the named source and not negated, and a failed quote disputes the factor (V5 lines 13-14, 31); V1 exempts a "no" (V1 line 12). |
| X-002 | V2 | Accept an exact two-of-three at once, keep the dissent, withhold only if it shows a severe condition (V2 lines 7, 21); reopening as in V5 line 16 is a separate arm. |
| X-003 | V2 | Requires three valid answers and withholds on substantiated severe dissent, so a skipped third answer cannot hide it (V2 lines 7, 21); V3 concedes the dissent is never recorded (V3 line 15). |
| X-004 | V2 | A contradiction among assembled scores is withheld and never settled by majority, with no extra reader outside the split rule (V2 line 19); V3 lines 21 and 27 conflict. |
| X-005 | V2 | Fixed three calls and one wait on judged items leave no variable aggregate to misstate (V2 lines 25-26); V3 line 56 says cost equals parallel but its worst case adds a wait (V3 line 36). |
| X-006 | V2 | No reader sees another reader's output or a selected passage (V2 line 27); V4 lines 13 and 46 conflict. |
| X-007 | V2 | Combiners are fixed rules replayed on the same frozen independent replies, so every arm can be reproduced (V2 line 31); V5 line 56 cannot reproduce round 2 or the final judgment (V5 lines 15-16). |
| A-001 | V4 | QUALIFY: carry over only a settled, quote-valid prior answer; an unsettled or abstained factor stays unsettled until its own evidence changes, never defaulted or re-asked out of scope (V4 lines 15, 22 keep settled factors only); V3 line 21 says "the rest carry over" without that condition. |
| A-002 | V4 | QUALIFY: needs one reduction frozen before scoring, such as correct runs out of runs per case with uneven counts treated as misses, and a margin fixed in advance (V4 lines 28, 50); V3 line 48 names stability but no reduction. |

First comparison worth running (unscored):
- **Approaches:** V3 adaptive pair with blind third reader against V2 parallel three, on the three starting pairs of Haiku, Ember and Luna, plus V3's two triggers (any split, only a level-changing split).
- **Fixed:** development cases, cleaned packets, questions, factor definitions, mapping, counts, models, stored replies (a full three-reader answer set on every case, so the adaptive run can be replayed from it).
- **Step one:** check that settled factor values are identical on every case. Step two: count calls, waits and the share of cases where a severe dissent from the unread third answer would have withheld a level.
- **What would change my view:** any case where settled values differ (the equivalence claim is false), withholds that only the parallel arm produces (adaptive hides dissent), or a level-changing trigger that fires on nearly every case (no saving). Any of these removes V3's reason to exist beside V2.

### V4 (Factor specialists, QA advocate), Round 1: Independent statement

**Position**

Give each judgment factor one accountable owner, let code count what it can, and let a script flag factor pairs that contradict, then test whether that role split beats a matched pair of generalists on the same models (V4 sections 1 and 3, lines 11-28). I defend V4 on one idea, the matched role experiment, and I vote for rivals wherever their paper handles a point better. Everything below compares test designs, not deployments, and agreement is not accuracy (brief lines 7, 24).

**Steelman of the other four papers**

- **V1 (single reader).** It is the cheapest and most legible arm: code counts once, one reader answers five fixed yes/no questions, each "yes" must quote the issue, and cutoffs stay fixed (V1 lines 11-12). It names its own weakness (no internal check, line 30) and states a clean loss rule: it is beaten if no reader exceeds repeat noise over an all-"no" script control (line 38). It also records the fact that stand-ins make Ember and Luna duplicates of Haiku in the Anthropic-only environment (line 20). Every other arm needs it as the baseline.
- **V2 (parallel).** It changes only one thing, the number of readers, and holds questions and evidence identical (V2 line 5). It keeps per-factor majority separate from a final-level vote and shows by example that the two can disagree (line 9). It refuses to let a skipped third answer hide a severe dissent (lines 7, 21), requires per-call identity and delivery records (line 27), and states plainly that zero calls are needed when counting suffices (line 25). Its replay of frozen independent replies isolates combiner effects cheaply (line 31).
- **V3 (adaptive).** It argues by reasoning that for the same three models its settled values equal a parallel per-factor two-of-three vote, so the real question is cost and the lost dissent, not accuracy (V3 line 15). Its blind third never learns that a dispute exists (line 8), its three starting pairs control who reads (line 12), and it names a concrete fallback (switch to a plain parallel vote) if escalation fires on most items (line 56).
- **V5 (adversarial).** It is the only paper that tests whether argument adds accuracy beyond a blind tiebreaker on identical disputes (V5 lines 19, 56). It seals round-1 answers and appends revisions, so originals are preserved (lines 13, 15). It measures anchoring (correct answers flipped to wrong), the one risk the others cannot see, and requires every score to carry a verified quote (lines 13, 16). Its check list in section 3 is the most complete in the set.

**Key strengths claimed for V4**

1. **Role benefit is separable from model choice.** Arms of role split on one model, role split on two models with roles swapped, and two undifferentiated generalists let the effects of adding readers, role and who-reads be read off separately (V4 lines 26-28). Diff-analysis marks this as unique (U-004, diff-analysis lines 69). No rival designs the generalist-pair control.
2. **Code owns countable facts, so model judgment is used only where needed.** Size, Breadth areas and Coupling links go to script (V4 line 11, brief R-001). If the rubric allows it (a stated hypothesis), that removes up to three of seven factors from reader error.
3. **Claim re-reads are cheapest here.** A fixed change-to-owner table sends changed evidence only to its owner, so claim cost ranges from 0 to 4 calls (V4 lines 15, 42). Rivals re-ask by factor but do not price it by owner.
4. **Withholding keeps settled factors.** A missing or unresolved answer withholds the level without discarding settled factors (V4 line 22), and a Consequence 3 can never finish as Simple (line 22, matching the framework's Bands override).
5. **Honest worked counterexample against itself.** V4 names its weakness: nobody else owns Options, so a misread there passes unchallenged (line 18).
6. **Reversal rule is explicit and plural.** Frozen margin over the strong single control, regressions against corrections, severe misses, withholding share and one-model equals mixed-model (line 50).

**Weaknesses identified in the other papers**

1. **Against V1:** its quote rule says a "no" needs no quote (V1 line 12), so the cheapest error, a wrong "no", passes the evidence check; its own counterexample shows this lands a Medium issue as Simple, and it lists worst-case calls as 2 while V3 and V4 list the single reader as 1 / 1 (diff-analysis A-table, last row).
2. **Against V2:** it requires three valid answers on every judged factor and treats a three-way split as withhold (V2 line 7), so any one unavailable reader forces no level; and its example shows per-factor majority producing Simple where a final-level vote gives Medium (line 9) without saying which is right, so the combiner is untested as accuracy.
3. **Against V3:** its blind third is invoked only on splits, so when A and B agree on a wrong low answer nobody sees C's dissent (V3 line 15); and it contradicts itself on whether a counted-fact conflict triggers C (lines 21 versus 27, diff-analysis X-004).
4. **Against V5:** worst case is 7 calls and 3 sequential waits (V5 line 44), and a fourth, stronger reader decides after seeing both rounds (line 16), so the paper changes who decides as well as how; its replay promise (line 56) cannot reproduce rounds 2 and 3, because those are new calls (diff-analysis X-007).

**Concessions**

- V4 contradicts itself: "no role sees another's output" (line 46) versus a re-read that passes the other owner's quotation (line 13). A selected quotation is a selection, even without the score (diff-analysis X-006). V3's blind third handles this better.
- Single ownership means no second look at a factor. V4's pair list catches only pairs it lists, so the Options misread in its own counterexample passes.
- V4's claim that it saves tokens is unmeasured, and its table lists input as about twice a single reader (line 44), more than V3. Merging requirements R-005 and R-006 under one heading (line 24) hides R-006, and "frozen share" and "frozen margin" are not numbers.
- The Breadth gap is a wording decision a role cannot fix (V4 line 30, cited evidence document).

**Votes**

| Point | Winner | Reason and citation |
|---|---|---|
| S-001 | V5 | One requirement per section plus a plain-words opening and a separate failures section make the brief findable; V4 merges comparison and reference ratings so R-006 hides (V5 lines 3-62, V4 line 24). |
| S-002 | V1 | Each numbered heading prints exactly one R-number so a reader finds R-001 to R-006 directly (V1 lines 9-39). |
| C-001 | V2 | It gives every reader identical evidence and questions and keeps combiners as separate arms, so changed questions cannot confound the comparison (V2 lines 5-9, 31). |
| C-002 | V2 | It maps added, removed and edited evidence to all affected factors and independently establishes whether creation succeeded (V2 lines 13-15). |
| C-003 | V5 | Its code checks list covers one row per reader per factor, duplicates before collapsing, negation, factor conflicts to a human and an unrebutted one-level drop (V5 lines 29-37). |
| C-004 | V4 | It prices filing and claim separately with best and worst calls and waits, names three maintained tables, and flags tokens as a hypothesis (V4 lines 34-44). |
| C-005 | V2 | It requires per-call identity, trusted delivery records, isolated contexts and demonstrated denial of reference access, labelling these as unverified (V2 line 27). |
| C-006 | V3 | Its three pairs plus stored-answer replay separate adding readers, who reads and combining, and verify equal output before comparing cost (V3 lines 12, 15, 43-46). |
| C-007 | V3 | It states both the loss test and the concrete switch (plain parallel vote, then single reader) so the reversal changes a decision (V3 lines 50, 56). |
| C-008 | V2 | It resolves rater differences from verified evidence or records them unresolved before scoring and says insufficient coverage is not success (V2 lines 37-39). |
| X-001 | V5 | Every score must carry a quote and code verifies it, with negation checked, so no unquoted answer counts as complete (V5 lines 13, 31). |
| X-002 | V2 | A valid exact two-of-three is accepted but substantiated severe dissent still withholds, labelled an experimental policy change (V2 lines 7, 21). |
| X-003 | V2 | It requires three valid answers and withholds on substantiated severe dissent, so a skipped third answer cannot hide it (V2 lines 7, 21). |
| X-004 | V2 | Frozen consistency rules run on assembled scores and majority cannot settle a contradiction, so no extra reader and no split-only conflict arise (V2 line 19). |
| X-005 | V2 | Fixed cost of three calls and one wait is independent of trigger rate, so aggregate cost needs no escalation-frequency assumption (V2 lines 25, 33). |
| X-006 | V3 | The blind third receives only disputed questions and never learns a dispute exists or what others answered, so no selected passage leaks (V3 line 8). |
| X-007 | V3 | It replays stored answers only through fixed combiners (majority, final-level vote, withhold) and does not claim to reproduce later live rounds (V3 lines 43-46). |
| A-001 | V4 | QUALIFY: carry over only factors that are settled, keep an abstained factor unsettled so the level stays withheld, and allow an out-of-scope reread only as a recorded exception (V4 lines 15, 22). |
| A-002 | V2 | QUALIFY: repeats exist to measure instability and never to select favorable answers, but the per-case reduction and uneven repeat counts must be frozen before scoring (V2 line 31). |

First comparison worth running (unscored):

Role-split specialists (V4) against two undifferentiated all-factor readers on the same two models, each also run with roles and models swapped, on identical development cases and reused stored answers where possible. Fixed: rubric, mapping, evidence, counts by script, cutoffs, repeat count and the strong single and script-only controls. My view changes against V4 if the role split does not beat the generalist pair by a margin frozen beforehand, if regressions match or exceed corrections, or if swapping models moves results more than swapping roles (then the finding concerns models, not roles).

### V5 (adversarial challenge and adjudication), sonnet analyzer, Round 1

**Position**: V5 is worth testing because it is the only design that keeps each reader's original answer, adds one bounded and quote-checked challenge, and lets a fixed final step decide or withhold, so it can measure whether seeing opposing evidence corrects or corrupts a reader (diff-analysis U-005). I do not claim it is the most accurate. I claim it asks a question no other paper can answer, and I defend only that, while voting on the merits of each point.

**Steelman of the other four papers** (before any criticism):

- **V1 (single reader).** It is the cheapest, simplest arm: one call, one code path, no combiner, so every later design must beat it by more than repeat noise (V1 lines 26, 38). Its all-negative script control and three repeats set a clean baseline (V1 line 34), and it states plainly that it has no internal independence (V1 line 30). It also requires the delivered evidence fingerprint to be recorded per call (V1 line 28), the strongest delivery proof of the five.
- **V2 (parallel).** One concurrent wave, no sequential wait, and zero calls when counting suffices (V2 line 25). Per-factor two-of-three keeps dissent and withholds on a substantiated severe dissent (V2 lines 7, 21). It reuses one frozen set of three answers for every combining rule (V2 line 31), which makes the combiner comparison exact and cheap.
- **V3 (adaptive).** It argues that a blind third reader on disputes only is cheaper than three reads and, for the same models, gives the same settled values as a per-factor vote (V3 line 15). Its counterexample shows the final-level vote and the factor vote disagreeing on identical answers (V3 line 18), and it names the reversal rule if escalation fires on most items (V3 line 56).
- **V4 (specialists).** It separates role benefit from model choice with a matched swap (V4 lines 26-28) and states a hard rule that an owner-cited top Consequence can never finish as Simple (V4 line 22). Its "small but hard" example names the blind spot of single ownership, and it states frozen margins for reversal (V4 line 50).

**Key strengths claimed (V5)**:

1. Equal totals can hide opposite factor judgments, so the design decides per factor, never on a final-level vote (V5 line 21; diff C-001).
2. Round-1 answers are sealed and revisions are appended as new rows (V5 lines 13, 15). That is what lets a study count correct answers that turn wrong after exposure (diff U-005; V5 line 56).
3. Unanimity skips no check: three matching answers with one failed quote are withheld (V5 line 33). This answers the brief's warning that independent readers can all be wrong for the same reason (brief line 7).
4. It separates a blind tiebreaker from a challenge by running both on identical disputes (V5 line 56; brief line 16).
5. Cost is bounded: one challenge round, 3 to 7 calls, 1 to 3 waits (V5 lines 43-44; diff C-004).
6. Its loss conditions include the design's own failure mode, persuasion errors (V5 line 58; diff C-007).

**Weaknesses identified in the other papers** (one per rival):

1. **Against V1:** a "no" needs no quote, so one wrong "no" crosses a cutoff with nothing to catch it (V1 line 12). It also leaves the effect of adding readers and of combining answers to other designs (V1 line 36), so it cannot separate those effects for R-005.
2. **Against V2:** a valid two-to-one split is accepted at once (V2 line 7), so a shared error in two readers passes. Only a dissent that shows a frozen severe condition is reopened (V2 line 21), and nothing tests whether a dissenter was right more often (diff X-002, X-003).
3. **Against V3:** by its own argument the adaptive pair adds no accuracy over a parallel vote and loses the third reader's dissent (V3 line 15). It also contradicts itself on claim-stage escalation (V3 lines 21 and 27, diff X-004) and on cost when escalation is common (V3 lines 36 and 56, diff X-005).
4. **Against V4:** single ownership means a misread by one owner gets no second look (V4 line 18). Its recheck passes the other owner's quotation while claiming no role sees another's output (V4 lines 13 and 46, diff X-006).

**Concessions**:

- V5 is 1,117 words, above the brief's length, and its best case of 3 calls ignores the zero-call claim case that V2 states (V2 line 25).
- X-007 is a real contradiction: round-1 replay cannot reproduce a revision or the final judgment (V5 lines 15, 16, 56). Only fixed combining rules can be replayed. The challenge needs live calls.
- Step 4 sends a failed quote to challenge while section 3 withholds three matching answers with one failed quote (V5 lines 14, 33). The recovery rule is unclear.
- "Each gives a score and a quote" cannot quote an absence (V5 line 13; diff X-001).
- The stronger fourth reader also changes who decides, so it confounds the challenge effect (diff C-006). V5 has no rule for reference-rater disagreement (diff C-008). Anchoring is a hypothesis, not a result.

**Vote table**:

| Point | Winner | Reason and citation |
|---|---|---|
| S-001 | V1 | V1 and V5 both use one heading per requirement, but V1 is shorter and keeps its loss conditions in one place (V1 lines 9-41); V5 exceeds the length target. |
| S-002 | V5 | V1 and V5 both print each requirement number once on its own heading, and V5 keeps costs and checks findable by number (V5 lines 9, 23, 27, 39, 52, 60); tie-break only. |
| C-001 | V3 | It fixes factor definitions and the mapping, and its example shows two combining rules disagreeing on identical answers, which justifies separate arms (V3 lines 4-10, 18). |
| C-002 | V2 | It maps added, removed and edited evidence to every affected factor, keeps reasons and checks creation separately from a failed comment (V2 lines 13-15). |
| C-003 | V2 | It rejects duplicate, stale, missing or extra rows, checks negation, applies cross-factor rules and retains a high dissent that shows a severe condition (V2 lines 19-21). |
| C-004 | V2 | It counts a concurrent wave once, includes the zero-call case, bounds waiting with a deadline and sums all token work (V2 lines 25-27). |
| C-005 | V1 | It records requested model, served model with evidence and a fingerprint of delivered questions and evidence (V1 lines 20, 28). |
| C-006 | V3 | It replays stored answers for combining rules, compares three starting pairs and verifies equal output before comparing cost (V3 lines 12, 15, 43-46). |
| C-007 | V4 | It freezes the margin and withholding share beforehand and separates a model finding from a role finding (V4 line 50). |
| C-008 | V2 | It resolves rater differences from verified evidence or records them unresolved before scoring, and treats thin coverage as insufficient (V2 lines 37-39). |
| X-001 | V2 | Withholding on unsupported decisive answers avoids demanding a quote for an absence and avoids a silent shift in level (V2 line 19). |
| X-002 | V2 | It accepts a two-of-three score but retains the dissent and withholds on a substantiated severe one (V2 lines 7, 21). |
| X-003 | V2 | It requires three valid answers, so a skipped third cannot hide a severe dissent (V2 lines 7, 21; compare V3 line 15). |
| X-004 | V2 | Frozen cross-factor rules apply to the assembled scores and majority cannot settle a contradiction (V2 line 19). |
| X-005 | V4 | Its table gives separate filing and claim ranges including zero calls, avoiding the aggregate-cost slip in V3 (V4 lines 36-44). |
| X-006 | V2 | All readers get identical evidence and questions with no shared replies, so no subset or passage leaks a selection (V2 lines 5, 27). |
| X-007 | V2 | It always collects all three answers and replays only fixed combiners on them, so replay and design agree (V2 lines 25, 31). |
| A-001 | V4 | QUALIFY: carry over only a settled prior answer; an abstained or unsettled filing factor must stay unsettled, never default, and V4 keeps settled factors and withholds the level (V4 lines 15, 22). |
| A-002 | V4 | QUALIFY: freeze before any call how repeated runs reduce to one per-case result, with split runs reported as unstable; V4 freezes margins and repeats three times (V4 lines 28, 50). |

First comparison worth running (unscored): Compare V2's per-factor two-of-three with retained dissent against V5's one-round challenge plus fixed adjudication, on the same development cases. Hold fixed the factor definitions, the mapping, the evidence packets, the three readers, the frozen scorers, the hidden reference answers and the withholding rules. First replay stored independent answers through the fixed combiners at no new call. Then run the live challenge only on the disputed factors, with a blind tiebreaker on the same disputes as a third arm. My view would change if the challenge corrects no more than it breaks against two-of-three, if correct answers turn wrong more often than a blind tiebreaker would flip them, or if the extra waits add no accuracy over the strong single control. I would then drop V5 for V2.

## Round 2: Rebuttals

### V1 (Single reviewer, sonnet architect), Round 2: rebuttal

**Responses to the criticisms of V1**

Four rivals raised three objections. All three have substance; I answer each and say what changes.

1. **Unquoted wrong "no" and flagged-only conflicts (V2, V3, V4, V5).** Conceded as a defect, not defended. The repair I adopt is V2's: withhold on an unsupported decisive answer (V2 line 19). Counter-evidence that this is not unique to V1: V5 requires a quote on every answer yet concedes it "cannot quote an absence" (V5 round 1 concessions), and V3 treats a missing quote as a missing answer (V3 line 24), so every paper faces the same absence problem. What none supplies is a definition of "decisive". Proposal, mine and untested: an answer is decisive when flipping it would change the mapped level, which code can compute from the counts, the other answers and the frozen cutoffs. A decisive "no" without a located supporting passage withholds; a non-decisive one passes. Likewise a factor conflict from a frozen pair list that is unresolved withholds, as in V2 line 19, rather than being flagged only (V1 line 22). Cost: a higher withheld share, which the comparison must report (R-003, R-005). This replaces V1 lines 12 and 22 and is experimental.
2. **Combining effect "nonexistent", so R-005's third effect goes untested (V3, V5).** Partly rejected. R-005 asks the comparison to separate adding readers, changing who reads and combining answers; each paper supplies its own arm. V1 supplies the control that all three effects are measured against, and V3's and V5's own plans depend on a single-reader arm and an all-negative script (V3 line 43; V5 line 54). I concede V1 should not say combining "does not exist": it should name the replay arms (V2 line 31, V3 lines 43-46) it is compared with.
3. **Worst-case calls 2 versus 1 / 1 (V4).** Conceded in part. A permitted fresh attempt after a failed quote is current practice in the earlier design (merged-output, "Accept only a complete reply"), so any arm with a quote check has a worst case above its first call; V3's and V4's "1 / 1" is the no-retry arm. The comparison must fix one retry policy across arms (diff-analysis shared assumption on single-reader costs). I also concede the missing zero-call best case (V2 line 25).

**Updated assessment of the alternatives**

New evidence from round 1, all of it concessions in the rivals' own statements:
- **V3** concedes that "cost then equals parallel" is wrong (it adds a wait), that it has no expected-cost figure, that its blind third sees a reduced question set, and that its replay needs the third answer on every case (V3 round 1 concessions). I reached the question-set point independently (V1 round 1, weakness 2).
- **V5** concedes that X-007 is a real contradiction and that a quote cannot show an absence (V5 round 1 concessions). It also supplies a cleaner split of effects: one model read three times against three models (V5 line 56).
- **V2** proposes a concrete reduction for repeats: mean exact-match credit over all scheduled runs per case, missing runs scoring zero, stability shown separately (V2 round 1 concessions). It also concedes that its consistency and severe-risk rules are not yet defined.
- **V4** concedes its recheck contradicts "no role sees another's output" (V4 round 1 concessions).

On my criticisms of the rivals: the V2 unavailable-reader point and the V4 inherited-rubric point stand as hypotheses, not findings. No rival rebutted the V3 subset-signal point; V3 conceded it.

**Changed votes and strongest dissent**

**Changed votes (three), each for stated evidence, not for agreement:**
- **C-001 V1 to V2.** The point is "what is judged and combined". V1 combines nothing, and V2 fixes evidence and questions for every reader, then per-factor majority and one mapping, with a counterexample against a final-level vote (V2 lines 5-9). My round-1 vote over-weighted question specificity.
- **X-005 V3 to V2.** V3 concedes it has no expected-cost figure and mis-states cost when escalation is common; V2's fixed three calls and one wait carry no trigger rate to misstate.
- **X-007 V3 to V2.** V3 concedes its replay needs the third answer on every case, which is V2's collection, so replay and design agree there.

Unchanged where the majority differs: S-001 and S-002 (V1 and V5 nearly equal), C-005 (V1 names a delivery fingerprint; V2's denial test should be added), C-006 (V3, plus V5's one-model-three-reads arm), X-001 (V2).

**Strongest dissent.** I do not accept that the points won by V2 are settled. "Unsupported decisive answers" and "frozen consistency rules" are undefined in V2 (V2 round 1 concessions), and a withholding rule that fires often would make a design look safe by returning fewer results. Until withheld share is reported beside accuracy (R-005), V2's R-003 lead is a plan, not evidence. Agreement among five advocates is not accuracy.

**Votes**

| Point | Winner | Reason and citation |
|---|---|---|
| S-001 | V1 | One heading per requirement in brief order after a plain-words block; V5 is near equal and V3 and V4 add a reversal section V1 lacks (V1 lines 3-39). |
| S-002 | V1 | One R-number per heading, none merged or repeated (V1 headings; diff-analysis S-002). |
| C-001 | V2 | Changed: the point includes combining; V2 fixes evidence and questions for all readers, then per-factor majority and one mapping, with a counterexample (V2 lines 5-9). |
| C-002 | V2 | Maps added, removed and edited evidence to every affected factor and checks creation apart from the failed comment (V2 lines 13-15). |
| C-003 | V2 | Fullest withhold list: negation, abstention, duplicate models, contradictions and severe dissent; V1 only flags conflicts (V2 lines 19-21). |
| C-004 | V2 | Zero-call case, one wave with a deadline that gives no level, summed tokens; V1 lacks the zero-call case (V2 lines 25-27). |
| C-005 | V1 | Fingerprint of delivered evidence and questions plus served identity; V2's denial test should be added (V1 lines 28-30; V2 line 27). |
| C-006 | V3 | Stored-answer replay, three pairs, equal-output check first; add V5's one-model-three-reads arm (V3 lines 43-46; V5 line 56). |
| C-007 | V4 | Margin and withholding limit frozen before comparison; V1's repeat noise is undefined (V4 line 50). |
| C-008 | V2 | Rater differences resolved from verified evidence or recorded unresolved before scoring (V2 lines 37-39). |
| X-001 | V2 | Withholds on unsupported decisive answers, avoiding a quote for an absence, which V5 concedes it cannot supply (V2 line 19). |
| X-002 | V2 | Accepts exact two-of-three, labels it an experimental policy change and keeps severe dissent that can withhold (V2 lines 7, 21). |
| X-003 | V2 | Three valid answers and retained dissent, so a skipped third cannot hide a severe condition (V2 lines 7, 21; V3 line 15). |
| X-004 | V2 | Frozen cross-factor rules on assembled scores, majority cannot settle a contradiction (V2 line 19). |
| X-005 | V2 | Changed: V3 concedes no expected-cost figure; V2's fixed three calls and one wait carry no trigger rate (V2 lines 25-26; V3 line 36). |
| X-006 | V2 | Identical evidence to isolated readers, no shared replies, no subset or passage crosses (V2 lines 5, 27). |
| X-007 | V2 | Changed: V3 concedes replay needs the full three answers, which is V2's design, so replay and design agree (V2 lines 25, 31). |
| A-001 | V4 | QUALIFY: carry over only settled answers; an abstained factor stays unsettled and withholds, never defaults or is re-asked out of scope (V4 lines 15, 22). |
| A-002 | V2 | QUALIFY: freeze the per-case reduction before scoring; V2 proposes mean exact credit over scheduled runs with missing runs zero and no favorable selection (V2 line 31). |

First comparison worth running (unscored):

Compare **a single reader with the all-negative script control** against **the same reader with the decisive-negative withholding rule**, then replay stored independent answers from the three small readers through V2's per-factor majority and V3's adaptive pair. Fixed: development cases only, cleaned evidence, five fixed questions and mapping, cutoffs, one retry policy for every arm, a per-case reduction for repeats frozen before scoring, and reference ratings from two independent blind human raters. My view would change if the decisive-negative rule withholds more than a pre-frozen share (the single reader then buys safety by returning less), if a replayed combination beats the strong single reader by more than a frozen margin on corrections minus regressions without raising severe underestimates, or if the three small readers err on different cases. No result is claimed here.

### Parallel three-reader consensus advocate (haiku analyzer), Round 2

**Strongest opposing case**

A strong single reader can be just as accurate while failing less often and using fewer resources; an adaptive pair can save a call on agreement. Specialists offer a real matched-role experiment, and bounded challenge can test whether exposing dissent corrects or corrupts answers. These are legitimate alternatives, not inferior versions of a vote (single paper, sections 4-5; adaptive paper, sections 2 and 5; specialist paper, section 3; challenge paper, section 5).

**Responses to criticisms of parallel consensus**

1. **One failed reader blocks the result, and shared errors pass (single opening, criticism 1; specialist opening, criticism 2).** Conceded. Requiring three valid replies makes the unavailable-reader event the union of required-reader failures, with other validation failures adding further missing results. No independence assumption or numerical failure rate is justified. Report usable coverage and missing predictions against fixed totals, not accuracy only among returned levels (parallel paper, sections 3 and 6). A safe-looking panel that withholds too often loses under its own section 5.
2. **Three calls even when two agree, with no way to price the third (adaptive opening, criticism 2).** The cost objection is correct; the claim that it cannot be tested is not. The full sealed triples permit replay of all three adaptive starting pairs and direct counting of cases where an unread third supplied a severe warning. That estimates call demand and lost dissent, not live adaptive latency or subset effects, which need a later live comparison (parallel paper, section 5; adaptive opening, concessions and unscored comparison). Distinct served identities remain a prerequisite: collapsed stand-ins invalidate the named panel arm rather than authorizing substitution (parallel paper, sections 3-4).
3. **The counterexample does not establish which combiner is right (specialist opening, criticism 2).** Correct, deliberately. It proves that two rules differ on identical answers, not that either is accurate. Independent reference ratings decide correctness. Calling that example accuracy evidence would violate the paper's own no-success statement (parallel paper, sections 1 and 6).
4. **Two readers can share an error, and minority correctness goes untested (challenge opening, criticism 2).** Shared error is conceded, but the second claim is contradicted by the instruction to preserve dissent and measure its correctness (parallel paper, section 3). Make the report explicit: for disputed factors, count majority-right/minority-wrong, minority-right/majority-wrong and unresolved-reference cases; report final-level corrections and regressions separately. Challenge can then be tested on the same disputes with a matched final reader, without treating persuasion as proof (challenge paper, section 5).
5. **Undefined support and severe-risk rules can manufacture apparent safety (single rebuttal, strongest dissent).** Conceded as an unresolved design gap. Neither a quote's presence nor a vote establishes its meaning. The actual rubric must specify contextual support, factor conflicts and severe-risk conditions before any scored call. Until those rules are fixed, the proposal is a test architecture, not an executable completed scorer (parallel opening, concessions; brief, R-001 and R-003). The single rebuttal's one-answer-flip definition is a useful example, but interacting unsupported answers can jointly cross a boundary; checking each alone is insufficient. Proposed clarification: withhold if any rubric-permitted completion of unsupported required answers changes the level or safety status.

**Updated assessment, changed votes and strongest dissent**

- **New evidence is textual, not experimental.** The adaptive opening concedes lost severe dissent, subset signaling and the need for complete triples for replay. The challenge opening concedes that later judgments need live calls. The specialist opening concedes cross-role exposure. These narrow claims; they do not establish performance (respective openings, Concessions).
- **Changed votes:** C-001 moves from V5 to V2. The point includes combining identical questions as well as count ownership, and V2 keeps both fixed before applying its mapping (parallel paper, section 1; single rebuttal, changed votes). C-005 moves from V2 to V1: a delivered-evidence-and-questions fingerprint is a more specific proposed artifact than my generic trusted delivery record (single paper, section 4). It still needs a trusted sender and observed delivery; a fingerprint alone is not proof of receipt.
- **Unchanged disagreement:** I retain V2 on C-006 because collecting full triples supplies the reusable independent-answer comparison. I withdraw the claim that singles versus a mixed-model panel isolates reader count alone. Add a same-model repeated-reader diagnostic at matched call counts to separate repetition from diversity, and keep it distinct from the named, distinct-model panel arm (challenge paper, section 5; adaptive opening, concessions).
- **Strongest dissent:** agreement among advocates cannot fill the missing support and severe-risk definitions, authenticate delivery, or resolve the failed-comment-after-creation failure. Preserve each as unresolved. All confirmation safeguards, two independent blind human raters, separate filing and claim thresholds, fixed totals and no automatic reruns remain mandatory (parallel paper, sections 2, 4 and 6).
- **Carry-over and repeats:** retain unresolved filing factors as unresolved on unrelated claim edits, with no default or out-of-scope reread. Freeze equal repeat counts and mean exact credit over scheduled runs per case, missing runs zero, with stability reported separately; this reduction is for development ranking, not a new majority prediction or a replacement for the single untouched confirmation (parallel opening, concessions; diff, A-001 and A-002).

**Point-by-point ballot**

| Point | Winner | Reason and citation |
|---|---|---|
| S-001 | V2 | Mechanism, evidence, failure, resources, comparison and confirmation remain separately traceable (parallel paper, sections 1-6). |
| S-002 | V1 | One requirement label per heading is the clearest lookup aid (single paper, sections 1-6). |
| C-001 | V2 | Changed: identical questions and evidence plus a single fixed mapping make the combining comparison cleaner (parallel paper, section 1). |
| C-002 | V2 | Added, removed and edited evidence reaches every affected factor; creation is checked separately from failed posting (parallel paper, section 2). |
| C-003 | V2 | Unresolved conflict and supported severe dissent withhold, but the actual frozen rules remain a prerequisite (parallel paper, section 3; parallel opening, concessions). |
| C-004 | V2 | Zero-call cases, one concurrent wave, deadline failure and summed token work are explicit estimates (parallel paper, section 4). |
| C-005 | V1 | Changed: a delivered-packet and questions fingerprint is more specific than a generic delivery record, though still unproved (single paper, section 4). |
| C-006 | V2 | Full independent triples support fixed-rule replay; live roles and challenge still need separate controls (parallel paper, section 5; adaptive opening, concessions). |
| C-007 | V4 | Freeze gain and withholding limits and separate role effects from model effects before ranking (specialist paper, section 5). |
| C-008 | V2 | Resolve reference differences from evidence or record them before scoring, never certify thin coverage (parallel paper, section 6). |
| X-001 | V2 | Unsupported decisive answers withhold; absence cannot be proved by a quote's presence alone (parallel paper, section 3; challenge opening, concessions). |
| X-002 | V2 | Accept a valid two-to-one factor split only after support and severe-dissent checks, experimentally (parallel paper, sections 1 and 3). |
| X-003 | V2 | All three valid replies preserve a severe dissent the agreeing pair would skip (parallel paper, sections 1 and 3; adaptive opening, concessions). |
| X-004 | V2 | Assembled-score consistency applies without a split-only restriction on required checks (parallel paper, section 3). |
| X-005 | V2 | Three calls and one wave avoid misdescribing aggregate adaptive demand as equal whenever escalation is common (parallel paper, section 4; adaptive paper, section 5). |
| X-006 | V2 | Independent replies expose no selected peer passage, unlike the specialist recheck (parallel paper, section 4; specialist opening, concessions). |
| X-007 | V2 | Replay uses complete sealed independent answers only; revisions and adjudication need their own live records (parallel paper, section 5; challenge opening, concessions). |
| A-001 | V4 | QUALIFY Only settled scores carry; an unchanged abstained factor remains unresolved and withholds the level (specialist paper, section 2; parallel opening, concessions). |
| A-002 | V2 | QUALIFY Freeze equal repeats and per-case mean exact credit over scheduled runs, missing runs zero; show stability separately (parallel opening, concessions). |

First comparison worth running (unscored): Parallel factor majority against the strong single-reader control, with script-only, individual panel readers and matched repeated-reader diagnostics. Hold development cases, eligible evidence, rubric, mapping, support checks, retry policy and repeat reduction fixed. Replay sealed triples for combining rules and adaptive call demand, not live latency. Prefer the single reader if the panel fails the pre-frozen gain margin, raises severe misses, or loses too much usable coverage; expand to live challenge or specialists only if development errors identify a concrete unresolved need (parallel paper, section 5; specialist paper, section 5). No experiment was run.

### V3, Adaptive pair plus blind tiebreaker (performance advocate), Round 2

**Strongest opposing case**
Parallel consensus (V2) is the safer way to start. All three answers exist for every judged factor, so a severe dissent is kept and any combining rule can be replayed on one sealed set (V2 lines 7, 21, 31). Equal majority values do not mean equal usable results, because two agreeing low answers can skip a third reader whose supported warning would withhold the level (V2 criticism of V3; diff-analysis X-003). The single reader (V1) stays the control that can end the whole line if nothing beats it beyond repeat noise (V1 line 38). Adaptive escalation adds a trigger rule and saves, at most, calls.

**Responses to criticisms of V3**
1. **A reduced question set signals a dispute, and V3 adds a rule without a new accuracy claim (V1 criticism 2).** Conceded on the first part. Repair, a proposal not yet tested: C gets the same packet and the full question set as A and B, and code reads only the factors that need settling. C's answers on the other factors are stored, so a severe dissent from C can withhold exactly as in V2 line 21. C is a fresh isolated call and holds no trace of why it ran. On the second part I accept that V3 adds no accuracy claim. Its remaining use is as the blind-tiebreak control that V5 needs on identical disputes (V5 line 56) and as the cost arm.
2. **Equal majority values are not equal usable results (V2; V4 criticism 3; V5 criticism 3; X-003).** Conceded. V3 line 15 holds only for the majority value. Replace it with two checkable statements. First, on full triples the settled values of the adaptive and parallel rules are identical on every case. Second, the adaptive price is the number of cases where the unread third answer carries a dissent that V2's severe-dissent rule would have withheld on. V2 notes that sealed triples let this be counted by replay (V2 Round 2, response 2). One guard I propose, untested: also call C when the pair's mapped level is the lowest, where two-level misses sit. Hypothesis: this fires rarely, since neither scorer gave any of 12 holdout items Simple (evidence document, "What it means" item 2). It does not help when a pair agrees on Medium and the truth is Complex, so that miss stays invisible.
3. **Contradiction at claim (V4 criticism 3; V5 criticism 3; X-004).** Conceded as a drafting fault. Resolution: the claim restriction says which factors C may read, namely changed-evidence factors, and says nothing about what triggers C. Triggers are a split or a conflict with a counted fact. A changed count re-rates every factor it affects (requirements R8), so a conflict-flagged factor is already inside the changed set. This replaces V3 lines 21 and 27.
4. **"Cost then equals parallel" and aggregate cost (V5 criticism 3; X-005).** Conceded: V3 line 56 is wrong. With trigger rate p, expected calls are 2 + p and expected waits 1 + p, against 3 and 1 for parallel. Adaptive saves (1 - p) calls and never saves a wait, so it loses on time to a usable result whenever it fires. p is a replay quantity, not a figure I have.

**Updated assessment, changed votes and strongest dissent**
- **New text evidence.** V1 adopts V2's withholding rule and defines a decisive answer as one whose flip changes the mapped level (V1 Round 2, response 1). That is the idea behind V3's level-sensitive trigger (diff-analysis U-003), so it now has independent support. V2 concedes that requiring three valid replies makes a failed reader block the result (V2 Round 2, response 1), while V3 needs only two valid answers when they agree (V3 line 24, C stands in for a missing answer). That coverage point has not been voted on yet and is a hypothesis. V2 also offers to replay all three adaptive pairs from its triples, so the first adaptive test needs no live run.
- **Changed votes (two).** X-001 V5 to V2: V5 concedes it cannot quote an absence (V5 Round 1 concessions), and V3 line 24 has the same gap. V2 withholds only on a decisive unsupported answer (V2 line 19), and its Round 2 clarification covers answers that cross a boundary together. A-002 V4 to V2: V2 is the only paper that supplies a concrete reduction for repeats, mean exact credit over scheduled runs with missing runs scored zero (V2 Round 2); V4 freezes margins but not the reduction (V4 line 28).
- **Unchanged against the majority.** C-006 stays V5: every paper now concedes that single versus mixed panel confounds reader count with model diversity, and V1 and V2 both patch it with V5's arm (V5 line 56).
- **Strongest dissent.** The eight points V2 won in round one are textual preferences, not data. The one measurable trade-off is hidden severe dissent against usable coverage under reader failure. Neither is measured, and V2's decisive and severe-risk rules are undefined (V2 Round 2, response 5). A withholding rule that fires often looks safe by returning fewer results, so withheld share must sit beside accuracy (R-005).

**Vote table**
| Point | Winner | Reason and citation |
|---|---|---|
| S-001 | V1 | Seven sections in the order of R-001 to R-006, one requirement each, so a reader checks them one by one (V1 lines 9-39); V3 splits R-001 over three sections and joins R-002 with R-003 (V3 lines 3-20). |
| S-002 | V1 | One requirement number per heading, R-001 to R-006, none repeated or merged (V1 lines 9-39); V3 prints R-001 twice and pairs R-002 with R-003 (V3 lines 3, 17, 20). |
| C-001 | V2 | Every reader gets identical cleaned evidence and the same judgment questions, counts made once, per-factor majority then one frozen mapping, with a counterexample against a final-level vote (V2 lines 5-9); V3's third reader gets a reduced question set (V3 line 8). |
| C-002 | V2 | Added, removed and edited evidence mapped to every affected factor, old answers and reasons kept, creation established separately from the comment failure (V2 lines 13-15). |
| C-003 | V2 | Fullest check list: duplicate, stale, extra, negation, cross-factor consistency, abstention, ties, duplicate models, and substantiated severe dissent withholds (V2 lines 19-21), though its severe-risk rules still need defining (V2 Round 2, response 5). |
| C-004 | V2 | States the zero-call and three-call cases, one wave, time as slowest call plus checks with a deadline that gives no level, summed tokens and one combiner (V2 lines 25-27); V3 lacks the claim zero-call case (V3 line 36). |
| C-005 | V1 | Records requested model, served model with evidence and a fingerprint of delivered evidence and questions, the only proof of what arrived (V1 lines 28-30). |
| C-006 | V5 | Separates adding readers (one model read three times against three models), changing who reads and combining by replay, and adds the blind-tiebreak arm on identical disputes (V5 lines 54-56); V3 compares single with pair plus C, which mixes count and diversity (V3 line 44). |
| C-007 | V4 | Loss margins and withholding limits frozen before scoring, plus worsening severe misses and role-versus-model checks (V4 line 50); V3 says "most items" with no threshold (V3 line 56). |
| C-008 | V2 | Rater disagreement resolved from verified evidence or recorded unresolved before scoring, and insufficient coverage is not success (V2 lines 37-39); V3 has no such rule (V3 line 53). |
| X-001 | V2 | Changed: withholds only on an unsupported decisive answer, so no quote is demanded for an absence, which V5 concedes it cannot supply (V2 line 19; V5 Round 1 concessions); V3 line 24 has the same gap. |
| X-002 | V2 | Accept an exact two-of-three at once, keep the dissent, withhold only if it shows a severe condition (V2 lines 7, 21); reopening as in V5 line 16 is a separate arm. |
| X-003 | V2 | Requires three valid answers and withholds on substantiated severe dissent, so a skipped third answer cannot hide it (V2 lines 7, 21); V3 concedes the dissent is never recorded (V3 line 15). |
| X-004 | V2 | A contradiction among assembled scores is withheld and never settled by majority, with no extra reader outside the split rule (V2 line 19); V3 lines 21 and 27 conflict. |
| X-005 | V2 | Fixed three calls and one wait on judged items leave no variable aggregate to misstate (V2 lines 25-26); V3 line 56 says cost equals parallel but its worst case adds a wait (V3 line 36). |
| X-006 | V2 | No reader sees another reader's output or a selected passage (V2 line 27); V4 lines 13 and 46 conflict. |
| X-007 | V2 | Combiners are fixed rules replayed on the same frozen independent replies, so every arm can be reproduced (V2 line 31); V5 line 56 cannot reproduce round 2 or the final judgment (V5 lines 15-16). |
| A-001 | V4 | QUALIFY: carry over only a settled, quote-valid prior answer; an unsettled or abstained factor stays unsettled until its own evidence changes, with no default and no reread of unchanged factors (V4 lines 15, 22); V3 line 21 says "the rest carry over" without that condition. |
| A-002 | V2 | Changed. QUALIFY: freeze one reduction before scoring; V2 proposes mean exact credit over scheduled runs per case, missing runs zero, stability reported separately, never favorable selection (V2 line 31; V2 Round 2); V4 freezes margins but no reduction (V4 line 28). |

First comparison worth running (unscored):
- **Approaches:** the adaptive pair rule against V2 parallel factor majority, both replayed from the same sealed answers of the three small readers, on all three starting pairs, with three trigger variants (any split, only a level-changing split, plus the lowest-level guard).
- **Fixed:** development cases, cleaned packets, the full question set for every reader including C, factor definitions, the mapping, the frozen severe-dissent rule, one retry policy, per-call served-identity evidence, and reference ratings from two independent blind human raters.
- **Step one:** check that settled values are identical on every case. Step two: count the trigger rate p, the cases where the unread third answer holds a dissent the parallel rule would withhold on, and usable coverage when one reader's reply is missing.
- **What would change my view:** any case with different settled values, hidden severe dissents the guards do not catch, or p near 1 would end the adaptive arm in favor of V2. A hidden-dissent count near zero with p well below 1 would keep it as a call-saving arm. This is a replay of stored answers, not a measured result, and live waits and blindness still need a later comparison.

### V4 (Factor specialists, QA advocate), Round 2: Rebuttal

**Strongest opposing case**

A cheaper design answers most of what V4 asks. Collect one sealed triple of independent answers per case (V2 lines 25, 31) and every combining rule, every adaptive pair and the single reader can be compared by replay with no new calls. V4 cannot be replayed that way, because its role questions are new live calls, and each factor has one owner, so a misread gets no second look (V4 line 18). The latest worked example also keeps only five factors, so the specialist split may shrink to almost nothing (checked below). The single reader remains the control that can end the line (V1 line 38).

**Responses to the criticisms of V4**

1. **Recheck passes the other owner's quotation, contradicting "no role sees another's output" (V1 criticism 3, V2 criticism 3, V3 criticism 3, V5 criticism 4; X-006).** Conceded, and repaired. Strike "the other owner's quotation" from V4 line 13. A flagged owner gets the same full packet and the counts, plus only the name of the flagged pair, never another owner's quotation or score. That still tells the owner a flag exists, the same subset signal V3 conceded (V3 round 1). So run two arms: a fresh re-read told nothing (a repeat-noise control) and a flag-told re-read. The difference is the influence of the flag. Any re-read stays experimental, a change to the withhold-on-disagreement policy.
2. **No second look at a single owner's factor (V3, V5; V4's own counterexample).** Conceded as inherent, not explained away. Two limits on the damage: V2 and V3 majorities also pass a shared error when two readers agree (V2 line 21, V3 line 15), and a script can flag part of the V4 counterexample, for example a counted link to an issue already closed as rejected while Options is 0. That flag is untested. The experiment must count owner-only misses against the generalist pair.
3. **Filing worst case is 4 calls (V3 criticism 3).** Correct: filing is 2 best and 4 worst, 1 to 2 waits (V4 line 41), above V2 and V3, below V5. Expected calls are 2 plus the flag rate f, which is a counted quantity. It can be measured only on live role answers, not by replaying generalist triples (concession to V2's replay-first point).
4. **Roles own Authority and Options, which the latest worked example dropped (V1 criticism 3).** I checked the source. The five-factor example scores Size, Breadth and Coupling by script, and judges only Unknowns (two yes/no questions) and Consequence (three), and drops Authority and Options because most issues landed on the bottom score (ENGINE-EXPLAINED lines 28-38). The requirements leave the factor set undecided (ENGINE-REQUIREMENTS lines 34-36). So V4 line 12 must read as rubric-agnostic: owners are groups of the frozen rubric's judged questions. Under the five-factor example that is Role U (Unknowns, two questions) and Role S (Consequence, three), against a generalist reading all five. The specialist gain shrinks to question-group focus. Hypothesis to test: the hand check found 3 wrong lowest Consequence scores among 9 (merged output, "What makes a rating usable"), so Consequence is the factor where focus should help most. If the five-factor rubric is frozen, V4's expected benefit is smaller and its case is correspondingly weaker.
5. **Same gap as V1 on unquoted negatives.** Not raised against V4 but true: V4 line 22 requires a quote only for an affirmative answer, as does ENGINE-EXPLAINED line 36 ("A 'no' needs no quote"). I take the V2 rule as refined by V1 and V2: withhold on an unsupported answer that is decisive, meaning a rubric-permitted completion of the unsupported answers, alone or jointly, could change the level (V1 round 2, V2 round 2).

**Updated assessment, changed votes and strongest dissent**

New evidence is textual only. ENGINE-EXPLAINED lines 28-38 narrow V4. V1 and V2 now define decisive negatives (V1 round 2 response 1, V2 round 2 response 5). V3 concedes that its blind third sees a reduced question set and that its replay needs full triples (V3 round 1 and round 2). V5 concedes that it cannot quote an absence and that replay cannot reproduce its later rounds.

Changed votes (eight), each for stated evidence:
- **S-001 V5 to V1:** V5 concedes it exceeds the brief's length (V5 round 1); V1 is equal on structure and shorter.
- **C-004 V4 to V2:** V2 states a deadline that yields no level and summed token work (V2 lines 25-27); V4 has no timeout rule and its token ratio is a guess (V4 line 44).
- **C-005 V2 to V1:** a fingerprint of delivered evidence and questions is the more concrete artifact (V1 line 28); V2 concedes this (V2 round 2). It still needs a trusted sender, which V2 supplies.
- **C-006 V3 to V5:** V3 concedes it mixes reader count with diversity (V3 round 1); only V5 line 56 names one model three times against three models.
- **C-007 V3 to V4:** V3 concedes its "most items" threshold is unfrozen (V3 round 1). Neither paper gives a number; V4 line 50 at least freezes the rule beforehand.
- **X-001 V5 to V2:** V5 cannot quote an absence; V2 line 19 withholds only when the unsupported answer is decisive.
- **X-006 V3 to V2:** V3's blind third signals a dispute through its reduced question set (V3 round 1 concession); V2 sends all readers the same packet (V2 lines 5, 27).
- **X-007 V3 to V2:** V3's replay needs the full triple on every case, which is V2's collection (V3 round 1 concession).

Unchanged against the majority: **C-003 stays V5.** V2 concedes its support and severe-risk rules are undefined (V2 round 2 response 5), while V5 lines 29-37 state checks that code can run now.

**Strongest dissent.** Convergence on V2 is textual preference, not data. A rule that withholds often looks safe by returning fewer results, so withheld share must sit beside accuracy (R-005). And replay-first cannot test roles, challenge or anchoring, since those need live calls. Agreement among advocates is not accuracy.

**Votes**

| Point | Winner | Reason and citation |
|---|---|---|
| S-001 | V1 | Changed: one heading per requirement after a plain-words block and shorter than V5, which concedes it runs long (V1 lines 3-39; V5 round 1). |
| S-002 | V1 | One R-number per heading, none merged or repeated (V1 lines 9-39). |
| C-001 | V2 | Identical evidence and questions for every reader, per-factor majority and one frozen mapping, with a counterexample against a final-level vote (V2 lines 5-9). |
| C-002 | V2 | Maps added, removed and edited evidence to every affected factor and checks creation apart from the failed comment (V2 lines 13-15). |
| C-003 | V5 | Code checks one row per reader per factor, duplicates before collapse, negation, factor conflicts and an unrebutted one-level drop; V2's rules are undefined (V5 lines 29-37; V2 round 2). |
| C-004 | V2 | Changed: a deadline that yields no level, zero-call case and summed token work, where V4 has no timeout rule (V2 lines 25-27; V4 line 44). |
| C-005 | V1 | Changed: fingerprint of delivered evidence and questions plus served identity, still needing a trusted sender (V1 lines 28-30; V2 line 27). |
| C-006 | V5 | Changed: separates adding readers (one model three times against three models), who reads and combining by replay, plus a blind-tiebreak arm (V5 lines 54-56). |
| C-007 | V4 | Changed: states loss conditions and freezes the margin and withholding share beforehand, though no number is given by any paper (V4 line 50; V3 line 56). |
| C-008 | V2 | Resolves rater differences from verified evidence or records them unresolved before scoring (V2 lines 37-39). |
| X-001 | V2 | Changed: withholds on an unsupported decisive answer, so no quote is demanded for an absence (V2 line 19; V1 round 2). |
| X-002 | V2 | Accepts an exact two-of-three, labels it an experimental policy change and keeps a severe dissent that can withhold (V2 lines 7, 21). |
| X-003 | V2 | Requires three valid answers so a skipped third cannot hide a severe dissent (V2 lines 7, 21; V3 line 15). |
| X-004 | V2 | Frozen consistency rules on assembled scores, majority cannot settle a contradiction, no extra reader (V2 line 19). |
| X-005 | V2 | Fixed three calls and one wait carry no trigger rate to misstate (V2 lines 25-26; V3 round 2 response 4). |
| X-006 | V2 | Changed: identical packet and questions to every reader, so no subset or passage signals a dispute (V2 lines 5, 27). |
| X-007 | V2 | Changed: replay uses the full sealed triple only, which is the design V2 runs (V2 lines 25, 31). |
| A-001 | V4 | QUALIFY: carry over only settled answers; an abstained factor stays unsettled and withholds the level, never defaults or is re-asked out of scope (V4 lines 15, 22). |
| A-002 | V2 | QUALIFY: freeze the reduction before scoring; mean exact credit over scheduled runs with missing runs zero, stability shown separately, for development ranking only (V2 round 2). |

First comparison worth running (unscored):

Two role-owned readers against two undifferentiated readers answering all judged questions, on the same two models, then with models swapped, on the development cases with the strong single reader and the script-only arm as controls. Add the repeat-noise re-read and the flag-told re-read as two arms. Fixed: the frozen rubric (five-factor example or seven-factor, whichever is frozen), cleaned evidence, mapping, counts by script, one retry policy, a per-case repeat reduction frozen before scoring, and two independent blind human raters. My view would change against V4 if the role pair does not beat the generalist pair by a margin frozen beforehand, if regressions match or exceed corrections, if owner-only misses exceed those of the generalist pair, or if swapping models moves results more than swapping roles. No result is claimed here.

### V5 (Adversarial challenge and adjudication, sonnet analyzer), Round 2: rebuttal

**Strongest opposing case**

Replay first is the stronger plan. Collect one sealed triple of independent answers per case (V2 lines 25, 31), and every combining rule, every adaptive pair and the single-reader comparison can be tested with no new call. Spend live calls only if that replay shows disputes that could change a level. A challenge adds three costs: more calls, a risk of anchoring, and a stronger final reader that changes who decides. A single reader that matches the others within repeat noise ends the whole line (V1 line 38). V2's parallel design also keeps every dissent and states its coverage cost openly (V2 round 2, response 1). All of this is right, and the staged plan below adopts it.

**Responses to the criticisms of V5**

All four rivals raised the same three objections (V1, V2, V3 and V4 criticisms of V5).

1. **Replay cannot reproduce round 2 or the final judgment (diff X-007).** Conceded, and repaired. Replace the last sentence of V5 line 56. Stage 1 replays only fixed combiners (per-factor majority, final-level vote, withhold on disagreement, adaptive pairs) on sealed round-1 triples, with no new call. Stage 2 is the live challenge, run only on the disputed factors and compared with matched controls. No stage claims the other's evidence.
2. **A stronger fourth reader confounds the challenge effect (V1, V2, V3, V4; diff C-006).** Conceded, and repaired. Fix one adjudicator model and also use it as the blind tiebreaker on the identical disputes, reading the evidence only. The only difference between the two arms is whether it sees the sealed positions and quotes. The strong single control reads every factor, so model strength is read from that comparison, not from the challenge. The three-way split of effects stands: one model read three times against three models (V5 line 56, which V1, V2 and V3 adopted), a model swap at equal count, and combining by replay.
3. **Worst case 7 calls and 3 waits (V1, V3, V4; V5 line 44).** Conceded, with new evidence that makes it worse. In the earlier check two scorers matched on 58 of 84 factor values (`docs/reference/complexity-rescore-evidence.md`, Totals), about two differing factors per item. Hypothesis, carried over from seven factors to three readers: disputes are typical, so best-case 3 calls is rare and expected cost sits near the worst case. Two limits: V4 shows the latest worked example judges only two factors (V4 round 2, response 4), which lowers the dispute rate; and the rate comes from replay of triples, not from my paper. Repair, untested: open round 2 only for a decisive dispute, one whose possible resolutions change the mapped level (V1 round 2, response 1; V3 U-003). Keep a non-decisive split's dissent in the record without a challenge. Each reader gets one challenge call covering all its disputed factors, so round 2 is at most 3 calls and one wait. Test any-split against decisive-only as two arms.
4. **Anchoring and no test that the dissenter was right (V2, V3).** Anchoring is a named risk of V5 (V5 line 19) and the main measure. For every dispute record minority-right, majority-right and unresolved-reference cases (V2 round 2, response 4), then count correct answers turned wrong by exposure against the blind tiebreaker.

**Updated assessment, changed votes and strongest dissent**

- **New evidence is textual.** V3 concedes its blind third saw a reduced question set and that equal majorities hide lost dissent (V3 round 2, responses 1 and 2). V4 concedes its recheck contradicts its isolation claim and that its factor set is undecided (V4 round 2, responses 1 and 4). V1 and V2 now define decisive unsupported answers (V1 round 2, response 1; V2 round 2, response 5). V2 adds a same-model repeated-reader diagnostic (V2 round 2, point on C-006).
- **Changed votes (four), each for stated evidence:**
  - **C-001 V3 to V2:** V3 concedes the third reader's reduced question set (V3 round 2, response 1); V2 sends all readers identical questions, which keeps the comparison unconfounded (V2 lines 5-9).
  - **C-006 V3 to V5:** V3 concedes pair-plus-third mixes reader count with diversity (V3 round 1); V1, V2 and V3 adopt V5's one-model-three-reads arm. I disclose my interest. The arm is only credible with the matched adjudicator control in response 2.
  - **X-005 V4 to V2:** V4's cost depends on an unmeasured flag rate (V4 round 2, response 3), and V2's three calls and one wave carry no trigger rate to misstate (V2 lines 25-26).
  - **A-002 V4 to V2:** V2 is the only paper with a concrete reduction, mean exact credit over scheduled runs with missing runs zero (V2 round 2); V4 freezes margins but not the reduction (V4 line 28).
- **Unchanged against some rivals:** C-003 stays V2. V4 votes V5 because V2's severe-risk rules are undefined (V4 round 2). That is true, but V5 lines 14 and 33 disagree about a failed quote (conceded in round 1) and route factor conflicts to a person without a rule. S-002 stays V5 as a tie-break only.
- **Strongest dissent.** Convergence on V2 is a preference among written plans, not data. A replay-only plan cannot measure whether exposure to an opposing quote corrects or corrupts a reader, and a two-of-three majority passes any error two readers share. A withholding rule that fires often looks safe by returning fewer results, so withheld share must sit beside accuracy (R-005). Agreement among advocates is not accuracy.

**Votes**

| Point | Winner | Reason and citation |
|---|---|---|
| S-001 | V1 | One heading per requirement after a plain-words block, shorter than V5, which exceeds the length target (V1 lines 3-41). |
| S-002 | V5 | Tie with V1, one R-number per heading; tie-break only (V5 lines 9-60; V1 lines 9-39). |
| C-001 | V2 | Changed: identical questions and evidence for all readers, per-factor majority and one frozen mapping, with a counterexample (V2 lines 5-9). |
| C-002 | V2 | Maps added, removed and edited evidence to every affected factor and checks creation apart from the failed comment (V2 lines 13-15). |
| C-003 | V2 | Fullest withhold list with dissent retained, though its severe-risk rules need defining (V2 lines 19-21; V2 round 2, response 5). |
| C-004 | V2 | Zero-call case, one wave, deadline giving no level and summed token work (V2 lines 25-27). |
| C-005 | V1 | Fingerprint of delivered evidence and questions plus served identity (V1 lines 20, 28). |
| C-006 | V5 | Changed: separates reader count, who reads and combining, and adds a blind-tiebreak arm, valid with the matched adjudicator control (V5 lines 54-56). |
| C-007 | V4 | Margin and withholding share frozen beforehand, and role and model effects kept apart (V4 line 50). |
| C-008 | V2 | Rater differences resolved from verified evidence or recorded unresolved before scoring (V2 lines 37-39). |
| X-001 | V2 | Withholds only on an unsupported decisive answer, so no quote is demanded for an absence (V2 line 19; V1 round 2, response 1). |
| X-002 | V2 | Accepts exact two-of-three as an experimental change with dissent kept and severe dissent withholding (V2 lines 7, 21). |
| X-003 | V2 | Requires three valid answers so a skipped third cannot hide a severe dissent (V2 lines 7, 21; V3 line 15). |
| X-004 | V2 | Frozen cross-factor rules on assembled scores, majority cannot settle a contradiction (V2 line 19). |
| X-005 | V2 | Changed: three calls and one wave carry no trigger rate to misstate (V2 lines 25-26; V3 round 2, response 4). |
| X-006 | V2 | Identical packet and questions for every reader, no subset or passage crosses (V2 lines 5, 27). |
| X-007 | V2 | Replay uses the full sealed triple only, which is the design V2 runs; V5 concedes its own contradiction (V2 lines 25, 31). |
| A-001 | V4 | QUALIFY: carry over only settled answers; an abstained factor stays unsettled, never defaults or is re-asked out of scope (V4 lines 15, 22). |
| A-002 | V2 | QUALIFY: freeze one reduction before scoring, mean exact credit over scheduled runs with missing runs zero, stability shown apart, for development ranking only (V2 round 2). |

First comparison worth running (unscored): Compare V2's per-factor two-of-three with retained dissent against V5's challenge on the same development cases, in two stages. Stage 1 replays sealed triples through the fixed combiners and counts dispute rate, decisive disputes and lost severe dissent. Stage 2 runs the live challenge only on decisive disputes, against a blind tiebreaker by the same adjudicator model on identical disputes, a same-model three-read arm, and the strong single control. Fixed: development cases, cleaned evidence, identical questions for every reader, factor definitions, mapping, retry policy, per-call served identity, the per-case repeat reduction and reference ratings from two independent blind human raters. My view would change, and I would drop V5 for V2, if the challenge corrects no more than it breaks, if anchoring flips exceed the blind tiebreaker's, or if few disputes are decisive. No result is claimed here.

## Independent fault check

## Invariant Probe Results

### In plain words

Background: The debate agreed on 18 of 19 points but not on which comparison to run first (convergence-round2.json:2-9). This checks the proposed rules, not measured accuracy. Majority voting is experimental.

What each answer does: No answer needed.

Risks: Reusing the wrong filing result, overlooking conflicting evidence or dropping incomplete readings can change which method wins. A failed comment after creation remains a separate unresolved filing problem, not a scoring fix or a finding counted here (prior placement, Filing; parallel proposal §2).

### Round 2.5: Fault-Finder Analysis

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | An unrelated claim edit can clear a filing abstention. | ADDRESSED | HIGH | It cannot. Keep the factor unresolved, withhold the level and do not ask again, even when there are zero new questions (diff-analysis.md:88; round2-V2.md:21,44; parallel proposal §4). |
| INV-002 | state_variables | One filing score can seed every replay of the same evidence. | UNADDRESSED | HIGH | A supported 2-to-1 split settles a factor for majority voting but not for withholding on disagreement. An unrelated claim edit must preserve two different states. Matching repeat numbers alone does not identify the rule. Share the verified input, but bind each claim to the filing state for its own rule and repeat, including gaps (parallel proposal §§1-2,5; round1-V2.md:31; round2-V2.md:21,43-45; prior placement, Claiming the work, steps 3-4). |
| INV-003 | guard_conditions | Testing one unsupported answer at a time catches every decisive gap. | ADDRESSED | HIGH | With a boundary at 7, a subtotal of 5 and two unsupported zeros worth one each, neither flip changes the level alone. Both together do. The revised rule tests every permitted completion jointly for a level or safety change and withholds here (round2-V1.md:7 versus round2-V2.md:13; example only). |
| INV-004 | guard_conditions | Three identical factor scores mean no material conflict remains inside that factor. | UNADDRESSED | HIGH | In the five-factor illustration each reader cites a different consequence: publication, changed checks, unattended operation. Each scores 1. With the other factors totaling 3, that gives Simple. If all three apply, the override gives Medium. No high score dissents. Check the underlying statements against each other and the same scope before voting. Do not simply add quotes about mutually exclusive alternatives. The support and severe-conflict rules are still undefined (ENGINE-EXPLAINED.md:34,47-51; parallel proposal §§1,3; round2-V2.md:13). |
| INV-005 | count_divergence | A missing repeat can be dropped or a majority of repeats scored as one hit. | ADDRESSED | HIGH | Two hits and one missing prediction give 2/3, not 2/2 or 1. Use matched scheduled runs for development only. In confirmation, 9/10 at filing and 7/10 at claim fail despite 16/20 pooled. A blocked eligible claim remains a separate miss (round2-V2.md:21,45; parallel proposal §6; prior placement, Score filing and claim separately). |
| INV-006 | count_divergence | Three calls to one model versus three to different models measures the gain from adding readers. | UNADDRESSED | HIGH | Both sides buy three readings. Even a large gain here says nothing about one versus three readings of the same model. Compare one against three of that model under a fixed aggregation policy, then the two triples for diversity, then change only the rule on identical replies. Keep intentional repetition separate from unintended substitutions. This comparison remains split, not decided (convergence-round2.json:147-164; round2-V5.md:12; round2-V2.md:19). |
| INV-007 | collection_boundaries | An empty assignment, one missing reply and duplicate answers can all be handled by checking length. | ADDRESSED | HIGH | Zero questions require zero replies. For one question, two copies from the first reader and one from the second still total three. Required reader-question pairs are checked before merging duplicates, so the panel withholds rather than treating copies as votes (prior placement, Accept only a complete reply, steps 1-2; parallel proposal §§1,3-4). |
| INV-008 | collection_boundaries | Complete triples alone suffice to estimate every method’s usable coverage. | UNADDRESSED | HIGH | Two valid readers agree and the third abstains. The parallel rule withholds, but the first reader alone and a pair that never calls the third can still answer. Dropping the case or failing every method erases that difference. Keep each scheduled slot and failure; apply validity checks to the readers each method requires. An absent third cannot count as evidence of no hidden dissent (round2-V2.md:43; round2-V3.md:42-45; parallel proposal §§3,5-6). |
| INV-009 | interaction_effects | A claim that changes only a count can reuse the filing decision about whether an unsupported negative matters. | UNADDRESSED | HIGH | At filing, 5 or 6 is Simple. One extra counted point at claim makes the same uncertainty 6 or 7, Simple or Medium. No reader is needed, but carrying only the accepted value loses the alternative. Preserve support gaps and rerun joint support, conflict and severe-dissent checks on the whole updated result even with zero calls. The rule for carrying a nondecisive gap is missing (ENGINE-EXPLAINED.md:47-49; parallel proposal §§2-4; round2-V2.md:13,21). |
| INV-010 | interaction_effects | Matching the final reader and disputes isolates the effect of seeing opposing arguments. | UNADDRESSED | MEDIUM | If only scores 0 and 2 are offered and 1 is right, a blind reader may choose 1. The exposed reader must choose a cited position or neither. This tests different allowed answers as well as exposure. Match permitted scores, abstention and evidence checks, or report the combined effect only. Relevant only if the later live comparison is retained (challenge proposal §1, steps 5-7; round2-V5.md:11-14). |
| INV-011 | sufficiency_challenge | Selecting three names and recording a fingerprint proves three isolated readings of the right material. | ADDRESSED | HIGH | A swapped packet can keep the same quoted sentence. Selection (review/panel.py:686-727) must lead to trusted observation of the exact evidence and questions delivered (round2-V2.md:18), then matching service evidence, complete replies and distinct models (review/decide/eval/evidence.py:351-369,382-395). Its access check at 313-317 only covers a different route. Require demonstrated denial of private answers separately (parallel proposal §4). Substitution invalidates the named comparison, not just a vote (review/data/review-tiers.default.json:31; round2-V2.md:10). These are proposed prerequisites, not demonstrated controls. |
| INV-012 | sufficiency_challenge | A verified final level tells whether the minority was right on each factor. | UNADDRESSED | HIGH | The parallel proposal §1 maps both (yes, no) and (no, yes) to Medium. Independent outcome review, scope checks, resolution and sealing (CONSOLIDATED-APPROACH.md:24-25; parallel proposal §6) can establish Medium without distinguishing those answers. Before counting correct dissent or a correct answer turned wrong (round2-V2.md:12; round2-V5.md:14), require independent evidence for that specific factor and scope. Otherwise record it as unresolved and score only the supported level. |

### Summary

- **Total findings**: 12 (11 HIGH, 1 MEDIUM, 0 LOW)
- **ADDRESSED**: 5
- **UNADDRESSED**: 7
  - HIGH: 6
  - MEDIUM: 1
  - LOW: 0
- **Open HIGH IDs**: INV-002, INV-004, INV-006, INV-008, INV-009, INV-012
- **Verdict**: FAIL. The open high findings block agreement on a valid scoring comparison.

## Round 3: Final arguments

### V1 (Single reviewer, sonnet architect), Round 3: final argument

**Updated position**

V1 stays what it was: the control every other arm must beat, and the arm that ends the line if nothing beats it beyond a frozen margin (V1 line 38). I now carry V2's joint-completion rule for unsupported answers (V2 round 2, response 5) and the specifications below. Each is a proposed rule to freeze before any scored call, not a demonstrated control, and agreement among advocates is not accuracy. The six open high findings (invariant probe: INV-002, 004, 006, 008, 009, 012) block a valid comparison until the rubric defines support and severe conflict, so I treat them as prerequisites of any first test.

**Responses to the six open high findings**

1. **INV-002, one filing score seeding every replay.** Share the verified input, never the answer state. Key every result as (arm, rule, reader slot, repeat). A claim run reads only the filing state with the same key, including unsettled factors and unsupported-answer records. For V1, reader R repeat k at claim reads R repeat k at filing. In a replay, a 2-to-1 split is settled under majority and unsettled under withhold-on-disagreement, so each rule carries its own state. A missing key makes that arm's claim a miss, never a borrowed state (V1 lines 16 and 20; V2 round 2, carry-over and repeats paragraph).
2. **INV-004, identical factor scores hiding conflicting evidence.** V1 decides per question, not per factor score: store each question's answer and quote. Before mapping, code checks that every "yes" quote comes from a frozen class of requested-work sources (title, criteria, requirement text), not rejected alternatives or background, and that two quotes on one factor do not describe mutually exclusive scopes. A failed or cross-class pair is a conflict; a conflict that could change the level or the Consequence override withholds. The source classes and the exclusive-scope pair list must be frozen with the rubric (ENGINE-EXPLAINED lines 34, 47-51; V1 line 22 replaced).
3. **INV-006, three calls to one model versus three models.** Both buy three readings, so neither measures adding readers. Order of effects: (a) one reading against three readings of the same model, which V1's own three repeats supply when each is a fresh context with served identity confirmed; (b) that same-model triple against a mixed-model triple, which measures diversity; (c) change only the rule on identical stored replies. Intentional repetition stays separate from unintended substitution: a silent failover invalidates the named arm (V1 lines 20 and 34; V2 round 2, point on C-006). V5's "one model three times against three models" measures (b), not (a).
4. **INV-008, complete triples as the coverage base.** Keep every scheduled slot (reader, repeat, attempt) with its outcome: valid, missing, abstained, duplicate. Never drop a case lacking a full triple. Each method's coverage is computed over the slots it requires: V1 needs one, parallel needs three, adaptive needs two plus a conditional third. An absent third answer is never read as "no hidden dissent". Whether V1's one-slot coverage exceeds a panel's is a hypothesis for the test to measure.
5. **INV-009, a count change reusing the filing decision.** Carry the gap, not only the accepted value. For every unsupported answer store the value taken and its permitted alternative. At claim, recompute the range of totals over all permitted completions, jointly (V2 round 2, response 5), against the updated counts and the safety override, with zero new calls if nothing else changed. At filing an unsupported point worth 1 gives 5 or 6, both Simple; one more counted point at claim gives 6 or 7, a level change, so the claim withholds and does not reread, which keeps changed-evidence-only scope (R-002; V4 lines 15, 22).
6. **INV-012, a verified level proving per-factor correctness.** Conceded. Two independent blind human raters give a level per scope. V1 therefore scores level-exact accuracy only. A claim that a reader's answer to one question was wrong, or that severe misses concentrate in Consequence (V1 line 38), counts only where the raters independently recorded that question and scope; otherwise it is unresolved and unscored.

**INV-010 (medium)** concerns exposure to an opposing argument, which V1 has no arm for. Not pertinent here; it binds only a later live challenge.

**Remaining disagreement, concessions and strongest dissent**

**Changed vote (one): C-006 V3 to V2.** The open finding INV-006 shows V5's decomposition measures diversity, not reader count, and V3 concedes single versus pair-plus-third mixes the two. V2 round 2 withdraws the confounded claim and adds a matched-count same-model repeated-reader diagnostic next to fixed-rule replay of sealed triples, which is the nearest to the order in my response 3. This is a vote on merits; it may leave C-006 split, and I do not move it to reach agreement.

**Concessions.** V1 has no internal check against an error it shares with itself; a single reader's wrong "yes" with a valid quote passes. The delivery fingerprint is recorded by the sender, so it shows intent, not receipt (INV-011): it needs trusted observation of the exact evidence and questions delivered, matching service evidence and a demonstrated denial of private answers. "About a third of a three-reader vote" in tokens remains an unmeasured plan figure. The rules in responses 1 to 5 are proposals; none has run.

**Strongest dissent.** Agreement on 18 of 19 points is a preference among written plans, not data. Withheld share and usable coverage must sit beside exact accuracy, or a rule that withholds often looks safe by returning fewer results (R-005). Until the rubric freezes what counts as support and severe conflict, no paper, including V1, has an executable decision rule, so the confirmation gate (80% exact separately at filing and claim, fixed totals, no automatic reruns) cannot be reached by argument alone.

**Votes**

| Point | Winner | Reason and citation |
|---|---|---|
| S-001 | V1 | One heading per requirement in brief order after a plain-words block; V5 is near equal and longer (V1 lines 3-39). |
| S-002 | V1 | One R-number per heading, none merged or repeated (V1 headings; diff-analysis S-002). |
| C-001 | V2 | Identical evidence and questions for every reader, per-factor majority and one frozen mapping, with a counterexample (V2 lines 5-9). |
| C-002 | V2 | Maps added, removed and edited evidence to every affected factor and checks creation apart from the failed comment (V2 lines 13-15). |
| C-003 | V2 | Fullest withhold list with dissent retained; its support and severe-risk rules still need freezing (V2 lines 19-21; V2 round 2, response 5). |
| C-004 | V2 | Zero-call case, one wave, deadline giving no level and summed token work (V2 lines 25-27). |
| C-005 | V1 | Fingerprint of delivered evidence and questions plus served identity, valid only with trusted observation of delivery (V1 lines 28-30; probe INV-011). |
| C-006 | V2 | Changed: sealed-triple replay plus a matched-count same-model diagnostic separates repetition from diversity, which V5's split does not (V2 round 2; probe INV-006). |
| C-007 | V4 | Margin and withholding share frozen beforehand, and role and model effects kept apart (V4 line 50). |
| C-008 | V2 | Rater differences resolved from verified evidence or recorded unresolved before scoring (V2 lines 37-39). |
| X-001 | V2 | Withholds on an unsupported decisive answer, tested jointly over permitted completions, so no quote is demanded for an absence (V2 line 19; V2 round 2, response 5). |
| X-002 | V2 | Accepts exact two-of-three as an experimental change with dissent kept and severe dissent withholding (V2 lines 7, 21). |
| X-003 | V2 | Requires three valid answers so a skipped third cannot hide a severe dissent (V2 lines 7, 21; V3 line 15). |
| X-004 | V2 | Frozen cross-factor rules on assembled scores, majority cannot settle a contradiction (V2 line 19). |
| X-005 | V2 | Three calls and one wave carry no trigger rate to misstate (V2 lines 25-26; V3 round 2, response 4). |
| X-006 | V2 | Identical packet and questions for every reader, no subset or passage crosses (V2 lines 5, 27). |
| X-007 | V2 | Replay uses the full sealed triple only, which is the design V2 runs (V2 lines 25, 31). |
| A-001 | V4 | QUALIFY: carry over only settled answers and preserve unsupported-answer gaps; an abstained factor stays unsettled, never defaults or is re-asked out of scope (V4 lines 15, 22; probe INV-001, INV-009). |
| A-002 | V2 | QUALIFY: freeze mean exact credit over scheduled runs with missing runs zero (two hits and one missing is 2/3), stability apart, for development ranking only (V2 round 2; probe INV-005). |

First comparison worth running (unscored):

Compare **single readers with and without the joint-completion withholding rule** against **replayed combinations of the same readers' stored answers**, in three ordered steps. Step 1: the all-negative script, a strong single reader, and Haiku, Ember and Luna each alone, each with and without the rule. Step 2: one reading against three readings of one model (V1's three fresh repeats aggregated), then that same-model triple against the mixed triple. Step 3: change only the combining rule on identical stored replies (per-factor majority, final-level vote, withhold on disagreement, adaptive pair).

Fixed: development cases only; cleaned evidence; the frozen rubric with its support, source-class and exclusive-scope rules; mapping and cutoffs; one retry policy; fixed scheduled slots and totals; keyed filing states for claims (arm, rule, slot, repeat); per-call served-identity evidence; mean exact credit over scheduled runs with missing runs zero; reference level per scope from two independent blind human raters. Measure exact accuracy at filing and claim separately, corrections against regressions, severe misses, stability, withheld share and usable coverage over each method's required slots.

My view would change if the rule withholds more than a pre-frozen share, if a combination beats the strong single reader by more than a frozen margin without raising severe misses, if the single readers' errors fall on different cases, or if the raters record no per-question reference (then factor-level claims are dropped). No result is claimed here.

### Parallel three-reader consensus advocate (haiku analyzer), Round 3

**Updated position and strongest opposing case**

A strong single reader remains the alternative to beat: it may return more usable results with fewer calls, and one invalid required reader can defeat the parallel arm. The single final argument correctly requires method-specific filing states, retained gaps and method-specific coverage; I adopt those constraints (single final argument, responses 1, 4 and 5). I still favor collecting independent answers for a controlled development comparison, not adopting majority voting. The probe's six high findings expose real omissions in that comparison; the rules below are proposed repairs, not tested controls or grounds to reverse the probe's FAIL verdict.

**Responses to the six open high findings**

1. **Keep a separate filing state for each tested rule (INV-002).** Share verified evidence and sealed raw replies, never an aggregate filing answer. Bind each filing state to the treatment, combining rule, exact reader assignment, repeat block, rubric version and evidence revision. Its claim reads that same verified filing state and preserves scores, unresolved factors, gaps and dissent. Thus a supported two-to-one split can be settled for majority but unresolved for withholding-on-disagreement. An unrelated claim edit preserves that difference. Missing or mismatched filing state withholds that treatment's claim and counts as a miss in the fixed eligible claim total, not a borrowed answer (probe, INV-002; single final argument, response 1).
2. **Check underlying statements even when scores agree (INV-004).** Preserve each question's answer, supporting passage and claimed scope, not just its factor score. Before voting, reconcile the statements against the same requested-work revision: are publication, changed checks and unattended operation all applicable, or alternatives? For the probe's illustration, if all three are verified as simultaneously applicable, apply the frozen question-to-factor rule and its consequence override; do not accept three matching scores of 1 as complete. If applicability or exclusivity cannot be resolved, preserve competing interpretations and withhold when any permitted interpretation changes the level or safety result. Never add quotations about mutually exclusive alternatives. Source classes help locate claims but cannot establish meaning by themselves. These contextual checks and the precise override must be specified before scoring; no present detector is claimed (probe, INV-004; parallel rebuttal, response 5; single final argument, response 2).
3. **Separate reader count, diversity and combination (INV-006).** Within each scheduled repeat block, collect three fresh isolated readings of one named model. Compare a predesignated singleton with that same-model triple under one frozen combining rule: this measures adding readings. Then compare that triple with a mixed-model triple at the same call count: this measures diversity. Finally change only the combining rule on identical saved replies. Rotate which named model supplies the same-model block, as frozen beforehand. Constituent readings are not the development repeats used to estimate stability: repeat whole blocks equally. Intentional same-model repetition is a diagnostic treatment, not a relaxed independence claim for the mixed panel; an unplanned substitution remains invalid (probe, INV-006; single final argument, response 3). This makes my earlier matched-count diagnostic precise rather than crediting a diversity comparison as reader-count evidence.
4. **Retain incomplete collections and apply validity per method (INV-008).** Store every scheduled reader-question slot and its valid, missing, invalid or abstained outcome. Do not restrict the case set to complete triples. One valid designated reader may support the single arm; two valid agreeing readers may support an adaptive arm that never requires the third; the parallel arm still requires all three. Every arm retains its fixed case denominator. If the third abstains, record hidden dissent as unknown, not absent. Report observed third-reader warnings and unknown opportunities separately; complete-case observations cannot estimate the full hidden-warning rate without an assumption. Replay estimates rule outcomes and logical call demand, not live adaptive delivery or latency (probe, INV-008; parallel rebuttal, response 2).
5. **Carry support gaps and rerun whole-result guards after count changes (INV-009).** Store the accepted value, unsupported alternatives, unresolved interpretation and affected safety conditions alongside every factor. At claim, update counts and changed-evidence judgments only, then rerun joint-completion, within-factor, cross-factor and severe-dissent checks across the assembled result, including unchanged answers. In the probe's example, filing totals 5 or 6 share a level; the extra counted point makes 6 or 7 possible, so claim withholds without a new model call. Carrying a formerly nondecisive gap never means declaring it supported. Zero calls mean no new judgment is required, not permission to skip validation; an actual change to judgment evidence still re-asks affected factors (probe, INV-009; parallel rebuttal, response 5; single final argument, response 5).
6. **Do not infer factor truth from a reference level (INV-012).** Retract any unconditional promise to count minority-right versus majority-right factor answers. Require independently verified, sealed reference evidence for that exact factor, question and scope before making such a claim. Two independent blind human raters can establish Medium without distinguishing (yes, no) from (no, yes); those factor answers remain unresolved. Score supported level accuracy normally, disclose factor-reference coverage, and make no factor-level correctness or anchoring claim where the reference does not establish it (probe, INV-012; parallel rebuttal, response 4). No new factor reference is created in this round.

**Later challenge control, concessions and changed votes**

- **Match allowed answers as well as the final reader (INV-010, medium).** If a later live exposure comparison is retained, both blind and exposed readers must choose from the same full rubric score set, with identical abstention and support checks. The exposed reader may select a score nobody offered. Otherwise report the combined effect of exposure and restricted choices, not persuasion alone (probe, INV-010; challenge rebuttal, response 2).
- **Challenge to the single-reader first test:** toggling the joint-completion safeguard is a separate rule-ablation experiment, not the main one-versus-three comparison. Hold that safeguard identical in every main arm so a safety-rule difference cannot be credited to added readers. Any unsafe-rule replay stays a diagnostic, never an eligible deployment candidate (single final argument, unscored comparison; brief, R-005).
- **Concessions and strongest dissent:** complete triples were an overstatement as the coverage base, and level references do not establish factor truth. The detailed support rules, trusted packet delivery and denied reference access remain unverified prerequisites. The posting failure after creation remains separately unresolved. A withholding-heavy panel can lose even with fewer observed severe errors; report fixed-total accuracy, coverage and severe misses together (probe, INV-008, INV-011 and INV-012; parallel paper, sections 2-6).
- **Votes:** no winner changes from my second round. C-006 remains V2 for reusable independent-answer collection, now explicitly qualified by responses 1, 3 and 4; my earlier reason did not itself specify the reader-count contrast. The ballot ranks proposed handling, not completed repairs. Keep placement fixed and select one candidate on development evidence only. Untouched confirmation still requires at least 80% exact separately at filing and claim, fixed totals, missing predictions as misses and no automatic reruns; nine of ten plus seven of ten fails despite the pooled total (probe, INV-005; parallel paper, section 6).

**Point-by-point ballot**

| Point | Winner | Reason and citation |
|---|---|---|
| S-001 | V2 | Six substantive sections keep mechanism, failure and confirmation independently traceable (parallel paper, sections 1-6). |
| S-002 | V1 | One requirement label per heading is the clearer presentation (single paper, sections 1-6). |
| C-001 | V2 | Identical evidence and questions precede one frozen mapping; underlying statements also need checking (parallel paper, section 1; probe, INV-004). |
| C-002 | V2 | Change propagation and preserved posting failure remain strongest, qualified by rule-specific filing states (parallel paper, section 2; probe, INV-002). |
| C-003 | V2 | Retained dissent and withholding are appropriate, but within-factor semantic checks must precede voting (parallel paper, section 3; probe, INV-004). |
| C-004 | V2 | Zero-call cases and one bounded wave are explicit; zero calls do not waive whole-result validation (parallel paper, section 4; probe, INV-009). |
| C-005 | V1 | The concrete packet fingerprint still needs trusted observed delivery, matching identity and denied reference access (single paper, section 4; probe, INV-011). |
| C-006 | V2 | Reusable independent collections support the ordered count, diversity and combiner tests, retaining incomplete slots (parallel rebuttal, assessment; probe, INV-006 and INV-008). |
| C-007 | V4 | Freeze gain and coverage limits before ranking, and distinguish role findings from model findings (specialist paper, section 5). |
| C-008 | V2 | Resolve reference disagreement before scoring; factor correctness additionally requires factor-specific reference support (parallel paper, section 6; probe, INV-012). |
| X-001 | V2 | Joint permitted completions determine whether unsupported answers can change level or safety (parallel rebuttal, response 5; probe, INV-003). |
| X-002 | V2 | Valid two-to-one voting is experimental and follows support, interpretation and severe-dissent checks (parallel paper, sections 1 and 3; probe, INV-004). |
| X-003 | V2 | Three valid replies retain dissent, while an absent third leaves hidden-warning status unknown (parallel paper, section 3; probe, INV-008). |
| X-004 | V2 | Whole-result checks apply even when changed counts require zero new judgment calls (parallel paper, sections 2-4; probe, INV-009). |
| X-005 | V2 | Fixed three-call demand on judged cases avoids conflating common escalation with equal aggregate cost (parallel paper, section 4; adaptive rebuttal, response 4). |
| X-006 | V2 | Initial readers receive identical packets without selected peer output; later exposure is a separate treatment (parallel paper, section 4; specialist rebuttal, response 1). |
| X-007 | V2 | Replay requires saved inputs and each rule's own filing state, not fabricated later judgments (parallel paper, section 5; probe, INV-002). |
| A-001 | V4 | QUALIFY Carry settled scores and retained support gaps; preserve abstention and rerun guards without out-of-scope rereads (specialist paper, section 2; probe, INV-001 and INV-009). |
| A-002 | V2 | QUALIFY Freeze whole repeat blocks and mean exact credit over scheduled runs, missing runs zero, distinct from combining constituent readings (parallel opening, concessions; probe, INV-005 and INV-006). |

First comparison worth running (unscored): Compare one reader with three fresh readings of that same named model under a single frozen aggregation policy, with script-only and strong single-reader controls. Next compare that same-model triple with the mixed triple at equal count, then replay different fixed combiners on identical saved replies. Do not start by toggling safety checks. Fix the development cases and stage-specific evidence, rubric, contextual support rules, joint-completion and consequence checks, delivery and identity requirements, retry policy, scheduled slots, repeat blocks and method-specific filing states before calls. Keep incomplete slots; apply each method's required-reader rule. Measure separate filing and claim exact accuracy, coverage, severe misses, paired corrections and regressions, repeat stability, latency and token work. Factor diagnostics need their own independent references. Prefer the single control if the additional readings fail the frozen gain margin, increase severe misses or breach the frozen coverage limit. Role focus and live challenge wait for a concrete unexplained development failure and their own matched controls. These are proposed tests only: no experiment, implementation or new verification evidence was produced.

### V3, Adaptive pair plus blind tiebreaker (performance advocate), Round 3

**Updated position and strongest opposing case**
**Strongest opposing case.** The single reader (V1) and parallel collection (V2) both start from one point: a strong single reader may return more usable results with fewer calls and ends the line if nothing beats it beyond a frozen margin (V1 line 38; V1 Round 3). Parallel keeps every dissent and a replayable sealed set, so adaptive escalation can be tested by replay and needs no live run to exist (V2 Round 3, response 4). The probe verdict is FAIL, and its six open high findings are prerequisites for any comparison (probe summary).

**Position.** Adaptive escalation stays a conditional cost arm and the blind-tiebreak control that V5's challenge must beat (V5 line 56). Its only claim is a saving of calls, not of waits and not of accuracy, and that claim stands or falls on two replay counts: how often the third reader is needed, and how often an unread third answer would have withheld a level. Every rule below is a proposal to freeze before any scored call, not a demonstrated control.

**Responses to the six open high findings and the medium**
1. **INV-002, one filing score seeding every replay.** Share the verified input, never an answer state. The adaptive filing state is keyed (arm, rule, reader pair, repeat, rubric version, evidence revision) and records whether C was called and, if so, all of C's stored answers. "C not called" is a state of its own, never read as "C agreed". A claim run reads only the state with its own key. In a 2-to-1 split, adaptive and parallel-majority settle the factor, withhold-on-disagreement leaves it unsettled, and an unrelated claim edit preserves each separately. A missing key makes that arm's claim a miss, never a borrowed state (probe INV-002; V1 Round 3, response 1).
2. **INV-004, identical scores hiding conflicting statements.** This is where adaptive is most exposed: agreeing scores mean no split, so C is never called. Repair, untested: the pair's agreement is on the stored answer, quote and source class for each question, not on the score alone. Trigger C when the two quotes for one factor come from different source classes or scopes, or when the union of all cited statements, run through the frozen question-to-factor rule and override, changes the level or the override. An unresolved conflict withholds. The source classes and the list of mutually exclusive scopes must be frozen with the rubric, and no present detector is claimed. If both readers miss the same two of three consequences, no trigger fires. That shared miss is unrecoverable here, and a parallel triple that also misses it fails equally (V1 Round 3, response 2; V2 Round 3, response 2).
3. **INV-006, three calls to one model versus three models.** Conceded: my "single versus pair plus C" is not a reader-count measure, and V5's "one model three times against three models" measures diversity (V5 line 56; probe INV-006). Adopt the ordered test: one reading against a same-model triple under one frozen rule, then that triple against a mixed triple at equal count, then change only the rule on identical stored replies (V2 Round 3, response 3). Apply the adaptive rule as one of the rules in the third step, to both triples. Intentional repetition is a diagnostic. A silent failover invalidates the named arm.
4. **INV-008, complete triples as the coverage base.** Conceded: V3's replay needs full triples, and V1's and V2's repair is right. Keep every scheduled slot with its outcome (valid, missing, abstained, duplicate). Adaptive requires two valid agreeing readers, or two plus a valid C on a trigger. A slot that was never called because the pair agreed is "not required", while a called slot with no reply is "missing". If the third is missing in the sealed set, record hidden dissent as unknown, never absent. Adaptive may answer where parallel withholds, and that is reported as a coverage gain with unknown hidden dissent, not as a safe result (V2 Round 3, response 4).
5. **INV-009, a count change reusing the filing decision.** Carry the unsupported answer's accepted value and its permitted alternative. At claim, rerun the joint support, conflict and severe-dissent checks on the whole updated result, including unchanged answers, even with zero new calls. The level-sensitive trigger and the lowest-level guard are recomputed on the permitted range, not skipped because no factor split. If the range now spans a level boundary (5 or 6 becomes 6 or 7), the claim withholds. It does not call C, because that would reread an unchanged factor outside the changed-evidence scope (probe INV-009; V1 Round 3, response 5).
6. **INV-012, a verified level does not prove factor correctness.** Conceded. Two independent blind human raters give a level per scope, so C's corrections against regressions are scored at level exact only. A "hidden severe dissent" is counted as a rule-fire event (a stored third answer that the parallel severe rule would withhold on), never as a right or wrong dissenter, unless the raters independently recorded that factor and scope. Otherwise it is unresolved and unscored.
7. **INV-010 (medium).** Pertinent, since V3 supplies the blind-tiebreak arm. C and the exposed adjudicator must pick from the same full score set, with identical abstention and support checks, or only the combined effect is reported (V2 Round 3, "Match allowed answers").

**Concessions, changed votes and strongest dissent**
- **Concessions.** The pair's agreement can hide a shared error, and C can never see a dissent it was not called for (V3 line 15). The adaptive saving is calls only: expected calls 2 + p and waits 1 + p against 3 and 1, with p unmeasured. The probe's open findings show that no paper, mine included, has an executable support and severe-conflict rule yet. The blind tiebreaker is blind only if C receives the same packet and full question set, which is a change from V3 line 8.
- **Changed vote (one): C-006 V5 to V2.** The probe shows V5's one-model-three-times against three models measures diversity, not reader count (INV-006). V2 Round 3 gives the ordered same-model triple, mixed triple and rule-only change on reusable sealed replies, with incomplete slots retained.
- **Updated reasons, not winners:** X-001, X-007, A-001, A-002 and C-005 carry the added probe conditions below.
- **Strongest dissent.** Agreement on 18 of 19 points is a preference among written plans, not data. V2's three-valid-readers rule loses a result whenever any reader fails, and V2 concedes it (V2 Round 2, response 1). That coverage cost against hidden severe dissent is the one trade-off nobody has measured, and withheld share must sit beside accuracy so a rule that withholds often does not look safe (R-005).

**Vote table**
| Point | Winner | Reason and citation |
|---|---|---|
| S-001 | V1 | Seven sections in the order of R-001 to R-006, one requirement each, so a reader checks them one by one (V1 lines 9-39); V3 splits R-001 over three sections and joins R-002 with R-003 (V3 lines 3-20). |
| S-002 | V1 | One requirement number per heading, R-001 to R-006, none repeated or merged (V1 lines 9-39); V3 prints R-001 twice and pairs R-002 with R-003 (V3 lines 3, 17, 20). |
| C-001 | V2 | Every reader gets identical cleaned evidence and the same judgment questions, counts made once, per-factor majority then one frozen mapping, with a counterexample against a final-level vote (V2 lines 5-9); V3's third reader gets a reduced question set (V3 line 8). |
| C-002 | V2 | Added, removed and edited evidence mapped to every affected factor, old answers and reasons kept, creation established separately from the comment failure (V2 lines 13-15). |
| C-003 | V2 | Fullest check list with dissent retained, though its support and severe-risk rules still need freezing (V2 lines 19-21; V2 Round 2, response 5; probe INV-004). |
| C-004 | V2 | States the zero-call and three-call cases, one wave, time as slowest call plus checks with a deadline that gives no level, summed tokens and one combiner (V2 lines 25-27); V3 lacks the claim zero-call case (V3 line 36). |
| C-005 | V1 | Records requested model, served model with evidence and a fingerprint of delivered evidence and questions, valid only with trusted observation of what was delivered (V1 lines 28-30; probe INV-011). |
| C-006 | V2 | Changed: sealed-triple replay with an ordered one reading, same-model triple, mixed triple and rule-only change separates count, diversity and combining, which V5's split does not (V2 Round 3, response 3; probe INV-006). |
| C-007 | V4 | Loss margins and withholding limits frozen before scoring, plus worsening severe misses and role-versus-model checks (V4 line 50); V3 says "most items" with no threshold (V3 line 56). |
| C-008 | V2 | Rater disagreement resolved from verified evidence or recorded unresolved before scoring, and insufficient coverage is not success (V2 lines 37-39); V3 has no such rule (V3 line 53). |
| X-001 | V2 | Withholds only on an unsupported decisive answer, tested jointly over permitted completions, so no quote is demanded for an absence (V2 line 19; V2 Round 2, response 5; probe INV-003). |
| X-002 | V2 | Accept an exact two-of-three at once, keep the dissent, withhold only if it shows a severe condition (V2 lines 7, 21); reopening as in V5 line 16 is a separate arm. |
| X-003 | V2 | Requires three valid answers and withholds on substantiated severe dissent, so a skipped third answer cannot hide it (V2 lines 7, 21); V3 concedes the dissent is never recorded (V3 line 15). |
| X-004 | V2 | A contradiction among assembled scores is withheld and never settled by majority, with no extra reader outside the split rule (V2 line 19); V3 lines 21 and 27 conflict. |
| X-005 | V2 | Fixed three calls and one wait on judged items leave no variable aggregate to misstate (V2 lines 25-26); V3 line 56 says cost equals parallel but its worst case adds a wait (V3 line 36). |
| X-006 | V2 | No reader sees another reader's output or a selected passage (V2 line 27); V4 lines 13 and 46 conflict. |
| X-007 | V2 | Replay uses complete sealed independent answers with each rule's own filing state and every scheduled slot kept, never fabricated later judgments (V2 lines 25, 31; probe INV-002, INV-008); V5 line 56 cannot reproduce round 2. |
| A-001 | V4 | QUALIFY: carry over only a settled, quote-valid prior answer plus its recorded support gap; an unsettled or abstained factor stays unsettled until its own evidence changes, with no default and no reread of unchanged factors (V4 lines 15, 22; probe INV-001, INV-009). |
| A-002 | V2 | QUALIFY: freeze mean exact credit over scheduled runs per case with missing runs zero (two hits and one missing is 2/3), stability apart, for development ranking only and never pooled in confirmation (V2 line 31; V2 Round 2; probe INV-005). |

First comparison worth running (unscored):
- **Approaches:** the adaptive pair rule against V2 parallel factor majority, replayed from the same sealed answers, after the ordered reader-count steps (one reading, same-model triple, mixed triple) have fixed which triples exist. All three starting pairs of Haiku, Ember and Luna; trigger variants: any split, decisive split only, the lowest-level guard, and the source-class and joint-statement conflict triggers.
- **Fixed:** development cases, cleaned packets, the full question set for every reader including C, the frozen rubric with its support, source-class and exclusive-scope rules, mapping, one retry policy, all scheduled slots with outcomes, method-specific filing states keyed by (arm, rule, pair, repeat), per-call served-identity evidence, mean exact credit over scheduled runs, and reference levels from two independent blind human raters.
- **Measure:** equal settled values on every case; trigger rate p; saved calls (1 - p) against added waits; cases where a stored third answer would trigger the parallel severe-dissent withhold, counted as rule-fire events with unknown cases kept apart; usable coverage over each method's required slots; level-exact corrections against regressions at filing and claim separately, with withheld share beside them. Factor-level claims only where raters recorded that factor.
- **What would change my view:** any case with different settled values, many hidden severe-dissent events that the guards do not catch, p near 1, or a strong single reader matching all of it, would end the adaptive arm in favor of V2 or V1. A low hidden-dissent count with p well below 1 and equal level accuracy would keep it as a call-saving arm only. No result is claimed here, and live waits and C's blindness need a later comparison.

### V4 (Factor specialists, QA advocate), Round 3: Final argument

**Updated position and strongest opposing case**

The strongest opposing case is the one V1, V2 and V3 now share. Start with one reading against a same-model triple, then the mixed triple, then change only the combining rule on stored replies, and add role focus or live challenge only if a concrete development failure remains (V2 round 3 response 3 and unscored comparison; V1 round 3 response 3). That plan is cheaper, replayable and avoids V4's two known costs: one owner per factor gives no second look (V4 line 18), and a role arm needs new live calls that replay cannot supply. The probe verdict is FAIL (probe summary). I accept that order for the first stage. My position is narrower than in round 1: V4 is a small, later, matched add-on that tests whether question-group focus helps the judged factor that was least reliable, and I do not claim it improves accuracy. Every rule below is a proposal to freeze before any scored call, not a demonstrated control.

**Responses to the six open high findings**

1. **INV-002, one filing score seeding every replay.** Share verified evidence, never an answer state. Key every V4 filing state by (arm, owner assignment, owner model, repeat, re-read arm, rubric version, evidence revision). A claim reads only the state with its own key, including unsettled factors and recorded gaps. The generalist-pair control uses the same keys as V2 round 3 response 1, so a 2-to-1 split is settled under majority and unsettled under withhold-on-disagreement. V4 itself has no majority state, since each factor has one owner. A missing key makes that arm's claim a miss, never a borrowed state.
2. **INV-004, identical scores hiding conflicting statements.** Store each question's answer, quote and claimed scope, not just the factor score. Under the five-factor example, one Role S owner answers all three Consequence questions in a single read (ENGINE-EXPLAINED lines 34, 47-51), so publication, changed checks and unattended operation are judged together by one reader. Three readers each citing a different consequence and each scoring 1 cannot arise inside a role arm. That helps only within a factor; a shared miss by the owner is not detected. For the generalist pair I adopt V2's reconciliation: check the underlying statements against the same requested-work revision, withhold when any permitted interpretation changes the level or the override (V2 round 3 response 2). One V4-specific script check, untested: a counted fact against a judged factor, for example a counted changed file in a frozen gate or hook path while Consequence is 0. The path list must be frozen with the rubric. No detector is claimed to exist.
3. **INV-006, count against diversity.** V5's "one model three times against three models" measures diversity, not reader count (probe INV-006), so I withdraw my round 2 vote for it. V4's own design holds count at two readings throughout. The order is: (a) one generalist reading; (b) generalist pair on one model, which adds one reading; (c) role pair on the same model, which changes the assignment at equal count; (d) role pair on two models with roles swapped, which adds diversity. Count is a to b, role is b to c, diversity is c to d. Any rule change is a replay on identical stored replies. Unplanned substitution invalidates the named arm.
4. **INV-008, complete triples as the coverage base.** Keep every scheduled slot (owner, question group, repeat, attempt) with its outcome: valid, missing, abstained or duplicate. Never drop a case without both owners. V4's level requires both owners; its factors settle one at a time, so one valid owner still yields settled factors with the level withheld (V4 line 22). A flag re-read is a required slot only when the pair rule fires. There is no third reader whose absence could hide a dissent; the analogue is an owner-only factor nobody else read, recorded as unreviewed, not as correct. Coverage is computed over each method's required slots.
5. **INV-009, a count change reusing the filing decision.** Carry the gap with the value. Each owner's unsupported answer stores its taken value and permitted alternative. At claim, counts are rerun by script, and the joint-completion check and the pair list rerun on the whole updated result with zero model calls. This is the V4 mechanism that needs no reader. If the range of totals now spans a level boundary (5 or 6 becomes 6 or 7), the claim withholds. It does not re-ask the owner, since that would reread an unchanged factor outside the changed-evidence scope (R-002; V1 round 3 response 5).
6. **INV-012, a verified level does not prove factor correctness.** Conceded. Two independent blind human raters give a level per scope. Score level-exact accuracy only. A V4 claim that the Consequence owner misses less often, or that an owner-only miss occurred, counts only where the raters independently recorded that question and scope. Otherwise it is unresolved and unscored, which weakens V4's role test: without per-question references it can show only whether levels moved.
7. **INV-010 (medium), pertinent to my flag-told re-read.** The untold and flag-told re-reads must choose from the same full score set with identical abstention and support checks, or only the combined effect is reported (V2 round 3, "Match allowed answers").

**Changed votes, concessions and strongest dissent**

Changed votes (two), each for stated evidence:
- **C-006 V5 to V2:** the probe shows V5's split measures diversity, not count (INV-006), and V2 round 3 gives the ordered count, diversity and combiner test on reusable replies with incomplete slots kept (V2 round 3 responses 3 and 4).
- **C-003 V5 to V2:** V2 round 3 response 2 now supplies the within-factor statement reconciliation and withhold rule that V5 lacks. The probe says support and severe-conflict rules are undefined for every paper (INV-004), so my round 2 reason against V2 no longer separates the two.

Concessions. The five-factor example judges only two factors and shrinks V4's expected gain (ENGINE-EXPLAINED lines 28-38). V4 line 13 and line 46 contradict each other until the quotation pass is struck, as in round 2. The owner pair list is not frozen and no rule is demonstrated. The posting failure after creation stays open and is not a scoring fix.

**Strongest dissent.** Agreement on 18 of 19 points is a preference among written plans, not data. Deferring roles until a "concrete unexplained development failure" (V2 round 3) could mean the role hypothesis is never tested, because replay cannot generate role answers. A rule that withholds often looks safe by returning fewer results, so withheld share and usable coverage over required slots must sit beside exact accuracy (R-005).

**Votes**

| Point | Winner | Reason and citation |
|---|---|---|
| S-001 | V1 | One heading per requirement in brief order after a plain-words block, shorter than V5 (V1 lines 3-41; V5 round 1). |
| S-002 | V1 | One R-number per heading, none merged or repeated (V1 lines 9-39). |
| C-001 | V2 | Identical evidence and questions for every reader, per-factor majority and one frozen mapping, with a counterexample (V2 lines 5-9). |
| C-002 | V2 | Maps added, removed and edited evidence to every affected factor and checks creation apart from the failed comment, with rule-specific filing states (V2 lines 13-15; probe INV-002). |
| C-003 | V2 | Changed: fullest withhold list with dissent kept, and round 3 adds statement-level reconciliation, though support rules need freezing (V2 lines 19-21; V2 round 3 response 2). |
| C-004 | V2 | Zero-call case, one wave, deadline giving no level and summed token work (V2 lines 25-27). |
| C-005 | V1 | Fingerprint of delivered evidence and questions plus served identity, valid only with trusted observation of delivery (V1 lines 28-30; probe INV-011). |
| C-006 | V2 | Changed: ordered one reading, same-model triple, mixed triple and rule-only change on reusable replies separates count, diversity and combining (V2 round 3 response 3; probe INV-006). |
| C-007 | V4 | Margin and withholding share frozen beforehand, role and model effects kept apart, though no paper gives a number (V4 line 50). |
| C-008 | V2 | Rater differences resolved from verified evidence or recorded unresolved before scoring; factor claims need factor-level references (V2 lines 37-39; probe INV-012). |
| X-001 | V2 | Withholds only on an unsupported decisive answer, tested jointly over permitted completions, so no quote is demanded for an absence (V2 line 19; probe INV-003). |
| X-002 | V2 | Accepts exact two-of-three as an experimental change with dissent kept and severe dissent withholding (V2 lines 7, 21). |
| X-003 | V2 | Requires three valid answers so a skipped third cannot hide a severe dissent, with an absent third recorded as unknown (V2 lines 7, 21; probe INV-008). |
| X-004 | V2 | Frozen consistency rules on assembled scores, rerun on the whole result even with zero new calls (V2 line 19; probe INV-009). |
| X-005 | V2 | Fixed three calls and one wave carry no trigger rate to misstate (V2 lines 25-26; V3 round 2 response 4). |
| X-006 | V2 | Identical packet and questions to every reader, so no subset or passage signals a dispute (V2 lines 5, 27). |
| X-007 | V2 | Replay uses the full sealed answers with each rule's own filing state and every scheduled slot kept (V2 lines 25, 31; probe INV-002, INV-008). |
| A-001 | V4 | QUALIFY: carry over only settled answers plus their recorded support gaps; an abstained factor stays unsettled, never defaults or is re-asked out of scope (V4 lines 15, 22; probe INV-001, INV-009). |
| A-002 | V2 | QUALIFY: freeze mean exact credit over scheduled runs with missing runs zero, two hits and one missing being 2/3, for development ranking only (V2 line 31; probe INV-005). |

First comparison worth running (unscored):

Stage 1 is the shared order, which V4 supports: one generalist reading, a same-model triple, the mixed triple, then rule-only changes on identical stored replies, with the single control and script-only arm. Stage 2 is V4's separate, smaller test, run only after stage 1 on the same development cases: the role-owned pair against the generalist pair, same models, then models swapped, using arms (a) to (d) above and the flag re-read with untold and flag-told variants.

Fixed: the frozen rubric with its support, source-class, path-list and exclusive-scope rules, cleaned evidence, mapping and cutoffs, identical questions inside each owner's group, one retry policy, scheduled slots and totals, keyed filing states, per-call served-identity evidence, mean exact credit over scheduled runs, and reference levels per scope from two independent blind human raters. Measure level-exact accuracy at filing and claim separately, corrections against regressions, severe misses, stability, withheld share and usable coverage over required slots. Owner-level claims only where the raters recorded the question.

My view would change against V4 if the role pair does not beat the generalist pair by a margin frozen beforehand, if regressions match or exceed corrections, if owner-only misses exceed the pair's, if flags withhold more than a frozen share, or if swapping models moves results more than swapping roles. No result is claimed here.

### V5 (Adversarial challenge and adjudication, sonnet analyzer), Round 3: final argument

**Updated position and strongest opposing case**

The strongest opposing case is the order V1, V2, V3 and V4 now share. Run one reading, then a same-model triple, then a mixed triple, then change only the combining rule on stored replies, and add roles or a live challenge only if a concrete development failure remains (V2 round 3, response 3; V4 round 3). That order is replayable and cheap, and a strong single reader can still end the line (V1 line 38). The invariant probe verdict is FAIL with six open high findings, so every rule below is a proposal to freeze before any scored call, not a demonstrated control. I accept the shared order for the first test. V5 is a later, conditional arm that asks one question only: does exposure to opposing quotes correct or corrupt a reader?

**Responses to the six open high findings and the medium**

1. **INV-002, one filing score seeding every replay.** Share verified evidence, never an answer state. Key every V5 state by (arm, rule, reader slot, repeat, round, rubric version, evidence revision). Store the sealed round-1 rows, appended round-2 rows and the adjudication row. "Challenge not opened" is its own state, distinct from "opened, nobody changed". A claim reads only its own key. A factor settled by adjudication at filing carries as adjudicated with its dissent record. The same factor under withhold-on-disagreement is unsettled. A missing key makes that arm's claim a miss. The live challenge cannot borrow a replay arm's state (probe INV-002).
2. **INV-004, equal scores hiding conflicting statements.** V5 line 33 ("unanimity skips no check") checks each quote but not whether three quotes are cumulative or exclusive, which is the gap. Repair, untested: before closing an undisputed factor, code compares the cited statements. If the quotes for one factor come from different statements or source classes, open a statement dispute even when scores match. The adjudicator must say whether they are cumulative or exclusive against the same requested-work revision, then the frozen question-to-factor rule and override apply. If any permitted interpretation changes the level or the override, withhold. Source classes and the exclusive-scope list must be frozen with the rubric. No detector exists. A statement all three readers omit stays invisible to V5 as to every paper.
3. **INV-006, count against diversity.** Conceded. V5 line 56 and my round 2 response 2 labelled "one model three times against three models" as the reader-count test. It measures diversity. Replace it with the shared order: one reading against a same-model triple (count), that triple against a mixed triple at equal count (diversity), then rule-only changes on identical replies (combining). The challenge is a fourth, separate effect. Intentional same-model repetition is a diagnostic. Silent failover invalidates a named arm.
4. **INV-008, complete triples as the coverage base.** Keep every scheduled slot (reader, factor, round, attempt) with its outcome: valid, missing, abstained, duplicate or not required. V5 requires three round-1 slots, round-2 slots only for decisive disputes, and the adjudicator slot. A missing adjudicator leaves the factor unsettled, so the level is withheld. An absent reader is never read as agreement or as "no hidden dissent". Coverage is computed over each method's required slots, and no case is dropped for lacking a full set.
5. **INV-009, a count change reusing the filing decision.** Carry the gap with the value: the taken score, how it was settled (agreement, adjudication, or unsupported with a permitted alternative) and any unchallenged non-decisive dissent. At claim, rerun joint support, conflict and severe-dissent checks on the whole result with zero calls. A filing dissent that was non-decisive can become decisive when a count moves the range across a boundary. V5 then withholds. It does not open a challenge, because that would reread an unchanged factor outside the changed-evidence scope (R-002).
6. **INV-012, a verified level does not prove factor correctness.** Conceded, and my "anchoring rate" is narrowed. Two independent blind human raters give a level per scope. Anchoring is scored at level only: cases where the level from sealed round-1 rows under one frozen rule matched the reference and the post-challenge level does not (regressions), against the reverse (corrections), beside the blind tiebreaker on the same disputes. Minority-right or answer-turned-wrong claims at factor level need raters who recorded that factor and scope. Otherwise they are unresolved and unscored.
7. **INV-010 (medium), matched permitted answers.** Conceded and pertinent. V5 line 16 lets the exposed adjudicator pick only a cited position or "neither". A blind tiebreaker offered a different set confounds exposure with choice. Both must choose from the same full rubric score set with the same abstention and quote checks, and both must give a score and a quote. Otherwise report only the combined effect. Use one adjudicator model for both, so model strength is read from the strong single control.

**Changed votes, concessions and strongest dissent**

- **Changed votes (two), each for stated evidence.** C-006 V5 to V2: the probe shows my split measures diversity, not reader count (INV-006), and V2 round 3 response 3 gives the ordered count, diversity and combining test with incomplete slots kept. S-002 V5 to V1: my tie-break was self-interest, and nothing distinguishes V5's headings from V1's (V1 lines 9-39).
- **Concessions.** V5 is the longest paper and its worst case is 7 calls and 3 waits, with a dispute rate that is probably high (round 2, response 3). Round-1 replay cannot reproduce rounds 2 or 3. Step 4 and section 3 still disagree about a failed quote until step 4 routes it to withhold, as repaired here. Three readers can share one error and no rule here catches it. The failed comment after creation remains a separate unresolved failure, not a scoring fix. Trusted delivery, denied access to private answers and the support and severe-conflict rules are unverified prerequisites for every paper (probe INV-004, INV-011).
- **Strongest dissent.** Agreement on 18 of 19 points is a preference among written plans, not data. A replay-only plan cannot say whether exposure to an opposing quote helps or hurts, and deferring it until a "concrete unexplained failure" may mean it is never tested, because replay cannot generate challenge answers. A withholding rule that fires often looks safe by returning fewer results, so withheld share and usable coverage over required slots must sit beside exact accuracy (R-005).

**Votes**

| Point | Winner | Reason and citation |
|---|---|---|
| S-001 | V1 | One heading per requirement after a plain-words block, shorter than V5 (V1 lines 3-41). |
| S-002 | V1 | Changed: one R-number per heading, none merged or repeated; my tie-break had no evidence (V1 lines 9-39). |
| C-001 | V2 | Identical evidence and questions for every reader, per-factor majority and one frozen mapping, with a counterexample; underlying statements also need checking (V2 lines 5-9; probe INV-004). |
| C-002 | V2 | Maps added, removed and edited evidence to every affected factor and checks creation apart from the failed comment, with rule-specific filing states (V2 lines 13-15; probe INV-002). |
| C-003 | V2 | Fullest withhold list with dissent retained and statement-level reconciliation, though support and severe-risk rules need freezing (V2 lines 19-21; V2 round 3, response 2). |
| C-004 | V2 | Zero-call case, one wave, deadline giving no level and summed token work; zero calls do not waive whole-result checks (V2 lines 25-27; probe INV-009). |
| C-005 | V1 | Fingerprint of delivered evidence and questions plus served identity, valid only with trusted observation of delivery (V1 lines 28-30; probe INV-011). |
| C-006 | V2 | Changed: ordered one reading, same-model triple, mixed triple and rule-only change on reusable replies separates count, diversity and combining (V2 round 3, response 3; probe INV-006). |
| C-007 | V4 | Margin and withholding share frozen beforehand, role and model effects kept apart (V4 line 50). |
| C-008 | V2 | Rater differences resolved from verified evidence or recorded unresolved before scoring; factor claims need factor-level references (V2 lines 37-39; probe INV-012). |
| X-001 | V2 | Withholds only on an unsupported decisive answer, tested jointly over permitted completions, so no quote is demanded for an absence (V2 line 19; probe INV-003). |
| X-002 | V2 | Accepts exact two-of-three as an experimental change with dissent kept and severe dissent withholding (V2 lines 7, 21). |
| X-003 | V2 | Requires three valid answers so a skipped third cannot hide a severe dissent, with an absent third recorded as unknown (V2 lines 7, 21; probe INV-008). |
| X-004 | V2 | Frozen cross-factor rules on assembled scores, rerun on the whole result even with zero new calls (V2 line 19; probe INV-009). |
| X-005 | V2 | Three calls and one wave carry no trigger rate to misstate (V2 lines 25-26; V3 round 2, response 4). |
| X-006 | V2 | Identical packet and questions for every reader, no subset or passage crosses (V2 lines 5, 27). |
| X-007 | V2 | Replay uses full sealed answers with each rule's own filing state and every scheduled slot kept (V2 lines 25, 31; probe INV-002, INV-008). |
| A-001 | V4 | QUALIFY: carry over only settled answers plus recorded support gaps; an abstained factor stays unsettled, never defaults or is re-asked out of scope (V4 lines 15, 22; probe INV-001, INV-009). |
| A-002 | V2 | QUALIFY: freeze mean exact credit over scheduled runs with missing runs zero (two hits and one missing is 2/3), for development ranking only, never pooled in confirmation (V2 line 31; probe INV-005). |

First comparison worth running (unscored): Stage 1 is the shared order, which I support as the first test. Compare one reading, a same-model triple, a mixed triple at equal count, then rule-only changes on identical stored replies, with the script-only and strong single controls. Stage 2 is separate and conditional, run only if stage 1 replay shows decisive disputes at a frozen share. It compares a challenge with a blind tiebreaker by one adjudicator model on the same decisive disputes of the stored triples, both choosing from the same score set with the same quote and abstention checks, and adds a statement-dispute variant. Fixed throughout: development cases, cleaned evidence, identical questions for every reader, the frozen rubric with its support, source-class and exclusive-scope rules, mapping, one retry policy, scheduled slots and totals, keyed filing states, per-call served-identity evidence, mean exact credit over scheduled runs and reference levels per scope from two independent blind human raters. Measure level-exact accuracy at filing and claim separately, corrections against regressions, severe misses, stability, withheld share and usable coverage over required slots. My view would change, and I would drop stage 2, if stage 1 shows few decisive disputes, if the challenge's regressions match or exceed its corrections, or if it does no better than the blind tiebreaker. No result is claimed here.

## Final recheck

## Invariant Probe Results

### In plain words

Background: This recheck covers only the seven previously open findings. The final proposed rules answer those counterexamples. No scoring experiment or implementation was assessed.

What each answer does: No answer needed.

Risks: Before scoring, specify and freeze evidence support and severe-conflict rules, verify what each reader received and prove private answers are inaccessible. The separate filing problem remains open: a comment can fail after creation. Scoring cannot recover the original record (round3-V2.md:20; round3-V5.md:20).

### Round 2.5: Fault-Finder Analysis, rechecked after final arguments

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-002 | state_variables | One filing score can seed every replay of the same evidence. | ADDRESSED | HIGH | A supported 2-to-1 split settles under majority but stays unresolved under the disagreement rule. An unrelated edit preserves both outcomes separately. Claim must match the original method, rule, reader assignment, repeat, rubric and filing revision. A missing or mismatched record means a claim miss, not a borrowed result. A skipped reader is not an agreeing reader (round3-V2.md:9; round3-V3.md:9; round3-V5.md:9). |
| INV-004 | guard_conditions | Three identical factor scores mean no material conflict remains inside that factor. | ADDRESSED | HIGH | Three scores of 1 cite publication, changed checks and unattended operation separately. The revised rule checks the statements against the same requested work before voting. With other factors totaling 3, three concurrent effects trigger Medium in the illustration; mutually exclusive alternatives do not add up. If both readings remain possible, withhold rather than accept Simple. This handles cited conflicts, not facts missed by every reader (round3-V2.md:10,31; round3-V4.md:10; round3-V5.md:10; ENGINE-EXPLAINED.md:34,47-51). |
| INV-006 | count_divergence | Three calls to one model versus three to different models measures the gain from adding readers. | ADDRESSED | HIGH | A mixed triple can beat a same-model triple even when one reading beats both. The selected test compares a preselected single reading with three of that model, then compares triples for diversity, then varies only the rule on identical replies. Repeat whole groups equally for stability. Pooling the three stability repeats into one triple would leave just one group, so the alternative shorthand is not equivalent (round3-V1.md:11,52; round3-V2.md:11,19,45; convergence-round3.json:145-161). |
| INV-008 | collection_boundaries | Complete triples alone suffice to estimate every method’s usable coverage. | ADDRESSED | HIGH | Two readers agree, no further check triggers and the third abstains. The designated single and agreeing pair can answer; the three-reader vote cannot. Keep all cases and slot outcomes, distinguish not required from missing, and record the unseen warning as unknown. Count warnings separately from correctness, without projecting complete cases onto missing ones (round3-V2.md:12; round3-V3.md:12,14; round3-V4.md:12). |
| INV-009 | interaction_effects | A count-only change cannot make a previously harmless evidence gap decisive. | ADDRESSED | HIGH | In the illustration, totals 5 and 6 both give Simple. One extra counted point makes 6 and 7 possible. Carrying the unsupported alternative and rechecking all combinations, conflicts and serious warnings now withholds the claim. No new reading or challenge is allowed on unchanged evidence (round3-V2.md:13; round3-V3.md:13; round3-V5.md:13). |
| INV-010 | interaction_effects | Matching the final reader and disputes alone isolates the effect of seeing opposing arguments. | ADDRESSED | MEDIUM | If the disputed scores are 0 and 2 but 1 is right, both the blind and exposed reader can now choose 1. They face the same evidence, quotation and abstention rules. If allowed answers differ, report only the combined effect. This needs a live comparison, not replay (round3-V2.md:18; round3-V3.md:15; round3-V5.md:15,20-21). |
| INV-012 | sufficiency_challenge | A verified level identifies which individual answers were right. | ADDRESSED | HIGH | In the parallel proposal §1, both (yes, no) and (no, yes) yield Medium. Independent outcome checks, scope attribution, verified citations and sealed references (CONSOLIDATED-APPROACH.md:24-25) support a level comparison. A second check requires evidence for the exact factor, question and scope before crediting dissent or a changed answer. Without it, report unresolved factors and reference coverage, score the verified level only and count warnings as rule triggers, not correct answers (round3-V2.md:14; round3-V3.md:14; round3-V5.md:14). |

### Summary

- **Total findings**: 7 rechecked (6 HIGH, 1 MEDIUM, 0 LOW)
- **ADDRESSED**: 7
- **UNADDRESSED**: 0
  - HIGH: 0
  - MEDIUM: 0
  - LOW: 0
- **Open HIGH IDs**: None among the seven scoring findings.
- **Residual disagreement**: The final tally settled 19 of 19 points, 18 unanimously. Only section order drew a dissenting vote (convergence-round3.json:2-7,19-35). The arguments still differ on testing without a safeguard and when to test specialists or challenges. Keep safeguards fixed for the main comparison. Deferring live tests may leave those effects unknown; replay cannot rule them out (round3-V2.md:19-21; round3-V4.md:25; round3-V5.md:21).
- **Verdict**: PASS for the revised comparison design on these seven findings only. This does not establish accuracy or readiness to score.

## Scoring Matrix

Each row names the paper preferred by at least four of five advocates on that point, including qualifications made in debate. Citations refer to the final arguments above; “ballot” means the corresponding row. Confidence describes the strength of the written case, not measured accuracy. Four votes allow 60-89%, five allow 90-100%. Close alternatives and missing definitions lower confidence. An explicit concession on the point adds ten percentage points once, within the vote band and capped at 99% unless all five explicitly concede.

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | V1 | 81% | Four preferred the shorter paper with one section per requirement in order. The parallel advocate preferred separating mechanics, failure and confirmation (V1, V2 and V4 ballots). |
| S-002 | V1 | 90% | One label per heading avoids merged or repeated numbers. The challenge advocate withdrew the tie-break for equally labelled headings, not a claim of superior content (V3 ballot; V5 changed votes). |
| C-001 | V2 | 94% | Identical evidence and questions let readers compare voting on each factor with voting on the final level without changing the task for the third reader (V3 ballot; V2 response 2). |
| C-002 | V2 | 95% | Map additions, removals and edits to every affected factor, keeping each rule’s filing result separate. Unlike treating creation as proof of posting, this preserves a failed comment as unresolved (V2 response 1; V5 concessions and ballot). |
| C-003 | V2 | 90% | Matching scores can conceal conflicting claims. The specialist changed votes after the parallel advocate required checking the underlying statements before voting, but the precise support and severe-conflict rules remain prerequisites (V4 changed votes; V2 response 2). |
| C-004 | V2 | 96% | Unlike the adaptive estimate, the parallel estimate includes zero new calls when no judgment changes, otherwise one concurrent group of three, a deadline and total token use. Zero calls still require checking the result (V3 ballot; V2 response 5). |
| C-005 | V1 | 91% | Recording the exact questions and evidence by fingerprint is more specific than naming the selected readers. The sender’s record alone proves neither receipt nor isolation from reference answers (V1 concessions; V2 ballot). |
| C-006 | V2 | 97% | Compare one reading with three by the same model, then change model mix at equal count, then change only the combining rule. The challenge advocate conceded that comparing two triples alone misses the first effect (V2 and V5 response 3). |
| C-007 | V4 | 93% | Preset limits on required gains and withheld ratings give clearer reasons to stop than an undefined frequency of escalation. The actual limits remain unspecified (V3 and V4 ballots). |
| C-008 | V2 | 96% | Resolve reference disagreements from evidence or mark them unresolved before scoring, rather than inferring correctness from a final level. Claims about one factor require a separate reference for that factor and scope (V3 ballot; V2 response 6). |
| X-001 | V2 | 95% | Rather than accept every unsupported negative or demand a quote proving absence, test all permitted answers together and withhold if the level or safety result can change (V1 ballot; V2 response 5). |
| X-002 | V2 | 91% | A valid two-to-one factor split need not open a challenge. The vote is experimental, follows evidence checks and cannot override a substantiated severe warning (V2 and V3 ballots). |
| X-003 | V2 | 98% | Requiring all three valid replies preserves warnings an agreeing pair might skip. The adaptive advocate conceded the loss; a missing third leaves the warning unknown, not absent (V3 concessions; V2 response 4). |
| X-004 | V2 | 95% | Unlike relying on a split to trigger review, the revised rule rechecks the whole result when a count changes, even without new reader calls. A majority cannot clear a contradiction (V2 and V3 response 5; V1 ballot). |
| X-005 | V2 | 99% | Parallel review uses three calls in one group for judged cases. The adaptive advocate conceded that escalation saves no wait and that each case without escalation still saves one call (V3 concessions; V2 ballot). |
| X-006 | V2 | 98% | Identical independent inputs avoid signalling a dispute through selected passages or questions. The specialist acknowledged the conflict in passing a peer’s quotation (V4 concessions; V2 ballot). |
| X-007 | V2 | 99% | Fixed rules can reuse saved replies with their own filing records and missing replies preserved. The challenge advocate conceded that replay cannot generate later revisions or the final judgment (V2 responses 1 and 4; V5 concessions). |
| A-001 | V4 | 96% | QUALIFY: Carry only settled values, retaining gaps and alternatives. An earlier abstention remains unresolved after unrelated edits, without a default or a new reading of unchanged evidence (V4 ballot; V2 response 5). |
| A-002 | V2 | 94% | QUALIFY: Average exact matches across scheduled development runs, not a majority of repeats. Two matches and one missing result earn two-thirds credit; repeat whole groups to assess stability (V1 ballot; V2 response 3 and ballot). |

## Convergence Assessment

- Points resolved: 19 of 19
- Alignment: 100%
- Threshold: 80%
- Status: CONVERGED
- Unresolved points: None under the four-vote rule. Eighteen points were unanimous. Only section order drew one dissent (S-001).

**Coverage and changes.** Each round covered presentation (1), structure and comparison design (4), and decision or validity rules (14). Each advocate voted on all 19 points; the five unique contributions and first-test choices were not votes. Agreement rose from 11 of 19 (57.9%, six unanimous) to 18 of 19 (94.7%, fifteen unanimous) to 19 of 19. Nineteen individual votes changed in the rebuttals. Six changed in the final round: four on comparison design (C-006), one on conflict checks (C-003) and one on heading labels (S-002). All 30 shared-assumption responses were QUALIFY, including the adaptive advocate’s single explicit disposition after “Changed.” in round 2 (A-002). No assumption went unanswered.

**Independent checks.** The first check failed despite the round 2 tally. Five of 12 findings were addressed; six high-severity findings blocked agreement and one medium finding was a warning. The final recheck passed all seven remaining points: separate filing records (INV-002), conflicting statements behind equal scores (INV-004), reading count versus model diversity (INV-006), incomplete replies (INV-008), renewed checks after count changes (INV-009), matched answer choices for a live challenge (INV-010) and independent evidence for factor-level claims (INV-012). No high-severity finding remains open in that check. This applies to the revised design only, not to an implemented or tested scoring system.

**First comparisons and dissent, unscored.** The final arguments share an order for development: compare one reading with three by the same model, compare those three with a mixed group of three, then vary only the rule used on saved replies. They differ about what else to test:

- The single-reader advocate would also switch the joint check for unsupported answers off and on to measure lost coverage (V1 first comparison). The parallel advocate would keep it fixed in the main test, use script-only and strong single-reader controls, and repeat whole groups rather than pool stability runs into one vote (V2 response 3 and first comparison; recheck INV-006).
- The adaptive advocate would replay all three starting pairs against parallel voting to count calls saved, missed warnings and missing results. Replay cannot measure live delay or prove the third reader was blind (V3 first comparison).
- The specialist advocate proposes a later comparison with two generalists, swapping models to isolate role effects (V4 first comparison). The challenge advocate proposes a later live comparison only at a preset rate of decisive disputes, using the same final reader and allowed answers with and without exposure to the arguments (V5 first comparison). Both warn that waiting for unexplained errors may leave these effects untested (V4 and V5 strongest dissent).

**Limits.** Agreement is about the papers, not which method is accurate. Shared errors can survive a unanimous vote. The proposed comparison still needs fixed evidence and severe-conflict rules, observed delivery and proof that readers cannot access private answers. A failed comment after creation remains a separate unresolved problem. Report withheld results and severe misses alongside accuracy. The separate confirmation standard remains at least 80% exact at filing and at claim independently, with fixed totals, missing predictions counted as misses and no automatic rerun (V2 final concessions and votes; V5 final concessions; independent recheck summary).
