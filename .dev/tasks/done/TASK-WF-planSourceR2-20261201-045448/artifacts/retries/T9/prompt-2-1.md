Review one task for spec compliance.

Task brief: ## Task 9: Write the comparison design (G3)

Depends on: Task 6, Task 8

Read, with read-only `gh issue view`, issues 611 and 346 (611 is open; reading it is allowed). Add part two to `docs/reference/complexity-evaluator-evaluation.md`: the measured comparison, scripts baseline first. Arms in order: the scripts baseline (scripts gather the facts, fixed questions, a fixed rule gives the band); a small LLM that gathers the evidence and phrases the fixed questions; Jev answering the typed questions with the fixed rule turning probabilities into a band; and the combinations the issue lists (Jev scores first and an LLM explains; LLM only). For each arm: inputs, who writes the questions, what is measured (agreement with the reference bands of the labelled set, miss size in bands, cost, latency), and the keep rule (kept only if it beats the scripts baseline on the labelled set by a margin Clay fixes before the run). Add the gates from the sources: freeze the labelled set and the margin before any run; public fixtures only; a precision gate against independent labels before Jev is enabled (operations guide line 288; the earlier trial in issue 346 was right on 6 of 24); no live Jev call and no paid run without Clay's go; follow the structure of issue 611. List what Clay must provide before a live run and propose one follow-up issue per arm worth testing as text only, not filed.

Acceptance criteria:
T9.AC1: The document lists the arms in the order baseline, small LLM gatherer, Jev, combinations, with a keep rule for each.
T9.AC2: It states that no live Jev call and no paid run happened for this issue and that none may happen without Clay's go.
T9.AC3: The labelled-set size and the split (24 fit, 12 holdout) are referenced from the framework document, not restated with different numbers.
Global constraints: - Python only through UV (`uv run pytest`, `uv run python`, `uv run ruff`). No live Jev call and no paid model run.
- GitHub is read-only: `gh issue view`, `gh issue list`, `gh pr view` and `gh api` GET calls on IronbellyOrg/IronClaude are allowed on any issue whatever its state (the sibling issues 721, 898, 899, 930, 921, the evidence issues 923, 520, 549, 611, 346, and the labelled items). No comment, label, edit, close or any other write. Open issues are read, never scored or relabelled; the labelled set uses closed issues only.
- Do not edit the claim rubric (`src/superclaude/skills/sc-issue-protocol/refs/claim.md`), the Complexity field logic (`refs/labels.md`), any issue template, or any file of the sibling issues 721, 898, 899, 930 and 921.
- Do not stage `.claude/` mirrors; `.dev/tasks/` is always staged, and so is `.dev/issues/923/` (M-01). Review folders under `.dev/reflect/` stay on disk, are not staged and are not part of the change set.
- Delivery files: `scripts/complexity_facts.py`, `tests/complexity_facts/__init__.py`, `tests/complexity_facts/test_complexity_facts.py`, `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`. Evidence goes under `./artifacts/` of this package.
- The area rule is one rule, defined in Task 1 and stated in Task 5: product areas only. `src/superclaude/skills/<name>/...` is `skills/<name>`; `src/superclaude/cli/<name>/...` is `cli/<name>`; every other file under `src/superclaude/` (flat folders agents, commands, core, hooks, and the top-level files of skills and cli) is `<first folder under src/superclaude>`; `docs/...` is `docs`; `scripts/...` is `scripts`; any other first segment (for example `.github`) is its own area; paths under `tests/` are reported as `tests`, paths under `.dev/` and `plugins/` and files at the repository root as `meta`, and `tests` and `meta` never count as an area.
Start sha: a29511cdfe18d8494d1206bb856731c9daa9ddd6
Diff against the start snapshot: Changed file docs/reference/complexity-evaluator-evaluation.md (full text):
# Complexity evaluator: where it lives, and how to compare scorers

Issue 923 asks for one reusable way to score how complex a piece of work is. [complexity-framework.md](./complexity-framework.md) defines the factors, the area rule and the bands. This page answers the two questions that framework leaves open: where the evaluator that applies the framework should live (goal G2, part one), and how to test whether a model can score better than a script (goal G3, part two).

**Status: an evaluation and a recommendation. Nothing is built or changed by it.** No live Jev call and no paid model run was made to write it, and nothing was posted to GitHub.

Issues read for part one, with read-only `gh issue view`: **520** (Centralized Review Panel, open) and **549** (Review-Panel Merged Efforts, open).

## Part one: where the evaluator lives (G2)

### The evaluator, in two jobs

The evaluator has two jobs. The first is to gather facts and compute: find the areas a change touches, add the scores and turn the sum into a band. That is plain code, and `scripts/complexity_facts.py` already does it (`area_of`, `areas_of`, `facts_from` and `band`). The second is to judge: read the text of an issue and give each of the seven factors a score from 0 to 3. That needs a reader, which is a person, a language model or Jev. Where the evaluator "lives" is mostly the question of where these two jobs sit and who calls them.

