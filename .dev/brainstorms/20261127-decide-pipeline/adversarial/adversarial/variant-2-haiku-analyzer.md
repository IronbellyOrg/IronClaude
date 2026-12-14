# Decide: evidence before judgement

Candidate specification. Lens: root-cause analysis. Status: proposed, not implemented.

## 1. Definition of done and blind-reader test

Decide shall be a skill-controlled pipeline with structured evidence, independent advocates, complete claim checking and a separate blind-reader gate. It shall produce advice, not silently exercise the owner's authority. The design chooses evidence coverage over more debate agents because the real failure propagated an incorrect authority claim into every later stage.

A fresh agent named Decide Reader, using haiku, receives only the rendered pack and the acceptance questions. They receive no conversation, source files, debate notes or producer explanations. For every card they must return: the choice required, why now, every available option and its consequence, the recommendation and reason, the authority behind constraints, one condition that changes the recommendation, and the exact response that selects an option. Each answer must quote the supporting card passage. Missing information must be reported, not inferred.

The proposed checker shall require every answer and quote to exist. The separate Decide Verifier, using sonnet, shall compare the answers with the card's structured fields and reject contradictions or answers that require outside context. Every card must pass all seven questions. One failed card means FAIL for the pack, even if other cards are usable. Zero unexplained codes, unsupported binding premises or bundled approval requests are allowed. Structural checking alone cannot certify comprehension.

## 2. Output schema, durable pack and chat view

The caller supplies an absolute output directory. Within it, decisions.json is the machine-readable source, pack.md is the durable reader-facing rendering, evidence.json is the source inventory, and checks.json records gate results. These names are proposed outputs, not existing capabilities. Rendering shall be deterministic: agents edit the structured source, not a second independent prose copy.

Every card shall contain these fields, with plain-English headings in the rendering:

| Field group | Required contents |
|---|---|
| Identity | Stable decision identifier, meaningful title, original question, source location |
| Need | Actual choice, why now, affected person or work, consequence of waiting |
| Status | Classification, authority labels, supporting premise identifiers, unresolved conflict |
| Context | Terms explained inline, dependencies, verified constraints, defaults distinguished from constraints |
| Options | Identifier, full description, strongest benefit, strongest cost, feasibility, evidence references, advocate |
| Pick | Recommended option, why it beats each alternative, confidence as high/moderate/low with reasons, uncertainty |
| Validation | Every factual claim and verification result, coverage counts, explicit unknowns |
| Effects | Named related work with plain-English meaning, implementation consequences, permission required |
| Sensitivity | Changed assumption, alternate winner, reason, evidence needed, reopen trigger |
| Response | One clear question, one answer line per option explaining what selecting it does, wait consequence |

All fields are mandatory. A justified 'none' is allowed for effects or dependencies; blank text is not. Every premise and factual sentence must refer to an evidence entry or carry an inference/unverified label.

The durable pack includes all cards, their order, glossary and verification coverage. It has no chat-sized word ceiling. Target 350-600 words per open card; longer cards stay longer when decision-changing facts require it. Chat presents one complete card and its answer lines, waits for the owner's response, then advances. It never asks 'accept all'. Short status messages link the absolute pack path rather than compressing five cards into conclusions.

## 3. Authority labels and record legends

Each premise shall retain its speaker, exact quotation, location, date, scope, source state word and normalized authority. The normalized labels mean:

| Authority label | Meaning | May establish 'decided'? |
|---|---|---|
| Owner answer | Direct answer to the named question | Yes, within stated scope |
| Owner ruling | Explicit owner resolution of a disputed rule | Yes, within stated scope |
| Owner direction | Explicit owner goal or priority | Yes for that direction, not unstated implementation |
| Agent-accepted default | Reversible choice agents adopted | No |
| Agent triage | Agent narrowed, deferred or moved work | No |
| Inference | Reasoned interpretation, including consequences | No |
| Unverified | Missing, ambiguous or unchecked support | No |

Decide Extractor shall read each record's own legend before its entries and save a quoted mapping from local state words to these labels. Mapping is per record, never a global dictionary based on familiar words. Unknown states remain unverified. Decide Verifier shall independently check the mapping and every owner attribution against direct owner text. Conflicting owner statements require scope and chronology analysis; unresolved conflicts remain open.

