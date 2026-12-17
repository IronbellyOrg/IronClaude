# Decide pipeline: spec, variant 3 (architect lens: maintainability and extension scaffolding)

Status: candidate spec, 2026-11-27. Models named: sonnet and haiku only. No Opus anywhere.

## Design in one paragraph

Decide is ONE skill, `sc-decide-protocol`, that runs a fixed list of nine stages. Every stage reads typed files from the run folder and writes typed files back to it, and ONE script, `decide_check.py`, is the gate between stages. A stage that fails its gate cannot start the next stage. Agents only produce text and judgments; the script decides pass or fail on everything that can be checked mechanically. Extension points are data files (a legend map per decision record, a card template, a stage table), not code branches, so a new repo or record format needs a new data file and no code change. The pipeline never writes to GitHub. It writes a recording plan that the Coordinator executes only after the owner approves in chat.

Run folder: `<output dir>/decide-<run-id>/` (default `.dev/decide/<run-id>/`), holding `00-intake.md`, `01-evidence/`, `02-classification.json`, `03-debate/`, `04-verification.json`, `05-sensitivity.json`, `pack.md` (the durable decision pack), `06-blind-test.json`, `07-recording-plan.md`.

## 1. Definition of done (the blind-reader test)

The pack is done only when two checks both pass.

1. **Script check.** `decide_check.py pack` exits 0. It verifies the fields, labels, terms and one-decision-per-card rules in sections 2 and 3.
2. **Blind-reader check.** A haiku agent named `decide-blind-reader` is given ONLY `pack.md`: no run folder, no evidence, no chat, no repo access (tools: Read on that single path). For each card it fills a fixed form: `decision`, `why_now`, `options` (list), `pick`, `what_would_flip_it`, `authority_of_each_premise`, `unexplained_terms` (every word or code it could not understand). `decide_check.py blind-score` passes a card only if: every field is non-empty; the number of options equals the card's option count; `pick` names the same option letter as the card; the authority labels it reports match the card's; and `unexplained_terms` is empty.

Who runs it: the skill's orchestrating session spawns the reader and runs the script. The author never grades itself. The reader is haiku while authors are sonnet, so the reader is a different model tier and cannot silently share the author's habits. A failed card goes back to the author stage once with the reader's `unexplained_terms` as the only feedback; a second failure stops the run and reports the card as not done. No pack is shown to the owner as "ready" without a `06-blind-test.json` with all cards passing.

## 2. Output schema

**Durable file:** `pack.md`, one `## Decision N. <plain title>` card per decision, plus a `## Terms` glossary at the end and a `## Run facts` block (record read, date, models, counts of claims checked).

**Card fields (all required, in this order):**

| Field | Content |
|---|---|
| `decision` | One paragraph: what is being decided, in words a stranger knows. |
| `why_now` | What is blocked or what breaks if nobody decides. |
| `state` | One of DECIDED, LOCKED-BY (names the other decision), MOVED-TO (names the issue), OPEN. |
| `premises` | Table: premise, source (file path or issue link), authority label (section 3). |
| `options` | Table, 2 to 7 rows, letters A, B, C. Each row: option, for, against. MUST contain a "do nothing / leave as is" row and an "ask the owner" row unless the card is DECIDED. |
| `pick` | One option letter, confidence as a number plus a one-line basis ("of what": the share of verified claims favouring it, see section 6). |
| `validation` | Per rejected option: why it loses. Plus the claims the verifier checked and their result. |
| `implications` | Named issues or PRs, each with a few words saying what it is and what changes. |
| `flips_if` | List of conditions, each naming the option that would then win (section 8). |
| `answer_lines` | One line per option: "Answer X: this does ...". |

**Chat view:** the orchestrator posts ONE card at a time, copied from `pack.md` unchanged, with its `answer_lines`, then waits. No card is ever merged into a combined yes/no. The script rejects any `answer_lines` containing "all", "both" or "accept all".