### What was read for this part

| Source | What it shows |
|---|---|
| `uv run superclaude review panel resolve --help` | The command takes `--template`, `--tiers`, `--env`, `--run-id`, `--kind`, `--seed`, `--sequence`, `--hard-exclude-class` and `--strict-distinct`, and "prints the reviewers of a panel as JSON (schema review-panel-resolution/1)". It picks models. It takes no text to review and no question to score. |
| `src/superclaude/cli/review/panel.py` lines 1 to 10 | The module is "Reviewer panel template, tier aliases and deterministic resolution". A slot names a tier and a strategy; the model lists live only in the tier file. |
| `panel.py` lines 37 to 46 | `_PANEL_KEYS` is `schema`, `template_id`, `version`, `description`, `distinct_across_slots`, `apply_to`, `slots`. `_SLOT_KEYS` is `slot_id`, `tier`, `count`, `strategy`, `seed`. |
| `panel.py` lines 160 to 255 (`validate_panel`) | Unknown keys are errors, at panel level (lines 174 to 176) and at slot level (lines 214 to 216). The schema must equal `review-panel/1` (lines 177 and 178). `apply_to` must be a subset of `first` and `re-review` (lines 189 to 196). Exactly one slot must be `fixed`, the anchor (lines 245 and 246). The total must be 1 to 8 reviewers (lines 247 and 248). |
| `panel.py` line 73 | `_REFLECT_MAX_REVIEWERS = 3`: a template whose id starts with `reflect-` may have at most 3 reviewers. |
| `panel.py` lines 585 to 727 (`resolve`) | Each reviewer in the output has `reviewer_id`, `slot_id`, `tier`, `alias`, `strategy`, `seed`, `model`, `model_name`, `fallback_depth`, `stand_in`, `fallbacks` and `launch` (lines 686 to 700). There is no role, no prompt and no payload. |
| `panel.py` lines 427 to 443 (`packaged_panel`) | A packaged template is a data file, `review-panel.<name>.json`, picked with `@<name>`. Adding one needs no code. |
| `src/superclaude/cli/review/data/` | Eleven JSON files: `review-default.json`, `review-tiers.default.json` and nine panel templates (`classic`, `live7`, `wonsol`, and six `reflect-*` ones). Every template is a list of tier slots, and the tier file names no Jev model (a search for "jev" finds nothing in it). |
| `docs/reference/review-panel-live7.md` lines 29 and 35 | The `tier5*` aliases are copied into output and telemetry only, "nothing in this repository launches a reviewer through them"; and "the product panel chooses models only". |
| `docs/docs-product/ops/jev-litellm-gateway-operational-guide.md` lines 52, 58 and 288 | The response must have a probability total of 1 within 0.02; "Jev is a decision API, not a chat model: it returns typed answers with probabilities, so it does not go through `/chat/completions`"; and "Re-evaluate enabling Jev only after a seam passes a precision gate against independent labels." |
| Issue 520 | The panel is to be unified for spec-panel, workflow and reflect. "The final shared interface, the complete list of additional callers and the decision to change reflect's default engine are Not known yet." |
| Issue 549 | The unification plan is not written yet, and "no change to reflect contract 1.8.0 before the plan says so". Out of scope there: building the unified core. |

### G2: can the evaluator be hosted in the Review Panel?

**No.** The reasons, each from the reading above:

1. **The panel chooses models, nothing else.** Its output is a list of reviewers with models (`panel.py` lines 686 to 700) and the product panel "chooses models only" (`review-panel-live7.md` line 35). Scoring needs the text and the factor definitions to go to a judge and a score to come back. The panel has nowhere to carry either.
2. **The template has no slot for a scorer or an evidence step.** A slot has five keys (`_SLOT_KEYS`, line 46) and anything else is an error (lines 214 to 216).
3. **The template shape is a review loop.** One fixed anchor, 1 to 8 reviewers and a first or re-review round (lines 189 to 196 and 245 to 248) fit a loop where reviewers find defects. A score of seven factors is one judgement, not a loop.
4. **Jev cannot sit in a slot.** A slot names a tier alias, and the tier file lists only the gateway's models and no Jev model. Jev is a decision API that takes typed questions and returns probabilities (guide line 58), and the guide says not to enable it before it passes a precision gate against independent labels (line 288).
5. **The panel is being reshaped by other work.** Issue 520 says the shared interface is not known yet, and issue 549 holds the plan that will decide it. A schema change for the evaluator now would land in the middle of that.

**The smallest change if the answer were yes** (so the cost is on record): add an optional slot key `role` (`reviewer`, `scorer` or `evidence`) to `_SLOT_KEYS` (line 46); bump `PANEL_SCHEMA` (line 25) to `review-panel/2` and accept both values in `validate_panel` (lines 177 and 178); carry `role` into each reviewer of `resolve` (line 686 onward); add a packaged template with one scorer slot and one evidence slot; add tests for the new key and for the old schema still passing. That is a change to `panel.py`, its tests and the data folder, and it still builds no scorer: something else would have to call the model, hand it the text and read the score.

