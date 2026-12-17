persona: refactorer
model_class: opus
model: claude-gw-tier1a
reviewer_model_self_report: claude-gw-tier1a (Claude, Anthropic)

## Verdict
needs-changes: two acceptance checks, in Tasks 7 and 1, cannot be met as written.

## Findings
- R3-F1, Blocking (Decision; Task 7's check that only the allowed file changed). `git diff --name-only origin/integration` only covers tracked files. The record is a new file and no task stages or commits it, so the check cannot list it, and it misses any other untracked file. Citation: TASK-WF-implementIssue10-20261202-103232.md:130; source.md:26. Fix: `git add` the record and `.dev/tasks`, then `git diff --cached --name-only origin/integration`; or `git status --short --untracked-files=all` and name each path it may show.
- R3-F2, Blocking (Decision; Task 1's last acceptance check). Task 1 starts with `git fetch origin`, which can add or move remote-tracking refs; the check requires `git branch -a` to be "the same before and after the capture" and never says whether "before" means before the fetch. Citation: TASK-WF-implementIssue10-20261202-103232.md:35, :42. Fix: narrow the check: the four named worktrees stay absent, no local branch ref changes, the "before" snapshot is taken after the fetch.
- R3-F3, Medium. Task 6 says to rebase onto `origin/integration` and to run on the fresh `origin/integration` if 951 or 953 merged, but names no `git fetch`; the re-read order is ambiguous. Citation: TASK-WF-implementIssue10-20261202-103232.md:114; source.md:17. Fix: order the steps: `gh pr view` for 951 and 953, `git fetch origin`, rebase, then the five commands.
- R3-F4, Medium. The record header uses Task 1's integration hash (Task 2); Task 6 may run the gate on a newer commit and Task 7 never reconciles them. Citation: TASK-WF-implementIssue10-20261202-103232.md:55, :114, :126; source.md:7. Fix: Task 7 re-reads `git rev-parse origin/integration` and corrects the header or says in one line that capture and gate used different commits.
- R3-F5, Medium. The states of the nine chain pull requests are read once, in Task 1; Tasks 5 and 7 write "waiting for pull request N" from that reading and only 951 and 953 are re-read (Task 6). Citation: TASK-WF-implementIssue10-20261202-103232.md:96, :114, :126. Fix: before the Status line, Task 7 re-reads the nine states with `gh pr view N --repo IronbellyOrg/IronClaude --json state` and updates changed rows.
- R3-F6, Note. Task 2's acceptance says "Exactly the 13 hashes of the range" while Task 1 allows the range to differ. Citation: TASK-WF-implementIssue10-20261202-103232.md:39, :60. Fix: "exactly the hashes in the captured range (13 expected)".
- R3-F7, Note. The constraints list the read-only evidence commands but omit `git fetch` and `git rev-parse`, which Tasks 1 and 6 use. Citation: TASK-WF-implementIssue10-20261202-103232.md:20, :35.

## Coverage check
Tasks 1 to 7 run in a straight line; every append follows the task that creates the file. No task deletes a worktree or branch (Task 6's rebase deletes nothing), none posts on any issue, every `gh` call passes `--repo IronbellyOrg/IronClaude`, `make lint` runs `uv run ruff check .` without `--fix` (Makefile:48-50). Done-when items map to Tasks 2, 3, 4, 6 and 7; the "only the allowed file" check is broken (R3-F1). Not checked: RP-1 section 4 and the files in `.dev/issues/1011/`.

confidence: 0.8