**Length rules:** there is no maximum for a card. The only length rules are minimums (fields above non-empty, 2 or more options) and a ban on shortening: the chat view must be byte-identical to the file card, so the output style's short-reply cap cannot compress it (root cause 2 and the counterexample's failure).

## 3. Authority labelling

| Label | Meaning | Counts as decided? |
|---|---|---|
| OWNER-ANSWER | Owner answered a recorded question | Yes |
| OWNER-RULING | Owner ruled on a thread | Yes |
| OWNER-DIRECTION | Owner stated a direction | Yes |
| AGENT-DEFAULT | Agent-accepted recommendation, reversible, not an owner answer (the record's ACCEPTED) | No |
| AGENT-TRIAGE | Agent cut or deferral (record's DEFERRED, TRIMMED) | No |
| INFERENCE | Reading by the pipeline | No |
| UNVERIFIED | Not checked, or state word not in the legend map | No |

**Reading the record's legend.** The legend sits in the record's prose, so a haiku agent `decide-legend-reader` extracts it into `legend-map.yaml`: each state word, its label, and the verbatim legend line quoted. `decide_check.py legend` greps the record and fails if the quoted line is not present verbatim, so a hallucinated legend is caught. Every state word met later that is not in the map becomes UNVERIFIED. Maps are reusable: `legends/<record-name>.yaml` is cached with the record's git blob id and re-read when the id changes.

**The rule, enforced by script:** a premise row with label not starting OWNER can never appear under `state: DECIDED`, and the words "decided", "owner accepted", "owner ruled" are allowed in a card only inside a row whose label is OWNER-*. A premise that cites a record row whose state word maps to AGENT-DEFAULT and is labelled OWNER-* fails. A "blocked by" claim may cite only OWNER-* premises; AGENT-DEFAULT premises are shown as "default the owner can lift".

## 4. Evidence stage (stage 1)

Input: `00-intake.md`, written by the orchestrator, containing only the list of decision items (titles and issue links) and the record path. It must NOT contain the orchestrator's classification or leanings; `decide_check.py intake` fails on the words "recommend", "decided", "settled", "should".

Sources, each read by one haiku `decide-scribe` agent that writes `01-evidence/<source>.md`: the issue body and every comment; each linked issue; PRs merged since the issue was opened (title, state, merge date, files); the decision record(s); the code paths the items name (existence, signature, line). Each evidence line has a fixed shape: `claim | source path or URL | line or comment id | verbatim quote`. Scribes may quote and locate; the schema has no field for opinion, and the script rejects lines lacking a quote. `decide_check.py evidence` also confirms every quoted string occurs in the cited file (grep), so the pack's raw material is verified at the source before anyone reasons on it.

## 5. Classification stage (stage 2)

One sonnet agent `decide-classifier` reads only `01-evidence/` and `legend-map.yaml` and writes `02-classification.json`: per item, `state` (DECIDED, LOCKED-BY, MOVED-TO, OPEN), `evidence` (evidence line ids), `authority` (label of the strongest premise). The script enforces the section 3 rule: DECIDED needs at least one OWNER-* premise with a dated source; LOCKED-BY needs the locking decision's own id and its label; MOVED-TO needs an issue link the verifier will open. Only OPEN items go to debate. A DECIDED item still gets a card, short but complete, so the reader sees why it was removed.

## 6. Debate stage (stage 3)

Per OPEN decision the orchestrator writes a **blind brief**: the evidence pack and the question only. It does not say what was classified, what any default is, or what the Coordinator thinks. The brief is the same file for every advocate.

- **Advocates:** one sonnet agent per option, each isolated (a separate spawn that never sees the others). Mandatory positions: every option the evidence names, plus "do nothing" and "ask the owner". Minimum 4 advocates. Each writes the best case plus the cheapest test that would disprove it.
- **Rebuttal round:** a haiku agent per option reads all round-1 cases and writes at most 150 words attacking the strongest rival.
- **Judge:** one separate sonnet agent `decide-judge` sees both rounds and the evidence, not the classification. It scores each option on four fixed criteria (cost, reversibility, evidence strength, fit with OWNER-* premises) and names a pick. Confidence is stated as "N of M verified claims support the pick", never a bare percentage.
- **Straw-man control:** the script fails a debate if any option has fewer than 3 evidence-cited claims, so "nobody defended C" cannot pass silently.

## 7. Verification stage (stage 4)

`decide-verifier` (sonnet, tools Read, Grep, Glob, Bash for read-only `gh ... --repo IronbellyOrg/IronClaude` and `git show`) receives `claims.json`, a flat list extracted by script from the debate files: each file, line, issue, PR, and label claim, one per row. It re-checks every claim, not a sample, and marks each CONFIRMED, FAILED or UNVERIFIABLE. The orchestrator may not hand it any conclusion. Verifier output goes through `review_ledger.py` (installed-only; see section 11) if present, else a plain `04-verification.json`; either way the script is the only writer.

Gate rules: a FAILED claim is removed from the card or the card's pick is re-judged; an UNVERIFIABLE claim is printed with the label UNVERIFIED. Checks that would have caught the Q9 and Q17 error: (1) every "Q-number says X" claim is compared with the legend map's state word for that row; ACCEPTED on a claim labelled OWNER-* is a FAILED claim; (2) every "owner said" claim must carry a dated source quote; (3) the brief's own premises are re-derived from `01-evidence/` rather than trusted.

## 8. Sensitivity stage (stage 5)

For each OPEN card, a sonnet agent `decide-sensitivity` lists every premise labelled AGENT-DEFAULT, AGENT-TRIAGE, INFERENCE or UNVERIFIED (a premise with an owner label is not varied unless the owner asks). For each it flips the premise, reruns the judge's four-criterion table, and records whether the pick changes. Output: `flips_if` rows of the form "if <premise> is lifted, option <letter> wins because <reason>". The script requires `flips_if` to be non-empty on every OPEN card; "none" is accepted only if the agent lists each premise it tested. This is the step that changed Decision 1 in the exemplar.

## 9. Recording stage (stage 8 to 9)

Decide never writes to GitHub. `07-recording-plan.md` is written after the owner has seen and answered the cards in chat, and lists exact edits: target issue, backup path, what text changes, and each statement's authority label. The Coordinator executes it only after an in-chat go, with these steps, run by script `decide_record.py plan-check`: save the old body to the run folder; re-read the live body immediately before writing; diff against the saved body and, if another session edited it, merge around that edit; write only OWNER-* premises as "decided" and wrap every other as "(inference)", "(agent default)" or "(unverified)"; save the after-body. Plan-check fails if a card the owner has not answered appears in the plan.

## 10. Failure modes to controls

| # | Root cause (02-PROCESS-EVALUATION.md, section 6) | Control | Enforced by |
|---|---|---|---|
| 1 | No definition of done | Blind-reader test and script gate | `decide_check.py pack`, `blind-score` |
| 2 | No fixed output schema | Card template and field list, chat view equals file | `templates/card.md`, script |
| 3 | No authority vocabulary | Seven labels, legend map, OWNER-only decided rule | `legend`, `pack` checks |
| 4 | Self-debate by one primed agent | Blind brief, isolated advocates, separate judge, mandatory do-nothing and ask-owner | `debate` check, agent file tool lists |
| 5 | No claim verification | Verifier checks every claim, UNVERIFIABLE shown as UNVERIFIED | `claims.json`, ledger |
| 6 | Edit before review | No GitHub writes before an in-chat go; plan-check | `decide_record.py` |
| 7 | No sensitivity step | Stage 5 with required `flips_if` | `pack` check |

## 11. Skill, agent and script split

**Skill** (orchestration, no judgment text): `sc-decide-protocol`. **Command:** `/sc:decide`. **Agents** (one job each, pinned model, no model parameter at spawn, as `issue-worker-t1` does): `decide-scribe` (haiku), `decide-legend-reader` (haiku), `decide-classifier` (sonnet), `decide-advocate` (sonnet), `decide-rebutter` (haiku), `decide-judge` (sonnet), `decide-verifier` (sonnet), `decide-sensitivity` (sonnet), `decide-author` (sonnet, writes the card from stage outputs), `decide-blind-reader` (haiku). **Scripts** (everything checkable): `decide_check.py` with subcommands `intake`, `legend`, `evidence`, `classify`, `debate`, `claims`, `pack`, `blind-score`; and `decide_record.py plan-check`.

**Installed file layout** (reached with the user-level path first, then the project `.claude/` copy, per the dual-surface rule):
- `~/.claude/commands/sc/decide.md` (invokes the skill, blocking)
- `~/.claude/skills/sc-decide-protocol/SKILL.md`
- `~/.claude/skills/sc-decide-protocol/refs/stages.md` (stage table: inputs, outputs, gate)
- `~/.claude/skills/sc-decide-protocol/refs/labels.md`, `refs/card.md`
- `~/.claude/skills/sc-decide-protocol/templates/card.md`, `templates/brief.md`
- `~/.claude/skills/sc-decide-protocol/scripts/decide_check.py`, `decide_record.py`
- `~/.claude/skills/sc-decide-protocol/legends/` (cached legend maps)
- `~/.claude/agents/decide-*.md`

Maintainers edit the matching files under `src/superclaude/` and run `make sync-dev`; no installed file names a `src/superclaude/` path. Scripts run with `uv run`. **Reuse:** the finding-grader pattern (reads no files, replies JSON lines) is copied for the blind reader; `sc-adversarial-protocol` is reused only for its merge step if the owner wants a merged option set; `review_ledger.py` is used when `~/.claude/skills/sc-review-ledger/` exists (UNVERIFIED that it can be depended on, check at build time), with a built-in fallback so the pipeline does not depend on it. The stage table in `refs/stages.md` is data the orchestrator reads, so adding a stage means a table row plus an agent file.

## 12. Test plan

Fixtures in `tests/skills/decide/fixtures/`: `exemplar.md` (03-EXEMPLAR), `counterexample.md` (04), `409-inputs/` (the frozen evidence: issue, comments, the record and its legend line, the five debates), and mutations. Run with `uv run pytest tests/skills/test_decide_protocol.py`.

- Exemplar: `decide_check.py pack` exits 0 and blind-reader scores all five cards (live, run on release, not in CI).
- Counterexample: the script exits non-zero with at least these errors: no options table, `Q17`, `Q9`, `item 9` unexplained, bundled "accept all five", no `flips_if`, no glossary.
- Replay of 409: the legend reader maps ACCEPTED to AGENT-DEFAULT; the pack labels Q9, Q11, Q17, Q18 AGENT-DEFAULT; none appears under DECIDED or as a blocker.
- Mutations: flip Q9 to OWNER-ANSWER, delete one option, remove the do-nothing row, remove a glossary entry: each must fail with the specific message.
- Unit tests for `blind-score` on canned reader outputs, and a test that the legend check rejects an invented legend line.

## 13. Cost

For a 10-item list that yields 4 open decisions, one run is about: 5 scribes, 1 legend reader, 1 classifier, 4 decisions x (4 advocates + 4 rebutters + 1 judge) = 36, 4 verifiers, 4 sensitivity, 1 author, 5 blind readers: about 57 agent calls (about 30 sonnet, about 27 haiku). Wall clock with waves in parallel: evidence 3 min, classify 2, debate 6, verify 5, sensitivity 3, author 3, blind test 2, script runs under 1 minute: about 25 minutes. Roughly 4 to 6 times the old process, which was 5 agents at 2 minutes each.

## 14. Main weakness and cheapest control

**Weakness:** the whole design rests on `legend-map.yaml`. If the legend reader misreads a record's prose, every label downstream is confidently wrong, and the script only checks that the quoted line exists, not that the mapping is right. **Cheapest control:** show the legend map to the owner as the first chat message of every run on a new record (one table, three lines of context, answer lines "Yes, labels are right" and "No, fix: ..."), and cache it by blob id so the check is paid once per record version. Cost: one owner reply per new record, none after.
