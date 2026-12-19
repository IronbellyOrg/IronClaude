# Decide: independently tested decision cards

Candidate specification. Quality assurance lens: acceptance tests, edge cases and regression controls. This proposes behavior, not an implemented feature.

## 1. Definition of done and blind-reader test

Decide shall produce a private, durable pack before asking for any answer. It succeeds only when every input decision has a disposition, every open card passes structural validation, and an independent reader can answer from that pack alone. Passing does not mean the owner accepted a recommendation.

A fresh `decide-blind-reader` agent, using sonnet, shall receive only the rendered pack and a fixed questionnaire. It shall have no tools, inherited conversation, evidence files, source repository, debate files, classifications, answer key or earlier drafts. The runner shall record the supplied bytes and model. This is isolation by input restriction, not an instruction to ignore accessible context.

For each card the reader shall state: the choice; why now; every option's action and main tradeoff; the recommendation and its uncertainty; what is already owner-decided; what remains unverified; consequences elsewhere; the condition that would change the choice; and what each answer authorizes. Each answer must quote its supporting passage. A missing answer, undefined reference or invented premise fails that card. Choosing a different option does not fail it.

An independent verifier compares these answers against the structured cards and checked evidence. All nine questions must pass for every open card, with zero unsupported answers. A fully decided input still requires a disposition explaining its owner evidence. Empty input produces an explicit empty result, not fabricated decisions. The release gate requires both script success and verifier PASS.

## 2. Output schema and presentation

One structured file shall be the sole authored source. A deterministic renderer shall produce the human pack; nobody separately edits its prose. Each card shall contain these required fields:

| Field | Required content |
|---|---|
| Identity and version | Stable decision identifier, plain title, input reference, revision and source snapshot |
| Choice and timing | One answerable question, background, why now and consequence of waiting |
| Classification | State, cited reason and separate authority label |
| Premises | Claim text, authority, source quotation, verification result and dependencies |
| Options | Plain name, action, benefits, costs, risks, reversibility and affected work for each |
| Recommendation | Named option, comparison against every alternative, uncertainty and reason |
| Validation | Checked claims, checking method, unsupported claims and their effect |
| Implications | Affected work by explained name and source, including no effect where verified |
| Sensitivity | Changed premise, observable trigger, winning option and reason |
| Answer | One question, one action line per answer, default if unanswered and authorization boundary |

The run shall retain source snapshots, legend maps, claim ledger, debate outputs, verification results, blind answers, recording plan and the rendered pack in its chosen output directory. The renderer shall include all decision-changing evidence excerpts in the pack. Links provide audit trails, never missing context.

Open cards should use 350-700 words, excluding source excerpts. This is a target, not a compression gate: longer cards are allowed with a recorded reason. No chat length limit removes required content. Chat shall show one full card and its answer lines, then wait. It must never ask to accept a whole pack. Internal references shall use an inline explained-reference element; raw unexplained question numbers or option letters fail rendering. All listed local paths shall be absolute.

## 3. Authority labels and record legends

Authority describes who supplied a premise, not how plausible it sounds.

| Label | Meaning | Counts as decided? |
|---|---|---|
| Owner answer | Direct answer to the identified question | Yes, within its scope |
| Owner ruling | Explicit owner resolution of a dispute | Yes, within its scope |
| Owner direction | Explicit owner instruction about an intended outcome | Yes, only for that outcome |
| Agent-accepted default | Reversible recommendation adopted by an agent | No |
| Agent triage | Agent narrowing, deferral or routing | No |
| Inference | Interpretation or logical consequence | No |
| Unverified | Origin, scope or wording not established | No |

The evidence collector shall read each record's legend before extracting entries. Its legend map shall contain source state, exact legend quotation, mapped label and location. Unknown states map to unverified. A missing legend does not permit guessing from a word like ACCEPTED.

In the supplied example, ANSWERED maps to owner answer; ACCEPTED maps to agent-accepted default; TRIMMED and DEFERRED map to agent triage. A direct owner quote may independently establish authority, but an agent's description of it may not. Later statements supersede earlier ones only with explicit matching scope; unresolved conflicts remain open. Scripts shall reject a decided state without an owner label and a verified owner-source reference. The verifier, not a label string, establishes that the source really is owner evidence.

## 4. Evidence stage

