"""Fill the closed reviewer template for the first review of Task 4.

Same template logic as make_t3_prompt_4.py.
usage: make_t4_prompt.py  (run from the checkout root)
"""

from pathlib import Path

ROOT = Path.cwd()
PKG = ROOT / ".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536"
ART = PKG / "artifacts"
START = "85151c908c1ad38783cb31671b4700c7f4789091"
QA = Path.home() / ".claude/skills/sc-implement-protocol/refs/qa.md"

brief = (
    f"Task 4 of the plan file {PKG}/TASK-WF-plan08JobIdentit-20261226-005536.md: the whole section "
    "that starts at the heading '## Task 4:' and runs to the end of the task (the last bullet under "
    "'Acceptance criteria:'). Read it in full. Its AC ids are T4.AC1 to T4.AC6, the six bullets under "
    "'Acceptance criteria:' in order. Paths in the task that start with ./artifacts/ are relative to the "
    f"package folder {PKG} (the retries folder inside it stays forbidden). The checkout root is {ROOT}. "
    "Explicit task instructions added after the plan: the coordinator's orders in "
    f"{ART}/t2-coordinator-order.md (read it in full, the section 'Later orders' included). They matter "
    "for this task in three ways: (a) the coordinator allowed one extra file, "
    "tests/hooks/test_launch_job_identity_stdin.py, so the changed files of the whole plan are the three "
    "files of the Constraints plus that file; (b) the worker's launch guard refuses the two test commands "
    "of tests/cli/test_install_hooks.py, so the coordinator ran them and ./artifacts/t4-run-note.md holds "
    "the coordinator's result as relayed, which you cannot rerun through the worker's guard but may rerun "
    "yourself if your session allows it; (c) the coordinator asked that the exit statuses of the three "
    "full-size timed events are compared before and after, and that the report says what the fast path "
    "costs."
)
constraints = "The section '## Constraints' of the same plan file. Read it in full."
diff = (
    "The start snapshot is the tree named by the start sha (taken after Task 3 was complete). The complete "
    "output of git diff of that tree against the working file for the one product file of this task, "
    f"plugins/superclaude/hooks/scripts/launch-job-identity.sh, is saved at {ART}/t4-diff.patch (read it "
    "in full). Untracked files this task wrote, in the package folder: ./artifacts/t4-sync.log, "
    "./artifacts/t4-acceptance.log (the acceptance set, the speed test, then the extra test file with its "
    "lint), ./artifacts/t4-run-note.md, ./artifacts/t4-timing.md, ./artifacts/t4-status.txt (git status, "
    "the cmp of the two script files, their modes) and ./artifacts/t4-coordinator-commands.md. The script "
    "before this plan is the one at HEAD: git show HEAD:src/superclaude/hooks/scripts/launch-job-identity.sh.\n"
    "Codegraph context: index_state=fresh checked_at=2026-12-26T01:03:00Z "
    f"worktree_root={ROOT} projectPath={ROOT}. call codegraph only when index_state: fresh, never to "
    "widen scope. Q2b ran on the Grep/Read floor (a shell script has no graph symbols): dependents of "
    "the plugin copy outside the diff are the plugin equality test in tests/cli/test_install_hooks.py "
    "(test_launch_identity_script_is_packaged_listed_executable_and_mirrored) and the plugin's hook "
    "list; neither is changed."
)

section = QA.read_text().split("## Subagent prompt (when not inline)", 1)[1]
template = section.split("```\n", 2)[1]
assert template.startswith("Review one task for spec compliance."), template[:60]
slots = {
    "{task_brief}": brief,
    "{global_constraints}": constraints,
    "{start_sha}": START,
    "{diff}": diff,
    "{delta_diff}": "",
    "{prior_findings}": "",
    "{recheck_list}": "",
}
for key, value in slots.items():
    assert template.count(key) == 1, key
    template = template.replace(key, value)
out = ART / "retries/T4/prompt-1-1.md"
out.write_text(START + "\n" + template)
(ART / "t4-review-prompt-1.txt").write_text(template)
print(out)
