pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 9: Reword the "always staged" rule for a submodule

Acceptance criteria:
- Both rule files carry the owner's chosen wording, quoted in `./artifacts/owner-answers.md`, and every site in `./artifacts/t9-rule-sites.md` agrees with it: a site the wording changes carries the new text, and a site it keeps is marked unchanged. Each installed site is also marked as reading true for a plain `.dev` folder and for a submodule (R2:M14).
- `./artifacts/t9-rule-sites.md` lists every test file that pins the rule, what it pins and whether it was changed.
- `uv run pytest tests/core/test_project_claude_md_absolute_rules.py tests/skills/test_implement_unattended.py tests/skills/test_worker_contract.py tests/unit/test_shadow_results_rules.py -v` passes, together with any further pinning test file the list names.
- `make verify-sync` passes.
- Start state: none, launch path unchanged: CLAUDE.md:35

Steps:
1. Restore all of attempt 2's changes, then make only the edits below.

2. `src/superclaude/core/WORKER-CONTRACT.md` line 43: delete ` (and, where `.dev` is a submodule, commit its records inside `.dev` and push them to the `.dev` branch of the same name)`. The line is then identical to the task's start.

3. Same file, line 45: replace `(where `.dev` is a submodule, `git -C .dev add -- tasks`, committed inside `.dev`)` with:
   > (where `.dev` is a submodule: `git -C .dev add -- tasks`, then a commit inside `.dev` on a branch named like its own feature branch)

4. Same file, line 46: replace the whole added sentence (from `Where `.dev` is a submodule, that staging is` to `merges the `.dev` branch.`) with:
   > Where `.dev` is a submodule, that staging is `git -C .dev add tasks`, and the coordinator commits the `.dev` records of a worker that has neither that grant nor the `full-submit` go. No grant or level in this contract covers a push of the `.dev` repository: the end-of-Task commit never pushes, the `full-submit` push go covers only its own feature branch of the code repository, and in a launched session the launch-level guard refuses `git -C .dev push`. So the coordinator pushes and merges the `.dev` branch of every worker under this contract, as the Git and GitHub ownership rules (section 4) allow.

   Keep attempt 2's change to line 332.

5. `src/superclaude/core/CLAUDE.md` line 37: replace the sentence that starts `Where `.dev` is a submodule, a worker whose permission` and ends `merges that branch.` with:
   > Where `.dev` is a submodule, a worker commits its records there, on a branch named like its own feature branch, only when its permission covers a commit, and pushes that branch only when its permission covers that push and no guard refuses it; the coordinator does whichever of the two the worker may not, and merges that branch, under its own push and merge rules.

6. `CLAUDE.md`: replace attempt 2's added line with this one. It is 121 bytes, the same as before, so the file stays at 18846.
   > Submodule `.dev`: `git -C .dev add tasks`; workers push branch named like theirs if allowed, else coordinator; it merges.

7. Recompute the section hash and put it in `_DEV_TASKS_RULE` in `tests/core/test_project_claude_md_absolute_rules.py`. Keep attempt 2's comment above it.
   ```
   uv run python -c "import hashlib,pathlib;t=pathlib.Path('CLAUDE.md').read_text(encoding='utf-8');h='## ABSOLUTE RULE: \`.dev/tasks/\` Is Always Staged';print(hashlib.sha256(t[t.index(h):].split('\n## ',1)[0].encode()).hexdigest())"
   ```

8. `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` line 54: keep the pinned sentence `The worker's normal commit and pull request carry the file.` and add directly after it:
   > Where `.dev` is a submodule they do not: the file belongs to the `.dev` repository and travels on its branch.

9. `artifacts/owner-answers.md`, the last paragraph of the Task 9 section: replace the two quoted wordings with the exact text of steps 5 and 6. Add:
   > The pick's push is conditional on the worker's permission. No level of the worker contract covers a `.dev` push, so under that contract the coordinator pushes and merges. No permission is added.

10. `artifacts/t9-rule-sites.md`:
    - Replace the row for `WORKER-CONTRACT.md:43` with `unchanged: no .dev push added, no permission widened | true | true`.
    - Add `refs/watch.md:54` as changed, true in both cases.
    - Add these as unchanged and true in both cases, under a line saying they state who may commit or push:

      | File | Lines |
      |---|---|
      | `WORKER-CONTRACT.md` | 23, 85, 330-331, 533-538 |
      | `cli/issue_pipeline/templates/worker-brief.txt` | 30, 32 |
      | `sc-issue-protocol/templates/launch-prompt.md` | 44, 50-57 |
      | `core/HOW-WE-WORK.md` | 427, 431 |
      | `commands/issue.md` | 44 |
      | `hooks/scripts/launch-level-guard.sh` | 49-54, 897-918 |
      | `hooks/scripts/launch-level-pre-push.sh` | 888-892 |

    - In the test table, add `tests/skills/test_coordinator_shadow_step.py`: pins the `watch.md` sentence, unchanged.

11. Run `make sync-dev` and `make verify-sync`, then:
    ```
    uv run pytest tests/core/test_project_claude_md_absolute_rules.py tests/skills/test_implement_unattended.py tests/skills/test_worker_contract.py tests/unit/test_shadow_results_rules.py tests/skills/test_coordinator_shadow_step.py tests/issue_pipeline/test_brief.py tests/skills/test_issue_protocol.py tests/skills/test_scripts_folder_index.py tests/skills/test_api_error_recovery_run.py -q
    ```
    Then `git add .dev/tasks`.

differs-by: No worker gets a `.dev` push permission it does not already have. Under the worker contract the coordinator pushes `.dev`, so the existing "pushes only its own feature branch" sentences stay untouched and true.
