f9ae9e196adfee6b0f452b7f5476837ecc2798c3
family evidence-quotes: a behaviour the design uses has no quote in the task result
command: grep -n -E 'C[0-9]{2}|O[0-9]' .dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t2-result.md
5:"C02
6:"C03
7:"C08
8:"C11
9:"C14
10:"C16
11:"C17
12:"C19
13:"C20
coupled: t1-git-behaviour.md case list
family refusal-tests: a new allowlist shape with no refusal case
command: grep -n -E 'deinit|init|update-ref|rev-list|diff-index|cat-file|list-heads|hash-object|exclude' tests/worktree_cleanup/test_rules.py
643:        exclude = path.parent.parent / "main" / ".git" / "info" / "exclude"
644:        with exclude.open("a", encoding="utf-8") as handle:
1214:        ["git", "submodule", "deinit", "-f", ".dev"],
1215:        ["git", "submodule", "init", ".dev"],
1219:        ["git", "--git-dir=/w/reg", "-c", "core.worktree=.", "update-ref", "refs/heads/x", "a" * 40],
1220:        ["git", "--git-dir=/w/reg", "-c", "core.worktree=.", "update-ref", "-d", "refs/heads/x"],
1221:        ["git", "--git-dir=/w/reg", "-c", "core.worktree=/", "rev-list", "--all", "--reflog",
coupled: scripts/worktree_cleanup.py _NO_DEV, _MODULE_TAILS, _check_git_module, submodule and shadow branches
after:
5:"C02
6:"C03
7:"C08
8:"C09
9:"C11
10:"C12
11:"C14
12:"C16
13:"C17
14:"C19
15:"C20
16:"O1
16:"O3
1279:def test_near_misses_of_the_new_dev_shapes_are_refused(wc, never_run_runner, argv, cwd):
