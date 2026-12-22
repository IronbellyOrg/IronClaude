## In plain words

Background: This file collects the evidence from one working session (22 December 2026) about how a narrow plan for a "complexity rating" feature became a broader proposal that reuses and extends existing systems. It also records what the current `/sc:brainstorm` command does and does not do about reuse. It is the input for a brainstorm on changing `/sc:brainstorm`, and for a comparison against BMad v7.

What each answer does: No answer needed. This is evidence, not a request.

Risks: Counts below come from text matching and are rough. Where a claim could not be checked it is marked UNVERIFIED. One premise in the task ("the original spec came out of the brainstorm pipeline") could not be confirmed; section 2 explains.

All times are UTC. "Transcript line" is the line of the session file `70ce5ad7-3785-44ba-b9f3-7efa72ba1952.jsonl` in the project's session folder.

---

## 1. The three documents compared

| Name here | What it is | Where |
|---|---|---|
| Original spec set | A plan and tracker for a "complexity rollout" (parent issue 1545) plus three linked documents: engine explained, engine requirements, eight-step approach. Written by hand-driven coordinator and worker sessions over 19 to 21 December. | `.dev/brainstorms/20261222-complexity-engine-placement/inputs/` (`SPEC-COMPLEXITY-ROLLOUT-20261219.md` 618 lines, `ENGINE-EXPLAINED.md`, `ENGINE-REQUIREMENTS.md`, `CONSOLIDATED-APPROACH.md`) |
| Consumer research | An inventory of every place the repo decides complexity (issue 1546). Used by both sides. | `inputs/complexity-consumer-research-1546.md` (987 lines) |
| Revised proposal | The architecture and scoring proposals produced in this session, published on issue 1545 on 22 December. | `.dev/brainstorms/20261222-complexity-engine-placement/handoff/architecture.md` (270 lines), `handoff/scoring.md` (152 lines); public commit `67e024ea9f3a313bbcb2e3e66f7bbdd426aa3828` |

## 2. What the evidence supports, and what it does not

**Premise check (UNVERIFIED as stated).** The task calls the original spec "a failure in our existing brainstorm pipeline". The original spec set does not say it came out of `/sc:brainstorm`. Its front matter says `spec_type: spec_and_tracker`, and its log is written by coordinator and worker sessions. It schedules `/sc:brainstorm` for later: `CONSOLIDATED-APPROACH.md:24` (step 1, "Deep `/sc:brainstorm` with its `/sc:adversarial` debate, then `/sc:design`, then `/sc:spec-panel`") and `:27` (step 4). Status line, spec line 3: "stopped for handoff on 21 Dec 2026, before independent verification; no product build approved". So the original set shows what a plan built without a reuse-or-extend step looks like. It does not show what `/sc:brainstorm` produces. A fair test of the pipeline is to replay it on the original inputs (section 6).

**Awareness of consumers and issues was strong.** The original spec set cites 23 distinct issue numbers (32 with the consumer research), including sub-issue and blocked-by links (spec line 324), and walks every consumer of complexity.

**The gap is sibling machinery and a closed door.** Measured on the existing files the revised proposal links (31 files, pinned blob links):

| Measure | Result |
|---|---|
| Files named by the original spec set (path tail match) | 5 of 31, all on the consumer side (`/sc:issue` claim and create steps, `estimate_filter.py`, `complexity_facts.py`, the Jev gateway guide) |
| Files named by the consumer research | 7 of 31 |
| Files named by neither | 24 of 31 |
| Decide and review-engine evaluation files in the revised proposal (the decide protocol skill, `review/decide/contract.py`, 14 files under `review/decide/eval/` such as `freeze.py`, `leak.py`, `harvest.py`, `score.py`, `stats.py`, `judge.py`, `report.py`, `evidence.py`, and one test file) | 17; named by the original spec set: 0; by the research: 0 |
| Mentions of `sc-decide`, `review/decide`, `decide-request` or `decide-eval` in the original spec set | 0 |

The method is path-tail matching on `parent/file`, which can miss a system described in words only. The review engine ("Review Panel") was described in words (8 mentions) and then ruled out, see next paragraph.