**What the panel can do with no change at all:** choose which models score. A new packaged template (`review-panel.<name>.json`, a data file, `panel.py` lines 430 to 443) could name a few tiers, and `superclaude review panel resolve --template @<name> --run-id <id>` would print the models. That is useful for the model comparison in part two. It makes the panel a supplier of model names, not the home of the evaluator.

### The three candidates, on the same criteria

| Criterion | A. Extend the Review Panel | B. A standalone skill that consumer skills call | C. A script library with a CLI |
|---|---|---|---|
| What it is | The change above: a `role` key, schema 2, a scorer slot and an evidence slot | A skill, shaped like `sc:impact-protocol`, that gathers facts, scores the factors and writes a contract file | The code of `scripts/complexity_facts.py` (areas, facts, band) moved into the package as a CLI such as `superclaude complexity facts` and `superclaude complexity band` |
| Who judges the text | Not defined: the panel only picks models | The agent running the skill, or a fresh subagent it starts (as the scorer of this work was) | Nobody: the caller supplies the seven scores. The CLI does the sum and the band. |
| How a consumer skill calls it | Through `superclaude review panel resolve`, then it must call the models itself | `> Skill sc:complexity-protocol <issue or text> --output-dir <dir> --caller <skill>`, then read only `return-contract.yaml`. This is how `sc-implement-protocol` already calls `sc:impact-protocol` (`SKILL.md` lines 140 and 153; `--caller` and the contract in `sc-impact-protocol/SKILL.md` lines 30, 34 and 71) | A shell command: `uv run superclaude complexity band --scores 1,2,0,0,1,0,0`, or a Python import |
| What it reads from the framework document | Nothing at run time; the definitions would be in prompts of the caller | The factor definitions, anchors and the area rule. An installed skill runs in other projects where `docs/` does not exist, so the skill has to ship its own copy of those definitions in its `refs/`. Then there are two copies (skill and document) unless one is the source and the other points at it. | Nothing at run time: the area rule and the cutoffs are code constants, and `test_labelled_set_table_matches_band` pins the document's table to them |
| Python callers (a pipeline, a hook) | Yes, through the CLI | No: a skill is called from a Claude session, not from Python | Yes |
| Smallest change to start | `panel.py`, tests, data (above) | A new skill folder with `SKILL.md`, a `refs/factors.md` and a contract schema, plus a plugin mirror and a sync | Move the file under `src/superclaude/cli/` and register a command group; keep the tests |
| Fit with "one evaluator, consumers read the band" | Weak: the panel returns models, not bands | Good: one entry point and one contract file with scores and band | Good for the band and the facts; the judging step stays outside it |
| Conflict with other work | High: the panel is being unified under issues 520 and 549 | Low | Low |
| Main risk | Builds a slot that nothing can fill | Two copies of the factor definitions; a judge that costs tokens on every call | The scoring step is left to every caller, so callers may score differently |

### Recommendation

**Candidate C now, with B added later only if the model comparison in part two shows that a model or Jev should do the judging.** Reasons: the deterministic part (areas, sum, band) is the part that must never differ between callers, it already exists and is tested, and it needs no decision from the owner about which judge to use. A skill (B) is worth building when there is a judge to wrap, and part two is the test of that. The Review Panel (A) is not the home: it may supply model names for the comparison.

One thing has to happen for C to serve installed skills: the code lives in `scripts/` today, and `scripts/` is not installed with the package. Moving it under `src/superclaude/cli/` is part of the "smallest change to start" above.

### The decision that remains open (D2-c)

The owner answered decision D2 on issue 923 with `D2-c` on 2026-11-30: where the evaluator lives is decided after this evaluation, and the evaluation should test a standalone skill that consumer skills call as one candidate (candidate B above does). The evaluation is now written, so the decision that is left for the owner is:

- **Where does the evaluator live?** Recommended: C now, B later if part two supports it, A not at all.
  - Yes (C now): the next piece of work moves the script into the package as a CLI and registers it.
  - No, B first: a skill is built first and carries a copy of the factor definitions.
  - No, A: the panel schema changes, which collides with issues 520 and 549.

Until the owner answers, nothing here is wired into any caller.

### What this part did not check

- It did not run a model or Jev to score anything.
- It did not check that the `reflect-*` templates or the review loop would accept a new template id such as `complexity` beyond reading `validate_panel`, and it did not run `resolve` on a new template.
- It did not read the code of issue 520's callers (spec-panel, workflow, reflect); it relied on the issue text for their state.

## Part two: how to compare scorers (G3)

