# Owner direction for issue 917, addendum 1 (2026-12-17, 18:33 UTC)

Recorded by the coordinator COORD-IronClaude from the owner's chat message of 2026-12-17 18:33 UTC. The owner's words are quoted verbatim in the appendix. This addendum adds to `owner-direction-20261217.md`; where they disagree, this addendum wins.

## 1. Answer to Track C decision OD-1

Track C, `.dev/issues/917/tracks/track-c/merged-requirements.md`, "Owner decisions", OD-1 ("May the coordinator take on the Decide duties as one set?"): the owner answered **Yes** ("917 - Yes"). Rows C1, K1, the F2 file read, decision Tasks and the four Contract text edits ship as Track C specified. OD-2 to OD-5, Track B section 18.10 items 1, 6 and 7, and Step 0 question 3 (strict or loose quote check) are still open; carry them as open.

## 2. Deployment and testing phase (new roadmap phase; merge into the spec and plan 2)

- **At least one week of shadow running.** The deployment and testing phase runs the Decide pipeline at every opportunity for at least a week, while still asking the person to make the decision or answer the question. The pipeline's output is recorded, never acted on, in this phase.
- **The person's answer unblocks the worker at once.** The answer goes back to the asking worker as today; the Decide pipeline runs in parallel and never delays it.
- **Two pipelines in parallel, chosen by complexity.** Every ask runs two Decide pipelines in parallel: default (standard) and quick, or deep and quick, depending on the complexity of the ask. The spec defines the complexity rule that picks the pair.
- **Investigate the Shadow Run module for this.** Issue 531 ("Shadow Run Module", open, not built) describes a general module that runs pipeline variations in parallel with real runs and records their results; the reflect shadow mode of PR 519 is its first instance. Investigate whether this phase should be built on it (or as its first Decide use), and say what is missing.
- **Every decision saved in the Coordinator branch, with the human's answer.** All decisions are saved in the coordinator's branch (`Coordinator`) with a record of the human decision.
- **A scoring table is generated** with these columns:
  - complexity;
  - answers: quick, default, deep, human (the answer each source gave);
  - cost and time: tokens and time for quick, default and deep; for the human, time only, measured from when the question or decision was asked to when the answer was received.

## 3. How asks are presented (new; coordinate with issues 989 and 1298)

- Analyze IronClaude for existing mechanisms that standardize the format and presentation of asks (the coordinator's survey: `.dev/issues/917/ask-format-survey.md` in the Coordinator checkout, copied here when ready).
- Asks carry minimal frontmatter and syntax.
- Each worktree keeps a decisions and answers file (CSV or JSON), updated with each decision or question and its answer. This requirement belongs to issue 989 (outstanding-decision ledger); the Decide design must use what 989 builds and must match the dashboard's needs, so nothing is duplicated.
- Each decision or question follows a template, is categorized, and meets minimal thresholds. This belongs to issue 1298. The goal: the sweep catches 100 percent of decisions and questions asked, each is clearly called out, and its format gives the Decide pipeline everything it needs to make the best decision possible.
- Decide's request format (`contract.md`, `decide-request/1`) reads asks in that format; the merge step records where Decide depends on 989 and 1298.

## Appendix: the owner's words, verbatim (2026-12-17, 18:33 UTC)

> 917 - Yes
> 917 - Our deployment and testing phase of this plugin should include at least a week of running the decide pipeline at every opportunity but still asking the user to make the decision or answer the question.
>  -- The user answering the question can go back to the worker agent to unblock it while the decide pipeline runs in parralel.
>  -- Investigate using the Shadow Run module for this, so that 2 decide pipelines are always run in parallel, default and quick, or deep and quick, depending on the complexity of the ask.
>  -- All decisions are saved in teh coordinator branch along with a record of the human decision and a scoring table is generated, with columns for complexity, quick, default, deep, human (the last 4 being the answer giving by each source), with another grouping for token/time of quick, default, deep, human (with the human being limited to time, and it being the time between when the question/decision was asked and when the answer was received)
> 917 - Another consideration is how decisions and questions are presented to the user.  Analyze Ironclaude for any mechanisms or standardizing the format and presentation of these asks.
>  -- They should have minimal frontmatter to them and syntax
>  -- Each worktree should have a decisions/answers csv or json that is updated with each decisin/question and their answers
>  --- 989 This requirement is part of this issue https://github.com/IronbellyOrg/IronClaude/issues/989 . Update this issue with context and instructions relevant to our discussion and needs around the decide command and that what we produce in this doc is inline with the needs of the dashboard we are making so we are no duplicating work or systems
>  -- Each decision / Question should follow a template, should be categorized, and should meet minimal threshholds.  This last point should be covered by https://github.com/IronbellyOrg/IronClaude/issues/1298
>  --- 1298 - Update this issue with context and instructions relevant to our discussion and needs around the decide command.  The goal is that sweep will catch 100% of decisions and questions being asked, that they are very clearly called out, and that their format and presentation provides the decide pipeline everything it needs to make the best decision possible

Also in the same message, for another issue: "1437 decline the request" (done: thread answered and resolved, PR 1437 merged, issue 1252 closed).
