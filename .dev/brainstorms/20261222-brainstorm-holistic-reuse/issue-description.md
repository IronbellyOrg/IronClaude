Priority: High (a brainstormed spec that ignores existing systems wastes a whole planning cycle and sends builders down a duplicate path; no outage and no deadline, so not Urgent).

## Feature summary

Make `/sc:brainstorm` look for existing code, sibling systems, earlier brainstorm runs and open, in-progress and closed issues and pull requests before its agents design, make it weigh "reuse, extend slightly, or build new" as a first-class choice, and check the merged result for reuse afterwards. A debate run on 2026-12-22 produced a merged requirements specification for this change. A separate analysis of BMad Method v7.2.1 found that BMad does not already do this by itself, so the recommendation is to refactor `/sc:brainstorm`, not to send medium and larger work to BMad.

## Problem statement

### What happened

The complexity-rollout work (issue 1545) first had a spec set that built a stand-alone complexity engine. During the review, the owner steered the work toward a holistic proposal that extends the review engine and the Decide machinery (the Decide command and its eval harness), reuses the issue-screening code, and takes the existing consumers into account. That final proposal reuses or accounts for far more of the repository than the original did.

Measured gap (read from the files, counted on 2026-12-22): of 31 existing files the revised proposal builds on, the original spec set names 5, the consumer research names 7, and 24 are named by neither. All 17 Decide and eval-harness files are named by neither (no mention of the Decide command, the review command or the Decide harness at all). The original spec also closed the door on the best option with an unverified line: "Not in this plan: Changing the Review Panel ... four of its five reasons were not re-checked".

Premise correction: the original spec set was a hand-built plan and tracker (`spec_type: spec_and_tracker`), not a recorded `/sc:brainstorm` output, and how it was made is UNVERIFIED. It schedules a `/sc:brainstorm` run (`CONSOLIDATED-APPROACH.md:24,27`) but is not that run's output. The failure is real either way: today's `/sc:brainstorm` has the same structural gaps, so a recorded run would very likely have repeated it.

### Why `/sc:brainstorm` would repeat it today (FACT, files read on 2026-12-22)

1. The codebase scan runs only for code, architecture and incident topics (`~/.claude/skills/sc-brainstorm-protocol/SKILL.md:184`). A product or process topic gets no scan.
2. The enrichment queries are built from the topic's own name (`refs/handoff-routing.md:20-21`), so a sibling system under another name is never found.
3. Nothing searches issues or pull requests, open or closed.
4. Nothing requires an "extend it" or "build new" comparison, and nothing re-checks an inherited rejection.
5. The debaters see only the seed brief, so anything the scan did not put there cannot be debated.
6. After the merge, Wave 4 only prints; no step checks that the result reuses what exists.

### Human steering that fixed it (timeline of 19 steering messages, evidence file below)

Four of the first 17 owner messages introduced a reuse or extension idea that no agent had raised: treat the work as a module of the review engine like Decide (with the caveat that the review engine would gain input text); include the overlaps with the Decide command and reuse as much of that machinery as possible; override a wrongly inherited "cannot be done headless" ruling; and publish the evidence. Mechanisms that worked: a named sibling system, a request to compare against it, a challenge to an inherited rejection, and a debate that had to score the sibling approach against the original. These are the behaviours the pipeline should produce without a person.

## User story

As an owner who runs `/sc:brainstorm` on a topic, I want the run to find what already exists (code, siblings, past runs, issues and pull requests in every state), to weigh reusing or slightly extending it against building new, and to flag anything it ignored, so that the spec I get is holistic without me having to steer each idea in by hand.

## Proposed solution

The full specification is the merged output of a deep `/sc:adversarial` run (3 competing specifications, 28 of 28 points settled, convergence 1.0; first invariant probe FAILED with 4 HIGH findings, recheck PASSED after round 3; plan review FAILED once and the post-merge independent check FAILED once, each repaired surgically and rechecked PASS). Nothing in it has been run.

**Decision.** Two checkpoints inside `/sc:brainstorm` only; no new wave, skill, flag or shared rule until the eval passes.

1. Input side: one reuse-scan row in Wave 2A that fires in every domain. It replaces the two topic-name queries with capability and host-extension queries and writes `enrichment/neighbourhood.md` plus seed-brief sections `## Existing Systems and Issues`, `## Named Alternatives` and `## Required Designs` (numbered designs the debaters must address; overflow gets extra debate passes).
2. Output side: one post-merge reuse check at the end of Wave 3 that re-reads every cited file and line, writes `reuse-check.yaml` and adds fields to the return contract (additive only).

