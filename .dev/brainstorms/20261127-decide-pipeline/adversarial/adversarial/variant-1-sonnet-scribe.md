# Decide: requirements spec (variant 1, scribe lens)

Status: candidate spec for a pipeline named "Decide". Lens: documentation clarity, decision rationale, audit trail.
Models: only sonnet and haiku are named. Opus is never used.

## Design in one paragraph

Decide is one skill that runs a fixed seven-stage chain. Agents write only the prose of each decision card. Scripts own everything checkable: the card shape, the authority labels, the quotes and the final gate. Every card is a JSON file; a script renders the Markdown pack from those files, so the shape cannot drift. A blind reader (an agent that gets only the pack file) must restate each decision from the file alone before the pack is released. The pipeline never writes to GitHub. It produces a recording plan, and the Coordinator session runs that plan only after the owner answers in chat.

Plain terms used below. A "card" is the page for one decision. An "authority label" says who made a premise true (an owner, an agent, or nobody yet). The "legend" is the decision record's own list of state words (ACCEPTED, DEFERRED and so on). "Q9" style codes are question numbers in that record. The "exemplar" is the accepted pack at `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/03-EXEMPLAR-decision-pack.md`. The "counterexample" is the rejected summary in `04-COUNTEREXAMPLE-original-summary.md` in the same folder.

## 1. Definition of done

Done means a blind reader passes the blind-reader test and the lint script passes. Neither the author agent nor the Coordinator may declare it.

The test. The runner script starts one haiku agent (the blind reader) with exactly one input, the pack file path, and no session context. For every card it must return a JSON object with six answers: decision (one sentence), why now, the options (a list), the pick, what would flip the pick, and "terms I could not understand" (a list). Done requires all of:

1. Every answer is non-empty and every quoted phrase is found verbatim in the card (script string match).
2. The option count the reader returns equals the card's option count.
3. The "terms I could not understand" list is empty after the script removes terms defined in the card's own glossary line.
4. The reader names the pick that the judge made (script compares option ids).

Who runs it. The runner script spawns the reader. The reader is haiku while the authors are sonnet, so the test is run by a different and weaker model. If a weaker model can restate the card, a person can. Failure sends the named card back for one rewrite by its author; a second failure stops the run and reports the card to the owner as "not ready", never silently shipped. Cap: two rewrites per card.

## 2. Output schema

Durable file: `<run-dir>/pack.md`, rendered from `<run-dir>/cards/<id>.json`. The chat view is the same card, shown whole, one card per message. The pack opens with an index table (card id, one plain-English question, class) and no recommendations.

Card fields (all required unless marked):

| Field | Content |
|---|---|
| `id`, `title` | Stable id (D1, D2) and a plain-English title |
| `decision` | One question, one choice. A script rejects a card whose decision contains two "or"-joined asks about different subjects |
| `why_now` | What breaks or waits if nobody decides |
| `glossary` | Every code, issue number or term used, each explained in a few words. Issue numbers carry a short description |
| `premises` | List of `{text, label, source_quote_id}`; labels from the table in section 3 |
| `class` | DECIDED, LOCKED, MOVED or OPEN (section 5) |
| `options` | At least 4 for OPEN cards: each with for, against, cost, and `advocate_file` |
| `pick` | Option id, confidence as a number plus a one-line basis (see section 6) |
| `validation` | Why the pick beats each other option, and what the verifier checked |
| `implications` | Each named related issue with what changes for it |
| `flips` | At least one condition per card, written as "if X, option Y wins" |
| `answer_lines` | One line per owner answer, saying what that answer does |
| `verification` | Verifier verdict per claim (section 7) |

Length rules. No word cap applies to the pack file or to a card shown in chat. The chat output rule is "never compress a decision deliverable": the only allowed shortening is the index. Five decisions are five messages, each ending in its own answer lines. There is no "accept all" question.

## 3. Authority labelling

Every premise carries exactly one label. Only the first three count as decided.

