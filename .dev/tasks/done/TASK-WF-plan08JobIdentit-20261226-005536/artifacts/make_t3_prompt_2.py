"""Fill the closed reviewer template for the second review of Task 3 (after the one fix pass).

Same template logic as make_t3_prompt_1.py.
usage: make_t3_prompt_2.py  (run from the checkout root)
"""

import subprocess
from pathlib import Path

ROOT = Path.cwd()
PKG = ROOT / ".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536"
ART = PKG / "artifacts"
START = "29874800507b1832d5c25f3afcd96c1a0b8a2336"
QA = Path.home() / ".claude/skills/sc-implement-protocol/refs/qa.md"
SCRIPT = "src/superclaude/hooks/scripts/launch-job-identity.sh"
FILES = [SCRIPT, "tests/hooks/test_launch_job_identity.py", "tests/hooks/test_launch_job_identity_stdin.py"]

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
    "one test for it in the new file; (c) after the first review of this task the coordinator ordered the "
    "fix of its two findings, each with its test in the new file and seen to fail first."
)
constraints = "The section '## Constraints' of the same plan file. Read it in full."
diff = (
    "The start snapshot is the tree named by the start sha (taken after Task 2 was complete). The complete "
    f"output of git diff of that tree against the working files for {SCRIPT} and "
    f"tests/hooks/test_launch_job_identity.py is saved at {ART}/t3-diff-2.patch (read it in full; the live "
    f"script is {ROOT}/{SCRIPT}). The new untracked file of this task is "
    f"{ROOT}/tests/hooks/test_launch_job_identity_stdin.py (read it in full). Untracked files this task "
    "wrote, in the package folder: ./artifacts/t3-tests-2.log (the named test file run after the fix pass), "
    "./artifacts/t3-tests-stdin-2.log (ruff and the new test file after the fix pass), "
    "./artifacts/t3-fix-red.log (the new test file before the fix pass: the two new tests fail), "
    "./artifacts/t3-testfile-equal.txt with ./artifacts/t3-testfile-now.patch and ./artifacts/t1-diff.patch "
    "(the named test file compared with its state at the end of Task 1; not edited since), "
    "./artifacts/t3-stdin-before.txt (three scenarios of the new test file against the script before part "
    "08, against the script with the input check switched off, and against the script before the fix pass), "
    "and from before the fix pass ./artifacts/t3-tests.log and ./artifacts/t3-tests-stdin.log.\n"
    "Codegraph context: index_state=fresh checked_at=2026-12-26T01:03:00Z "
    f"worktree_root={ROOT} projectPath={ROOT}. call codegraph only when index_state: fresh, never to "
    "widen scope. Q2b ran on the Grep/Read floor (a shell script has no graph symbols): dependents of "
    "the script outside the diff are src/superclaude/hooks/hooks.json:160 (the launch line, unchanged), "
    "the plugin copy plugins/superclaude/hooks/scripts/launch-job-identity.sh (copied in Task 4, not in "
    "this task) and the tests that cut the Python text at the first here-document line "
    "(tests/hooks/test_launch_job_identity.py:1026 and :1124)."
)
delta = (
    "The previous reviewed tree is 8a00858544127c260d58083081b410b91bd20e6c. The complete output of git "
    f"diff of that tree against the working files for the three touched files is saved at {ART}/t3-delta-2.patch "
    "(read it in full)."
)
review = (ART / "retries/T3/review-1.md").read_text().splitlines()
prior = "\n".join(line for line in review if line.startswith(("F3.1 ", "F3.2 ")))
assert prior.count("\n") == 1, prior

PROBES = [
    ["grep", "-n", "-F", "-e", "${launch_hook_last//", "-e", "${#rest}", *FILES],
    ["grep", "-n", "-F", "-e", "8#$flags", "-e", "write-only", *FILES],
]
hits = []
for command in PROBES:
    out = subprocess.run(command, capture_output=True, text=True, cwd=ROOT).stdout
    hits += [":".join(line.split(":", 2)[:2]) for line in out.splitlines()]
recheck = ", ".join(hits) if hits else "no hit"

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
out = ART / "retries/T3/prompt-1-2.md"
out.write_text(START + "\n" + template)
print(out)
print("recheck:", recheck)
