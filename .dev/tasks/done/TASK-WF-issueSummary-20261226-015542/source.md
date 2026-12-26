# Summary: #919 [Feature]: Review all skills/agents and integrate sc:decide where valuable

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/919
- Type: feature
- Complexity: medium
- Effort estimate: 6.5 hours
- spec-route: design — medium complexity (one written document) with five stated acceptance criteria

## In plain words

Background: the scope summarised here is the coordinator's narrowed text (its comment of 2026-12-25 on the issue), not the original title: write one ranked list of the places where a command or skill stops to ask the user a question, so the owner can pick where Decide (`/sc:decide`, which recommends an answer to an open decision) should be called. No command, skill or agent is changed.
What each answer does: No answer needed.
Risks: the list could be read as permission to call Decide everywhere, and it is not. Decide's deeper settings are still switched off (issue 1720, the open work to fix them). The owner has not replaced the issue text with the narrowed one and can still say the original scope stands.

Acceptance criteria (the five "Done when" items of the narrowed text, quoted):

1. "The list covers every command file and every skill, and says so for the ones that never ask the user anything."
2. "Every entry names its file and step, so a reader can open it."
3. "The places are ranked, with a short reason for the top five."
4. "No command, skill or agent file is changed by this issue."
5. "The list ends with the one question for the owner: which of these places get a Decide call, and is the call automatic."

<!-- estimate:begin -->
## Effort breakdown (worker estimate, not measured)

- p1 | review | 2 hours |  | Review every command for questions and decision stops; record file, step, question type, expected benefit, cost and which Decide configuration it needs.
- p2 | review | 3 hours |  | Review every skill and its referenced pipeline steps for decision stops; document the same details and explicitly list skills that never ask the user anything.
- p3 | docs | 1 hours |  | Combine the reviews into one ranked list, explain the first three to five recommendations, and end with the owner's choice of where calls belong and whether they run automatically; assume delivery as an issue comment.
- p4 | verification | 0.5 hours |  | Check complete command and skill coverage, verify each cited file and step, remove duplicate decision stops and confirm that no command, skill or agent file was changed.
- Total: 6.5 hours

- Estimate basis: no predicted paths; agent copy: project, identical to a vetted copy
<!-- estimate:end -->

## What the issue asks for

Review every command file under `src/superclaude/commands` and every skill under `src/superclaude/skills`, and write one list of the places where one of them stops to ask the user a question or puts a set of decisions to them. For each place record the file and step; what is asked, and whether it is a matter of fact, a choice between stated options, or something only the owner may settle; what a Decide call would gain and cost; and whether today's basic Decide setting is enough, or the place needs the deeper runs (issue 1720) or the planned quick mode (issue 1140). Rank the places by value and name the three to five to do first. Wiring Decide in, calling it automatically and changing Decide itself are out of scope.

Size: 46 command files (about 6,500 lines) and 38 skill folders (about 33,800 lines of Markdown). A rough text search finds question wording in 15 command files and 24 skill folders.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/commands/*.md` | The 46 command files to review (`README.md` is not a command). |
| `src/superclaude/skills/*/` | The 38 skills to review, including their reference files. |
| `src/superclaude/commands/decide.md` | How Decide is called. |
| `src/superclaude/skills/sc-decide-protocol/SKILL.md` | What runs today: only the basic single-model setting (lines 3 and 15). |
| `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` | The one existing Decide call (line 27), a worked example for the list. |
| `src/superclaude/core/WORKER-CONTRACT.md` | Which questions a Decide answer may be sent for and which stay with a person (line 166). |
| Where the finished list is saved | Not known yet: the narrowed text names no path. |
| Issues 917, 1140, 1720 (open) and 1623 (closed) | The Decide skill, the quick mode, the deeper runs, and the coordinator's use of Decide. |

## Analysis

- `.dev/issues/919/analysis/analyze-commands.md`: what calls Decide today, where questions to the user are concentrated, and two limits that matter for the ranking.

<!-- sc:issue:criteria v1 issue=919 body_sha256=4a342311a615851f5d4cbdde21938e84a45ebe16e8cecc6df7b1a20ec1620aa2 items=0 items_sha256=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 -->
<!-- /sc:issue:criteria -->

## Findings of the first plan review that the new plan must fix

The first plan for this source (package `TASK-WF-issueSummary-20261226-004006`) failed its review with four blocking findings. The review report is `.dev/reflect/pre-TASK-WF-issueSummary-20261226-004006-20261226004207/REPORT.md`. The new plan must fix each one.

- F1 (blocking): the search-first method would record real asking places as "never asks". Places that none of the first plan's nine search terms match: `src/superclaude/skills/sc-release-split-protocol/SKILL.md` lines 177, 228 and 374 ("prompt user"); `src/superclaude/commands/cleanup.md` lines 142 to 144 ("prompt user"); `src/superclaude/commands/task.md` line 95 ("prompt user"); `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` line 359 ("fix these? y/n"). A file with a hit is not safe either: `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md` line 77 asks the user to confirm under a heading with no hit. The fix keeps the searches first (the coordinator's direction for this issue: find the asking places with searches first; helpers that read files run on a small model; never two large models on the same job), widens the search terms, and adds a read of every command file and of every file of every skill folder by a helper on a small model that lists the asking places. The search-only wording must go from every part of the plan, including what the delivered file says about how it was made. The plan must define the check for missed places: what is saved, what is compared, and what fails. It must say whether a prompt inside a script counts, for example `src/superclaude/skills/ccsession-tag/session_keep.py` line 1111.
- F2 (blocking): the first plan copied "What each answer does: No answer needed." from this file into a delivered file that ends with a question for the owner. The new plan must write those lines itself, one line per option of the closing question.
- F3 (blocking): the first plan's "nothing changed" check compared the working files with the moving tip of `origin/integration`. The new plan must compare only this branch's own changes (three dots: `origin/integration...HEAD`) and keep the status listing for unsaved and new files.
- F4 (blocking): the first plan dropped "or puts a set of decisions to them" from the definition of what to list, and its entry checks required a question. The new plan must use the full wording in its goal, entry rules and entry checks, and say what counts as putting a set of decisions to the user. An example of such a place: `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` line 38 ("Whenever you show the outstanding decisions").

Text the new plan must not repeat: no finding labelled HIGH and no Medium finding counted toward the route, so this list is empty.

Notes from the review's debate, not blocking, to take up where they fit: a step's heading can hold an em dash while the delivered file may hold none, so say how such a heading is quoted; the coverage check should count table rows and not mentions of a path; add one final comparison of the listed command and skill names with the disk; a coverage row may need to say both that a command asks and that it hands over to a skill.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261226-011224 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261226-011224/)
- Review report: .dev/reflect/pre-TASK-WF-issueSummary-20261226-011224-20261226011700/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issueSummary-20261226-014623 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261226-014623/)
- Review report: .dev/reflect/rereview-TASK-WF-issueSummary-20261226-014623/rereview-3.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
