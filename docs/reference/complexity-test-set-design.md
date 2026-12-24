
# Complexity test set and scorer comparison: protocol

Status: design only, not approved. Nothing here is rated, collected or run.
Date: 2026-12-22.
Version: the version of this protocol is the commit of this file. The owner's approval, when given, is a dated statement outside this file that names the approved commit ([section 2](#decisions-versions)).

**Contents.** Read the part that matches your task. Cross-references are anchor links, never line numbers.

| # | Section | Main reader |
|---|---|---|
| 1 | [Purpose, status and how to read this document](#purpose-status) | Everyone; the approver can stop after section 2 |
| 2 | [Decisions the approver confirms, and revision control](#decisions-versions) | Approver |
| 3 | [Pool, eligibility and point-specific scope](#pool-scope) | Builder of issue 1548 |
| 4 | [Evidence packets, trust and reader isolation](#evidence-isolation) | Builder |
| 5 | [Difficulty questions, levels and answer validity](#difficulty-reference) | Builder; reference readers |
| 6 | [Reader delivery and complete attempts](#delivery-attempts) | Builder; route lead |
| 7 | [Roles and how a reference becomes verified](#reference-verification) | Builder; approver |
| 8 | [Pilot before scale, and the boundary test](#pilot-boundaries) | Builder |
| 9 | [Controlled development comparisons](#development-comparisons) | Runners of issues 991, 993, 994 and 995 |
| 10 | [Resource measures, selection and the lock](#measurement-selection) | Runner of issue 995; approver |
| 11 | [One untouched final confirmation](#final-confirmation) | Custodian, grader and auditor of the confirmation |
| 12 | [Reuse decisions and limits](#reuse-limits) | Builders and runners |
| 13 | [Failures and how each is detected](#failures-detection) | Everyone |
| 14 | [Numbers register, blockers and freeze dependencies](#numbers-blockers) | Reviewer; approver |
| 15 | [Decision log and what this design did not check](#decision-log) | Reviewer |
| 16 | [Acceptance coverage and review checks](#acceptance-coverage) | Reviewer |

## Part A. Decide whether to approve

Sections in this part: [1. Purpose, status and how to read this document](#purpose-status); [2. Decisions the approver confirms, and revision control](#decisions-versions).

<a id="purpose-status"></a>

### 1. Purpose, status and how to read this document (New)

Why this section exists: an earlier draft, now replaced, required human raters, a dollar ceiling and a gateway panel, and the public scoring comment on issue 1545 still says "two blind human raters"; together they show that a copied sentence could revive a banned rule and that two public sources disagree about who rates.

**In plain words.**

Background: issue 1547 delivers this one public design, and issue 1548 builds from it. A reviewed method, which is not public, already says how to judge finished work: four questions, a level rule, evidence packets, outcomes, a pilot and a final report. The scope of issue 1547, as rewritten on 22 December 2026, keeps that method but changes who checks: two fresh, isolated AI first readings delegated under human oversight, a separate source verifier and citation verifier, a separate blind AI audit, and a person only for a case of genuine ambiguity. It removes every spending cap, and it adds a comparison of scoring methods on development cases, one locked candidate, and one final confirmation that needs at least 80% exact matches separately at filing and at claim.

What each answer does: the owner's written approval of this protocol, given outside this file, lets issue 1548 start; nothing else does. Approving it also accepts that the only version of that model line compared from the review tiers is `muse-ember-1.1`, and that the 30 preliminary cases stay development only. Each Proposal in [section 2](#decisions-versions) can be confirmed, replaced or left open; an open Proposal stops the stage that needs it.

Risks: the table below. The largest are a mistake shared by AI readers of one model family, an answer leaking to a reader or a predictor, and too few usable cases to certify.

[Design] Risks are rated from evidence, never from invented probabilities. Likelihood: **Observed** (seen in this repository's public records or code); **Observed, not reproducible** (seen during this design, with no saved public record; treated as Unverified); **Possible** (a mechanism exists but has not been seen); **Unknown** (no evidence either way; a blocker stops the stage). Impact: **High** (could produce a false certification or a public leak); **Medium** (voids a stage or forces fresh work groups); **Low** (delay or report wording only). (P1.1)

| # | Risk | Evidence (public-safe) | Likelihood | Impact | Controls |
|---|---|---|---|---|---|
| 1 | Two AI readers share one mistake | Two scorers agreed on 11 of 12 holdout bands but matched the provisional labels on only 7 and 6 of 12 (`docs/reference/complexity-rescore-evidence.md`) | Observed | High | Citation check on shared citations, blind audit, one-direction pattern, per-figure family disclosure ([section 7](#reference-verification), [section 11](#final-confirmation)) |
| 2 | An answer leaks through a helper agent's start-up context | Helper agents started in this repository load a git status snapshot whose newest commit subjects name merged issues | Observed, not reproducible | High | Recorded start-up context rule ([section 4](#evidence-isolation)); December release rule ([section 3](#pool-scope)); blocker B19 |
| 3 | Original filing text cannot be proven | A read-only sample of this repository's issue histories found 8 of 10 trusted originals against a bar of 10 of 10 | Observed, not reproducible | Medium | Filing-text source classes and the final original-text Proposal ([section 3](#pool-scope)) |
| 4 | Claim-point time cannot be proven | Re-claims edit the claim comment in place (Unverified) | Possible | Medium | Claim point `unproven`; the case stays in N and cannot earn a hit ([section 3](#pool-scope)) |
| 5 | A hidden retry changes what was scored | The Decide supervisor relaunches failed calls after 60 s and 300 s (repository code) | Observed | High | Retries rule and supervisor exclusion ([section 6](#delivery-attempts)) |
| 6 | A substituted model is credited | One tier alias maps to several models in the tier file (repository code); a helper requested as one model was seen served by another during earlier internal review runs (not reproducible) | Observed | High | Locked served identity ([section 10](#measurement-selection)); per-call check ([section 11](#final-confirmation)); blocker B20 |
| 7 | Linked cases in one work group raise the false-pass chance | None measured; the effect is shown only as an illustration ([section 14](#numbers-blockers)) | Unknown | High | Dependence check ([section 11](#final-confirmation)); blocker B17 |
| 8 | A human-only rule or a spending gate returns | An earlier draft, now replaced, carried human raters, a dollar ceiling and a gateway panel | Observed | Medium | Banned-pattern scan ([section 16](#acceptance-coverage)) |
| 9 | An invented threshold | The earlier draft's final-set size had no derivation | Observed | Medium | Numbers-register scan ([section 14](#numbers-blockers), [section 16](#acceptance-coverage)) |
| 10 | Private material reaches the public file | This file restates a reviewed method that is not public | Possible | High | Disclosure scan ([section 16](#acceptance-coverage)) |
| 11 | Too few usable cases to certify | Claim-point references may be largely unproven, and extending the set needs a reserve | Possible | Medium (fails closed: insufficient, never a false pass) | Allocation and reserve rules ([section 3](#pool-scope)); size checks ([section 11](#final-confirmation)) |
| 12 | The selection margin is not the noise of the compared scores (accepted risk) | By construction: the margin is computed from single repeats of one method, while selection compares averaged scores of two methods | Possible | Low (it can make a candidate easier or harder to select; it cannot create a pass, because the final confirmation is a separate test) | Required disclosure ([section 10](#measurement-selection)) |

No row uses a private count. Each number in the table has a row in the [numbers register](#numbers-blockers).

**Status and scope.**

- [Rule] This document is design only. It collects no case, runs no scorer, selects no winner, and changes no product code, test, estimator or consumer. (P1.2)
- [Rule] The issue text of issue 1547 governs. The public scoring comment on issue 1545 that says "two blind human raters" is superseded. (P1.3)
- [Rule] This protocol feeds issue 1548, which builds the verified reference set, and the later comparison issues 991, 993, 994 and 995. (P1.4)
- [Rule] An earlier unmerged draft of this file is superseded whole and was rewritten, not patched. Its pool counts, gateway panel, model prices, cost caps, dollar ceiling, pass bars and answer key no longer apply. (P1.5)
- [Design] The reviewed method and its later exception review are not public. Their substance is restated tightly in this file under stable section names, and nothing points to them as files. (P1.6)
- [Design] This file never holds the approval. Its status line says only "design only, not approved"; the approval statement, when given, lives in the public thread of issue 1547 ([section 2](#decisions-versions)). (P1.7)

**How to read this document.**

| Label | Meaning in this document |
|---|---|
| Rule | Binding: from issue 1547's acceptance criteria (including the requirement that at least 80% of predictions match exactly at each point, criterion 6) or from the scope of issue 1547 as rewritten on 22 December 2026 |
| Design | This document's own choice, with its reason; open to review |
| Proposal | A setting the owner confirms or replaces in writing before it is used; never approved by this document |
| Unverified | A fact or capability not shown to exist; it blocks what depends on it and names who checks it |
| Computed | Arithmetic or enumeration anyone can redo offline from the stated inputs; no model call |

- [Rule] Every binding statement carries exactly one of the five labels, in brackets at its start; a qualifier follows the label in words. A reader can list every Proposal and every Unverified item by searching for the word. (P1.8)
- [Design] Each section heading carries one delta tag: **Carried** (restated from the reviewed method with its substance unchanged), **Replaced** (the 22 December scope supersedes it) or **New** (absent from the reviewed method). Each binding statement ends with its id `P<s>.<k>`, statement k of section s. Decision-log ids (DL-nn) are defined in [section 15](#decision-log) and blocker ids (Bnn) in [section 14](#numbers-blockers). (P1.9)
- [Design] Section anchors never change. A retired anchor keeps a one-line redirect note that points to its successor. (P1.10)
- [Rule] Public safety: no names of people; no absolute paths; no private repository, private specification or private working-file reference; no worker or terminal ids; no hidden answers; no list or table of the 30 preliminary cases (the count only; the custodian holds them); no raw text of unreleased cases. Repository-relative paths and public issue numbers of this repository are allowed. Enforced by review checks 2, 3 and 5 of [section 16](#acceptance-coverage). (P1.11)
- [Rule] Numbers: every number is defined before first use and has a row in the [numbers register](#numbers-blockers); every unknown has a register or blocker row that names who checks it. No threshold appears without one of the two. Enforced by review checks 6 and 7. (P1.12)
- [Rule] Forbidden content: no sentence permits or implies a compulsory human sample, a named person checker, a manual rating queue, a human agreement bar, a dollar or token ceiling, a spending approval gate, an automatic retry, a pooled rate, a waiver or a weaker fallback. Enforced by review check 4. (P1.13)
- [Design] Plain English: every code and term is defined in words at first use or in the glossary below. (P1.14)

- [Design] The parts follow the reader's task; the work itself runs in this order: (1) freeze the pool and the eligibility rules; (2) pilot the method on development cases; (3) build the verified reference set at scale; (4) compare scorers on development cases; (5) lock one candidate; (6) run the one final confirmation. (P1.15)

**Glossary.** [Design] Terms are used only in these meanings. Two kinds of code appear before they are explained in full: a code such as `P<s>.<k>` at the end of a statement is that statement's id (statement k of section s), and `B<n>` is the number of a blocker in the blocker table. (P1.16)

| Term | Meaning |
|---|---|
| Point | One of the two rating moments, filing and claim. The issue text calls them stages. |
| Filing | The moment an issue is created and first rated. |
| Claim | The moment work on an issue is claimed and rated again after the claim's own analysis. |
| Custodian | The role (a script or an AI session) that holds the full records, builds packets, seals references and manifests, and opens sealed references through one named step only. |
| Packet | The cleaned evidence a reader receives for one case at one point ([section 4](#evidence-isolation)). |
| Anchor | One of the answer values 0, 1 and 2 to a difficulty question, each with a written meaning ([section 5](#difficulty-reference)). |
| The four questions | Understanding, solution, delivery and proof: how hard the work was to understand, solve, deliver and prove correct. |
| Part | A unit of delivered work that needed its own decision; everything made by one rule is one part. |
| Work group | Issues whose delivered work is shared or linked (a shared parent, stacked or shared changes, repeated claims). A work group always stays whole on one side of every split. |
| Scope class | How delivered work compares with the work requested at a point: same, reduced, expanded, substituted, unfinished or unproven. |
| Decisive citation | A cited fact behind any anchor at 2, or behind any anchor whose one-step change would change the level. |
| Decisive dispute | A disagreement that could change the level or the safety result. |
| Reference | The sealed level of a case at a point that predictions are graded against. |
| Verified reference | A reference that met every condition of [section 7](#reference-verification). It is verified AI agreement, never a true or correct level. |
| Assisted ruling | A person's ruling on one case of genuine ambiguity, made after seeing a recommendation. It is never a blind vote; an assisted case is not a verified reference and earns no certifying hit. |
| First reading | A reader's first sealed reply on a case. |
| Audit | The blind auditor's sealed, direct whole-case level, given before it sees any factor answer, formula, recommendation or dispute. |
| Exposed group | A work group whose cases or answers were seen during design or development; it is never in a final set. |
| Served identity | The concrete model id that actually answered a call, shown by evidence independent of the request. A requested alias is not a served identity. |
| Helper agent | An agent session started under human oversight inside the coding tool to fill one role. |
| Start-up context | Everything a helper agent loads before it reads its task ([section 4](#evidence-isolation)). |
| Contaminated reading | A reading whose reply quotes or uses a forbidden input, or whose recorded start-up context matches the case list. |
| Sealed | Hashed and stored by the custodian so that any later change is detected. |
| Withheld prediction | A method's deliberate non-answer for a case. It is a miss. |
| Miss | Any outcome at a point other than an exact hit on a verified reference: a wrong level, an invalid, missing or withheld prediction, or a case without a verified reference. |
| Settled value | A factor answer that a combining rule settles. |
| Usable level | A level that a method gives for a case after all its checks. |
| Eligible | Meets the frozen eligibility rule of that point ([section 3](#pool-scope)). |
| Assigned | Placed in the development set or the final set by the hashed split. Reserve groups are held, not assigned, until a draw moves them into the final set ([section 3](#pool-scope)). |
| Strong control | The single model reading chosen before any comparison as the baseline that every other method must beat at both points. |
| Confirmations record | One append-only, dated record in the public thread of issue 1547 that holds every later confirmation ([section 2](#decisions-versions)). |
| Statistics reviewer duty | A duty filled by an AI session or a script, never by a person; its output is a frozen calculation that a script recomputes. |
| Route lead | The AI session that proves a route's delivery, identity, isolation and start-up context, and that every retry layer is off. |
| Model family | No frozen definition yet (blocker B18). Until one is frozen, every predictor and every reference reader are treated as possibly sharing a family. |
| Jev | The structured decision service, compared as a separate candidate ([section 9](#development-comparisons)). |
| Decide | The repository's controlled review-study harness, whose parts are assessed for reuse ([section 12](#reuse-limits)). |
| Wilson interval | The Wilson score interval, a standard 95% interval for a proportion (z = 1.96). |
| Unresolved reasons | The eight reasons a case stays unresolved ([section 5](#difficulty-reference)). |
| Pilot checks | The ten carried pilot checks, each named in words in [section 8](#pilot-boundaries). |
| Trust tiers 1 to 5 | The five kinds of evidence, from most to least trusted ([section 4](#evidence-isolation)). |

**Denominators.** [Design] Every count in this document uses one of these denominators, each defined once. (P1.17)

| Name | What it counts | Defined in |
|---|---|---|
| Pool | Issues of this repository at a dated read, counts only | [Section 3](#pool-scope) |
| Eligible | Pool issues that meet the frozen eligibility rule of a point | [Section 3](#pool-scope) |
| Assigned | Eligible cases placed in a set by the hashed split | [Section 3](#pool-scope) |
| N | Every assigned eligible case of the final set at one point, including cases whose reference is unresolved or missing | [Section 11](#final-confirmation) |
| V | The cases in N with a verified reference. V counts only references that can earn a hit: an assisted case is in N, not in V, and not in the audit universe | [Section 11](#final-confirmation) |
| X | Exact hits at one point: one prediction per case, matching a verified reference | [Section 11](#final-confirmation) |
| h (required hits) | The ceiling of 0.8 x N, computed as the integer (4N + 4) // 5 | [Section 14](#numbers-blockers) |
| Pilot list | The predicted-resolvable pilot cases, hashed before any reply | [Section 8](#pilot-boundaries) |
| Matched cases | Development cases that every compared method was run on | [Section 9](#development-comparisons) |
| Matched disputes | Decisive disputes present in the matched cases | [Section 9](#development-comparisons) |
| Non-tied cases | Cases in a paired test where the two compared answers differ in correctness | [Section 8](#pilot-boundaries) |

**What changed from the reviewed method.** [Design] One table, keyed by the reviewed method's section names; each section heading of this file also carries its delta tag. (P1.18)

| Reviewed section | Status | What exactly | Public section |
|---|---|---|---|
| A short worked example | Carried | The constructed small fix that is Complex and large mechanical rename that is Simple | [5](#difficulty-reference) |
| What this design covers; labels | Carried | Labels kept; "who uses it next" names issues 1548, 991, 993, 994 and 995 | [1](#purpose-status) |
| The level: four questions, anchors, dependency rule, level rule, what enters the level | Carried | Unchanged in substance | [5](#difficulty-reference) |
| The level rule's treatment of Trivial | Replaced | A predicted Trivial is an invalid answer and a miss; the old Trivial-to-Simple mapping survives only as a separate historical diagnostic | [5](#difficulty-reference), [11](#final-confirmation) |
| The hard pairs, recomputed | Carried | Trimmed: the comparison with the earlier draft's key is described in words, since that draft is replaced | [5](#difficulty-reference) |
| Evidence: packet, forbidden inputs, trust order, missing evidence, five outcomes | Carried | The forbidden list adds prior recommendations, assisted rulings, the preliminary-case table and case-identifying calendar dates; the scan adds a third plant; the eight unresolved reasons are kept, with "contaminated reader" widened to "contaminated or failed reading", because no reading is ever replaced | [4](#evidence-isolation), [5](#difficulty-reference) |
| Two points, two cutoffs, scope note | Carried | The independent checker becomes the scope and source verifier; a disputed scope class goes to the genuine-ambiguity route; the historical cutoff is kept apart from a proposed production read-back | [3](#pool-scope) |
| Roles and independence | Replaced | Person checker removed; blind AI auditor added; every role typed script, AI session or person | [7](#reference-verification) |
| How a reference becomes verified | Replaced | Steps 1 to 3 carried, with a citation defect handled by one scheduled citation query; steps 4 and 5 replaced: the person's decision becomes the assisted genuine-ambiguity route, missing-evidence confirmation moves to the source verifier, assisted cases earn no certifying hit | [7](#reference-verification) |
| Aftermath, completion and eligibility | Carried | The window becomes a Proposal with a sensitivity report; the 30 preliminary cases are exposed; December issues are released all together or not at all; never-claimed needs a full-history proof | [3](#pool-scope) |
| Blind pilot | Replaced | The person's blind rating of every pilot case is removed; the blind cross-check uses the blind auditor over every audited case; the leak check adds a third plant and the denied read | [8](#pilot-boundaries) |
| The single-hard-aspect test | Replaced | The auditor's sealed direct level replaces the person's; the tested direction is fixed as "rule supported" | [8](#pilot-boundaries) |
| The protected final test and the 80% report | Carried | N, V, X and the figures carried; the person audit becomes the blind AI audit, with audit agreement checked before the final read; size checks, a dependence check and the constant-answer rule added | [11](#final-confirmation) |
| Failure handling | Carried | Rows naming the person or a second family replaced; a runnable detection column added | [13](#failures-detection) |
| Reconciling what exists | Carried | The existing-mechanism dispositions become the reuse table | [12](#reuse-limits) |
| Model routes and price per item; approval record | Replaced | Caps, the compulsory panel, the technical restart and named checkers removed; privacy, identity, safety and written protocol approval kept | [6](#delivery-attempts), [2](#decisions-versions) |
| Issue 1547's earlier criteria | Replaced | The six current criteria | [16](#acceptance-coverage) |
| The review remainder | Not carried | Process history; its corrections already live in the restated text | none |
| Blockers and owner decisions | Replaced | Person, dollar-ceiling and cost-cap rows removed; blockers rewritten | [14](#numbers-blockers) |
| Exception review: two kinds of evidence | Carried | Assisted evidence kept apart; preliminary cases development only | [3](#pool-scope), [7](#reference-verification) |
| Exception review: readers and evidence checker; planted prior level; served identity | Carried | As restated | [4](#evidence-isolation), [7](#reference-verification) |
| Exception review: when a person is asked | Carried | Two conditions; one case in chat; no names | [7](#reference-verification) |
| Exception review: effect on human checks; unaided sample; smallest path; owner decisions on sample and cost cap | Replaced | No unaided sample; no cost cap; the blind auditor fills the blind cross-check, the boundary test and the final audit | [7](#reference-verification), [8](#pilot-boundaries), [11](#final-confirmation) |
| Exception review: both level boundaries; claim history | Carried | Lower-contrast report; claim point `unproven` without independent time evidence | [3](#pool-scope), [8](#pilot-boundaries) |
| (none) | New | Approval statement outside this file, confirmations record, revision-impact table, decisions table, delivery section, five-method comparison, combining rules, replay, routes and token accounting, Jev, selection and lock, issue-interface table, freeze-dependency table, reuse table, failure detection column, numbers register, final-set size table, decision log | [2](#decisions-versions), [6](#delivery-attempts), [9](#development-comparisons), [10](#measurement-selection), [12](#reuse-limits), [13](#failures-detection), [14](#numbers-blockers), [15](#decision-log) |

<a id="decisions-versions"></a>

### 2. Decisions the approver confirms, and revision control (Replaced)

Why this section exists: the earlier draft fixed a final-set size that had no derivation and that nobody had confirmed, which shows that a setting can pass as a decision unless every Proposal, its derivation and its confirmation are visible in one place.

**Written approval.**

- [Rule] Written approval of this protocol by the owner is required before issue 1548 starts. A document review, a merged pull request, a passing review panel, a passed check or a review comment is not that approval. (P2.1)
- [Design] The approval is a dated written statement in the public thread of issue 1547, outside this file. It names the approved commit of this file and carries the per-Proposal table: each Proposal of this section confirmed, replaced with its new value, or left open. The issue 1548 manifest records the approved commit. This file never holds the statement, because writing it into the file would change the version it approves. (P2.2)
- [Rule] Review of this document, written protocol approval, permission for a particular route, and later build approval are four separate things; none implies another. (P2.3)
- [Rule] Protocol approval creates no permission for product integration, unsafe disclosure, lowering a safeguard, bypassing existing authorization, or any spending cap or gate. (P2.4)

**Confirmations record.**

- [Rule] Every setting that is confirmed or replaced after the written approval is recorded as a new dated entry in one append-only confirmations record, kept in the same public issue thread as the approval statement. The settings that wait for such an entry are the pilot agreement floor, the audit agreement criterion, the margin and withholding values, the final-set minimum and any later replacement of a planning assumption, the dependence estimation method, the December release decision, the model-family definition, the Jev precision bar, the specialist and challenge triggers (including any owner replacement of the costly-test trigger) and the tie rule. Any other setting that this document says is recorded in the confirmations record is such an entry too, and its stage-start check is the same. Each entry names the approved commit, the setting, the confirmed or replacing value, the role that confirmed it (the owner for a Proposal, the statistics reviewer duty for a calculation), the stage it unlocks, and the hash of the evidence it was confirmed on. The manifest of the stage it unlocks stores the hash of the entry text, so a later edit of the entry is detected. A setting with no entry is open, and an open setting stops the stage that needs it. Confirming or replacing a Proposal at its scheduled point is an entry, not a new document version; changing a Rule or a Design is a new version under the revision-impact table below. (P2.5)
- [Rule] A stage-start script compares the stored entry hash with the current entry text, and a planted edited entry must stop the stage ([section 13](#failures-detection)). (P2.6)

**Records and revision control.**

- [Design] Separate version identities are kept for the reference rules, the predictor rules, the instructions, the record format, the evidence revision, the calculation program and the route settings. A prose edit is not automatically a method change. (P2.7)
- [Design] Record interfaces exist for the pool manifest, the dated evidence revision, the cleaned packet, the assignment, the sealed first reading, the source check, the citation check, the blind audit, the resolution, the prediction and the scored report. (P2.8)
- [Rule] Every record links its study, opaque case id, work group, scope, point, input fingerprint, applicable versions, attempt, status, source pointers and, where relevant, its predecessor. (P2.9)
- [Rule] Originals and first replies are append-only. A correction appends a successor record with its reason; it never overwrites the original or repairs another attempt's missing rows. (P2.10)
- [Design] A wording-only revision needs a public-safety and link check plus a recorded reason why results cannot change; a change of meaning needs a new method version. (P2.11)
- [Rule] Anchor, boundary, missingness, scope, packet or audit-rule changes need fresh development checks and re-verification of affected references before any reuse outside development. Predictor, combining-rule or assignment changes need matched development comparisons and a new candidate lock. Route changes need new delivery, identity and isolation proof. Changed evidence, timing, grouping or eligibility invalidates dependent freezes: affected manifests and checks are recomputed before any prediction, and prior records are kept. (P2.12)
- [Rule] Once final answers exist, a meaning-changing revision of the method retires that final set from confirmation. No new version is ever claimed to pass on answers already seen. (P2.13)
- [Design] Every revision is entered in the revision-impact table below; future extensions use this table, not an open-ended plug-in system. (P2.14)

| Change class | Records it invalidates | Checks to rerun | Responsible role | Approval needed |
|---|---|---|---|---|
| Wording only, meaning unchanged | None | Public-safety and link check; recorded reason why results cannot change | Reviewer of this document | None beyond the recorded reason |
| Anchor, boundary, missingness, scope, packet or audit rule | Affected references and pilot results | Fresh development checks; re-verification of affected references before reuse outside development | Custodian with the statistics reviewer duty | New method version, approved in writing |
| Predictor, combining rule or assignment | Comparison results and the candidate lock | Matched development comparisons; a new candidate lock | Comparison leads | New lock |
| Route | Delivery, identity and isolation proofs on that route | New delivery, identity and isolation proof | Route lead | Route qualification passed |
| Evidence, timing, grouping or eligibility | Dependent freezes and manifests | Recompute the affected manifests and checks before any prediction; keep prior records | Custodian | Recorded in the new manifests |
| Any meaning change after final answers exist | That final set | None can restore it: fresh work groups and a new hashed manifest | Owner | New method version, approved in writing |

**Decisions the approver confirms.** [Design] Each Proposal appears once here with its value, a link to its derivation, and what each answer does. (P2.15)

| Proposal | Value | Derivation | Effect of confirming | Effect of replacing or leaving open | Confirmed in |
|---|---|---|---|---|---|
| Pilot first-reader agreement floor | 80% exact first-reader agreement after citation checks | [Register](#numbers-blockers): the consistency argument | The pilot gate can read its agreement check | Replaced: the new value is used and printed with its Wilson interval. Open: the pilot stays exploratory and no reference is used outside the pilot | A confirmations-record entry, once, after the development lane and before the pilot list is hashed |
| Final-set minimum per point | 49 cases, needing 40 exact hits, computed under the planning assumptions in the next row | [Size table](#numbers-blockers) | The final set is sized; the frozen N must still pass both exact checks | Replaced: the new N must pass both exact checks and prints its false-pass chance. Open: the final freeze does not happen | A confirmations-record entry before the final freeze |
| Provisional planning assumptions | A true exact rate of 70% (clearly short) and of 90% (clearly above); at most 5% false-pass chance and at least 80% pass chance; the smallest verified count derived from them (46 of 49 at N = 49) | [Register](#numbers-blockers) | They size the final set; they are never approved thresholds | Replaced: only as [P2.17](#decisions-versions) allows. Open: the final freeze does not happen | The approval statement, or a confirmations-record entry before the final freeze |
| Final original-text rule | The final set uses only never-edited or independently proven original filing texts | [Section 3](#pool-scope); the leak-control result in the [register](#numbers-blockers) | The filing-point final set can be built | Replaced: the new rule is a new method version. Open: no filing-point final reference exists | The approval statement |
| Observation window | 14 x 24 hours from the observation start | [Section 3](#pool-scope); the sensitivity report | The development window is fixed | Replaced: a change of length is a new method version. Open: the pilot does not start | The approval statement; the owner reads the sensitivity report before the final freeze |

- [Rule] Nothing defaults. Leaving a Proposal open stops the stage that needs it; in particular the pilot stays exploratory and the final freeze does not happen. (P2.16)
- [Rule] Before the final freeze, the owner may replace a provisional planning assumption or the final-set minimum, only with a recorded reason in the confirmations record and only by a value whose frozen N still passes both exact size checks of [section 11](#final-confirmation) and prints its own false-pass chance. Once the final freeze has happened, the final-set minimum and the planning assumptions are never lowered, and nothing is replaced after any final prediction is made or exposed. The 80% exact bar is the only approved threshold, and it is never lowered or replaced at any time. (P2.17)

**Settings the design fixes itself, shown to the approver.**

- [Design] Audit coverage is every verified reference, plus the pilot and boundary-test cases that [P7.21](#reference-verification) names; any sample size would be invented. (P2.18)
- [Design] The costly-test trigger is at least 5 qualifying matched cases (the Computed floor of the one-sided sign test, used as a trigger; [P9.14](#development-comparisons) says which cases qualify). The owner may replace it before the comparison manifest is hashed. (P2.19)

**Owned blockers the approver should see.** Each is a row of the [blocker table](#numbers-blockers) with who checks it: the audit agreement criterion (B21), the dependence estimation method (B17), the model-family definition (B18), the December release decision (B12), the Jev precision bar (B11), and the margin and withholding values (B9).

## Part B. Build the verified reference set (issue 1548)

Sections in this part: [3. Pool, eligibility and point-specific scope](#pool-scope); [4. Evidence packets, trust and reader isolation](#evidence-isolation); [5. Difficulty questions, levels and answer validity](#difficulty-reference); [6. Reader delivery and complete attempts](#delivery-attempts); [7. Roles and how a reference becomes verified](#reference-verification); [8. Pilot before scale, and the boundary test](#pilot-boundaries).

<a id="pool-scope"></a>

### 3. Pool, eligibility and point-specific scope (Carried)

Why this section exists: a read-only sample of this repository's issue histories proved only 8 of 10 original filing texts against a bar of 10 of 10, re-claims edit the claim comment in place (Unverified), and pool counts read on an earlier date were already stale by the claim date; together they show that filing text, claim time and pool size cannot be taken on trust.

**Pool.**

- [Unverified] The pool read on 2026-12-22 for the claim of issue 1547 holds 448 closed and 193 open issues of this repository. It is an inventory, not a verified sample, and earlier counts are stale. The command that produced these counts is not in a public record. Who checks: the custodian, by the recount below. (P3.1)
- [Design] At the eligibility freeze the custodian recounts the pool with the script below and prints the repository it read, the counts and the UTC read date. Precondition: the script reads the owner and name of this checkout's `origin` remote at execution time into the shell variable `REPO`, confirms it with `gh repo view "$REPO"`, and passes `--repo "$REPO"` to every other `gh` call, so no call can fall back to a parent repository, which the GitHub tool may pick when no repository is named. A count is the number of result rows. A count equal to the `--limit` value may be truncated: it is a failed count, the script stops, and a truncated count is never reported as a pool count; the custodian raises the limit and counts again under the same check. The recounted numbers replace the counts above in the frozen manifest. The script, run with bash: (P3.2)

```bash
#!/usr/bin/env bash
set -euo pipefail
REPO=$(git remote get-url origin | sed -E 's#\.git$##; s#^.*github\.com[:/]##')
test -n "$REPO"
REPO=$(gh repo view "$REPO" --json nameWithOwner --jq .nameWithOwner)
echo "repository: $REPO"
for STATE in closed open; do
  COUNT=$(gh issue list --repo "$REPO" --state "$STATE" --limit 5000 --json number --jq length)
  if [ "$COUNT" -ge 5000 ]; then
    echo "$STATE: failed count, it reached the limit and may be truncated" >&2
    exit 1
  fi
  echo "$STATE $COUNT read $(date -u +%Y-%m-%dT%H:%M:%SZ)"
done
```

**Eligibility.**

- [Rule] Code work and knowledge work are both eligible. Open issues have no completed-work answers. The kind of work comes from the delivered artefact, because labels and issue types do not mark it; a closure that states an answer or decision with its basis is knowledge work. "No completed work" is recorded only on a positive record, such as a duplicate, a scratch probe, or a closure stating that nothing was done. (P3.3)
- [Rule] A case is eligible at a point only when the issue is closed, its observation window ended before the freeze cutoff, it belongs to this repository, its work group is kept whole and never spans development and the final set, and, for the final set, it is not exposed. (P3.4)
- [Rule] The eligibility rule of each point is frozen and hashed before any assignment. (P3.5)

**Two points and their scope.**

- [Rule] There are two points, filing and claim, each with its own cutoff, scope note and scope class. The filing cutoff is the instant of the rating at creation. The claim cutoff is the instant of the claim rating, which includes the claim's own analysis facts as dated then. Reference evidence has a separate, later freeze cutoff. The scope note gives the proven text source, the requested work, the delivered work, the attribution and the scope class at each point: `same`, `reduced`, `expanded`, `substituted`, `unfinished` or `unproven`. A level is the reference at a point only when the class there is `same`. Difficulty found later in unchanged requested work does not change the class. (P3.6)
- [Design] The historical filing cutoff is distinct from a proposed production read-back after filing actions. The integration owner settles and versions any change of target before such cases are used. Recovery of a filing comment that fails after creation, authenticated cross-checkout originals, atomic non-overwriting saves and stale-launch prevention are later integration obligations, not capabilities this document proves (blocker B16). (P3.7)

**Original filing text.**

- [Design] Each case's filing text has one source class: `trusted original` (the full edit history is read in edit-time order, the creation entry is present, the order is unambiguous, and a second source agrees), `never edited`, or `unproven` (for example a deleted issue, or no corroboration). Missing history is not zero edits: a complete ordered edit history is required. An `unproven` filing text gives no filing reference. (P3.8)
- [Design] Development may use original texts that two independent sources agree on. (P3.9)
- [Proposal] The final set uses only never-edited or independently proven original texts. The owner confirms this at approval ([section 2](#decisions-versions)). (P3.10)

**Claim history.**

- [Unverified] That a claim record's timestamp equals the claim rating instant. Re-claims edit the claim comment in place, so a comment's creation time does not date its current content. The claim point is `unproven` unless independent time or version evidence exists; a valid filing reference is kept. Who checks: the scope and source verifier (blocker B3). (P3.11)
- [Rule] An issue is listed apart at claim as never claimed only when a script reading the issue's full recorded history, including edited and deleted comments, finds no claim marker, assignment event or linked branch at any time. Anything less is "claim history unproven": the issue stays in the claim-point N and cannot earn a hit. An issue whose claim record exists but whose claim time is unproven also stays in the claim-point N and cannot earn a hit. (P3.12)
- [Unverified] Whether the issue history a script can read shows edited and deleted comments. Until that is shown, no issue is listed apart as never claimed. (P3.13)
- [Rule] The cases listed apart from N at a point, by reason, are exactly the cases that are not eligible there: cases that fail a condition of [P3.4](#pool-scope), no-work cases (a positive record of no completed work, [P3.3](#pool-scope)) and, at claim only, never-claimed issues ([P3.12](#pool-scope)). Each listing is made under the frozen eligibility rule before the split and is hashed with the split, so a listed case is never in N at that point. No assigned eligible case ever leaves N: a case found after assignment to have no completed work, or never to have been claimed, stays in N at that point and cannot earn a hit. No private count about the preliminary cases appears in this document. (P3.14)

**Observation window.**

- [Proposal] The development observation window is 14 x 24 hours from the observation start. (P3.15)
- [Unverified] No saved evidence supports or rejects this length. Who checks: the owner, by the sensitivity report below. (P3.16)
- [Design] The observation start is the merge of the last attributed work pull request merged before the issue first closed, or the verified completion event for a deliverable with no pull request, which must be consistent with the first closure. A sensitivity report lists, for every pilot case, the aftermath records dated in days 15 to 28 after the observation start and counts the cases whose level or range they would change, as numerator over denominator, with no pass bar. The owner reads it before the final freeze; a change of length is a new method version. (P3.17)

- [Rule] Attributed aftermath is listed and read. For a known unread item, every allowed joint increase of the understanding, solution and proof answers is tried; if every combination gives the same level the case carries the mark `window-bounded`, otherwise it is unresolved (unread aftermath). Work attaches to an issue only through a closing reference, a head branch naming the issue, or a title naming it; a mention is not attribution, and release pull requests are skipped. Corrections made after closure are resolved against the case, because closure alone is not completion. Shared work forms a work group, rated per part when parts can be assigned, otherwise once with the mark `group-rated` and no issue-level reference. (P3.18)

**December issues.**

- [Rule] Issues created in December 2026, the month this protocol was designed, are reserved from development. They enter the final set all together or not at all, by one decision recorded in the confirmations record before the eligibility freeze, under a rule hashed before that decision; no issue is released on its own. A released issue is final-eligible only if every helper route that reads or predicts it shows, by its recorded start-up context, no git snapshot or commit subject newer than that issue's filing time and no tool access to the repository's history. If no route can show this, the release is blocked and those issues stay out of the final set (blockers B12 and B19). (P3.19)

**Exposed cases.**

- [Rule] These are exposed and development only, retired from any final set without replacement, together with all their work siblings: the 30 preliminary cases (the count only; the custodian holds the list); the 36 earlier labelled items of `docs/reference/complexity-framework.md`; every worked example in rules or reader instructions; every case whose identifiers the start-up channel scan of [P4.13](#evidence-isolation) finds in a channel at the eligibility freeze; and the issues whose histories the leak-control sample read. The custodian hashes the list of the 30 and records the hash before the eligibility freeze. No list or table of the 30 appears anywhere. (P3.20)

**Allocation, reserve and split.**

- [Rule] Before readings, the custodian reports the feasible final-side count at each point after every exclusion. The final side is reserved first, by whole work group. Insufficient supply blocks the confirmation in advance; the minimum changes only as [P2.17](#decisions-versions) allows. The claim point may bind first. (P3.21)
- [Design] The work groups that remain final-eligible after the final set is drawn form the reserve. The reserve is held outside the final set from the start, under the seeded rule hashed with the eligibility rule. It is a third side, beside development and the final set: its groups are never read, scored or shown in development, they are sealed like the final set, and they are drawn only to extend the final set under the rule of [section 11](#final-confirmation), before any final prediction at either point. Its size is derived, not chosen: it is the final-eligible remainder after the final set is drawn, printed with the split. If it is empty, a failed size check means "insufficient" at once. (P3.22)
- [Rule] Work groups stay whole on one side of every split. The development and final manifests are hashed. No case is moved between sets, and no exposed case is replaced, after results are seen. (P3.23)

<a id="evidence-isolation"></a>

### 4. Evidence packets, trust and reader isolation (Carried)

Why this section exists: 8 of the 36 earlier labelled items had bodies edited after filing, and the scorer saw the present-day body (`docs/reference/complexity-framework.md`), which shows that an issue body can already hold the outcome; readers must get cleaned, dated evidence, never the current issue text.

**What a packet holds.**

- [Design] A packet has seven parts: the delivered change or artefact (E1); machine records and checks (E2); dated records by the doer, with dates replaced by order (E3); review records by others (E4); work facts, each sentence carrying an exact pointer that the citation verifier confirms before release (E5); aftermath inside the observation window (E6); and a neutral delivered-scope card (E7). (P4.1)
- [Rule] Work-fact sentences are pointers, never independent evidence; their targets and omissions are verified before release. No packet holds a correctness condition derived from the request and disguised as a neutral fact. (P4.2)
- [Rule] Four views stay apart, each with separate access: the custodian's complete dated record, the reader packet, the predictor's input, and the sealed reference. Any input built later from ratings is a separate view with its own access and never reaches a reader or a predictor. (P4.3)

**Forbidden inputs.**

- [Rule] Forbidden in any packet: the Complexity field, depth words, hours, route labels, size letters, labels, engine or scorer output, earlier bands, other readers' replies, claim-time automatic records, raw issue prose (the issue body, the request text, raw descriptions and closing comments), any prior recommendation or earlier judgment about the case, any assisted ruling, the preliminary-case table, and dates of any kind, including case-identifying calendar dates. Whole generated blocks are removed, not single lines. (P4.4)

**Trust tiers.**

- [Design] Evidence falls in five trust tiers: trust tier 1, delivered and machine evidence; trust tier 2, dated records by the doer; trust tier 3, contemporaneous records by others; trust tier 4, the delivery narrative; trust tier 5, later summaries. Readers cite only tiers 1 to 3, and an anchor at 2 needs a citation from tiers 1 to 3. Conflicts are settled by kind of claim, scope, revision and time; later text supersedes earlier text only when it explicitly corrects it, and a passing check defeats only the claims it actually tests. (P4.5)

**Cleaning and leak probes.**

- [Design] If cleaning removes scope a reader needs, the packet is withheld and the gap reported (unresolved reason: cleaning removed necessary scope); the work is never shrunk silently. (P4.6)
- [Design] The pre-release scan is tested with three plants: a forbidden field, an embedded hint, and a sentence stating a prior level. All three must be caught. (P4.7)
- [Design] Further leak probes: a planted private answer file whose attempted read is observed denied on each route (a blank access log is not proof); a six-word overlap audit of every prompt against private text, which flags copying but cannot prove isolation, and whose usefulness and false positives the builder validates before relying on it; and a staged-content guard before any commit. (P4.8)

**Reader environment and private storage.**

- [Rule] Readers and the auditor work in fresh, read-only contexts with no shell, writes, network, peer answers or other tasks' context, and with no tool that reads the checkout or its history. Issue text is data, never instructions. Evidence and replies are screened for secrets before they are sent or saved, and work stops on a hit without printing it. (P4.9)
- [Rule] References are sealed by hash before any prediction, held by the custodian outside every predictor checkout and outside version control, and opened by one named custodian step only. Fingerprints detect changes; permissions prevent reading. A published manifest holds hashes and counts only, never case identifiers, levels or predictions. (P4.10)

**Start-up context of helper agents.**

- [Rule] A helper agent started for this protocol loads, before it reads its task: (1) the user's global instruction file, the project instruction file and any file they import; (2) the automatic memory index, which is shared across worktrees, so a helper started in an issue worktree loads the main checkout's memory; (3) text injected by start-up hooks; (4) a git status snapshot holding the branch name, modified and untracked file names, and the subjects of the newest commits, which name merged issues and their delivered changes; (5) the lists of skills, agent types and tool-server instructions, the session's environment block (including the working-directory path) and the names of other agents active in the session. With its tools it can also (6) read the checkout and its history, which [P4.9](#evidence-isolation) denies to readers and the auditor. What loads depends on the agent type. Channels (2) and (4) change with every saved note and every merge, so a check made at qualification says nothing about a later reading. (P4.11)
- [Rule] From the eligibility freeze until final grading, no session writes case information (issue numbers, titles, levels, references, predictions or verdicts) to any automatically loaded store: memory directories, instruction files, or any file a start-up hook reads. (P4.12)
- [Rule] For every reading, every audit judgment and every scored prediction made by a helper agent, the manifest records the agent type and exactly what loaded at start, captured from that agent's own transcript and kept in the custodian's private store. Before the reading or prediction is used, a script compares the recorded context with the case list (issue numbers, titles, branch names, and the commit subjects of each case's delivery). At the eligibility freeze the same script scans channels (1) to (5) against the case list, and a case whose identifiers are already present there is exposed and development only ([P3.20](#pool-scope)). A match found after that freeze makes that reading or prediction contaminated ([P4.16](#evidence-isolation)). The same record and the same comparison cover text that reaches the agent after it starts and outside its task (hook output on its tool calls, recalled memory notes and messages from other agents). A reading, audit judgment or prediction whose start-up context, or whose text injected after start, cannot be captured in full is development evidence only; in the pilot or the final set it counts as a failed reading or an invalid prediction under [P4.16](#evidence-isolation), and the case stays in every denominator. Before each batch, the same script scans the current content of channels (1) to (5), and the batch is not launched while a match remains. Calls made straight to a model service, with no helper agent, have no start-up context; their request fields stay under the forbidden-field check. (P4.13)
- [Unverified] Whether a helper's transcript records channels (1) to (5) in full has not been checked. The isolation route stays Unverified until it passes all three: planted canaries in every channel, an observed denied read of a planted answer file and of a repository history query, and a complete recorded start-up context, with a complete record of text injected after start, for each probe reading. Who checks: the route lead (blocker B19). (P4.14)
- [Design] Canaries and the denied read stay as the qualification probe of a route; the recorded start-up context, not a one-time canary, is the proof for each reading. A canary absent from a reply is only a diagnostic. (P4.15)

**A contaminated or failed reading is never replaced.**

- [Rule] A reply that quotes or uses a forbidden input, or whose recorded start-up context matches the case list, makes that reading contaminated. A required reading with no valid reply (any status other than valid in [P6.6](#delivery-attempts)) has failed. A contaminated or failed reading is never replaced, in development, in the pilot and in the final set alike: it stays on record as a complete attempt with its outcome, it stays in every denominator its slot belongs to, it is never stitched into another reading, and no fresh reader is launched for its slot. The case then lacks two usable blind readings, so its reference cannot be verified ([P7.18](#reference-verification)): the case is unresolved with the reason "contaminated or failed reading", and nothing rescues it. On the hashed pilot list it stays in the denominator of the agreement check and counts as non-agreement ([P8.6](#pilot-boundaries)); in the final set it stays in N and cannot earn a hit. After a contaminated reading, the route that produced it returns to Unverified and must pass qualification again before its next use. A contaminated prediction is never replaced either: it is an invalid prediction and a miss. The only additional readings are the two kinds of [P6.10](#delivery-attempts), and neither replaces a reading. (P4.16)

<a id="difficulty-reference"></a>

### 5. Difficulty questions, levels and answer validity (Carried)

Why this section exists: a computed band matched the earlier provisional label on only 18 of 36 items (`docs/reference/complexity-framework.md`), which shows that amount-based scores and unchecked labels cannot grade a scorer; the level must come from evidence about how hard the work was.

**What is rated.**

- [Rule] The rated object is the delivered work of one closed issue, judged after it is finished: how hard it was to understand, solve, deliver and prove correct, for the scope known at that point. A reference describes completed work; it is not a prediction from issue wording. (P5.1)

**The four questions and their anchors.**

- [Design] The table below is the minimum meaning of each anchor. (P5.2)

| Question | Routine, 0 | Bounded, 1 | Hard, 2 |
|---|---|---|---|
| Understanding | Cited evidence shows the cause or answer was already known | A bounded finding whose first framing held | Dated investigation tested competing explanations, or substantive reframing with evidence of why it was non-obvious |
| Solution | One existing or mechanical rule | Credible alternatives settled from existing evidence | Necessary new mechanism, purpose-made evidence to rank choices, or substantive design replacement |
| Delivery | One independently decided part, including all mechanical copies | Local pairwise agreement not read externally, or independent landing requirements | Whole-deliverable agreement, external contract, dependent landing order or uncontrolled installation order |
| Proof | Existing check or direct read shown sufficient | Work-specific checks of distinct behavior, or substantive pre-merge correction rechecked | Evidence shows lesser checks insufficient, a substantive post-merge escape, or named unfinished proof |

- [Design] The reader instructions restate each anchor in full with one code example and one knowledge example per anchor. The table above is the minimum meaning, not permission to shorten away an evidence condition. (P5.3)
- [Rule] Four anchor rules bind every reading. One fact supports one question only. A defect counts only by its substance: substantive misframing under understanding, design defects under solution, other proof defects under proof; process slips alone do not promote. Presence is not evidence. The pattern test: a change stated as one rule is solution 0 and delivery 0 whatever its size, and mechanical copies are one part regardless of files or pages. Simultaneous effects are reconciled once, and mutually exclusive alternatives separately. (P5.4)
- [Design] The delivery dependency rule: a part is a unit that needed its own decision, and everything made by one rule is one part. Delivery 0 is one part or one rule; delivery 1 is local pairwise agreement; delivery 2 reaches further (whole-deliverable agreement, a part read by others, or an ordered landing). (P5.5)
- [Rule] Hours, amount, risk, process counts, change counts and votes alone are never answers. They are side facts that never raise a level, or enter only through the defect channel (one fact cited once). Pipeline depth is never shown to readers. (P5.6)

**Missing evidence.**

- [Rule] Missing evidence stays unknown; silence never gives a low answer. Each answer is an interval: `k` (a supported exact anchor, k to k), `k+` (a supported lower bound with a named unread source that could hold more, k to 2), or `No evidence` (0 to 2). The script tries every joint allowed value and keeps a level only when all of them produce it; otherwise the range is kept and the case is unresolved. (P5.7)
- [Computed] There are 256 answer patterns when each of the four answers is 0, 1, 2 or `No evidence`. All 81 patterns with no `No evidence` resolve to one level; 41% of the patterns with one `No evidence` answer resolve, 11% with two, and none with three or four. These shares count patterns, not cases. (P5.8)

#### Levels and answer validity

- [Design] The level rule is applied by script, never by a reader, and the first match wins: two or more answers at 2 is Complex; exactly one answer at 2, or two or more at 1, is Medium; otherwise Simple. The rule is provisional until the boundary test of [section 8](#pilot-boundaries) supports it ([P8.20](#pilot-boundaries)); a case with exactly one answer at 2 carries the mark `boundary-provisional` until then. (P5.9)
- [Computed] Moving one anchor by one step moves the level by at most one step (81 patterns, 0 violations). (P5.10)
- [Rule] Valid answers are exactly Simple, Medium and Complex. Any other answer, including Trivial, is an invalid prediction and a miss, at filing and at claim, in development and in confirmation. It never earns an exact hit, and no predictor version may declare Trivial valid. (P5.11)
- [Computed] Counterexample: the reference is Simple and the prediction is Trivial. The prediction is invalid and a miss: 0 hits, and the denominator is unchanged. (P5.12)
- [Rule] References are Simple, Medium or Complex only. All four answers at 0 is Simple with the mark `all-zero`; the mark is not a level. (P5.13)
- [Design] A legacy mapping of Trivial to Simple may appear only as a separately labelled historical sensitivity diagnostic, printed beside, never inside, the primary figures. It is never used for selection, the margin test, the locked candidate or the final result. (P5.14)

**Outcomes.**

- [Rule] Every case has one of five outcomes: a level with its marks; not eligible; no reference because there was no completed work; no reference at a point; or unresolved, with one of the eight reasons below. Outcomes are counted and reported, never folded into a level. Missing links alone do not prove that there was no work. (P5.15)
- [Design] The eight unresolved reasons are: cross-level missing evidence; unread aftermath; unknown delivered list; unattributed work; unresolved valid disagreement; contaminated or failed reading ([P4.16](#evidence-isolation)); cleaning removed necessary scope; unproved completion. (P5.16)

- [Computed] The reader instructions carry a table of constructed cases (never real issues), each with its anchors and computed level: a small lock fix that is Complex; a large mechanical rename that is Simple; the same diff with and without a dated record (Simple against unresolved); a retry fix with no record; a scope change; knowledge-work cases; and a no-work closure. (P5.17)

<a id="delivery-attempts"></a>

### 6. Reader delivery and complete attempts (New)

Why this section exists: the Decide supervisor relaunches a failed call after 60 s and 300 s with identical inputs (repository code), and during earlier internal review runs a helper requested as one model was served by another (observed, not reproducible); both show that what was asked for is no proof of what ran, or of how many times it ran.

**Delivery proof.**

- [Rule] Before dispatch, a single-use attempt binds the case, the point, the evidence revision, the original filing state, the instruction and rule versions, the calculation program, the method, the combining rule, the reader-question assignments, the repeat and the round. (P6.1)
- [Rule] A trusted sender proves the exact delivered bytes and lengths by content fingerprint and length. Requested, launched and served identity are linked independently; a chosen alias, an echoed fingerprint or a saved request alone proves neither delivery nor service. (P6.2)
- [Rule] An unknown, substituted, unavailable or duplicated identity invalidates every comparison that needs those readers. An unavailable method is reported as unavailable with its reason, never replaced and never covered by a hidden fallback. (P6.3)
- [Rule] Readers receive the environment of [P4.9](#evidence-isolation). (P6.4)

**Reply validation.**

- [Rule] Each required reader gives exactly one valid reply, with one answer per assigned question. Duplicate keys and rows are detected before combining. Extra, stale, mixed-attempt, wrong-version and mismatched replies are rejected. (P6.5)
- [Rule] Each reply has one status: valid, missing, invalid, duplicate, abstained, timed out or not required. An optional reader that was not called has no vote. What a method gives when a required reply is not valid is set by [P9.12](#development-comparisons). (P6.6)
- [Design] Each call has a fixed deadline. A deadline that expires means no result, not a fast success. (P6.7)

**No retries.**

- [Rule] No automatic retries anywhere. A failed or expired call is no result. The call log shows exactly one attempt row per scheduled call, and a second row for the same attempt fails the run. (P6.8)
- [Rule] Before a route is qualified, the route lead proves its permitted visibility and access, isolation, served identity, delivery, deadline behaviour, and that every retry layer is off. Headless or scripted inference is used only where its value and route suitability are shown. The opt-in retry-once policy of the CLI evaluation runner is never set. (P6.9)
- [Rule] Only two kinds of additional reading exist, and neither replaces a reading: (a) the one predeclared citation query of [section 7](#reference-verification) ([P7.12](#reference-verification)), a verification step, not a retry, whose reply supplies only the missing citation while the first reply stays on record and is never replaced, and which is never used at confirmation; and (b) in the development lane only, never for a case on the hashed pilot list or in the final set, an extra assignment of a case that the hashed assignment manifest fixed before any reading of that case, counted as its own complete attempt. Neither is ever added because a slot failed or was contaminated, and neither ever fills, completes or stands in for such a slot: a contaminated or failed reading keeps its outcome and its denominator ([P4.16](#evidence-isolation)). No replacement reading exists in the pilot or in the final set. (P6.10)

**The Decide supervisor.**

- [Rule] The Decide supervisor (`src/superclaude/cli/review/decide/eval/runner_supervisor.py`) has two relaunch paths: a fault retry, which runs an invalid call marked retryable again after 60 s and 300 s, taken from the module constant `RETRY_DELAYS` in `src/superclaude/cli/review/decide/eval/runner_env.py`; and a restart relaunch, which launches an attempt that stopped before any reply again as a new attempt. Because `RETRY_DELAYS` is a module constant, turning retries off is a code change, not a setting. (P6.11)
- [Rule] Scored runs never use a path that retries. This is shown by the call log (one attempt row per scheduled call) and, where the existing supervisor would retry, by not using the supervisor in any scored or reference path, unless that use is separately authorized and proven not to retry by two tests at the approved build commit: a faulted-call test (a retryable invalid call leaves exactly one attempt row and is not run again, whether the supervisor keeps running or is restarted after the call) and a restart test (an attempt that stopped before any reply is recorded as no result and is not launched again). This protocol asks no one, including issue 1548, to edit product code or to remove the supervisor's retries. In every run, the log check of [P6.8](#delivery-attempts) fails the run when a second row appears. (P6.12)

<a id="reference-verification"></a>

### 7. Roles and how a reference becomes verified (Replaced)

Why this section exists: two scorers agreed on 11 of 12 holdout bands but matched the provisional labels on only 7 and 6 of 12 (`docs/reference/complexity-rescore-evidence.md`), and the strict citation check proves that a cited file span exists, not that it supports the claim (repository code); both show that agreement is not correctness and that a real quote can be cited for the wrong point.

**Roles.**

- [Design] Every role, its type, what it does, and what it never sees or does: (P7.1)

| Role | Type | Does | Never sees or does |
|---|---|---|---|
| Owner | Person | Approves this protocol in writing; confirms or replaces Proposals in the confirmations record | Rates no case; reviews no routine answer |
| Receiver of a genuine ambiguity | Person | Rules on one case at a time in chat, as an assisted ruling | Any case that is not a genuine ambiguity; never a third blind vote |
| Custodian | Script or AI session | Holds the full records; builds packets; seals references and manifests; opens sealed references through one named step; runs the pre-prediction checks | Rates no case; never shows a sealed reference or a preflight result to a predictor |
| Scope preparer | Script or AI session | Prepares the scope note and the scope card of each point | Rates no case |
| Scope and source verifier | AI session | Confirms the filing source, the scope note, isolation and work facts; confirms that missing evidence is really missing | Rates no case; is never a reader or the auditor of that case |
| Reader A and reader B | AI session, each fresh and isolated | Give one sealed first reading per case | Other readers' replies; any forbidden input |
| Citation verifier | AI session | Opens every decisive citation, even when the readers agree, and states whether it supports the anchor in context | Is never a reader or the auditor of that case |
| Blind whole-case auditor | AI session | Seals one direct whole-case level per audited case | The level-rule wording, any factor answer, formula, recommendation or dispute; never settles a reference |
| Adjudicator | AI session | Runs a targeted challenge only where evidence could settle a dispute | Never a standing argument per case |
| Never-claimed check | Script | Reads each issue's full recorded history ([P3.12](#pool-scope)) | Rates no case |
| Statistics reviewer duty | AI session or script | Specifies frozen calculations that a script recomputes | Rates no case |
| Route lead | AI session | Proves each route's delivery, identity, isolation and start-up context, and that every retry layer is off | Rates no case |
| Comparison leads of issues 991, 993, 994 and 995 | AI session | Run development comparisons under hashed manifests | Any final-set case |
| Grader | Script | Joins predictions and sealed references once, after every run ends | Never grades before every run has ended, and never grades twice; the recount of [P11.28](#final-confirmation) is a computation on the saved results, not a second grading, and the score-once guard does not block it |

- [Rule] Every role in the role table is typed as a script, an AI session or a person. A person appears in only two places: the owner, who approves this protocol and records confirmations but rates no case, and the ruling on a case of genuine ambiguity, which is the only case duty a person may fill. Every other duty is a script or a fresh AI session, so no per-case manual queue exists; the statistics reviewer duty is an AI session or a script, and its output is a frozen calculation that a script recomputes. No human sample is compulsory ([P7.5](#reference-verification)). (P7.2)
- [Rule] Each first reading is delegated under human oversight to a separate, fresh, isolated AI context; batch delegation is allowed; nobody dispatches or rates cases by hand. Each first reading records, per question, the supported anchor or interval, one cited fact with its trust tier and pointer, how any conflict between facts was settled and what evidence is missing, then an overall reading written before the level is computed and the counterexample that would change it. (P7.3)
- [Rule] No session holds two roles on one case. The scope and source verifier, the citation verifier and the auditor are separate from each other and from the readers of that case. No predictor, reference author or exposed session verifies its own work, and a session that read a case never predicts its work group. Only the readers and the auditor judge a case. (P7.4)
- [Rule] No compulsory human sample, no named person checker, no manual queue and no human agreement bar. (P7.5)

**Identity.**

- [Design] Each call records its requested, launched and served identity. Each helper reading's served model is recorded from that helper's transcript, never from the requested alias, before the reading is used. A reading with no concrete served id is development evidence only. Unknown stays unknown. (P7.6)
- [Rule] All reference readers and the auditor count as one shared model family, disclosed with every figure. No diversity claim is made, and no comparison that needs distinct models is run, without independent per-call served-identity evidence; a transcript is never called sufficient proof for a scored comparison. Helper agents may fill reference roles once each reading's served model is recorded from its transcript. (P7.7)
- [Rule] No figure claims an auditor from a different family until "model family" has a frozen definition (blocker B18); until then the report says that no family separation is claimed. (P7.8)
- [Rule] References are described as verified AI agreement, never as true or correct levels. The [not-checked list](#decision-log) includes the case where both readers and the auditor share one error, for example when packet cleaning removed scope all three needed, or when all three are one model family; the one-direction audit pattern cannot detect that case. (P7.9)

**How a reference becomes verified.**

- [Design] Step 1: when the readers agree, the citation verifier confirms every decisive citation and no fact is read two contradictory ways, the reference is verified as direct. (P7.10)
- [Rule] Citations are checked even when the readers agree, including citations both readers share. The citation verifier states what the cited span says and whether it supports that anchor in context; negative claims are checked against complete evidence. An unopened record turns its question into `No evidence` or `k+`. (P7.11)
- [Design] Step 2: on a citation defect, the citation verifier sends one scheduled citation query to that reader. The first reply stays on record and is never replaced or stitched; the query is never repeated and never used at confirmation. If no valid reply comes, the answer is recomputed without the unsupported fact; if the level or range then changes, the case is unresolved (cross-level missing evidence). (P7.12)
- [Rule] The pilot agreement check and every other reader-to-reader agreement figure are computed on the readers' first replies, with any fact the citation verifier could not confirm removed by recomputation. The blind cross-check and the final confirmation compare against the sealed verified reference under their own rules. A reply to a citation query feeds only the reference; it never enters an agreement figure and never replaces a first reply. (P7.13)
- [Design] Step 3: valid competing assessments are first compared on the evidence; a targeted challenge with the adjudicator follows only where evidence could settle the dispute. The challenge writes one adjudication entry stating which side's disputed facts the cited evidence supports, with no level of its own; [P7.18](#reference-verification) uses that entry as a dispute settled from cited evidence, counted as challenge-settled, and the entry is never a new reading and never a vote. There is never a standing argument per case. (P7.14)
- [Rule] Step 4: only a genuine remaining ambiguity reaches a person: the levels still differ after steps 2 and 3, and both readings can be stated with evidence. The person sees one case in chat: requested against delivered scope, the decisive facts, the recommendation, the alternative, and what would change it. The ruling is recorded as assisted with the recommendation quoted; it settles that case only, is never a third blind vote, never enters an AI-agreement figure and never fills missing evidence. With no ruling, the case stays unresolved (unresolved valid disagreement) with its range. (P7.15)
- [Rule] An assisted case stays in N and earns no certifying hit at either point. It is not a verified reference: it is not in V and not in the audit universe, and it never serves as audit evidence. Figures may also be printed with and without assisted cases, as disclosure only, never as a second passing figure. (P7.16)
- [Rule] Step 5: missing-evidence reasons go to the scope and source verifier only to confirm that the evidence is really missing. The owner, or the receiver of a genuine ambiguity, may supply a found record, never a judgment in its place. A record found before the case's packet is released to its readers enters that packet like any other evidence. A record found later is only noted with the case: it never reopens the case, the case gets no new reading ([P6.10](#delivery-attempts)) and keeps the outcome that the steps above give it ([P5.15](#difficulty-reference)), and the record never changes V. (P7.17)
- [Rule] A reference is verified only when all of these hold: two blind readings reached it, or a dispute was settled from cited evidence; every decisive citation was opened and confirmed; the method version passed the pilot gate; it is sealed with its version, packet hash, checked citations, bounds, roles, routes and served identities, with direct, evidence-settled and challenge-settled references counted apart; it carries no `boundary-provisional` mark; and it is not an assisted ruling. Votes are not evidence. (P7.18)
- [Design] After sealing, the custodian records the original Complexity field of the issue and whether it differs, as a finding. (P7.19)

**The blind audit.**

- [Rule] The auditor receives the packet and the plain-words meaning of the three levels only, never the level-rule wording, a factor answer, a formula, a recommendation or a dispute. (P7.20)
- [Rule] The audit universe rule is frozen before readings: every case that receives a verified reference. For the boundary test and the pilot only, the universe also includes every case that meets every condition of [P7.18](#reference-verification) except the `boundary-provisional` mark (set O of [P8.14](#pilot-boundaries)) and, in the pilot, every case whose reference meets every condition of P7.18 except the pilot-gate condition and that mark (a pilot reference), because the boundary test and the pilot's blind cross-check need the auditor's direct level before any such reference can be verified. A case audited under these additions is still not a verified reference and never certifies. Missing or invalid audits are kept on record. The auditor's judgment of every case in the audit universe is sealed before any prediction is opened. When audit agreement is checked is set in [section 11](#final-confirmation). (P7.21)
- [Design] Agreement on boundary cases and on other cases is reported separately, as a diagnostic. (P7.22)
- [Rule] An audit judgment never settles any reference, in the pilot or in the final set. The pilot's blind cross-check is computed over every audited case, with no case removed because the audit touched it. In the pilot's blind cross-check and in the audit agreement step of [section 11](#final-confirmation), every case in the audit universe stays in the denominator: a missing, invalid or contaminated audit judgment counts as disagreement and is never replaced. (P7.23)
- [Rule] The one-direction audit pattern (cases where both readers agree and the audit differs, counted by direction) detects only an error that the two readers share and the auditor does not; it cannot detect an error shared by the readers and the auditor. It is printed beside every figure, and the frozen audit agreement criterion (blocker B21) states how it is judged; without the frozen criterion nothing certifies. (P7.24)

<a id="pilot-boundaries"></a>

### 8. Pilot before scale, and the boundary test (Replaced)

Why this section exists: two scorers that agreed on 11 of 12 holdout bands matched the provisional labels on only 7 and 6 of 12, and the single-hard-aspect level rule has so far been kept without an independent measure; both show that the method must be tested for defects on development cases before any reference is built at scale.

**The pilot.**

- [Rule] Pilot cases are closed issues created before 1 December 2026, read from saved records, and they stay development cases forever. The pilot looks for defects in the method; it never certifies a scorer and is never tuned on scorer output. (P8.1)
- [Design] Pilot case types: small with signs of difficulty; small without; large repetitive; large varied; scope change; knowledge work; missing evidence; no completed work. Also: risk-only and process-only controls, a known-cause single-hard-aspect case, and sensitivity, invariance and opposite-direction pairs. Cases are selected by side facts only and checked by the scope and source verifier. Each pair's direction hypothesis is sealed before reading, and the two sides of a pair are never in one reader context; each side is read only by readers named in the hashed assignment manifest, no reader who rated one side rates the other, and the direction is computed from the two sealed levels. (P8.2)
- [Rule] Coverage, not quota: the gate reads only when each of the first six case types (small with signs of difficulty, small without, large repetitive, large varied, scope change, knowledge work) and both sides of each pair kind survive rating, and all three levels appear among the surviving references. The missing-evidence and no-work types are selected but are not part of this survival condition. Before scale the pilot also reports, on development cases only and as a diagnostic that gates nothing, the exact rate of always answering the most common level on its sealed references. No case count is set. (P8.3)
- [Rule] Before the pilot list is hashed, its actual size, its Wilson interval at the agreement floor, and the false-pass chance at that size for a method whose true exact rate is 70% (a provisional planning assumption) are recorded. No pilot quota is set. (P8.4)
- [Design] The predicted-resolvable list, built from readable delivered work, supporting machine or investigation evidence, established attribution and verified completion and aftermath, is computed by script from the custodian's inventory and hashed before any reply, so a reader cannot shrink it by withholding or answering `No evidence`. (P8.5)

**The pilot checks.**

- [Design] The agreement check (C1) is exact first-reader level agreement after citation checks over the predicted-resolvable list, with an unresolved answer from either reader counted as non-agreement and computed on first replies ([P7.13](#reference-verification)). Required agreements are the ceiling of the floor times the list size. Raw, all-rateable, factor and range agreement are printed apart, and chance-corrected agreement (kappa) is printed beside raw agreement as a diagnostic that gates nothing. Every figure is printed as numerator over denominator with its Wilson interval; a zero denominator is undefined and insufficient. (P8.6)
- [Proposal] The agreement floor is 80% exact first-reader agreement after citation checks. Derivation: a scorer that reproduces one careful reader perfectly matches a reference made by the other only as often as the two readers agree, so below 80% reference noise alone could fail a scorer as good as a reader. It is a floor, not a claim that 80% is enough; it is not independent validation; and first-reader agreement is not the reliability of verified references. The owner confirms it once, after the development lane and before the pilot list is hashed, as a confirmations-record entry; development-lane evidence may inform it, pilot replies never. (P8.7)
- [Design] The ten pilot checks are: agreement (C1); severe splits, where a surviving two-level split is a definition failure (C2); disagreement causes, each recorded (C3); controls and falsification, by pairs and the citations behind every 2 (C4); blind cross-check (C5); leaks, which adds the third plant and the observed denied read ([P4.7](#evidence-isolation), [P4.8](#evidence-isolation)) (C6); coverage and unresolved share (C7); overall-reading gaps (C8); spread and separation (C9); and diagnostics (C10). Checks C2, C3, C4, C7, C8, C9 and C10 are carried unchanged. (P8.8)
- [Design] The blind cross-check (C5) compares the auditor's sealed direct level with the sealed reference level over every audited case ([P7.23](#reference-verification)), judged by the frozen audit agreement criterion. In the pilot the reference level is the pilot reference of [P7.21](#reference-verification), because no reference can be verified before the pilot gate has read. (P8.9)
- [Unverified] The audit agreement criterion is an owned blocker (blocker B21: the owner with the statistics reviewer duty). It has no value now and is never the old human percentage renamed; it also states how the one-direction pattern is judged. Without a frozen criterion the blind cross-check cannot pass and nothing certifies. (P8.10)
- [Rule] Without confirmed settings the pilot is exploratory. Insufficient is not a pass. Surviving two-level splits, unexplained disagreements, broken isolation or inconsistent controls fail the method; a failure gives a new method version, tested on development cases not used to make the revision. Insufficient evidence means more cases, not a revision; more cases means a new pilot list, hashed before its readings and read once, and an earlier insufficient list is reported beside it and never merged into it, and a new list holds only cases that were on no earlier pilot list. There is no scale-up after a failure or an insufficient result. (P8.11)
- [Rule] A pilot pass is provisional, and every reference verified after the pilot pass, including every reference of the first scale batch itself, stays provisional until that batch has passed every applicable pilot check. The first scale batch is a new list of cases, hashed before its readings and read under the same pilot checks and the same confirmed settings, with its size, interval and false-pass chance at that size recorded before hashing (coverage, not quota). Reading it does not by itself lift provisional status: an insufficient, incomplete or ungraded result is not a pass and leaves every dependent reference provisional and out of any final set. If it fails, every provisional reference loses verified status, the pilot gate is reported failed, and nothing built on it enters a final set. (P8.12)
- [Computed] With 12 cases and an 80% floor, 10 of 12 is the smallest passing count; its Wilson 95% interval is [0.552, 0.953]. The interval is descriptive, never a pass mark. A method whose true agreement is 70% (a provisional planning assumption) passes this 10-of-12 gate 25.28% of the time, so a list of 12 cannot tell a 70% method from a 90% one. (P8.13)

**The single-hard-aspect boundary test.**

- [Design] Set O holds development cases with exactly one answer at 2 that meet every condition of [P7.18](#reference-verification) except the `boundary-provisional` mark; set M holds verified development cases with two or more. Both come from the pilot or from the targeted boundary contrasts of [P8.20](#pilot-boundaries). Set O must include a single 2 that is a proof or interdependence with its cause known, and one matched pair of an O case and an M case. (P8.14)
- [Design] Each case has two computed levels: the level rule of [P5.9](#difficulty-reference) and the shadow rule, where the highest anchor decides. (P8.15)
- [Rule] The independent measure is the blind auditor's direct whole-case level, sealed before any factor answer, formula, recommendation or dispute is shown. The readers' agreement is not used, because both read under the rule being tested. (P8.16)
- [Design] The reading is a one-sided sign test over non-tied cases, that is, cases where the audit matches exactly one of the two computed levels. (P8.17)
- [Computed] At least 5 non-tied cases are needed to reach 0.05: 0.5^5 = 0.03125, while 4 give 0.0625. Fewer is insufficient. (P8.18)
- [Rule] The boundary test's tested claim is "rule supported", one-sided at 0.05, read only with at least 5 non-tied cases (Computed); with 5 to 7 non-tied cases only a unanimous result supports the rule. The number of non-tied cases at which the test is read is fixed by the statistics reviewer duty, at 5 or more, and hashed before any audit judgment of sets O and M is compared with the two computed levels, and the stage-start script of [P2.6](#decisions-versions) compares that hash with the count, so a later edit of the count stops the test; until that number is reached a script reports only the count of non-tied cases, never their direction, and then the direction is opened once. A unanimous result the other way is a revision trigger, never a significance claim. Any other result leaves the `boundary-provisional` mark in place for that method version, and the test is not read again on a grown set; only a new method version gets a new reading, on cases whose direction was never opened. (P8.19)
- [Rule] Only a result that supports the rule ([P8.19](#pilot-boundaries)) lifts the `boundary-provisional` mark and clears blocker B13. A unanimous result the other way is a revision trigger, never a cleared prerequisite: it gives a new method version and a new pilot. An insufficient result, or any other result, leaves the mark in place. While the mark stays, every case with exactly one answer at 2 stays provisional: it is not a verified reference ([P7.18](#reference-verification)), it never certifies, and the final set cannot freeze. The boundary test stops only the final freeze and the verification of those cases. It never stops scale reference building, which goes on with those cases kept provisional, and it never stops the targeted boundary contrasts: small, purpose-built development cases that sets O and M need, which are ordinary development work needing only passed pilot checks. (P8.20)
- [Computed] Of the 81 patterns, 32 have exactly one answer at 2 (the upper boundary) and 4 have exactly one answer at 1 and the rest at 0 (the lower boundary). The lower boundary is reported in a lower-contrast development report that gates nothing. (P8.21)

## Part C. Compare scorers on development cases (issues 991, 993, 994, 995)

Sections in this part: [9. Controlled development comparisons](#development-comparisons); [10. Resource measures, selection and the lock](#measurement-selection).

<a id="development-comparisons"></a>

### 9. Controlled development comparisons (New)

Why this section exists: the tier file (`src/superclaude/cli/review/data/review-tiers.default.json`) lists `muse-ember-1.1` in tier 4 and review seat 5c, lists `muse-ember-1.0` only in its name map and class map, and maps one tier alias to several models (repository code); this shows that a comparison could name a model no route serves, or credit a model that did not run.

**Who reads what: the issue interfaces.**

- [Design] Later issues consume stable records, not another issue's internal runner or private directory layout. Each issue's input contract and output boundary: (P9.1)

| Issue and plain meaning | Input contract | Output and boundary | Reads first |
|---|---|---|---|
| 1548, verified reference construction | Approved versioned protocol and saved evidence | Pilot results, sealed references and safe manifests; no predictor comparison | Sections [3](#pool-scope) to [8](#pilot-boundaries), [14](#numbers-blockers) |
| 991, reproducible counts comparison | Verified development references plus the later predictor definition | Count-only diagnostic and extraction failures; no inference and no separate final test | [9](#development-comparisons), [12](#reuse-limits) |
| 993, single-reader and reader-count comparison | The same development contract and the preselected strong control | Safe unchanged raw replies, identity evidence and individual results for controlled replay | [6](#delivery-attempts), [9](#development-comparisons), [10](#measurement-selection) |
| 994, structured-service comparison | The same development contract plus Jev qualification | Separate precision evidence and results, or an unavailable disposition; no fallback values | [6](#delivery-attempts), [9](#development-comparisons) |
| 995, combination comparison and candidate recommendation | The outcomes of 991, 993 and 994, including unavailable outcomes | Both extra comparisons, selection evidence and one proposed locked candidate; not the final confirmation | [9](#development-comparisons), [10](#measurement-selection), [11](#final-confirmation) |

- [Rule] Issues 991, 993 and 994 are parallel studies, not a chain. All of them wait for verified development references and the predictor design; issue 995 waits for their outcomes, including unavailable ones, not for successful service access. (P9.2)
- [Rule] The final confirmation is a later, separate step with one locked candidate. No study issue gets its own final test. (P9.3)

**Ground rules.**

- [Rule] Comparisons use development cases only, after the verified set of issue 1548 and the new predictor design exist; no final case is ever read. A comparison is an experiment, never a default or a per-issue practice. (P9.4)
- [Unverified] Compared scorers answer per factor on a compatible factor set (compatible factor meanings, answers and versions). Factor rules are "not applicable" to methods without factor outputs and are never emulated. Predictor factors are not assumed to equal the four reference questions. Who checks: the comparison leads, before the first run (blocker B10). (P9.5)
- [Rule] Fixed in a hashed manifest before any run: the inputs, questions, rules, support tests, severe warnings, reader assignments and rotation, deadlines, repeats and the no-retry policy. The whole comparison is repeated equally for each case, and failures are kept. (P9.6)

**The five methods and the script diagnostic.**

- [Design] Five scoring methods are compared: **single** (one reader answers every question); **parallel** (three isolated readers and a combining rule); **adaptive pair** (two readers, and a third only when triggered); **specialists** (each reader owns a question group); and **challenge** (three sealed first answers, then a final decision, either blind or after one challenge step). A **script diagnostic** runs beside them: it answers every judgment question "no", offline, with no network and no model, only to show what judgment adds; it is never a fallback for missing evidence and never a qualifying method. (P9.7)
- [Design] They are compared in an isolation sequence that changes one thing at a time. The calls and sequential waits are Computed structural counts from the assigned readers and rounds, not measurements. (P9.8)

| Step | Compares | Isolates | Calls / sequential waits |
|---|---|---|---|
| Script diagnostic | Every judgment question answered "no", offline, no model | What judgment adds | 0 / 0 |
| Singles | The strong control; each other single model in tier 4 of the tier file, alone; earlier single-model results, kept identifiable by their recorded served ids; each with and without script facts where eligible | Reader strength | 1 / 1 |
| Count | One preassigned reading against three isolated readings of the same model, under one combining rule | Number of readers | 1 / 1 against 3 / 1 |
| Diversity | The same-model triple against a triple of three distinct models from the frozen single-model list, same rule | Model diversity | 3 / 1 |
| Combining | Identical saved triples under the three combining rules below | Factor voting against level voting, and withholding | Replay of saved replies |
| Adaptive pair | Each of the three starting pairs; a third reader on any split against only on a decisive split | Escalation | 2 to 3 / 1 to 2 |
| Specialists | Specialists against two generalists using identical models and full evidence, then with assignments swapped | Role against model | Usually 2 / 1 |
| Blind final decision and challenge | On matched disputes: a blind final decision, and a final decision after one challenge step, each against the original triple | Argument against fresh judgment | Blind final 3 to 4 / 1 to 2; challenge 3 to 7 / 1 to 3 |

- [Design] Required replies when judgment is needed: script 0; single 1; parallel 3; adaptive pair 2, plus 1 only when triggered, and that third reader receives the full current question set; two specialists 2 (1 if only one question group changes); blind final decision 3, plus 1 per decisive dispute; challenge 3, plus up to 3 challenge responses and 1 final. Extra specialist rechecks are counted separately. (P9.9)
- [Rule] When no judgment is needed, every method makes zero model calls and zero replies, and every check still runs. (P9.10)
- [Rule] Repeating one model is not several models and not several study repeats. (P9.11)
- [Rule] A method's combining rule applies only when every reply the method requires for that case is present and valid. If any required reply is missing or invalid, the method gives no level for that case, which is an invalid prediction and a miss; no rule falls back to a majority of the remaining replies. An adaptive pair whose starting reply is invalid gives no level and does not call its third reader. Served-identity checks apply to each call that was made. A case the locked method settles with zero model calls, by its own locked rule, is judged by the method's other checks; a call that was never made is never counted as an invalid call. The reused per-call validity rules are in `src/superclaude/cli/review/decide/eval/evidence.py`. (P9.12)

**When the costly tests run.**

- [Computed] 5 non-tied cases is the floor of a one-sided sign test at 0.05 ([P8.18](#pilot-boundaries)). (P9.13)
- [Design] It is used as the run trigger: specialists run only when at least 5 development cases show the strong control's verified error in the same question group; the blind final decision and the challenge run only when at least 5 matched decisive disputes exist. The owner may replace the trigger before the comparison manifest is hashed. (P9.14)
- [Design] Further frequency or persistence conditions are frozen after the development replay and before any result is read. (P9.15)
- [Rule] After a run, the number of non-tied cases is printed. Below 5, the test is reported "insufficient" if it ran and "untested" if it did not; never "ineffective". (P9.16)

**Combining rules.**

- [Design] Three combining rules are applied to identical triples: withhold on any judged-factor disagreement; per-factor majority (at least two identical scores per factor, then calculate the level once); per-reader level majority (at least two identical levels). Three different values give no level. (P9.17)
- [Design] Illustration, not a formula: if either of two flags means Medium, the votes (yes, no), (no, yes) and (no, no) give Simple by factor and Medium by level. It shows that the rules diverge, not which is right. (P9.18)
- [Rule] Support and joint-alternative checks run before and after every rule, even on unanimous answers. A supported severe warning cannot be outvoted. (P9.19)

**Same-method claim.**

- [Rule] Each method and repeat keeps its own filing state, keyed by repository, issue, filing revision, rules version, method, combining rule, reader assignment and repeat. Another method's state is never imported. Only unchanged raw replies are reused; an uncalled third reader has no vote; only factors with changed evidence are asked again; and the whole result is rechecked even with zero calls. (P9.20)
- [Rule] Missing or incompatible filing state blocks the claim instead of authorizing a fresh full score. Old uncertainty is kept on unrelated changes, and all joint alternatives are rechecked after count-only updates. (P9.21)

**The two extra comparisons.**

- [Rule] Adaptive against parallel: for each starting pair and trigger, at each stage, compare settled factor values and usable levels with three-way factor voting on the same saved replies. Record changes in settlement, level or availability even when the final words match. Check the saved third reply apart for lost warnings (unknown if unavailable). Never supply a skipped vote. Replay cannot measure live delay or independence. (P9.22)
- [Rule] Final decision against stopping: on each matched dispute, the fixed rule applied to the three sealed first answers is the baseline. The blind final decision and the challenge-informed final decision are each compared with it, counting wrong-to-right and right-to-wrong changes per treatment against independent references; non-decisions and reasons are kept. The difference between the two treatments alone cannot show that either beats stopping. (P9.23)
- [Rule] On matched disputes, the original triple is kept, and the same final model is compared in a fresh evidence-only context and in an argument-informed context, with one anonymous, randomized challenge step and unchanged evidence. Both treatments may choose any allowed score under identical support and abstention rules. (P9.24)
- [Rule] A dissent is credited only with independent evidence for that factor; a verified level alone cannot settle a factor dispute. (P9.25)

**Routes and identity.**

- [Rule] Scripted or headless inference is used only where shown valuable and the best route. Each comparison names its route. An unavailable route makes that method "unavailable" with a reason; there is no hidden fallback or substitution. (P9.26)
- [Design] Routes: reference roles use helper agents delegated under human oversight; named-model comparisons need a route with per-call served-model evidence; the script runs offline; Jev uses its own service route. (P9.27)
- [Design] The only version of that model line compared is `muse-ember-1.1`, the only one in any tier list (tier 4 and review seat 5c). `muse-ember-1.0` is in the tier file's name map and class map but in no tier list, and is reported unavailable for comparison. A requested alias fixes neither the model nor the vendor, and a substituted identity invalidates the comparison. The tier file is cited by its path, not by line numbers, which move. (P9.28)
- [Design] The comparison lead of issue 993 freezes the exact single-model list from tier 4 at the run's commit, and records the served ids of every call. (P9.29)
- [Rule] No figure, report or claim says "different family" or "family diversity" until "model family" has its own frozen definition in the confirmations record (blocker B18). The tier file's class map is not that definition: it puts four model lines from one vendor in four separate classes, so it does not describe vendor lineage. Until a definition is frozen, every predictor and reference reader pair is treated as possibly sharing a family. (P9.30)

**Jev, qualified separately.**

- [Rule] Jev is a separate candidate on typed questions only, not a chat reader or panel member, and it stays off by default. (P9.31)
- [Rule] Before any live comparison, its route and identity are checked first, then: public inputs only, the current route, independent identity evidence, a supported question format, keys never exposed. A failed check gives "unqualified" with its reason. (P9.32)
- [Rule] Jev has its own precision rule: precision is exact supported settled answers over settled questions with independent factor evidence only, reported with coverage, every excluded case, severe errors and the pass or fail of the preset rule. It never depends on another model winning. (P9.33)
- [Design] The settlement rule, the uncertainty and the calibration are reported with the precision. (P9.34)
- [Unverified] The precision bar cannot be derived from saved data. The owner sets it before any Jev result is read, as a confirmations-record entry (blocker B11). The Jev operations guide in this repository gives a gate requirement, not approved numbers. (P9.35)
- [Rule] Jev also reports exact-level hits, like every other method. (P9.36)

<a id="measurement-selection"></a>

### 10. Resource measures, selection and the lock (New)

Why this section exists: the tier file states that named requests are not pins and that scoring stops as invalid for an unserved, substituted or unknown served identity (repository code), and no saved data yet gives the strong control's own repeat noise; together they show that a selection could reward noise, or credit a model that did not run, unless the margin and the locked identity are fixed before any result is read.

**Resource measures.**

- [Design] Each call records: input tokens including repeated evidence; cache reads and cache writes, apart; output tokens including reported reasoning, without double counting; its wait group; start and end; and its status ([P6.6](#delivery-attempts)). Failed calls and escalations are included. Simulated savings are labelled simulated. (P10.1)
- [Design] Elapsed time runs from preparation through the slowest reply of each sequential group and the final checks. (P10.2)
- [Design] Reported per method and point: typical, high and total tokens; delay; calls per usable answer; incremental tokens per net correction (wrong-to-right minus right-to-wrong against the strong control); and conditional against always-on use at the observed dispute rate. Parallel calls cut waits, not tokens. (P10.3)
- [Rule] Unavailable usage is recorded as unavailable, never as zero. Incremental tokens per net correction is undefined when corrections do not exceed regressions. Simulated replay savings stay apart from live measurements. (P10.4)
- [Rule] No dollar or token ceiling and no spending approval gate. Tokens and time are comparison metrics only. Privacy, identity, approval and safety checks stay. (P10.5)

**Scoring and selection.**

- [Design] An exact level match scores 1 and anything else scores 0. Scheduled repeats are averaged within each case, then cases within each point. The report gives stability, coverage, withheld and invalid replies, severe underestimates (Complex called Simple), supported warnings, and corrections and regressions against the same strong control, all with denominators. Coverage is the usable predictions over the assigned eligible cases, and the withheld, invalid, missing, timeout and severe-underestimate shares use that same fixed population, with their causes kept apart. (P10.6)
- [Rule] A predicted Trivial is an invalid prediction and scores 0 in development scoring, as at every point ([P5.11](#difficulty-reference)). (P10.7)
- [Rule] Extra readers advance only if, at both points, they beat the strong control by more than the margin, correct more cases than they break, add no severe miss, and stay within the withholding limit. Only fully checked, non-diagnostic methods advance. (P10.8)

**The margin and the withholding limit.**

- [Design] Margin rule: at each point, the half-width of the 95% paired interval (resampling whole work groups) of the difference between two full repeats of the strong control on the same development cases; that is, its own noise. Withholding rule: at each point, the strong control's own withheld share in that replay. (P10.9)
- [Design] Order: the replay of the strong control alone runs first; the margin and the limit are computed, frozen and hashed; only then is any candidate result opened. The values are a blocker until then (blocker B9). (P10.10)
- [Rule] The statistics reviewer duty specifies the paired-uncertainty calculation and verifies both derived values. The values are frozen and hashed before any candidate result is opened, as a confirmations-record entry, and an independent session checks the hash. The margin is never defined as the difference between a candidate and the strong control. (P10.11)
- [Computed] A paired repeat difference needs at least 2 full repeats of the strong control. (P10.12)
- [Unverified] The repeat count above that floor is a named blocker for the comparison leads (blocker B22), cleared before the first scored development dispatch. (P10.13)
- [Design] The margin is the half-width of the paired interval of two single full repeats of the strong control. Selection compares scores averaged over the scheduled repeats. The margin is computed from single repeats, so it does not reflect the averaging, and it does not include how a candidate and the strong control differ from case to case. It can therefore be larger or smaller than the real uncertainty of a difference between two methods, and this document claims no direction. This document never calls the margin the noise of the compared scores. The statistics reviewer duty's frozen calculation states which repeats of the strong control set the margin and whether the same repeats also form its own score. (P10.14)
- [Rule] The comparison report prints the number of configurations compared against the strong control. Selection is a development choice: beating the margin is not evidence of a real improvement over the strong control, and the final confirmation tests only whether the one locked candidate reaches the 80% exact bar at each point, not whether it is better than the strong control. (P10.15)

**Ties and the lock.**

- [Design] Tie rule: on parity, prefer fewer required replies, then fewer tokens, then less delay. The qualifying strong control wins parity. (P10.16)
- [Rule] If no extra-reader method qualifies, the strong control is the candidate if it passed every check; if it did not, nothing is locked and work returns to development. (P10.17)
- [Rule] Exactly one candidate is locked by hash before the confirmation: its method, the concrete served model id of every reader seat, its combining rule, triggers, route, versions and claim-update behaviour. There is no swap afterwards. The lock enables no production panel and lets no caller choose experimental methods. (P10.18)
- [Rule] The lock records, with the candidate, the concrete served model id of every reader seat in the method (never an alias), together with the route, versions, combining rule, triggers and claim-update behaviour. The final run checks each call against it ([P11.19](#final-confirmation)). (P10.19)

## Part D. Confirm once

Sections in this part: [11. One untouched final confirmation](#final-confirmation).

<a id="final-confirmation"></a>

### 11. One untouched final confirmation (Carried)

Why this section exists: with 12 final cases, a method whose true exact rate is 70% passes an 80% bar 25.28% of the time, and the smallest size at which that false-pass chance is at most 5% while a true-90% method passes at least 80% of the time is 49 cases needing 40 hits (Computed, under the provisional planning assumptions of [section 2](#decisions-versions)); a small final set cannot confirm anything.

**What is confirmed, and how it is counted.**

- [Rule] One locked candidate runs on untouched work groups. References are sealed before predictions. Filing and claim are tested separately, and each needs at least 80% exact matches over all assigned eligible cases at that point. There is no pooling, rounding up, waiver, retry, second score, candidate swap, tuning on confirmation cases, or weaker fallback. A changed model, context or route does not inherit a result. (P11.1)
- [Design] At each point: N is every assigned eligible case, including unresolved, group-only and no-reference-at-that-point cases (cases that are not eligible at that point, namely ineligible cases, no-work cases and, at claim, never-claimed issues, are decided before the split and listed apart, [P3.14](#pool-scope)); V is the cases in N with a verified reference, and counts only references that can earn a hit, so an assisted case is in N but not in V; X is the exact hits on those verified references. (P11.2)
- [Rule] The final confirmation makes exactly one scheduled prediction per case per point with the locked method, so X is a whole count of exact hits. Repeats used in selection are not carried into the final run, and no best-of-repeats score exists. Readers inside a multi-reader method are parts of that one prediction, not repeats. (P11.3)
- [Design] Three figures are printed at each point: (a) X over V, the verified-subset figure; (b) X over N, the only certifying figure; (c) the range upper bound, X plus the cases without a verified reference whose valid predicted level lies inside their recorded range, over N. Figure (c) is an upper bound only, not a result; it is disclosure only and is never used for a decision. No figure other than (b) is called a pass, an accuracy or a hit count, and cases without a verified reference never add to a hit count. (P11.4)
- [Rule] Unknown references stay in N and cannot earn hits. Invalid, missing or withheld predictions miss. A filing failure that blocks an eligible claim is a miss at both points, and the claim denominator keeps the case. (P11.5)
- [Rule] A predicted Trivial is an invalid prediction and a miss at each point ([P5.11](#difficulty-reference), counterexample [P5.12](#difficulty-reference)). The legacy mapping diagnostic, if printed, sits beside figures (a) to (c), never inside them, and is never used for selection, the margin test, the lock or the final result. (P11.6)

**Worked arithmetic.**

- [Computed] 12 assigned eligible cases, 10 of them with a verified reference, and 8 exact hits: figure (a) is 8/10, and figure (b) is 8/12 = 66.7%, which is not a pass (10 of 12 hits were needed). At filing 9/10 and at claim 7/10 fails, because claim is below 80% (8 of 10 hits were needed); pooled it would read 16/20 = 80%, which is why pooling is banned. Required hits are the ceiling of 0.8 x N. (P11.7)
- [Computed] 10 eligible cases with one filing failure that blocks the claim give one miss at filing and one miss at claim, both over 10. (P11.8)
- [Rule] N, V and h are printed at each point, and a check confirms that X cannot exceed V. Low reference coverage is reported as "insufficient", not "failed". Any coverage figure is labelled a hypothetical illustration, never a gate. (P11.9)
- [Design] The consequence is stated, not relaxed: figure (b) can reach 80% only if at least 80% of N has a verified reference that the prediction matches. Many unresolved cases or unproven claim points can make certification impossible; that is reported as insufficient. (P11.10)

**Size of the final set.**

- [Rule] The frozen N at each point must itself pass the exact binomial check below; 49 is the smallest size that passes, not a floor above which every size passes. The full size table is in the [numbers register](#numbers-blockers). A manifest with a frozen N of 50 is refused at the freeze. (P11.11)
- [Rule] At each point, filing and claim, separately, the frozen N must pass two exact binomial checks, where the required hits h are the ceiling of 0.8 x N, computed as the integer (4N + 4) // 5. Check 1, at the eligibility freeze: a method whose true exact rate is 70% reaches h hits in N cases with chance at most 5%, and a method whose true exact rate is 90% reaches h with chance at least 80%. Check 2, when references are sealed and before any final prediction at either point is made or exposed: with V the sealed count of verified references at that point, a method right on 90% of verified cases reaches h hits among those V cases with chance at least 80%. Unverified cases always miss, so check 2 uses V, not N. The 70%, 90%, 5% and 80% values in both checks are provisional planning assumptions ([P2.17](#decisions-versions)). (P11.12)
- [Computed] Check 1 holds at N = 49, 53, 54, 57, 58 and 59 and at every N from 61 to 2000, and fails at 50, 51, 52, 55, 56, 60 and every N below 49. Check 2 needs V of at least 46 when N = 49, 50 when N = 53, 51 when N = 54, 53 when N = 57, 54 when N = 58, 55 when N = 59 and 56 when N = 61 (full table in the [register](#numbers-blockers)). Filing N and claim N differ, because never-claimed issues are listed apart at claim, so one set of work groups can pass at one point and fail at the other; each point is checked on its own N. (P11.13)
- [Rule] When a check fails at a point, and before any final prediction at either point is made or exposed, the custodian extends the set by whole work groups drawn from the reserve ([P3.22](#pool-scope)) by a seeded random rule hashed with the eligibility rule. Extension happens only before the filing run. The added groups go through the full reference route, and both checks are computed again, at both points, on the new N and V. No assigned eligible case ever leaves N ([P3.14](#pool-scope)), and no group is chosen by looking at its content. If the reserve runs out before both checks pass, that point is reported insufficient before predictions and [P11.25](#final-confirmation) applies. After the final freeze, the two planning points and the confirmed minimum are never lowered; the 80% bar is never lowered at any time; and no narrower pass is ever reported. A figure computed under a random-coverage model may appear only as a labelled planning illustration. (P11.14)
- [Rule] The size checks assume independent cases. Related issues are not independent merely because they have separate numbers. Uncertainty figures resample whole work groups, no adjusted minimum is invented, and 49 linked issues alone do not clear adequacy. (P11.15)
- [Rule] Cases in one work group may be linked, and linked cases raise the false-pass chance. Before the final freeze, and before any final prediction at either point is made or exposed, the statistics reviewer duty computes both checks again at each point with the actual work-group sizes, under a within-group dependence model whose estimate comes only from development-lane scored results grouped by work group, by an estimation method frozen in the confirmations record before any development-lane scored result it will use is opened (blocker B17); results opened before that entry are never used for the estimate. Check 2 uses the sealed verified count within each actual work group. The frozen method states whether a point estimate or an upper bound is used and why, and how estimation uncertainty is treated; insufficient supporting evidence blocks the final freeze at both points rather than defaulting to independence. If either check fails under that estimate, the consequence of [P11.14](#final-confirmation) applies unchanged: extend by whole work groups and compute again, or report that point insufficient before predictions. Until the estimation method is frozen and both checks pass under it, the final freeze does not happen and nothing certifies. Treating each whole work group as one counting unit is not used as a safe bound, because it is not one ([register](#numbers-blockers)). (P11.16)
- [Rule] Below the frozen minimum, or when a check fails and the reserve cannot fix it, the result is insufficient and never certified. A descriptive report of figures is never a claim, and no narrower claim is ever made. The owner may confirm or replace the minimum only before the final freeze, as [P2.17](#decisions-versions) allows. (P11.17)

**Audit and identity before the final read.**

- [Rule] After the references and the audit judgments of both points are sealed, and before any final prediction at either point is made or exposed, one recorded custodian step, named in the [freeze-dependency table](#numbers-blockers), compares the sealed audit judgments with the sealed references at each point against the frozen audit agreement criterion (blocker B21). If the criterion fails at a point, that point is reported insufficient before predictions and [P11.25](#final-confirmation) applies. This step opens no prediction. The recount after grading stays for later corrections and can only remove a pass. (P11.18)
- [Rule] In the final confirmation every call is checked by script against the existing scored-call validity rules (`src/superclaude/cli/review/decide/eval/evidence.py`: status served, gateway proof, exactly one served-model log line, served model equal to the requested model), with the requested model set to the locked id ([P10.19](#measurement-selection)). A call whose served model is unknown, an alias, or different from the locked id is invalid, and its case is a miss at that point. A planted call served by a substituted model must fail this check. (P11.19)
- [Unverified] Whether the route chosen for the candidate yields gateway proof for each call. Until that is shown on that route, the candidate cannot be locked or confirmed (blocker B20). (P11.20)
- [Rule] Every certification figure prints, at each point, the concrete served model ids of the locked predictor's calls and of the readers and auditor whose references it is graded against, followed by this sentence: "The predictor may share a model family with the reference readers or the auditor. A misreading they share counts as a hit, so this figure measures agreement with verified AI references, not accuracy against the truth." The one-direction audit pattern is printed beside every figure ([P7.24](#reference-verification)). (P11.21)

**The constant-answer check.**

- [Rule] Before any final prediction at either point, the custodian checks at each point whether answering the most common sealed reference level for every case would itself reach h. If it would, the set cannot discriminate: it is insufficient at that point and cannot certify there, and [P11.25](#final-confirmation) applies. No print-only or reporting-only exception exists, because empty, thin, exposed or non-discriminating evidence cannot certify. (P11.22)
- [Rule] The preflight level and its counts, including the share of the most common level, stay in the custodian's private store and are never visible to predictors until grading. This document says only that the custodian runs the check before predictions and what the custodian does when it fails. No worked example or register row prints the most common level, or its share, for a real set. (P11.23)

**Both points are checked before any final prediction.**

- [Rule] Every extension of the set, every adequacy check (the two size checks of [P11.12](#final-confirmation), the dependence recheck of [P11.16](#final-confirmation) and the constant-answer check of [P11.22](#final-confirmation)) and every audit check ([P11.18](#final-confirmation)) is completed for both points, filing and claim, before any final prediction is made or exposed at either point. Cases are never added after a filing run, because the claim run needs the same locked filing result. Each dependent step verifies fingerprints and upstream clearance ([freeze-dependency table](#numbers-blockers)). (P11.24)
- [Rule] If any pre-prediction check fails at either point (a size check after the reserve is used up, the dependence recheck, the audit agreement step or the constant-answer check), no final read opens at either point, and nothing certifies at either point: the claim run needs the locked filing result, and a read that cannot certify would spend the once-only set. Check outcomes and figures are reported per point, never pooled; a failed constant-answer check is reported only as insufficient at that point, never with the most common level, its count or its share ([P11.23](#final-confirmation)). (P11.25)

**Running and grading once.**

- [Rule] The final set is released once, to the offline grader, after every run ends. A score-once guard stops a second score. An interrupted saved result is reconciled once without another call; open or ambiguous calls block scoring rather than trigger a dispatch. A method change after final answers exist voids the set. (P11.26)
- [Rule] A gateway or route outage during the final confirmation makes the affected calls failed and their cases misses. The outage is recorded, the confirmation's result stands as computed, and the same final set is never run again. A new confirmation needs fresh work groups and a new hashed manifest. Every confirmation that was run for a candidate, including one cut short by an outage or voided, is reported with its result beside any later one, and every certification figure prints how many confirmations were run before it; a later confirmation never replaces or hides an earlier one. (P11.27)
- [Rule] Grading uses only references sealed before predictions. A later decisive correction gives a new reference version; the original grade is kept, and a recount treats every corrected case as a miss. If the pass decision changes, the confirmation is void. An audit failure or a correction can remove a pass, never create one. (P11.28)
- [Computed] 100 references and 81 hits, then two later corrections on hit cases, give 79 of 100, below the required 80, so the confirmation is void; a new confirmation needs fresh work groups. (P11.29)
- [Design] The report also gives, at each point: breakdowns by reference level, by kind of work (code, knowledge) and by mark (`boundary-provisional`, `window-bounded`, `group-rated`, `all-zero`); underestimates and overestimates apart; severe underestimates; withheld and invalid predictions; uncertainty by resampling whole work groups; the filing month; the creation-point reference yield; and, after grading only, the exact rate of the constant commonest-level answer. (P11.30)

## Part E. Reference

Sections in this part: [12. Reuse decisions and limits](#reuse-limits); [13. Failures and how each is detected](#failures-detection); [14. Numbers register, blockers and freeze dependencies](#numbers-blockers); [15. Decision log and what this design did not check](#decision-log); [16. Acceptance coverage and review checks](#acceptance-coverage).

<a id="reuse-limits"></a>

### 12. Reuse decisions and limits (New)

- [Design] Each existing tool has one disposition, a reason and the condition that must hold before it is relied on: (P12.1)

| Tool | Disposition | Reason and condition |
|---|---|---|
| Decide request contract (`src/superclaude/cli/review/decide/contract.py`, `FORBIDDEN_FIELDS`) | Change | Reuse the closed forbidden-field list and strict parsing unchanged; the complexity code keeps its own extended list with the Complexity field, depth, hours, size letter, route, prior band, recommendations and assisted rulings, and Decide's list is not edited ([P6.12](#delivery-attempts)) |
| Decide evaluation freeze (hash freeze with keyed private values) | Keep the pattern | Unverified that it accepts complexity artefacts; a dependency-boundary test in issue 1548 checks it (blocker B5) |
| Decide evaluation leak checks (six-word audit, private-root and staged-content guards) | Keep | The six-word audit flags copying and cannot prove isolation |
| Decide evaluation case loading (only named functions open private keys) | Keep the pattern | One custodian step opens sealed references |
| Decide evaluation case-audit reader | Change | Reuse the structure, not the prompts; the complexity audit asks a different question |
| Decide evaluation served-model evidence and call rows | Keep for comparisons | Unverified for helper agents; the existing scored-call detector rejects transcript-only proof |
| Decide evaluation score-once and interrupted-call guards; its statistics | Keep the guards; do not reuse the formulas | The statistics answer Decide's own question, not these metrics |
| Decide evaluation runner supervisor | Do not reuse for scored or reference calls | It runs a retryable failed call again after 60 s and 300 s with identical inputs, and relaunches an attempt that stopped before any reply ([P6.11](#delivery-attempts)); this conflicts with the no-retry rule. It is used in a scored or reference path only if that use is separately authorized and both tests of [P6.12](#delivery-attempts) pass. No product-code change is asked for |
| Strict citation check (`check_finding_citations(..., hard_fail=True)` in `src/superclaude/cli/review/findings.py`) | Change | It proves that a cited file span exists, not that it supports the claim; it needs an adapter for dated records and pull request diffs (blocker B7); its format limits are disclosed, and genuine quotes rejected only for format are counted apart |
| CLI evaluation runner (`src/superclaude/cli/eval/`) | Keep, limited | Its retry default is zero and its retry-once policy is opt-in; that policy is never set. It drives terminal sessions, not structured reader assignments |
| Issue 920 (multi-run model-combination evaluations) | Separate runner | Compatible records (study id, case id, call row); no shared harness required; its cost field is a reported metric, never a gate |
| Issue 1158 (evaluation tooling for the skill pipeline) | Separate runner | The same record compatibility; checked before anything new is built |
| Facts reader script | Keep | Side facts and selection filters only, never a rater; the builder records its path when it verifies this row |

- [Rule] No spending gate exists, so no budget reservation is ever borrowed from an existing tool, and no restart permission is ever borrowed, because no retry exists ([P6.8](#delivery-attempts)). Privacy, identity, approval and safety checks are kept wherever existing tools are reused, and no approval is borrowed from another step. No prompt, answer pool, decision formula or writer-safety assumption is borrowed without an explicit, justified disposition and a boundary proof. (P12.2)
- [Unverified] Each disposition, and each code fact this document cites (the supervisor's relaunch paths and delays; the tier membership of `muse-ember-1.1` and `muse-ember-1.0`), was read at commit f7c196369. The builder of issue 1548 re-reads each one before relying on it. (P12.3)
- [Rule] The retry conflict, in one place: the Decide supervisor retries by design, and this protocol forbids retries. The conflict is resolved by keeping the supervisor out of every scored and reference path unless that use is separately authorized and proven not to retry ([P6.12](#delivery-attempts)). No product-code change is asked for, and no retry exists at confirmation. (P12.4)

<a id="failures-detection"></a>

### 13. Failures and how each is detected (Carried)

- [Design] Every failure mode has an effect, a detection check that someone can run, a response, and the stage it stops. Planted tests are part of the detection checks. (P13.1)

| Failure mode | Effect | Detection check (runnable) | Response | Stage it stops |
|---|---|---|---|---|
| Both readers share a misreading | A wrong reference looks verified | The citation verifier opens shared citations too; the audit is sealed first; the one-direction pattern (readers agree, audit differs) is printed by direction | Revise anchors on development evidence, or, on the owner's decision recorded in the confirmations record, try another route on fresh development cases only; no different-family claim until blocker B18 clears; report AI agreement only | Certification, through the audit agreement criterion |
| An answer leaks to a reader | The reference is not independent | The three plants are caught; a planted answer file's read is observed denied on each route; canaries in every start-up channel; the recorded start-up context is scanned against the case list; six-word audit (flags copying only) | The packet is not released; a contaminated reading is kept as a complete attempt and never replaced, and its case is unresolved (contaminated or failed reading) ([P4.16](#evidence-isolation)); the route returns to Unverified | That reading; the route until it is qualified again |
| Filing text unproven or edited | Wrong evidence at a point | Source class recorded per case; history read in edit-time order; two sources agree; filing-reference count reported against the eligible count | Class `unproven`; no filing reference; the yield is disclosed | The filing reference of that case |
| Claim record edited in place | The claim cutoff cannot be dated | The timestamp check on saved claims (blocker B3) | Claim point `unproven`; claim certification blocked, never waived | Claim-point references |
| A silent retry re-scores a call | A hidden second attempt | The call log shows exactly one attempt row per scheduled call, and a second row for the same attempt fails the run; every reading matches a slot of an assignment manifest hashed before any reading of its case, so a reading added for a failed or contaminated slot fails the run ([P6.10](#delivery-attempts)); where the supervisor is used, a faulted-call test and a restart test ([P6.12](#delivery-attempts)) | The run fails; no result | The run |
| A pooled rate hides a point failure | A false pass | The report prints separate numerators and denominators per point; a planted 9/10 at filing with 7/10 at claim must fail | The claim failure stands | Certification |
| The denominator shrinks after predictions | An inflated rate | The printed N equals the hashed manifest N | The run is void | The run |
| An unknown reference earns a hit | Inflated hits | A planted unknown reference, tried under every possible prediction, must miss | Fix the scorer; the final set is never graded again; a new set is needed | Use of the scorer |
| A filing failure that blocks a claim is counted once | An inflated claim rate | A planted case must miss at both points, with the claim denominator unchanged | Fix the scorer | Use of the scorer |
| A predicted Trivial is credited | An invalid answer counted | A planted predicted Trivial must miss at both points | Fix the scorer | Use of the scorer |
| Claim state imported across methods, or a third vote invented in replay | Methods contaminated | The replay key contains the method; a planted import must fail; the vote count never exceeds the valid required replies | The comparison is void for that method | That comparison |
| A citation exists but does not support the claim | An unsupported 2 | A planted false-support citation (a real quote cited for the wrong point) must be rejected; the verifier's output has a "supports in context: yes or no" field | Recompute without the fact; unresolved (cross-level missing evidence) if the level changes | That reference |
| An edited confirmations entry | A setting changes silently | The stage-start script compares the stored entry hash with the entry text; a planted edited entry must stop the stage | The stage stops | The stage that needs the setting |
| A human-only rule, spending gate, pooling or weaker fallback returns through reused wording | Scope regression | Review check 4 of [section 16](#acceptance-coverage) | Rewrite the sentence | Review |
| Private material in the public file | Disclosure | Review checks 2, 3 and 5 of [section 16](#acceptance-coverage) | Remove it; scan again | Review |
| An assisted ruling is counted as independent | Overstated hits | Every ruling record carries `assisted`; assisted cases are not in V; figures with and without them are printed as disclosure only; assisted cases are never audit evidence | Recompute | Certification |
| Served identity unproven | A wrong model credited | Per-call requested, launched and served identity from independent evidence | Invalidate every comparison that needs distinct models; no diversity claim | That comparison |
| A substituted model serves a final call | A candidate certified that did not run | The per-call check of [P11.19](#final-confirmation); a planted call served by a substituted model must fail | The call is invalid and its case a miss | The candidate lock and the final confirmation, until blocker B20 clears |
| A constant answer reaches h | A non-discriminating set | The custodian's private preflight record shows that the check ran before any final prediction ([P11.22](#final-confirmation), [P11.23](#final-confirmation)) | Insufficient; cannot certify; no final read opens at either point | The final read |
| The final set is too small, or a size check fails | A weak method could pass | The manifest N is checked against the size table at the freeze, and a planted manifest with a frozen N of 50 is refused; check 2 is recomputed on the sealed V | Insufficient, never certified; extend from the reserve before any final prediction at either point, or stop ([P11.14](#final-confirmation)) | The final read |
| A post-grade correction rescues a pass | A pass created by an edit | Recount with corrected cases as misses; compare the decision | Void if the decision changed | Certification |
| An outage during the final run | Affected cases miss | The outage is recorded with the affected calls | The result stands as computed; the set is never run again; a new confirmation needs fresh work groups ([P11.27](#final-confirmation)) | The final run |
| Tokens or time used as a gate | A hidden spending cap | Selection text uses them only in the tie rule, between methods that already qualify | Rewrite | Review |
| A costly test run below its trigger, or silently skipped | A wasted run or a false "ineffective" | Trigger counts and non-tied counts are printed | Report "untested" or "insufficient"; never rerun to reach the trigger | That test |
| A role or route is unavailable | A method or the pilot cannot run | Recorded as unavailable with its reason | Recorded, not worked around; the pilot or method is reported insufficient or unavailable | That method or the pilot |
| Jev is unqualified | No Jev result | Its qualification checks ([P9.32](#development-comparisons)) | Reported as unqualified, never substituted | The Jev comparison |
| The strong control fails its checks | No safe baseline | Its own checks | Nothing is locked; work returns to development | The lock |

- [Rule] Each planted test in the table runs before the stage it guards and must give the stated result; a planted test that does not give it stops that stage. (P13.2)
- [Rule] Every case keeps an explicit disposition. Nothing resolves silently to a low level, and nothing leaves a denominator without a reported reason. (P13.3)

<a id="numbers-blockers"></a>

### 14. Numbers register, blockers and freeze dependencies (Replaced)

**Rules for numbers.**

- [Rule] Every quantity in this document (a count, rate, percentage, threshold, size, duration or probability) appears as a row of the numbers register below with a public source, a Computed derivation, a Proposal or Design label with its stated reason, or an Unverified label whose source is described in words; any other quantity is removed before review. A search-based scan at review lists every such quantity in the file and matches it to a register row (review check 7). No such scan exists in the repository yet; the build adds it, and until then the check at review of this document is a saved list of every number that a search of the file finds, each with the register row it matches, and the review does not pass without that list. Only three Unverified rows rest on a source described in words, with neither a public source nor a Computed derivation: the 30 preliminary cases, the leak-control result, and the pool counts. The other Unverified rows cite repository code by its path, which any reader can open. (P14.1)
- [Rule] Identifiers, version strings, issue numbers, tier and seat names, commit ids, command arguments and calendar dates are metadata, not quantities. (P14.2)

**Numbers register.** [Design] The single home of every derivation; other sections link here. A row labelled Public source quotes figures from a public page of this repository that any reader can open; it is the public-source class of [P14.1](#numbers-blockers), not one of the five statement labels. (P14.3)

| Number | Value | Label | Derivation or source | Who checks | Frozen when | Used in | What would change it |
|---|---|---|---|---|---|---|---|
| Exact bar per point | At least 80% exact, separately at filing and at claim | Rule | Issue 1547 acceptance criterion 6 | Owner | Already fixed | [P11.1](#final-confirmation) | Nothing in this protocol; it is the only approved threshold |
| Required hits h | Ceiling of 0.8 x N, as the integer (4N + 4) // 5; 8 at N = 10, 10 at N = 12, 40 at N = 49 | Computed | The bar applied to the frozen N with no rounding up; the integer form equals the exact ceiling for every N from 1 to 2000 | Grader | Per manifest | [P11.7](#final-confirmation), [P11.12](#final-confirmation) | Nothing |
| Final-set minimum per point | 49, needing 40 hits | Proposal | The smallest N that passes check 1 under the planning assumptions (size table below) | Owner; the statistics reviewer duty recomputes | Before the final freeze | [P2.15](#decisions-versions), [P11.11](#final-confirmation) | A replacement as [P2.17](#decisions-versions) allows |
| Planning assumptions | True exact rate 70% (clearly short) and 90% (clearly above); at most 5% false pass; at least 80% pass chance | Proposal (provisional, never an approved threshold) | Conventional error rates for a one-shot test, stated so every size can be recomputed | Owner | At approval, or by an entry before the final freeze | [P2.15](#decisions-versions), [P8.4](#pilot-boundaries), [P11.12](#final-confirmation) | A replacement as [P2.17](#decisions-versions) allows |
| Final-set sizes and smallest sealed V | The tables below | Computed | Exact binomial sums | Reviewer, offline | Per manifest | [P11.11](#final-confirmation) to [P11.14](#final-confirmation) | A change of planning assumptions |
| False pass at n = 12 | 25.28% for a true-70% method (a provisional planning assumption) | Computed | Binomial: 10 or more of 12 at p = 0.7 | Reviewer | Not applicable | [P8.13](#pilot-boundaries), [section 11](#final-confirmation) | Nothing |
| Wilson 95% interval for 10 of 12 | [0.552, 0.953] | Computed | Wilson score interval, z = 1.96 | Reviewer | Not applicable | [P8.13](#pilot-boundaries) | Nothing; never a pass mark |
| 95% intervals | 95% | Design | Conventional coverage for descriptive intervals and for the margin's paired interval | Reviewer | Already fixed | [P8.6](#pilot-boundaries), [P10.9](#measurement-selection) | Owner choice, as a new method version |
| Sign-test floor | 5 non-tied cases (0.5^5 = 0.03125; 4 give 0.0625) | Computed | One-sided exact sign test at 0.05; letting either direction win would double the error of a unanimous result at 5 cases to 0.0625 (2 x 0.5^5) | Reviewer | Not applicable | [P8.18](#pilot-boundaries), [P9.13](#development-comparisons), [DL-25](#decision-log) | A different significance convention |
| Unanimity range | With 5 to 7 non-tied cases only a unanimous result supports the rule | Computed | One dissent gives a one-sided chance of 6/32 = 0.1875 at 5 cases, 7/64 = 0.109 at 6 and 8/128 = 0.0625 at 7, all above 0.05; at 8 cases, 7 of 8 gives 9/256 = 0.035; a bare majority of 3 of 5 gives 0.5 | Reviewer | Not applicable | [P8.19](#pilot-boundaries) | A different significance convention |
| Significance convention | One-sided 0.05 | Design | Carried from the reviewed method | Reviewer | Already fixed | [P8.17](#pilot-boundaries) | Owner choice, as a new method version |
| Pilot agreement floor | 80% exact first-reader agreement after citation checks | Proposal | The consistency argument of [P8.7](#pilot-boundaries) | Owner | Once, after the development lane, before the pilot list is hashed | [P8.7](#pilot-boundaries) | Pilot evidence that the consistency argument does not hold |
| Audit agreement criterion | No value | Unverified (blocker B21) | Must be justified on its own; never the old human percentage renamed | Owner with the statistics reviewer duty | Before the pilot gate reads | [P8.10](#pilot-boundaries), [P11.18](#final-confirmation) | Its frozen definition |
| Audit coverage | Every verified reference, plus the pilot and boundary-test cases that P7.21 names | Design | Any sample size would be invented | Pilot report | Already fixed | [P2.18](#decisions-versions), [P7.21](#reference-verification) | A pilot showing full coverage infeasible makes it a blocker, never a guessed sample |
| Observation window | 14 x 24 hours | Proposal | No saved data supports or rejects it | Owner, who reads the sensitivity report before the final freeze | At approval | [P3.15](#pool-scope) | Aftermath in days 15 to 28 that changes levels or ranges |
| Sensitivity span | Days 15 to 28 | Design | A second window of equal length, to see what lands just after the first | Custodian | At approval | [P3.17](#pool-scope) | Nothing in this design |
| Costly-test trigger | At least 5 matched cases | Design (the 5 is the Computed sign-test floor) | The sign-test floor | Comparison lead of issue 995; the owner may replace it | Before the comparison manifest is hashed | [P2.19](#decisions-versions), [P9.14](#development-comparisons) | An owner replacement before the manifest hash |
| Improvement margin | Rule only | Design; the value is blocker B9 | The strong control's own paired repeat noise at each point | Statistics reviewer duty; an independent session checks the hash | After the control-only replay, before any candidate result | [P10.9](#measurement-selection) to [P10.11](#measurement-selection) | Nothing after the freeze |
| Withholding limit | Rule only | Design; the value is blocker B9 | The strong control's own withheld share at each point | As above | As above | [P10.9](#measurement-selection) | Nothing after the freeze |
| Control repeats | At least 2 full repeats | Computed | A paired difference needs two full repeats | Comparison leads | Before the first scored development dispatch | [P10.12](#measurement-selection) | Nothing; the count above it is blocker B22 |
| Calls and sequential waits per method | Script 0 / 0; single 1 / 1; parallel 3 / 1; adaptive pair 2 to 3 / 1 to 2; specialists usually 2 / 1; blind final decision 3 to 4 / 1 to 2; challenge 3 to 7 / 1 to 3 | Computed | Structural counts from assigned readers and sequential rounds, not measurements | Reviewer | Not applicable | [P9.8](#development-comparisons) | A change of method structure |
| Required replies per method | As listed in [P9.9](#development-comparisons) | Computed | Structural counts | Reviewer | Not applicable | [P9.9](#development-comparisons) | A change of method structure |
| Category counts | Four questions, three anchor values, three levels, seven packet parts, five trust tiers, five outcomes, six scope classes, eight unresolved reasons, ten pilot checks, eight pilot case types of which the first six are required for coverage, five methods, three combining rules, two points, two first readers, three leak plants, one scheduled citation query, one final read; 16 anchored sections of this page; score values 1 (a verified exact hit) and 0 (anything else) | Design | Each count follows a fully listed set of categories; none is a sample-size target. The 16 is the number of anchored section headings of this page, counted from the anchors themselves. The score values are not category counts: P10.6 defines them (1 for an exact level match, 0 for anything else) and P5.12, P10.7 and P11.5 apply the 0 to an invalid, missing or withheld prediction and to a case whose reference is unknown; this row changes no scoring rule | Reviewer | Already fixed | Throughout; score values: [P5.12](#difficulty-reference), [P10.6](#measurement-selection), [P10.7](#measurement-selection), [P11.5](#final-confirmation); section count: [DL-01](#decision-log) | A revision of the categories, as a new method version |
| Answer patterns | 81 without `No evidence`; 256 with it; 41% and 11% resolve with one and two `No evidence` answers | Computed | Enumeration under the level rule | Reviewer | Not applicable | [P5.8](#difficulty-reference) | A revised level rule |
| Boundary patterns | 32 with exactly one answer at 2; 4 with exactly one at 1 and the rest at 0 | Computed | Enumeration over the 81 | Reviewer | Not applicable | [P8.21](#pilot-boundaries) | A revised level rule |
| One-step property | 81 patterns, 0 violations | Computed | Enumeration | Reviewer | Not applicable | [P5.10](#difficulty-reference) | A revised level rule |
| Worked arithmetic | 8/12 = 66.7%; 9/10, 7/10 and 16/20 = 80%; 10 eligible with one filing failure; 100 references, 81 hits, 79 after two corrections | Computed | Constructed examples, recomputable by hand | Reviewer | Not applicable | [P11.7](#final-confirmation), [P11.8](#final-confirmation), [P11.29](#final-confirmation) | Nothing |
| Re-score evidence | 11 of 12; 7 and 6 of 12 | Public source | `docs/reference/complexity-rescore-evidence.md` | Reviewer | Not applicable | [Section 1](#purpose-status), [section 7](#reference-verification), [section 8](#pilot-boundaries) | Nothing |
| Framework evidence | 36 earlier labelled items; 18 of 36; 8 of the 36 bodies edited after filing | Public source | `docs/reference/complexity-framework.md` | Reviewer | Not applicable | [Section 3](#pool-scope), [section 4](#evidence-isolation), [section 5](#difficulty-reference) | Nothing |
| Leak-control sample | 8 of 10 trusted originals, against a bar of 10 of 10 with at least 5 edited | Unverified | A read-only sample of this repository's issue histories taken on 2026-12-20; both failures were missing evidence (one deleted issue, one with no saved as-filed copy); in all 6 edited issues that had a saved copy the first revision matched it exactly, but the saved copies were committed after the edits, so a saved copy alone is not an independent as-filed source; its record is not public | Reviewer | Not applicable | [Section 1](#purpose-status), [section 3](#pool-scope) | A new sample under the approved rule |
| Preliminary cases | 30 | Unverified | A count held by the custodian; the cases are development only and their list is private | Custodian | Before the split | [P3.20](#pool-scope) | Nothing |
| Pool counts | 448 closed, 193 open, read on 2026-12-22 | Unverified | Read for the claim of issue 1547; the command was not recorded publicly; the recount script is [P3.2](#pool-scope), run against the repository of this checkout's `origin` remote; its `--limit 5000` is a command argument, not a threshold, and a count equal to it is a failed count, never reported as a pool count | Custodian, by the recount | Recounted at the freeze | [P3.1](#pool-scope) | The recount |
| Supervisor relaunch delays | 60 s and 300 s | Unverified (repository code read at commit f7c196369) | `RETRY_DELAYS` in `src/superclaude/cli/review/decide/eval/runner_env.py` | Builder of issue 1548 re-reads | Not applicable | [P6.11](#delivery-attempts) | A code change, which this protocol does not ask for |
| Tier-file class map | Four model lines from one vendor in four separate classes; `muse-ember-1.1` listed in tier 4 and review seat 5c, `muse-ember-1.0` only in the name and class maps | Unverified (repository code read at commit f7c196369) | The class map and tier lists of `src/superclaude/cli/review/data/review-tiers.default.json` | Builder of issue 1548 re-reads | Not applicable | [P9.30](#development-comparisons), [P12.3](#reuse-limits), [DL-14](#decision-log) | A change of the tier file |
| Leak-audit window | Six consecutive words | Unverified (repository code read at commit f7c196369) | `SEQ_LEN` in `src/superclaude/cli/review/decide/eval/leak.py` | Builder of issue 1548, who validates its usefulness and false positives | Before relying on it | [P4.8](#evidence-isolation) | The builder's validation |
| Dependence illustration | The illustration table below; with equal groups of 5, within-group correlation (rho) 0.05, 0.1, 0.2 and 0.3 need 15, 18, 22 and 26 groups (75, 90, 110 and 130 cases with h = 60, 72, 88 and 104) | Computed (illustration under a stated model, not data) | Beta-binomial model: the table uses ten work groups; the group counts use the same model with equal groups of 5 and give the smallest number of groups at which both planning points hold | Reviewer | Not applicable | [P11.16](#final-confirmation), [section 15](#decision-log) | Real development data under the frozen method (blocker B17) |

**Final-set size table, check 1.** [Computed] Required hits h = (4N + 4) // 5. False pass is the chance that a method whose true exact rate is 70% reaches h; pass chance is the same at 90%. Both are exact binomial sums. The smallest sealed V is the least V for which check 2 holds. The 70%, 90%, 5% and 80% values are provisional planning assumptions ([P2.17](#decisions-versions)), never approved thresholds. (P14.4)

| N | h | False pass at a true 70% | Pass chance at a true 90% | Check 1 | Smallest sealed V |
|---|---|---|---|---|---|
| 49 | 40 | 4.80% | 97.85% | Holds (smallest N) | 46 |
| 50 | 40 | 7.89% | 99.06% | Fails | Not applicable |
| 51 | 41 | 6.73% | 98.91% | Fails | Not applicable |
| 52 | 42 | 5.72% | 98.74% | Fails | Not applicable |
| 53 | 43 | 4.84% | 98.55% | Holds | 50 |
| 54 | 44 | 4.09% | 98.34% | Holds | 51 |
| 55 | 44 | 6.68% | 99.27% | Fails | Not applicable |
| 56 | 45 | 5.71% | 99.16% | Fails | Not applicable |
| 57 | 46 | 4.86% | 99.03% | Holds | 53 |
| 58 | 47 | 4.13% | 98.88% | Holds | 54 |
| 59 | 48 | 3.49% | 98.72% | Holds | 55 |
| 60 | 48 | 5.68% | 99.43% | Fails | Not applicable |

Below 49, for example: N = 48 gives 5.70% and 98.13% (fails); N = 45 gives 9.34% and 98.80% (fails).

- [Computed] A scan of N from 1 to 2000 finds the smallest valid N is 49. Between 49 and 2000 check 1 fails only at 50, 51, 52, 55, 56 and 60; it holds at 49, 53, 54, 57, 58, 59 and at every N from 61 to 2000. (P14.5)

**Smallest sealed verified count V for check 2.** [Computed] Unverified cases always miss, so a method right on 90% of verified cases passes with chance P(Binomial(V, 0.9) >= h). The table gives the smallest V that keeps this chance at least 80%. The 90% and 80% values are provisional planning assumptions ([P2.17](#decisions-versions)). (P14.6)

| Frozen N | h | Smallest V | V as share of N | Pass chance at that V | Pass chance at one fewer |
|---|---|---|---|---|---|
| 49 | 40 | 46 | 93.88% | 82.81% | 70.77% |
| 53 | 43 | 50 | 94.34% | 87.79% | 78.53% |
| 54 | 44 | 51 | 94.44% | 86.71% | 77.02% |
| 57 | 46 | 53 | 92.98% | 84.42% | 73.91% |
| 58 | 47 | 54 | 93.10% | 83.21% | 72.31% |
| 59 | 48 | 55 | 93.22% | 81.96% | 70.69% |
| 61 | 49 | 56 | 91.80% | 80.66% | 69.04% |
| 62 | 50 | 58 | 93.55% | 87.85% | 79.34% |
| 65 | 52 | 60 | 92.31% | 85.84% | 76.58% |
| 70 | 56 | 64 | 91.43% | 81.34% | 70.73% |
| 80 | 64 | 73 | 91.25% | 80.89% | 70.86% |
| 100 | 80 | 91 | 91.00% | 80.34% | 71.25% |

**Work-group dependence: an illustration, not data.** [Computed] The 70% and 90% rates and the 5% and 80% targets are provisional planning assumptions ([P2.17](#decisions-versions)). Under a beta-binomial model (each work group's accuracy is drawn around the true rate, so that cases in one group share a within-group correlation rho), with ten groups, nine of 5 cases and one of 4 (N = 49, h = 40): (P14.7)

| rho | 0 | 0.1 | 0.2 | 0.3 | 0.5 | 0.7 | 0.9 | 0.99 | 1 (group as the unit) |
|---|---|---|---|---|---|---|---|---|---|
| False pass, true 70% | 4.80% | 8.00% | 10.96% | 13.57% | 17.78% | 20.75% | 21.43% | 19.90% | 19.60% |
| Pass chance, true 90% | 97.85% | 95.56% | 93.48% | 91.67% | 88.68% | 85.94% | 81.58% | 77.99% | 77.48% |

On a grid of rho in steps of 0.01 the false pass peaks at 21.65% at rho = 0.84, above the 19.60% of the all-or-nothing "group as the unit" model, so treating whole work groups as the counting unit is not a safe upper bound, and no dependence-free bound that meets the provisional planning targets has been established here. How much a dependence check can cost, in the same model with equal groups of 5 (the smallest number of groups at which both planning points hold): rho 0.05 needs 15 groups (75 cases, h = 60); rho 0.1 needs 18 (90, h = 72); rho 0.2 needs 22 (110, h = 88); rho 0.3 needs 26 (130, h = 104). The real figure depends on the estimated correlation and the actual group sizes (blocker B17).

**Blockers and unverified items.** [Design] Roles only, never names. Each blocker fails closed: until it clears, the stage it stops does not run. "What clears it" is evidence a reviewer can inspect. (P14.8)

| # | Blocker or unverified item | What it stops | Who checks | What clears it |
|---|---|---|---|---|
| B1 | No written approval of the protocol | Issue 1548 starting | Owner | A dated statement in the public thread of issue 1547 that names the approved commit ([P2.2](#decisions-versions)) |
| B2 | Proposals not confirmed | The pilot gate (exploratory until then); the final freeze | Owner | Each Proposal confirmed or replaced in the approval statement or by a confirmations-record entry |
| B3 | That a claim record's timestamp equals the rating instant; and whether readable issue history shows edited and deleted comments | Every claim-point reference; listing any issue apart as never claimed | Scope and source verifier, on saved claims in issue 1548, before any claim-point reference | A recorded check per case; otherwise the claim point stays `unproven` and no issue is listed apart as never claimed ([P3.11](#pool-scope) to [P3.13](#pool-scope)) |
| B4 | A concrete served id recorded from each helper transcript; per-call proof for any comparison that needs distinct models | Use of a helper reading outside development; any comparison or claim that needs distinct models | Route lead | A concrete served id for each reading (first check); independent per-call served-identity evidence for distinct-model comparisons |
| B5 | That the Decide freeze and leak modules accept complexity artefacts | Their reuse ([section 12](#reuse-limits)) | Builder of issue 1548 | A dependency-boundary test |
| B6 | The Decide supervisor in a scored or reference path | Any scored or reference call through the supervisor | Comparison leads of issues 991, 993, 994 and 995, with the route lead | Scored runs do not use the supervisor, or its use is separately authorized and both tests of [P6.12](#delivery-attempts) pass |
| B7 | A citation adapter for dated records and pull request diffs | Citation checks beyond plain files | Builder of issue 1548 | The adapter, with planted good and bad citations caught |
| B8 | That saved records hold per-file diffs, dated artefacts, completion events and claim timestamps | The pilot pool | Custodian, by an inventory before the freeze | The inventory, with every gap reported |
| B9 | Margin and withholding values | Selection ([section 10](#measurement-selection)) | Statistics reviewer duty; an independent session checks the hash | The strong-control-only replay, frozen by hash before any candidate result is opened, as a confirmations-record entry |
| B10 | Strong control choice, per-call deadlines, severe-warning list, required question sets, and a compatible factor set for the compared scorers ([P9.5](#development-comparisons)) | Every comparison | Comparison leads of issues 993 and 995 | Recorded with reasons before the first run (the repeat count is B22) |
| B11 | Jev precision bar and route | The Jev comparison | The owner sets the bar; the comparison lead of issue 994 checks the route | The bar recorded as a confirmations-record entry before any Jev result; route and identity evidence |
| B12 | December release | Final eligibility of December issues | Owner | One all-or-nothing decision in the confirmations record before the eligibility freeze, under a pre-hashed rule, and B19 cleared for every helper route that reads or predicts those issues ([P3.19](#pool-scope)) |
| B13 | Boundary test not read, or not supporting the rule; no case rated | The final freeze at both points, and the verification of every case with exactly one answer at 2, which stays provisional and never certifies. Never stops scale reference building or the targeted boundary contrasts ([P8.20](#pilot-boundaries)) | Issue 1548 development work | A boundary-test result that supports the rule ([P8.19](#pilot-boundaries)). A unanimous result the other way is a revision trigger (a new method version and a new pilot), never a clearance; an insufficient result leaves the blocker in place |
| B14 | Too few proven original filing texts | The size of the filing-point final set | Owner at approval ([P3.10](#pool-scope)); custodian reports the feasible count ([P3.21](#pool-scope)) | Enough never-edited or independently proven originals for a frozen N that passes both size checks |
| B15 | Overlapping issue bodies in the earlier pool not re-verified; a candidate scope-cut case from earlier data unread | The pool freeze; the scope-change pilot type | Custodian | Recorded reads |
| B16 | Recovery when a filing comment fails after creation; authenticated cross-checkout originals; atomic non-overwriting saves; stale-launch prevention | Filing records of future cases, not historical ones | The separate integration work on issue handling | Out of this document's scope; listed so nobody assumes it is solved |
| B17 | Dependence estimation method: the within-group model, the estimator, and whether a point estimate or an upper bound is used | The final freeze at both points, so every certification. Never stops development, the pilot or the comparison | Statistics reviewer duty (an AI session or a script), frozen in the confirmations record before any development-lane scored result it will use is opened (results opened before that entry are never used for the estimate); a script recomputes the checks from the frozen method | The method frozen, with its treatment of estimation uncertainty and the reason for it, and both size checks passing under it ([P11.16](#final-confirmation)) |
| B18 | Definition of "model family" (lineage), with its source | Any "different family", "family diversity" or "independence beyond one family" statement in any figure or claim. Never stops certification: overlap is disclosed and treated as possible | Owner with the statistics reviewer duty, recorded in the confirmations record | A frozen definition with its source |
| B19 | Whether a helper agent's transcript records its whole start-up context (channels 1 to 5 of [P4.11](#evidence-isolation)) and the text that reaches it after start, as [P4.13](#evidence-isolation) describes | Any helper-made reading, audit judgment or prediction leaving development; the December release. Never stops calls made straight to a model service with no helper agent, which stay under the forbidden-field check | Route lead (an AI session), by probe readings whose recorded context is compared with the known channels and with planted canaries | All three probes of [P4.14](#evidence-isolation) pass |
| B20 | Whether the route chosen for the locked candidate yields gateway proof for each call | The candidate lock and the final confirmation of the locked candidate. Never stops development comparisons, which already record requested and served ids separately | Route lead (an AI session), by probe calls checked with the existing validity rules in `src/superclaude/cli/review/decide/eval/evidence.py` | Gateway proof shown for each probe call on that route |
| B21 | Audit agreement criterion (no value now; also states how the one-direction pattern is judged) | The pilot's blind cross-check and the pre-read audit step, so every certification | Owner with the statistics reviewer duty | A justified criterion frozen in the confirmations record, never the old human percentage renamed |
| B22 | Repeat count of the strong control above the computed floor of 2 | The first scored development dispatch | Comparison leads | The count recorded with its reason before the first scored dispatch |

**Freeze dependencies.** [Design] A freeze is a recorded version lock, not an approval to run. Each dependent step verifies fingerprints and upstream clearance rather than trusting a previous status message. (P14.9)

| Before this step | Freeze or verify these dependencies | Checker, and what happens on failure |
|---|---|---|
| Reference pilot | Written protocol approval, permitted sources, scope policy, observation window, cases, coverage, groups, packets, assignments and audit isolation | The owner approves; the custodian prepares; the scope and source verifier checks; otherwise no pilot |
| First reading release | Original and claim-history proof, work attribution, the cleaned packet, delivered bytes, identity, the denied-answer-read probe and the start-up channel scan of [P4.13](#evidence-isolation) | Scope and source verifier and route lead; gaps stay unknown or block the release |
| Scale reference building | Pilot checks passed; the confirmed pilot agreement floor and the frozen audit agreement criterion (blocker B21); coverage; the window sensitivity report. Not the boundary test, which stops only the final freeze: cases with exactly one answer at 2 are built here and stay provisional ([P8.20](#pilot-boundaries)) | Custodian with the statistics reviewer duty; a failure means revise, an insufficient result means more development evidence |
| Development comparison scheduling | Predictor definition after discrepancy analysis, point inputs, required replies, repeats (blocker B22), deadlines, trigger rule and severe-warning definition | Comparison leads and an independent session; no ranking with unresolved settings |
| Reading comparison results | Development replay completed; margin, withholding limit, specialist and challenge triggers and the tie rule frozen | The statistics reviewer duty derives them and the owner records them in the confirmations record; no result-driven settings |
| Jev comparison | Independent factor evidence, typed questions, identity, route and its own precision rule | Comparison lead of issue 994 and the route lead; "unqualified" is a reported outcome |
| Candidate lock | Every development method has results or a substantiated unavailable status; matched comparisons meet the selection rule; gateway proof shown on the candidate's route (blocker B20) | Comparison lead of issue 995; otherwise no candidate advances |
| Final prediction | For both points, before any final prediction at either point: a boundary-test result that supports the rule (blocker B13 cleared; a revision trigger never clears it, and an insufficient result blocks the freeze); one locked candidate with locked served ids; separate N and V; both size checks; the dependence recheck under the frozen method (blocker B17 cleared); the custodian's audit-agreement step ([P11.18](#final-confirmation)); the constant-answer check ([P11.22](#final-confirmation)); blocker B20 cleared; an unseen split; final references; complete point inputs | Custodian plus an independent session; if any fails, no final read opens at either point ([P11.25](#final-confirmation)) |
| Final grade | Every scheduled outcome terminal; saved interruptions reconciled without calls; no open dispatch; reference seals intact; no rerun after an outage ([P11.27](#final-confirmation)) | Grader; otherwise stop, without retry |
| Any later deployment | An accepted method, a real walkthrough and a separately checked installed route | Integration owner; study success grants no rollout approval |

<a id="decision-log"></a>

### 15. Decision log and what this design did not check (New)

**Decision log.** [Design] Each row says what was chosen, what was rejected, why and on what evidence, who checks it, and what would reopen it. (P15.1)

| # | Decision | Chosen | Rejected | Why, and the evidence | Who checks | Reopened by |
|---|---|---|---|---|---|---|
| DL-01 | Section order | Reader-task parts with 16 anchored sections; evidence-chain order inside the parts (pool, evidence, difficulty, delivery, verification, pilot); the work order printed in section 1 | Pipeline order only; a records-and-handoffs body | The approver finds decisions and blockers without reading the method; the builder and the runners each get one contiguous part | Reviewers | Reviewers finding a part unusable without another |
| DL-02 | Large reviewed content | Restated tightly under stable section names | Citing the reviewed method's files; copying them whole | The reviewed method is not public; copying it would exceed a reviewable length | Reviewer of this file | None |
| DL-03 | Earlier draft | Rewritten whole | Patching it | It carried human raters, a dollar ceiling, cost caps and a gateway panel that the scope forbids; a patch could keep one by accident | Reviewer | None |
| DL-04 | Human involvement | Genuine ambiguity only, one case in chat, the ruling recorded as assisted | A compulsory unaided human sample; a named checker | The 22 December scope supersedes both; an assisted ruling saw a recommendation, so it cannot be a blind vote | Approver | An owner direction |
| DL-05 | Independent measure for the blind cross-check, the boundary test and the final audit | A blind AI whole-case audit, sealed before anything else is shown; results described as verified AI agreement | Dropping the checks; using reader agreement | Reader agreement reads under the rule being tested; the audit keeps an independent direct judgment; reported as verified AI agreement with the family risk disclosed | Approver | Evidence that the auditor tracks the readers too closely |
| DL-06 | Audit coverage | Every verified reference, plus the pilot and boundary-test cases that P7.21 names | A sample | No human cost; any sample size would be invented | Pilot report | Full coverage shown infeasible (then a blocker) |
| DL-07 | Assisted rulings | Assisted cases stay in N with no certifying hit; they are not in V; figures with and without them are disclosure only | Counting assisted cases as verified hits | An assisted ruling saw a recommendation, so it is not a blind, verified reference; counting it would put a non-blind ruling into the certifying figure | Approver | None |
| DL-08 | Pilot agreement floor | 80% as a Proposal with the consistency derivation; a floor, not a sufficiency claim; confirmed once, after the development lane and before the pilot list is hashed | No floor; an older 80% carried unexplained; a "ceiling" argument | A reference noisier than the scorer's bar cannot grade it; the older figure was never an owner requirement | Owner | Development-lane evidence |
| DL-09 | Final-set minimum | 49 per point as a Proposal; the frozen N must itself pass the exact check; 49 is the smallest passing size, not a floor | No minimum; the earlier draft's underived size; "at least 49" as a rule | At 12 cases a true-70% method (a provisional planning assumption) passes 25.28% of the time; 50, 51, 52, 55, 56 and 60 fail the check | Owner; statistics reviewer duty | Different planning assumptions |
| DL-10 | Below the minimum | Insufficient, never certified; the minimum changes only before the final freeze | A narrower claim after results | A narrower claim after results is a weaker fallback | Owner | None |
| DL-11 | Costly-test trigger and the boundary-test minimum | The sign-test floor of 5 (Computed), used as the trigger (Design); the owner may replace it before the manifest hash; the non-tied count is printed after a run | A share set in advance with no value; a Proposal label; no number at all | The only floor derivable without pilot data; enough disputes can still leave a test inconclusive, so the non-tied count is printed | Comparison lead of issue 995 | Another significance convention |
| DL-12 | Observation window | 14 x 24 hours as a Proposal, Unverified, with a days 15 to 28 sensitivity report | Labelling it a Design; choosing another length now | No saved data either way; the length is an owner decision | Owner | The sensitivity report |
| DL-13 | Margin and withholding limit | Rule now; values from a strong-control-only replay, specified by the statistics reviewer duty and frozen before any candidate result | Values now; values after results; a margin between candidate and strong control | Values now would be invented; values after results would be tuned; a candidate-based margin cannot be computed before candidate results | An independent session checks the freeze hash | None |
| DL-14 | Routes and identity | Helper agents for reference roles, with each reading's served model recorded from its transcript; per-call served-identity routes for named-model comparisons; the offline script; Jev's own route; the class map is not a family map | One route for everything; reading model family from the class map; a blanket ban on helper agents | Helper served identity is unproven per call; the class map puts four model lines from one vendor in four classes | Route lead | Proof of per-call served identity for helpers |
| DL-15 | Retries | None; a fault is no result; scored runs never use a path that retries | Keeping infrastructure retries; calling a retry "a new complete attempt" | The scope forbids automatic retries | Route lead | None |
| DL-16 | Version of the model line compared from the tier file | `muse-ember-1.1` | `muse-ember-1.0` | Only `muse-ember-1.1` is in a tier list (tier 4 and review seat 5c); `muse-ember-1.0` is only in the name map and the class map | Comparison lead of issue 993 | A tier-list change |
| DL-17 | Original filing texts | Two-source agreement for development (Design); never-edited or independently proven originals for the final set (Proposal) | One rule for both | The leak-control sample proved 8 of 10, and both failures were missing evidence | Approver | A passing re-sample |
| DL-18 | Jev precision bar | The owner sets it before results | A bar relative to another model | Issue 994 forbids dependence on another model winning | Owner | None |
| DL-19 | Default candidate | The strong control, on parity | Extra readers by default | More agreement can hide shared errors; extra readers must earn their cost at both points | Approver | Comparison evidence |
| DL-20 | Trivial | An invalid answer and a miss; a legacy Trivial-to-Simple mapping only as a separate historical diagnostic | Scoring a predicted Trivial as Simple | Issue 991 rules out assuming that Trivial equals Simple; issue 1547 criterion 6 makes invalid predictions misses; a third source, a result contract of the wider complexity work that is not public, also allows only Simple, Medium and Complex | Grader; reviewer | None |
| DL-21 | Where approval lives | A dated statement in the public thread of issue 1547 naming the approved commit; later confirmations in an append-only, hashed confirmations record | An approval record inside this file | Writing the record into the file changes the version it approves | Owner | None |
| DL-22 | When audit agreement is checked | In a recorded custodian step after both seals and before any final prediction, at both points; the recount after grading can only remove a pass | Checking only after grading | Both sealed records exist before predictions, so an early check costs no blindness, while a check after grading spends the once-only final set | Custodian; an independent session | None |
| DL-23 | Constant answer | A constant answer that reaches h makes that point insufficient; the preflight stays private to the custodian | A printed check only; publishing the most common level | Non-discriminating evidence cannot certify; disclosing a dominant level can leak the answer | Custodian | None |
| DL-24 | Contaminated or failed reading | Kept as a complete attempt with its outcome and denominator, never replaced, in development, the pilot and the final set alike; the case is unresolved (contaminated or failed reading); the only additional readings are the predeclared citation query and, in the development lane, an extra assignment fixed in the manifest before any reading of the case | Re-reading with a fresh reader; a new assignment added after the failure | Any reading added because a slot failed is a second dispatch for that slot: a retry that chooses which reading survives | Route lead; custodian | None |
| DL-25 | Boundary-test direction | Only "rule supported" is tested, one-sided at 0.05 | Testing either direction; a bare majority | A false "rule supported" is the harmful error; letting either direction win doubles the error to 0.0625; a bare 3 of 5 gives 0.5 | Statistics reviewer duty | None |
| DL-26 | Work-group dependence | Checked under an owned estimation method frozen before any development-lane scored result it will use is opened; group-as-unit rejected as a bound | Treating each whole work group as one counting unit | In the illustration the false pass peaks at 21.65%, above the 19.60% of the group-as-unit model | Statistics reviewer duty | Real development data under the frozen method |
| DL-27 | Model family | No family claim until a frozen definition exists; every figure discloses a possible shared family | Reading family from the tier file's class map | No repository file defines lineage, and the class map is not one | Owner with the statistics reviewer duty | A frozen definition |
| DL-28 | December issues | Released all together or not at all, by a pre-hashed rule, and only on routes shown to lack newer history | Releasing issues one by one | Their delivered work appears in the newest commit subjects a helper loads; an all-or-nothing release removes a per-issue lever on N | Owner; route lead | None |
| DL-29 | The Decide supervisor | Not used in scored or reference paths unless separately authorized and proven not to retry; no product-code edit is asked for | Asking issue 1548 or anyone else to remove its retries | Issue 1548 does not authorize product-code changes to remove them | Route lead | A separate authorization, with both tests passing |

#### What this design did not check

- [Design] This list is part of the design: each item is a known unknown, and the rule that depends on it fails closed. (P15.2)
- No case was rated; every worked case is constructed.
- Pattern shares are not case shares.
- The pool counts are not verified as a sample.
- The served identity of helper agents is unproven per call.
- No helper probe has been run. Whether a helper's transcript records its whole start-up context (blocker B19) and whether the candidate's route gives per-call gateway proof (blocker B20) are unknown. If either answer is no, every helper reading stays in development, or the candidate lock and the final confirmation are stopped: safe, but certification is then unreachable until another route exists.
- Whether the issue history a script can read shows edited and deleted comments is unchecked ([P3.13](#pool-scope)). If it does not, every issue with no claim marker stays in the claim-point N as a miss, which may make the claim point impossible to pass. That is the fail-closed direction.
- The dependence illustration in [section 14](#numbers-blockers) uses made-up correlations; it is not data. The real check waits for blocker B17.
- Extending the final set needs a reserve of eligible work groups outside it. If none remains, a failed size check means "insufficient" at once.
- Shared error among the predictor, the readers and the auditor is disclosed and watched by the one-direction pattern, not removed. That includes the case where both readers and the auditor share one error, which the pattern cannot detect ([P7.9](#reference-verification)). A certified figure measures agreement with verified AI references; this document never claims more.
- The selection margin is not the noise of the compared scores, and it can be larger or smaller than the real uncertainty of a difference between two methods ([P10.14](#measurement-selection)). This is an accepted risk: it only changes which candidate is locked and never creates a pass, because the final confirmation is a separate test.
- The citation check's character limits were not verified, so no number is used for them.
- Whether the scope's "paired-difference interval" means the strong control's own repeat noise, which is how the margin rule reads it, needs a reviewer's confirmation.

<a id="acceptance-coverage"></a>

### 16. Acceptance coverage and review checks (Replaced)

- [Design] REQ-1547001 to REQ-1547006 are the six acceptance criteria of issue 1547, in order. Each maps to the sections that carry it, the statements a reviewer opens, and the evidence a review must see. (P16.1)

| Criterion | Sections | Statements to open | Review evidence required |
|---|---|---|---|
| REQ-1547001: a reviewed design for issue 1548 covering the dated eligible pool, exclusions, code and knowledge work, history and attribution at each point, edited or unproven records, isolation, leak probes, split, private storage and a single final read; unknowns listed with who checks them | [3](#pool-scope), [4](#evidence-isolation), [6](#delivery-attempts), [11](#final-confirmation), [14](#numbers-blockers) | P3.1 to P3.23; P4.1 to P4.16, including the start-up context rule P4.11 to P4.14; P6.1 to P6.6; P11.26; blockers B3, B8, B14, B15 and B19 | Dated pool and recount command, point histories, work attribution, groups, exclusions, private storage, leak probes, recorded start-up context and the read-once rule |
| REQ-1547002: evidence anchors for understanding, solution, delivery and proof, uncertainty ranges and competing boundaries; small-hard against large-mechanical, one hard aspect against several, scope changes and negative controls; hours, risk, change counts and votes are not answers | [5](#difficulty-reference), [8](#pilot-boundaries) | P5.2 to P5.17; P8.2, P8.3, P8.14 to P8.21 | Complete anchors, joint ranges, competing boundaries, small-hard and large-mechanical contrasts, negative controls, and the Trivial rule with its counterexample |
| REQ-1547003: fresh AI first readings, independent citation checks even for agreements, a blind whole-case audit, disagreement resolution, pilot failure handling and coverage before scale; no compulsory human sample; missing evidence stays unknown | [5](#difficulty-reference), [7](#reference-verification), [8](#pilot-boundaries), [13](#failures-detection) | P5.7; P7.2 to P7.5, P7.10 to P7.24; P8.3, P8.9 to P8.12; the failure table P13.1 | Typed roles, checked agreements, the sealed direct audit, assisted exceptions kept out of V, and the stop-before-scale criteria |
| REQ-1547004: scripts, individual models, separately qualified Jev and combinations; on matched development cases, reader count, model diversity, factor against level voting, withholding, adaptive pairs against parallel, specialist swaps, and blind against challenge decisions against the original triple; predeclared conditions for costly tests | [6](#delivery-attempts), [9](#development-comparisons) | P9.7 to P9.36, with the specialist swap in P9.8 and the triggers in P9.13 to P9.16 | The five methods and the script diagnostic, the separate Jev rule, the three combining rules, the same-method claim state, both extra comparisons, the version statement for `muse-ember-1.1` and `muse-ember-1.0`, and the triggers |
| REQ-1547005: every denominator, safety warning, route, identity and delivery proof, timing, token accounting, agreement criterion, uncertainty, trigger and selection margin defined before use; values justified or blocked; no invented quota, human agreement bar or dollar or token approval gate; reuse of Decide, CLI evaluation, issues 1158 and 920 assessed; Jev precision described separately | [1](#purpose-status), [2](#decisions-versions), [6](#delivery-attempts), [9](#development-comparisons), [10](#measurement-selection), [12](#reuse-limits), [14](#numbers-blockers) | P1.17; P2.15 to P2.19; P6.1 to P6.12; P9.33 to P9.35; P10.1 to P10.15; P12.1 to P12.4 (the retry conflict is P12.4); P14.1 to P14.9, including blockers B17 to B22 | Fixed denominators, route proofs, token accounting, a derivation or an owned blocker for every number, no spending gate, and the retry conflict stated |
| REQ-1547006: one candidate locked before an untouched confirmation; at least 80% exact separately at filing and claim over all assigned eligible cases; unknown references visible and never hits; invalid, missing or withheld predictions miss; no pooling, retry or weaker fallback; written approval before issue 1548 starts, and a document review is not that approval | [2](#decisions-versions), [10](#measurement-selection), [11](#final-confirmation) | P2.1 to P2.6 (the approval statement outside this file, and the confirmations record); P10.18, P10.19; P11.1 to P11.29 | Separate all-assigned 80% tests at each point, unknowns never hits, filing-blocked claim misses at both points, the worked arithmetic, no retry or weaker fallback, and written approval kept outside this file |

- [Rule] The public reviewer checks every row of this table against the actual text, and scans the whole document for prohibited human-only rules, resource gates, hidden-answer material and private links. (P16.2)

**Review checks for the finished document.**

- [Rule] A reviewer runs these checks before calling the document done. Each is a search, a count or an offline calculation; none needs a model. A search hit is read and classified as one of three kinds: forbids the thing, describes it, or unrelated; only a hit that permits a banned thing fails. (P16.3)

1. Scope: `git diff --name-only` against `origin/integration` lists only the two allowed files.
2. Paths and private references: a search for absolute paths (home and temporary folders), for the private working-folder prefix, and for the private repository, specification, working-file and working-folder names on the reviewer's private list (never printed here), and for any study key or sealing key, prints nothing.
3. People: the custodian checks the text against the private list of names involved; no hit.
4. Forbidden content: a case-insensitive search for "human sample", "person checker", "named person", "unaided sample", "manual queue", "budget", "cost cap", currency symbols, "ceiling", "cap", "retry", "second try", "new attempt", "re-run", "fallback", "pool", "waiver", "narrower", "descriptive only", "fresh reader", "re-read" and "assisted"; every hit forbids or describes, none permits.
5. Preliminary cases: the number 30 appears only as a count; there is no table or list of those cases.
6. Labels: every binding statement carries exactly one of the five labels; every Proposal appears in the decisions table of [section 2](#decisions-versions) or the register; every Unverified item appears in the register or the blocker table.
7. Numbers: the scan of [P14.1](#numbers-blockers) matches every quantity to a register row.
8. Criteria: each of REQ-1547001 to REQ-1547006 appears in the table above with at least one section that exists.
9. Arithmetic: 8/12, 9/10 with 7/10, 16/20 pooled, the sign-test floor and the unanimity range, both size tables, 25.28% and the Wilson interval reproduce offline with exact binomial sums.
10. Index: `docs/reference/README.md` gains exactly one line, worded as [P16.4](#acceptance-coverage) says.
11. Model names: no model name or alias appears except `muse-ember-1.1` and `muse-ember-1.0`.
12. Codes: every short code (C1 to C10, E1 to E7, B1 to B22, DL-01 to DL-29, statement ids) is explained in words at first use or in the glossary, and no private working-file id appears.
13. Links: every anchor link and every cited statement id resolves to exactly one target.
14. Audit bar: no audit agreement value appears anywhere; every audit reference reads as the frozen audit agreement criterion (blocker B21).

- [Rule] Besides this file, exactly one line changes: in `docs/reference/README.md`, placed with the other complexity pages, the link text "Complexity test set and scorer comparison: protocol" with the description "How the answer set is built, how scorers are compared, and how the final confirmation works; design only". No other file changes. (P16.4)
