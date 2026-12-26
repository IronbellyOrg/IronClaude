Final review of one finished implementation package, before it is archived. You are an independent reviewer; you did not produce this work.

Do not trust the implementer's report.

Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
Package root (the `./artifacts/` tokens of the ledger resolve against it): /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-063300

Read these in full, from disk, as they are now:

- The plan (5 tasks, with its `## Constraints` section): /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-063300/TASK-WF-plan07SmallGuard-20261226-063300.md
- The ledger: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-063300/progress.md
- Every delivery file the archive helper lists for this package:
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/CHANGELOG.md (the entry for issue 1766, part 07, under `## [Unreleased]`)
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/init_lite.py
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_agents.py
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_codegraph.py
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_templates.py
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/test_init_lite.py
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/test_install_codegraph.py
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/test_install_keep.py
- The package's evidence files under `./artifacts/` (t1-failing.md, t1-all.md, t2-tests.md, t2-byhand.md, t3-tests.md, t4-tests.md, t4-passing.md, t4-dependents-collect.md, t4-dependents.md, t4-ruff-check.md, t4-ruff-format.md, the helper files run.sh and t2-byhand.sh) and `./artifacts/codegraph.md`. Each evidence file is a Markdown summary written by `superclaude evidence capture`; its first line is the command and its `result:` line the outcome.
- Every file in `./artifacts/retries/T1/` to `./artifacts/retries/T5/`: the saved reviewer prompt `prompt-1-1.md` of every task, the `q0-head` files, and the three notes files (`T1/notes.md`, `T4/notes.md`, `T5/notes.md`). Every task passed its first review; there was no fix pass, no repair, no `superseded-prompts/` folder and no `retry` record in the ledger.

The whole change is uncommitted in the working tree: `git diff HEAD -- src tests CHANGELOG.md` shows the tracked files; no product file is new.

What to do:

1. For every task T1 to T5, verify each of its acceptance criteria against the real current files and the evidence files, not against the ledger's own evidence tokens. A per-task `evidence=` line number is a pointer recorded when that task was reviewed, and a later task can move it, so a moved line number alone is never `issues`. The `- Start state: ...` bullet at the end of the acceptance criteria of Tasks 2 to 4 is that task's last acceptance criterion. Task 1's criteria ask for runs that fail on the unchanged code (`./artifacts/t1-failing.md`, `./artifacts/t1-all.md`); those summaries show failures on purpose.
2. Check every item of the plan's `## Constraints` against the end state. Items that describe the commit or the pull request describe later steps that have not happened yet; mark them `not yet due`, not violated.
3. Apply the FINAL derived test to the notes files: a notes entry whose four answers are all `no` is cited `noted` and is not an unmet criterion; a notes entry with a confirmed `yes` is `issues` even when its line labels it minor. For that test, a finding is blocking only when one of these is confirmed with an anchor you Read back in the current files: output an acceptance criterion requires is absent or contradicts its text; a claim in delivered text or code is false against live source; code or a recipe this work added writes, changes mode of or deletes tracked or production data, mutates state outside the declared outputs, or exposes a secret; or the change violates a quoted plan constraint or explicit task instruction.
4. Saved prompts: line 1 of every `prompt-<k>-<j>.md` must be that task's start sha (the `T<id>: start sha=` value in the ledger). Compare the lines after that header and outside the slots with the reviewer template in /home/coder/.claude/skills/sc-implement-protocol/refs/qa.md (section "## Subagent prompt (when not inline)", the fenced block that starts `Review one task for spec compliance.`). The slots are: the task brief, the AC ids, the global constraints, the start sha, the diff text (which here includes a note on untracked files), the codegraph context block with the dependents line, the delta diff, the earlier findings and the saved-probe line. A difference only in blank lines or trailing whitespace is a note (cite it `noted`); any changed, added, removed or reordered non-blank template line is `issues`. How the prompts were delivered: each reviewer was started with one sentence telling it to read `./artifacts/review-briefs/T<id>-r<k>-<j>.md`, a byte-for-byte copy of the saved prompt without its first line (see `./artifacts/review-briefs/README.md`); check that each copy equals its saved prompt, and report the delivery method as a note if you judge it one.
5. Return `issues` when an acceptance criterion is unmet at the end state, when no evidence for it can be found in the current files or evidence files, when a later change contradicts it, when a `## Constraints` item is violated, or when an evidence file cited on a task's latest `complete` line shows a failure at its outcome line (other than the two Task 1 files named above). Never mark an unmet criterion as met. Do not rewrite per-task verdicts and do not review code quality beyond the above.

Read files with the Read and Grep tools; you may run `git diff`, `git status` and `grep`. Run no test. Never run the installer, `install-skill`, `update`, `init-lite` or `doctor`, never run the helper scripts under `./artifacts/`, use no network, and change no file.

Codegraph context
index_state: fresh
checked_at: 2026-12-26T06:46:28Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope

Your final message is the whole result, in this form:

- First line: `FINAL: pass` or `FINAL: issues`.
- Then one line per acceptance criterion of every task: `T<id>.AC<k> met|unmet <path:line>` (repository-relative paths, or `./artifacts/<file>:<line>` for an evidence file), with one short reason for any `unmet`.
- Then one line per `## Constraints` item: kept, violated or not yet due, with a `path:line`.
- Then the notes entries (`noted` or `issues`), the saved-prompt comparison result per task, and anything you could not check.
