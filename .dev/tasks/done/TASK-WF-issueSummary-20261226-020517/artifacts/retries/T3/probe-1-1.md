f7aae43e67c1cf9fe2267a20f5890ccbd6da0a0c
family: duplicate-branch-create
defect form: two steps of one recipe create the same branch name, so the second create fails.
command: grep -n -F -e 'git checkout -b' -e 'Name the branch as' docs/developer-guide/contributing-code.md
before:
182:   git checkout -b <login>/issue-<N>-<words>
185:   Name the branch as [`HOW-WE-WORK.md`](../../src/superclaude/core/HOW-WE-WORK.md), section "Worktrees and branches", says.
190:   git checkout -b <login>/issue-<N>-<words>
after:
186:   Name the branch as [`HOW-WE-WORK.md`](../../src/superclaude/core/HOW-WE-WORK.md), section "Worktrees and branches", says.
189:   git checkout -b <login>/issue-<N>-<words>
coupled sites: line 182 (the create in step 1, removed), line 185 (the naming sentence, moved under the heading of step 2, the one step that creates the branch), line 190 (the create in step 2, kept). `CLAUDE.md`, `documentation-index.md` and both `RULES.md` hold no `git checkout -b` line any more.
