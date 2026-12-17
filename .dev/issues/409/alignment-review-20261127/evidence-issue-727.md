# #727 [BACKLOG] Dashboard becomes two-way: voting and responding, roadmap to version 2.0


## What was tried

Nothing has been built for this yet. Filed from the owner's note of 2026-11-22.

State read on 2026-11-22 (so the next person starts from facts):
- The observer dashboard (`superclaude observe`) is read-only by design. Its user guide (`docs/user-guide/observer.md` on master) says it "never approves, retries, terminates, dispatches, merges or messages". It shows the coordinator's questions (questions screen and Decision Desk) but has no way to answer them; the person answers in the coordinator's own terminal.
- It keeps no database. Questions live in process memory; the only stored files are an export record and a snapshot under the observer state folder.
- The first small step toward this roadmap is already filed: issue 726 (a vote on each question, kept as a local record). Its question of whether the read-only rule may be relaxed was answered by the owner in chat on 2026-11-22 (recorded as a comment on #726): yes, the dashboard is meant to become two-way. The vote itself still waits for the architecture and storage evaluation in this issue.

Update, 2026-11-25 (from the session logs and the planning folder `.dev/brainstorms/20261122-release-pipeline-bmad-ironclaude/`): no dashboard code has been written. The planning pipeline for this roadmap (issue #731) produced 15 epic drafts and 73 feature drafts, one per release item below, all on disk and none filed as issues; they wait for the owner to schedule each release. The `/sc:brainstorm --depth deep` on dashboard storage and the Postgres database has not been run (the only brainstorm in that folder is about who writes the spec at the hand-off from BMAD, the planning method, to IronClaude, so it does not count).

## Relevant files and links

- Related issues: #409 (TUI dashboard, open), #706 (observer follow-up, open), #604 (observer remote fleet, open), #606 (visual parity, closed; holds the Zellij go or no-go), #718 (dashboard items from the 655 split), #716 (coordinator next release), #726 (vote on interventions), #731 (reusable release-planning pipeline that holds the unfiled drafts for this roadmap).
- Code today: `src/superclaude/cli/observe/` (`view.py`, `questions.py`, `commands.py`, `export.py`), tests in `tests/observe/`, guide `docs/user-guide/observer.md`.
- The design mockups and "Clay's html dashboards" mentioned in the note: location Not known yet (the 20 synthetic designs are in the design package on branch `docs/409-orca-dashboard-designs`).

## Done when

Deliverable 1 is finished and the owner has recorded in chat which releases are scheduled:
- A written review of the release list below that breaks out the main changes and features of each step.
- A result from `/sc:brainstorm --depth deep` on the architecture, data storage and database needs of the later releases, including the per-project Postgres database and vectorised or otherwise organised session and decision history across coordinators and developers.
- Release 2 prep done first: use and evaluation of the current version, research of requirements, best approaches and similar GitHub projects, and the state and storage needs of a dashboard that becomes a two-way communication platform.

Each release in the list then gets its own issue when the owner schedules it; this issue closes when they exist or the owner drops them.

## Pick-up note

Do not build anything from this issue before the owner says go. The owner's order: the architecture and preliminary evaluation come first and take precedence over the release list; the priority is checking what is needed to support the two-way dashboard and building or changing it, including a Postgres database per project. Dashboard, watcher and coordinator work are meant to be developed together as needed.

The goal is that the dashboard replaces talking to the coordinator sessions directly. It is the one place where the person reads and answers everything the coordinators need (the 1.8 release in the list below is where the first write and respond features arrive: responses and answers go through the dashboard and are relayed to the coordinator). Decisions are made there, with as many coordinator questions as possible reduced to binary or multiple-choice questions for the person, and, when that fails, demands to the coordinator for more context, a better explanation, a debate of several proposals, extra validation, research, fact checking, or use of specific plugins or tools (for example ponytail).

**Owner answer (2026-11-25, in chat):** longer conversations do NOT move into the dashboard. In the near term they stay in the coordinator session; the 1.8 "you are needed in the coordinator session" notice is the whole plan for them. The longer-term goal is to brainstorm the best set of agents to (a) coordinate work and (b) talk with the person and handle new questions and requests. The coordinator session should be as narrowly focused on orchestrating as possible: take in updates from agents and from the dashboard, relay them to where they need to go, and make sure every agent and every person has the information and instructions they need at all times. This agent-set brainstorm is not yet a scheduled item; it belongs with the architecture work this issue puts first.

Reading notes (UNVERIFIED, mine): "Zelij" is read as Zellij; "1\n5 release" is read as 1.5; the version numbers such as 1.105 are kept as the owner wrote them. The planning drafts read the list as: 1.105, 1.505, 1.705 and 1.905 are test-and-CI releases between the numbered ones, and the Zellij review fills the 1.3 slot because the list jumps from 1.2 to 1.4.

**Correction (owner, 2026-11-25):** the sentence "The ultimate goal is NOT to replace interacting with the coordinator sessions" in the verbatim text below is wrong. The goal is for the dashboard to replace direct communication with the coordinators; the 1.8 line below (first write and respond features: the person's responses and answers go through the dashboard to the coordinator) is the intent. The same wrong sentence was copied from this issue into the planning folder's release plan and into every epic and feature draft (see the Update above), so those need the same correction before anything is filed. Where this note and the quote conflict, this correction wins. The quote is left unchanged as the record of the original note.

Owner's text, verbatim (2026-11-22):

> Backlog voting and responding for version 2.0 release
>
> Below is a high level roadmap of Dashboard work leading up to version 2 (With any supporting work on watcher / coordinator included in dashboard release. These 3 should be developed in lockstep as needed)
>
> Release 2 prep: First step is usage and evaluation of current version and evaluation and research of requirements, best approaches and any similar github projects to learn from that overlap to achieve the following below, especially initial voting and responding from the dashboard. Evaluate needs for state persistence and data storage related to the dashboard becoming a central bidirectional communication platform instead of simply an informational platform. The ultimate goal is NOT to replace interacting with the coordinator sessions, but it will be where all decisions should be made with as many of the coordinator interactions being boiled down to binary or multiple choice questions to the user or if that fails then demands to the orchestrator for more context, a better explanation, debating multiple proposals, extra validation, research, fact checking or invoking specific plugins(ie: ponytail or tools) as the need arises.
>
> This architectural and prelim eval takes precedence over the release 2 roadmap below. Priority is evaluating the needs and validating or building/ changing what is needed to support those and future needs, including the creation of a postgres database per project with the eventual goal of having current and past sessions and decisions vectorized(or organized in whatever way provides most benefit for least work) of all coordinators within a project, across all human developers have context about the activities of the other coordinators
>
> Release 2 and beyond: Moving past release 2 will be more user feedback systems used to gather data used to fine tune when and how the user is prompted
>
> Deliverable 1: Review of release plan below, breaking down the main changes and features and the invoke /sc:brainstorm --depth deep to brainstorm any changes in architecture or data storage or database needs to accomodate the following releases
>
> - Human validation of all features and desired functionality
> - Filing and fixing bugs for a version 1.1 with any high/medium issues.
> - 1.105 release: Additional automated tests or ci needed to have caught any high/medium bugs without needing human validation as well as regression tests
> - Filing Feedback based on current usage with a version 1.2 release
> - Review porting dashboard to Zelij and accessing it directly from Coder Workspace canvas with a new button
> - Planning testing and integration for a 1.4 release
> - Human testing, bug filing and fixing for 1 (line break) 5 release
> - 1.505 release: Additional automated tests or ci needed to have caught any high/medium bugs without needing human validation as well as regression tests
> - Review addition screens from initial tui mockups and Clays html dashboards, picking 2-4 more to recreate in TUI for version 1.6
> - Human testing, Bug filing a fixing for version 1.7
> - 1.705: Additional automated tests or ci needed to have caught any high/medium bugs without needing human validation as well as regression tests
> - Planning, brainstorming and implementation of first write/Respond features for a 1.8 release. This will involve boiling the coordinators needs into digestible multiple choice or binary decisions to the user or notifications that the user is needed in the coordinator session for a q&a or longer conversation
> - Human testing, feedback/feature requests, validation, bug filing and fixing for 1.9 release
> - 1.905: Additional automated tests or ci needed to have caught any high/medium bugs without needing human validation as well as regression tests
> - Implement feedback from 1.9 and additional write/respond features for 2.0 release





## COMMENTS

### ironbelly 2026-11-24T14:32:41Z
## Backlog review, 2026-11-24

Read-only review of this issue against the current source and its history (automated analysis, then an independent evidence review that passed).

- **State:** in-progress
- **Complexity / size:** Complex / L
- **Priority:** P2

#### Concrete next steps

1. Coordinator retrieves and checks #731's named release-planning artifacts against #727's acceptance criteria, including which owner decisions remain open. Reuse verified work; the signed consensus and unfiled drafts reported there do not prove the deep storage brainstorm or owner release scheduling is done.
2. Complete current-version use/evaluation and requirements/comparable-project research before implementing write/respond. Then complete the explicitly requested `/sc:brainstorm --depth deep` architecture work; retain the requirement to evaluate per-project Postgres and shared session/decision history. Decide what belongs in structured history before assuming vector storage or adopting #726's local-file proposal. This issue review did not run that separate brainstorm.
3. Specify selected-question identity, response authorization and routing to the correct coordinator, stale/duplicate handling, recorded outcomes, multi-developer access, retention and privacy. Preserve the current text-free snapshot contract unless an approved design explicitly changes it. A two-way direction is not a blanket authorization to issue Orca actions or persist private conversation text.
4. Finish the written release breakdown, reconcile release numbers and locate the unknown HTML references, obtain the owner's scheduling choices in chat, and let the coordinator create only the scheduled release issues. #731 says its 88 drafts are unfiled; do not equate those drafts with the required live issues. Close #727 only after its written-review/brainstorm/evaluation criteria are met and scheduled releases have issues, or the owner explicitly drops the remaining scope.
5. Keep implementation under the issue's explicit owner-go gate. Coordinate future dashboard, watcher and coordinator changes when the approved architecture needs them; do not invent a prerequisite to finish every related backlog issue first.

No GitHub changes, implementation, tests, installs, commits or database provisioning were performed. Current runtime/test health and other-branch acceptance artifacts are **UNVERIFIED**.

#### Dependencies

- **Blocks #726** (intervention voting): its live owner-ruling comment explicitly requires #727's architecture/storage evaluation first. This is the verified issue-number dependency, not an inferred implementation order.
- **Feeds #731** (reusable release pipeline): #731 requires learning from the first dashboard release before finalizing the reusable pipeline. It is a planning coordination relationship, not a hard prerequisite for beginning #727's research.
- **Needs owner scheduling/go**, as stated in #727; that decision is not another issue number. The read-only directional decision has already been recorded under #726.
- **No other hard issue-number prerequisite verified.** #409, #706, #604, #716 and #718 are related context, not proved blockers of the architecture evaluation. In particular, #718's November 22 comment parks report-tool-dependent items and does not gate the whole two-way dashboard roadmap.

#### Related issues

Live states checked on 2026-11-24:

- [#726](https://github.com/IronbellyOrg/IronClaude/issues/726), OPEN: intervention voting; the direct downstream feature and the recorded two-way ruling.
- [#731](https://github.com/IronbellyOrg/IronClaude/issues/731), OPEN: reusable release-planning pipeline; records the initial #727 planning work and where its drafts live.
- [#409](https://github.com/IronbellyOrg/IronClaude/issues/409), OPEN: parent terminal dashboard.
- [#706](https://github.com/IronbellyOrg/IronClaude/issues/706), OPEN: observer summaries, links, named steps, sweep alignment and scale tests. Its older 'must stay read-only' text is not the latest owner direction; consult #726's ruling and #727 before treating it as a permanent product restriction.
- [#604](https://github.com/IronbellyOrg/IronClaude/issues/604), OPEN: observer remote fleet.
- [#606](https://github.com/IronbellyOrg/IronClaude/issues/606), CLOSED: shipped visual parity. #727 also points here for the Zellij decision context; the exact current go/no-go is **UNVERIFIED** in this review, not presumed decided by closure.
- [#718](https://github.com/IronbellyOrg/IronClaude/issues/718), OPEN: dashboard/report items from the #655 split. Its latest comment parks report-dependent items and declines the other two report items; it is not evidence to drop #727.
- [#716](https://github.com/IronbellyOrg/IronClaude/issues/716), OPEN: coordinator next-release work; coordinate when required by the two-way design.

#### Related PRs

The live #727 issue mentions no PR. These verified merged PRs provide its current observer baseline; they do not implement its two-way roadmap:

- [#503](https://github.com/IronbellyOrg/IronClaude/pull/503): read-only observer release 1, merge `9e2608b03857c78ab89fc9439c85256d3bd5d989`.
- [#673](https://github.com/IronbellyOrg/IronClaude/pull/673): visual parity at 160/116/80 columns for #606, merge `b68d5eeaf618a8e33cde55cb660acfdd8f321f67`.
- [#708](https://github.com/IronbellyOrg/IronClaude/pull/708): observer/orchestrator user guides, docs only, merge `52d371e2c20a32a4c17613108daa7f0a295baa36`.

Local source history also names #514, #577 and #592 for question collection and Decision Desk evolution. Their live PR bodies were not inspected here, so their detailed scope is **UNVERIFIED** beyond the local commit subjects. No verified open implementation PR for #727 was found by the stated bounded searches. PR #740, the recently merged swarm dashboard fix, is a different dashboard and is not counted as #727 progress.

_Limits: the full GitHub event timeline could not be read in this review and is unverified. Nothing was changed on this issue other than this comment and its field values._


### clayphi 2026-11-24T18:14:35Z
@ironbelly thank you for the roadmap. One thought from how we expect to work with many coordinators at once. For one person to handle 20 or more pull requests a day, there needs to be one place to ask "where does this stand?" and to send a message to any coordinator. Jumping between coordinator sessions will not scale. The review item "routing to the correct coordinator" looks like the key part either way.

We would like to offer one idea for how that place could work. Much of our own work already happens through agents rather than screens, so the single place could be a small set of contact agents (two or three), each following several coordinators, that can answer "where does this stand?" and pass a message on. The dashboard would stay as one view of the same data. We know the earlier research found that one agent for everything does not keep up with 5 projects of 10 to 15 worktrees each. A few agents, each with a bounded set of coordinators and all reading the same code-generated feed, might avoid that flood. Would it be worth trying both ways on a small scale? The same question applies to the "orchestrator of orchestrators" line in plan item 3 of #409 and to the cross-host view in #604.

Happy to help write it up.


### ironbelly 2026-11-25T13:42:38Z
Coordinators need a consistent syntax for asking questions prompting for decisions providing context that can be easily grabbed from session logs or stored in a database 

Perhaps a template a script or something that ensures every open question has a prefix body structure and a suffix around status and any related items. 

Ultra simple front matter essentially as we're going to want to store these in a database so they can persist between workspace restarts and better when people go to sleep but more importantly so that they can be looked up efficiently and organized. Ideally a tool call for the body from the agent can go into a script and it can log it all into a json or a relational database

### ironbelly 2026-11-26T05:09:43Z
The full findings file for this issue is at https://github.com/IronbellyOrg/IronClaude/blob/05ef7aac089e545ac78c7bf098df05bef6f5c8ed/.dev/issuecleanup/g5/727/findings.md. It is part of PR 861.

