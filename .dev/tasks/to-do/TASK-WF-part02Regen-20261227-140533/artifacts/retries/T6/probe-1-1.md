eebe6e67a71c8f881ff3e2352ee869fa11c37e88
family restore-recipe-submodule: a command that gives a deleted file back and does not work with a submodule
command: grep -rn -E 'git (-C .dev )?show' src/superclaude/cli/dev_archive docs/developer-guide/dev-archive.md
src/superclaude/cli/dev_archive/clean.py:58:    "`git show <commit>:<path>` returns a deleted file.\n\n"
docs/developer-guide/dev-archive.md:87:- To give a deleted file back, run `git show` in the `.dev` repository, with the path without `.dev/`: `git -C .dev show <commit>:runs/r1/out.log > .dev/runs/r1/out.log`.
docs/developer-guide/dev-archive.md:106:git show <commit>:.dev/runs/r1/out.log > .dev/runs/r1/out.log
after:
src/superclaude/cli/dev_archive/clean.py:58:    "`git show <commit>:<path>` returns a deleted file.\n\n"
src/superclaude/cli/dev_archive/clean.py:64:    "`git show <commit>:<path>` returns a deleted file.",
src/superclaude/cli/dev_archive/clean.py:65:    "`git -C .dev show <commit>:<path without .dev/>` returns a deleted file.",
docs/developer-guide/dev-archive.md:87:- To give a deleted file back, run `git show` in the `.dev` repository, with the path without `.dev/`: `git -C .dev show <commit>:runs/r1/out.log > .dev/runs/r1/out.log`.
docs/developer-guide/dev-archive.md:106:git show <commit>:.dev/runs/r1/out.log > .dev/runs/r1/out.log
docs/developer-guide/dev-archive.md:113:git -C .dev show <commit>:runs/r1/out.log > .dev/runs/r1/out.log