**Change list (all sizes are proposals):**

| ID | Change | Size |
|---|---|---|
| P0-1 | New reference `refs/reuse-scan.md`: routing rule, behaviour queries, candidate rule (at least 2 of 4 behaviour facets with quoted evidence), siblings table, neighbourhood search, rejection table, required-design rule, `## Reuse decisions` table, Wave 3 check | about 120 to 180 lines |
| P0-2 | `SKILL.md`: seed sections, one route-gated Wave 2A row, slot assignment, Wave 3 reuse check, contract fields | about 24 to 35 lines |
| P0-3 | `refs/handoff-routing.md`: replace the topic-name queries | about 20 lines |
| P0-4 | `refs/agent-spec-builder.md`: a `required-design` slot row that takes a number only | 4 to 15 lines |
| P0-5 to P0-7 | Eval gate trace, grader types, frozen scorers, four reuse-auditor fixtures (the auditor itself is not edited), the replay study and cost loop | evaluation sources |
| P1-1 | `sc-issue-protocol/scripts/fetch_candidates.py`: opt-in switch to keep pull requests (default unchanged) | about 10 lines and a test |
| P1-2, P1-3 | Cost measured from session usage; `/ponytail` A/B arms | runner and config |
| P2-1 | Shared rule for `/sc:workflow`, `/sc:design`, `/sc:spec-panel`, only after the brainstorm eval passes and each has an eval workspace | per command |

Honest size: 4 production files and about 250 lines (5 files with the fetcher), which is "substantial" by the bound the debate adopted ("slight" is at most 3 production files and 100 lines). It needs acceptance by the owners of the brainstorm skill and the issue protocol before anything is built; the specification is not approval to build.

**Light versus full routing.** A light path for small topics (fewer queries, no auditor) and a full path otherwise, so cost stays proportionate. **Limits on "slightly modify an existing system":** at most 3 files and about 150 lines, no more than 25 dependents, a named owner, compatibility kept, and no-go areas respected; anything larger returns to a normal plan.

## Acceptance criteria

1. The specification at the evidence folder below is accepted or amended by the owners of the brainstorm skill and the issue protocol (a ruling, not a build).
2. Evals exist and have been run before any production change is adopted:
   - Corpus: 24 topics (12 with a reuse candidate, 12 without) plus 6 held-out calibration cases, drawn from past brainstorm specs (the evidence counts 106 past run folders) including the revised complexity proposal.
   - Replay of the original complexity topic on a `git archive` extract of the last commit before the session (`891f61d77`), with a canary and a leak audit, old pipeline against new, no human hints.
   - Two blind, independent raters; scorers, arms and cases are hash-frozen before any scored call; a rerun, not a rescore, if anything changes.
   - Gate trace of the four gates (neighbourhood file written, seed sections present, required designs addressed, reuse check passes) and a chain trace from scan to final spec.
   - Positive return counted as: the pass lines hold and human steering is avoided on case 1.