In the issue 409 case, question 9 about storing sweep output (Q9) and question 17 about showing sweep facts in the dashboard (Q17) both have local state ACCEPTED, meaning agent-accepted default. Neither can establish 'decided' or be treated as an owner veto. Their original identifiers remain searchable, but the card must always explain their meaning.

## 4. Evidence collection without a preferred answer

Input is the requested decision set and a source boundary, not the orchestrator's classification. Decide Extractor, using haiku, reads the complete issue body and comments, linked issues and pull requests, decision records including legends and original owner answers, and relevant code or configuration. It follows citations that support a constraint or recommendation until reaching the direct source. A deleted comment, unreadable record or inaccessible branch becomes a named gap, never an invented substitute.

Output is evidence.json plus immutable source snapshots. Each entry contains a source identifier, absolute local path or authorized URL, retrieval time, revision or content digest, exact span, quotation, speaker, source type, question links and apparent contradictions. Search results are discovery aids, not evidence. Code claims require code; intent claims require the owner's words. A missing capability claim records the search terms and inspected surface, and says 'not found there', not 'does not exist'.

The orchestrator may supply scope and ordering only. Preferred picks and earlier conclusions shall be excluded from advocate briefs. Source quotations remain unchanged even when they disagree. A proposed input checker shall reject briefs containing recommendation or prior-verdict fields.

## 5. Classification with authority preserved

Decide Classifier, using sonnet, receives only the question set and evidence. It emits a classification ledger before debate:

| Classification | Required support | Treatment |
|---|---|---|
| Decided | Direct owner-labelled evidence answering this exact scope | Restate decision, do not re-ask |
| Locked in by another decision | Named owner premise plus explicit consequence chain | Label derived result as inference; never 'decided' |
| Moved to another issue | Destination, quoted scope match and evidence the destination accepts responsibility | Record destination and anything still unassigned |
| Open | No sufficient owner answer, conflicting evidence or reversible default | Debate and present options |

An agent proposal to move work remains open until the transfer has support; it cannot make a requirement disappear. Decide Verifier checks all classifications, including excluded items, so a mistaken 'decided' label cannot remove a question from scrutiny. Locked-in items need an owner question if their consequence is reasonably disputable. Classification output preserves the complete input inventory and one disposition per original question.

## 6. Independent adversarial debate

Three isolated advocates cover each batch of at most five open decisions. Decide Change Advocate uses sonnet and defends the strongest workable change. Decide Minimal Advocate uses haiku and defends doing nothing or the cheapest reversible step. Decide Authority Advocate uses haiku and defends asking the owner, challenging assumed grants and binding defaults. All receive the same neutral evidence, not the classifier's conclusion or another advocate's draft.

Each independently proposes alternatives, benefits, costs, assumptions and falsifiable objections. A coverage check builds the union of options. Every feasible option must have a named defender; the judge assigns uncovered options to an advocate before comparison. This specifically prevents the old 'nobody defended parsing the report' dismissal. Doing nothing and asking the owner must always appear, even when rejected with reasons.

The advocates then receive anonymized objections for one written rebuttal round. Decide Judge, using sonnet and separate from all advocates, compares the evidence and strongest arguments, records unresolved disagreements and produces draft cards. It cannot vote by agent count or invent consensus. It may combine options only by explaining the combination as a new option. The old single-agent self-debate would fail the producer-identity check before judging.

## 7. Complete independent claim verification

Decide Verifier is a fresh sonnet context that did not collect, classify, advocate or author. It receives all drafts, evidence and original sources. It inventories every externally checkable assertion, including uncited assertions, and re-reads every file span, issue, comment and pull request claim. It checks whether the source supports the meaning, not merely whether the quotation exists. A merged pull request proves merging, not successful runtime behavior.

The verifier returns one row per claim: supported, contradicted or unverified; source checked; method; consequence for the card; required correction. Unsupported premises lose authority. A load-bearing unknown blocks an unconditional recommendation; the card may instead recommend waiting for verification and identify the exact missing check. Nonessential unknowns remain visibly qualified.

The script compares the verifier's claim inventory with every card reference and requires 100% disposition, with zero unchecked claims. Forty claims require forty results, not four spot checks. The verifier shall read the legend and original answers for the two sweep defaults, not trust the shared brief calling them owner-accepted. Both the mislabel and its claimed veto would fail.

After a correction, changed claims and their dependent conclusions are checked again. Two correction cycles are allowed; persistent blocking defects return a failed pack and explicit gaps, never a softer pass.

## 8. Sensitivity: what changes the answer