Issues read for part two, with read-only `gh issue view`: **611** (Jev preflight step 2, open) and **346** (document review loops, closed). Issue 611 is the model for the structure: freeze the labels, fix the margin before the run, record every answer, then write the decision.

**No live Jev call and no paid model run happened for this issue, and none may happen without Clay's go.** Everything below is a design. Nothing in it has been run, built or filed.

The owner's answer on issue 923 (decision D3, `D3-c`, 2026-11-30) fixes the order: scripts first as the baseline; a small model that gathers evidence, and Jev itself, are tested only after the scoring framework and a hand-labelled set exist, and each is kept only if it beats the scripts baseline on that set. Jev is used only if it is shown to work.

### What was read for this part

| Source | What it gives this design |
|---|---|
| Issue 611, "Proposed Solution" and "Needs from the owner" | The steps to copy: public fixtures only, labels frozen before any run, one request per item with a Choice and a companion Noul ("does any of these fit?"), model `jev-1.14.0` and not the alias, a Noul between 0.3 and 0.7 counts as "not settled", the question wording kept in one file, a failed call is an error and never a "no", record per item the label, the answers, the probability and the latency, and report accuracy, abstain rate, cost, median and slowest latency and the disagreements. The owner fixes the margin before the run. Before any live call the owner must say yes to sending the prompts to TypeSafe, give a budget (under $1 is enough: about $0.00004 per call at $0.042 per million input tokens) and allow the use of `TYPESAFE_API_KEY`, which is never printed or stored. |
| Issue 346 (closed) | Its own text is about review loops that do not converge and contains no Jev result (a search of its body and 11 comments for "jev" finds nothing). The Jev trial that the operations guide attributes to the 346 experiments is in the operations guide and in the results file the guide cites, both listed below. |
| A comment on issue 611 | The gateway route answered 401 because the key was not set on the gateway when the comment was written. Not re-checked here. |
| `docs/docs-product/ops/jev-litellm-gateway-operational-guide.md` lines 52, 58, 76 and 288 | A response is checked for a probability total of 1 within 0.02; Jev is a decision API, not a chat model; the earlier trial result (next row); and the rule to enable Jev only after a use passes a precision gate against independent labels. |
| `.dev/research/346-review-loop-experiments/p20/label/RESULTS-A2-LABELS.md` lines 19 to 21 (the result the guide cites for issue 346) | The one Jev use that was labelled blind: Jev's `cannot_pass` was right on 6 of 24 sampled packets (25%), 4 of 24 by exact match, and did not separate flawed from sound checks (Fisher exact p = 0.72). Estimated precision was about the base rate. |
| [complexity-framework.md](./complexity-framework.md), sections Bands, Labelled set and Agreement | The labelled set, its reference bands, its fit and holdout split and the agreement of the scores with the bands. This page uses the set and the split as that document defines them and does not restate them. |

### Gates that apply to every arm

1. **Freeze first.** The labelled set (its items, reference bands and split, as the framework document defines them) and the margin are frozen before any arm runs. The hashes of the frozen files are logged the way `artifacts/ledger.txt` logged them for the framework.
2. **Fit items tune, holdout items judge.** Any threshold, prompt wording or conversion rule may be tuned on the fit items only. The keep rule is read on the holdout items only, once, after the tuning is frozen. Nothing is changed after the holdout result is seen. The holdout items were already used once, in the framework document's fit check, and their reference bands were seen before the cutoffs were chosen (the Bands section says so), so a holdout result is weaker evidence than a fresh set would be. Clay either adds fresh items, labelled and frozen before the run, or accepts the weaker evidence, and the decision says which.
3. **The labels are one agent's.** The reference bands were written by one agent and nobody else has checked them. Before a margin means anything, Clay or a reviewer re-scores 5 items, blind. The framework document asks for 5 and does not name them, so Clay or the reviewer picks them, and at least two should be holdout items. If those do not fall within one band of the table, the labelled set is fixed first.
4. **Public fixtures only.** Every item is an issue of this public repository, as in issue 611. No private repository and no private text goes to any model.
5. **A precision gate before Jev.** Jev is not enabled for any consumer until a use passes a precision gate against independent labels (operations guide line 288). The earlier trial did not: 6 of 24 right. The Jev arm below is that test for this seam, so its result decides only whether to run more, never whether to wire it in. Clay fixes the pass level before the run and writes it next to the margin. Independent labels exist only for the re-scored items (5 items, so about 35 factor labels), which makes the gate thin. The Jev client also refuses packets with owner names, absolute home paths or GitHub URLs (operations guide line 55), so an item whose text has them is scrubbed first or recorded as an error.
6. **No live Jev call and no paid run without Clay's go**, arm by arm. A go for one arm is not a go for the next.
7. **Record everything.** For every item and every arm: the arm's answer for each factor, the computed band, the reference band, the probability where there is one, the cost and the latency. A failed call is recorded as an error and counted, never as an answer.
8. **Question wording in one file**, written before the run and hashed with the rest.
9. **No arm sees the outcome.** The inputs of every arm are the fields of `issue-inputs.json` of the framework work (number, title, kind, labels, body size, referenced issues, areas named and the text). No arm receives `pr`, `pr_skipped`, `comments`, `state`, `state_reason`, `closing_prs` or any reference band, which are the outcome fields the reference bands were built from.

