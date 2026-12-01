Review one task for spec compliance.

Task brief: ## Task 8: Write the placement evaluation (G2)

Depends on: Task 5

Read, with read-only `gh issue view`, issues 520 and 549 (both open; reading them is allowed). Create `docs/reference/complexity-evaluator-evaluation.md` with part one, where the evaluator lives. Evidence to read and cite before writing: `uv run superclaude review panel resolve --help`; `src/superclaude/cli/review/panel.py` (`_PANEL_KEYS` line 37, `_SLOT_KEYS` line 46, `validate_panel` line 160, `_REFLECT_MAX_REVIEWERS` line 73, `resolve` line 585); the packaged templates under `src/superclaude/cli/review/data/`; `docs/reference/review-panel-live7.md`; the Jev operations guide `docs/docs-product/ops/jev-litellm-gateway-operational-guide.md` (Jev is a decision API, not a chat model); issues 520 and 549. Compare three candidates in one table: extend the Review Panel (a template with a scorer slot and an evidence slot), a standalone skill that consumer skills call, and a script library with a CLI. Say yes or no to hosting in the panel, name the smallest change if yes, recommend one candidate and state the owner decision that remains open (decision D2-c says it is decided after this evaluation).

Acceptance criteria:
T8.AC1: The document answers G2 with an explicit yes or no and cites the real schema keys and line numbers it read.
T8.AC2: The standalone-skill shape is evaluated against the same criteria as the other two, including how a consumer skill would call it and what it would read from the framework document.
T8.AC3: Every cited path and line number was read in this task, and the reply names issues 520 and 549 as read.
Global constraints: - Python only through UV (`uv run pytest`, `uv run python`, `uv run ruff`). No live Jev call and no paid model run.
- GitHub is read-only: `gh issue view`, `gh issue list`, `gh pr view` and `gh api` GET calls on IronbellyOrg/IronClaude are allowed on any issue whatever its state (the sibling issues 721, 898, 899, 930, 921, the evidence issues 923, 520, 549, 611, 346, and the labelled items). No comment, label, edit, close or any other write. Open issues are read, never scored or relabelled; the labelled set uses closed issues only.
- Do not edit the claim rubric (`src/superclaude/skills/sc-issue-protocol/refs/claim.md`), the Complexity field logic (`refs/labels.md`), any issue template, or any file of the sibling issues 721, 898, 899, 930 and 921.
- Do not stage `.claude/` mirrors; `.dev/tasks/` is always staged, and so is `.dev/issues/923/` (M-01). Review folders under `.dev/reflect/` stay on disk, are not staged and are not part of the change set.
- Delivery files: `scripts/complexity_facts.py`, `tests/complexity_facts/__init__.py`, `tests/complexity_facts/test_complexity_facts.py`, `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`. Evidence goes under `./artifacts/` of this package.
- The area rule is one rule, defined in Task 1 and stated in Task 5: product areas only. `src/superclaude/skills/<name>/...` is `skills/<name>`; `src/superclaude/cli/<name>/...` is `cli/<name>`; every other file under `src/superclaude/` (flat folders agents, commands, core, hooks, and the top-level files of skills and cli) is `<first folder under src/superclaude>`; `docs/...` is `docs`; `scripts/...` is `scripts`; any other first segment (for example `.github`) is its own area; paths under `tests/` are reported as `tests`, paths under `.dev/` and `plugins/` and files at the repository root as `meta`, and `tests` and `meta` never count as an area.
Start sha: 5aaba29c304e0053bfa95b92087a929649f20c9b
Diff against the start snapshot: New file docs/reference/complexity-evaluator-evaluation.md (full text):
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

The agent's pick for decision D2 on issue 923 was `D2-c`: decide where the evaluator lives after this evaluation. The evaluation is now written, so the open decision for the owner is:

- **Where does the evaluator live?** Recommended: C now, B later if part two supports it, A not at all.
  - Yes (C now): the next piece of work moves the script into the package as a CLI and registers it.
  - No, B first: a skill is built first and carries a copy of the factor definitions.
  - No, A: the panel schema changes, which collides with issues 520 and 549.

Until the owner answers, nothing here is wired into any caller.

### What this part did not check

- It did not run a model or Jev to score anything.
- It did not check that the `reflect-*` templates or the review loop would accept a new template id such as `complexity` beyond reading `validate_panel`, and it did not run `resolve` on a new template.
- It did not read the code of issue 520's callers (spec-panel, workflow, reflect); it relied on the issue text for their state.

Context for the reviewer: the main agent read, in this task, issues 520 and 549 with read-only gh issue view; src/superclaude/cli/review/panel.py (lines 1-110, 155-265, 427-445, 580-727); the template and tier files under src/superclaude/cli/review/data/; docs/reference/review-panel-live7.md; docs/docs-product/ops/jev-litellm-gateway-operational-guide.md (lines 48-58, 280-298); the output of 'uv run superclaude review panel resolve --help'; and the sc-implement-protocol and sc-impact-protocol SKILL.md files. Verify every cited path and line number yourself with Read and Grep (read-only), check the claims about issues 520 and 549 with 'gh issue view N --repo IronbellyOrg/IronClaude --json title,body,comments', and check that the three candidates are scored on the same criteria. The part-two sections are written by Task 9 and are not part of this review.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