**The closed door.** Spec line 154, under "Not in this plan": "Changing the Review Panel. The evaluation document found it cannot host the evaluator (it chooses models only; four of its five reasons were not re-checked, and the fifth ... is stale because both are closed). The panel may supply model names for the comparison and nothing else. Re-opening that finding is a question for work item A, not a change to make here." Spec line 284 repeats that the four reasons were "Not re-checked". Issue 1545's body, line 131: "Extending the Review Panel (candidate A): for, models are already picked there; against, the evaluation document says the panel chooses models only and is being reshaped under other work." So an earlier rejection was inherited, one reason was found stale, the rest were left unchecked, and any change to an existing system was scoped out. The question "could the existing system be changed a little to host this?" was never asked in the plan.

**Plain statement of the failure mode.** Awareness is not the same as a reuse-or-extend decision. The plan knew about many consumers and issues, but nothing forced it to compare "build a new standalone skill" against "extend the nearest existing system by a small change". Nothing forced it to find the nearest sibling system by behaviour (an evaluation harness with frozen cases, leak checks and scoring) rather than by the name of the feature.

## 3. Human steering, in order (verbatim)

The words are quoted exactly from the session file. "Effect" says what changed afterwards, as far as the session record shows.

| ID | Time | Line | The person's words | Effect |
|---|---|---|---|---|
| H1 | 03:09:57 | 18 | "[link to the original spec] review this and summarize the architecture and approach being proposed" | Spec fetched and its three linked documents read; summary of a single new skill, rating at filing and updating at claim, eight steps, 80 percent exact bar. |
| H2 | 03:15:24 | 125 | "[two named people] should do blind ratings" | Filled the spec's step 2 blocker (who rates historical work). Saved as a memory. |
| H3 | 03:16:26 | 193 | "summarize how the review panel engine is to be incorporated into the complexity engine." | The answer exposed that the panel is only a supplier of model names (spec line 154). This question is the first sign of the missing extend question. |
| H4 | 03:22:10 | 231 | `/sc:adversarial --depth deep "debate the feasibility and value of the current approach defined in the linked documents vs becoming a module of the review engine like decide with the caveat that the review engine would gain input text"` | The person named the alternative: extend an existing system (the review engine, like Decide) by one small addition (input text). First call refused for missing mode flags; re-run later. |
| H5 | 03:29:38 | 445 | "override d29 - we absolutely can access should run headless where it's can be proven to be a valuable and ideal approach" | Overrode spec decision D29 (spec table row D29: "In-session helpers only, no scripted model calls", from "nothing should be using headless agents"), so headless runs are allowed where they are proven valuable. This lifted a limit the plan had set on itself. |
| H6 | 03:34:25 | 617 | "add the D29 override and blind raters to the spec. and for the debate include the overlaps with the decide command and reusing or starting as much of that machinery add possible" | Debate scope widened to the Decide machinery. The Decide-reuse section was sent to two designs already being written (see H9 answer). |
| H7 | 03:37:55 | 835 | "for debate decision to with 3 way" | A third position was added mid-run. |
| H8 | 04:26:26 | 1198 | "summarize 2nd round results" | Progress check. |
| H9 | 06:42:18 and 06:42:38 | 1944, 1951 | "did you run the fun actual sc: adversarial pipeline?" then "did you run the full actual sc: adversarial pipeline?" | The answer (transcript line 1959) listed nine deviations: not launched as typed, third position added mid-run, session acted as coordinator, same outline imposed on all designs, extra independent re-check, round 3 run for a different reason, own scoring script, one skipped merge step, debaters on one model. |
| H10 | 06:44:18 | 1969 | "what does the skill specify skill the models used for debators vs judges?" | Answer (line 1997): the skill has no separate judge role; the coordinator scores; debaters are whatever `--agents` names. |
| H11 | 06:46:25 and 06:50:44 | 2010, 2326 | The same `/sc:adversarial` command again, then "run the deep debate using the existing three variants" | The real deep pipeline was run on the three designs: 3 rounds, hidden-flaw probe, two-pass scoring with a validator, refactor plan, merge, independent check. |
| H12 | 11:21:05 | 6238 | "either commit and push the debate results and architectural proposals are post on relevant results and proposals and or specs as comments to the issue" | Result summary posted on issue 1545 after a "yes" at 13:05:10 (line 6519). |
| H13 | 14:21:19 | 6580 | "is there a more detailed architectural proposal that is available and can be posted? was there an evaluation done of the value of using multiple reviewers in parallel to try to achieve consensus on complexity? similar to what we're doing with the review panel engine and spec panel or reflect? taking two or three smaller models like haiku Ember or Luna and having them evaluate complexity and parallel instead of a single reviewer?" | The person pointed at three existing systems that already use several reviewers (review panel, spec panel, reflect). Answer: no completed parallel-consensus test existed, only a two-model re-score. |
| H14 | 14:26:14 | 6902 | "given that \"If multiple smaller reviewers outperform individual reviewers, the argument for integrating complexity into the review engine becomes considerably stronger.\" do we need to rerun the adversarial debate pipeline with this context?" | Decision: a focused scoring debate, not a rerun of the placement debate. |
| H15 | 14:28:04 | 6947 | "generate a prompt that invokes the SC adversarial command to run a new deep adversarial debate specifically comparing these five scoring approaches. and then run the prompt" | Five-way scoring debate, 3 rounds, 19 of 19 points settled, independent recheck of seven failure cases. |
| H16 | 16:08:32 | 9664 | "[quote] confirm or deny if this is proposing to only run tests we're the same model runs three parallel reviews and then must achieve consensus versus there are three parallel reviews from each of the three models and all three models must achieve consensus" | Answer: both are proposed; unanimity is one of three combining rules. |
| H17 | 16:10:17 | 9692 | "confirm the baseline generation methodology that the parallel review results are compared against. is it a single review from sonnet or opus?" | Exposed an omission: the proposal names a "strong single reader" but not which model. |
| H18 | 17:42:24 | (this task) | "The brainstorm should include evals that must prove, based on past specs(including the revised complexity engine proposal) that either included or lacked wholistic consideration, the updates result in the brainstorm pipeline consistently evaluating wholistic strategies and applying those work a positive roi, encouraging brainstorm agents to slightly modify the existing systems to accomodate or the proposed spec." | Requirement for the brainstorm (R7 in `topic.md`). |
| H19 | 17:43:56 | (this task) | "Those evals should include the token/time cost of the changes against their changes and improvements with /ponytail being invoked if the cost increases to perform a/b tests to try to simplify and achieve the same results" | Requirement for the brainstorm (R8 in `topic.md`). |