### The arms, in the order they run

Every arm ends the same way: the fixed rule (`band` in `scripts/complexity_facts.py`) turns seven factor scores into a band. What differs is who produces the seven scores. What is measured is the same for every arm: how often the computed band equals the reference band, how far a miss is in bands (one step or two), the cost of the run, and the latency per item (median and slowest).

| Arm | Inputs | Who writes the questions | What judges the text | Extra measure |
|---|---|---|---|---|
| 0. Scripts baseline | The input fields only (gate 9): `areas_named`, `referenced_issues` and `body_chars` as `scripts/complexity_facts.py` gives them, the kind of the item as the labelled set records it, and counts that the new rule file computes from the text itself (checklist items, listed options) | Nobody at run time: the seven factor definitions are the fixed questions | Code only: bucket rules turn the facts into scores (areas into Breadth, referenced issues into Coupling, text size and checklist count into Size, phrases such as "Not known yet" into Unknowns, words such as owner, approve and decide into Authority, a count of listed options into Options, words such as security, delete and release into Consequence) | None; it is free to run |
| 1. Small LLM gatherer | The same facts plus the text of the item | The fixed questions are the factor definitions; the model phrases each for the item and answers with a quote from the text as evidence | A small model chosen by Clay from the lowest tiers (issue 923 names Haiku or Luna) | Share of answers with no usable quote; failures of format |
| 2. Jev | The same facts plus the evidence of arm 1 (or of arm 0 if arm 1 is not kept) | The author of this design writes one typed question per factor (a Choice over 0 to 3, with a companion Noul "is there enough in the text to score this factor?"), once, frozen | Jev, model `jev-1.14.0`. A Noul between 0.3 and 0.7 is "not settled" and the factor takes the arm 0 value, counted separately | Share of factors "not settled"; the probability on right and wrong answers (calibration) |
| 3a. Jev scores, an LLM explains | Arm 2's scores | As arm 2, plus a fixed prompt for the explanation | Jev gives the scores; the LLM writes one line of reason per factor and may not change a score | A person (Clay or a reviewer) reads 5 explanations and says whether each fits its score |
| 3b. LLM only | The text of the item and the factor definitions, with no script facts | Fixed questions, as arm 1 | A small model, as arm 1 | Compared with arm 1 to see whether the script facts help |

**Keep rule, the same for every arm and fixed before the run.** An arm is kept only if, on the holdout items, it beats the scripts baseline by at least the margin Clay fixes before the run, and it is not worse than the baseline on the fit items. A kept arm is then compared with the arms before it in the order, and the cheapest kept arm that is within the margin of the best one wins. The margin is Clay's to fix. One point to give Clay when fixing it: the holdout set is small, so one item is a large share of the result and a difference of one or two items cannot be told from noise. The margin should therefore be written as a number of items, not as a percentage.

Rules by arm:

- **Arm 0 is kept by default; it is the bar.** It runs first because it costs nothing. If arm 0 already equals or beats the agreement on the holdout items that the framework document reports for its table (scored by a fresh subagent, in the Agreement section), no model is needed and the rest is stopped.
- **Arm 1 is kept only if it beats arm 0 by the margin.** Its cost per item and latency are weighed against the gain and written in the decision.
- **Arm 2 is kept only if it beats arm 0 by the margin and also passes the precision gate (gate 5).** The gate is read on the factors Jev scored with a settled answer, against the labels of the items that Clay or a reviewer re-scored independently. Failing the gate means Jev is not enabled, whatever the margin.
- **Arm 3a is kept only if arm 2 is kept** and the person reading the explanations judges them to fit their scores. It adds an explanation and never changes a band.
- **Arm 3b is kept only if it beats arm 0 by the margin.** It is then compared with arm 1 on the same items: if arm 1 is within the margin of arm 3b, arm 1 wins on cost (the general rule above), and the comparison is written down as the answer to whether the script facts help.

The arms run in this order: 0, 1, 2, then the combinations. An arm that is not allowed to run (no go, no key, no budget) is skipped and recorded as not run; it is never filled in with a guess.

### What Clay must provide before a live run