3. Cost loop (owner's requirement R8, quoted below): whole-run token and time cost measured against gains; if cost rises past a pilot margin (the larger of 15 percent and twice the observed spread), `/ponytail` runs A/B simplification arms (at most 3 variants over 2 rounds, protected steps kept, fresh-seed confirmation) until the same results come at lower cost.
4. The six open medium findings and ten plan weaknesses (see Risks) are each resolved or explicitly accepted.

Owner requirements quoted verbatim (2026-12-22):

> "The brainstorm should include evals that must prove, based on past specs(including the revised complexity engine proposal) that either included or lacked wholistic consideration, the updates result in the brainstorm pipeline consistently evaluating wholistic strategies and applying those work a positive roi, encouraging brainstorm agents to slightly modify the existing systems to accomodate or the proposed spec."

> "Those evals should include the token/time cost of the changes against their changes and improvements with /ponytail being invoked if the cost increases to perform a/b tests to try to simplify and achieve the same results"

## Out of scope

- Building any of the changes in this issue (this issue records findings and a proposal; a plan comes after acceptance).
- A new wave, standalone skill, new flag, or edits to `reuse-auditor.md` in the first version.
- Moving `/sc:workflow`, `/sc:design` or `/sc:spec-panel` onto the shared rule before the brainstorm eval passes.
- Fixing the eight found-on-the-way defects below (each should be its own small issue).

## Components affected

`/sc:brainstorm` protocol skill (`SKILL.md`, `refs/handoff-routing.md`, `refs/agent-spec-builder.md`, new `refs/reuse-scan.md`); `sc-issue-protocol/scripts/fetch_candidates.py` (opt-in switch); `.dev/eval-workspaces/sc-brainstorm/` (new graders and fixtures); `.dev/eval-workspaces/reuse-auditor/` (four fixtures); read-only reuse of the Decide eval harness shapes, `/sc:cli-eval` and `/ponytail`.

## BMad Method v7.2.1 analysis and the routing recommendation

The owner's rule: if BMad already has this holistic strategy, keep brainstorm for small work and move medium and larger work to BMad; if it lacks it, refactor brainstorm. An analysis of BMad v7.2.1 (tag commit `5b9138e610fb5f9d16e302b4be3f5f031f440864`, released 2026-12-07, read statically from downloaded source; nothing downloaded was executed) was scored on ten criteria (C1 to C10) and then independently verified against the source by a second reviewer, who found one narrow blocking error (since corrected) and eight medium points (folded in below).

**Result: BMad lacks a checked reuse, extend and backlog-awareness habit, so the recommendation is to refactor `/sc:brainstorm`.**

| Criterion | BMad v7.2.1 |
|---|---|
| Existing-code awareness (C1) | Advisory. `bmad-forge-idea` tells the agent to read the project's files only when the user says the idea changes an existing project; `bmad-brainstorming` has no such step (its context list ships empty). A fast or headless run may finish a brownfield spec on guesses tagged `[ASSUMPTION]`. |
| Reuse and extend (C2, C5) | Advisory. `bmad-build` writes a "what to reuse" note in its Code Map, but the smallest route deletes it. The architecture-epic template has a required "Codebase grounding" section. The solution-design and tech-evaluation templates force a "keep or extend the current thing" option, but those are human-facing decision documents, not part of the default brainstorm-to-build path. |
| Collaboration and seams (C3) | Advisory. The PRD template has a required "Shared nouns and seams" section, filled from what the user says and not checked against code. |
| Issues and pull requests, any state (C4) | Absent. No step searches issues or pull requests for the same area before design. (Searched across the installable skills tree for GitHub command forms; docs prose and three non-method modules were not read in full.) |
| Human steering (C6) | Enforced by prompt halts and recorded decision lines. The strongest area. |
| After-spec independent check (C7, C8) | Partial. Breakdown validation by fresh subagents is mandatory prose; the architecture review rubric can reach code but may run inline or not at all on the quick tier. The only script gates are citation existence in `bmad-deep-recon` (`anchors` exits 1 on a missing cited line; it does not test that the claim is true) and tree integrity. The ticket trace script reports gaps and exits 0, so it does not stop a run. |
| Scale routing (C9) | Enforced in `bmad-build` (numeric defaults for one-shot versus full). The altitude choice is judgment. |
| Cost (C10) | Measured: smallest route is 3 step files, 1 plan and 1 launch; a medium epic is at least 10 documents, at least 10 launches and about 10 approvals; the largest route is 12 steps and 5 sign-offs. |

Overall: reuse is "a stated hope with a few well-placed prompts"; awareness of issues and pull requests is neither a habit nor a check. No evals in BMad target any of this. What was not settled: how often a model follows each prose step (nothing was run), and whether a team could close the gaps with BMad's empty customisation slots (read, not tested).

**BMad ideas worth borrowing into the refactor:** the recon `anchors` citation check (a script that fails when a cited line does not exist); the Code Map "what to reuse" note; the required "Codebase grounding" section with a done-when; the `Source conflict:` line when code contradicts a requirement; the retrospective "Duplication map" view; and numeric routing defaults.

## Alternatives considered

- Redirect medium and larger work to BMad: not chosen; BMad lacks the habit (table above), costs at least 10 documents for a medium epic, and has no issue or pull request awareness.
- Add a new wave or stand-alone skill: not chosen; Wave 2A already degrades safely and keeps `--unattended` behaviour.
- A rule in the seed brief only: not chosen; nothing would prove the search ran, which is how the original plan failed.
- Edit `reuse-auditor.md` now: not chosen; four fixtures come first.
- Shared rule for the other planning commands now: not chosen; they have no eval workspace.

## Impact analysis and risks

- Nothing was run: no pilot, replay, gate trace, eval or simplification trial. Every rule is a proposal, not a safeguard in force.
- The replay can leak the answer, can be gamed by output format, and the reuse checker has never run on described components; each has a guard in the specification.
- Five residual disagreements remain: whether replays read live issue text; whether a lost required design is a follow-up or blocks; what happens when the judge blinding check fails; the adoption statistic and acceptance bound (three variants, three rules); whether removing inherited rejections covers real user prohibitions.
- Six open medium findings (INV-006, INV-019 to INV-023): live issue text in replays; the replay tests the same discovery path the change ships; the deep budget fixtures cannot be built under one budget rule; the gate trace could become a tuning loop on the scored case; adoption and acceptance thresholds conflict; only 52 of 110 past run folders have a full timestamp for the replay commit rule.
- Ten recorded plan weaknesses (W2 to W11): two different "slight" numbers (100 versus 150 lines); inherited-rejection wording; statistics rules written incompletely; the stricter candidate rule not recorded; the light path omits three checks; a missing dissent on historical replays; the positive-return gate is not measurable for two of four steering ideas; the auditor may be idle in the first version; names not fixed; judge calibration set versus scored set.
- Unverified inputs: rater availability, the number of issues in the repository, whether an index can be built inside the archive extract, and the worktree reading of the owner's replay rule.

## Found on the way (suggest each as its own small issue, not part of this change)

1. The deep-depth budget numbers contradict each other: `SKILL.md:239-243` (350K per proposal, stop above 650K, so 3 deep proposals stop at 1,050,000) versus `refs/agent-spec-builder.md:146,152-153` (35K, downgrade only at 7 proposals); the measured runs show the 1.25 times hard kill is not enforceable as written.
2. The enrichment budgets disagree across four places (30K, 5K to 8K, 3K, about 3K).
3. Stale counts in the skill and spec (81 not 82 folders; the spec has 722 lines, not 684; `evals.json` holds 12 cases while cases 13 to 15 exist only in the spec).
4. The reflect protocol says the reuse auditor runs at both stages but the only call passes `stage=post`.
5. Agent-instruction quoting: the brainstorm skill uses single quotes while the adversarial skill's Mode B parser requires double quotes; runtime effect unverified.
6. `codebase-context` item 2 overstates the auditor gap; the real gap is that fingerprinting needs real source.
7. `fetch_candidates.py:180-192` writes empty candidate files when fetching fails, so a file's existence does not mean success.
8. The installed issue skill lags the repository copy (the repository copy drops the existing issue's quote from the merged related-issues file; issue 1080, commit 10296e3d0).

## Dependencies

Acceptance by the brainstorm skill and issue protocol owners; the fix for item 8 above before any replay reads issue text; a ruling that a `git archive` extract is not a worktree (CLAUDE.md worktree rule); rater selection; related work on issue 1545 (complexity rollout) and the Decide and review-engine issues, which this evidence feeds.

## Documentation needs

Update `HOW-WE-WORK.md` routing text only after acceptance; new reference file documented in the skill's reference index.

## Effort estimate and complexity

Specification and adversarial debate: done. Build (P0): about 250 lines across 4 production files plus fixtures and eval sources, then a pilot, the replay study and the cost loop. Complexity: high, because the eval design (leakage, blinding, frozen scorers) is the hard part, not the edits.

## Priority

High.

## Fix approach

Accept or amend the specification, then plan the P0 changes with `/sc:workflow`, build the evals first (gate trace, fixtures, frozen scorers), run the pilot and the replay on the old and new pipeline, run the cost loop, and only then land the production edits.

## Test plan

The eval design above is the test plan: 24 topics plus 6 calibration cases, the `git archive` replay of the original complexity topic with canary and leak audit, two blind raters, frozen scorers, gate trace g1 to g4, chain trace, topic-level statistics, and the cost and `/ponytail` loop with a fresh-seed confirmation.

## Evidence and decisions needed

The evidence is a local working folder and has not been committed or pushed: `.dev/brainstorms/20261222-brainstorm-holistic-reuse/` in the coordinator checkout (session evidence with the steering timeline, the merged requirements, the full adversarial artifacts, both independent checks, and the BMad analysis, scorecard and verification). Decisions for the owner:

1. Accept the "substantial" change for the brainstorm skill and the issue protocol, or ask for a smaller first cut.
2. Choose the blind raters for the eval.
3. Rule that a `git archive` replay extract is not a worktree.
4. Decide whether the eight found-on-the-way defects become separate issues.
5. Decide whether the evidence folder is committed and pushed on a branch so this issue can link pinned blobs.
