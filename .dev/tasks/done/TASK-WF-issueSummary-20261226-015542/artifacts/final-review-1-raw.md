issues
T1.AC1 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:10
T1.AC2 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:16
T1.AC3 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:23
T1.AC4 met /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t1-hits-core.txt:1
T1.AC5 met /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log:820
T2.AC1 met /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log:799
T2.AC2 met /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:28
T2.AC3 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:243
T2.AC4 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:301
T2.AC5 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:298
T2.AC6 met /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log:820
T3.AC1 met /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log:801
T3.AC2 met /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:107
T3.AC3 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:644
T3.AC4 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:719
T3.AC5 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:716
T3.AC6 met /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log:820
T4.AC1 met /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log:803
T4.AC2 met /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:515
T4.AC3 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:663
T4.AC4 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:1099
T4.AC5 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:1096
T4.AC6 met /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log:820
T5.AC1 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:97
T5.AC2 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:229
T5.AC3 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:56
T5.AC4 met /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log:820
T6.AC1 met /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:1688
T6.AC2 met /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log:395
T6.AC3 met /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log:824
T6.AC4 met /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log:822

issue: /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/TASK-WF-issueSummary-20261226-015542.md:25 The plan says "Two large models are never put on the same job, and no helper runs on a large model", but all six tasks sent two advisers to the same repair job, both run on the large model Opus (first line of each `artifacts/retries/T*/advice-*.md`, for example `T2/advice-4-b.md:1`), their answers fed the repair instructions the list was rebuilt from, and I found no ruling that allows this.

issue: /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:35 "No job was given to two large models, and no helper ran on a large model" is false because of those Opus advisers (and `artifacts/retries/T6/approach-3.md:3` records six helpers on Sonnet, a mid-size model), so the sentence should be narrowed to the file-reading step and the broken plan rule needs a recorded ruling, since it cannot be undone.

issue: /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:1549 Requirement numbers from the pull request tool appear with no explanation (FR-10, R-210, R-212, J-13 here; FR-4 and R-51 at line 1169; FR-4.4 at line 1660; also "TFEP" at line 1439), against the plan's "every issue number or internal name is explained where it first appears"; the note in `artifacts/retries/T4/notes.md` calls this no breach, and I disagree.

issue: /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-git-protocol/refs/submodule.md:45 This line gives the person two ways on (unstage the change, or commit it first), fits the list's own definition and has no entry or ledger row, so "every place" at line 12 of the delivery file is known to be false (the plan does allow places nobody found, and the later search for this kind of place covered only the fourth task's 19 folders).

noted: /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T4/coordinator-order.md:1 The stop after the fourth task's fifth review, then a fix and a fresh review, is a path the implement protocol allows (`refs/qa.md:247`, `refs/ledger.md:160`), and that fresh review (`artifacts/t4-review-5-2-raw.md`) found all 14 earlier blocking findings resolved, all six criteria met and only two notes, so this sequence does not make the package unfit to archive.

noted: /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T1/prompt-1-1.md:1 The saved review prompts match the template outside the slots apart from trailing spaces, and each starts with its task's start commit.

noted: /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log:805 The session's safety hook refused the plan's status command that names the `.claude` folder, so a filtered plain `git status --short` stood in for it; my own call was refused too, and the plain status shows nothing changed there.

noted: /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:50 "From line 12 on" leaves out the condition on line 10 of the watch file.

noted: /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:632 Entry P-34 (confirming a research plan) omits the optional clarifying questions, but says nothing false.

noted: /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t2-read-b03.md:3 Nine reading records across the second and third tasks report one line more than the file has, though every real line is covered.

noted: /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:771 This row is filed under an entry that describes other lines, and the delivery file does not change either way.

noted: /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:235 The top-five reasons at lines 233 and 235 somewhat overstate the added help, but I found no false sentence in them.

noted: /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:58 The ranking rule names how often a place interrupts a person, but the groups do not use it; the text says the order by entry number is not an order of value.

noted: /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:98 The table says "all three kinds occur" where the entries say "may occur".

noted: /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:1696 The plan says the list "recommends and decides nothing" yet its sixth task requires this recommendation line, and the file follows the task.

I re-ran the package's check script (it passed), re-ran the three text searches, cross-checked the ledger, tables, reading records and saved prompts, and read the cited line of all 131 entries, the notes and the fifth-review records. I did not reread all 442 source files for missed places, could not verify which model the reading helpers ran on, did not read every review file in full and did not check issue 919 on GitHub; I also did not send this by team message, since the safety hook lists that as blocked here.
