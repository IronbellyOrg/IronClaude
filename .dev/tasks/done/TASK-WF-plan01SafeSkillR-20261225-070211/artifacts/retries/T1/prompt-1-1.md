cc7e676e016d5aab67cfc7a73114dfe1b84b15bc
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-070211/TASK-WF-plan01SafeSkillR-20261225-070211.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 1: Write the safety tests and record that they fail on today's code

Create `tests/cli/test_install_skill_safety.py` with the twelve tests of the source's "Failing-first tests" table and one interrupt test (B3). Run it once against the unchanged code and save the output.

Every test builds its own folders under pytest's `tmp_path`, sets `HOME` and `CLAUDE_CONFIG_DIR` to a folder under `tmp_path` with `monkeypatch.setenv` before it imports or calls the code under test, and always passes `target_path` (or `--target`) inside that temporary home. A helper takes a snapshot of every file under the temporary home (relative path, link target or bytes) so "unchanged" is one comparison; files are put in the home before the first snapshot, and the copy, swap and put-back tests call with `force=True` on an installed old skill (M1).

The tests, by name:

- `test_force_with_an_unsafe_name_changes_nothing`: parametrized over `..`, `.`, the empty name, `../hooks`, the full path of a scratch folder under `tmp_path` that holds a `SKILL.md`, and `sc-recommend/`; `../x` is a guard case. It calls `install_skill_command(name, target, force=True)` and asserts the result equals `(False, f"Skill '{name}' not found")` and the snapshot is unchanged.
- `test_install_skill_command_line_refuses_dot_dot`: runs `install-skill .. --force --target <tmp skills folder>` through `click.testing.CliRunner` on `superclaude.cli.main.main`; asserts exit code 1 and an unchanged snapshot.
- `test_failed_copy_keeps_the_installed_skill`: replaces `shutil.copytree` as seen by `superclaude.cli.install_skill` with a function that writes one file into the destination and then raises `OSError`; asserts a failure result, the old skill's bytes unchanged, and no entry named `.install-*` left in the target folder.
- `test_failed_swap_puts_the_old_skill_back`: makes the rename of the new copy into place raise; asserts the old skill is back at its place with its old bytes and the result is a failure.
- `test_failed_put_back_keeps_and_names_the_old_copy`: makes the put-back rename raise too; asserts the old copy still exists on disk and the message contains its path.
- `test_interrupted_swap_keeps_the_old_skill` (B3): parametrized over the first rename (its stand-in does the real rename, then raises `KeyboardInterrupt`) and the second rename (raises `KeyboardInterrupt`); calls with `force=True` inside `pytest.raises(KeyboardInterrupt)` and asserts the old skill is at its place with its old bytes. A third case (the second rename raises `KeyboardInterrupt` and the put-back rename raises `OSError`) asserts instead that the old copy is still at `<temp>/old` and that standard error holds that path (R1:F1).
- `test_linked_skill_is_refused_and_its_target_untouched`: the installed skill is a link to a folder; with `force=True` the result is a failure whose message contains `is a link or a file, not a folder` (B1), and link and folder are unchanged.
- `test_dangling_skill_link_is_refused`: parametrized over `force` true and false, and over `install_skill_command` and `install_all_skills`; asserts a failure that contains `is a link or a file, not a folder` (B1), the link unchanged, and nothing created at the link's target.
- `test_plain_file_at_the_skill_place_is_refused`: with `force=True` the result is a failure and the file keeps its bytes.
- `test_forced_run_continues_past_a_linked_skill`: `install_all_skills(target_path=..., force=True)` with one shipped skill pre-installed as a link; asserts the result is `False`, the message names that skill as failed, and another shipped skill is installed.
- `test_every_skill_failing_is_a_failure`: with `install_skill_command` (as imported into `superclaude.cli.install_skills`) replaced by a function that always fails and `list_available_skills` replaced to return several names, then exactly one name; asserts `False` and that the message names each skill.
- `test_empty_shipped_list_is_a_failure`: with `list_available_skills` replaced to return an empty list; asserts `False` and "no skills found in the package" in the message.
- `test_skill_served_by_a_command_is_kept_and_named`: with `_has_corresponding_command` replaced to return true for one name and a folder of that name present in the target; asserts the folder is still on disk and the message contains `rm -r` and the folder's path.