| Label | Meaning | Counts as decided |
|---|---|---|
| OWNER-ANSWER | Owner replied to a recorded question | Yes |
| OWNER-RULING | Owner settled a dispute in an issue or PR | Yes |
| OWNER-DIRECTION | Owner stated a direction, not a rule | Yes (as direction only) |
| AGENT-DEFAULT | Debated recommendation accepted for an agent (legend word ACCEPTED); reversible | No |
| AGENT-TRIAGE | Agent recommendation (DEFERRED, TRIMMED, MOOT) | No |
| INFERENCE | The pipeline's own reading | No |
| UNVERIFIED | Not checked, or failed verification | No |

Reading the legend. The legend reader (haiku, stage 1) reads the decision record and writes `legend-map.json`, mapping each state word to a label, with the quoted legend line as proof. A script then checks that every state word found anywhere in the evidence is a key in the map. Any word not in the map gets UNVERIFIED. A premise may be labelled OWNER-* only if its source quote has the owner's login as speaker (the caller passes `--owner-login`), or sits under a record row whose state word maps to an OWNER-* label. This is what makes the rule generic across records: only the map changes per record.

## 4. Evidence stage

Inputs, fixed list per decision: the issue body, every comment, each linked issue and PR (title, state, body, last 5 comments), the decision record files named by the caller, and any code path the decision names. One haiku collector per decision runs read-only `gh --repo <fork>` calls and reads files.

Output: `<run-dir>/evidence/<id>.json`, a list of items `{item_id, source (absolute path or URL), retrieved_at, quote, speaker}`. Quotes only. The collector may not write the words "recommend", "should", "better" or "decided" outside a quote (script grep rejects the file). The collector is not told the Coordinator's current view; its brief is the decision text and the source list.

Script check (this is the control for the main weakness, section 12): every `quote` is re-fetched by the script and must appear verbatim in its source. A failed quote is dropped and logged.

## 5. Classification stage

One sonnet classifier reads `evidence/*.json` and `legend-map.json` and nothing else. It does not see any earlier summary, brief or the Coordinator's view. For each decision it writes `{class, evidence_item_ids, authority_label, reason}`.

| Class | Rule | Minimum evidence |
|---|---|---|
| DECIDED | An owner-labelled premise answers this exact question | One quote labelled OWNER-* with the owner as speaker |
| LOCKED | Another decision, already DECIDED, forces this one | The id of that decision plus the quote showing the dependency |
| MOVED | Another issue now owns the question | That issue's number and a quote where it claims the question |
| OPEN | None of the above | List of what was searched |

Script rule: a DECIDED card with no OWNER-* quote is rewritten to OPEN and flagged "downgraded". A card whose only support is AGENT-DEFAULT can never be DECIDED. DECIDED, LOCKED and MOVED cards still get a short card (decision, evidence, label, what would reopen it); only OPEN cards go to the debate.

## 6. Debate stage

Only OPEN cards. Isolation is by file visibility, enforced by the runner giving each agent only the files named in its brief.

1. Option enumerator (sonnet). Input: evidence pack only. Output: 4 to 6 options. A script rejects the list unless it contains "Do nothing" and "Ask the owner to restate the question" and every option named in the sources.
2. Advocates (haiku, one per option, run in parallel). Input: the evidence pack and its own option. Not shown: other options' advocates, the classification, any pick. Output `advocates/<id>-<opt>.md`: strongest case, honest costs, and "what I could not support". Brief says: you win only if the judge finds your case true, so do not inflate.
3. Rebuttal (same haiku, second call). Each advocate sees only the strongest rival brief, chosen by a script from the judge's pre-score, and writes at most 150 words of rebuttal.
4. Judge (sonnet). Sees evidence, all briefs and rebuttals. Criteria are fixed in the skill file before the run: cost, reversibility, fit with owner-labelled premises, build risk. The judge scores each option 1 to 5 per criterion, picks, and gives confidence.

