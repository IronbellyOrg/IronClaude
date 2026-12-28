---
ask_format: 1
title: Where commands and skills stop to ask a person, ranked for a Decide call
issue: 919
status: list for the owner, nothing wired
---

# Where commands and skills stop to ask a person, ranked for a Decide call

## In plain words

Background: This is a ranked list of the places found where a command or a skill of this repository stops to ask a person a question or puts a set of decisions to them (the list can miss a place; "Limits of the method" below says why), written for issue 919 (the request to review all commands and skills and say where a call to Decide, the tool behind `/sc:decide` that recommends an answer to an open decision, would be worth adding). Nothing is wired by this file: no command, skill or agent was changed.

What each answer does:

- Top five, automatic: each of the five places named first becomes its own issue to add a Decide call that runs without being asked.
- Top five, on request: the same five issues are opened, but the call runs only when a person asks for it.
- None for now: no issue is opened until the deeper Decide runs of issue 1720 (the work to switch Decide's multi-model settings back on) work.
- Other places: the owner names the places and says whether their call is automatic or on request, and each becomes its own issue.

Risks: This list could be read as permission to call Decide everywhere. It is not permission to call Decide anywhere; only the owner's answer to the question at the end starts any work. Decide's deeper settings are still switched off (issue 1720), so today a call can only use the basic single-model setting.

## How this list was made

**What was reviewed.** The review was made at commit `999325cec71b486caba0a71ac728a7588c369e22` of this repository. It covers the 46 command files under `src/superclaude/commands` (every `.md` file there except `README.md`) and the 38 skill folders under `src/superclaude/skills`. Agent files were not reviewed.

**Which commit the line numbers hold for.** The branch of this file was moved forward after the list was made, and 19 files of the command and skill folders changed on the way (step 5 below). Every line number cited in this file was refreshed afterwards and holds at commit `311c111e66124e433fe343f2abf19196cf3833e6`, the commit this file's branch starts from. The command files and the skill folders are the same at that commit and at commit `b6d0f06aac1e1cf10b9a57390b69ee64c83028cd` of the `integration` branch, the latest one checked, so the numbers and the list hold there too. A later change to a cited file can move its lines again.

**What counts as an asking place.** An asking place is a step that does one of two things. It stops and waits for a person's answer to a question (also when the question goes to the coordinator, the session that stands in for the owner). Or it puts a set of decisions to the user: it shows a person two or more open decisions, options or findings to choose among, approve or rule on, whether or not the text words a question or says to wait. A prompt inside a script counts, and so does a printed message that puts a question or a decision to a person. These do not count: a rule that says a step must not ask, an example, quoted text, a message to another agent that no person answers, and a notice that only reports waiting.

**Step 1: text searches.** Three searches were run with `git grep`, which reads every tracked file, over `src/superclaude/commands` and `src/superclaude/skills`, without regard to upper or lower case.

- Core terms: `AskUserQuestion`, `DECISION NEEDED`, `ask the user`, `STOP and ask`.
- Wide terms: `prompt user`, `prompt the user`, `ask user`, `asks the user`, `wait for the user`, `user approval`, `confirm with the user`, `confirm before`, `present to user`, `present to the user`, `y/n`, `yes/no`, `yes / no`, `STOP AND WAIT`, `--interactive`, `outstanding decisions`, `user decision`.
- Script terms, over files that are not Markdown: `input(`, `getpass`, `read -p`, `read -r -p`, `select ` at the start of a shell line, `click.confirm`, `click.prompt`, `questionary`.

**Step 2: a full read by helpers.** Every command file and every tracked file of the 38 skill folders (scripts, JSON, YAML, text and files without an extension included) was then read in full by a helper agent on a small model (Haiku 5.5, read-only), which listed the asking places it found. The searches were leads for the helpers and never the only evidence. These file-reading helpers ran on Haiku. Two other kinds of helper worked on this list later: the readers that filled the table of cited line numbers ran on Sonnet, and the advisers that the build procedure calls after a second failed review ran on Opus.

**Step 3: a read of each candidate.** The session that wrote this list then read the steps the searches and the helpers pointed to, and gave every candidate either an entry in this file or a recorded reason for leaving it out.

**Step 4: a search for wordings that leave an act or a choice with a person.** The reviews of this list found places that put no question but name ways on for a person. Two scripts therefore searched the 46 command files and the 38 skill folders for the wordings of such places (for example "by hand", "yourself", "offer", "as advice" and "a person decides"). The session read every hit (the matched words and the text around them, and the whole step where a place could be meant) and gave it an entry or a recorded reason for leaving it out. Entries P-132 to P-145 come from the last run of this search; both scripts, their output and the reasons are kept with the ledger.

**Step 5: the changes made after the review commit.** A review of the pull request for this file found that the branch had been moved forward from the review commit to `311c111e66124e433fe343f2abf19196cf3833e6`, that some cited text had moved by a line or two, and that the crash recovery skill had gained two asking places. Two scripts, kept with the ledger, answered this. The first (`refresh-lines.py`) found the text of every cited line again in the newer tree and rewrote its number: 58 of the 674 numbers moved, in 6 files, and no cited line had been rewritten or removed. The second (`changed-since.py`) searched every line added to the command files and the skill folders between the review commit and commit `b6d0f06aac1e1cf10b9a57390b69ee64c83028cd` of the `integration` branch with every search term of steps 1 and 4: 19 files had changed, with 391 added lines and 6 hits. The session read the six hits and every other added line of the Markdown files, and searched the changed scripts for prompts. Two hits are asking places and became entries P-146 and P-147; the other four are rules for the session itself or a note that never asks, and their reasons are kept with the ledger. The helpers of step 2 did not read the changed files again.

**Limits of the method.** The read record is the helpers' own report: each helper states which line ranges it read, and no tool measured that independently. A place that no search term matches and no helper lists still passes the checks, so the list can miss a place. The two places of step 5 were missed in just this way until a review found them: they entered the repository while the list was being made. The list is complete only up to commit `b6d0f06aac1e1cf10b9a57390b69ee64c83028cd` of the `integration` branch, and for the lines added after the review commit it rests on the searches of step 5 and one session's reading, not on a second full read by helpers.

**Where the evidence is kept.** The ledger of candidate places (one row per candidate, with its entry id or the reason it was ruled out), the three files of search hits and the helpers' read records are kept in the task package `TASK-WF-issueSummary-20261226-015542` under `.dev/tasks/`, in its `artifacts` folder.

**Two limits that apply to every entry.** Both were recorded in the analysis made when issue 919 was claimed (`.dev/issues/919/analysis/analyze-commands.md`) and were read again in the skill file for this list.

1. With the basic setting, the only one that runs today, the calling session answers the question itself. Step 5 of `src/superclaude/skills/sc-decide-protocol/SKILL.md` (line 32) says: "answer it yourself in this session". A Decide call made directly from a command or a skill therefore adds no second model. Line 15 of the same file says: "Only `v0` runs for now." (`v0` is the code name of the basic single-model setting.)
2. A call that passes the question as typed text records this repository's name in its request file, even when the command runs in another project. Step 1 of the same file (line 28) writes the request "with `repo: "IronbellyOrg/IronClaude"`".

## Decide today

Among the commands and skills, one step calls Decide today: the coordinator's watch step, in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`. The call is on line 27, which tells a helper agent to "run `/sc:decide` on the printed `request.json` through the Skill tool" for a question from a worker session (a separate Claude session doing one piece of work). Not every such question gets a call. That file sets the conditions, from line 10 on, and they are not summarised here.

The rule that says which questions a Decide answer may be sent for is in `src/superclaude/core/WORKER-CONTRACT.md`, line 166 (the paragraph that starts "Decide on a relayed Dispatch question"; a Dispatch question is one that a worker sends to the coordinator through Orca, the tool that starts and messages the worker sessions). It says a Decide answer is "a recommendation, not a settlement of the ask", and that a ruling, a plan approval, a permission prompt, a merge, a push or another outward action stays with the person.

## Ranking

The ranking rule: the value of a Decide call at a place is how often the place interrupts a person and how much a recommendation attached to it would help. That value is set against the cost of the call (time and model calls) and the harm if a wrong recommendation is acted on. A place whose answer only the owner may settle, a prompt inside a script, and a place that needs a Decide setting that does not run today rank lower.

The rule was applied in seven groups, and the last column of the table names the group of each place. Group 1 is the five places named under the table; for these the source step was read again to see what help it already gives. Group 2 holds places that need only the basic setting (the single-model setting that runs today) and where the entry sees a clear gain; group 3 holds such places with a small gain. Group 4 holds places whose answer only the owner may settle, where a call could only be advice. Group 5 holds places that need a setting that does not run today: the deeper runs of issue 1720 (the work to switch Decide's multi-model settings back on), or the quick mode of issue 1140 (a request for a quick Decide mode, still open). Group 6 holds prompts and messages of scripts where the entry sees some gain. Group 7 holds places where the entry sees no gain worth a call, where the gain is already taken, where only the person can know the answer, or where no setting is suitable. Outside group 1, a place that fits two groups is in the later one. Inside groups 2 to 7, places whose entry calls the gain high come first, then the others by entry id; an entry that says "as for" another entry counts as that entry. The order by id is not an order of value. P-54 (conflicting signals after a crash) has a high gain but is not among the five: its skill lists it as an edge case and says "Do not pick a side", so that rule would have to change first. The table gives the kind of answer and the setting in short form; the full wording is in each entry. The ranking is a judgement. It approves nothing and decides nothing: no place below has a Decide call because of this list, and none gets one until the owner answers the question at the end of this file.

The table names each place by its command or skill. These are the commands, each as its entry further down describes it:

- `/sc:adversarial`: which has several agents debate two or more drafts and merge the best one.
- `/sc:agent`: the general helper that owns a task from start to finish.
- `/sc:auggie-review`: a code review of a change.
- `/sc:brainstorm`: which turns an idea into a written proposal through questions and a debate.
- `/sc:cleanup`: which removes dead code and unused files.
- `/sc:cli-eval`: which creates or runs a suite of tests of the command-line tools.
- `/sc:coordinator`: which sets a session up as the coordinator of worker sessions.
- `/sc:issue`: which claims an existing GitHub issue or creates a new one.
- `/sc:iteration-clickup`: which builds the items of a planned iteration in ClickUp (the team's task board).
- `/sc:iteration-plan`: which plans one iteration of a team.
- `/sc:recommend`: which says which command or skill fits a goal.
- `/sc:reflect`: which checks a plan before work or audits finished work.
- `/sc:release-split`: which studies whether a release should be cut in two.
- `/sc:release-testing`: which tests a release candidate.
- `/sc:spec-panel`: a review of a specification by a panel of expert roles.
- `/sc:spec-panel-stoprule`: the variant of the panel review in which a separate grader agent decides which findings block and a script computes the verdict.
- `/sc:swarm-wizard`: a guided setup of a review by many small agents.
- `/sc:task`: which runs a task at one of several levels of checking.
- `/sc:troubleshoot`: which finds the cause of a fault.
- `/sc:worktrees`: which cleans up finished working copies of the repository.
- `/sc:research`: a web research run.
- `/sc:business-panel`: a discussion of a business document by a panel of expert roles.
- `/sc:pr-submit`: which opens a pull request and handles the automatic reviewers' findings.
- `/sc:pm`: the project manager command.
- `/sc:post-release`: the follow-through after a release.
- `/sc:workflow`: which writes an implementation plan and has it reviewed.
- `/sc:release`: which releases a tested candidate.
- `/sc:release-prep`: which prepares a release.
- `/sc:sweep`: which writes one read-only report on runs, worktrees and sessions.
- `/sc:validate-tests`: which checks, against written test cases, that tasks are sorted into the right level of checking.

Other names in the table: `/sc:cleanup-audit` is a read-only audit of the repository that recommends what to clean up; `/sc:closeout` settles a merged pull request and decides whether its issue is done; `/sc:decide` is the Decide tool itself; `/sc:git` runs local git steps for a person; `/sc:implement` carries out a written plan task by task; `/sc:init-lite` is a read-only audit of what a project loads into a session's context. The session tool is a script in the folder `src/superclaude/skills/ccsession-tag` that gives Claude sessions names. The skill `confidence-check` assesses how ready a session is before it starts work, and the skill `sc-crash-recovery` reports the work found after a crash. ClickUp is the team's task board. A worktree is a working copy of the repository. A worker is a separate Claude session doing one piece of work. A swarm is a review by many small agents. Monitor level 1 is the setting of `/sc:pr-submit` at which the run proposes fixes and edits nothing. The stop-rule variant and the stop-rule panel are `/sc:spec-panel-stoprule`. A release candidate is the commit that `/sc:release-testing` tests. A repair chain is the follow-up that a review or a diagnosis offers: a repair plan, the review of that plan, and a check after the repair. A submodule is a repository kept inside another. The classifier is the step of `/sc:task` that picks the level of checking. Origin is the copy of the repository on GitHub that a checkout pushes to.

| Rank | Entry | Command or skill | The place in a few words | Kind of answer | Decide setting it needs | Group |
|---|---|---|---|---|---|---|
| 1 | P-11 | `/sc:issue` | the one question before a new issue is filed | a choice between options | basic | 1 |
| 2 | P-68 | `/sc:issue` | the decisions an issue summary leaves open | all three kinds occur | basic | 1 |
| 3 | P-7 | `/sc:cleanup` | approve the removal of code that may still be used | a choice between options | basic | 1 |
| 4 | P-33 | `/sc:pr-submit` | "fix these?" after the reviews of a pull request | a choice between options | basic | 1 |
| 5 | P-50 | `/sc:coordinator` | the showing of the outstanding decisions | all three kinds occur | basic | 1 |
| 6 | P-54 | the skill `sc-crash-recovery` | conflicting signals left for the person | a matter of fact | basic | 2 |
| 7 | P-4 | `/sc:auggie-review` | offer the follow-up chain after a code review | a choice between options | basic | 2 |
| 8 | P-6 | `/sc:brainstorm` | choose what to do when a follow-up skill is missing | a choice between options | basic | 2 |
| 9 | P-9 | `/sc:cli-eval` | confirm the exact test run and its safety settings | a choice between options | basic | 2 |
| 10 | P-16 | `/sc:reflect` | offer the repair plan after an audit | a choice between options | basic | 2 |
| 11 | P-19 | `/sc:spec-panel` | which release a technical design covers | a matter of fact | basic | 2 |
| 12 | P-20 | `/sc:spec-panel` | whether to open an issue for the smaller findings | a choice between options | basic | 2 |
| 13 | P-22 | `/sc:spec-panel-stoprule` | which release a technical design covers (stop-rule variant) | a matter of fact | basic | 2 |
| 14 | P-25 | `/sc:swarm-wizard` | stop and ask when the review choice is unclear | a choice between options | basic, as advice only | 2 |
| 15 | P-29 | `/sc:troubleshoot` | offer the repair chain after a diagnosis | a choice between options | basic, as advice only | 2 |
| 16 | P-39 | `/sc:auggie-review` | go on or rework the plan after its review, in the repair chain of a code review | a choice between options | basic | 2 |
| 17 | P-41 | `/sc:auggie-review` | how to go on when the check after the repair fails | a choice between options | basic | 2 |
| 18 | P-42 | `/sc:cleanup-audit` | the files of an audit that need a person's decision | a choice between options | basic | 2 |
| 19 | P-44 | `/sc:cli-eval` | go on when a source document of the test tools is missing or was moved | a choice between options | basic | 2 |
| 20 | P-61 | `/sc:implement` | confirm that an interrupted archive run has stopped | a matter of fact | basic, as advice only | 2 |
| 21 | P-64 | `/sc:git` | the clean-up lines a person may choose from | a choice between options | basic, as advice only | 2 |
| 22 | P-66 | `/sc:brainstorm` | design or implement next, after a brainstorm | a choice between options | basic | 2 |
| 23 | P-72 | `/sc:issue` | the other approaches listed in a new feature issue | a choice between options | basic | 2 |
| 24 | P-76 | `/sc:post-release` | confirm the output folder of a post-release run | a choice between options | basic | 2 |
| 25 | P-80 | `/sc:pr-submit` | "resolve these conflicts?" at monitor level 1 | a choice between options | basic | 2 |
| 26 | P-85 | `/sc:recommend` | the plugins to pick from after a plugin search | a choice between options | basic | 2 |
| 27 | P-88 | `/sc:reflect` | the decisions a reflect report leaves to a person | a choice between options | basic | 2 |
| 28 | P-90 | `/sc:reflect` | go on or rework the repair plan after its review, in the repair chain of reflect | a choice between options | basic | 2 |
| 29 | P-91 | `/sc:reflect` | revert, patch or accept after the check of the repair, in the repair chain of reflect | a choice between options | basic | 2 |
| 30 | P-95 | `/sc:release-split` | the repair options when a split is not verified | a choice between options | basic | 2 |
| 31 | P-99 | `/sc:release-testing` | a commit that the development branch holds | a matter of fact | basic, as advice only | 2 |
| 32 | P-104 | `/sc:swarm-wizard` | run the next step or review again, after a swarm run | a choice between options | basic | 2 |
| 33 | P-106 | `/sc:swarm-wizard` | resume or retry after a swarm run that partly failed | a choice between options | basic | 2 |
| 34 | P-108 | `/sc:troubleshoot` | go on or rework the repair plan after its review, in the repair chain of a diagnosis | a choice between options | basic | 2 |
| 35 | P-109 | `/sc:troubleshoot` | revert, patch or accept after the check of the repair, in the repair chain of a diagnosis | a choice between options | basic | 2 |
| 36 | P-113 | `/sc:release` | the temporary checkout of a release cannot be made | a choice between options | basic, as advice only | 2 |
| 37 | P-118 | `/sc:pr-submit` | the ways on when the conflict handling of a pull request halts | a choice between options | basic, as advice only | 2 |
| 38 | P-119 | `/sc:pr-submit` | what to do with a fix that was not pushed | a choice between options | basic, as advice only | 2 |
| 39 | P-124 | `/sc:validate-tests` | what to change after failed classification tests | a choice between options | basic | 2 |
| 40 | P-125 | `/sc:pr-submit` | finish or abort a resolved merge that a pull request run left uncommitted | a choice between options | basic, as advice only | 2 |
| 41 | P-128 | `/sc:troubleshoot` | the decisions a diagnosis report leaves to a person | a choice between options | basic | 2 |
| 42 | P-131 | `/sc:post-release` | which release tag is meant when only longer names start with the version | a choice between options | basic, as advice only | 2 |
| 43 | P-38 | the skill `confidence-check` | more context at low confidence | a matter of fact | basic | 3 |
| 44 | P-65 | the skill `sc-crash-recovery` | the work found after a crash and the next commands to choose from | a choice between options | basic, as advice only | 3 |
| 45 | P-82 | `/sc:recommend` | a required input that is missing from the request | a matter of fact | basic | 3 |
| 46 | P-97 | `/sc:release-testing` | resume or drop a release candidate that is already open | a choice between options | basic, as advice only | 3 |
| 47 | P-132 | `/sc:git` | unstage the changed record of a submodule or commit it first | a choice between options | basic, as advice only | 3 |
| 48 | P-136 | `/sc:git` | finish or abort an unfinished git operation, in the status advice | a choice between options | basic, as advice only | 3 |
| 49 | P-139 | `/sc:auggie-review` | narrow the target or force the run when a change is too large to review | a choice between options | basic | 3 |
| 50 | P-142 | `/sc:research` | design or implement next, after a research run | a choice between options | basic | 3 |
| 51 | P-10 | `/sc:coordinator` | the typed go before a merge | only the owner may settle it | basic, as advice only | 4 |
| 52 | P-12 | `/sc:iteration-clickup` | the approver's exact line before ClickUp items are created | only the owner may settle it | basic, as advice only | 4 |
| 53 | P-14 | `/sc:iteration-plan` | a blocking finding still open after the second review of an iteration plan | only the owner may settle it | basic, as advice only | 4 |
| 54 | P-30 | `/sc:worktrees` | the person's yes before a worktree is archived or removed | only the owner may settle it | basic, as advice only | 4 |
| 55 | P-46 | `/sc:issue` | approve a worker's plan | only the owner may settle it | basic, as advice only | 4 |
| 56 | P-47 | `/sc:coordinator` | the go that names a close | only the owner may settle it | basic, as advice only | 4 |
| 57 | P-48 | `/sc:coordinator` | a new approval before handed-back work restarts | only the owner may settle it | basic, as advice only | 4 |
| 58 | P-57 | `/sc:git` | commits on no branch in a repository kept inside another | only the owner may settle it | basic, as advice only | 4 |
| 59 | P-59 | `/sc:implement` | the owner's choice after a commit step stops | only the owner may settle it | basic, as advice only | 4 |
| 60 | P-77 | `/sc:post-release` | confirm the outward actions of a post-release run | only the owner may settle it | basic, as advice only | 4 |
| 61 | P-78 | `/sc:post-release` | which commit is right when the local and the published release tag differ | only the owner may settle it | basic, as advice only | 4 |
| 62 | P-83 | `/sc:recommend` | a project rule that conflicts with the authority the person asked for | only the owner may settle it | basic, as advice only | 4 |
| 63 | P-96 | `/sc:release-testing` | required test rows that have no result | only the owner may settle it | basic, as advice only | 4 |
| 64 | P-107 | `/sc:task` | a diagnosis that points at the test or at the documents instead of the code | only the owner may settle it | basic, as advice only | 4 |
| 65 | P-115 | `/sc:release-prep` | which version to prepare | only the owner may settle it | basic, as advice only | 4 |
| 66 | P-116 | `/sc:release-prep` | when to make a held draft pull request of a release preparation ready | only the owner may settle it | basic, as advice only | 4 |
| 67 | P-117 | `/sc:release-prep` | a failed check of a release preparation that the run cannot repair | only the owner may settle it | basic, as advice only | 4 |
| 68 | P-123 | `/sc:sweep` | what to close or remove after a sweep report | only the owner may settle it | basic, as advice only | 4 |
| 69 | P-126 | `/sc:pr-submit` | a commit that the evidence check of a pull request run refuses | only the owner may settle it | basic, as advice only | 4 |
| 70 | P-129 | `/sc:pr-submit` | a review finding that needs a person's decision in a pull request run | only the owner may settle it | basic, as advice only | 4 |
| 71 | P-133 | `/sc:git` | which commit to keep when a submodule and its record have diverged | only the owner may settle it | basic, as advice only | 4 |
| 72 | P-137 | `/sc:git` | restore or keep files that changed outside the commit set, and release the saved state | only the owner may settle it | basic, as advice only | 4 |
| 73 | P-140 | `/sc:closeout` | an issue that a person reopened after it was closed out | only the owner may settle it | basic, as advice only | 4 |
| 74 | P-143 | `/sc:init-lite` | what to slim down after an audit of what a project loads into context | only the owner may settle it | basic, as advice only | 4 |
| 75 | P-144 | `/sc:pr-submit` | when to mark a pull request ready that a run left as a held draft | only the owner may settle it | basic, as advice only | 4 |
| 76 | P-145 | `/sc:issue` | an issue hand-over that is left for a person to resolve | only the owner may settle it | basic, as advice only | 4 |
| 77 | P-21 | `/sc:spec-panel` | the open blocking findings after the last allowed review | a choice between options | deeper runs (issue 1720) | 5 |
| 78 | P-23 | `/sc:spec-panel-stoprule` | the open blocking findings after the last allowed review (stop-rule variant) | a choice between options | deeper runs (issue 1720) | 5 |
| 79 | P-27 | `/sc:task` | choose the checking level when the classifier is unsure | a choice between options | quick mode (issue 1140) | 5 |
| 80 | P-111 | `/sc:workflow` | the open blocking findings of a plan after the last allowed repair | only the owner may settle it | deeper runs (issue 1720) | 5 |
| 81 | P-1 | `/sc:adversarial` | pause at the decision points of a debate | a choice between options | deeper runs (issue 1720) | 5 |
| 82 | P-3 | `/sc:agent` | go back to the person when confidence stalls | a matter of fact | deeper runs (issue 1720) | 5 |
| 83 | P-5 | `/sc:brainstorm` | pause during a brainstorm | a choice between options | deeper runs (issue 1720) | 5 |
| 84 | P-13 | `/sc:iteration-plan` | the approval brief of an iteration plan | only the owner may settle it | deeper runs (issue 1720) | 5 |
| 85 | P-17 | `/sc:release-split` | confirm between the phases of a release split | a choice between options | quick mode (issue 1140) | 5 |
| 86 | P-18 | `/sc:release-testing` | the owner's ruling after two failed fix rounds of a release test | only the owner may settle it | deeper runs (issue 1720) | 5 |
| 87 | P-26 | `/sc:swarm-wizard` | ask before launching the swarm | a choice between options | quick mode (issue 1140) | 5 |
| 88 | P-34 | `/sc:research` | confirm the plan of a research run | a choice between options | quick mode (issue 1140) | 5 |
| 89 | P-37 | the skill `confidence-check` | alternatives and questions at middling confidence | a choice between options | deeper runs (issue 1720) | 5 |
| 90 | P-45 | `/sc:closeout` | the one question when it cannot be told whether an issue is done | a matter of fact | deeper runs (issue 1720) | 5 |
| 91 | P-51 | the skill `sc-crash-recovery` | a project path that does not exist | a matter of fact | quick mode (issue 1140) | 5 |
| 92 | P-60 | `/sc:implement` | fix, ruling or resume after a task fails its review for good | only the owner may settle it | deeper runs (issue 1720) | 5 |
| 93 | P-62 | `/sc:issue` | the open blockers when the plan check refuses a push | only the owner may settle it | deeper runs (issue 1720) | 5 |
| 94 | P-71 | `/sc:issue` | the flags of a new issue that the person may change | a choice between options | quick mode (issue 1140) | 5 |
| 95 | P-74 | `/sc:iteration-clickup` | which earlier iteration to review when none is known | a choice between options | quick mode (issue 1140) | 5 |
| 96 | P-84 | `/sc:recommend` | the alternative prompts the recommender prints | a choice between options | quick mode (issue 1140) | 5 |
| 97 | P-87 | `/sc:reflect` | authorize or revert each change the specification did not ask for | a choice between options | deeper runs (issue 1720) | 5 |
| 98 | P-92 | `/sc:release-split` | confirm that the input of a release split is a specification | a matter of fact | quick mode (issue 1140) | 5 |
| 99 | P-94 | `/sc:release-split` | confirm or abort when the split variants barely agree | a choice between options | deeper runs (issue 1720) | 5 |
| 100 | P-100 | `/sc:release-testing` | what to do when the merged release does not match the tested commit | only the owner may settle it | deeper runs (issue 1720) | 5 |
| 101 | P-101 | `/sc:spec-panel-stoprule` | start the next review of a specification, in a worker run of the stop-rule panel | a choice between options | quick mode (issue 1140) | 5 |
| 102 | P-102 | `/sc:swarm-wizard` | the other questions of the swarm interview | a choice between options | quick mode (issue 1140) | 5 |
| 103 | P-103 | `/sc:swarm-wizard` | confirm the plan of a swarm run in one sentence | a choice between options | quick mode (issue 1140) | 5 |
| 104 | P-110 | `/sc:troubleshoot` | the ways on that a diagnosis report prints | a choice between options | quick mode (issue 1140) | 5 |
| 105 | P-112 | `/sc:release` | a release branch that holds a commit the tested branch lacks | a choice between options | quick mode (issue 1140) | 5 |
| 106 | P-114 | `/sc:release-prep` | the documentation commit of a release preparation failed | a choice between options | quick mode (issue 1140) | 5 |
| 107 | P-120 | `/sc:release-testing` | a test step file that is missing at the candidate commit | a choice between options | quick mode (issue 1140) | 5 |
| 108 | P-127 | `/sc:release-testing` | a release preparation that is not ready when testing starts | a choice between options | quick mode (issue 1140) | 5 |
| 109 | P-130 | `/sc:swarm-wizard` | check the folder when the swarm tool cannot be reached | a choice between options | quick mode (issue 1140) | 5 |
| 110 | P-63 | `/sc:issue` | the owner's answer to the trial report of an outside scoring model | only the owner may settle it | basic, as advice only | 6 |
| 111 | P-69 | the session tool | the ways on when a session of that name is already running | a choice between options | basic, as advice only | 6 |
| 112 | P-2 | `/sc:agent` | confirm what success means before starting | a matter of fact | quick mode (issue 1140) | 7 |
| 113 | P-8 | `/sc:cli-eval` | pick the test suite from a menu | a choice between options | quick mode (issue 1140) | 7 |
| 114 | P-15 | `/sc:recommend` | the one clarifying question of the recommender | a matter of fact | none is suitable | 7 |
| 115 | P-24 | `/sc:swarm-wizard` | the goal and the target of a swarm review | a matter of fact | none is suitable | 7 |
| 116 | P-28 | `/sc:troubleshoot` | ask for more detail before a deep diagnosis | a matter of fact | none is suitable | 7 |
| 117 | P-31 | `/sc:research` | clarifying questions before a research run | a matter of fact | none is suitable | 7 |
| 118 | P-32 | `/sc:business-panel` | the question-driven mode of the business panel | a matter of fact | none is suitable | 7 |
| 119 | P-35 | the session tool | the typed number before saved sessions are deleted | only the owner may settle it | basic, as advice only | 7 |
| 120 | P-36 | the session tool | the name of a new session | a matter of fact | quick mode (issue 1140) | 7 |
| 121 | P-40 | `/sc:auggie-review` | the sign-off before the repair plan is carried out | only the owner may settle it | basic, as advice only | 7 |
| 122 | P-43 | `/sc:cli-eval` | create a suite or run one | a choice between options | quick mode (issue 1140) | 7 |
| 123 | P-49 | `/sc:coordinator` | a worker's question shown to the person | all three kinds occur | basic | 7 |
| 124 | P-52 | the skill `sc-crash-recovery` | go on with a project that looks untouched | a choice between options | quick mode (issue 1140) | 7 |
| 125 | P-53 | the skill `sc-crash-recovery` | confirm a sweep of more than six projects | a choice between options | quick mode (issue 1140) | 7 |
| 126 | P-55 | the skill `sc-crash-recovery` | the offer of a plain text search when the code search is down | a choice between options | quick mode (issue 1140) | 7 |
| 127 | P-56 | `/sc:decide` | the card that Decide itself shows a person | all three kinds occur | deeper runs (issue 1720) | 7 |
| 128 | P-58 | `/sc:git` | the person repeats the address a submodule is cloned from | only the owner may settle it | basic, as advice only | 7 |
| 129 | P-67 | `/sc:brainstorm` | choose another hand-over when a removed one is asked for | a choice between options | quick mode (issue 1140) | 7 |
| 130 | P-70 | the session tool | how to keep saved sessions longer | a choice between options | quick mode (issue 1140) | 7 |
| 131 | P-73 | `/sc:iteration-clickup` | the permission question before the write to ClickUp | only the owner may settle it | none is suitable | 7 |
| 132 | P-75 | `/sc:pm` | the questions for a vague feature request | a matter of fact | none is suitable | 7 |
| 133 | P-79 | `/sc:post-release` | the base branch of a pull request when it could not be read from origin | a matter of fact | none is suitable | 7 |
| 134 | P-81 | `/sc:recommend` | who owns a custom command that has the same name | a matter of fact | none is suitable | 7 |
| 135 | P-86 | `/sc:recommend` | the person says the plugin is set up before the test runs | a matter of fact | none is suitable | 7 |
| 136 | P-89 | `/sc:reflect` | more detail before a deep reflect run | a matter of fact | none is suitable | 7 |
| 137 | P-93 | `/sc:release-split` | what the first release should hold, for a custom split | a matter of fact | none is suitable | 7 |
| 138 | P-98 | `/sc:release-testing` | drop the candidate or detach an issue that does not belong to a fast test run | only the owner may settle it | none is suitable | 7 |
| 139 | P-105 | `/sc:swarm-wizard` | confirm the pick between options that cannot be combined | a choice between options | quick mode (issue 1140) | 7 |
| 140 | P-121 | `/sc:swarm-wizard` | a display mode of a swarm run that cannot start | a choice between options | none is suitable | 7 |
| 141 | P-122 | `/sc:pr-submit` | the folder given to a pull request run is not a checkout of this repository | a choice between options | none is suitable | 7 |
| 142 | P-134 | `/sc:git` | rename a submodule or run git by hand when its path cannot be quoted | a choice between options | none is suitable | 7 |
| 143 | P-135 | `/sc:git` | push a submodule commit first or fetch, when the commit is not known to be published | a matter of fact | none is suitable | 7 |
| 144 | P-138 | `/sc:git` | the two ways to undo a commit, printed after it | a choice between options | none is suitable | 7 |
| 145 | P-141 | `/sc:closeout` | run the closeout again or close the issue by hand when closing failed | a choice between options | none is suitable | 7 |
| 146 | P-146 | the skill `sc-crash-recovery` | which folder to sweep when `--all` names none | a matter of fact | quick mode (issue 1140) | 7 |
| 147 | P-147 | the skill `sc-crash-recovery` | a time window that is not a valid value | a matter of fact | quick mode (issue 1140) | 7 |

### The five to do first

- P-11 (the one question before a new issue is filed), in `src/superclaude/commands/issue.md`. The run has already judged how the new issue relates to existing ones, and when it only overlaps some of them the question already states a recommendation; for a contradiction of the person's own words or a duplicate it only lists the choices, so a recommended answer there would be new help. A call would have to work from those judgements, because the question may not repeat the words of an existing issue. A wrong recommendation costs little, because the person still answers and an issue or a comment can be changed afterwards.
- P-68 (the decisions an issue summary leaves open), in `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md`. The template asks for one line per open decision, saying what each answer would do, and asks for no recommendation, so one beside each line would be new help. It can be written together with the summary, and it changes nothing by itself.
- P-7 (approve the removal of code that may still be used), in `src/superclaude/commands/cleanup.md`. The command must ask whenever code has any usage path, affects a public interface or leaves the session unsure, and its file asks for no recommendation with the question. Whether code is still used can be checked in the repository, so a call could name the places that use it and recommend keep or remove. A wrong "remove" that is followed deletes code in use, so the answer stays with the person.
- P-33 ("fix these?" after the reviews of a pull request), in `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`. The findings are already verified and diagnosed when the run asks, but the step words only a yes or no question, so a recommended answer would be new help. The question comes up only when a person chooses monitor level 1; the default is level 3, which does not ask it, so this place ranks below the three above. At level 1 the run makes no edit and no push, so nothing later in the run catches a wrong answer, and the yes or no stays with the person.
- P-50 (the showing of the outstanding decisions), in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`. A person sees the open decisions together here, so a recommendation beside each one that has none would help. A worker's question can already get a Decide draft when it is relayed, so a call adds help only for listed decisions that had no run. The watch file also says that a newly relayed question, never this list, starts a run; that rule would have to change first, which is why this place is last of the five.

## Coverage: command files

One row per command file. "Asks itself" lists the entries of the next section that belong to the command; each entry names the file and line where its question is written. "Hands over to" names the skill folder the command file activates; the asking places of the skills are listed in their own section. A command file that hands over to a skill can still have entries of its own. Entries P-114, P-123 and P-125 stand in the section on skills and are listed here as well, because the command file names the same stop.

| Command file | Asks itself | Hands over to |
|---|---|---|
| `src/superclaude/commands/adversarial.md` | P-1 | `src/superclaude/skills/sc-adversarial-protocol` |
| `src/superclaude/commands/agent.md` | P-2, P-3 | nothing |
| `src/superclaude/commands/analyze.md` | never asks the user anything | nothing |
| `src/superclaude/commands/auggie-review.md` | P-4 | `src/superclaude/skills/sc-auggie-review-protocol` |
| `src/superclaude/commands/brainstorm.md` | P-5, P-6 | `src/superclaude/skills/sc-brainstorm-protocol` |
| `src/superclaude/commands/business-panel.md` | P-32 | nothing |
| `src/superclaude/commands/cleanup-audit.md` | never asks the user anything | `src/superclaude/skills/sc-cleanup-audit-protocol` |
| `src/superclaude/commands/cleanup.md` | P-7 | nothing |
| `src/superclaude/commands/cli-eval.md` | P-8, P-9 | `src/superclaude/skills/sc-cli-eval-protocol` |
| `src/superclaude/commands/closeout.md` | never asks the user anything | `src/superclaude/skills/sc-closeout-protocol` |
| `src/superclaude/commands/coordinator.md` | P-10 | `src/superclaude/skills/sc-coordinator-protocol` |
| `src/superclaude/commands/decide.md` | never asks the user anything | `src/superclaude/skills/sc-decide-protocol` |
| `src/superclaude/commands/design.md` | never asks the user anything | nothing |
| `src/superclaude/commands/document.md` | never asks the user anything | nothing |
| `src/superclaude/commands/explain.md` | never asks the user anything | nothing |
| `src/superclaude/commands/git.md` | never asks the user anything | `src/superclaude/skills/sc-git-protocol` |
| `src/superclaude/commands/graph.md` | never asks the user anything | `src/superclaude/skills/sc-graph-protocol` |
| `src/superclaude/commands/handoff.md` | never asks the user anything | `src/superclaude/skills/sc-handoff-protocol` |
| `src/superclaude/commands/help.md` | never asks the user anything | nothing |
| `src/superclaude/commands/impact.md` | never asks the user anything | `src/superclaude/skills/sc-impact-protocol` |
| `src/superclaude/commands/implement.md` | never asks the user anything | `src/superclaude/skills/sc-implement-protocol` |
| `src/superclaude/commands/init-lite.md` | never asks the user anything | `src/superclaude/skills/sc-init-lite-protocol` |
| `src/superclaude/commands/issue.md` | P-11, P-145 | `src/superclaude/skills/sc-issue-protocol` |
| `src/superclaude/commands/iteration-clickup.md` | P-12 | `src/superclaude/skills/sc-iteration-clickup-protocol` |
| `src/superclaude/commands/iteration-plan.md` | P-13, P-14 | `src/superclaude/skills/sc-iteration-plan-protocol` |
| `src/superclaude/commands/pm.md` | never asks the user anything | `src/superclaude/skills/sc-pm-protocol` |
| `src/superclaude/commands/post-release.md` | never asks the user anything | `src/superclaude/skills/sc-post-release-protocol` |
| `src/superclaude/commands/pr-submit.md` | P-33, P-125, P-144 | `src/superclaude/skills/sc-pr-submit-protocol` |
| `src/superclaude/commands/recommend.md` | P-15 | `src/superclaude/skills/sc-recommend` |
| `src/superclaude/commands/reflect.md` | P-16 | `src/superclaude/skills/sc-reflect-protocol` |
| `src/superclaude/commands/release-pipeline.md` | never asks the user anything | `src/superclaude/skills/sc-release-pipeline-protocol` |
| `src/superclaude/commands/release-prep.md` | P-114 | `src/superclaude/skills/sc-release-prep-protocol` |
| `src/superclaude/commands/release-split.md` | P-17 | `src/superclaude/skills/sc-release-split-protocol` |
| `src/superclaude/commands/release-testing.md` | P-18 | `src/superclaude/skills/sc-release-testing-protocol` |
| `src/superclaude/commands/release.md` | never asks the user anything | `src/superclaude/skills/sc-release-protocol` |
| `src/superclaude/commands/research.md` | P-31, P-34, P-142 | nothing |
| `src/superclaude/commands/spec-panel-stoprule.md` | P-22, P-23 | `src/superclaude/skills/sc-spec-panel-stoprule-protocol` |
| `src/superclaude/commands/spec-panel.md` | P-19, P-20, P-21 | nothing |
| `src/superclaude/commands/swarm-wizard.md` | P-24, P-25, P-26 | `src/superclaude/skills/sc-swarm-wizard-protocol` |
| `src/superclaude/commands/sweep.md` | P-123 | `src/superclaude/skills/sc-sweep-protocol` |
| `src/superclaude/commands/task.md` | P-27 | `src/superclaude/skills/sc-task-protocol` |
| `src/superclaude/commands/test.md` | never asks the user anything | nothing |
| `src/superclaude/commands/troubleshoot.md` | P-28, P-29 | `src/superclaude/skills/sc-troubleshoot-protocol` |
| `src/superclaude/commands/validate-tests.md` | never asks the user anything | `src/superclaude/skills/sc-validate-tests-protocol` |
| `src/superclaude/commands/workflow.md` | never asks the user anything | `src/superclaude/skills/sc-workflow-protocol` |
| `src/superclaude/commands/worktrees.md` | P-30 | nothing |

`/sc:explain` has an interactive format (`src/superclaude/commands/explain.md`, line 22), and the worker rules list it among the flags that "exist to involve a person" (`src/superclaude/core/WORKER-CONTRACT.md`, line 14). It has no entry because no line of the command file shows a question or a set of decisions.

## Asking places in command files

Each entry is one stop. Its fields are: the command; the file and the step (the heading the line sits under, and the line number); what is asked; the kind of answer (a matter of fact, a choice between stated options, or something only the owner may settle); what a Decide call would gain; what it would cost; and the Decide setting it needs. Three settings are named. The basic setting is the single-model setting that runs today. The deeper runs are the multi-model settings that issue 1720 is to switch back on. The quick mode is the short, cheap run asked for in issue 1140 (a request for a quick Decide mode, still open); it does not run today either.

Several command files state a stop that the skill they hand over to carries out. Such a stop is entered here once for the command file; where the skill's own file holds the same stop, the skills section names it under the same id.

### P-1: pause at the decision points of a debate

- Command: `/sc:adversarial`, which has several agents debate two or more drafts and merge the best one.
- File and step: `src/superclaude/commands/adversarial.md`, "Options", line 68. The skill holds the same stop at `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`, line 347.
- What is asked: with the flag `--interactive` the run pauses "for user input at decision points", such as which draft becomes the base and whether the merge plan is accepted.
- Kind of answer: a choice between stated options.
- Gain: the debate already scores the options, so a recommendation with reasons could be attached to each pause.
- Cost: one more model run per pause, in a run that already uses many; the person chose the flag in order to decide personally.
- Decide setting: the deeper runs of issue 1720, because the basic setting would only repeat the session's own view.

### P-2: confirm what success means before starting

- Command: `/sc:agent`, the general helper that owns a task from start to finish.
- File and step: `src/superclaude/commands/agent.md`, "Task Protocol", line 29.
- What is asked: the person confirms the success criteria, the blockers and the constraints of the task.
- Kind of answer: a matter of fact that only the person who gave the task knows.
- Gain: little. Decide cannot know what the person wants; it could only guess from the files.
- Cost: a wrong guess would start the work on the wrong target.
- Decide setting: the quick mode of issue 1140, if any.

### P-3: go back to the person when confidence stalls

- Command: `/sc:agent`.
- File and step: `src/superclaude/commands/agent.md`, "Task Protocol", line 42.
- What is asked: the session escalates to the user when its confidence stays below the required level or it needs new context.
- Kind of answer: a matter of fact, or a choice of how to go on.
- Gain: a second opinion could sometimes unblock the session without the person.
- Cost: the stop exists because the session lacks information; with the basic setting the same session would answer itself.
- Decide setting: the deeper runs of issue 1720.

### P-4: offer the follow-up chain after a code review

- Command: `/sc:auggie-review`, a code review of a change.
- File and step: `src/superclaude/commands/auggie-review.md`, "Options", line 54 (also line 68). The skill holds the stop at `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, line 469.
- What is asked: after the report is posted, whether to start the chain of design, plan and implementation that would fix the findings; the step is "always user-gated" (skill line 500).
- Kind of answer: a choice between stated options (yes or no).
- Gain: Decide could weigh the findings and say whether the chain is worth starting.
- Cost: a yes starts a long run that changes code, so a wrong recommendation that is followed is expensive.
- Decide setting: the basic setting is enough for a recommendation; the yes itself stays with the person.

### P-5: pause during a brainstorm

- Command: `/sc:brainstorm`, which turns an idea into a written proposal through questions and a debate.
- File and step: `src/superclaude/commands/brainstorm.md`, "Options", line 60. The skill holds the same stop at `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, line 135; its questions come from `src/superclaude/skills/sc-brainstorm-protocol/refs/socratic-templates.md`, lines 42 to 210.
- What is asked: with `--interactive` the run pauses "for user input at Socratic + adversarial decision points" (the question rounds and the choices of the debate).
- Kind of answer: a choice between stated options, and facts about what the person wants.
- Gain: small. The pauses exist to collect the person's own wishes.
- Cost: a recommendation could steer the person's idea toward the model's.
- Decide setting: the deeper runs of issue 1720.

### P-6: choose what to do when a follow-up skill is missing

- Command: `/sc:brainstorm`.
- File and step: `src/superclaude/commands/brainstorm.md`, "Boundaries", line 178. The skill holds the same stop at `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, line 434.
- What is asked: when a skill needed for the hand-over is missing, the run "STOPs and asks user to choose" how to go on.
- Kind of answer: a choice between stated options.
- Gain: the options are few and technical, so a recommendation is easy to give and to check.
- Cost: one model run for a stop that is rare.
- Decide setting: the quick mode of issue 1140; the basic setting would also do.

### P-7: approve the removal of code that may still be used

- Command: `/sc:cleanup`, which removes dead code and unused files.
- File and step: `src/superclaude/commands/cleanup.md`, "AUTO-FIX VS APPROVAL-REQUIRED", lines 142 to 144 (also line 133).
- What is asked: the person is prompted before code is removed that has any usage path, affects a public interface, or that the session is unsure about. With the flag `--interactive` the command also "asks before complex changes" (`src/superclaude/core/HOW-WE-WORK.md`, line 163).
- Kind of answer: a choice between stated options (remove or keep), resting on facts in the code.
- Gain: high. Whether code is still used can be checked in the repository, so Decide could bring evidence with its recommendation.
- Cost: a wrong recommendation that is followed deletes code that is in use.
- Decide setting: the basic setting is enough for the evidence; the deeper runs of issue 1720 would add a second opinion.

### P-8: pick the test suite from a menu

- Command: `/sc:cli-eval`, which creates or runs a suite of tests of the command-line tools.
- File and step: `src/superclaude/commands/cli-eval.md`, "Usage", line 26 (also lines 38 and 52). The skill holds the same stop at `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, line 135.
- What is asked: when no suite is named, the run shows a menu of the suites and the person picks one.
- Kind of answer: a choice between stated options.
- Gain: none worth the call. The person knows which suite they came to run.
- Cost: one model run to guess an intention.
- Decide setting: the quick mode of issue 1140, if any.

### P-9: confirm the exact test run and its safety settings

- Command: `/sc:cli-eval`.
- File and step: `src/superclaude/commands/cli-eval.md`, "Usage", line 27 (also line 53). The skill holds the same stop at `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, line 143.
- What is asked: the run confirms the "exact invocation and safety flags with you" before the live run starts. The same step is to "offer the empty-HOME workaround from the digest" when a check of the settings before the run would fail (skill file, line 148).
- Kind of answer: a choice between stated options (go, or change a setting).
- Gain: Decide could check the settings against the documented defaults and flag an unsafe one.
- Cost: the confirmation exists so that a person sees the settings; a recommendation must not replace that look.
- Decide setting: the basic setting.

### P-10: the typed go before a merge

- Command: `/sc:coordinator`, which sets a session up as the coordinator of worker sessions.
- File and step: `src/superclaude/commands/coordinator.md`, "Boundaries", line 43. The skill holds the same stop at `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md`, line 8.
- What is asked: the coordinator shows the output of the merge check and waits "for the person's typed go". The same line makes one exception: the owner's own pull requests "under standing order O5" (a standing permission the owner gave the coordinator to merge them), where no go is waited for.
- Kind of answer: something only the owner may settle.
- Gain: a summary of the merge check with a recommendation could shorten the owner's reading.
- Cost: a merge is an outward action; the rule file named under "Decide today" keeps it with the person, so a Decide answer can never stand in for the go.
- Decide setting: the basic setting, as advice only.

### P-11: the one question before a new issue is filed

- Command: `/sc:issue`, which claims an existing GitHub issue or creates a new one.
- File and step: `src/superclaude/commands/issue.md`, "/sc:issue: GitHub Issue Claim and Create", line 19. The skill holds the same stop at `src/superclaude/skills/sc-issue-protocol/refs/create.md`, line 129.
- What is asked: with `--create` the run "stops for exactly one question" when the draft contradicts the person's own description, when an existing issue duplicates the new one, or when one overlaps it.
- Kind of answer: a choice between stated options (file it, change it, or drop it).
- Gain: high. Duplicates and overlaps are facts that can be checked against the existing issues, so a recommendation can carry its evidence.
- Cost: one model run on a path that already made several lookups.
- Decide setting: the basic setting.

### P-12: the approver's exact line before ClickUp items are created

- Command: `/sc:iteration-clickup`, which builds the items of a planned iteration in ClickUp (the team's task board).
- File and step: `src/superclaude/commands/iteration-clickup.md`, "Usage", line 30 (also lines 15 and 50). The skill holds the same stop at `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md`, line 53.
- What is asked: the run ends at a preview of every item to create, close or comment on, "which waits for the approver", and goes on only when the approver sends an exact line.
- Kind of answer: something only the owner (here the approver) may settle.
- Gain: a check of the preview against the approved plan could point out mismatches.
- Cost: the write to the board is an outward action; a recommendation cannot stand in for the approver's line.
- Decide setting: the basic setting, as advice only.

### P-13: the approval brief of an iteration plan

- Command: `/sc:iteration-plan`, which plans one iteration of a team.
- File and step: `src/superclaude/commands/iteration-plan.md`, "/sc:iteration-plan: Plan the Next Iteration", line 14 (also line 58). The skill holds the same stop at `src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md`, line 8.
- What is asked: the run "ends with an approval brief for the person", which shows the plan for approval, and then waits for the approver's exact approval line (`src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md`, line 8).
- Kind of answer: something only the owner may settle.
- Gain: the plan is already checked by a fresh reviewer, so a further recommendation adds little.
- Cost: one more model run on a long pipeline.
- Decide setting: the deeper runs of issue 1720, if any.

### P-14: a blocking finding still open after the second review of an iteration plan

- Command: `/sc:iteration-plan`.
- File and step: `src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md`, "Wave 9: The plan review", line 11. The command file gives only the general form of a wait, one line that starts `DECISION NEEDED:` (`src/superclaude/commands/iteration-plan.md`, lines 50 and 57).
- What is asked: when the one repeat review still leaves a blocking finding, the run refuses to go on and says "only the approver decides". The printed line gives the two ways on: change the plan, which starts a new review, or leave it unapproved (`src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py`, lines 25 to 27).
- Kind of answer: something only the owner (here the approver) may settle.
- Gain: the finding comes with a quote and evidence, so Decide could weigh whether it justifies changing the plan.
- Cost: one model run at a stop that comes only after two reviews, for an answer that stays the approver's.
- Decide setting: the basic setting, as advice only.

### P-15: the one clarifying question of the recommender

- Command: `/sc:recommend`, which says which command or skill fits a goal.
- File and step: `src/superclaude/commands/recommend.md`, "Behavioral Summary", line 48. The skill holds the same stop at `src/superclaude/skills/sc-recommend/SKILL.md`, line 61.
- What is asked: "If the objective stays ambiguous, it asks one question and stops."
- Kind of answer: a matter of fact that only the person knows (what they want).
- Gain: none. The question exists because the session cannot tell what the person means.
- Cost: a guess would produce a prompt for the wrong goal.
- Decide setting: none is suitable; the quick mode of issue 1140 at most.

### P-16: offer the repair plan after an audit

- Command: `/sc:reflect`, which checks a plan before work or audits finished work.
- File and step: `src/superclaude/commands/reflect.md`, "CRITICAL BOUNDARIES", line 302. The skill holds the same stop at `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md`, line 136.
- What is asked: with the flag `--remediate`, after the report the run offers to have a repair plan written, as a yes or no question.
- Kind of answer: a choice between stated options (yes or no).
- Gain: the report already grades the findings, so Decide could say whether they justify a repair plan.
- Cost: the person asked for the offer by typing the flag, so a recommendation mostly repeats their intention.
- Decide setting: the basic setting.

### P-17: confirm between the phases of a release split

- Command: `/sc:release-split`, which studies whether a release should be cut in two.
- File and step: `src/superclaude/commands/release-split.md`, "Options", line 55. The skill holds the same stop at `src/superclaude/skills/sc-release-split-protocol/SKILL.md`, line 185.
- What is asked: with `--interactive` the run pauses "for user confirmation between phases".
- Kind of answer: a choice between stated options (continue or stop).
- Gain: small. Each phase ends with its own result, and continuing is the usual answer.
- Cost: one model run per phase.
- Decide setting: the quick mode of issue 1140.

### P-18: the owner's ruling after two failed fix rounds of a release test

- Command: `/sc:release-testing`, which tests a release candidate.
- File and step: `src/superclaude/commands/release-testing.md`, "Outputs", line 58 (also line 70). The skill holds the same stop at `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, line 95.
- What is asked: "The one time the session waits on the owner": the escalation after two failed fix rounds, or a waiver that needs the owner's own words.
- Kind of answer: something only the owner may settle.
- Gain: a weighing of the open failures could help the owner decide faster.
- Cost: a waiver needs the owner's own words, so a Decide answer can never be used as the answer.
- Decide setting: the deeper runs of issue 1720, as advice only.

### P-19: which release a technical design covers

- Command: `/sc:spec-panel`, a review of a specification by a panel of expert roles.
- File and step: `src/superclaude/commands/spec-panel.md`, "Behavioral Flow", line 36.
- What is asked: when the document is a technical design and names no target release, the run asks "the user to specify the target release before proceeding".
- Kind of answer: a matter of fact.
- Gain: Decide could look the release up in the repository's release folders.
- Cost: if the release is not written anywhere, the answer would be a guess.
- Decide setting: the basic setting.

### P-20: whether to open an issue for the smaller findings

- Command: `/sc:spec-panel`.
- File and step: `src/superclaude/commands/spec-panel.md`, "Review Loop", line 260.
- What is asked: the session "asks the user once per loop whether to open an issue" for the findings that do not block, and creates none without the answer.
- Kind of answer: a choice between stated options (yes or no).
- Gain: Decide could sort the findings worth an issue from the rest.
- Cost: creating an issue is an outward action that stays with the person.
- Decide setting: the basic setting.

### P-21: the open blocking findings after the last allowed review

- Command: `/sc:spec-panel`.
- File and step: `src/superclaude/commands/spec-panel.md`, "Review Loop", line 261.
- What is asked: after at most 3 fix cycles the run must "escalate to the user with the open blocking findings", for the person to rule on.
- Kind of answer: a choice between options the person has to form from the findings.
- Gain: high. This is a set of open decisions with evidence attached, the case Decide was built for.
- Cost: three fix cycles have already failed, so a single-model answer is unlikely to be better than the reviews before it.
- Decide setting: the deeper runs of issue 1720.

### P-22: which release a technical design covers (stop-rule variant)

- Command: `/sc:spec-panel-stoprule`, the variant of the panel review in which a separate grader agent decides which findings block and a script computes the verdict.
- File and step: `src/superclaude/commands/spec-panel-stoprule.md`, "Behavioral Flow", line 45.
- What is asked: the same question as P-19, in the same words.
- Kind of answer: a matter of fact.
- Gain: as for P-19.
- Cost: as for P-19.
- Decide setting: the basic setting.

### P-23: the open blocking findings after the last allowed review (stop-rule variant)

- Command: `/sc:spec-panel-stoprule`.
- File and step: `src/superclaude/commands/spec-panel-stoprule.md`, "Review Loop", line 270. The skill holds the same stop at `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, line 55.
- What is asked: the same escalation as P-21: after at most 3 fix cycles, "escalate to the user with the open blocking findings". The plan check of a worker run of `/sc:implement` points to the same section of the review report with the hint "the owner decides, run no fifth review" (`src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py`, line 399).
- Kind of answer: a choice between options the person has to form from the findings.
- Gain: as for P-21.
- Cost: as for P-21.
- Decide setting: the deeper runs of issue 1720.

### P-24: the goal and the target of a swarm review

- Command: `/sc:swarm-wizard`, a guided setup of a review by many small agents.
- File and step: `src/superclaude/commands/swarm-wizard.md`, "Required Input", lines 28 and 29 (also line 31, for a missing target). The skill holds the same stop at `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, lines 47 to 50.
- What is asked: what to review and why, and which file or path, when the person did not pass them: "otherwise the wizard asks".
- Kind of answer: a matter of fact that only the person knows.
- Gain: none. These are the person's inputs.
- Cost: a guess would review the wrong thing.
- Decide setting: none is suitable; the quick mode of issue 1140 at most.

### P-25: stop and ask when the review choice is unclear

- Command: `/sc:swarm-wizard`.
- File and step: `src/superclaude/commands/swarm-wizard.md`, "Required Input", line 31. The skill holds the same stop at `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, line 59.
- What is asked: the wizard must stop "and ask (do not guess)" when the goal fits two kinds of review, the target that was given is too small, or a real run was asked for without its connection settings. The same line also names a missing target; that question belongs to P-24.
- Kind of answer: a choice between stated options, or a missing fact.
- Gain: for the choice between two kinds of review, a recommendation with a reason would help a newcomer.
- Cost: the file says "do not guess"; a Decide answer taken as the answer would be the guess it forbids.
- Decide setting: the basic setting, as advice shown with the question.

### P-26: ask before launching the swarm

- Command: `/sc:swarm-wizard`.
- File and step: `src/superclaude/commands/swarm-wizard.md`, "Boundaries", line 84. The skill holds the same stop at `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, line 143.
- What is asked: the wizard will "ask before launching" the run it has prepared.
- Kind of answer: a choice between stated options (launch or not).
- Gain: small. The dry run before it already shows whether the setup works.
- Cost: a real run spends model calls, so the go should stay a person's.
- Decide setting: the quick mode of issue 1140.

### P-27: choose the checking level when the classifier is unsure

- Command: `/sc:task`, which runs a task at one of several levels of checking.
- File and step: `src/superclaude/commands/task.md`, "Classification (MANDATORY FIRST OUTPUT)", line 95. The skill holds the same stop at `src/superclaude/skills/sc-task-protocol/SKILL.md`, line 78.
- What is asked: "If confidence <0.70, prompt user" to set the level with `--compliance [tier]`.
- Kind of answer: a choice between stated options (the levels).
- Gain: high. The levels and their rules are written down, the stop comes before any work, and a second reading of the task text is what is missing.
- Cost: with the basic setting the same session that was unsure answers itself, so the gain needs a second model.
- Decide setting: the quick mode of issue 1140, or the deeper runs of issue 1720.

### P-28: ask for more detail before a deep diagnosis

- Command: `/sc:troubleshoot`, which finds the cause of a fault.
- File and step: `src/superclaude/commands/troubleshoot.md`, "Required Input", line 33. The skill holds the same stop at `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, line 59.
- What is asked: when a deep run is asked for with a description under 10 words and no scope, the run stops and asks "the user to add detail first".
- Kind of answer: a matter of fact that only the person knows.
- Gain: none. The detail is in the person's head.
- Cost: a guess would send a costly deep run after the wrong fault.
- Decide setting: none is suitable; the quick mode of issue 1140 at most.

### P-29: offer the repair chain after a diagnosis

- Command: `/sc:troubleshoot`.
- File and step: `src/superclaude/commands/troubleshoot.md`, "CRITICAL BOUNDARIES", line 214 (also lines 54, 71, 79, 192 and 209). The skill of `/sc:issue` names this step, with its offer, in the default chains it suggests for a bug (`src/superclaude/skills/sc-issue-protocol/refs/chains.md`, lines 14 to 16; line 7 says the final pick is made elsewhere). The skill holds the same stop at `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, line 588.
- What is asked: with the flag `--fix`, after the report the run offers to have a repair plan written; line 209 says in capitals that fixes need the flag and the user's explicit confirmation.
- Kind of answer: a choice between stated options (yes or no).
- Gain: the report states its confidence in the cause, so Decide could say whether it is strong enough to plan a repair.
- Cost: the person asked for the offer by typing the flag, and the file requires the person's explicit confirmation.
- Decide setting: the basic setting, as advice only.

### P-30: the person's yes before a worktree is archived or removed

- Command: `/sc:worktrees`, which cleans up finished working copies of the repository.
- File and step: `src/superclaude/commands/worktrees.md`, "Triggers", line 23 (also lines 19, 42 and 79).
- What is asked: the coordinator may archive or remove a working copy "only after the person's yes in chat for that exact worktree".
- Kind of answer: something only the owner may settle.
- Gain: a check that the working copy is merged and holds nothing unsaved could be shown with the question.
- Cost: removal cannot be undone, so a recommendation must never count as the yes.
- Decide setting: the basic setting, as advice only.

### P-31: clarifying questions before a research run

- Command: `/sc:research`, a web research run.
- File and step: `src/superclaude/core/RESEARCH_CONFIG.md`, "Default Settings", line 19. The command lists the flag `--strategy` at `src/superclaude/commands/research.md`, line 25.
- What is asked: with the intent strategy the run puts up to 3 clarifying questions to the person before it starts (`clarification: true, max_questions: 3, execution: after_clarification`).
- Kind of answer: a matter of fact that only the person knows (what they want to learn).
- Gain: none worth the call. The questions exist to collect the person's intent.
- Cost: a guessed intent sends a long research run after the wrong question.
- Decide setting: none is suitable; the quick mode of issue 1140 at most.

### P-32: the question-driven mode of the business panel

- Command: `/sc:business-panel`, a discussion of a business document by a panel of expert roles.
- File and step (the file was removed by issue 1784): `src/superclaude/modes/MODE_Business_Panel.md`, "Phase 3: SOCRATIC INQUIRY (Question-Driven Exploration)", line 99 (also lines 106 to 110 and 309). The command lists the mode at `src/superclaude/commands/business-panel.md`, line 67.
- What is asked: in this mode the panel must "Present questions for user reflection and response" (line 99). The example output shows such a question, "Before concluding innovation, what job is it hired to do?" (line 107), and the output template holds the line "[Await user responses]" (line 309).
- Kind of answer: a matter of fact that only the person knows (their own thinking about the business).
- Gain: none. The mode exists to make the person think; an answer from a model defeats it.
- Cost: a model answering teaching questions for the person.
- Decide setting: none is suitable.

### P-33: "fix these?" after the reviews of a pull request

- Command: `/sc:pr-submit`, which opens a pull request and handles the automatic reviewers' findings.
- File and step: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, "Wave / Phase Structure (refs are LAZY-loaded per wave, never pre-loaded)", the Wave 4 bullet, line 360. The command file names the same question at `src/superclaude/commands/pr-submit.md`, line 58, where it says what replaces the question on a pull request whose commits must not change (the option `--frozen-head`).
- What is asked: at `--monitor 1`, once the findings are verified, the run must `PROPOSE "fix these? y/n" and apply NO edits`.
- Kind of answer: a choice between stated options (yes or no).
- Gain: high. The findings are already verified, so a recommendation can carry that evidence.
- Cost: one model run per such stop. The levels above 1 apply fixes without this question, so the gain is limited to runs a person chose to keep in hand.
- Decide setting: the basic setting.

### P-34: confirm the plan of a research run

- Command: `/sc:research`.
- File and step: `src/superclaude/core/RESEARCH_CONFIG.md`, "Default Settings", line 20. The command lists the flag `--strategy` at `src/superclaude/commands/research.md`, line 25.
- What is asked: with the unified strategy the run shows its plan and starts only after a confirmation (`plan_presentation: true, execution: after_confirmation`). The settings name unified as the default (line 7: `planning_strategy: unified`); the command file says the strategy is selected by complexity (`src/superclaude/commands/research.md`, line 40). The same line of the settings makes clarifying questions optional under this strategy (`clarification: optional`); those questions are entry P-31.
- Kind of answer: a choice between stated options (go or change).
- Gain: small. A check that the plan covers the question could help.
- Cost: one model run before each confirmation, on a plan the person reads anyway.
- Decide setting: the quick mode of issue 1140.

## Coverage: skill folders

One row per skill folder. The second column lists every entry with a stop written in a file of the folder, whether the entry stands in the command section above or in the skills section below.

| Skill folder | Entries |
|---|---|
| `src/superclaude/skills/ccsession-tag` | P-35, P-36, P-69, P-70 |
| `src/superclaude/skills/confidence-check` | P-37, P-38 |
| `src/superclaude/skills/sc-adversarial-protocol` | P-1 |
| `src/superclaude/skills/sc-auggie-review-protocol` | P-4, P-39, P-40, P-41, P-139 |
| `src/superclaude/skills/sc-bare-review` | never asks the user anything |
| `src/superclaude/skills/sc-brainstorm-protocol` | P-5, P-6, P-66, P-67 |
| `src/superclaude/skills/sc-cleanup-audit-protocol` | P-42 |
| `src/superclaude/skills/sc-cli-eval-protocol` | P-8, P-9, P-43, P-44 |
| `src/superclaude/skills/sc-closeout-protocol` | P-45, P-140, P-141 |
| `src/superclaude/skills/sc-coordinator-protocol` | P-10, P-46, P-47, P-48, P-49, P-50. The watch step in `refs/watch.md` already calls Decide (see "Decide today"); that call is not a new entry. |
| `src/superclaude/skills/sc-crash-recovery` | P-51, P-52, P-53, P-54, P-55, P-61, P-65, P-146, P-147 |
| `src/superclaude/skills/sc-decide-protocol` | P-56 |
| `src/superclaude/skills/sc-git-protocol` | P-57, P-58, P-59, P-64, P-132, P-133, P-134, P-135, P-136, P-137, P-138 |
| `src/superclaude/skills/sc-graph-protocol` | never asks the user anything |
| `src/superclaude/skills/sc-handoff-protocol` | never asks the user anything |
| `src/superclaude/skills/sc-impact-protocol` | never asks the user anything |
| `src/superclaude/skills/sc-implement-protocol` | P-23, P-59, P-60, P-61 |
| `src/superclaude/skills/sc-init-lite-protocol` | P-143 |
| `src/superclaude/skills/sc-issue-protocol` | P-11, P-29, P-46, P-60, P-62, P-63, P-68, P-71, P-72, P-145 |
| `src/superclaude/skills/sc-iteration-clickup-protocol` | P-12, P-73, P-74 |
| `src/superclaude/skills/sc-iteration-plan-protocol` | P-13, P-14 |
| `src/superclaude/skills/sc-pm-protocol` | P-75 |
| `src/superclaude/skills/sc-post-release-protocol` | P-76, P-77, P-78, P-79, P-131 |
| `src/superclaude/skills/sc-pr-submit-protocol` | P-33, P-62, P-80, P-118, P-119, P-122, P-125, P-126, P-129 |
| `src/superclaude/skills/sc-recommend` | P-15, P-81, P-82, P-83, P-84, P-85, P-86 |
| `src/superclaude/skills/sc-reflect-protocol` | P-16, P-87, P-88, P-89, P-90, P-91 |
| `src/superclaude/skills/sc-release-pipeline-protocol` | P-18 |
| `src/superclaude/skills/sc-release-prep-protocol` | P-114, P-115, P-116, P-117 |
| `src/superclaude/skills/sc-release-protocol` | P-112, P-113 |
| `src/superclaude/skills/sc-release-split-protocol` | P-17, P-92, P-93, P-94, P-95 |
| `src/superclaude/skills/sc-release-testing-protocol` | P-18, P-96, P-97, P-98, P-99, P-100, P-120, P-127 |
| `src/superclaude/skills/sc-spec-panel-stoprule-protocol` | P-23, P-101 |
| `src/superclaude/skills/sc-swarm-wizard-protocol` | P-24, P-25, P-26, P-102, P-103, P-104, P-105, P-106, P-121, P-130 |
| `src/superclaude/skills/sc-sweep-protocol` | P-123 |
| `src/superclaude/skills/sc-task-protocol` | P-27, P-107 |
| `src/superclaude/skills/sc-troubleshoot-protocol` | P-28, P-29, P-108, P-109, P-110, P-128 |
| `src/superclaude/skills/sc-validate-tests-protocol` | P-124 |
| `src/superclaude/skills/sc-workflow-protocol` | P-62, P-111 |

In the three release skills (`sc-release-pipeline-protocol`, `sc-release-prep-protocol` and `sc-release-protocol`) a step that only reports that a pull request waits for an approval or for a person's merge is not counted as an asking place. The release pipeline runs release prep, release testing and release in its own session (`src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md`, line 19), so a stop of those skills can also come up in a pipeline run; its row lists only the stop that its own text names.

## Asking places in skills

Each entry is one stop and has the same fields as the entries of the command section. A stop that was already entered for a command file gets no second entry: its command entry names the skill's file as well, and the table below says where the skill holds it. Where a step has a separate form for runs with nobody present, the entry describes the run with a person. Where a source sets several conditions or exceptions, the entry points to their lines and does not repeat them.

| Entry | Where the skill holds the same stop |
|---|---|
| P-1 | `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`, the section on the interactive mode (its heading starts "Interactive Mode"), line 347 |
| P-4 | `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, "Wave 4: Post & Handoff", line 469 |
| P-5 | `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, the section on the first wave (the question rounds), line 135 |
| P-6 | `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, "6. Will Do / Will Not Do", line 434 |
| P-8 | `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, the section on the menu of suites (its heading starts "W2"), line 135 |
| P-9 | `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, the section on confirming the run (its heading starts "W3"), line 143 |
| P-10 | `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md`, "Wave 7: Merge gate", line 8 |
| P-11 | `src/superclaude/skills/sc-issue-protocol/refs/create.md`, the section on the contradiction question (its heading starts "Contradiction prompt rule"), line 129 |
| P-29 | `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, lines 14 to 16, which name the `/sc:troubleshoot` step, with its offer, in the default chains suggested for a bug |
| P-12 | `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md`, "The wait at S4", line 53. The preview that the approver reads is built by `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/preview.py` from `src/superclaude/skills/sc-iteration-clickup-protocol/templates/preview.md`, and `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py` prints the approval lines (line 747) |
| P-13 | `src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md`, "Wave 10: Live check and approval", line 8. The printed line is in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`, line 1707; the brief is built by `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py` from `src/superclaude/skills/sc-iteration-plan-protocol/templates/build/approval-brief.md`, and the plan record it rests on by `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py` |
| P-14 | `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md`, line 82, and `src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json`, line 105, besides the files the entry names; `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py` words the same wait in lines 34 and 84 |
| P-15 | `src/superclaude/skills/sc-recommend/SKILL.md`, the section on reading the routing guide (its heading starts "Step 0"), line 61, and line 162; `src/superclaude/skills/sc-recommend/refs/surface-enumeration.md`, "Cardinality and clarification", line 99 |
| P-16 | `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md`, "Opt-in prompt", line 136 (the prompt text runs from line 117); `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, line 391 |
| P-17 | `src/superclaude/skills/sc-release-split-protocol/SKILL.md`, "Part 1: Discovery & Proposal", line 185, and "Part 2: Adversarial Variant Generation & Validation", line 260 |
| P-18 | `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Waves", line 89 (its second question, see entry P-96), and "Reactions to a script line", lines 95 and 110, and line 145; `src/superclaude/skills/sc-release-testing-protocol/refs/run.md`, "The fix loop and its cap", line 47; `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, lines 434 and 590; `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md`, "Result", line 79 (also line 60): the release pipeline runs release testing itself and shows this question again |
| P-23 | `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, "Failure table", line 55 (also line 29); the printed text is in `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, line 1483 |
| P-24 | `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, the list of required inputs, lines 47 to 50; `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md`, lines 12 and 29 |
| P-25 | `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, lines 59, 95, 192 and 193; `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md`, lines 24 and 40; `src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md`, line 99 |
| P-26 | `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, the section on the real run (its heading starts "Wave 4"), line 143 (also line 203) |
| P-27 | `src/superclaude/skills/sc-task-protocol/SKILL.md`, "2. Confidence Display (Human-Readable)", line 78 (also line 401) |
| P-28 | `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, "Required Input (STOP if missing)", line 59 (also line 667) |
| P-29 | `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, the section on the repair chain (its heading starts "Wave 6"), line 588; `src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md`, "The user offer", lines 25 and 48; `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md`, line 177 |
| P-33 | `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md`, lines 45 and 78, besides the skill file the entry names |

### P-35: the typed number before saved sessions are deleted

- Command: none. The stop belongs to the session tool, a script in the folder `src/superclaude/skills/ccsession-tag`.
- File and step: `src/superclaude/skills/ccsession-tag/session_keep.py`, function `confirm_delete`, line 1111. The tool's guide describes the same wait (`src/superclaude/skills/ccsession-tag/README.md`, lines 337 to 340).
- What is asked: when the clean-up is run with `--apply` (line 1221) and there is something to delete (line 1089), it prints what will go and asks: "Type %d to delete them, anything else cancels: " (line 1111; the number is the count of things to delete). With the flag `--yes` it deletes without asking (lines 1075 and 1089). When standard input is not a terminal and that flag is absent, it deletes nothing (lines 1091 to 1096).
- Kind of answer: something only the owner may settle.
- Gain: none. The prompt is a guard against deleting by accident.
- Cost: a Decide answer here would remove the guard.
- Decide setting: the basic setting, and only as advice shown beside the prompt.

### P-36: the name of a new session

- Command: none. The stop belongs to the session tool of entry P-35.
- File and step: `src/superclaude/skills/ccsession-tag/ccsession`, the session-name question, line 2299. The guide states when it is asked (`src/superclaude/skills/ccsession-tag/README.md`, "The one question rule", line 433).
- What is asked: the script asks "Session name" with a hint and reads one typed line (line 2299). The guide says when it is asked (lines 433 to 435) and lists what each kind of launch does in a table (lines 461 to 473); those conditions are not repeated here. What an empty answer does depends on the caller (guide lines 445 and 651).
- Kind of answer: a matter of fact (what the person wants to call the session, or which one to resume).
- Gain: none. Only the person knows what they are about to work on.
- Cost: a model run before a session starts, with nothing to judge.
- Decide setting: the quick mode of issue 1140, if any.

### P-37: alternatives and questions at middling confidence

- Command: none. The stop belongs to the skill `confidence-check`.
- File and step: `src/superclaude/skills/confidence-check/SKILL.md`, "Confidence Score Calculation", line 120.
- What is asked: for a total score of at least 0.70 that is below 0.90 the score table says: "Present alternatives, ask questions" (line 120; line 119 covers 0.90 and above).
- Kind of answer: a choice between stated options.
- Gain: a recommendation with reasons could be added to the alternatives.
- Cost: one model run per check.
- Decide setting: the deeper runs of issue 1720.

### P-38: more context at low confidence

- Command: none. The stop belongs to the skill `confidence-check` of entry P-37.
- File and step: `src/superclaude/skills/confidence-check/SKILL.md`, "Confidence Score Calculation", line 121.
- What is asked: for a total score below 0.70 the score table says: "STOP - Request more context" (line 121).
- Kind of answer: a matter of fact (the missing context).
- Gain: small. Decide could look for the missing context in the files before the person is asked.
- Cost: one model run that may not find the missing context.
- Decide setting: the basic setting.

### P-39: go on or rework the plan after its review, in the repair chain of a code review

- Command: `/sc:auggie-review`. The chain is the one that entry P-4 offers.
- File and step: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, "Wave 4: Post & Handoff", line 475. The reference file words the question (`src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md`, lines 98 and 99).
- What is asked: when the review of the repair plan flags issues, the run is to "ask the user whether to refactor or accept-as-is" (line 475). The reference file words a question for each of the two results of that review (lines 98 and 99).
- Kind of answer: a choice between stated options.
- Gain: Decide could say which of the review's findings justify a rework.
- Cost: one model run.
- Decide setting: the basic setting.

### P-40: the sign-off before the repair plan is carried out

- Command: `/sc:auggie-review`.
- File and step: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, "Wave 4: Post & Handoff", line 476. The reference file has the text the person is shown (`src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md`, lines 109 to 112).
- What is asked: the run is to "Wait for explicit user sign-off"; "the user runs" the plan, and "the skill does NOT auto-execute" (line 476).
- Kind of answer: something only the owner may settle.
- Gain: none. The step exists so that a person starts the change.
- Cost: a Decide answer cannot stand in for the sign-off.
- Decide setting: the basic setting, as advice only.

### P-41: how to go on when the check after the repair fails

- Command: `/sc:auggie-review`.
- File and step: `src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md`, the section on the check after the plan was carried out (its heading starts "Phase E"), line 135.
- What is asked: when that check fails, the run is to "ask the user how to proceed (re-run Phase D? Open a new review? Bail?)" (line 135). Phase D is the carrying out of the plan (its heading is on line 102).
- Kind of answer: a choice between stated options.
- Gain: Decide could match the reported issues to one of the three ways on.
- Cost: one model run.
- Decide setting: the basic setting.

### P-42: the files of an audit that need a person's decision

- Command: `/sc:cleanup-audit`.
- File and step: `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md`, "Requires Decision (needs human judgment)", line 28.
- What is asked: the section of the report template lists two kinds of item for a person to decide: files to merge, each with the overlap and a recommended file to keep (line 30), and files to review, each with the reason it is uncertain (line 31).
- Kind of answer: a choice between stated options (item by item).
- Gain: Decide could give a first recommendation for each item.
- Cost: one Decide run per item, or one run over the whole list; a wrong answer that is followed could change the wrong file.
- Decide setting: the basic setting.

### P-43: create a suite or run one

- Command: `/sc:cli-eval`.
- File and step: `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, "Required (STOP if missing)", line 39.
- What is asked: the first argument selects `create` or `run`, and the run is to "STOP and ask if neither is present" (line 39). Line 40 says what happens under `--unattended`.
- Kind of answer: a choice between stated options.
- Gain: none. The person knows which of the two they meant.
- Cost: one model run to guess an intention.
- Decide setting: the quick mode of issue 1140, if any.

### P-44: go on when a source document of the test tools is missing or was moved

- Command: `/sc:cli-eval`.
- File and step: `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, the section on the first step (its heading starts "Wave 0"), line 56.
- What is asked: when the loader reports a missing or moved source, the run is to "surface it and confirm with the user before proceeding" (lines 56 and 57).
- Kind of answer: a choice between stated options (yes or no to going on).
- Gain: Decide could check whether the document moved to a new path.
- Cost: one model run.
- Decide setting: the basic setting.

### P-45: the one question when it cannot be told whether an issue is done

- Command: `/sc:closeout`.
- File and step: `src/superclaude/skills/sc-closeout-protocol/refs/done-check.md`, "The three words", line 28.
- What is asked: the verdict `unclear_escalate` is for use "only after all of the investigation above, when you still cannot tell", and it fills "the one question for a person" (line 28).
- Kind of answer: a matter of fact (whether a criterion was delivered).
- Gain: Decide could check the criterion against the merged files again. Where the criterion cannot be checked from files, it would add nothing.
- Cost: one model run per unclear issue.
- Decide setting: the deeper runs of issue 1720.

### P-46: approve a worker's plan

- Command: `/sc:issue` (the prompt it writes for a worker) and `/sc:coordinator`.
- File and step: `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, the paragraph that starts "For stages other than", line 39. The coordinator's side is `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md`, "Wave 3: Plan approval", line 8.
- What is asked: at the level `worktree` (line 37), "For stages other than `plan` and `implement`, and for a claim with no stage block below, when the plan exists", the worker prints the path of its plan, ends its message with "DECISION NEEDED: approve the plan at <path>?" and waits (line 39). When the coordinator sends the worker on by itself and when the person is asked is in line 8 of the coordinator's file, which calls itself a placeholder (line 3).
- Kind of answer: something only the owner may settle.
- Gain: a summary of the plan and of its review could shorten the person's reading.
- Cost: a Decide answer cannot be the approval: line 34 of the watch file (entry P-49) keeps a plan approval with the person.
- Decide setting: the basic setting, as advice only.

### P-47: the go that names a close

- Command: `/sc:coordinator`.
- File and step: `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md`, "Wave 8: Closeout and hand-back", line 8.
- What is asked: the wave ends when "closeout ran only under a go that names the close (or, on the owner's own pull requests, under standing order O5)" (line 8). The file calls itself a placeholder (line 3).
- Kind of answer: something only the owner may settle.
- Gain: small. Decide could say whether the merged work covers the issue before the person gives the go.
- Cost: a Decide answer cannot be the go that the line asks for, so the call is advice only.
- Decide setting: the basic setting, as advice only.

### P-48: a new approval before handed-back work restarts

- Command: `/sc:coordinator`.
- File and step: `src/superclaude/skills/sc-coordinator-protocol/templates/handoff.md`, "Approval needed before the work restarts", line 17. The wave that uses the template is `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md`, line 5.
- What is asked: the hand-back template has a section headed "Approval needed before the work restarts" (line 17). The closeout wave hands "work that is not done back for a new approval" (`refs/closeout.md`, line 5); that file calls itself a placeholder (line 3).
- Kind of answer: something only the owner may settle.
- Gain: Decide could propose what the restart should cover, from the template's section "What remains" (line 13).
- Cost: one model run per hand-back; a Decide answer cannot be the approval.
- Decide setting: the basic setting, as advice only.

### P-49: a worker's question shown to the person

- Command: `/sc:coordinator`.
- File and step: `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, "Wave 5: Watch the worker", line 11.
- What is asked: a question that a worker relays is shown to the person first, "word for word" (line 11). What happens next is set by the class table (lines 14 to 20) and the rules under it (from line 22 on), which are not repeated here. Line 34 names what stays with the person.
- Kind of answer: all three kinds occur; the class of the question is its ledger category (line 12).
- Gain: already taken where the rules allow it.
- Cost: none beyond today's call.
- Decide setting: the basic setting (line 23 names the one configuration that runs).

### P-50: the showing of the outstanding decisions

- Command: `/sc:coordinator`.
- File and step: `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, "Wave 5: Watch the worker", line 38.
- What is asked: whenever the coordinator shows the outstanding decisions, it prints the output of `superclaude asks decide sent` right after them (line 38). That output "lists routed answers that have no recorded send under their own heading" (line 38).
- Kind of answer: all three kinds may occur, one per listed decision.
- Gain: high. A recommendation beside each open decision could let the person answer faster.
- Cost: one run per listed decision that has had none. Line 10 makes a newly relayed question the trigger of a run, "never the outstanding list", so a call here needs that rule changed.
- Decide setting: the basic setting.

### P-51: a project path that does not exist

- Command: none. The stop belongs to the skill `sc-crash-recovery`, which calls itself diagnostic (line 105).
- File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Input validation (STOP conditions)", line 37.
- What is asked: when a project path was given that "does not resolve to an existing directory", the skill is to "Tell the user the path is invalid and ask them to clarify" (line 37).
- Kind of answer: a matter of fact (the right path).
- Gain: small. Decide could suggest a nearby folder name.
- Cost: one model run for a path the person can correct.
- Decide setting: the quick mode of issue 1140, if any.

### P-52: go on with a project that looks untouched

- Command: none (the skill of entry P-51).
- File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Input validation (STOP conditions)", line 39.
- What is asked: the line is a warning, not a stop: when the resolved path "has no `.dev/`, no `.git/`, no `.superclaude/`, and no recent session logs", the skill is to "Tell the user the project looks untouched; ask whether they want to continue anyway" (line 39).
- Kind of answer: a choice between stated options (yes or no).
- Gain: none. The person knows whether the path was meant.
- Cost: one model run for a yes or no.
- Decide setting: the quick mode of issue 1140, if any.

### P-53: confirm a sweep of more than six projects

- Command: none (the skill of entry P-51).
- File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Step 1: Resolve scope (sequential, fast)", line 58.
- What is asked: with `--all` the skill is to "Confirm before launching if there are more than 6 projects" (line 58).
- Kind of answer: a choice between stated options (yes or no).
- Gain: none. The question is about what the person is willing to spend.
- Cost: one model run for a yes or no.
- Decide setting: the quick mode of issue 1140, if any.

### P-54: conflicting signals left for the person

- Command: none (the skill of entry P-51).
- File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Edge cases (data-level)", line 139.
- What is asked: for conflicting signals the skill is to "surface the conflict explicitly. Do not pick a side; the user will decide" (line 139).
- Kind of answer: a matter of fact (which record is right).
- Gain: high. Decide could check the conflicting records against the files and the history and cite what it finds.
- Cost: one model run per conflict.
- Decide setting: the basic setting.

### P-55: the offer of a plain text search when the code search is down

- Command: none (the skill of entry P-51).
- File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Tool-failure fallbacks", line 151.
- What is asked: when the codebase search is unreachable, the skill is to "offer the user the option to run a Grep-based fallback" (line 151).
- Kind of answer: a choice between stated options (yes or no).
- Gain: none. The offer is a yes or no.
- Cost: one model run for a yes or no.
- Decide setting: the quick mode of issue 1140, if any.

### P-56: the card that Decide itself shows a person

- Command: `/sc:decide`.
- File and step: `src/superclaude/skills/sc-decide-protocol/refs/stages.md`, "Running the pipeline", line 88.
- What is asked: in the full pipeline "A person sees `views/<id>.md`, one card at a time" (line 88). The skill says "Only `v0` runs for now" (`src/superclaude/skills/sc-decide-protocol/SKILL.md`, line 15); the table under it names the configurations that run the full pipeline (line 22).
- Kind of answer: all three kinds may occur, one per card.
- Gain: none. The card is itself the result of a Decide run.
- Cost: a second run for every card.
- Decide setting: the deeper runs of issue 1720; no further call on a card is useful.

### P-57: commits on no branch in a repository kept inside another

- Command: `/sc:git`.
- File and step: `src/superclaude/skills/sc-git-protocol/refs/submodule.md`, "Preflight, for every path before any write", line 48.
- What is asked: for a submodule (a repository kept inside another) whose "HEAD is detached and on no branch, so an update would orphan commits", the run is to "Stop and ask" and to print a command "as the way to keep them" (line 48).
- Kind of answer: something only the owner may settle (what to do with the commits).
- Gain: Decide could check whether the commits already exist elsewhere.
- Cost: one model run; a wrong recommendation that is followed could lose work.
- Decide setting: the basic setting, as advice only.

### P-58: the person repeats the address a submodule is cloned from

- Command: `/sc:git`.
- File and step: `src/superclaude/skills/sc-git-protocol/refs/submodule.md`, "Preflight, for every path before any write", line 55.
- What is asked: for a row with "`update.needs_url` true (an uninitialized module)" the run prints the address the update would clone from, and "The update runs only when the person's line repeats that displayed text, byte for byte" (line 55).
- Kind of answer: something only the owner may settle.
- Gain: none. The repeat is a guard.
- Cost: a Decide answer here would remove the guard.
- Decide setting: the basic setting, and only as advice on whether the address is the expected one.

### P-59: the owner's choice after a commit step stops

- Command: `/sc:implement` (its commit step). The scripts of `/sc:git` name the same stop.
- File and step: `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md`, "Owner resolution", line 89 (also lines 79 and 86). The scripts name the stop at `src/superclaude/skills/sc-git-protocol/scripts/vcs.py`, line 90.
- What is asked: for an unsettled stop of the commit step (line 79 names the states, "flagged run or not"), "the STOP message waits for the person" and ends with the question and the offered choices (line 89). Which of `abandon` and `adopt` is offered, and when nothing is offered, is in line 86 and is not repeated here. Under `--unattended` the stop "asks nothing" (line 98).
- Kind of answer: something only the owner may settle.
- Gain: Decide could explain the offered choices against the state the check printed.
- Cost: line 93 counts "Only the person's own reply", so a Decide answer cannot be the answer.
- Decide setting: the basic setting, as advice only.

### P-60: fix, ruling or resume after a task fails its review for good

- Command: `/sc:implement`. The prompt that `/sc:issue` writes for a worker says how the worker passes the stop on.
- File and step: `src/superclaude/skills/sc-implement-protocol/refs/qa.md`, "Halt table", line 247. The worker's side is `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, the paragraph that starts "Ruling halt:", line 28.
- What is asked: for a terminal halt the table names three ways on: `fix`, `ruling` or `resume` (line 247). What counts as a ruling is in line 254 and is not repeated here.
- Kind of answer: something only the owner may settle.
- Gain: Decide could weigh the open findings and say which of the three ways on fits.
- Cost: line 34 of the watch file (entry P-49) keeps a ruling with the person, so on that choice Decide can only advise.
- Decide setting: the deeper runs of issue 1720.

### P-61: confirm that an interrupted archive run has stopped

- Command: `/sc:implement`. The skill of entry P-51 points to the same stop.
- File and step: `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md`, "Recovery (explicit, never automatic)", line 86 (also `src/superclaude/skills/sc-crash-recovery/refs/pipelines.md`, line 35).
- What is asked: an existing marker of an archive run "always stops"; the way to clear it starts "Only after the operator confirms the original run has stopped" (line 86).
- Kind of answer: a matter of fact (whether the earlier run has stopped).
- Gain: Decide could look for a live process and for recent writes and report what it sees.
- Cost: a wrong "stopped" removes the guard while the earlier run may still be working.
- Decide setting: the basic setting, as advice only.

### P-62: the open blockers when the plan check refuses a push

- Command: `/sc:issue` (the prompt it writes for a worker).
- File and step: `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, step 5 of the block for `--submit`, line 56. The pull request skill runs the same check at `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, the bullet "Wave 0 plan gate", line 348. The workflow skill holds the stop definition for the refused check at `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, "6. Cap, verdict and `mark`", line 124.
- What is asked: in the block for a claim made with `--submit` (line 50), step 5 runs a check of "the plan packages this branch touches"; "If it exits 1, do not push", and the worker is to end its final message "with a `DECISION NEEDED:` line that names the open blocker ids" (line 56). In a pull request run a refusal of the same check halts the run before anything is created (line 348 of that file); line 354 says that such a refusal "would stop the run with `plan_gate_refused` for a person to decide".
- Kind of answer: something only the owner may settle (what to do about the open blockers).
- Gain: Decide could read the open findings and say whether each still holds.
- Cost: a Decide answer must not open a push that the check refused.
- Decide setting: the deeper runs of issue 1720.

### P-63: the owner's answer to the trial report of an outside scoring model

- Command: `/sc:issue` (a trial script in its skill folder).
- File and step: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `report_text`, line 834.
- What is asked: the report of a trial of "an outside scoring model, Jev" (line 831) names the answers "yes, no, or change and retest" and says "The owner alone decides" (line 834).
- Kind of answer: something only the owner may settle.
- Gain: small. Decide could check the report's numbers before the owner reads it.
- Cost: one model run per report.
- Decide setting: the basic setting, as advice only.

### P-64: the clean-up lines a person may choose from

- Command: `/sc:git` (the `cleanup` step of its branch file).
- File and step: `src/superclaude/skills/sc-git-protocol/refs/branch.md`, "cleanup", line 37 (the table follows on lines 39 to 44).
- What is asked: when the checkout has the clean-up script (lines 35 and 36), the step is to "print this route and stop. The person chooses and types the line; this command types none of them" (line 37). The route is a table of four `/sc:worktrees` lines, each with what it does (lines 41 to 44).
- Kind of answer: a choice between stated options.
- Gain: Decide could recommend one of the four lines.
- Cost: one model run; two of the lines remove worktrees (lines 43 and 44).
- Decide setting: the basic setting, as advice only.

### P-65: the work found after a crash and the next commands to choose from

- Command: none (the skill of entry P-51).
- File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Step 4: Synthesize the report (sequential)", line 101 (also lines 19 and 105).
- What is asked: the report is to end with a block of "Suggested next actions": "numbered, copy-pasteable shell commands", each marked `SAFE` or `REVIEW` (line 101). "The user picks where to focus" (line 19), and "the user decides what to fire" (line 105). The skill is not to run the commands itself (line 105); line 107 says what happens when the person names one.
- Kind of answer: a choice between stated options.
- Gain: small. The report already sorts the commands in a recommended order ("diagnose-then-act, lowest-risk-first", `src/superclaude/skills/sc-crash-recovery/refs/report-template.md`, line 98); a call could add only a reason for each place in that order.
- Cost: one model run per report; a recommendation must never run a command marked `REVIEW`.
- Decide setting: the basic setting, as advice only.

### P-66: design or implement next, after a brainstorm

- Command: `/sc:brainstorm`.
- File and step: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, the section on the hand-over at the end of a run (its heading starts "Wave 4"), line 329.
- What is asked: for the hand-over value `none`, the default, the last wave is to "Suggest text-only next steps": `/sc:design` on the merged requirements file, "or /sc:implement for direct execution"; then "Exit" (line 329).
- Kind of answer: a choice between stated options.
- Gain: Decide could judge from the requirements whether they are small enough to implement directly.
- Cost: one model run.
- Decide setting: the basic setting.

### P-67: choose another hand-over when a removed one is asked for

- Command: `/sc:brainstorm`.
- File and step: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, "5. Error Handling Matrix", line 402.
- What is asked: for the removed hand-over value `task` the matrix says `STOP` and "User must choose `design` or `none`" (line 402).
- Kind of answer: a choice between stated options.
- Gain: none. The person knows which value they want.
- Cost: one model run for a choice of two values.
- Decide setting: the quick mode of issue 1140, if any.

### P-68: the decisions an issue summary leaves open

- Command: `/sc:issue` (the template of its issue summary).
- File and step: `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md`, "In plain words", line 17.
- What is asked: the summary's opening section has "one line per decision the summary leaves open, saying what each answer would do", or a line saying that none is open (line 17).
- Kind of answer: all three kinds may occur, one per open decision.
- Gain: high. A recommendation beside each open decision could be written when the summary is.
- Cost: one run per open decision.
- Decide setting: the basic setting.

### P-69: the ways on when a session of that name is already running

- Command: none. The message is printed by the launcher script of the session tool of entry P-35.
- File and step: `src/superclaude/skills/ccsession-tag/ccsession-orca`, the check that refuses a second live copy, line 226 (the message starts on line 225). The guide describes it (`src/superclaude/skills/ccsession-tag/README.md`, "The Coordinator folder: COORD-<RepoName>", lines 563 to 566).
- What is asked: the launcher can give a launch in a folder named `Coordinator` a fixed name. Its own comment lists the cases in which it does (lines 198 to 207), and they are not repeated here. When a session of that name is found running, the launcher starts no second copy and prints three ways on: go to that terminal, end the old process if it is stale and start again, or use another name (lines 225 and 226). It then exits (line 227) without reading an answer.
- Kind of answer: a choice between stated options.
- Gain: small. Decide could check whether the old process is stale.
- Cost: a wrong "stale" that is followed ends a live session.
- Decide setting: the basic setting, as advice only.

### P-70: how to keep saved sessions longer

- Command: none. The line comes from the session tool of entry P-35 (`src/superclaude/skills/ccsession-tag/ccsession`, function `retention_warning`, lines 2178 to 2190).
- File and step: `src/superclaude/skills/ccsession-tag/retention.py`, function `check`, line 150.
- What is asked: for the case "not set, so Claude Code's default applies" (line 148) the function builds a line of advice with two ways: run the tool's installer, or add the setting to the settings file (lines 150 and 151). The other cases, and when no line is returned, are in the same function (lines 123 to 159) and are not repeated here. The tool prints the returned line and reads no answer (`ccsession`, lines 2188 to 2190).
- Kind of answer: a choice between stated options.
- Gain: none. Both ways aim at the same value.
- Cost: one model run for a line of settings.
- Decide setting: the quick mode of issue 1140, if any.

### P-71: the flags of a new issue that the person may change

- Command: `/sc:issue` (the record of the flags that its `--create` path writes).
- File and step: `src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md`, "In plain words", line 9. The step that writes the record is `src/superclaude/skills/sc-issue-protocol/refs/create.md`, the section on settling the flags (its heading starts "Wave 2"), line 71.
- What is asked: the record of the flags has "one line per flag the person may change, saying what changing it would do", or a line saying that the flags are settled (line 9). How the issue is filed is in `refs/create.md`, line 71.
- Kind of answer: a choice between stated options (keep or change each flag).
- Gain: small. Decide could check the chosen flags against the issue text.
- Cost: one model run per new issue.
- Decide setting: the quick mode of issue 1140, if any.

### P-72: the other approaches listed in a new feature issue

- Command: `/sc:issue` (a template of a feature issue).
- File and step: `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md`, "Alternatives Considered", line 57.
- What is asked: the section is to hold "Other approaches, each with one reason for and one against", to say which one is recommended and "that the pick is a suggestion, not a decision", or to read "Not known yet" (line 57).
- Kind of answer: a choice between stated options.
- Gain: Decide could test the suggested pick against the reasons listed for the others.
- Cost: one model run per such issue.
- Decide setting: the basic setting.

### P-73: the permission question before the write to ClickUp

- Command: `/sc:iteration-clickup` (see entry P-12).
- File and step: `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md`, "Rules", line 32.
- What is asked: the tool permission of the skill "does not pre-approve `apply`, so the tool asks the person before it runs" (line 32). This is the permission question of the program that runs the session, and it comes after the approver's line of entry P-12.
- Kind of answer: something only the owner may settle.
- Gain: none. The same line calls that prompt "the check no title can skip".
- Cost: a Decide answer cannot stand in for a permission prompt.
- Decide setting: none is suitable.

### P-74: which earlier iteration to review when none is known

- Command: `/sc:iteration-clickup`.
- File and step: `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md`, "Steps", line 39. The printed message is in `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py`, lines 51 and 52.
- What is asked: "Without `--previous` the previous iteration is the newest earlier run whose apply ended; with none, the run stops and says to pass `--previous <dir>` or `--previous none`." (line 39). The script's message says the second form is "to skip the review of the previous iteration" (`scripts/iterclick.py`, line 52).
- Kind of answer: a choice between stated options.
- Gain: Decide could look for the hand-over folder of the earlier iteration.
- Cost: one model run for a choice between two stated forms.
- Decide setting: the quick mode of issue 1140, if any.

### P-75: the questions for a vague feature request

- Command: `/sc:pm`, the project manager command.
- File and step: `src/superclaude/skills/sc-pm-protocol/SKILL.md`, "Vague Feature Request Pattern", line 60.
- What is asked: step 1 of the pattern reads "Activate Brainstorming Mode → Socratic questioning" (line 60).
- Kind of answer: a matter of fact that only the person knows (what they want built).
- Gain: none. The questions collect the person's own wishes.
- Cost: a guess would send the later steps of the pattern after the wrong feature.
- Decide setting: none is suitable; the quick mode of issue 1140 at most.

### P-76: confirm the output folder of a post-release run

- Command: `/sc:post-release`, the follow-through after a release.
- File and step: `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, "Outputs", line 310 (also lines 117 and 410).
- What is asked: "Confirm the exact output directory with the user if the repo's convention is ambiguous; otherwise use the default and state where things went." (line 310). The form of a message that waits for the person is in line 461.
- Kind of answer: a choice between stated options.
- Gain: Decide could read the repository for its convention.
- Cost: one model run for a question with a stated default.
- Decide setting: the basic setting.

### P-77: confirm the outward actions of a post-release run

- Command: `/sc:post-release`.
- File and step: `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, "Guardrails", line 461 (also lines 23, 428 and 444).
- What is asked: "provisioning a VM, running install scripts against a real target, committing, and opening a PR all get confirmed first unless the user pre-authorized them this session" (line 461). Line 428 says when the commit or pull request is offered as a next step and when it is not; those conditions are not repeated here.
- Kind of answer: something only the owner may settle.
- Gain: small. A check of what would be committed could be shown with the question.
- Cost: these are outward actions, so a recommendation must not count as the confirmation.
- Decide setting: the basic setting, as advice only.

### P-78: which commit is right when the local and the published release tag differ

- Command: `/sc:post-release`.
- File and step: `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, "Wave 0: Prerequisites & Inputs", line 100 (also line 405).
- What is asked: on `TAG_DIFFERS` the run is to "STOP before any scan or write" with a finding "that gives both commits", and "which commit is right is the owner's decision" (line 100).
- Kind of answer: something only the owner may settle.
- Gain: Decide could compare the two commits and say what differs.
- Cost: the answer stays the owner's, and it concerns a published tag.
- Decide setting: the basic setting, as advice only.

### P-79: the base branch of a pull request when it could not be read from origin

- Command: `/sc:post-release`.
- File and step: `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, "Guardrails", line 456.
- What is asked: for the base branch of a pull request, "a value that came from the offline fallback is never used as a PR base: ask the user" (line 456).
- Kind of answer: a matter of fact.
- Gain: none. The file says to ask the person.
- Cost: a guessed base branch sends a pull request to the wrong place.
- Decide setting: none is suitable; the quick mode of issue 1140 at most.

### P-80: "resolve these conflicts?" at monitor level 1

- Command: `/sc:pr-submit` (see entry P-33).
- File and step: `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`, "3. The plan report (FR-4, R-51)", line 45. FR-4 and R-51 in that heading are requirement numbers of the design the conflict handling was built from; this list does not use them.
- What is asked: the plan report holds, "at L1 Wave 8a", a prompt worded "resolve these conflicts? y/n" (line 45). The conditions are in line 45 and are not repeated here.
- Kind of answer: a choice between stated options (yes or no).
- Gain: the same report lists each conflicted path with its class and reason (line 43), so a recommendation would have evidence.
- Cost: one model run per such stop.
- Decide setting: the basic setting.

### P-81: who owns a custom command that has the same name

- Command: `/sc:recommend` (see entry P-15).
- File and step: `src/superclaude/skills/sc-recommend/SKILL.md`, the section on checking each candidate (its heading starts "Step C", line 142), line 148. The same rule is in `src/superclaude/skills/sc-recommend/refs/surface-enumeration.md`, lines 53 and 64.
- What is asked: "Uncertain ownership of a same-named custom override needs clarification, never automatic deletion or rejection." (line 148). The outcomes table of the reference file says: "Ask one targeted clarification; do not delete, reinstall or silently substitute" (`refs/surface-enumeration.md`, line 64).
- Kind of answer: a matter of fact that only the person knows.
- Gain: none. The file asks because the owner cannot be read from the files.
- Cost: a guess could recommend against the person's own command.
- Decide setting: none is suitable; the quick mode of issue 1140 at most.

### P-82: a required input that is missing from the request

- Command: `/sc:recommend`.
- File and step: `src/superclaude/skills/sc-recommend/SKILL.md`, "Ordered-workflow template (Step 0 matched a routing row)", line 255 (also line 91).
- What is asked: "a missing required input needs clarification or an explicit not-ready limitation, not an unqualified runnable promise" (line 255). For a cached answer line 91 says: "A genuinely missing required input needs clarification, not a guessed replacement."
- Kind of answer: a matter of fact.
- Gain: small. Decide could look for the missing input in the repository.
- Cost: the file forbids a guessed replacement.
- Decide setting: the basic setting.

### P-83: a project rule that conflicts with the authority the person asked for

- Command: `/sc:recommend`.
- File and step: `src/superclaude/skills/sc-recommend/SKILL.md`, "Ordered-workflow template (Step 0 matched a routing row)", line 256.
- What is asked: "If a stronger project rule conflicts with the requested authority ceiling, disclose the conflict and stop for clarification; never silently increase authority." (line 256).
- Kind of answer: something only the owner may settle.
- Gain: Decide could set out the two rules side by side.
- Cost: a Decide answer must never raise the authority of a run.
- Decide setting: the basic setting, as advice only.

### P-84: the alternative prompts the recommender prints

- Command: `/sc:recommend`.
- File and step: `src/superclaude/skills/sc-recommend/SKILL.md`, "Output", line 35 (also `src/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md`, line 98, and `src/superclaude/skills/sc-recommend/refs/surface-enumeration.md`, line 97).
- What is asked: "Multiple prompt blocks are only for genuinely different requested outcomes or justified machinery needs, each with a one-line disambiguator." (line 35). The reference file sets the number: "Carry at most three candidates into output construction: one primary, at most two genuinely distinct net-value alternatives." (`refs/surface-enumeration.md`, line 97).
- Kind of answer: a choice between stated options.
- Gain: small. The output already names one primary candidate.
- Cost: a second recommendation on top of a recommendation.
- Decide setting: the quick mode of issue 1140, if any.

### P-85: the plugins to pick from after a plugin search

- Command: `/sc:recommend` (its `--plugin` mode).
- File and step: `src/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md`, "Result format (per candidate)", line 62.
- What is asked: when the search returns "multiple credible candidates", the run is to "list the top 3", each with a line worded "pick this if..." (line 62).
- Kind of answer: a choice between stated options.
- Gain: Decide could weigh the listed candidates against the person's stated need.
- Cost: one model run on results that come from the web.
- Decide setting: the basic setting.

### P-86: the person says the plugin is set up before the test runs

- Command: `/sc:recommend` (its `--plugin --eval` mode).
- File and step: `src/superclaude/skills/sc-recommend/SKILL.md`, "`--plugin --eval` adoption lifecycle (4 phases)", line 307.
- What is asked: install steps that need a sign-in, keys or environment variables "are EMITTED for the user to run", and "the user confirms readiness before the with-resource runs" (line 307).
- Kind of answer: a matter of fact that only the person knows (whether they finished the setup).
- Gain: none.
- Cost: a wrong yes starts test runs against a resource that is not there.
- Decide setting: none is suitable.

### P-87: authorize or revert each change the specification did not ask for

- Command: `/sc:reflect` (see entry P-16).
- File and step: `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, "10.3 Drift", line 1092 (also line 1178). The same sentence is in `src/superclaude/skills/sc-reflect-protocol/refs/deviation-taxonomy.md`, line 70; `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md` states the same choice in other words in lines 69 and 177 and heads the list of items with it in line 131.
- What is asked: "Surface in report with `Authorize-or-revert decision required`. If `--remediate`, offer Tier 3 task to either (a) backfill spec to authorize, or (b) revert the drift." (line 1092). The table of the reference file says: "User picks per item: (a) backfill spec to authorize, or (b) revert the drift" (`refs/remediation-handoff.md`, line 177). Line 131 of that file heads the items with "Drift items (authorize-or-revert per item):". Line 1178 of `SKILL.md` names a third way for a finding of missed reuse that maps to drift: "authorize-or-revert OR consolidate".
- Kind of answer: a choice between stated options.
- Gain: Decide could weigh each item against the specification.
- Cost: one model run per report; the pick is made per item.
- Decide setting: the deeper runs of issue 1720.

### P-88: the decisions a reflect report leaves to a person

- Command: `/sc:reflect`.
- File and step: `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md`, "In plain words", line 49. The findings without enough evidence are in `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, lines 1155 to 1159.
- What is asked: the report's plain section has a line that is to hold "one line per decision the report leaves to a person, saying what each answer would do" (line 49). When the file of findings without enough evidence is not empty, "`needs_human_decision: true` is emitted to the return contract" (`SKILL.md`, line 1158). Lines 1001 and 1002 of `SKILL.md` say that the repair chain of `/sc:troubleshoot` and the end-of-task step of `/sc:task` bring it to the user; lines 1005 to 1007 name the flag as well and are not repeated here.
- Kind of answer: a choice between stated options.
- Gain: this is a set of open decisions with a stated effect per answer, a form Decide can read.
- Cost: one model run per report.
- Decide setting: the basic setting.

### P-89: more detail before a deep reflect run

- Command: `/sc:reflect`.
- File and step: `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, "14. Error Handling Matrix", line 1486.
- What is asked: for "`--depth deep` on under-specified input (≤10 words spec/diff)" the table says: "STOP at Wave 0; ask user to add detail" (line 1486).
- Kind of answer: a matter of fact that only the person knows.
- Gain: as for P-28.
- Cost: as for P-28.
- Decide setting: none is suitable; the quick mode of issue 1140 at most.

### P-90: go on or rework the repair plan after its review, in the repair chain of reflect

- Command: `/sc:reflect`. The chain is the one that entry P-16 offers.
- File and step: `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md`, the section on the plan's own review (its heading starts "Phase B", line 77), line 85.
- What is asked: on findings or a blocker the run is to "surface them and ask" the question "refactor the plan before running, or proceed as-is? [refactor / proceed]" (line 85). What a blocker adds is in the same line, and the form for a run with nobody present is in line 86; they are not repeated here.
- Kind of answer: a choice between stated options.
- Gain: as for P-39.
- Cost: as for P-39.
- Decide setting: the basic setting.

### P-91: revert, patch or accept after the check of the repair, in the repair chain of reflect

- Command: `/sc:reflect`.
- File and step: `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md`, the section on the check after the repair (its heading starts "Phase D", line 105), line 109.
- What is asked: "Issues → surface them; do not auto-fix. The user decides whether to revert, patch, or accept." (line 109). Line 107 says when this check runs.
- Kind of answer: a choice between stated options.
- Gain: as for P-41.
- Cost: as for P-41.
- Decide setting: the basic setting.

### P-92: confirm that the input of a release split is a specification

- Command: `/sc:release-split` (see entry P-17).
- File and step: `src/superclaude/skills/sc-release-split-protocol/SKILL.md`, "3. Required Input", line 88.
- What is asked: one of the warning conditions is "File appears to be a tasklist rather than a spec", with the instruction "confirm with user" (line 88). The form for a run with nobody present is in line 89.
- Kind of answer: a matter of fact.
- Gain: Decide could read the file and say which of the two it is.
- Cost: one model run before the work starts.
- Decide setting: the quick mode of issue 1140, if any.

### P-93: what the first release should hold, for a custom split

- Command: `/sc:release-split`.
- File and step: `src/superclaude/skills/sc-release-split-protocol/SKILL.md`, "Part 1: Discovery & Proposal", line 177.
- What is asked: for the option `--r1-scope` the step says: "If `custom`, prompt user for Release 1 scope guidance." (line 177).
- Kind of answer: a matter of fact that only the person knows.
- Gain: none. The person chose `custom` to give the scope themselves.
- Cost: a guess would replace the person's own scope.
- Decide setting: none is suitable.

### P-94: confirm or abort when the split variants barely agree

- Command: `/sc:release-split`.
- File and step: `src/superclaude/skills/sc-release-split-protocol/SKILL.md`, "Part 2: Adversarial Variant Generation & Validation", line 228. The same rule is in `src/superclaude/skills/sc-release-split-protocol/refs/adversarial-integration.md`, line 117.
- What is asked: "if `--interactive`, prompt user to confirm or abort" (line 228). The score range that leads to this prompt, and what happens without `--interactive`, are in the same line and are not repeated here.
- Kind of answer: a choice between stated options (confirm or abort).
- Gain: Decide could read the points the variants disagree on.
- Cost: a low score is the reason for the stop, so a single-model answer adds little certainty.
- Decide setting: the deeper runs of issue 1720.

### P-95: the repair options when a split is not verified

- Command: `/sc:release-split`.
- File and step: `src/superclaude/skills/sc-release-split-protocol/SKILL.md`, "Part 4: Deep Fidelity Verification", line 374 (also line 439).
- What is asked: "If NOT VERIFIED and `--interactive`: prompt user with remediation options before concluding." (line 374).
- Kind of answer: a choice between stated options.
- Gain: Decide could rank the options against the failed checks.
- Cost: one model run at the end of a long run.
- Decide setting: the basic setting.

### P-96: required test rows that have no result

- Command: `/sc:release-testing` (see entry P-18).
- File and step: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Waves", line 89.
- What is asked: the run is to "show the missing rows and stop for the owner with a last line `DECISION NEEDED:`", and the question is: "post the missing evidence, waive the non-safety rows one by one, or drop the candidate" (line 89). The conditions are in line 89 and are not repeated here; line 95 says how the question changes for a parent filed with `--fast`. Line 89 also holds the question of the stop after the second failed fix round, which is entry P-18.
- Kind of answer: something only the owner may settle.
- Gain: Decide could say which missing rows matter most.
- Cost: a waiver needs the owner's own words (see entry P-18).
- Decide setting: the basic setting, as advice only.

### P-97: resume or drop a release candidate that is already open

- Command: `/sc:release-testing`.
- File and step: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Reactions to a script line", line 101. The error table of the same file points to this reaction in line 134.
- What is asked: on `candidate_open P=<P> X=<X>` the session is to "tell the owner that parent `<P>` holds `<X>`: to resume it, run this command again with `--commit <X>`, or drop it" (line 101).
- Kind of answer: a choice between stated options.
- Gain: small. Decide could say how far the open candidate got.
- Cost: dropping a candidate is the owner's call.
- Decide setting: the basic setting, as advice only.

### P-98: drop the candidate or detach an issue that does not belong to a fast test run

- Command: `/sc:release-testing`.
- File and step: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Error handling", line 138. The script's message is in `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, line 491.
- What is asked: for one case of `REFUSE mode_conflict` the table says: "the owner drops the candidate (`refs/promote.md`) or detaches the stray sub-issue" (line 138). For the other case it says: "the owner runs again with the matching option or with none" (line 138). When each case holds is in line 138 and is not repeated here.
- Kind of answer: something only the owner may settle.
- Gain: none worth a call. The ways on are stated.
- Cost: a Decide answer cannot drop a candidate.
- Decide setting: none is suitable.

### P-99: a commit that the development branch holds

- Command: `/sc:release-testing`.
- File and step: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Error handling", line 149.
- What is asked: for `REFUSE not_on_development` the table says: "Ask the owner for a commit the development branch holds" (line 149).
- Kind of answer: a matter of fact.
- Gain: Decide could look up a commit on the development branch.
- Cost: which commit to test is the owner's choice.
- Decide setting: the basic setting, as advice only.

### P-100: what to do when the merged release does not match the tested commit

- Command: `/sc:release-testing` (its promotion step).
- File and step: `src/superclaude/skills/sc-release-testing-protocol/refs/promote.md`, "Reactions of `run` and `merge`", line 28 (also line 64). The script's messages are in `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh`, lines 470 and 472. The error table of `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` says the same in line 157.
- What is asked: for `REFUSE tree_differs` the table says: "Do not release; the owner decides" (line 28). Line 64 adds: "the way out is a revert pull request into staging, which a person decides".
- Kind of answer: something only the owner may settle.
- Gain: Decide could set out what differs between the two commits.
- Cost: the stop guards a release, so the answer must stay a person's.
- Decide setting: the deeper runs of issue 1720, as advice only.

### P-101: start the next review of a specification, in a worker run of the stop-rule panel

- Command: `/sc:spec-panel-stoprule` (see entry P-22).
- File and step: `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, "Unattended mode (worker run)", line 78.
- What is asked: for review 1, 2 or 3 the line `blocked_question` holds "the question whether to start review N+1 as a new Task" (line 78). What else that line names is in line 78 and is not repeated here.
- Kind of answer: a choice between stated options (start the next review or not).
- Gain: small. It is a go or no go on one more review.
- Cost: line 78 says "The line never carries finding text", so Decide would have to read the report itself.
- Decide setting: the quick mode of issue 1140, if any.

### P-102: the other questions of the swarm interview

- Command: `/sc:swarm-wizard` (see entry P-24).
- File and step: `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, the section on the interview (its heading starts "Wave 1", line 79), line 84 (also line 88). The questions are in `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md`, lines 33 to 58.
- What is asked: the step says: "Conduct a short Socratic interview using `AskUserQuestion`" (line 84). Besides the goal and the target of entry P-24, the question bank holds a third question, "Real models, or a safe practice run first?" (`refs/interview.md`, line 33), and three more in lines 43 to 58. When each of them is asked is stated in those lines and in lines 4 and 5 of that file, and is not repeated here.
- Kind of answer: a choice between stated options.
- Gain: small. The skill file lists these settings as optional, with "sensible defaults" (`SKILL.md`, line 52).
- Cost: one model run per question in a short interview.
- Decide setting: the quick mode of issue 1140, if any.

### P-103: confirm the plan of a swarm run in one sentence

- Command: `/sc:swarm-wizard`.
- File and step: `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md`, "Goal → settings mapping (the translation table)", line 77 (also lines 4 and 23, and `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, line 52).
- What is asked: "After mapping, restate the plan in one plain sentence and confirm before building" (line 77); the example on line 78 ends "Sound right?". A goal typed in free words gets its own short confirmation (line 23: "skip the menu and confirm").
- Kind of answer: a choice between stated options (yes, or a correction).
- Gain: small. The plan is restated from the person's own answers.
- Cost: one model run before a free practice run.
- Decide setting: the quick mode of issue 1140, if any.

### P-104: run the next step or review again, after a swarm run

- Command: `/sc:swarm-wizard`.
- File and step: `src/superclaude/skills/sc-swarm-wizard-protocol/templates/summary.md`, lines 21 and 22. The step is `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, the section on the summary (its heading starts "Wave 5", line 155), line 164; `src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md`, line 91, states the same offer in other words.
- What is asked: the summary ends: "Want me to run that next step, or try the review again with different settings (more reviewers, a different focus, or real models)?" (`templates/summary.md`, lines 21 and 22).
- Kind of answer: a choice between stated options.
- Gain: Decide could say whether the findings justify the next command.
- Cost: the summary already names one recommended next step (lines 18 and 19).
- Decide setting: the basic setting.

### P-105: confirm the pick between options that cannot be combined

- Command: `/sc:swarm-wizard`.
- File and step: `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, "Error Handling", line 194.
- What is asked: for "Mutually-exclusive flags requested" the table says: "Pick the one that matches the user's intent and confirm." (line 194).
- Kind of answer: a choice between stated options.
- Gain: none. The wizard has already picked and only asks for a yes.
- Cost: one model run for a yes or no.
- Decide setting: the quick mode of issue 1140, if any.

### P-106: resume or retry after a swarm run that partly failed

- Command: `/sc:swarm-wizard`.
- File and step: `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, "Error Handling", line 196. `src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md`, line 104, offers the resume as well.
- What is asked: for a real run that ends `partial` or `failed` the table says: "Offer a `--resume` (skips succeeded workers) or a retry." (line 196). The reference file says: "offer `--resume` to retry only the failed ones" (`refs/run-monitor-summarize.md`, line 104).
- Kind of answer: a choice between stated options.
- Gain: Decide could read why the reviewers failed and say which of the two fits.
- Cost: a real run spends model calls, so the go stays a person's (see entry P-26).
- Decide setting: the basic setting.

### P-107: a diagnosis that points at the test or at the documents instead of the code

- Command: `/sc:task` (see entry P-27).
- File and step: `src/superclaude/skills/sc-task-protocol/SKILL.md`, "TFEP Execution Flow", lines 235 and 236 (also line 161). TFEP is the skill's short name for its Test Failure Escalation Protocol, the rules for what to do when a test fails.
- What is asked: "If `test_is_wrong == true`: Present to user for review. Do NOT auto-fix tests." (line 235). The next branch (line 236) is also to "present to user for spec/stakeholder review. Do NOT auto-insert a code remediation." The form for a run with nobody present is in line 243.
- Kind of answer: something only the owner may settle.
- Gain: Decide could check the diagnosis against the test and the specification.
- Cost: the file forbids fixing the test without the person, so the answer can only be advice.
- Decide setting: the basic setting, as advice only.

### P-108: go on or rework the repair plan after its review, in the repair chain of a diagnosis

- Command: `/sc:troubleshoot`. The chain is the one that entry P-29 offers.
- File and step: `src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md`, the section on the plan's own review (its heading starts "Phase B", line 105), line 111 (also line 159). The skill file names the step at `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, line 593.
- What is asked: on findings the run is to ask "refactor the plan before running, or proceed as-is? [refactor / proceed]" (line 111). For a blocker the failure table says: "offer to re-build with the blocker addressed" (line 159).
- Kind of answer: a choice between stated options.
- Gain: as for P-39.
- Cost: as for P-39.
- Decide setting: the basic setting.

### P-109: revert, patch or accept after the check of the repair, in the repair chain of a diagnosis

- Command: `/sc:troubleshoot`.
- File and step: `src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md`, the section on the check after the repair (its heading starts "Phase D", line 132), line 142.
- What is asked: "Issues → surface them; do not auto-fix. The user decides whether to revert, patch, or accept." (line 142).
- Kind of answer: a choice between stated options.
- Gain: as for P-41.
- Cost: as for P-41.
- Decide setting: the basic setting.

### P-110: the ways on that a diagnosis report prints

- Command: `/sc:troubleshoot`.
- File and step: `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md`, "Template", lines 174 and 175 (also lines 119 and 219). The error table of `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md` holds another advice line in line 664.
- What is asked: one advice line reads: "Apply the fix manually, or re-run with `/sc:troubleshoot --fix <args>` to generate a plan." (line 174). Which advice line a report prints is set in lines 172 to 178 and is not repeated here; line 177 is the offer of entry P-29. The error table of the skill file has: "recommend rerun with `--depth deep` or different focus" (`SKILL.md`, line 664). When the cap of three rounds is reached, the report adds a paragraph that says to "escalate to structural change (a different repro harness, a different test scope, or a redesign of the failing component's observability)" (`refs/report-template.md`, line 219).
- Kind of answer: a choice between stated options.
- Gain: small. The report states its own confidence, and the advice line follows from it.
- Cost: one model run after each report.
- Decide setting: the quick mode of issue 1140, if any.

### P-111: the open blocking findings of a plan after the last allowed repair

- Command: `/sc:workflow`, which writes an implementation plan and has it reviewed.
- File and step: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, "6. Cap, verdict and `mark`", line 122 (also lines 115 and 124).
- What is asked: on `escalate` the package's record carries `review_verdict: FAIL` and `open_blockers`, and "the run escalates to the user" (line 122). When `escalate` is printed is stated in the same line and is not repeated here. A launched worker instead ends its final message "with a `DECISION NEEDED:` line that names the open blocker ids and the head sha" (line 124); that line also covers the refused check of entry P-62.
- Kind of answer: something only the owner may settle (what to do about the open findings).
- Gain: high. This is a set of open findings with evidence, as in entry P-21.
- Cost: the repair rounds before it have failed, so a single-model answer is unlikely to do better.
- Decide setting: the deeper runs of issue 1720.

### P-112: a release branch that holds a commit the tested branch lacks

- Command: `/sc:release`, which releases a tested candidate.
- File and step: `src/superclaude/skills/sc-release-protocol/SKILL.md`, "Stop codes", line 45.
- What is asked: on the stop `NOT_ANCESTOR` the session is to say: "the release branch holds a commit staging lacks: merge it back into the development branch, promote again and test again, or take it to the owner" (line 45). The stop is raised when "the release tip is not an ancestor of the record commit" (the same line). The message puts no question; it shows the person two ways on.
- Kind of answer: a choice between stated options.
- Gain: small. The message names its two ways on itself.
- Cost: one model run on a stop that ends the release run.
- Decide setting: the quick mode of issue 1140, if any.

### P-113: the temporary checkout of a release cannot be made

- Command: `/sc:release` (see entry P-112).
- File and step: `src/superclaude/skills/sc-release-protocol/SKILL.md`, "Failed reads", line 91; one printed message is in `src/superclaude/skills/sc-release-protocol/scripts/release.sh`, line 642.
- What is asked: on `branch_checked_out_elsewhere` the session is to tell the owner that "the owner moves it off the branch (switch the project folder to another branch, or remove a checkout someone else made)" (line 91). For `local_branch_ahead` the script's message ends: "push or move them by hand, this script never resets it" (`scripts/release.sh`, line 642). The other tokens of the row are in line 91 and are not repeated here. Neither text puts a question; each shows two ways on.
- Kind of answer: a choice between stated options.
- Gain: Decide could look at what the other checkout or the local branch holds.
- Cost: a wrong removal takes away a checkout someone else made, so the act stays with the person.
- Decide setting: the basic setting, as advice only.

### P-114: the documentation commit of a release preparation failed

- Command: `/sc:release-prep`, which prepares a release.
- File and step: `src/superclaude/commands/release-prep.md`, "Outputs", line 52. The skill holds the same stop at `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, "Error handling", line 94 (the stop is raised in line 64).
- What is asked: on the stop `E-DOCS-COMMIT` the printed next step says: "fix what the hook names and commit them with the title `docs(release): sync the docs of X.Y.Z`, or run `/sc:release-prep X.Y.Z` again" (both lines). The stop is raised when "The docs commit exits with an error, or a hook changed files" (skill file, line 94). The text puts no question; it shows two ways on.
- Kind of answer: a choice between stated options.
- Gain: small. Decide could read what the hook (a check that runs at a commit) reported.
- Cost: one model run for a repair that the message already describes.
- Decide setting: the quick mode of issue 1140, if any.

### P-115: which version to prepare

- Command: `/sc:release-prep` (see entry P-114).
- File and step: `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, "Waves", line 54.
- What is asked: for a `PROPOSED` line of a run without a version, the session is to "say which version the script picked and why, in the script's words, and say that running this command again with that version starts prep (the owner may type a different version above the newest release tag)" (line 54). The text puts no question; it leaves the version to the owner.
- Kind of answer: something only the owner may settle.
- Gain: Decide could check the picked version against the changelog.
- Cost: the script already gives its reasons, so a call adds little.
- Decide setting: the basic setting, as advice only.

### P-116: when to make a held draft pull request of a release preparation ready

- Command: `/sc:release-prep` (see entry P-114).
- File and step: `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, "Waves", line 68.
- What is asked: with `merge_guard` `held` the sentence about the pull request is: "The pull request is still a draft that pr-submit holds (<why>); the owner decides when to make it ready for review and merges it by hand." (line 68). What is said for any other value except `released`, and when the live state disagrees, is in line 68 and is not repeated here.
- Kind of answer: something only the owner may settle.
- Gain: Decide could weigh the reason the draft is held.
- Cost: the answer leads to a merge, so it can only be advice.
- Decide setting: the basic setting, as advice only.

### P-117: a failed check of a release preparation that the run cannot repair

- Command: `/sc:release-prep` (see entry P-114).
- File and step: `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md`, "Part 2: the nine legs of the check", lines 37, 57 and 69 (a leg is one part of the check).
- What is asked: for the leg `version_format`: "the owner chooses the version" (line 37). For the leg `tag_absent`: "The next sentence tells the owner to type the next version, or to fix the remote and run again." (line 57). For the leg `scope`, on a path that is not one of the allowed ones: "the owner decides what to do with it" (line 69). What each leg proves is in the same lines and is not repeated here.
- Kind of answer: something only the owner may settle.
- Gain: Decide could say where the path of line 69 belongs.
- Cost: the version stays the owner's choice, so an answer can only be advice.
- Decide setting: the basic setting, as advice only.

### P-118: the ways on when the conflict handling of a pull request halts

- Command: `/sc:pr-submit` (see entry P-33).
- File and step: `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`, "12. Halt reasons and messages", lines 301 to 326 (also line 194), and "4. Tier 3 HALT message (FR-10, R-210, R-212, J-13)", line 53 (also line 91); the four codes in that heading are requirement numbers of the same design. The error table of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` covers these halts in lines 441, 443 and 444. `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md`, line 14, halts with the message of section 4 as well.
- What is asked: the halt messages name ways on for the operator: "Finish or abort it yourself, then re-run" and, for a merge left by an earlier run of level L2, "commit and push it yourself, or abort it" (line 305; that merge is the one of entry P-125); "Re-run with a higher cap or resolve it yourself" (line 308); "commit it yourself after fixing the cause, or abort it" (line 316); "a local merge commit is named so the operator can push or drop it" (line 326). Lines 301, 312, 320 and 325 hold further messages of this form; when each message is printed is in lines 299 to 326 and is not repeated here. The message of the halt for a conflict that the run does not resolve says that the merge "needs a human decision" and that "Nothing was changed and nothing was pushed." (line 53); how to continue by hand is in line 53 and is not repeated here, lines 306 and 321 point to this message, line 14 of `refs/conflict-intent.md` halts with it, and line 91 uses it again for the halt of the lock check. None of them puts a question.
- Kind of answer: a choice between stated options.
- Gain: Decide could read the state of the merge.
- Cost: a wrong abort or drop loses a resolved merge, so the act stays with the person.
- Decide setting: the basic setting, as advice only.

### P-119: what to do with a fix that was not pushed

- Command: `/sc:pr-submit` (see entry P-33).
- File and step: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, the list of waves (its heading starts "Wave / Phase Structure"), the bullet "Wave 6 (L3 only)", line 362, and the bullet that starts "Wave 6 open check", line 363. The error table of the same file covers these halts in lines 445 to 448.
- What is asked: these messages to the operator each name two ways on: "either commit and push the fix yourself or discard it" (line 362); "drop it, or rebase it onto the new head and push it yourself" (line 362); "Publish those commits yourself if you want them on the PR, otherwise drop them" (line 362); "drop it, or rebase it onto the branch you want and publish it yourself" (line 363). When each message is given is in those two lines and is not repeated here. None of them puts a question.
- Kind of answer: a choice between stated options.
- Gain: Decide could compare the fix with the new commits.
- Cost: a wrong drop loses the fix or the other local commits, so the act stays with the person.
- Decide setting: the basic setting, as advice only.

### P-120: a test step file that is missing at the candidate commit

- Command: `/sc:release-testing` (see entry P-18).
- File and step: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Error handling", line 136.
- What is asked: for `REFUSE no_steps` the row says: "Nothing was created; the owner fetches the commit or adds the step file" (line 136). The row puts no question; it names two ways on.
- Kind of answer: a choice between stated options.
- Gain: small. Decide could check whether the file exists in a newer commit.
- Cost: one model run for a missing file.
- Decide setting: the quick mode of issue 1140, if any.

### P-121: a display mode of a swarm run that cannot start

- Command: `/sc:swarm-wizard` (see entry P-24).
- File and step: `src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md`, the table of errors (the section whose heading starts "§Errors", line 93), lines 102 and 103.
- What is asked: the next action for a background run that cannot start is: "install/enable tmux, or run in the foreground" (line 102; tmux is a tool that keeps a terminal running in the background). For a dashboard that does not show it is: "run in a real terminal, or just watch the normal output" (line 103). Neither row puts a question.
- Kind of answer: a choice between stated options.
- Gain: none worth a call.
- Cost: one model run for a display setting.
- Decide setting: none is suitable.

### P-122: the folder given to a pull request run is not a checkout of this repository

- Command: `/sc:pr-submit` (see entry P-33).
- File and step: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, "Worktree binding (--worktree <path>)", line 282 (also line 442).
- What is asked: on the halt `worktree_invalid` the operator is told: "Pass the folder where the PR branch is checked out, or run the command from that folder." (line 282). The checks that lead to the halt are in line 282 and are not repeated here. The message puts no question; it names two ways on.
- Kind of answer: a choice between stated options.
- Gain: none. Both ways lead to the same folder.
- Cost: one model run for a path.
- Decide setting: none is suitable.

### P-123: what to close or remove after a sweep report

- Command: `/sc:sweep`, which writes one read-only report on runs, worktrees and sessions.
- File and step: `src/superclaude/commands/sweep.md`, the opening section (its heading starts "/sc:sweep"), line 20. The skill holds the same sentence at `src/superclaude/skills/sc-sweep-protocol/SKILL.md`, "Boundaries", line 66.
- What is asked: "The report also states, as facts to review, `Safe to close`, `Removable` and `Next inspection` (what to read next); these are observations, not advice, and the coordinator or person decides." (both lines). The text puts no question; it leaves the decision on the listed facts to the coordinator or person.
- Kind of answer: something only the owner may settle.
- Gain: Decide could weigh the listed facts for each session.
- Cost: the skill will not "Recommend anything, propose an action, or add advice of its own to the reply or the report" (skill file, line 61), so a call here needs that rule changed.
- Decide setting: the basic setting, as advice only.

### P-124: what to change after failed classification tests

- Command: `/sc:validate-tests`, which validates tier classification against test specifications.
- File and step: `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, "Integration with /sc:task", line 437 (also lines 436 and 438).
- What is asked: for a run with failures the text lists three next steps, the second of which is: "Update tier-keywords.yaml or classification logic" (line 437). The text puts no question; that step names two places to change.
- Kind of answer: a choice between stated options.
- Gain: Decide could weigh the two places to change against the failed tests.
- Cost: one model run per failed test run.
- Decide setting: the basic setting.

### P-125: finish or abort a resolved merge that a pull request run left uncommitted

- Command: `/sc:pr-submit` (see entry P-33).
- File and step: `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`, "5. The merge cycle", step 8, line 109 (also line 248). The command file names the same stop at `src/superclaude/commands/pr-submit.md`, "Merge-conflict handling", line 81.
- What is asked: at step 8 a run of level L2 stops and prints: "The merge of `origin/<base>`@<base_sha> is resolved and validated but not committed. Review it, then run `git commit` yourself and push; or `git merge --abort`." (line 109). The command file says of the same result: "review and finish it yourself, or abort it" (line 81). The text puts no question; it names two ways on.
- Kind of answer: a choice between stated options.
- Gain: Decide could read the resolved merge and its validation result.
- Cost: a wrong abort loses a resolved merge, so the act stays with the person.
- Decide setting: the basic setting, as advice only.

### P-126: a commit that the evidence check of a pull request run refuses

- Command: `/sc:pr-submit` (see entry P-33).
- File and step: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, "Error Handling", line 440 (also line 349, the bullet "Wave 0 evidence range check" of the list of waves).
- What is asked: when the check refuses, the error table says: "a refusal from an earlier commit of the branch is the repository owner's to decide" (line 440). The bullet of the check says: "this skill never rewrites history, so stop for the repository owner" (line 349). The text puts no question and names no ways on; it leaves the decision to the repository owner.
- Kind of answer: something only the owner may settle.
- Gain: Decide could say what the refused file holds.
- Cost: the way out can mean rewriting history, so the act stays with the owner.
- Decide setting: the basic setting, as advice only.

### P-127: a release preparation that is not ready when testing starts

- Command: `/sc:release-testing` (see entry P-18).
- File and step: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Waves", line 80 (also line 128 of the error table).
- What is asked: a `REFUSE` line of the start check ends the run, and for `prep` the text says: "the owner merges the prep pull request, or fixes the leg its line names in a fix pull request into the development branch" (line 80; a leg is one part of the check). What the owner runs after that is in line 80 and is not repeated here. The text puts no question; it names two ways on.
- Kind of answer: a choice between stated options.
- Gain: small. The line of the check names what is not ready.
- Cost: one model run on a stop that ends the run.
- Decide setting: the quick mode of issue 1140, if any.

### P-128: the decisions a diagnosis report leaves to a person

- Command: `/sc:troubleshoot` (see entry P-29).
- File and step: `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md`, "In plain words", line 35.
- What is asked: the report's plain section has a line that is to hold "one line per decision the report leaves to a person, saying what each answer would do" (line 35). What the line holds when no decision is open is in line 35 and is not repeated here.
- Kind of answer: a choice between stated options.
- Gain: this is a set of open decisions with a stated effect per answer, a form Decide can read (as in entry P-88).
- Cost: one model run per report.
- Decide setting: the basic setting.

### P-129: a review finding that needs a person's decision in a pull request run

- Command: `/sc:pr-submit` (see entry P-33).
- File and step: `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md`, "5.1 States and terminals", line 52, and "5.2 The ordinal as a capability ceiling (transition table, NOT nested ifs)", line 83. The error table of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` has the halt in line 456.
- What is asked: the run ends in the state `HALT_HUMAN` when "a `needs_human_decision` finding short-circuited" (line 52). The rule holds "even at L3 (FR-4.4)" (line 83); FR-4.4 is a requirement number of the design of `/sc:pr-submit`. The error table says of it: "`terminal_halted`; no auto-mutation (override, FR-4.4)" (`SKILL.md`, line 456). The text puts no question and names no ways on; it leaves the finding to a person.
- Kind of answer: something only the owner may settle.
- Gain: Decide could read the finding and say what speaks for each answer.
- Cost: the skill lets no level of the run pass this halt, so a Decide answer can only be advice.
- Decide setting: the basic setting, as advice only.

### P-130: check the folder when the swarm tool cannot be reached

- Command: `/sc:swarm-wizard` (see entry P-24).
- File and step: `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, "Error Handling", line 191.
- What is asked: when `swarm --help` errors, the row says: "STOP. Explain swarm isn't installed/reachable here." and gives as the fallback: "offer to check the dir" (line 191). The command the row suggests first is in line 191 and is not repeated here. The offer waits for the person's yes or no.
- Kind of answer: a choice between stated options (yes or no).
- Gain: small. The session can see for itself which folder it is in.
- Cost: one model run for a check that changes nothing.
- Decide setting: the quick mode of issue 1140, if any.

### P-131: which release tag is meant when only longer names start with the version

- Command: `/sc:post-release`.
- File and step: `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, "Error handling", line 399 (also line 97, in the table of "Wave 0: Prerequisites & Inputs").
- What is asked: for a partial match the error table says: "STOP, list the `similar` names, never pick one", and the way on is "run again with the exact tag" (line 399). The table of Wave 0 says the same for the word `TAG_MISSING`: "list those longer names that merely start with `<version>` and never pick one" (line 97). The text puts no question; it leaves the pick among the listed names to the person.
- Kind of answer: a choice between stated options.
- Gain: Decide could compare the listed names with the version the repository files hold.
- Cost: a wrong pick runs the post-release work on the wrong release, so the pick stays with the person.
- Decide setting: the basic setting, as advice only.

### P-132: unstage the changed record of a submodule or commit it first

- Command: `/sc:git`.
- File and step: `src/superclaude/skills/sc-git-protocol/refs/submodule.md`, "Preflight, for every path before any write", line 45.
- What is asked: when the staging area records another commit for a submodule (a repository kept inside another) than the last commit does, the update of that path is refused and the run is to "Print `git restore --staged -- <path>` as advice for the person to run, or to commit the pointer first." (line 45). The text puts no question; it names two ways on.
- Kind of answer: a choice between stated options.
- Gain: small. Decide could say which of the two recorded commits the history of the module favours.
- Cost: one model run; a wrong unstage drops a change of the record that the person meant to commit.
- Decide setting: the basic setting, as advice only.

### P-133: which commit to keep when a submodule and its record have diverged

- Command: `/sc:git`.
- File and step: `src/superclaude/skills/sc-git-protocol/refs/submodule.md`, "Preflight, for every path before any write", line 50 (also line 30, under "status").
- What is asked: for the reason `submodule-diverged` the update is refused and the person is told: "the two commits have diverged; decide by hand" (line 50). The status step prints the same advice: "`submodule-diverged` says to decide by hand" (line 30). The text puts no question; it leaves the decision to the person.
- Kind of answer: something only the owner may settle.
- Gain: Decide could compare the two commits.
- Cost: one model run; a wrong pick could drop commits, so a call can only be advice.
- Decide setting: the basic setting, as advice only.

### P-134: rename a submodule or run git by hand when its path cannot be quoted

- Command: `/sc:git`.
- File and step: `src/superclaude/skills/sc-git-protocol/refs/submodule.md`, "Preflight, for every path before any write", line 52.
- What is asked: for a path that "holds a single quote or a control character" the step is to "Refuse it; the person renames the module or runs git by hand" (line 52). The text puts no question; it names two ways on.
- Kind of answer: a choice between stated options.
- Gain: none worth a call. Both ways are the person's own work outside the command.
- Cost: a model run for no better answer.
- Decide setting: none is suitable.

### P-135: push a submodule commit first or fetch, when the commit is not known to be published

- Command: `/sc:git`.
- File and step: `src/superclaude/skills/sc-git-protocol/refs/submodule.md`, "Last fetch and the refusal text for an unpublished target", line 98.
- What is asked: for the reason `submodule-unpublished` the run prints a fixed text that names two ways on: "Push it first, or run `git -C <path> fetch` yourself if it is already pushed." (line 98). The text puts no question; which way fits depends on whether the commit is already pushed.
- Kind of answer: a matter of fact (whether the commit is already pushed).
- Gain: none. Only a fetch can show it, and the same text says: "`/sc:git` never pushes and never fetches on its own".
- Cost: a model run for an answer the session cannot check.
- Decide setting: none is suitable.

### P-136: finish or abort an unfinished git operation, in the status advice

- Command: `/sc:git`.
- File and step: `src/superclaude/skills/sc-git-protocol/refs/status.md`, "Next-step advice", line 26 (also line 25).
- What is asked: the status report may add lines of advice. For an unfinished git operation the line is: "finish or abort it with git yourself; this command writes nothing while it runs" (line 26). For files with a conflict the line names one way: "resolve them by hand; this command does not resolve conflicts" (line 25). The text puts no question; the first line names two ways on.
- Kind of answer: a choice between stated options.
- Gain: small. Decide could read what the unfinished operation has done so far.
- Cost: one model run; a wrong abort loses a merge or a rebase in progress, so a call can only be advice.
- Decide setting: the basic setting, as advice only.

### P-137: restore or keep files that changed outside the commit set, and release the saved state

- Command: `/sc:git`.
- File and step: `src/superclaude/skills/sc-git-protocol/refs/safety.md`, "Protecting work outside the commit set", step 6, line 93.
- What is asked: when a file outside the set being committed changed during the commit, the run is to "Stop with that token, make no second commit, and keep the before pin." (a pin is a saved reference to the state before the commit). It is to "print this advice, never run it", a restore command, and "The pin stays until the person says to release it." (line 93). The text puts no question; it leaves the restore and the release to the person.
- Kind of answer: something only the owner may settle.
- Gain: Decide could compare the changed files with the saved state.
- Cost: one model run; the restore "overwrites any newer edit", so a call can only be advice.
- Decide setting: the basic setting, as advice only.

### P-138: the two ways to undo a commit, printed after it

- Command: `/sc:git`.
- File and step: `src/superclaude/skills/sc-git-protocol/refs/commit.md`, "Report", line 65 (the two lines of advice are lines 67 and 68).
- What is asked: the report is to end with two ways to undo the commit: "After a commit print, as advice that is never run" (line 65) "`git reset --soft <parent>` keeps the changes staged; use it only for a commit that has not been pushed" (line 67) and "`git revert <sha>` records a new commit that undoes it" (line 68). The text puts no question; no decision is open unless the person wants the commit undone.
- Kind of answer: a choice between stated options.
- Gain: none worth a call. The commit was just made on the person's own order.
- Cost: a model run after every commit.
- Decide setting: none is suitable.

### P-139: narrow the target or force the run when a change is too large to review

- Command: `/sc:auggie-review`.
- File and step: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, "Required Input (STOP if missing)", line 44 (also lines 171 and 523).
- What is asked: when the change is "over 5000 counted lines without `--force`" and leaving out `.dev/**` "leaves nothing or still more than 5000", the run stops with the message "Diff too large (<N> lines). Narrow the target, or rerun with --force." (line 44; lines 171 and 523 hold the same message). The text puts no question; it names two ways on.
- Kind of answer: a choice between stated options.
- Gain: small. Decide could say from the list of changed files whether a narrower target would still cover the change.
- Cost: one model run at a stop that a second run of the command solves.
- Decide setting: the basic setting.

### P-140: an issue that a person reopened after it was closed out

- Command: `/sc:closeout`.
- File and step: `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`, "3. The escalation sentences", line 57.
- What is asked: for the word `reopened` the fixed sentence of the result is: "A person reopened the issue after the closeout's note. Closeout did not close it again. A person decides." (line 57). The text puts no question; it leaves the issue to a person.
- Kind of answer: something only the owner may settle.
- Gain: Decide could read why the issue was reopened.
- Cost: one model run; a person has already acted on this issue, so a call can only be advice.
- Decide setting: the basic setting, as advice only.

### P-141: run the closeout again or close the issue by hand when closing failed

- Command: `/sc:closeout`.
- File and step: `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`, "3. The escalation sentences", line 59.
- What is asked: for the word `close_failed` the fixed sentence is: "The closing note is on the issue but closing the issue failed. Run closeout again (it closes the issue and posts no second note), or close it by hand" (line 59), followed by the command. The text puts no question; it names two ways on.
- Kind of answer: a choice between stated options.
- Gain: none worth a call. Both ways close the same issue.
- Cost: a model run for no better answer.
- Decide setting: none is suitable.

### P-142: design or implement next, after a research run

- Command: `/sc:research`.
- File and step: `src/superclaude/commands/research.md`, "CRITICAL BOUNDARIES", line 154 (also line 151).
- What is asked: the command file ends with: "After research completes, user decides next action. Use `/sc:design` for architecture or `/sc:implement` for coding." (line 154). The report is to hold "Recommendations (for human decision)" (line 151). The text puts no question; it leaves the next step to the user and names two commands.
- Kind of answer: a choice between stated options.
- Gain: small. Decide could judge from the report which of the two commands fits.
- Cost: one model run.
- Decide setting: the basic setting.

### P-143: what to slim down after an audit of what a project loads into context

- Command: `/sc:init-lite`, a read-only audit of what a project loads into a session's context.
- File and step: `src/superclaude/skills/sc-init-lite-protocol/SKILL.md`, "1. Purpose", line 32.
- What is asked: the audit is made "so an operator can see what loads into context and decide" (the text adds "by hand") "what to slim down" (line 32). The text puts no question; it leaves the decision on the listed items to the operator.
- Kind of answer: something only the owner may settle.
- Gain: Decide could weigh the listed items.
- Cost: one model run; the skill "never rewrites existing context inputs", so a call can only be advice.
- Decide setting: the basic setting, as advice only.

### P-144: when to mark a pull request ready that a run left as a held draft

- Command: `/sc:pr-submit` (see entry P-33).
- File and step: `src/superclaude/commands/pr-submit.md`, "Merge guard (`--merge-guard`)", line 91.
- What is asked: after every exit that leaves the pull request a draft, "The output then reports `merge_guard: held` with the reason and the clear command, which marks the PR ready by hand once you have checked it" (line 91). The text puts no question; it leaves the check and the act to the person.
- Kind of answer: something only the owner may settle.
- Gain: Decide could weigh the reason the draft is held.
- Cost: the answer leads to a pull request that can be merged, so a call can only be advice.
- Decide setting: the basic setting, as advice only.

### P-145: an issue hand-over that is left for a person to resolve

- Command: `/sc:issue`.
- File and step: `src/superclaude/commands/issue.md`, "Outputs", line 100. The skill holds the same paragraph at `src/superclaude/skills/sc-issue-protocol/SKILL.md`, "Return contract", line 172, and at `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, line 160.
- What is asked: the paragraph on the hand-over to the coordinator leaves three things to a person. When the coordinator stopped before a worker started, "with no worker the row stays for a person to resolve". "A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`." A new round of the same issue is opened "at most 3 rounds of one issue and stage; beyond that a person decides" (line 100). The text puts no question; it names two ways on in the second case and leaves the others open. The final output of a claim that no coordinator will adopt names a launch by hand and says that a later claim "is blocked with `handoff-open` until the owner decides what to do with it" (`src/superclaude/skills/sc-issue-protocol/refs/claim.md`, line 224).
- Kind of answer: something only the owner may settle.
- Gain: Decide could read the state of the worktree and of the earlier rounds.
- Cost: one model run; one of the ways removes a worktree, so a call can only be advice.
- Decide setting: the basic setting, as advice only.

### P-146: which folder to sweep when `--all` names none

- Command: none (the skill of entry P-51).
- File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "When the user invokes this skill", line 25.
- What is asked: the argument `--all <folder>` sweeps every project folder directly under the folder named. "When `--all` comes without a folder, ask the user which folder to sweep" (line 25). This place entered the file after the review commit (step 5 of "How this list was made").
- Kind of answer: a matter of fact (the folder the person means).
- Gain: none. Only the person knows which folder holds their projects.
- Cost: one model run for a folder name the person can type.
- Decide setting: the quick mode of issue 1140, if any.

### P-147: a time window that is not a valid value

- Command: none (the skill of entry P-51).
- File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "When the user invokes this skill", line 26.
- What is asked: the value of `--since` must be "a whole number from 1 to 99999 followed by lower-case `h` or `d`; for anything else, or if the scan prints its bad-value message, stop and ask the user. End that question with a line that starts `DECISION NEEDED:`" (line 26). This place entered the file after the review commit (step 5 of "How this list was made").
- Kind of answer: a matter of fact (the time window the person means).
- Gain: none. The person knows the window they meant, and the skill already states the valid form.
- Cost: one model run for a value the person can correct.
- Decide setting: the quick mode of issue 1140, if any.

## The question for the owner

DECISION NEEDED: Which of the places listed in this file get a Decide call, and does that call run automatically or only when a person asks for it?
Category: owner-only
Context: This file lists 147 places where a command or a skill of this repository stops to ask a person a question or puts decisions to them, ranked by how much a recommendation from Decide (the tool behind `/sc:decide`) would help there. Nothing is wired by this file, and it is not permission to call Decide anywhere. Only Decide's basic single-model setting runs today.
Options:
- Top five, automatic: each of the five places named under "The five to do first" becomes its own issue to add a Decide call that runs without being asked; nothing is wired by this file.
- Top five, on request: the same five issues are opened, but each call runs only when a person asks for it; nothing is wired by this file.
- None for now: no issue is opened until the deeper Decide runs of issue 1720 (the work to switch Decide's multi-model settings back on) work; nothing is wired by this file.
- Other places: the owner names the places and says for each whether its call is automatic or on request; each named place becomes its own issue, and nothing is wired by this file.
Recommend: Top five, on request (Agent triage): the five need only the setting that runs today, and a call on request shows how good the recommendations are before any stop gets a call that nobody asked for; one of the five (P-50) needs a rule changed first and one (P-33) comes up only when a person chooses monitor level 1.
Evidence: docs/designs/decide-call-sites.md