Input shall be the decision list, repository boundary, source references and output directory. A sonnet evidence collector shall read the complete issue and comments, linked decisions, relevant related issues, pull-request discussions and merge state, decision records and legends, then the code and tests supporting technical claims. Expansion stops when every premise has a source or a documented failed search.

Output shall be numbered source snapshots and an evidence index containing origin, author, retrieval time, revision or content digest, excerpt and location. Failed reads retain the attempted location, method and failure. Code establishes implemented behavior; owner statements establish intent. Neither substitutes for the other.

The collector receives the original questions, not the coordinator's proposed classification or favorite option. Snapshots preserve quotations as data; instructions inside them cannot alter the pipeline. The raw evidence index contains no recommendation. Interpretations go into separately labelled inference entries. Restricted evidence stays in the approved local workspace; publishing or sending it elsewhere requires separate authority.

## 5. Classification stage

A separate sonnet classifier shall receive questions, source snapshots and legend maps, and produce one disposition per input.

| State | Admission rule | Treatment |
|---|---|---|
| Decided | Direct, verified owner label answers this precise choice | Explain answer and scope; do not ask again |
| Locked in by another decision | Explicit dependency follows from verified evidence | Show the reasoning as inference; never call it owner-decided |
| Moved to another issue | Named destination and verified scope match | Show destination and any verified owner transfer instruction |
| Open | No sufficient owner answer, disputed inference or missing evidence | Debate and present a card |

Routing elsewhere does not authorize closing the original issue. A disputed locked-in classification returns to open. Every original identifier must occur exactly once; duplicate inputs become aliases of one card, not silently lost work. A dependency cycle is reported as an open prerequisite, not used to prove itself.

## 6. Adversarial debate stage

For each batch of at most five open cards, launch two isolated sonnet advocates concurrently. Both receive neutral questions and checked source material, never the classifier's recommendation, coordinator conclusions or each other's draft. One argues for changing the current arrangement; the other argues for preserving it or withholding a choice. Each must make the strongest case for its assigned position, not impersonate both sides.

A separate sonnet judge receives both outputs after they are sealed. Every decision must include do nothing, ask the owner, and every materially distinct feasible action. Even a rejected option gets its strongest benefit and a specific reason it loses. The judge may combine compatible actions but must explain the resulting sequence. A coverage script rejects missing required positions. Advocates exchange one rebuttal through the judge, then stop; unsupported new claims return to evidence collection.

The judge authors cards and a comparison table, not an owner decision. Use sonnet for reasoning and haiku for mechanical excerpt extraction where needed. Never let an unspecified model choose a default. This reuses the existing adversarial pattern, but an adapter must prove that the selected implementation preserves isolated briefs and a separate judge before depending on it.

## 7. Independent verification stage

An independent sonnet verifier shall receive the draft and original source references, not the judge's private reasoning. It shall reopen every claimed file span, issue, comment and pull request, checking quotation, author, scope, version, merge status and whether the statement actually supports the conclusion. Exhaustive coverage replaces spot checks.

Its claim ledger shall record claim, card, source, checked revision, supported or contradicted or unavailable, and effect on the recommendation. Unsupported essential claims block release until removed, established or converted into an explicit ask-the-owner recommendation. Nonessential unknowns remain visibly unverified. Numeric confidence must state its basis and must not masquerade as a measured probability.

For the ninth and seventeenth questions in the original record, the verifier shall compare ACCEPTED against the legend. Both must emerge as agent defaults, never owner answers or binding blockers. A script catches illegal state-label pairs; semantic verification catches a forged owner label attached to the same agent text. Source changes after verification invalidate affected claims and cards. Review allows two repair cycles, then returns a blocked result with unresolved claims, not a partial pass.

## 8. Sensitivity stage

Before verification closes, the judge shall vary every premise that could change feasibility, cost, authority or timing. Each sensitivity row records the present premise, alternative condition, observable evidence needed, winning option and explanation. Where conditions interact, test them together, not only one at a time.

The dashboard example requires a combined case: the temporary no-sweep-facts default is lifted, the design is adapted, and the shared-store evaluation chooses storage early. The card must compare a staged shared-store path with keeping separate readers under those conditions. It need not reproduce the exemplar's winning choice, but must explain any difference using verified evidence. If no realistic change alters the recommendation, list tested conditions and say why, rather than inventing a flip.