Confidence has a defined meaning: the judge's estimate that the owner, after reading the pack, would choose this option. The basis line must name the two strongest rivals and the margin. A bare percentage fails lint. This fixes the counterexample's "75%" that said nothing.

Models. Sonnet for enumerator, judge, classifier, verifier; haiku for collectors, advocates and the blind reader. No Opus anywhere. Different model per role matters less than isolation, so isolation is the control and model split is the cheap extra.

## 7. Verification stage

A fresh sonnet verifier gets a claim list built by a script, not by an author. The script extracts from every card each file path, line number, issue or PR number, question code, quote and count (for example "407 of 407"). Each claim gets VERIFIED, FAILED or UNVERIFIED with the command or file range used. FAILED and UNVERIFIED claims are rewritten in the card as UNVERIFIED by script, and the card shows the downgrade.

Checks that would have caught Q9 and Q17:

1. Label check (script). Each premise citing a question code must match the legend map by state word. The brief said "Q17 (owner, accepted)". The record says ACCEPTED, which maps to AGENT-DEFAULT. The card's label OWNER-ANSWER does not match, so lint fails.
2. Speaker check. The verifier opens the cited row and confirms an owner speaker exists. Q9 and Q17 have none.
3. Dependent-claim check. The card text "blocked by Q17" is only allowed when Q17 is OWNER-*; otherwise the script requires the phrase "blocked by an agent default".

## 8. Sensitivity stage

A sonnet agent reads the judge's score table and each card's premises. For every premise labelled AGENT-DEFAULT, AGENT-TRIAGE, INFERENCE or UNVERIFIED it answers: if this premise were reversed or lifted, which option wins? Output is a table `{premise, change, new_winner, new_confidence}` stored in `flips` and shown on the card. Lint requires one row per non-owner premise and at least one flip condition per card. A what-if the owner supplies later is rerun by this stage alone against the saved briefs, not by restarting the chain. This is the step that turned "E, 75%" into "staged D, 70%" in the exemplar.

## 9. Recording stage

Decide never writes to GitHub. It writes `recording-plan.md`, a list of proposed edits, each linked to a card and tagged with the owner answer that authorises it. The plan states, for each edit: the target (issue or file), a backup path, the instruction "re-read the live body immediately before writing", the merge rule (apply the edit around any change made since the backup), and a label on each inferred sentence ("inference, not an owner decision"). Edits happen only after the owner answers that card in chat, run by the Coordinator session, one edit per owner yes. Edits to issue 409's section, for example, are blocked until its card has an owner answer. The plan lint rejects any edit with no answer reference.

## 10. Failure modes and controls

| Root cause (02-PROCESS-EVALUATION.md section 6) | Control | Who enforces |
|---|---|---|
| 1. No definition of done | Blind-reader test plus lint gate (section 1) | Runner script, haiku reader |
| 2. No output schema | Card JSON schema; Markdown rendered by script (section 2) | `decide_lint.py` |
| 3. No authority vocabulary | Seven labels; legend map; label-to-state-word match (sections 3 and 7) | Script |
| 4. Self-debate by one primed agent | Option per advocate, isolated files, rebuttal, separate judge, classifier blind to prior views (sections 5 and 6) | Runner file visibility |
| 5. No claim verification | Script-built claim list, fresh verifier, scripted quote re-fetch (sections 4 and 7) | Verifier plus script |
| 6. Edit before review | Plan-only recording, owner answer required per edit (section 9) | Plan lint, Coordinator |
| 7. No sensitivity step | What-if table per non-owner premise (section 8) | Sensitivity agent, lint |

## 11. Skill, agents, scripts, test plan, cost

Split.