| Needed | For which arm | Why |
|---|---|---|
| A yes to sending the public issue texts to a model, arm by arm | 1, 2, 3a, 3b | Issue 611 asks for the yes before any live call |
| The margin, as a number of items | all | It must be fixed before any run |
| A budget cap for each paid arm | 1, 2, 3a, 3b | Issue 611 says under $1 is enough for Jev; the small model's budget is Clay's call |
| Which small model | 1, 3a, 3b | Issue 923 names Haiku or Luna; Clay picks |
| `TYPESAFE_API_KEY` set on the gateway (a comment on issue 611 says it was not) and a re-check of the route | 2, 3a | The key is never printed or stored |
| Which 5 items to re-score, and the re-scoring itself by Clay or a reviewer, blind | all | The labels are one agent's, and the framework document names no items |
| The pass level of the precision gate, and whether to add fresh holdout items | 2, 3a, and the keep rule of every arm | See gates 2 and 5 |
| A go for each arm | all | A go for one arm is not a go for the next |

### Follow-up issues, proposed as text only (none is filed)

Each is one issue per arm worth testing. Titles and the first lines are drafts for the owner to accept, change or drop.

1. **"Complexity evaluator: build the scripts baseline (arm 0) and measure it on the labelled set"** Build the bucket rules that turn the script facts into seven scores, run them on the labelled set of issue 923, and write the agreement next to the table of the framework document. Free to run, so it can start first. Done when: the baseline's agreement, miss sizes and run time are in the framework document and the rule file is hashed in the ledger. Needs: the framework's labelled set and the re-score of 5 items.
2. **"Complexity evaluator: test a small model as evidence gatherer (arm 1)"** Run the fixed questions through the small model Clay names, on the fit items first and the holdout items once, and apply the keep rule. Blocked by 1 and by Clay's margin, budget and go.
3. **"Complexity evaluator: test Jev on the typed factor questions (arm 2) against the precision gate"** Write the typed questions once, run them only with Clay's yes, key, budget and go, and read the result against the gate of the operations guide line 288. Blocked by 1, by 2 if arm 2 uses its evidence, and by the key on the gateway. No wiring into any consumer comes from this issue.
4. **"Complexity evaluator: combinations (arms 3a and 3b)"** Only if arm 1 or arm 2 is kept. Two small runs (3a needs a kept arm 2, 3b needs arm 1 to compare with) and the person's reading of 5 explanations. One issue is proposed for both because they share the same inputs, and it is not worth filing before an earlier arm is kept.

### What this part did not check

- It ran no model, no Jev call and no script rule: every number about the arms is a design choice, not a measurement.
- It did not re-check the gateway route or the key for Jev after the comment on issue 611.
- It did not read the code of the operations guide's client (`jevlib`), which is not in this repository; it relied on the guide for the response checks.

Context for the reviewer: repair re-review. Check the three earlier blocking findings and the four minors the repair also addressed; check the new gate 9 and the arm 0 inputs against scripts/complexity_facts.py (facts_from) and docs/reference/complexity-framework.md (Bands, Agreement). No live Jev call and no paid run was made.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/reference/complexity-evaluator-evaluation.md b/docs/reference/complexity-evaluator-evaluation.md
index decd1b505..866cf9904 100644
--- a/docs/reference/complexity-evaluator-evaluation.md
+++ b/docs/reference/complexity-evaluator-evaluation.md
@@ -102,13 +102,14 @@ The owner's answer on issue 923 (decision D3, `D3-c`, 2026-11-30) fixes the orde
 ### Gates that apply to every arm
 
 1. **Freeze first.** The labelled set (its items, reference bands and split, as the framework document defines them) and the margin are frozen before any arm runs. The hashes of the frozen files are logged the way `artifacts/ledger.txt` logged them for the framework.
-2. **Fit items tune, holdout items judge.** Any threshold, prompt wording or conversion rule may be tuned on the fit items only. The keep rule is read on the holdout items only, once, after the tuning is frozen. Nothing is changed after the holdout result is seen.
-3. **The labels are one agent's.** The reference bands were written by one agent and nobody else has checked them. Before a margin means anything, Clay or a reviewer re-scores the 5 items the framework document names. If those do not fall within one band of the table, the labelled set is fixed first.
+2. **Fit items tune, holdout items judge.** Any threshold, prompt wording or conversion rule may be tuned on the fit items only. The keep rule is read on the holdout items only, once, after the tuning is frozen. Nothing is changed after the holdout result is seen. The holdout items were already used once, in the framework document's fit check, and their reference bands were seen before the cutoffs were chosen (the Bands section says so), so a holdout result is weaker evidence than a fresh set would be. Clay either adds fresh items, labelled and frozen before the run, or accepts the weaker evidence, and the decision says which.
+3. **The labels are one agent's.** The reference bands were written by one agent and nobody else has checked them. Before a margin means anything, Clay or a reviewer re-scores 5 items, blind. The framework document asks for 5 and does not name them, so Clay or the reviewer picks them, and at least two should be holdout items. If those do not fall within one band of the table, the labelled set is fixed first.
 4. **Public fixtures only.** Every item is an issue of this public repository, as in issue 611. No private repository and no private text goes to any model.