Acceptance criteria:
- `tests/cli/test_install_skill_safety.py` exists and holds the thirteen test functions named above (B3); no test reads or writes outside `tmp_path`, and none uses the network.
- `./artifacts/t1-failing.log` holds the output of `uv run pytest tests/cli/test_install_skill_safety.py -q` on the code before Tasks 2 to 4, and shows failures for the failing-first cases; the `../x` guard case may pass.
- `tests/unit/test_cli_install.py` is unchanged (`git diff --stat` does not list it).

AC ids:
T1.AC1 = `tests/cli/test_install_skill_safety.py` exists and holds the thirteen test functions named above (B3); no test reads or writes outside `tmp_path`, and none uses the network.
T1.AC2 = `./artifacts/t1-failing.log` holds the output of `uv run pytest tests/cli/test_install_skill_safety.py -q` on the code before Tasks 2 to 4, and shows failures for the failing-first cases; the `../x` guard case may pass.
T1.AC3 = `tests/unit/test_cli_install.py` is unchanged (`git diff --stat` does not list it).
Global constraints: - Scope is three delivery files plus the changelog: `src/superclaude/cli/install_skill.py`, `src/superclaude/cli/install_skills.py`, new `tests/cli/test_install_skill_safety.py`, and `CHANGELOG.md`. `tests/unit/test_cli_install.py` is not edited (other open issues name it). `src/superclaude/cli/main.py` is not edited.
- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. Never run `superclaude install` on this machine at all. Every test and every by-hand run passes a target under a temporary folder and sets `HOME` (and `CLAUDE_CONFIG_DIR`) to a temporary folder first.
- No test uses the network, Docker or the real `claude` program.
- The by-hand command with the name `..` and `--force` is run only on the fixed code (after Task 2) and only with the throwaway home of the source's "Acceptance checks" section.
- Lines 91-95 of `src/superclaude/cli/install_skill.py` (the fallback to a `skills/` folder at the repository root) belong to issue 1787 and stay as they are.
- No lasting backup of a skill folder is kept, and files a user added inside a shipped skill folder are still lost on `--force`, as documented today (`docs/user-guide/flags.md:358`, `docs/getting-started/upgrading.md:68`).
- While building, run only the affected test files. The full test run happens once, before the commit, and belongs to the executor's regression gate, not to a task.
- Evidence a task owns goes under `./artifacts/` in this package. `.dev/tasks/` is staged with the change.
- For whoever commits this work (B2): fetch and merge `origin/integration` before each commit, between tasks and never while a task is open. If git refuses the merge because of uncommitted changes, commit first and merge at once; never use `git stash`. The regression gate's full test run is made on the merged tree. The Task 5 changelog entry is committed last, and after the merge it is checked to be still one entry under `## [Unreleased]` with no conflict marker.
- For whoever opens the pull request (M3): paste the failing lines of `./artifacts/t1-failing.log` into it, and close sub-issue 1799 with those lines, the passing run (`./artifacts/t4-passing.log`) and the by-hand results (`./artifacts/t2-by-hand.log`, `./artifacts/t3-by-hand.log`).
Start sha: cc7e676e016d5aab67cfc7a73114dfe1b84b15bc
Diff against the start snapshot: The task changed no tracked file. `git diff <start sha>` is empty for every tracked path, and `tests/unit/test_cli_install.py` is not listed by `git diff --stat`. The task added two untracked files, which are the whole increment; Read each in full from the repository root:
- tests/cli/test_install_skill_safety.py (new file, the thirteen test functions)
- .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-070211/artifacts/t1-failing.log (new file, the saved pytest output on the unchanged code; cite it as ./artifacts/t1-failing.log:<line>)
The unchanged code under test is src/superclaude/cli/install_skill.py and src/superclaude/cli/install_skills.py (read-only context).

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:09:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: none (the task changes no symbol; it only adds a test file).
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