| Kind | Items |
|---|---|
| Skill (`sc-decide-protocol` plus command `/sc:decide`) | Stage order, role briefs, criteria, answer-line rules. It sets no model by hand; each agent file pins its model |
| Agents (5 files, installed to `~/.claude/agents/`) | `decide-collector` (haiku, Read, Grep, Bash read-only), `decide-advocate` (haiku, Read), `decide-reader` (haiku, Read), `decide-judge` (sonnet, Read), `decide-verifier` (sonnet, Read, Bash read-only). The classifier, enumerator and sensitivity roles reuse `decide-judge` with different briefs |
| Scripts (Python, run with `uv run`) | `decide_lint.py` (schema, labels, glossary, bundled asks, answer lines), `decide_quotes.py` (verbatim quote check), `decide_claims.py` (claim extraction and downgrade), `decide_render.py` (JSON to Markdown), `decide_run.py` (stage order, file visibility, rewrite cap) |

Reuse. `sc:adversarial` is not used for the debate because it merges artifacts into one; Decide needs advocates that stay separate. The finding-grader agent pattern (blind, JSON lines only) is the model for the reader. Whether the installed-only review-ledger skill can be depended on is UNVERIFIED, so Decide ships its own ledger of downgrades in the run directory. Installed primitives name only `~/.claude/...` paths and never `src/superclaude/`.

Test plan. Fixtures live under `tests/decide/`.

1. Golden exemplar. The five exemplar cards are hand-converted once to card JSON, with Q9, Q11, Q17 and Q18 labelled AGENT-DEFAULT. Lint must pass; the blind reader must pass on the rendered pack.
2. Counterexample. The counterexample text is converted to the closest card JSON. Lint must fail with these named findings: no glossary for "Q17" and "item 9"; options below 4; no `flips`; no answer line per card; bare "75%" with no basis; five decisions with one answer line. The blind reader must fail on "terms I could not understand" and on missing options.
3. Mutation tests. Change one label in the golden fixture from AGENT-DEFAULT to OWNER-ANSWER: lint fails. Delete a quote's source text: `decide_quotes.py` fails. Remove "Do nothing": the enumerator check fails.
4. Replay. Run Decide on issue 409's inputs with `--owner-login ironbelly`. Pass requires: Q9 and Q17 flagged AGENT-DEFAULT, Decision 3 of the original list stays classed DECIDED only through Q19, and the blind test passes. This replay is a manual gate before release, because it reads live GitHub.

Cost for 10 decisions of which 5 are OPEN, each with 5 options:

| Stage | Agent calls | Wall minutes |
|---|---|---|
| Legend and collectors | 1 + 10 haiku | 2 |
| Classifier | 1 sonnet | 2 |
| Enumerator | 5 sonnet | 2 |
| Advocates and rebuttals | 25 + 25 haiku | 4 |
| Judges | 5 sonnet | 3 |
| Verifier | 10 sonnet | 4 |
| Sensitivity | 5 sonnet | 2 |
| Blind reader, plus rewrites | 1 + about 3 haiku | 3 |
| Scripts | none | under 1 |

Total about 90 agent calls (roughly 55 haiku, 31 sonnet) and 20 to 25 minutes of wall time with the parallel stages run at once. Compared with the old process (5 agents, 2 minutes each, 4 of 40 claims checked) it costs about 18 times the calls and checks every claim.

## 12. Main weakness and cheapest control

Weakness: the evidence pack is a single point of failure. All advocates, the judge and the verifier lean on it, so a missed source or a wrong speaker label spreads to every card, and five isolated advocates then agree for the wrong reason. Haiku advocates can also be shallow.

Cheapest control: the scripted quote re-fetch in section 4, plus one coverage rule: the collector must list every source it searched, and the script fails the run if a source the caller named (a linked issue, a record file) has no quotes and no "searched, nothing relevant" line. It costs no agent calls. The owner sees the searched-sources list on each card, so a missing source is visible to a person in ten seconds.

Not covered by this design: whether the owner's login is the only owner speaker (a second owner or a reviewer would need a list in `--owner-login`), and legends written in a language the haiku legend reader misreads. Both surface as UNVERIFIED rather than as a wrong "decided".

