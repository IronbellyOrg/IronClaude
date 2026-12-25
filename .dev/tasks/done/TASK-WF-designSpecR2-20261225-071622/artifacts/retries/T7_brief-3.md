pick: advice-3-b.md; runner-up: advice-3-a.md; reason: 1 vs 0 review findings cited
## Task 7: Update COMMAND (options, flow, tool lists, examples, worker sentence)
Acceptance criteria:
T7.AC1: COMMAND holds none of the nine strings and no GLM model name (the two scans of COMMAND are in ENGINE-TEST); the option table has a `--force` row and no `--auggie-model` row, and every other option row is unchanged apart from the three reworded ones.
T7.AC2: The `mcp-servers` line of COMMAND reads `[litellm, codegraph]`, and ENGINE-TEST pins it together with the same line of SKILL.
T7.AC3: Worker mode still returns the report and the worker result file through `--unattended --report-dir`: every line of today's `## Unattended mode` section is still present byte for byte, with no posting, no repair offer, the nested impact result and "pushes, commits and stages nothing"; the worker rows of `tests/skills/test_worker_contract.py` (lines 1319-1335) pass.
T7.AC4: The option table of COMMAND and the options named in SKILL agree, checked by ENGINE-TEST, which also finds the new worker sentence.
T7.AC5: Start state: none, reads no runtime id at start: src/superclaude/commands/auggie-review.md:65
Steps:
1. Start from the reverted files. From the repository root, run `git apply --check` and then `git apply` on `/home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-071622/artifacts/retries/T7/attempt-2.diff`. This restores everything the review accepted. If it does not apply, make the same edits by hand, copying the text exactly. Do not reword anything outside steps 2 and 3.
2. In `src/superclaude/commands/auggie-review.md`, section `## Tool Coordination`, replace the whole line that starts `- **Bash (fixed commands only` with exactly this line. Add no program names, purposes or examples:
   ```text
   - **Bash**: Run only the commands that the `allowed-tools` line of the `sc:auggie-review-protocol` skill lists
   ```
   The skill supports this: it calls its commands "the only shell this skill runs" (`/home/coder/workspaces/worktrees/IronClaude/issue-1793/src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:80`).
3. In `tests/commands/test_auggie_review_engine.py`, delete the whole function `test_command_bash_bullet_names_every_other_allowed_command` and put this in its place. `ALLOWED_TOOLS` and `section` already exist in that file:
   ```python
   # The skill's `allowed-tools` line is the one list; the bullet repeats none of it.
   BASH_BULLET = (
       "- **Bash**: Run only the commands that the `allowed-tools` line of the "
       "`sc:auggie-review-protocol` skill lists"
   )


   def test_command_bash_bullet_only_points_at_the_skill_list():
       tools = section(COMMAND, "## Tool Coordination").splitlines()
       assert [ln for ln in tools if "Bash" in ln] == [BASH_BULLET]
       assert "Bash(" in ALLOWED_TOOLS
   ```
4. Run `uv run pytest tests/commands/test_auggie_review_engine.py tests/commands/test_auggie_review_remediation_chain.py tests/skills/test_codegraph_adoption.py tests/skills/test_worker_contract.py -v`. The only failures allowed are the two in `/home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-071622/artifacts/retries/T7/extras-2.log:28-29`, and their messages must name only skill lines. Do not fix them here, because Task 13 does. Leave `tests/commands/test_auggie_review_revagent.py` alone, because Task 12 updates it.
5. Compare the result with attempt 2. The only differences must be the one Bash bullet and the one replaced test with its constant. Edit nothing under `.claude/`, and do not touch the skill file.
differs-by: The Bash bullet names no program and gives no purpose; it only points to the skill's `allowed-tools` line. Attempt 1 summarised the list as `git` and `gh` only, and attempt 2 listed six more programs with a purpose. Do not use the reviewer's first suggested wording either: it gives `date` and `jq` a purpose, but the skill names those two only in its `allowed-tools` line (`/home/coder/workspaces/worktrees/IronClaude/issue-1793/src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:4`), so that claim has no support.
