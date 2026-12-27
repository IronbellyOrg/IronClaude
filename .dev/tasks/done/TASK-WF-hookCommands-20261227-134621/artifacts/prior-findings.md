review: 2 of 4

Review of TASK-WF-hookCommands-20261227-134329 by one reflect-reviewer (Sonnet). Verdict: FAIL. F1 to F6 of the first review resolved.
finding_counts: blocking 2, label_high 0, medium 4, note 0

B1 Blocking (Decision): a creation can be listed as a scored change, because a newly added file also differs from the first parent (Task 2). Fix: scored means the hook exists in both the commit and its first parent and the content differs; the acceptance criterion says a creation is in the pilot list only.
B2 Blocking (Decision): the named-command patterns miss `python3`, `pip3` (block-bare-python.sh:4-5,134) and `superclaude`, `ydotool`, `disableAllHooks`, `.gitconfig`, `.git/config`, `.config/git`, `.config/superclaude`, `hooks/pre-push` (launch-level-guard.sh:609-610,956,965) (Task 1). Fix: add them to the patterns; test that `python3 x.py`, `pip3 install x` and `superclaude install` are taken when more than 40 ordinary commands exist.
M1 Medium: the `&` pattern of the detached hook also matches `&&`, `2>&1`, `&>` (Task 1). Fix: a lone `&` only.
M2 Medium: the placeholder rule eats `< in >` (Task 1). Fix: no space right after `<` or before `>`.
M3 Medium: the hand-added guide command is in an allowed table and would be excluded (Task 1). Fix: hand-added commands are exempt from exclusion.
M4 Medium: only pilot cases are timed (Task 3). Fix: PLAN.md estimates each scored case from its command count and the pilot's time per run, without a scored run.
