"""Fill the closed reviewer template for the operator review of Task 2 after its halt.

Same template logic as make_review_prompt.py; the slot texts are long, so they live here.
usage: make_t2_prompt_3.py  (run from the checkout root)
"""

from pathlib import Path

ROOT = Path.cwd()
PKG = ROOT / ".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536"
ART = PKG / "artifacts"
START = "ccba5a81e2fc932fa40c9007f8ddf827f978a0a9"
QA = Path.home() / ".claude/skills/sc-implement-protocol/refs/qa.md"
SCRIPT = "src/superclaude/hooks/scripts/launch-job-identity.sh"


def finding(path, fid):
    for line in (ART / "retries/T2" / path).read_text().splitlines():
        if line.startswith(fid + " sev="):
            return line
    raise SystemExit(f"{fid} not found in {path}")


brief = (
    f"Task 2 of the plan file {PKG}/TASK-WF-plan08JobIdentit-20261226-005536.md: the whole section "
    "that starts at the heading '## Task 2:' and ends before '## Phase 3'. Read it in full. Its AC ids "
    "are T2.AC1 to T2.AC5, the five bullets under 'Acceptance criteria:' in order. Paths in the task "
    f"that start with ./artifacts/ are relative to the package folder {PKG} (the retries folder inside "
    f"it stays forbidden). The checkout root is {ROOT}. Line numbers in the task text are those of the "
    "script at the start sha. Explicit task instruction added after the plan: the coordinator's order in "
    f"{ART}/t2-coordinator-order.md (read it in full). It orders one more fix of this task with four "
    "conditions and two more tests, added at the end of tests/hooks/test_launch_job_identity.py "
    "(the two functions whose names start with test_p08_input_); where that order and the plan text "
    "about adding tests only in Task 1 differ, the order is the later instruction."
)
constraints = "The section '## Constraints' of the same plan file. Read it in full."
diff = (
    f"The complete output of git diff against the start sha for {SCRIPT} is saved at "
    f"{ART}/t2-diff-4.patch (read it in full; the live file is {ROOT}/{SCRIPT}). The test file "
    "tests/hooks/test_launch_job_identity.py was changed by Task 1 (already reviewed) up to the line "
    "that reads 'assert not (job.root / \"requests\").exists()' at the end of "
    "test_p08_missing_uv_over_the_read_limit_still_blocks; everything after that line is new in this "
    "task (read it in the live file). Untracked files this task wrote, in the package folder: "
    "./artifacts/t2-fix-red.log (the two new tests run before the fix), ./artifacts/t2-tests-2.log "
    "(the whole test file run after the fix), ./artifacts/t2-coordinator-order.md; "
    "./artifacts/t1-red.log is the Task 1 run it is compared with.\n"
    "Codegraph context: index_state=fresh checked_at=2026-12-26T01:03:00Z "
    f"worktree_root={ROOT} projectPath={ROOT}. call codegraph only when index_state: fresh, never to "
    "widen scope. Q2b ran on the Grep/Read floor (a shell script has no graph symbols): dependents of "
    "the script outside the diff are src/superclaude/hooks/hooks.json:160 (the launch line, unchanged), "
    "the plugin copy plugins/superclaude/hooks/scripts/launch-job-identity.sh (copied in Task 4, not in "
    "this task) and the tests that cut the Python text at the first here-document line "
    "(tests/hooks/test_launch_job_identity.py:1026 and :1124)."
)
delta = (ART / "t2-delta-3.txt").read_text().rstrip("\n")
prior = "\n".join(
    [
        finding("review-1.md", "F2.1"),
        finding("repair-2-1.md", "F2.3"),
        finding("review-2.md", "F2.4"),
    ]
)
recheck = f"{SCRIPT}:62, :65, :66, :67, :69, :71, :78, :91, :92, :95, :100, :101, :102, :103, :104, :642, :643"

section = QA.read_text().split("## Subagent prompt (when not inline)", 1)[1]
template = section.split("```\n", 2)[1]
assert template.startswith("Review one task for spec compliance."), template[:60]
slots = {
    "{task_brief}": brief,
    "{global_constraints}": constraints,
    "{start_sha}": START,
    "{diff}": diff,
    "{delta_diff}": delta,
    "{prior_findings}": prior,
    "{recheck_list}": recheck,
}
for key, value in slots.items():
    assert template.count(key) == 1, key
    template = template.replace(key, value)
out = ART / "retries/T2/prompt-2-3.md"
out.write_text(START + "\n" + template)
print(out)