**Count.** Of the first 17 messages, four introduced the idea of reusing or extending an existing system (H3, H4, H6, H13). Each came from the person, not from the pipeline. Two more (H9, H11) forced the real pipeline to run after a hand-run version. None of the reuse ideas came from a pipeline step.

## 4. What in the session made the result holistic (mechanisms)

1. **A brief with requirements that forced local evidence.** The five-way debate brief (R-004) said "Cite specific local support or label assumptions", and the designs then cited exact files and lines (for example the model tier file `review-tiers.default.json`, the Decide eval access check, the secret scan in `comment_scan.py`, the claim and create steps). File: `handoff/brief.md`.
2. **A debate set up so the designs differ on placement.** Three positions: new standalone package, review-engine module with a shared reference, review-engine module with a separate assignment record. This forced a comparison of "new" against "extend by a small change". Source: H4, H6, H7.
3. **Independent fault-finding after the debate.** The invariant probe found that a failed comment after issue creation could lose the original filing record, which no design had covered. Files under `deep-20261222-065044/adversarial/`.
4. **Source checks before publishing.** Every pinned link in the published files was checked against the commit; the integration branch was re-read and the newer create steps (lines 123 to 136) were found to already separate "no issue created" from "issue created, comment failed".
5. **Person-driven questions at the right moments.** H3, H4, H6, H9, H13, H17.