-5. **A precision gate before Jev.** Jev is not enabled for any consumer until a use passes a precision gate against independent labels (operations guide line 288). The earlier trial did not: 6 of 24 right. The Jev arm below is that test for this seam, so its result decides only whether to run more, never whether to wire it in.
+5. **A precision gate before Jev.** Jev is not enabled for any consumer until a use passes a precision gate against independent labels (operations guide line 288). The earlier trial did not: 6 of 24 right. The Jev arm below is that test for this seam, so its result decides only whether to run more, never whether to wire it in. Clay fixes the pass level before the run and writes it next to the margin. Independent labels exist only for the re-scored items (5 items, so about 35 factor labels), which makes the gate thin. The Jev client also refuses packets with owner names, absolute home paths or GitHub URLs (operations guide line 55), so an item whose text has them is scrubbed first or recorded as an error.
 6. **No live Jev call and no paid run without Clay's go**, arm by arm. A go for one arm is not a go for the next.
 7. **Record everything.** For every item and every arm: the arm's answer for each factor, the computed band, the reference band, the probability where there is one, the cost and the latency. A failed call is recorded as an error and counted, never as an answer.
 8. **Question wording in one file**, written before the run and hashed with the rest.
+9. **No arm sees the outcome.** The inputs of every arm are the fields of `issue-inputs.json` of the framework work (number, title, kind, labels, body size, referenced issues, areas named and the text). No arm receives `pr`, `pr_skipped`, `comments`, `state`, `state_reason`, `closing_prs` or any reference band, which are the outcome fields the reference bands were built from.
 
 ### The arms, in the order they run
 