The judge shall list the assumptions supporting each pick, then test removing every agent default and changing each uncertain dependency. Each card records at least one meaningful changed condition or a justified statement that no plausible tested change altered the winner. It names the alternate winner, reason, observable trigger and who can resolve it.

For the dashboard data-source decision, mandatory scenarios are: the owner lifts the dashboard restriction; the storage evaluation chooses a shared store early; and no shared store arrives. The pack must distinguish a rule about where narrative facts originate from the container that stores them. These scenarios would have surfaced the staged shared-store recommendation before the owner had to request it. The verifier checks factual premises inside each scenario; hypothetical conditions stay labelled hypothetical.

## 9. Owner review and safe recording

Decide shall produce a recording plan, not edit GitHub automatically. Passing quality gates does not grant publication. The owner first sees the complete reasoning and answers one card in chat. Silence keeps it open. The skill records the exact response, affected option and scope; an ambiguous answer prompts clarification rather than updating authority.

A separately authorized recording action shall show the proposed public change and target. Its writer saves the current body and digest, re-reads the live body immediately before writing and merges only the approved section. A changed digest requires recomputing the patch; overlapping edits stop for review. After writing, it re-reads and verifies both the approved change and preservation of unrelated content. Inferences remain labelled inferences, recommendations remain recommendations. Branch deletion or another destructive operation needs its own explicit approval, not acceptance of an advisory card.

## 10. Root causes and their controls

| Observed root cause | Required control | How it catches the actual failure |
|---|---|---|
| No definition of done | Fresh reader answers seven questions per card | Conclusions without context cannot pass |
| No output schema | Required fields and deterministic rendering | Missing alternatives, implications and answer lines fail before chat |
| No authority vocabulary | Quoted per-record legend, owner attribution gate | The two ACCEPTED sweep defaults cannot become owner vetoes |
| Primed self-debate | Isolated advocates, neutral brief, separate judge | One producer playing all positions fails identity and option coverage checks |
| No claim verification | Independent full claim inventory and coverage check | Four verified claims out of forty cannot pass |
| Edit before review | Advice-only pipeline, separate publication approval | No public 'decided' edit can precede the owner's review |
| No sensitivity step | Assumption removal and alternate-winner fields | Lifting defaults and choosing storage early must be evaluated |

Controls address propagation, not just wording. Correcting a label after debate requires reconsidering every conclusion that depended on it.

## 11. Skill, agents, scripts, tests and cost

The skill owns sequencing, source boundaries, permissions, one-card chat and correction limits. Agents own interpretation and argument. One proposed Python checker owns schema validation, unique identifiers, complete question disposition, authority eligibility, advocate separation, option coverage, claim coverage, blind-answer quotes and deterministic rendering. It also rejects unregistered shorthand tokens: authors must register each code and its inline explanation. The blind reader catches ordinary unexplained language that token matching misses. Scripts never infer owner intent.

Use the existing adversarial pattern, not its entire generic merge pipeline. The installed evidence-validator offers citation rereading, but its command pass-through behavior is insufficient for complete factual checking. Decide therefore needs the narrowly scoped verifier described here. Project-copy lookups for both primitives failed during this design; installed copies were readable. Installed-only ledger and grading dependencies remain unverified and are not required.

Tests shall cover:

1. Replay the exemplar's five substantive choices as source-backed cards. Require all seven blind answers per card, including the revised first recommendation; do not treat the exemplar's own caveats as verified facts.
2. Feed the counterexample unchanged. Require failure for missing fields, unexplained codes, unsupported vetoes and bundled approval.
3. Mutate owner labels into agent defaults, remove a legend, omit one of forty verification rows, reuse an advocate identity and remove a flip condition. Each mutation must fail its named check.
4. Exercise a concurrent public-body edit and ambiguous owner answer. Neither may overwrite content or grant authority.

Budget for five open decisions and forty factual claims: eight agent contexts, four sonnet and four haiku, with advocates parallel. Estimate 25-40 elapsed minutes and 70-100 aggregate agent-minutes, excluding owner response time and correction cycles. These are planning estimates, not measurements. Larger sets use five-card batches with complete checking, never sampling.

Main weakness: independent agents can still share a mistaken interpretation. Cheapest control: require direct owner quotations, the local legend and a 'what would disprove this?' check for every binding premise. This costs less than another debate panel and targets the actual authority error. This specification adds no runtime implementation; the proposed checker and replay tests have not been built or run.