What did not come from a mechanism: the idea to reuse the Decide machinery (H6), the idea to extend the review engine (H4), the pointer to review panel, spec panel and reflect (H13).

## 5. What `/sc:brainstorm` does today about reuse

Read from the installed protocol, `~/.claude/skills/sc-brainstorm-protocol/SKILL.md` (440 lines) and `refs/handoff-routing.md`.

| Area | What it does | Rating against reuse-first |
|---|---|---|
| Codebase scan | `SKILL.md:184` and `handoff-routing.md:13`: runs only when the topic's domain is code, architecture or incident (or `--codebase` forces it). Runs `/sc:analyze ... --focus quality --depth quick` or two retrieval queries. Query 1 (`handoff-routing.md:20`) asks for "relevant code, existing implementations, related components, and integration points"; output is about 800 to 1200 tokens per query; the whole enrichment is capped at about 30000 tokens (`SKILL.md:201`) and summarised into 5000 to 8000 tokens. | Advisory background. No gate, no required answer. A process or product topic gets no codebase scan. |
| Sibling systems found by behaviour | Not present. The queries search by topic words. | Absent |
| Issues, pull requests, earlier specs | Not present. No search of open, closed or in-progress issues. The repo already has screening for this (issue create steps, `issue-judge-t2`, `validate_related_issues.py`), used by `/sc:issue --create` but not by brainstorm. | Absent |
| Extend versus build new | The adversarial call (`SKILL.md:273`) is `--generate spec` with personas chosen by domain. Nothing requires the designs to differ on placement or to include one "extend an existing system" design. | Absent |
| Reuse check on the result | Wave 4 (`SKILL.md:319`) only prints next steps. The repo already has an independent reuse auditor (`src/superclaude/agents/reuse-auditor.md`, used by `sc-reflect-protocol/SKILL.md`, `sc-issue-protocol/refs/tiers.md`, release testing) but brainstorm does not call it. | Absent |
| Human steering | Interactive mode pauses for answers; unattended mode proceeds on best context. No step turns "a person pointed at an existing system" into a required design for the debate. | Advisory |
| Eval support | `.dev/eval-workspaces/sc-brainstorm/` has 12 cases (`evals/evals.json`), a grader, two iterations and old-versus-new skill arms; its cases check structure (domain, strategy, proposal count, files), not reuse quality. | Reusable base, no reuse assertions |
| Budget rule | `SKILL.md:239 to 243`: estimate = proposals x per-proposal tokens (deep 350000) x persona weight; STOP when above 650000 after downgrade. By that arithmetic, deep with three proposals is 1050000 and would stop. UNVERIFIED by a run; flagged as a possible inconsistency. | Not a reuse issue; a pipeline defect to verify |

## 6. Existing parts the fix should reuse (the fix must practise what it asks)

| Part | Path | Use |
|---|---|---|
| Reuse auditor agent | `src/superclaude/agents/reuse-auditor.md` | Name-agnostic search for prior art; verdicts reuse-by-import, mirror-shape, extract-shared, distinct |
| Issue screening | `src/superclaude/skills/sc-issue-protocol/` (create steps Wave 1a and 1b, `scripts/validate_related_issues.py`, `agents/issue-judge-t2.md`) | Find open, closed and in-progress issues and pull requests on the same area |
| Code graph tools | `codegraph_search`, `codegraph_callers`, `codegraph_impact` | Dependents and blast radius of a "slightly modify the existing system" option |
| Brainstorm eval workspace | `.dev/eval-workspaces/sc-brainstorm/` (cases, grader, `iterations/`, `live-runs/`, `skill-snapshot/`, spec section 11) | Old-versus-new arms already exist |
| Decide evaluation harness | `src/superclaude/cli/review/decide/eval/` (`freeze.py`, `leak.py`, `harvest.py`, `cases.py`, `score.py`, `stats.py`, `judge.py`, `report.py`) | Frozen cases, leak checks, scoring and statistics; the same machinery the original plan did not name |
| Eval command | `/sc:cli-eval` and `superclaude eval` | Running suites |
| Adversarial pipeline | `/sc:adversarial` | Debate with a placement-differing set of designs |
| Past brainstorm runs | `.dev/brainstorms/` (106 folders; 82 with `merged-requirements.md`, 41 with `merged-output.md`; example: `20261222-034317-decide-engine-module`, `20261127-model-ids-in-agent-calls`, `20261201-issue-899-reflect-acceptance-criteria`) | Eval corpus candidates, section 7 |

