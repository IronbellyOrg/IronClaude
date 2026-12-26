"""Fill the closed reviewer template for the first review of Task 3.

Same template logic as make_review_prompt.py; the slot texts are long, so they live here.
usage: make_t3_prompt_1.py  (run from the checkout root)
"""

from pathlib import Path

ROOT = Path.cwd()
PKG = ROOT / ".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536"
ART = PKG / "artifacts"
START = "29874800507b1832d5c25f3afcd96c1a0b8a2336"
QA = Path.home() / ".claude/skills/sc-implement-protocol/refs/qa.md"
SCRIPT = "src/superclaude/hooks/scripts/launch-job-identity.sh"

brief = (
    f"Task 3 of the plan file {PKG}/TASK-WF-plan08JobIdentit-20261226-005536.md: the whole section "
    "that starts at the heading '## Task 3:' and ends before '## Phase 4'. Read it in full. Its AC ids "
    "are T3.AC1 to T3.AC6, the six bullets under 'Acceptance criteria:' in order. Paths in the task "
    f"that start with ./artifacts/ are relative to the package folder {PKG} (the retries folder inside "
    f"it stays forbidden). The checkout root is {ROOT}. Line numbers in the task and constraint text are "
    "those of the script before part 08 (commit ccba5a81e2fc932fa40c9007f8ddf827f978a0a9). Explicit "
    f"task instructions added after the plan: the coordinator's orders in {ART}/t2-coordinator-order.md "
    "(read it in full, the section 'Later orders' included). They order for this task: (a) the tests the "
    "coordinator ordered after Task 1 live in the new file tests/hooks/test_launch_job_identity_stdin.py, "
    "which the coordinator allowed as an extra file, and tests/hooks/test_launch_job_identity.py goes back "
    "to exactly its state at the end of Task 1; (b) the fast path also requires that the flags show "
    "standard input open for reading, and a write-only input ends with status 2 as before part 08, with "
    "one test for it in the new file."
)
constraints = "The section '## Constraints' of the same plan file. Read it in full."
diff = (
    "The start snapshot is the tree named by the start sha (taken after Task 2 was complete). The complete "
    f"output of git diff of that tree against the working files for {SCRIPT} and "
    f"tests/hooks/test_launch_job_identity.py is saved at {ART}/t3-diff.patch (read it in full; the live "
    f"script is {ROOT}/{SCRIPT}). The new untracked file of this task is "
    f"{ROOT}/tests/hooks/test_launch_job_identity_stdin.py (read it in full). Untracked files this task "
    "wrote, in the package folder: ./artifacts/t3-tests.log (the named test file run after the change), "
    "./artifacts/t3-tests-stdin.log (ruff and three runs of the new test file), "
    "./artifacts/t3-testfile-equal.txt with ./artifacts/t3-testfile-now.patch and ./artifacts/t1-diff.patch "
    "(the named test file compared with its state at the end of Task 1), ./artifacts/t3-stdin-before.txt "
    "(the three scenarios of the new test file against the script before part 08, against the current "
    "script with the input check switched off, and against the current script).\n"
    "Codegraph context: index_state=fresh checked_at=2026-12-26T01:03:00Z "
    f"worktree_root={ROOT} projectPath={ROOT}. call codegraph only when index_state: fresh, never to "
    "widen scope. Q2b ran on the Grep/Read floor (a shell script has no graph symbols): dependents of "
    "the script outside the diff are src/superclaude/hooks/hooks.json:160 (the launch line, unchanged), "
    "the plugin copy plugins/superclaude/hooks/scripts/launch-job-identity.sh (copied in Task 4, not in "
    "this task) and the tests that cut the Python text at the first here-document line "
    "(tests/hooks/test_launch_job_identity.py:1026 and :1124)."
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
out = ART / "retries/T3/prompt-1-1.md"
out.write_text(START + "\n" + template)
print(out)
