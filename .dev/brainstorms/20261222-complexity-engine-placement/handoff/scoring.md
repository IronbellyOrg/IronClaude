<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 2 (haiku:analyzer) -->
<!-- Merge date: 2026-12-22T15:36:21Z -->

# How to test complexity ratings at filing and claim

## In plain words

<!-- Source: Variant 1 (sonnet:architect), opening and Sections 1-6; Base (original, modified), Sections 1 and 5; merged per Change #1. -->
Background: Compare the same issues when filed and when picked up for work (claim). Start with one reading against three by the same model, then change the model mix, then change only how saved answers are combined. Prefer a strong single reader unless extra readings give a clear gain at both stages without more severe misses or too many withheld ratings.

What each answer does: No answer needed. This is a proposed test, not a model ranking, permission to run it or a deployment decision.

Risks: Readers can all miss the same fact. Before scoring, define what counts as support and a severe warning, verify who received which material and prove readers cannot open the reference answers. Recovery after a failed filing comment is still unresolved.

<!-- Source: Variants 4 (sonnet:qa) and 5 (sonnet:analyzer), final arguments, strongest dissent; merged per Change #1. -->
**Dissent:** Waiting for a specific pattern of errors could leave specialist roles and challenges untested. Replaying saved answers cannot show how a reader would respond to a different assignment or to another reader's argument.

