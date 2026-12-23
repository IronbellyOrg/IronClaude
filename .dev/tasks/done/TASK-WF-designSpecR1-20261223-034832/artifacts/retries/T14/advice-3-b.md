model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path on this install

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T14.AC1 | The criterion was met (`review-2.md:5-5`). The attempt failed only on the rule about new text: the comment added with the planner fix cites a requirement id (`review-2.md:9-9`, `attempt-2.diff:191-193`, plugin copy `attempt-2.diff:39-41`). | Keep the planner code and tests. Reword that comment without the id in both copies of `vcs_plan.py`. |
| T14.AC2 | The criterion was met (`review-2.md:6-6`, test at `attempt-2.diff:422-427`). It fell with the same finding (`review-2.md:9-9`). | None beyond copying the parse test back. |
| T14.AC3 | The criterion was met (`review-2.md:7-7`). It fell with the same finding (`review-2.md:9-9`). The attempt also appended new sentences to an old line that holds "(FR-065)", so that id shows up on an added line too (`attempt-2.diff:300-301`, plugin copy `attempt-2.diff:148-149`). The reviewer did not report this. | Leave the old line as it was at the start and put the new sentences in their own bullet, in both copies of `commit-step.md`. |

differs-by: No added line carries a requirement id: the planner comment gives its reason in words only, and the new retry sentences get their own bullet, so the existing "(FR-065)" line is not touched.

steps:
1. From `/home/coder/workspaces/worktrees/IronClaude/issue-1591`, with the files back at the task's start snapshot, restore these six files with `git show 44bb99e27f7211159b3c33ca01f669d15c57a889:<path> > <path>`:
   - `src/superclaude/skills/sc-git-protocol/SKILL.md`
   - `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py`
   - `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md`
   - `plugins/superclaude/skills/sc-git-protocol/SKILL.md`
   - `tests/skills/test_implement_commit_rules.py`
   - `tests/vcs/test_stage_plan_bulky_evidence.py`
2. In `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py`, function `_stage_inputs`, find the comment that starts "Staged, then moved away before any commit held it". Delete only ` (FR-132)`, so its last sentence reads "Package files are never compared with the reviewed tree, so leaving it out skips no check." Change no code, and leave the older FR-132 mentions elsewhere in the file alone.
3. In `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md`, section "Reading the verify result", find the bullet that starts "A later flagged run retries only when reconcile names `retry` (FR-065)". Cut the text after "only the owner choices settle it." so the line equals the start snapshot again. The existing test needs that line's "(FR-065)" text (`tests/skills/test_implement_commit_rules.py:484-484`).
4. Directly below that line, add this bullet: "- `bulky-evidence` is retried like `hook-rewrite-evidence` (no product re-review while the product paths match the accepted tree); `bulky-evidence-cited` is never retried." The wording is unchanged, so the new wording test still matches.
5. Copy `vcs_plan.py` and `commit-step.md` byte for byte to the same paths under `plugins/superclaude/skills/`. Confirm with `cmp` that all three source and plugin pairs are identical (the third is the git skill's `SKILL.md`).
6. Check every added line against the Constraints sentence about new text. Take `git diff <start sha> -- <the eight files>` and keep the lines that start with `+`.
   - `grep -nE '^\+.*\b[A-Z]+-[0-9]+'` must print nothing (requirement ids).
   - `grep -nE '^\+[[:space:]]*[0-9]+[.)] '` must print nothing (numbered lines).
   - `grep -nE '^\+.*(/home/|TASK-WF-)'` must print nothing (absolute paths and package-folder prefixes).
   - Then read the added lines once by eye. If anything breaks the rule, reword it and repeat this step.
7. Run `make sync-dev`, then `make verify-sync`. Stage nothing under `.claude/`.
8. Run `uv run pytest tests/vcs tests/skills/test_implement_commit_rules.py tests/skills/test_implement_commit_option.py tests/skills/test_worker_contract.py`, then `make lint`. All must pass.

Not checked: I had read-only tools, so I ran no tests and did not open the files stored in commit `44bb99e27`; I relied on `attempt-2.diff` for their content.
Skipped: the earlier minor note that the general refusal rule in `commit-step.md` still says to stop at once. It is not blocking, so these steps leave it as it is.
