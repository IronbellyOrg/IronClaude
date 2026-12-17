# Owner direction for issue 917 (Decide skill), 2026-12-17

Recorded by the coordinator session COORD-IronClaude from the owner's chat messages of 2026-12-17. The owner's words are quoted verbatim in the appendix at the end; each item below names the message it comes from by its time (UTC). This direction replaces the steps of `next-steps.md` where they disagree. Everything else in the launch prompt (no commit or push beyond the level, stop at the plan boundary, the coordinator posts on the issue) still applies.

## How the work is organised (owner choice, 14:14: "for the instructions go with parallel tracks")

| Part | Who runs it | Produces |
|---|---|---|
| Step 0: spec catch-up | the main 917 worker (this session) | the updated starting spec and the shared request format |
| Track A: v0 baseline and eval | the main 917 worker, after Step 0 | Track A spec section, then plan 1 |
| Track B: pipeline core | a separate worker the coordinator starts in a child worktree after Step 0 | Track B spec section |
| Track C: invocation and sessions | a separate worker the coordinator starts in a child worktree after Step 0 | Track C spec section |
| Merge | the main 917 worker, when B and C are done | one refactored spec, then plan 2 |

The main worker never starts other sessions itself (WORKER-CONTRACT WC-13). The coordinator starts Tracks B and C when Step 0 is done, and copies their output folders into this worktree when they finish.

## Step 0: spec catch-up (main worker, first)

1. **Disregard Clay's branch and its plan** (13:19). Do not check out, merge, rebase onto or reuse `origin/clayphi/issue-917`, and do not reuse its plan package `TASK-WF-planTheDecideFir-20261201-211351` (26 tasks). Task lists are rebuilt from scratch with `/sc:workflow`, which now runs the plan-review loop.
2. **Start from the existing spec; refactor it, do not rewrite it** (13:19). The spec was posted on this issue on 2026-11-27 at 17:45 UTC as two comments ("Decide spec, part 1 of 2" and "part 2 of 2"); `.dev/issues/917/decide-spec.md` on Clay's branch is a byte-identical copy of the two joined (checked 2026-12-17). Copy it, and `owner-questions.md`, into `.dev/issues/917/spec/` with `git show origin/clayphi/issue-917:.dev/issues/917/decide-spec.md` and `git show origin/clayphi/issue-917:.dev/issues/917/owner-questions.md`.
3. **Review the spec against everything merged since it was posted** (13:19). The last integration commit before it is `14a72a60c`; list the changes with `git log --oneline 14a72a60c..origin/integration`. Above all check the review panel / review engine Decide uses as its engine, and the plan-review loop of `/sc:workflow`. Correct what the merged changes make wrong or incomplete, in place.
4. **Fix the shared contract.** From the existing spec's contract (`decide-request/1`, `decide-card/1`, `decide-result/1`), write down the request and result format every track builds against, so the tracks can work in parallel.
5. **Owner questions.** Check which of Clay's 5 questions the merged changes answered or made moot; put the rest to the owner one at a time, through the normal ask (a `DECISION NEEDED:` line), before the design they affect is settled.
6. **Signal done.** Write `.dev/issues/917/spec/step0-done.md` listing the updated spec path and the contract, then print one line `STEP 0 DONE: <path>`. The coordinator watches for that file and starts Tracks B and C. Then go on to Track A.

## Track A: v0 baseline and eval (main worker, after Step 0)

Run `/sc:brainstorm` scoped to this track only, with the Step 0 spec as input, output under `.dev/issues/917/tracks/track-a/`. It must cover:

