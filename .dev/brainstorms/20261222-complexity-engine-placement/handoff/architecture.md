<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant V1 (variant-1-sonnet-architect) -->
<!-- Merge date: 2026-12-22T07:50:39Z -->

<!-- Source: Base (original, modified), Section 1; Variant 2 (sonnet:architect), Section 1; Variant 3 (sonnet:architect), Sections 1 and 4.5. Change #1: separate feasibility, value and vote. -->
# Where issue complexity ratings belong

## In plain words

<!-- Source: Base (original, modified), Section 1; Variants 2 and 3, Section 1; final arguments on ownership and independent recheck, row INV-006. Change #1. -->
Background: The earlier approach calls one skill, a set of instructions and rules, to rate an issue when it is filed and update it when someone takes the work. Either location for the checking code is feasible in principle. Assume the review engine can receive text.

What each answer does: No answer needed. This comparison does not approve a build.

- A separate installed package keeps the rating independent of review and can still use its checks.
- A module inside review puts evidence and reply checks under the same maintenance process as [Decide](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-decide-protocol/SKILL.md#L9-L29), a tool that checks requests and returns recommendations. **Two advocates favored this, one preferred the separate package.** The benefit depends on continued shared work, not on passing text.

Risks: **[A failed comment can hide a real filing](#filing): OPEN, HIGH, UNADDRESSED (INV-006).** Neither maintenance savings nor better ratings have been demonstrated.

> Public edition of the [architecture discussion](https://github.com/IronbellyOrg/IronClaude/issues/1545#issuecomment-7951998004). Local working papers, chat and private links are omitted. Code links refer to the reviewed revision. For the subsequent scoring comparison, see [the scoring proposal](scoring.md).

## What each location buys

<!-- Source: Base (original, modified), Sections 1 and 3-4; Variant 2 (sonnet:architect), Sections 1 and 2.4; Variant 3 (sonnet:architect), Sections 4.4-4.5. Change #1: compare the same work. -->
**Feasibility.** The working requirements and order of work govern this comparison. The earlier example puts the rules in the skill and gives a script two jobs: collect facts and calculate a checked result. It does not mandate a package. All three papers still need complete issue reads, a trustworthy record of the filing, rules for changes, and two independent [accuracy tests](#how-to-tell-whether-it-works). None proves those work.

<!-- Source: Base (original, modified), Sections 1 and 9; Variant 2 (sonnet:architect), Section 2.4; Variant 3 (sonnet:architect), Sections 2.5 and 4.5. Change #1: use final ownership arguments rather than migration estimates. -->
**Value.** The review engine hosts checking tools. Its [panel selector](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/panel.py#L686-L727) chooses models. Hosting a tool and attaching text to that choice are different decisions.

| Proposal | Extra work beyond the linked approach | Benefit if it pays off | Strongest objection |
|---|---|---|---|
| Separate package | Install and register a versioned rating command outside review. Maintain imports and separate study tools. | A small installation with no need for review to host the rating. | Shared checks can change under it. Separate copies can drift. |
| Review module with a shared reference | Register the module and optionally put one pointer to the material on the selector's result. | Several readers of identical text can find the assignment in one place. | One fewer lookup is little gain for one reader. Existing readers need compatibility checks. A pointer is not proof of delivery. |
| Review module with separate assignments | Register two live operations under review. Keep each reader's assignment apart from selection. | Maintain evidence and reply checks alongside Decide without changing model selection. | Review must agree to host the work. Separate records still need matching and a one-off study may not justify shared upkeep. |

<!-- Source: Base (original, modified), Section 1; Variant 2 and Variant 3, Section 1, corrected by round 3 and validated base selection. Change #1. -->
**What the vote means.** The shared-reference advocate changed sides and joined the separate-assignment advocate for common oversight of the two checks, not a mandatory panel change. The dissent disputes the recurring saving: an issue score is not a review verdict, and either package can import those checks.

<!-- Source: Base (original, modified), Section 1; Variants 2 and 3, Section 1; validated selection and final comparison. Change #1. -->
**How the document was chosen.** At the round limit the validated selection picked the separate package paper for structure. It led the separate-assignment paper by about 5.012 percentage points, outside the tiebreaker. No paper passed the correctness checks. All 58 comparisons had majorities, 51 unanimous and seven split. The open filing failure blocked convergence despite those votes. Neither the vote nor the paper ranking measures rating accuracy.

## Who does what

<!-- Source: Base (original, modified), Sections 2.1-2.3 and 4.2; Variant 3 (sonnet:architect), Sections 2.3-2.6. Change #2: narrow the handoff and correct assumed callers. -->
The proposed flow is the same in both locations. At filing and claim, the issue command (`/sc:issue`) calls the same proposed complexity skill (`sc-complexity-protocol`) internally. A person need not invoke a second command.

| Who | Responsibility, in order |
|---|---|
| Issue handling | Identify the issue and stage, supply the verified original on an update, and provide the claim's own [evidence](#claiming-the-work). |
| First operation: collect | Read the evidence, count what can be counted, record what is missing, check for changes and generate only the required questions from the skill's rules. |
| Skill | Give a read-only checker the [cleaned material](#keeping-predictions-independent) and questions. Save safe replies unchanged. If no questions are required, call no reader. |
| Second operation: calculate | Validate the replies, calculate the rating, and write a new versioned result without replacing an earlier one. Return status, factor scores and their sources, level if valid, gaps, changes and reasons, versions and the reference to the saved record. No hours, planning size, approval or instructions to launch. |
| Issue handling, estimator and planner | The caller controls publication, protections and what work to start. A separate estimator reads the rating to supply hours and a planning size where supported. The iteration planner reads saved values and keeps its own checks for missing facts, size and approval. |

<!-- Source: Base (original, modified), Sections 2.3 and 4.2; Variant 3, Sections 2.6 and 3.1; latest consumer inventory and round 2 withdrawal. Change #2. -->
The latest inventory is a draft about **60 decisions**, not 60 connections. Of three full uses, only filing and claim need ratings. The third reuses saved sizing. Ten use part of a result, 46 have no justified new connection and one is unresolved. A facts helper supplies evidence; it is not another customer. Planner checks stay local. Drafting depth, amount of work, difficulty, time, planning size, permission and choice of steps are not interchangeable.

<!-- Source: Base (original, modified), Sections 4.2 and 11.2; Variant 3, Section 2.6; round 2 V1 retraction. Change #2. -->
Do not bring review findings, severity, rounds or verdicts into the rating. Limit the skill to the two live operations, never study commands. Test code dependencies separately: checking imports cannot constrain what instructions tell a skill to run. Nor does the separate package guarantee isolation: the reported import check loaded review commands through the common parent.

## What changes when review accepts text

<!-- Source: Base (original, modified), Sections 2.3, 3.5 and 9; Variant 2 (sonnet:architect), Section 2.4; Variant 3 (sonnet:architect), Section 2.5. Change #3: grant text input and separate assignment from delivery. -->
Grant the engine text input. For one live reader, the skill can supply the checked evidence and questions directly, or the module can prepare them for the skill to deliver. Neither needs a panel call. The skill launches the readers, not the selector.

- **Separate record.** Record the reader, requested model if applicable, and a checked reference to the material with its content fingerprint (an identifier calculated from the contents) and byte length. Different readers can receive different views. The shared-reference fallback keeps the reference in the request and links it to the selection result.
- **Optional shared record.** For several readers of identical material, include that reference once with the selected names. This saves one lookup. Keep raw issue text out of selection logs. No template rewrite or product change before calibration follows. Existing callers must still get compatible results, and readers opting in must handle the added field. Neither has been tested here.

<!-- Source: Variant 2, Section 2.4; Variant 3, Sections 2.5 and 9.1; round 3 V2 and V3, corrected by the delivery probe. Change #3. -->
A file can be swapped after assignment while preserving the quoted sentence. A reader repeating the expected fingerprint could then pass a quote check on the wrong file. Without a trusted sender checking and delivering the **same exact evidence and questions**, the record shows intent only. It proves neither receipt nor understanding.

**Proposed comparison, not a result:** hold material, rules, readers, launch method and replies fixed. Change only who supplies the text, then only where the assignment is recorded. Count swaps caught, duplicate work avoided and callers affected. Better scores from different reviewers would not show a delivery benefit. See [when to reconsider](#when-to-reconsider).

## What makes a rating usable

<!-- Source: Base (original, modified), Sections 4.1 and 8.5-8.6; Variant 3 (sonnet:architect), Sections 8.5-8.6. Change #4: one definition, separate versions. -->
**Proposed rules, not a chosen formula.** Keep one definition in the skill, not an old global document or second table in code. Each factor, meaning one aspect of difficulty, names its sources, exact test or count, examples for each level, thresholds and which changes require a new score. Generate questions from that definition. Identify the rules, instructions, scoring program and record formats separately. Reject unknown fields, evidence kinds, versions or scoring methods. Comparing methods in a study does not give a live caller a switch to choose one.

<!-- Source: Base (original, modified), Section 4.1; Variant 3, Section 3.2; working requirements and earlier hand check. Change #4. -->
Use real examples of agents working with helpers, reading repository files, depending on other work and choosing between approaches without knowing everything up front. Check every level against actual code, research and skill design work, including the lowest level. A small change can be hard and a large change mechanical. Measure work amount from evidence, never time or a bullet count alone. Consequences concern what gets past normal review and repairs, or cannot be undone.

<!-- Source: Base, Section 4.1; Variant 3, Section 3.2; example hand check and the seven-factor helper. Change #4. -->

The five-factor example counted requested results, affected parts and links, and used questions about uncertainty and consequences. The [older calculation](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/scripts/complexity_facts.py#L81-L119) requires seven scores and also tests approval authority. Changing cutoffs cannot make them interchangeable. Separate counting errors from errors of judgment and from actual missed harm: the hand check found three wrong lowest consequence judgments among nine, one of the nine uncertain, and 14 matches among 28 positive scores. That is not overall accuracy.

### Accept only a complete reply

<!-- Source: Variant 2 (sonnet:architect), Sections 2.3 and 8.2; Variant 3 (sonnet:architect), Sections 8.1-8.2; round 3 correction for INV-002. Change #4. -->
1. **Before sending**, bind a fresh, single-use attempt to the repository, issue, stage, independently verified filing record (none at filing), evidence revision, instructions, rules including the change map, scoring program and exact reviewer-question pairs. Use the [related-issue reader's restrictions](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/agents/issue-judge-t2.md#L13-L27), not its different question or answer format. No shell, writes or network for the checker.
2. **Before calculating**, require one reply per assigned reviewer and exactly one answer for each required pair. Detect duplicates before collapsing rows. Two answers to the first question cannot replace a missing second answer. Reject extra, missing, stale, mismatched or mixed-attempt rows. Zero questions means zero replies. This is a final-round correction, not a check the original papers already supplied.
3. **Check meaning as well as words.** Each affirmative answer needs a quotation located in the identified source and context that supports it. “Publish” can occur in “do not publish” or in a rejected alternative. Scan evidence and replies for secrets before saving. Stop on a hit without printing the secret or quietly dropping part of the work. If adapting the [file citation check](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/findings.py#L123-L169), disclose its 12-200 character limit and count genuine quotes rejected for format separately.

<!-- Source: Base (original, modified), Sections 8.2 and 8.7; Variant 2, Sections 7 and 8.2; Variant 3, Section 8.2. Change #4: withhold instead of guessing. -->
**Failure is not a low score.** No readable evidence means no assessment. Incomplete evidence means identify the gap and affected factors. Only a complete read can establish a genuine zero. Missing evidence is not “no.” If readers disagree, mark the factor unsettled and the result partial, not settled by majority. Withhold a level on any required gap or persistent reply failure. A permitted second try for a bad live quotation is a fresh complete attempt, never repair or combination of replies, and never a retry of a locked test.

## When the rating can be used

<!-- Source: Base (original, modified), Sections 2.3 and 8.1; Variant 2 (sonnet:architect), Sections 2.2 and 8.1; Variant 3 (sonnet:architect), Section 8.1; round 3 and independent recheck. Change #5. -->
### Filing

<!-- Source: Variant 2, Section 2.2; Base (original, modified), Section 2.3; final arguments replace the early cutoff. Change #5. -->
**At the revision reviewed**, [drafting depth determines the initial choice](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-issue-protocol/refs/create.md#L59-L78). There is no new issue number at template selection. [Creation comes later](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-issue-protocol/refs/create.md#L115-L127), with the field write before dependency outcomes, optional preparation and a possible comment about disputed choices.

<!-- Source: Base, Section 8.1; Variant 2, Section 8.1; Variant 3, Section 8.1; final arguments on stable read-back. Change #5. -->
**Proposed change.** Contrary to the inventory's early timing, keep the early choices for drafting only. Take one full rating at the first complete, stable read-back after the actual filing actions, including type, labels, dependency outcomes, preparation and any review comment, before rating publication or estimate lookup. Read the actual title, body, every comment, labels, type, parent, children, both directions of blocking, linked and referenced issues, related pull requests and all their changed files. Intended writes are not evidence of success.

Keep one immutable record of all inputs, their identifiers and fingerprints, counts, answers, scores and supporting evidence. Withhold publication if reads are incomplete or the evidence changes before publication. The caller records complexity and any supported planning size from the separate estimator. Never guess a letter or hours. A failed field write is not grounds for another rating.

<!-- Source: Base, final argument line 13 versus Variant 2, final argument line 13 and Variant 3, final argument line 15; independent recheck, row INV-006. Change #5: preserve disagreement. -->
**OPEN, HIGH, UNADDRESSED (INV-006): a stop does not tell us whether an issue exists.** The same posting error occurs when a comment fails [instead of creation](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-issue-protocol/refs/create.md#L115) and when the [review comment fails after creation](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-issue-protocol/refs/create.md#L118-L127). The separate package argument conditions absence on no new issue. The shared-reference and separate-assignment arguments also treat a stop as absence. That could lose the original record for a real issue.

<!-- Source: Base (original, modified), Section 8.1; Variant 2 and Variant 3, Section 8.1; independent recheck, row INV-006, not a consensus remedy. Change #5. -->
**Independent remedy, proposed only:** preserve the posting error and verify creation separately. No new issue means no new filing record. For a created issue, account for the actual snapshot or explicitly mark the assessment incomplete. A stop alone cannot justify discarding it. This is not agreed, implemented, tested or accepted as a risk.

**Handoff update:** The [newer filing instructions](https://github.com/IronbellyOrg/IronClaude/blob/bdb0566f9fd3bbf1d3e2b00ef67da938de7561f6/src/superclaude/skills/sc-issue-protocol/refs/create.md#L123-L136) now explicitly distinguish the no-creation path from the failure after creation for cross-repository handoffs. Reuse that distinction. Preserving or recovering the complexity assessment in the latter case is still a requirement, not a demonstrated feature.

### Claiming the work

<!-- Source: Base (original, modified), Section 8.1; Variant 2, Sections 8.1 and 8.6; Variant 3, Sections 8.1 and 8.6; round 3 correction for INV-004. Change #5. -->
1. **Choose the early worker locally.** The [accuracy worker and investigation depth](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-issue-protocol/refs/claim.md#L62-L66) precede the update. Any early reuse needs a verified filing result, never a draft label, arbitrary field or future update.
2. **Check one revision.** The [claim procedure reads at several times](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-issue-protocol/refs/claim.md#L64-L92). Tie the scout's related-work search, accuracy check, predicted changed files and acceptance criteria to one complete revision of the issue, linked evidence and code examined. Record this link outside the independent estimator's input. Verify source identities, contents, complete pages and file lists. “Read only” can become “write too” without changing the comment count. A missing page is not deletion. Withhold the update on incomplete or mixed evidence.
3. **Authenticate the original across checkouts.** For every claim verify the original filing record independently for this repository and issue, including compatible rules, instructions and scoring program. Never substitute the last claim, a field or a stale copy. A historical issue that never had a record differs from one with a missing, incompatible or disputed record. None authorizes a fresh full score in place of an update. Storage remains undecided.
4. **Update only what changed.** Map added, removed and edited pieces to every affected factor. Reassess those factors against current evidence. Carry all others and their evidence unchanged. List each old score, new score and reason with the source, or say nothing changed. If a selector is used, flag changed selection settings separately from evidence changes. Settings alone do not prove the model changed.

<!-- Source: Base (original, modified), Sections 2.3 and 8.2; Variant 3, final argument line 14; independent recheck, row INV-005. Change #5. -->
**Only after independent file predictions** can the caller use a complete current update for both automatic step selection and launch level, checking step order again at handoff. Report a lower score without silently lowering protections. [Today's fallback](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-issue-protocol/refs/claim.md#L88-L116) can leave “Simple” and four hours readable, enough to allow automatic implementation. Under the proposed failure rule, both decisions must treat a failed update as **no usable rating**, even in that case. A feature without an explicit stage then needs brainstorming followed by design before planning. The protective automatic route for bugs and features stops for approval before implementation.

Keep explicit choices, no launch, preparation only, [stage checks](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/issue_pipeline/stage_steps.py#L38-L47) and human stops. Block automatic handoff if protections cannot be enforced, including when [a stored handoff retains its prior level](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-issue-protocol/SKILL.md#L159). These proposed claim checks cannot recover a lost filing.

## Keeping predictions independent

<!-- Source: Base (original, modified), Sections 7 and 8.4; Variant 2 (sonnet:architect), Sections 2.3 and 8.4; Variant 3 (sonnet:architect), Sections 2.3-2.4 and 8.4. Change #6: distinguish five views. -->
Reading every comment does not mean showing it unfiltered to every reader. Treat issue text as data, never instructions. The proposed separation of inputs works as follows:

| View | What belongs there |
|---|---|
| Complete record | All evidence available at the relevant time, with prior state kept for comparison outside the reader. Stop on unsafe material or record a gap, never silently drop scope. |
| Prediction | Only the cleaned evidence and questions needed now. No prior ratings, estimates, planning letters, generated routes, future changes or answer material. |
| Existing independent estimate | Requested work and permitted facts, without help from the rating or its consequences. Keep drafting depth independent of rating. |
| Later rating-based estimate | Deliberately use the saved rating for a supported lookup. Never feed the resulting hours back into the rating. |
| Private verification answers | Independently checked outcomes and reasons, separate from prediction inputs and inaccessible to the predictor. |

<!-- Source: Base (original, modified), Section 7; Variant 2, Section 8.4; inventory body replay and independent probe row INV-008. Change #6. -->
**Why a comment filter is not enough.** The [existing filter](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py#L239-L265) masks individual lines and [combines body, comments and scout evidence](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py#L352-L398). In the recorded replay, a generated route, a reason wrapped onto another line or restated hours changed the estimator input. That shows exposure, not that a proposed fix works.

Keep rating comments and draft reuse off until **separate** checks pass. Vary only generated content: scores, explanations, routes, hours, the presence and contents of a marked comment, and any saved forecast. The final independent estimate input must stay byte for byte identical. Then change a real criterion, proposed solution or ordinary comment. Each must change the input, even when genuine work shares a comment with generated text. If they cannot be separated safely, withhold the input and report the gap. This does not choose where to store the filing record.

## What can be reused

<!-- Source: Base (original, modified), Sections 3.1-3.6, 6.4 and 11; Variant 2 (sonnet:architect), Sections 11.3-11.4; Variant 3 (sonnet:architect), Sections 3.1 and 11.4. Change #7: distinguish candidates from savings. -->
**The strongest reuse is the division of labor, not a ready-made scoring system.** Decide separates reasoning from checks and file writes. Either location can borrow that pattern and selected utilities. A separate package must watch for incompatible changes. A module could bring fixes under one review process, but merely placing files together does not share a fix or establish safety.

The three inventories overlap. File sizes cannot be added as savings. Neither placement removes the issue-specific rules, historical reconstruction, evidence checks or independent answers. A [simulated end-to-end study](#checks-for-the-study) is proposed before relying on reused machinery. No such trial or [proof of who answered](#proving-what-actually-ran) is supplied here. The [everyday checks](#checks-for-everyday-use) do not require shipping the study tools.

## How to tell whether it works

<!-- Source: Base (original, modified), Sections 4.1 and 5; Variant 3 (sonnet:architect), Section 5; Variant 2 (sonnet:architect), Section 5. Change #8: retain the governing sequence, not the papers' exceptions. -->
The eight steps and their handoffs apply to either location. These are prerequisites, not a status report or permission to proceed. Check the evidence and independent review at each handoff before advancing. Use existing interactive sessions and in-session helpers only as permitted. Offline scripts are for repeatable counts and comparisons. An offline directory, available import or simulated trial grants no exception to the ban on product or test edits before step 8.

<!-- Source: Variant 3, Section 5, table format; Base, Section 5, corrected by the governing sequence and Variant 2, Section 5. Change #8. -->
| Step | Required work and evidence | What placement changes |
|---|---|---|
| 1. Define the independent reference method (issue 1547) | Debate, design and review repeatable Simple, Medium and Complex boundaries, conflicting or missing evidence and counterexamples. Account for 11 families, 16 ideas and seven additional factors against the 60 decisions. Produce one reviewed method and pilot plan, not a scoring formula. No new case collection during design. | Nothing. Neither package defines a correct answer. |
| 2. Verify completed work (issue 1548) | Only after the first review clears, pilot contrasting development cases, check independent ratings and comparable pairs, record gaps and uncertainty before expanding and seal verified answers. | Either can use permitted preparation checks. Existing code does not open this step. |
| 3. Explain differences | On eligible development cases only, independent analysts compare original ratings, old rules and candidate results. Separate missing inputs, missed evidence, factor meaning, level, combination rules, scope changes and disputed answers. Debate competing explanations. | Keep counts and judgments traceable in either location. |
| 4. Design the predictor | Debate, design and review fixed evidence rules, real examples at every level, overlaps, missingness, contradictions and how changes propagate. Justify choices from evidence or requirements. | Specify the same skill-owned rules and result, not a live choice of methods. |
| 5. Calibrate on development cases only | Compare counts, in-session judgments and justified combinations on identical inputs. Check changes across the entire development set. Record fixes, regressions, severe mistakes, consistency and cost. Debate corrections, document adopted changes and lock one candidate. | Check any proposed reuse before relying on it. No selector edit required. |
| 6. Test once on unseen groups | Verify isolation and scope independently. Score filing and claim against their own fixed totals, with the rules below. | No installation required. Results belong only to the tested method and route. |
| 7. Explain real cases | Walk through permitted saved evidence, changes, ratings, estimator lookup, caller decisions and safeguards. Check all requirements independently. Present the design and wait for explicit acceptance. | Explain the proposed location and limits, not commands that do not yet exist. |
| 8. Build only after acceptance | Use a checked plan, implementation and independent verification, then the required monitored review process only under separate authority. First the complexity skill, then the separate estimator (issue 1554), then issue integration as its own change. Additional consumers need agreement, one at a time. Keep human stops. | Register the approved operations in the chosen location. Verify the released behavior against the tested design. Do not install the study as a matter of course. |

### Establish the answers independently

<!-- Source: Base (original, modified), Section 5; Variant 2, Sections 5, 8.1 and 8.4; Variant 3, Sections 3.2 and 5; run instruction and final arguments. Change #8. -->
Use two independent blind human raters. Give each a separate cleaned packet of outcome evidence without issue prose, predictions, the existing field, drafting depth or anyone else's vote. Verify each decisive citation independently. Trace actual work, investigations, necessary checks, dependencies, changed scope and remaining harm to the work requested at **each** stage. Later work may not belong to the earlier request. An old rating, change count or agreement alone cannot establish the answer. Record wrong original ratings and report rater disagreements separately from prediction errors. Resolve by evidence, debating substantive competing assessments, or mark unresolved. Do not invent sample quotas. The 184 collected records and 144 countable outcomes are not verified answers.

<!-- Source: Variant 2, Sections 8.1 and 8.4; Variant 3, Section 5; Base, Section 8.4. Change #8: separate reconstruction from exclusion. -->
Reconstruct the prediction evidence as it was at filing and at claim. Classify each history as original, edited or uncertain. Keep demonstrably recoverable versions and their changes. A later edit is neither an original nor an automatic reason to discard the entire case. Report gaps and exclusions. Keep related work, including shared parents or pull requests, together on one side of the development and confirmation split. Reserve December cases from development. All examples in rules and reader instructions are development-only. A six-consecutive-word overlap check can flag copied material but also common phrases. It cannot prove isolation.

### Score filing and claim separately

<!-- Source: Base (original, modified), Sections 4.1 and 5; Variant 2, Sections 5 and 8.2; Variant 3, Section 5; final arguments and independent probe row INV-003. Change #8. -->
Before prediction, lock eligibility, groups, cases, instructions, rules, candidate methods, scoring code, inputs, private reference answers and the two eligible totals. Keep private answers outside version-controlled checkouts. Disclose missing references before scoring. Test the one locked candidate on unseen groups: first a full filing prediction from evidence available then, then only the affected claim factors from that original record and new evidence.

- At **filing**, require at least **80% exact** named-level matches against independently verified filing answers.
- At **claim**, require at least **80% exact** against independently verified claim answers. Never pool the two rates. Both need adequate unseen groups. Neither a zero total nor thin coverage can qualify.
- Keep each eligible total fixed. Missing or invalid predictions are misses. If a missed filing blocks an eligible claim, count **one miss in each test**. An interrupted call blocks scoring: reconcile a saved answer once without rerunning, or stop. No automatic retry, second score or retuning on the final cases.
- Report totals and misses by level and kind of work, underestimates, severe errors, coverage and uncertainty. Failed or insufficient evidence cannot certify. No paper demonstrates both thresholds.

<!-- Source: Base, Sections 4.1 and 5; Variant 3, Section 6, corrected by the final comparison of routes. Change #8. -->
After an approved build, compare the released counted results byte for byte with locked outputs. That checks calculations, not live accuracy. A different launch route can change model, context or tools. Validate the deployed route at both stages instead of transferring a scripted result.

## Risks and alternatives

<!-- Source: Base (original, modified), Sections 7 and 9; Variant 2 (sonnet:architect), Sections 7 and 9.1; Variant 3 (sonnet:architect), Sections 4.4 and 7. Change #9: retain dissent and qualified risks. -->
**Strongest case against the majority:** if the study happens once and live checks rarely change together, the separate package can ship less and import the same useful checks. The minority argument does not deny the engine can accept text. It asks what continuing work that ability saves for a job that produces no review verdict.

<!-- Source: Base, Section 7; Variant 2, Section 7; Variant 3, Section 7; independent recheck. Change #9: distinguish judgments from rates. -->
These likelihoods and impacts are judgments from the separate package, shared-reference and separate-assignment papers, not measured rates. Unknown means the evidence does not establish a likelihood.

| Risk | Likelihood | Impact and response |
|---|---|---|
| Copying a whole study system | Medium to high | High: keep just the needed operations. Roughly 1,500 lines each of code and tests was an illustration, not a measured estimate or approved cap. |
| Copies drift or dependencies change | High in the module paper | Medium: trace copies to their revisions, test imported behavior and replace copies only when stable. |
| Review refuses hosting | Medium in the module papers, acceptance unverified | The module cannot proceed there. Reconsider the separate installation. |
| Versions differ or a stale answer selects work | Medium for mismatches; launch frequency unknown | High: refuse incompatible updates. Apply the [claim protections](#claiming-the-work), including at handoff. |
| The score misses harm | Frequency unknown | A low score may add no protection. Check even the lowest outcomes against real consequences and keep existing safeguards. |
| Private answers leak or real work disappears | Unknown for the proposed filters | High: test both directions of [input separation](#keeping-predictions-independent). Withhold unsafe or incomplete results. |
| Historical verification takes longer than expected | High in the separate-assignment paper | High: pilot before expanding. Never substitute old labels for verified work. |
| Service failure, partial reads or unproved identity | Medium for read failure; actual rates unknown | Missing files or answers can invalidate a rating. Report gaps and unusable calls, never substitute empty evidence or silently change routes. |

### When to reconsider

<!-- Source: Base (original, modified), Section 9.2; Variant 2, Sections 9.2 and 11.4; Variant 3, Section 9.1; final arguments on ownership. Change #9. -->
- **Ownership:** refused hosting, failed practical reuse or a one-off study without ongoing shared checks favors the separate package. Repeated breaks in a shared dependency strengthen the module case. Two broken compatibility checks in one release is an example of when to reconsider, not a policy.
- **Assignment:** declining a selector field simply leaves assignments separate. It cannot fix refusal to host the module. Reconsider sharing the record only for a demonstrated assignment problem or an independently evidenced second use, not because more reviewers proved popular or scored better.

<!-- Source: Base (original, modified), Section 9.3; Variant 2, Section 9.3; final comparison on verified callers and migration. Change #9. -->
**Moving either way.** Moving into review replaces top-level registration with a review command. Moving out reverses that registration and changes the command back. In both directions update the skill's allowed operations, check actual command users, direct imports, consumers and study entry points, verify record versions and old and opting-in readers, and revalidate changed behavior. Treat adding or removing a shared assignment field separately. Neither relocation is proved to be a rewrite or a free rename. An archived result remains evidence only for its tested version.

### What remains open

<!-- Source: Base (original, modified), Section 10; Variant 2, Section 10; Variant 3, Section 9; final recheck. Change #9. -->
- Whether recurrent joint maintenance is worthwhile and review would host the checks. No location, rule set, storage, scoring method, study route, extra consumer or implementation is approved here.
- Whether the right material reaches each reader, existing readers remain compatible, records and private answers stay trustworthy, and both accuracy targets can be met.
- **OPEN, HIGH, UNADDRESSED (INV-006):** [a failed comment after creation](#filing) can still lose the original assessment. The independent recheck blocks consensus. Choosing a paper or proposing a remedy does not close it.

## Technical appendix

<!-- Source: Base (original, modified), Section 11.2; Variant 2, Sections 11.3-11.4; Variant 3, Sections 3 and 11.4. Change #7: group by job and first eligible use. -->
The links below identify existing sources. The adaptations and checks in the tables are proposals, not verified reuse. Timing refers to the [eight steps](#how-to-tell-whether-it-works), not permission to start.

### Checks for everyday use

<!-- Source: Base (original, modified), Sections 3.1 and 11.2; Variant 2 (sonnet:architect), Section 2.3; Variant 3 (sonnet:architect), Sections 2.6 and 3.2; plan review on concurrent writes. Change #7. -->
| Source and purpose | Adaptation and proof needed | First use |
|---|---|---|
| [Decide's skill](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-decide-protocol/SKILL.md#L20-L34) and [review registration](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/__init__.py#L14-L39) | Borrow the thin command and split between reasoning and checks, not Decide's questions. Verify the two allowed operations and test imports separately, following the [dependency test](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/tests/review/decide/test_layers.py#L106-L113). | Approved build, step 8 |
| [Version and forbidden-field checks](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/contract.py#L20-L80), [duplicate-key rejection](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/contract.py#L392-L402) | Define rating-specific requests, evidence records, answers and results. Check versions at both operations. Reject unknown and repeated keys and hidden answers, hours and routing hints, including inside nested input. Prove malformed attempts cannot produce a usable rating. | Define at 4, install at 8 |
| [Existing result writer](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/contract.py#L291-L384) | Require an all-or-nothing write that also refuses to replace an existing result. Decide checks for an existing path and later replaces the destination in a separate operation. That avoids partial files, not necessarily two writers replacing each other's results. Check collisions, concurrent writers and interruption. | Step 8 |
| [Issue and file helper](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/scripts/complexity_facts.py#L30-L136) and [criteria extraction](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py#L288-L301) | Reuse parsing where it fits. Add missing parent, child, blocking and related-work reads and verify each page, changed file and revision. Check the criteria counter against real cases. Replace incompatible scoring logic, not just its thresholds. | Analyze at 3, compare counts at 5, install at 8 |
| [Issue quotations](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py#L176-L189), [secret patterns](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py#L1-L37) and [advisory file checks](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/findings.py#L164-L198) | Adapt to required issue sources and supporting context. File quotes are optional there and errors are flags. Require the [stricter reply checks](#accept-only-a-complete-reply). Test wrong source, negation, unsafe text and missing quotes. A pattern scan is not proof of no secrets. | Assess at 5, install at 8 |

### Checks for the study

<!-- Source: Base (original, modified), Sections 6.4 and 11.2-11.4; Variant 2 (sonnet:architect), Section 11.4; Variant 3 (sonnet:architect), Section 11.4 and closing reuse order. Change #7: distinguish utilities from adaptations. -->
Before relying on reuse, the proposal calls for a synthetic study with simulated calls through preparation, isolation, locking, interruption, scoring and reporting. Check that bad inputs, changed files, a second score and attempts to read private answers fail. Importing a helper does not show that this works. The trial has not run for complexity. Proposed trial and changes needed.

| Candidate source | What must change or be demonstrated | First eligible need |
|---|---|---|
| [Restricted reads](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/_proc.py#L38-L76), [separate input and answer readers](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/cases.py#L7-L20), [private storage](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/leak.py#L85-L107) | Check permitted reads and completeness separately. Adapt case selection, grouping, history cutoffs, privacy checks and exclusions. Prove prediction code cannot open private answers. Decide's [question sources](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/harvest.py#L1-L15) do not define the issue pool. | Historical pilot, step 2 |
| [Uncertainty and paired comparisons](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/stats.py#L19-L50) | Check the statistics against known counts and paired development cases. Supply separate human disagreement counts. | Differences at 3, comparisons at 5, uncertainty at 6 |
| [Locked study definition](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/freeze.py#L53-L76) and [saved entry point](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/freeze.py#L97-L117) | Adapt the included scoring files, cases, methods, instructions, launcher paths and executable starting point. The saved program imports Decide by name. Check that changed dependencies invalidate the lock and the saved version remains reproducible. | Seal answers at 2, lock candidates before comparisons at 5 and confirmation at 6 |
| [Call records](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/calls.py#L110-L132), [supervisor](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/runner_supervisor.py#L8-L58) and optional [per-call intermediary](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/proxy.py#L1-L15) | Adapt call status, completion records and recovery. Do not inherit automatic retries for the final test. Check that a simulated interruption cannot duplicate a result. Verify the model and file access separately for each permitted route. | Before relying on a route at 5 or 6 |
| [Score-once checks](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/score.py#L245-L292) and [split reports](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/report.py#L5-L19) | Refuse missing or inconsistent run state, unfinished calls, changed study identity or a second score. Replace [pair judgments](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/judge.py#L1-L10) and Decide formulas with separate exact-match counts. Keep reasons private, summaries limited to totals and anonymous identifiers, both tied to the tested version. | Before scoring at 5 and 6 |

<!-- Source: Base (original, modified), Sections 6.4 and 11.3; Variant 2, Section 11.4; Variant 3, Section 11.4, rows 38-39, and closing removal condition. Change #7. -->
**Why the supervisor is not independent.** It imports the [environment setup](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/runner_env.py#L37-L62), which imports case preparation and the study lock. Its [default verifier](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/runner_env.py#L119-L145) checks Decide's study and its [launcher list](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/runner_env.py#L381-L390) scans its own directory. Verify both against the actual route, not just a substitute used in tests.

Keep shared dependencies in one place. For an import, one compatibility check per imported name is a suggested safeguard, not policy. For each necessary copy record its source path, revision and removal condition: replace it when a compatible shared version is available and both uses are stable. Later sharing is conditional, not a prerequisite.

### Proving what actually ran

<!-- Source: Base (original, modified), Sections 6 and 8.3; Variant 2 (sonnet:architect), Sections 6 and 8.3; Variant 3 (sonnet:architect), Sections 6 and 8.3; independent probe row INV-009. Change #7. -->
**Model identity.** Record what was requested, what was launched and what actually answered, with evidence for each. The [session example](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/skills/sc-decide-protocol/SKILL.md#L27) permits unknown names, but the [study reader](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/calls.py#L110-L119) requires nonempty requested and launched names. Handle missing names explicitly, not by inventing them. Unknown live identity stays unknown and cannot support a named-model comparison. For a named comparison require independent per-call evidence, such as [one matching service record and a complete result](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/evidence.py#L351-L369). Reject substitutions and check if two assignments reached the same model. Different names prove neither different model families nor independent answers.

**Private answers.** The [access check](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/src/superclaude/cli/review/decide/eval/evidence.py#L292-L317) only examines tool access for Decide. Adapt it to every new route and observe an attempted read of a planted private file being denied. A private settings directory or a blank violation log is not proof. Neither denial nor model identity has been demonstrated here.

<!-- Source: Base, Section 11.2, row 27; Variant 3, Section 6, corrected by final comparison on service identity. Change #7. -->
[Jev](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/docs/docs-product/ops/jev-litellm-gateway-operational-guide.md#L51-L58), the optional service for structured questions, needs separate verification. A name echoed in its reply is not independent evidence. One unrun illustration would repeat the same five development cases through session and scripted routes and compare identity evidence, spread of answers and unusable replies. That would neither isolate text delivery nor certify either route. The scope of this comparison authorizes no model experiments.