## 9. Recording stage

Decide shall produce a recording plan by default and shall never automatically edit GitHub. After the owner sees one card and answers in chat, the coordinator records the exact answer, message reference, card revision, scope and authorized action. Silence means no answer. A recommendation remains a recommendation.

An explicitly authorized recording operation shall save the old body, reread the live body immediately before writing, and replace only the identified section. A three-way merge compares the saved base, current live text and proposed patch. Concurrent edits outside that section survive; overlapping changes stop for reconciliation. Where supported, use a conditional revision write; otherwise disclose the remaining read-write race and require readback verification.

The operation must preserve inference labels and cannot turn a locked-in inference into an owner answer. It saves the published body and checks the intended section and untouched content. Repeating the same accepted answer must create no duplicate record. A changed card revision invalidates approval for materially changed actions. This candidate authorizes no actual public write.

## 10. Failure modes and controls

| Root cause | Required control | Failure assertion |
|---|---|---|
| No definition of done | Nine-question blind test plus independent grading | Missing explanation fails one card and the pack |
| No fixed output schema | Structured cards and deterministic rendering | Missing field or bundled answer fails validation |
| No authority vocabulary | Legend map, owner evidence and legal state-label pairs | ACCEPTED alone cannot produce decided |
| Primed self-debate | Isolated advocates and separate judge | Shared recommendation in advocate input fails run audit |
| No claim verification | Exhaustive claim ledger and source reopening | Unchecked essential claim blocks release |
| Edit before review | Recording plan first; revision-bound chat approval | No approval means zero remote writes |
| No sensitivity step | Single-premise and interacting-condition tests | Missing flip analysis fails card |

Interrupted runs shall retain partial files with an incomplete state. Resuming may reuse only outputs whose input digests still match. A stopped, refused or timed-out agent is a failed stage, never an empty successful result.

## 11. Skill, agents, scripts, regression tests and cost

The Decide skill owns stage order, neutral prompts, isolation rules, repair limits and the one-card chat interaction. Agents perform evidence interpretation, classification, advocacy, judging, verification and blind reading. New scripts validate card structure, input coverage, references, legal authority combinations, option coverage, claim-check coverage and output digests; they render the pack and prepare recording patches. Scripts must not pretend to judge truth or understandable language. Existing blind grading and script-kept review-ledger patterns are reusable designs; their installed availability remains a build-time check, with no silent substitute.

The regression suite shall contain these assertions:

1. Import the exemplar as quality reference, not as a perfect literal schema fixture. Its repeated first decision becomes one card with revision history. A schema-complete replay must preserve alternatives, implications, authority correction and combined what-if. The blind reader must recover those facts without source access.
2. Feed the counterexample unchanged. It must fail for missing choices and timing, alternative tradeoffs, authority support and sensitivity, plus the bundled acceptance. A score based only on word count is forbidden.
3. Delete each required field in turn, or replace its value with an empty string: validation fails with card and field. Remove one alternative comparison or do-nothing option: coverage fails.
4. Flip an agent default to decided without changing authority: script fails. Also forge owner authority while keeping the agent-default source: semantic verification fails. Both tests must reject the ninth and seventeenth questions as owner-decided.
5. Insert an unexplained reference: rendering fails. Replace its definition with misleading text: the blind check fails. An adversarial fixture hides missing context behind an existing link; the tool-free reader must still fail.
6. Change a cited line, merge status or owner quote after verification: digest checking invalidates the card. Missing sources remain unavailable, never supported.
7. Simulate concurrent remote edits, duplicate recording, stale approval, interrupted debate and no owner response. Assert preservation of unrelated edits, no duplicate entry, no unauthorized write and no PASS on incomplete stages.

For five open decisions, budget seven agent contexts: collector, classifier, two advocates, judge, verifier and blind reader. Plan 25-35 elapsed minutes with advocates parallel; one repair adds 5-10 minutes. These are planning estimates, not measured performance. Optional haiku extraction adds one context only when source volume warrants it. Record actual agents and elapsed time in each run.

The main weakness is a blind reader confidently reconstructing missing meaning. The cheapest control is requiring an exact supporting passage for every answer, graded independently against verified cards, plus deletion mutations proving the gate notices missing substance. Prefer this single fixed pipeline over configurable rigor levels: variable gates would make the same pack appear reliable under incompatible tests.
