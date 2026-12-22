a3749b497433f7581e399c27c402151ecda1c636
Review one task for spec compliance.

Task brief: Task 4 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1367/.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-220700/TASK-WF-remediationSourc-20261221-220700.md ("Task 4: Write the not-a-defect findings for notes 1 and 3"), with its acceptance criteria numbered T4.AC1 to T4.AC3 in source order. The "Summary" section of ./source.md in the same folder (/home/coder/workspaces/worktrees/IronClaude/issue-1367/.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-220700/source.md) is the named source of the verdicts.

Task text: Create `./artifacts/notes-1-and-3-not-defects.md` in this package. It states, for each of the two notes, the verdict "not a defect", the reason and the evidence, taken from the "Summary" section of `./source.md` and from the troubleshoot evidence it cites: note 1 (assumption markers): the first draft (commit 29619e1b3) had none, commit 49f944d2e (pull request 1343, merged 2026-12-14, before issue 1367 opened) added `ASSUMPTION:` to rows A and B of both revisions (record lines 43, 44, 172, 173), and row C needs none because each of its cells is labelled inference, cites F8 or F11, or is a paraphrase; note 3 (markdownlint and a second revision block): the pinned linter v0.38.0 passes the current page, the same page without its two MD024 comments fails with MD024 on the repeated headings, an unbracketed third block fails, and the same block between the disable and enable comments passes, so the page's local bracket is what makes it work and `.markdownlint.json` stays. Add a short "For the pull request body" paragraph of two to four sentences that a pull request description can reuse, and one line noting that CI does not run the Markdown linter (only the local pre-commit hook does), as a follow-up and not a change here. The ledger line for Task 4 (the package's `progress.md`) cites the lines of `./artifacts/notes-1-and-3-not-defects.md` that hold the verdict and reason of each note, and the "For the pull request body" paragraph of that file is the text the submit step puts in the pull request description (R1:M3).

Acceptance criteria:
- T4.AC1: `./artifacts/notes-1-and-3-not-defects.md` exists, has one section per note with the headings "Note 1" and "Note 3", and each section holds a verdict, a reason and at least two pieces of evidence (a commit id, a record line number, or a linter result).
- T4.AC2: The file names no repository other than the three the record itself names, and does not use the words fix, fixes, fixed, close, closes, closed, resolve, resolves or resolved in connection with issue 1367.
- T4.AC3: The file contains the "For the pull request body" paragraph and the CI follow-up line, and that paragraph says both hand-offs: the ledger line cites the file's verdict and reason lines, and the paragraph is the pull request description text (R1:M3).

Global constraints: The accepted decision (option C: no branch protection, nothing bought, moved or applied) stays unchanged. The record keeps its not-authorized sentence (record line 136) and its staleness line (record line 138) byte for byte, because the test pins them. Name no private or sibling repository in any file. Keep every `ASSUMPTION` and `UNVERIFIED` marker. Do not edit `.markdownlint.json`. Change only the two files named in Tasks 1 to 3 and the one evidence file named in Task 4. Do not touch `.claude/`. The new test cases are predictions from hand-tracing. If one fails on its first run, correct the case (its input or its `match=` text), never weaken the rule it tests.

Start sha: a3749b497433f7581e399c27c402151ecda1c636

Diff against the start snapshot: the task creates one new untracked file and changes nothing else (the record and the test file are unchanged since the start snapshot). The full contents of the new file are the diff: /home/coder/workspaces/worktrees/IronClaude/issue-1367/.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-220700/artifacts/notes-1-and-3-not-defects.md (31 lines; read it all).
Evidence log for the evidence-type criteria, produced by the executor in this task with commands over that file, the record and the repository history (marker lines, forbidden-word and name searches, heading and verdict and reason line numbers, the CI search, the pinned linter on the current page, the history of commits 29619e1b3 and 49f944d2e, and the four MD024 experiments on private copies of the record): /home/coder/workspaces/worktrees/IronClaude/issue-1367/.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-220700/artifacts/t4-checks.log (cite it as ./artifacts/t4-checks.log:<line>); you may re-check the live files yourself. The record is /home/coder/workspaces/worktrees/IronClaude/issue-1367/docs/developer-guide/private-repo-protection-decision.md.
Codegraph context: index_state: fresh; checked_at: 2026-12-21T22:10:07Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1367; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1367. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the task adds one Markdown file and changes no symbol.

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