- **v0 baseline command, built first** (14:00). A simple `/sc:decide` with a very small prompt that asks the worker agent to take into account all relevant context, reason through the implications of the available choices, and then objectively validate the best choice. It is the baseline every later stage is measured against, and an arm of every eval.
- **The eval pipeline** (13:53, 13:54):
  - a case set of 30 decisions the owner made in past sessions, each with its context (the question as asked, the options, the sources the person had, the owner's actual answer with quoted words). The brainstorm decides where the 30 come from (session transcripts, decision records, the owner-answer memory) and how the human answer is kept away from the pipeline under test. It is added to the spec's existing issue 409 eval set (section 11, item 7), not a replacement unless the brainstorm argues otherwise;
  - each case recreated as an open decision in the form `/sc:decide` takes, and run against several configurations: v0 and review panel configurations, taken as settings so the eval does not wait on Track B;
  - per case and configuration, the pipeline's decision recorded next to the human's;
  - where they differ, a smaller model, Luna (`gpt-6-luna`) or Ember (Muse Ember, the version the gateway serves), judges which decision was better and why, written up as a summary;
  - a score per configuration: the agreement rate with the human, and, for the cases that differ, how often the configuration's decision was judged better, worse or equal to the human's, with reasons. The objective is not agreement: where a panel differs, it should have made the better decision. The brainstorm defines the exact formula;
  - the scorers, the configurations (arms) and the 30 cases frozen by hash before any scored call; any change means a rerun, not a rescore (the owner's standing rule of 2026-12-12 for evals).
- **The comparison that matters most** (14:00): v0 on a Tier 1b model against a review panel of two or three smaller, faster models. The aim is to move work off Tier 1b and Tier 2 models whenever the smaller panel gives equivalent or better results, even if total tokens or time are slightly higher.

Then, without waiting for B and C: `/sc:workflow` on the Track A spec section builds **plan 1** (v0 and the eval pipeline). Plan 1 goes through the plan review as usual and stops at the plan boundary for approval like any plan at this level.

## Track B: pipeline core (separate worker, in parallel)

`/sc:brainstorm` scoped to this track, with the Step 0 spec and contract as input. It must cover:

- **The depth option** (13:37, 13:48). Quick, standard (the default) and deep. Standard and deep run the same pipeline; the only difference is which review panel is used: two panels, each a combination of different models, deep with bigger, more expensive models, standard with smaller, faster ones. Define the two panels through the review panel's existing panel and model-slot mechanism, and invent no other difference.
- **How quick is carried out** (13:56). Compare at least: the worker agent deciding itself (Tier 1b or Tier 2 model); a one-reviewer review panel on a small model (Tier 3 or Tier 4); a plain Claude Code agent on haiku given a one-line prompt. For each: pros and cons, cost and time, and the measured overhead of the review panel even with a single small reviewer. The owner's preferred outcome is that every depth goes through the review panel and only the panels differ; adopt it unless the measured overhead argues against it, and say so with numbers.
- **A decider agent, its panel-facing role** (13:45). The spec defines five agents (`decide-collector`, `decide-advocate`, `decide-judge`, `decide-grader`, `decide-reader`) and no decider. Consider adding one, and what value it adds interfacing with the review panel.
- **The panel definitions for the eval.** Name the panel configurations Track A's eval runs.

## Track C: invocation and sessions (separate worker, in parallel)

`/sc:brainstorm` scoped to this track, with the Step 0 spec and contract as input. It must cover:

- **Detection starts from the existing sweep and ask relay** (13:49, owner approved). Do not design detection from scratch: the sweep engine reads every worker session's transcript tail every 5 minutes and finds open asks (a `DECISION NEEDED:` line, an unanswered `AskUserQuestion`, an unanswered `orca orchestration ask`; `src/superclaude/cli/sweep/asks.py`), and the ask relay sends each once to the coordinator's Run `COORD-<Repo>` with the question and options word for word (`src/superclaude/cli/asks/relay.py`, `module.py`). Debate only what is missing:
  - the trigger rule: what the coordinator does with a relayed ask (answer it, run `/sc:decide` and at which depth, use a decision session, or forward it to the owner), with Decide's authority rules gating anything that is the owner's decision;
  - a second detector for open questions written into files (for example an `owner-questions.md` or a plan's decision section), or a file convention the sweep can read;
  - how the answer gets back to the asking worker, and whether a coordinator message typed into the worker's terminal settles the ask as the sweep counts it (not verified; the sweep's injected-text prefix list is itself marked UNVERIFIED in the code).
  Note: on this workspace the sweep engine is not running yet (engine status showed sweep and coord_watch UNHEALTHY with no state file, and asks still on the old Orca automation, 2026-12-17); the host steps of issue 1399 bring it up.
- **Who invokes Decide, and where** (13:37, 13:45). Weigh: the worker asking the question; the coordinator itself, directly; the coordinator spawning a new session in the worktree. The coordinator sends the instructions in every case; whether it sends them to a session or carries them out itself is for this brainstorm to decide.
- **A standing decision session per worktree** (13:45). The merits of a permanent decision session in each worktree that receives every Decide invocation from the coordinator, the communication protocol between it and the worktree's main worker session, and whether the two talk back and forth while the decision is made.
- **A decider agent, its worker-facing role** (13:45): what value it adds communicating with the worker agent.

## Merge (main worker, when B and C are done)

The coordinator copies the Track B and Track C output folders into `.dev/issues/917/tracks/` and tells the main worker. Merge Tracks A, B and C into one refactored spec (`/sc:design` where gaps remain), settling the four places they touch:
1. the shared request and result format (fixed in Step 0; confirm nothing drifted);
2. the decider agent, which faces the panel in Track B and the worker in Track C;
3. who picks the depth when the coordinator invokes Decide (Track C) versus what each depth does (Track B);
4. the panel configurations Track A's eval runs (Track B).
Then `/sc:workflow` on the merged spec builds **plan 2** (the review-panel pipeline, the depths, invocation and sessions). It goes through the plan review as usual.

## Roadmap (14:03)

- **Phase 1, in parallel:** build v0, and build the eval pipeline (plan 1).
- **Phase 2, in parallel:** run the eval on v0 and record the baseline results (the main deliverable of this phase), while the review-panel pipeline is built (plan 2).
- **Phase 3:** run the eval on the review-panel pipeline at quick depth and compare it with the v0 baseline.
- **After that:** standard and deep panels and the rest of the spec, each measured against v0 with the same eval. The full closing eval across all panel configurations is the last phase.
Plans mark which tasks may run in parallel and keep them in separate files so parallel work does not collide.

## Appendix: the owner's words, verbatim

13:19:
> "issue 9:17 is about to be claimed by the watcher. this was started by Clay and I'm taking it over. clay already has a branch with the plan built but we need to build that plan from scratch again now that the review plan is in place and is working with the workflow. the spec for this has already been built but it needs to be reviewed specifically against all changes that have been merged since the creation of that spec. monitor this work tree for a new session that spawns to take over this issue and ensure that it has those instructions about the spec needing to be reviewed and updated but not necessarily redone and that we are disregarding plays branch and rebuilding the task list from scratch"

("issue 9:17" is issue 917; "plays branch" is Clay's branch `clayphi/issue-917`.)

13:37 (validate whether the spec already includes; checked by the coordinator: it has neither):
> "1) the decide skill has a depth option and on quick it should simply ask the worker to consider the implications of both and reason through the best solution, and then summarize the differences between normal depth and deep depth 2) that there is a mechanism within the coordinator command to detect an open decision or open question and describe the process through which the decide command is invoked by who and by where"

13:45:
> "the instructions for the claiming agents will need to be updated to invoke brainstorm to refactor the spec to add the functionality needed to add a depth option as well as flesh the invocation path. brainstorm should weigh the best agent to invoke, be it the worker asking the question, the coordinator itself directly, or if the coordinator should spawn a new session within the work tree to make decisions, obviously the coordinator needs to be sending the instructions button where are those instructions are sent or if those instructions are executed itself is yet to be decided.. in that vein brainstorm should debate the merits of having a standing permanent decision session in each work tree where the coordinator sends each and every invocation of the decision command and the communication protocol to the main worker session of that work tree from that decision session. if those two sessions should talk back and forth as the decider is making its decision.  in addition if it's not already there the brainstorm session should also consider the creation of a decider agent as part of the decide package and what value it would be to have that agent in the pipeline interfacing with the review panel or communicating with the worker agent."

13:48:
> "as part of the instructions for the brainstorming agent the difference is between standard and deep depth should just be which review panel is used.  ie we have two different panels that are comprised of a combination of different models. the deep decide option would assign a panel with bigger more expensive models and the default would be a panel with smaller faster models"

13:49:
> "he recommendation about the existing sweep is approved, add that to the direction file before the agent starts"

13:53:
> "another edition is the eval that needs to run at the end against the various review panels.  the process for that should be to review 30 previous decisions that were made in past sessions and the context around those decisions.  are eval sweet should recreate those open decisions for our final command and run it against a variety of review panel configurations and record pipeline versus that of the human.  in instances where the decision differed a smaller agent like Luna or Ember should evaluate which decision was better and why and post that as a summary."

13:54:
> "The evals should result in a score per review panel to assess parody with the human butt the objective would be that the review panel in instances where the decision differed would make a better decision than the human."

13:56:
> "add to the brainstorming instructions around the quick depth option to evaluate the pros and cons of having the worker agent make the decision themselves as they are either going to be a tier one b or a tier 2 model.  versus the cost and time difference of having the review panel used but with a review panel consisting of One agent that could be a smaller model like a tier 3 or it's your four or simply having an quad code agent that could run haiku be given a one-line prompt.  the overhead of the review panel should be evaluated even if it just has a single reviewer using a small model. that would be ideal that everything goes to the review panel and the panels themselves are the thing that differentiates."

14:00:
> "another thing to add to the instructions is to have a v0 version of the command created first which is a simple command with a very small simple prompt essentially asking the worker agent to take into account all relevant context reason through the implications of the choices available and then objectively validate the best choice.  that should become our baseline and the creation and testing process of the decide pipeline with the review panel should be measured against that as we go. the objective is to develop the decide pipeline to a point where the the review panel version of it can be tested against this v zero baseline as quickly as possible to determine the benefits. those benefits should obviously consider a result generated by this v0 baseline using a tier 1B model against a review panel with two or three smaller faster models.  the objective is always to offload work off of the tier 1B or tier 2 models as long as it generates equivalent or better results even if the overall token consumption or time is slightly more"

14:03:
> "so our development roadmap for this skill should include getting to a point of generating those v0 results which means we're going to need the eval pipeline built in parallel as the v zero version is being built.  with the main deliverable after that to test v0 and record the baseline results which can be done while the next phase of development is happening in parallel with the actual review panel pipeline being built out so that a eval of the pipeline using the quick depth option can happen and be compared against those v zero results"

14:14:
> "917 pipeline set.  for the instructions go with parallel tracks"
