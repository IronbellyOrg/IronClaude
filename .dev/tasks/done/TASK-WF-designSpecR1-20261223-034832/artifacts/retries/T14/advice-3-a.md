model: claude-opus-5-5 family: claude rung: top launch: opus

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T14.AC1 | The criterion was met (review-2.md:5-5). The attempt failed only because a new comment in `vcs_plan.py`, beside the code that lets the retry commit, carries the requirement id FR-132 (review-2.md:9-9, attempt-2.diff:191-193; plugin copy attempt-2.diff:39-41). | Keep the code and the tests. Remove `(FR-132)` from that comment in both copies of the script. |
| T14.AC2 | The criterion was met (review-2.md:6-6) by the parse test (attempt-2.diff:422-427). The same scope finding blocked the attempt (review-2.md:9-9). | None. Carry the parse test over unchanged. |
| T14.AC3 | The criterion was met (review-2.md:7-7). The same scope finding blocked the attempt (review-2.md:9-9). The retry sentences were also appended to an old bullet that already holds FR-065, so that id shows up in an added line (attempt-2.diff:300-301; plugin copy attempt-2.diff:148-149). No reviewer flagged this. | Restore the old bullet exactly and put the new sentences in their own bullet, in both copies of `commit-step.md`. The pinned test fragment (attempt-2.diff:333-333) still matches. |

differs-by: No added line carries a requirement id: the new comment drops its id, and the new retry wording gets its own bullet instead of rewriting an old line that holds one.

steps:
1. From the task's start snapshot, restore these eight files with `git show 44bb99e27f7211159b3c33ca01f669d15c57a889:<path>`. Then confirm that their diff against the start snapshot matches `attempt-2.diff`. If it does not match, stop and report.
   - `src/superclaude/skills/sc-git-protocol/SKILL.md`
   - `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py`
   - `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md`
   - the copies of those three files under `plugins/superclaude/skills/`
   - `tests/skills/test_implement_commit_rules.py`
   - `tests/vcs/test_stage_plan_bulky_evidence.py`
2. In `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py`, function `_stage_inputs`, change the last line of the new comment to `# are never compared with the reviewed tree, so leaving it out skips no check.` Change no code. Leave the ids in older comments alone.
3. In `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md`, section "Reading the verify result", make the bullet that starts "A later flagged run retries only when reconcile names `retry` (FR-065)" identical to the start snapshot again. It ends at "only the owner choices settle it." Directly below it, add this bullet: ``- `bulky-evidence` is retried like `hook-rewrite-evidence` (no product re-review while the product paths match the accepted tree); `bulky-evidence-cited` is never retried.``
4. Copy both changed files byte for byte to their paths under `plugins/superclaude/skills/`, and compare each pair with `cmp`. Run `make sync-dev`, then `make verify-sync`. Stage nothing under `.claude/`.
5. Diff the eight files against the start snapshot (not `HEAD`) and read every added line against the Constraints sentence about new text. Fix any hit in both copies and repeat step 4.
   - Requirement ids: search added lines for `(FR|NFR|REQ|DD|WC|AC)-?[0-9]`. Expect no hits. The `T1:` in the parse test is a ledger line, not a requirement id.
   - Numbered lines: search for `^\+[[:space:]]*[0-9]+[.)] `. Expect no hits.
   - Absolute paths and package-folder prefixes: check by reading. Expect none. `/sc:implement` is a command name, not a path.
6. Run `uv run pytest tests/vcs/ tests/skills/test_implement_commit_rules.py tests/skills/test_implement_commit_option.py tests/skills/test_worker_contract.py`, then `make lint`. All must pass.

Not checked: I had read-only file tools, so I ran no tests and could not confirm that commit 44bb99e27f7211159b3c33ca01f669d15c57a889 exists or matches the diff; step 1 covers that.
Smaller option: step 2 alone clears the open finding. Step 3 is there so a later reviewer cannot raise the same rule against the rewritten FR-065 line.