> **Design evidence for [issue 1545](https://github.com/IronbellyOrg/IronClaude/issues/1545)**. Read the [architecture](architecture.md) first. Then see the [public brief](brief.md), [portable debate prompt](prompt.txt), [differences](adversarial/diff-analysis.md), [debate transcript](adversarial/debate-transcript.md), [initial faults](adversarial/invariant-probe.md), [recheck](adversarial/invariant-recheck.md) and [validated document scores](adversarial/base-selection.md). Private source links and personal information are omitted from this edition. Paper numbers refer to the five original designs listed below. Arguments and scoring evidence are included for audit, not as the final specification.

## 1. How a rating is made, with an example (R-001)

<!-- Source: Base (original, modified), Section 1, placement and disagreement limits per Change #1. -->
Keep the division of work in *Where issue complexity ratings belong*, “Who does what” and “Accept only a complete reply.” The same rating rules apply at both stages. Code counts each observable fact once. Readers answer only questions that need judgment. Define each aspect of difficulty (a factor), its sources, how answers become scores and how scores become **Simple, Medium or Complex** once for all methods. Counted facts are not votes.

The prior proposal leaves a disputed factor unsettled and returns no level. Majority voting and other ways to settle disputes are experiments only. The rating supplies evidence, scores, gaps and a level when usable. It does not assign hours or planning size, choose a route, approve or launch work, change safeguards or move responsibility between packages.

<!-- Source: Base (original, modified), Section 1, voting illustration retained per Change #4. -->
**Illustration, not a formula.** Suppose either of two difficulty flags makes the level Medium, otherwise Simple. Three readers return (yes, no), (no, yes) and (no, no). Two readers give Medium, but a majority on each flag gives (no, no), hence Simple. This shows why the votes differ, not which is right. Both results must pass the evidence checks in section 3.

## 2. What evidence changes and who decides (R-002)

<!-- Source: Base (original, modified), Section 2 and final response 1; Variant 4 (sonnet:qa), Sections 1-2; merged per Change #2. -->
**Filing.** Share one verified, stable record of what was available after creation: the full issue, comments, labels, type, dependencies, linked work and relevant file lists. Give readers the same evidence for that stage, without old ratings, routing hints, estimates, planning sizes, later evidence or reference answers. Keep the original record outside the readers' view. If removing hints would hide real work, flag the gap and withhold.

Separate creation from posting a comment. A failed comment can follow successful creation. Keep the error, verify creation independently and mark an unavailable filing record incomplete. Do not assume a rating was posted or that no issue exists. Recovery remains open. See *Where issue complexity ratings belong*, “Filing” and “Claiming the work.”

<!-- Source: Base (original, modified), Section 2 and final responses 1 and 5; Variant 4 (sonnet:qa), Section 2; merged per Change #2. -->
**Claim.** Methods can reuse unchanged raw replies for comparisons, never another method's filing result. Match the original result by repository, issue, method, voting rule, reader assignments, repeat, scoring rules and filing revision. Require one complete current revision including the claim's investigation, accuracy check and predicted files. Mixed revisions, incomplete reads or a missing or incompatible original block the update. Never substitute a later rating or start over.

1. Map additions, edits and removals to every affected factor. A missing page is not a deletion. Update counts and ask again only about factors with changed judgment evidence. Show old and new values, source and reason for each change, or report no change.
2. Carry only settled values as settled. Preserve supporting evidence, disagreement, unresolved answers and possible alternatives. An abstention stays unresolved after an unrelated edit. A split accepted under one voting rule remains open under a rule that required agreement.
3. Recheck the whole result, even with zero new calls. **Example:** if totals of 5 and 6 both mean Simple, one new counted point can make 6 and 7 possible, now Simple or Medium. Withhold without asking about unchanged evidence.

## 3. How to handle gaps, conflicts and shared mistakes (R-003)

<!-- Source: Variant 5 (sonnet:analyzer), Section 3; Base (original, modified), Section 3 and final response 4; merged per Change #3. -->
**Before any vote**, fix the required sources, allowed interpretations, conflicts, minimum levels and severe warnings. Specify how to recognize each from the evidence. Apply the same checks to every method, including unanimous answers. These are proposed checks, not demonstrated capabilities.

1. **Check completeness.** Record every scheduled reader, question, round and attempt. Distinguish valid, missing, invalid, duplicate, abstained and not required for each method. Require exactly one valid answer per required reader and question. Reject duplicates before combining rows, along with extra, stale, mismatched or mixed-attempt answers. Withhold if a required reader fails or abstains, or a required source is unreadable. A skipped optional reading is not a vote.
2. **Check meaning.** Keep each answer, its supporting passage or recorded gap, and the work it claims to describe. An affirmative answer needs a verified passage supporting it in context. A word in a prohibition or rejected proposal is not support. Do not demand a quotation proving absence or silently accept an unsupported negative. Test all permitted alternatives **together**. Even if each alone leaves the level unchanged, withhold if any allowed combination changes the level or safety outcome. Retain nondecisive gaps.

<!-- Source: Base (original, modified), Section 3 and final responses 2 and 5; Variant 5 (sonnet:analyzer), final response 2; corrected Change #3. -->
3. **Reconcile statements, not just scores.** Compare claims within and across factors against the same version of the requested work and the counts. Where verified effects apply together, recompute the factor from the fixed question rules and enforce any minimum level before voting. Never add mutually exclusive alternatives. If the evidence cannot distinguish interpretations, preserve them and withhold if the difference could affect the level or safety.
4. **Check the combined result too.** Keep dissent. Withhold on a required gap, unresolved conflict, unresolved tie or a supported warning that the proposed level would miss a severe danger under the preset rule. A majority cannot overrule those checks. Keep usable evidence even when no level can be returned.

<!-- Source: Base (original, modified), final response 2 and Section 3; recheck of matching scores; corrected Change #3. -->
**Illustration:** Three readers each score potential harm at 1. One cites publication, one a change to checks and one unattended operation. If all three apply, the example gives 3 for harm, not 1. With 3 other points the total is 6, normally Simple, but the minimum for all three effects raises it to **Medium**. If the evidence also allows an interpretation giving Simple, withhold. These are illustrative rules from *The complexity engine, explained end to end*, “The five things it scores” and “From scores to the rating.”

**Shared mistakes remain possible.** In *Complexity framework: the re-score evidence*, “Totals for all 12 holdout items” and “What it means,” two scorers agreed on 11 of 12 levels but matched provisional labels on only 6 and 7 respectively. Those labels did not establish the right answer. No vote catches a fact everyone missed.

## 4. How to verify independence and measure the work (R-004)

<!-- Source: Variant 1 (sonnet:architect), Section 4 and final concessions; Base (original, modified), Section 4; merged per Change #3. -->
**Selection is not delivery.** The panel selector records choices, not proof of receipt or service. For each call, match the requested model to independent evidence of which model answered. Have a trusted observer verify the exact delivered evidence and questions against content fingerprints, identifiers computed from each. A saved request or an identifier echoed by a reader is not enough. An unavailable, unknown or substituted required reader invalidates that comparison, as does a duplicate when distinct models are required. No silent replacement.

**Isolate the first readings.** Use fresh, read-only contexts with access only to the assigned material. Treat issue text as data, not instructions. Screen inputs and replies for secrets before sharing or saving them. Stop on a hit without exposing it. Do not show peer answers, selected passages or hints about a dispute. Demonstrate that a reader cannot open a planted private answer file. Without proof of delivery and isolation, do not qualify the method. See *Where issue complexity ratings belong*, “Proving what actually ran.”

<!-- Source: Base (original, modified), Section 4; Variant 3 (sonnet:performance), Sections 1, 2 and 5; Variants 4 (sonnet:qa) and 5 (sonnet:analyzer), Section 4; merged per Change #5. -->
**Estimated work per method, not measurements.** With no new judgment questions, every method needs zero calls, replies and model waits, but still needs checks. Otherwise the table counts one request per reader per round. Readers in a group run together, so the group adds one wait. The last three rows describe later comparisons, not extra work in the first test.

| Method | Calls, best / worst | Waits, best / worst | Text processed and rules to maintain |
|---|---:|---:|---|
| All-negative script or replay of saved replies | 0 / 0 | 0 / 0 | No new model text. Maintain the script or replay rules and saved records. |
| Each single, including the strong control | 1 / 1 | 1 / 1 | One input and reply. No vote. |
| Three parallel readings, repeated or mixed model | 3 / 3 | 1 / 1 | Three inputs and replies. Track assignments and voting rules. |
| Pair with conditional third | 2 / 3 | 1 / 2 | Two or three full inputs and replies. Maintain both triggers and skipped-reader records. |
| Two generalists or two specialists | 2 / 2 for both assigned | 1 / 1 | Two inputs, full or assigned questions. Track ownership, swaps and interacting factors. Only one specialist is needed if just one group changes. |
| Three readings plus blind final decision for decisive disputes | 3 / 4 | 1 / 2 | Three inputs and replies, plus one independent reading if needed. Track matched disputes. |
| Three readings plus challenge and final decision for decisive disputes | 3 / 7 | 1 / 3 | Three inputs and replies, up to three responses to challenges and one final reading. Preserve both rounds and the decision. |

<!-- Source: Variant 4 (sonnet:qa), Section 4 and rebuttal responses 1 and 3; Base (original, modified), Section 4; merged per Change #5. -->
The specialist paper's separate flagged recheck would add up to two calls in one more wait, reaching four calls and two waits for both roles. Do not count it as part of a two-reading comparison. Count all input and output tokens (units of text), including repeated evidence. Measure elapsed time from preparation through the slowest reply in each successive group and all checks. Expiry of the fixed deadline means **no result**, not a fast success. No retries.

## 5. How to compare methods and reverse the choice (R-005)

### Separate reader count, model mix and voting

<!-- Source: Variant 1 (sonnet:architect), Section 5; Variant 5 (sonnet:analyzer), Section 5 corrected by final response 3; Base (original, modified), Sections 1 and 5 and final responses 3-4; merged per Change #4. -->
First set the references and lock the study as described in section 6. Use the same development cases, cleaned stage evidence, questions, scoring rules, support and warning checks, deadline and no-retry policy. Keep the original replies unchanged, including failures. Repeat the **whole comparison** equally for each case. Within each repeat:

1. **Establish comparisons.** Include a script that answers every judgment question “no” solely to show what judgment adds. Never substitute that default for missing evidence. Compare one strong reader selected in advance and each proposed model, Haiku, Ember and Luna, alone.
2. **Change the count.** Compare one preassigned reading with a group of three fresh, isolated readings of that same model under one fixed rule. Set the rotation of models in advance. Intentional repetition is a diagnostic, not three distinct models. The three readings are not three repeats of the study.
3. **Change the mix.** Keep the count and rule fixed. Compare the same-model group with three simultaneous readings, one by each distinct model. Comparing these groups alone does not test the benefit of extra readings.
4. **Change the rule.** Reuse identical saved answers with each rule's own filing history. Require three valid readers for each parallel rule. Do not discard incomplete cases: a valid designated single can still answer even if the panel cannot.

<!-- Source: Base (original, modified), Sections 1, 3 and 5; Variant 1 (sonnet:architect), final comparison; merged per Change #4. -->
| Rule under test | Decision after the common checks |
|---|---|
| Withhold on disagreement | Require agreement on every judged factor, then convert the scores to a level once. Otherwise withhold. |
| Vote per factor | For each factor require an exact score match from at least two of three, including unanimity. Convert the settled scores to one level once. Three different scores on any factor mean no level. |
| Vote on levels | Calculate a level for each reader first. Require at least two identical levels. Three different levels mean no level. |

**Example:** Two low votes and one supported severe warning against that result block both majority and agreement rules. Without a blocking warning or other failed check, a valid two-to-one factor split settles by factor majority but fails the agreement rule. Turning off the joint evidence check to study lost coverage was also proposed. That diagnostic stays outside ranking.

### Check what a skipped reader costs

<!-- Source: Variant 3 (sonnet:performance), Sections 1, 2 and 5 and final responses 1-5; Base (original, modified), final response 4; merged per Change #5. -->
Replay Haiku with Ember, Haiku with Luna and Ember with Luna. For each pair compare asking the remaining model on **any split** against asking only on a **decisive split**, one that could change the level or safety result. Require both initial readings. If triggered, add one valid independent reading of the same evidence and full current question set, not just the disputed questions. Use the factor vote and check all warnings. Do not use the third reader to replace a failed required reply.

Without a trigger, keep agreement and record any remaining differences as unsettled. Never infer a third vote. Withhold if a required factor is unsettled or a safety conflict remains. For a count-only update, recheck without reopening unchanged questions.

<!-- Source: Variant 3 (sonnet:performance), final comparison; Base (original, modified), final response 4; merged per Change #5. -->
Compare settled values **and** usable levels with parallel voting. Report how often each trigger fires, calls saved, extra waits and cases where a skipped third reply would have blocked the result. Check that reply separately, never feed it into the simulated pair. Count such warnings as checks triggered, not proof the dissenter was right. If the reply is unavailable, report the warning as unknown. A skipped call saves one call; a triggered call adds one wait. Replay cannot measure live delay or prove the third reader was unaware of a dispute.

### Keep two live tests separate

<!-- Source: Variant 4 (sonnet:qa), Section 3 and final comparison; merged per Change #6. -->
**Specialists.** If errors persist in one group of questions, compare two specialists, each assigned one group, with two generalists who each answer all questions. Use the same two models and full evidence, then swap the specialists' assignments. For example, one could assess what remains unknown and the other potential harm. Check interacting factors against each other and the counts without passing a peer's selections or excerpts. If results follow the model rather than the assignment, do not credit specialization.

<!-- Source: Variant 5 (sonnet:analyzer), Sections 1 and 5 and final responses 6-7; Base (original, modified), final argument on matching allowed answers; merged per Change #6. -->
**Challenge.** If decisive disputes reach a share set in advance, keep the three independent answers sealed. Allow one round in which readers see anonymous positions and supporting passages in random order. Use only the original evidence. Append revisions without replacing originals. On the same disputes compare the same final model in two fresh contexts: evidence alone, or evidence plus the original arguments and revisions. Both may choose any allowed score, even one nobody proposed, with identical support and abstention rules. Missing required support or abstention means no decision.

Compare each final level with the level from the same fixed rule on the sealed answers. Count right-to-wrong and wrong-to-right changes against independent references for both groups. Neither this effect nor specialist focus can be inferred from the original replies. Both tests belong to development only.

### Decide whether extra readers earn their place

<!-- Source: Variant 4 (sonnet:qa), Section 5; Base (original, modified), Sections 5-6 and final responses 3-6; merged per Change #7. -->
**Proposed development rule.** For each stage, score an exact match as one and everything else as zero. Average all scheduled whole repeats for each case, then average across eligible cases. Two matches and one missing result earn two-thirds, not a majority win. Report separately how often repeats agree. On matched cases count corrections (control wrong, candidate right) and regressions (the reverse). Show unusable results alongside severe underestimates, such as Complex rated Simple. Withholding often can make a method appear safe.

Only fully checked, non-diagnostic methods can advance. At **each** stage require extra readers to beat the strong single control by more than a preset accuracy margin, correct more cases than they break, cause no more severe misses and stay within a preset withholding limit. Shared errors or failed readings can erase the gain. Prefer the eligible single control on parity. Specify the margins, limits, ranking and tie rule before use, not after seeing results. No values for these development limits are approved here. Stop if none qualifies. Lock just one choice from development evidence.

## 6. How to set independent reference ratings and confirm the result (R-006)

<!-- Source: Base (original, modified), Section 6 and final response 6; Variant 4 (sonnet:qa), Section 3; merged per Change #7. -->
**Before prediction.** Verify what evidence existed at each stage. For each scope, have two people independently assess the completed work attributable to that request. Give them verified outcome evidence without issue prose, earlier labels, predictions or each other's answers. Check decisive sources, resolve disagreements by evidence or disclose them as unresolved. Only a verifiable history and a settled independent reference qualify a case for that stage. Disclose exclusions, missing references and unresolved disputes before prediction. Seal the reference answers away from predictors.

A verified level does not prove which individual answer was right. Require independent evidence for the exact factor, question and scope before crediting a dissent or a changed answer. Otherwise score only the verified level, report how many questions had references and leave the rest unresolved.

<!-- Source: Base (original, modified), Sections 5-6; Where issue complexity ratings belong, Score filing and claim separately; merged per Change #7. -->
**Before any scored calls.** Keep related work on one side of the split, including issues sharing a parent or change. Keep December cases out of development. Lock eligibility, cases, groups, inputs, methods, reader assignments, instructions, scoring rules and programs, safeguards, scheduled repeats, thresholds and separate filing and claim totals. Independently check scope and isolation. Never shrink a total after seeing predictions.

<!-- Source: Base (original, modified), Section 6 and final concessions; merged per Change #7. -->
**Confirm once on untouched groups.** Use the one locked choice and all safeguards. Require **at least 80% exact at filing and at least 80% exact at claim**, each against its own adequate fixed total. Never pool them: 9 of 10 and 7 of 10 fail. Missing, invalid and withheld predictions score zero. If a failed filing blocks an eligible claim, count a miss at both stages.

Report exact matches, usable coverage, missing and withheld results, uncertainty, underestimates and severe misses by level and kind of work, including code and knowledge work. Failure, zero eligible cases or thin evidence cannot certify a method. No automatic rerun, retuning or second candidate on the same confirmation cases. This design establishes no accuracy result.

## References

<!-- Source: Base (original, modified), References; public section names and proposal sources per Change #1. -->
- Original proposals: [one reader](adversarial/variant-1-sonnet-architect.md), [three parallel readers](adversarial/variant-2-haiku-analyzer.md), [a pair with a conditional third](adversarial/variant-3-sonnet-performance.md), [factor specialists](adversarial/variant-4-sonnet-qa.md) and [one challenge](adversarial/variant-5-sonnet-analyzer.md).
- Revisions: [final arguments, round 3](adversarial/debate-transcript.md), [points of agreement and dissent](adversarial/matrix.md) and [recheck of seven failure cases](adversarial/invariant-recheck.md). The [choice of starting paper](adversarial/base-selection.md) concerned the document, not which method works.