@@ -116,7 +117,7 @@ Every arm ends the same way: the fixed rule (`band` in `scripts/complexity_facts
 
 | Arm | Inputs | Who writes the questions | What judges the text | Extra measure |
 |---|---|---|---|---|
-| 0. Scripts baseline | Facts from `scripts/complexity_facts.py`: the areas the text names, the referenced issues, the size of the text and the kind | Nobody at run time: the seven factor definitions are the fixed questions | Code only: bucket rules turn the facts into scores (areas into Breadth, referenced issues into Coupling, text size and checklist count into Size, phrases such as "Not known yet" into Unknowns, words such as owner, approve and decide into Authority, a count of listed options into Options, words such as security, delete and release into Consequence) | None; it is free to run |
+| 0. Scripts baseline | The input fields only (gate 9): `areas_named`, `referenced_issues` and `body_chars` as `scripts/complexity_facts.py` gives them, the kind of the item as the labelled set records it, and counts that the new rule file computes from the text itself (checklist items, listed options) | Nobody at run time: the seven factor definitions are the fixed questions | Code only: bucket rules turn the facts into scores (areas into Breadth, referenced issues into Coupling, text size and checklist count into Size, phrases such as "Not known yet" into Unknowns, words such as owner, approve and decide into Authority, a count of listed options into Options, words such as security, delete and release into Consequence) | None; it is free to run |
 | 1. Small LLM gatherer | The same facts plus the text of the item | The fixed questions are the factor definitions; the model phrases each for the item and answers with a quote from the text as evidence | A small model chosen by Clay from the lowest tiers (issue 923 names Haiku or Luna) | Share of answers with no usable quote; failures of format |
 | 2. Jev | The same facts plus the evidence of arm 1 (or of arm 0 if arm 1 is not kept) | The author of this design writes one typed question per factor (a Choice over 0 to 3, with a companion Noul "is there enough in the text to score this factor?"), once, frozen | Jev, model `jev-1.14.0`. A Noul between 0.3 and 0.7 is "not settled" and the factor takes the arm 0 value, counted separately | Share of factors "not settled"; the probability on right and wrong answers (calibration) |
 | 3a. Jev scores, an LLM explains | Arm 2's scores | As arm 2, plus a fixed prompt for the explanation | Jev gives the scores; the LLM writes one line of reason per factor and may not change a score | A person (Clay or a reviewer) reads 5 explanations and says whether each fits its score |
@@ -126,11 +127,11 @@ Every arm ends the same way: the fixed rule (`band` in `scripts/complexity_facts
 
 Rules by arm:
 
-- **Arm 0 is kept by default; it is the bar.** It runs first because it costs nothing. If arm 0 already equals or beats the agreement the framework document reports for the hand-scored table, no model is needed and the rest is stopped.
+- **Arm 0 is kept by default; it is the bar.** It runs first because it costs nothing. If arm 0 already equals or beats the agreement on the holdout items that the framework document reports for its table (scored by a fresh subagent, in the Agreement section), no model is needed and the rest is stopped.
 - **Arm 1 is kept only if it beats arm 0 by the margin.** Its cost per item and latency are weighed against the gain and written in the decision.
 - **Arm 2 is kept only if it beats arm 0 by the margin and also passes the precision gate (gate 5).** The gate is read on the factors Jev scored with a settled answer, against the labels of the items that Clay or a reviewer re-scored independently. Failing the gate means Jev is not enabled, whatever the margin.
 - **Arm 3a is kept only if arm 2 is kept** and the person reading the explanations judges them to fit their scores. It adds an explanation and never changes a band.
-- **Arm 3b is kept only if it beats arm 0 by the margin and arm 1 does not beat it by the margin.** If arm 1 does beat it, the script facts help and arm 3b is dropped.
+- **Arm 3b is kept only if it beats arm 0 by the margin.** It is then compared with arm 1 on the same items: if arm 1 is within the margin of arm 3b, arm 1 wins on cost (the general rule above), and the comparison is written down as the answer to whether the script facts help.
 
 The arms run in this order: 0, 1, 2, then the combinations. An arm that is not allowed to run (no go, no key, no budget) is skipped and recorded as not run; it is never filled in with a guess.
 
@@ -143,7 +144,8 @@ The arms run in this order: 0, 1, 2, then the combinations. An arm that is not a
 | A budget cap for each paid arm | 1, 2, 3a, 3b | Issue 611 says under $1 is enough for Jev; the small model's budget is Clay's call |
 | Which small model | 1, 3a, 3b | Issue 923 names Haiku or Luna; Clay picks |
 | `TYPESAFE_API_KEY` set on the gateway (a comment on issue 611 says it was not) and a re-check of the route | 2, 3a | The key is never printed or stored |
-| Re-scoring of 5 items by Clay or a reviewer, blind | all | The labels are one agent's |
+| Which 5 items to re-score, and the re-scoring itself by Clay or a reviewer, blind | all | The labels are one agent's, and the framework document names no items |
+| The pass level of the precision gate, and whether to add fresh holdout items | 2, 3a, and the keep rule of every arm | See gates 2 and 5 |
 | A go for each arm | all | A go for one arm is not a go for the next |
 
 ### Follow-up issues, proposed as text only (none is filed)
@@ -153,7 +155,7 @@ Each is one issue per arm worth testing. Titles and the first lines are drafts f
 1. **"Complexity evaluator: build the scripts baseline (arm 0) and measure it on the labelled set"** Build the bucket rules that turn the script facts into seven scores, run them on the labelled set of issue 923, and write the agreement next to the table of the framework document. Free to run, so it can start first. Done when: the baseline's agreement, miss sizes and run time are in the framework document and the rule file is hashed in the ledger. Needs: the framework's labelled set and the re-score of 5 items.
 2. **"Complexity evaluator: test a small model as evidence gatherer (arm 1)"** Run the fixed questions through the small model Clay names, on the fit items first and the holdout items once, and apply the keep rule. Blocked by 1 and by Clay's margin, budget and go.
 3. **"Complexity evaluator: test Jev on the typed factor questions (arm 2) against the precision gate"** Write the typed questions once, run them only with Clay's yes, key, budget and go, and read the result against the gate of the operations guide line 288. Blocked by 1, by 2 if arm 2 uses its evidence, and by the key on the gateway. No wiring into any consumer comes from this issue.
-4. **"Complexity evaluator: combinations (arms 3a and 3b)"** Only if arms 2 or 1 are kept. Two small runs and the person's reading of 5 explanations. Not proposed until then.
+4. **"Complexity evaluator: combinations (arms 3a and 3b)"** Only if arm 1 or arm 2 is kept. Two small runs (3a needs a kept arm 2, 3b needs arm 1 to compare with) and the person's reading of 5 explanations. One issue is proposed for both because they share the same inputs, and it is not worth filing before an earlier arm is kept.
 
 ### What this part did not check
 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=docs/reference/complexity-evaluator-evaluation.md:129 anchor="docs/reference/complexity-framework.md:222 a fresh subagent scored the items" chk=n,y,n,n family=framework-claims first=A1 origin=new: the Arm 0 rule says the framework reports agreement for a "hand-scored table"; the table was scored by a fresh subagent, and the figure it names is for all items while the keep rule reads holdout items.
F1.2 sev=blocking trigger=B2 ac=scope at=docs/reference/complexity-evaluator-evaluation.md:106 anchor="docs/reference/complexity-framework.md:335 re-score 5 items" chk=n,y,n,n family=framework-claims first=A1 origin=new: gate 3 says "the 5 items the framework document names"; the framework names no items, only a count.
F1.3 sev=blocking trigger=B2 ac=scope at=docs/reference/complexity-evaluator-evaluation.md:119 anchor="scripts/complexity_facts.py facts_from returns issue_type, no kind, and outcome fields" chk=n,y,n,n family=arm0-inputs first=A1 origin=new: arm 0 inputs are called facts from the script including the kind and a checklist count that facts_from does not return, and no gate keeps outcome fields away from the arms.
Saved-probe re-check hit locations (may be empty): every sentence that names the framework document
arm 0 inputs and gate 9
gates 2 and 5, arm 3b rule, follow-up 4

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