Standing rules that apply to any eval built here (from the owner's saved rules): scorers, arms and cases are hash-frozen before any scored call and a changed scorer means a rerun, not a rescore (rule of 2026-12-12); two independent blind raters set reference ratings (H2); no cost-based route choices for agents and model runs (rule of 2026-12-11), which the new eval requirement H19 narrows to measuring cost, not limiting it.

## 7. Candidate eval corpus (to be labelled, not yet labelled)

Past specs and brainstorm outputs that either did or did not weigh existing systems. Labels must be set by independent raters before any pipeline arm runs, and frozen.

| Candidate | Likely label | Why it is a candidate | Label status |
|---|---|---|---|
| Original complexity spec set (section 1) | lacked sibling-system and extend consideration | Measured in section 2 | Ground truth from section 2 counts, still to be confirmed by raters |
| Revised complexity proposal (section 1) | included | Names 31 existing files, compares new against extend | Ground truth from section 2 counts |
| Earlier Decide brainstorm `20261222-034317-decide-engine-module` | UNVERIFIED | Closest topic to the revised proposal | Unlabelled |
| About 100 other `.dev/brainstorms/` runs | UNVERIFIED | Wide spread of domains | Unlabelled; a sample is enough |

Replay idea for the main test: feed the original spec's topic and constraints (without the human messages H3, H4, H6, H13) to the old pipeline arm and the new pipeline arm, and score whether each surfaces the extend-the-review-engine option, names the Decide evaluation machinery, and finds related issues, before any human steering.

## 8. UNVERIFIED items

1. Whether the original spec set was produced by any `/sc:brainstorm` run. Verify: search the a private repository branch history and the run folders for a seed brief or merged requirements for it.
2. Whether the deep-depth budget STOP really triggers. Verify: run `/sc:brainstorm --dry-run --depth deep --proposals 3` and read the estimate line.
3. Whether the 31-file ledger misses systems the original described in words. Verify: raters read the original spec for descriptions of Decide, review engine and evaluation harness.
4. How many of the 106 past brainstorms lacked reuse consideration. Verify: label a sample.

## 9. Errata (added during the debate, 2026-12-22; the lines above are left as written so cited line numbers stay valid)

Found by the diff analysis (`run/adversarial/adversarial/diff-analysis.md`, fact-check ledger) and by the advocates:

1. Folder counts (section 6, line 107): counted today, 106 top-level run folders, **81** with `merged-requirements.md` (not 82), 77 with `seed-brief.md`, 71 with `return-contract.yaml`, and 1 top-level `merged-output.md` (the "41" counted nested files too).
2. Section 7: the earlier Decide brainstorm `20261222-034317-decide-engine-module` was created at 03:43:17Z, after steering messages H4 and H6, so it is **not** a "before steering" corpus item.
3. Section 5 and `enrichment/codebase-context.md` item 2: the reuse auditor's contract already names "proposed components (pre-stage)", at most 12 (`src/superclaude/agents/reuse-auditor.md:39`). The real gap is that its fingerprint is "built from real source" (`:47`), which a described component does not have. The only caller passes `stage=post` (`sc-reflect-protocol/SKILL.md:525`).
4. Section 5, budget row: the seed brief sided with the 35K-per-deep-proposal figure. Two past contracts show measured Wave 3 use far above any estimate (about 3,217,000 tokens against about 126,000, `20261204-issue-757-sweep-outside-session/return-contract.yaml:32,34`) and say the kill rule "was not enforced" (`20261126-115614-git-pm-workflows-skills/return-contract.yaml:18,35`). Treat all budget numbers as unmeasured.
