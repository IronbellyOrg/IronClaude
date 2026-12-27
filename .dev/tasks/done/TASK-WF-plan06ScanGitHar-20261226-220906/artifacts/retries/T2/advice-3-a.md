model: claude-opus-5-6 family: claude rung: top launch: sonnet
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Not missed: review 2 marks it met (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:6). The passing run did not show the four open faults (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/extras-2.md:8). | Keep tests first, and add the cases in step 1. |
| T2.AC2 | The last `core.worktree` value overwrites the earlier ones (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:19). The fix pass added a link refusal that also stops plain folders where git goes on searching (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:21). | Compare every value. Look at `objects` and `refs` before judging a linked `HEAD`. |
| T2.AC3 | The shell's yes/no tests for a git folder differ from git's own. A link to nowhere named `commondir` counts as absent (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:12). A `HEAD` that git accepts counts as "no", so the search goes up and answers about another repository (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:14). Attempt 1 had the same kind of fault in three other places (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-1.md:17). | One shared test with three answers: yes, no, unsure. Unsure means "not checked". |
| T2.AC4 | Not missed: review 2 marks it met (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:9). | Leave the scan and the helper prompt unchanged. |
| T2.AC5 | Not missed: it is a start-state line with nothing to deliver (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:10). | None. |

differs-by: The search for the repository gets three answers instead of two. It walks past a folder only when git certainly would too; if git might stop there and the script cannot follow it exactly, the call ends with "not checked". The same test serves all three places (a `.git` folder, the folder a `.git` file names, and the folder itself).

steps:
1. Write the tests first: all of attempt 2's, including the earlier fixes and both coordinator additions, plus the cases below. Record the failing run in `t2-fail.md` before the script exists. Where real git is asked as a control, assert what it does.
   - `commondir` as a link to nowhere, in three places: a `.git` folder (reason `the .git folder names another git folder`), the folder a `.git` file names, and a bare-shaped folder inside a work tree (both `the .git entry names no git folder`).
   - A nested bare-shaped folder with `HEAD` = `ref:refs/heads/main`.
   - A nested repository with `HEAD` = a commit id, a space and `junk`; one with `ref:refs/heads/main`; one with a tab after `ref:`; one with an upper-case commit id. All give "not checked". For each, run plain git first. The upper-case case rests on my memory of git's source and is not verified.
   - A `.git/HEAD` holding a NUL byte (`b"r\0ef: refs/heads/main\n"`), with no repository above. The shell's `read` silently drops NUL bytes. No review found this one, so confirm it with plain git.
   - `core.worktree` naming another folder in `config`, the top folder in `config.worktree`, and `extensions.worktreeConfig` not set. Control: `rev-parse --is-inside-work-tree` does not print `true`.
   - In the "finds the repository as git does" test: a subfolder holding only a link named `HEAD` answers like plain git.
2. Build the script as in attempt 2, but delete `head_ok` and `linked_head` and use one function:
```bash
# V: yes (git stops here and this check can follow), no (git goes on), unsure (git may
# stop here: never search past it). SHARED: the folder that holds objects and refs.
verdict() {
    local LC_ALL=C head=$1/HEAD strict=0 rest nul
    V=no SHARED=$1
    if [ ! -L "$head" ]; then
        first_line "$head" || return 0
        if IFS= read -r -d '' nul <"$head"; then :      # holds a NUL byte: unsure
        elif [[ $LINE =~ ^'ref: refs/'. || $LINE =~ ^([0-9a-f]{40}|[0-9a-f]{64})$ ]]; then strict=1
        else
            rest=${LINE#ref:}; rest=${rest#"${rest%%[![:space:]]*}"}
            [[ $LINE == ref:* && ( -z $rest || $rest == refs/* ) ]] ||
                [[ $LINE =~ ^[0-9a-fA-F]{40} ]] || return 0
        fi
    fi
    if [ -e "$1/commondir" ] || [ -L "$1/commondir" ]; then
        SHARED=$(folder_named_by "$1/commondir" "$1") || { V=unsure; return 0; }
    fi
    [ -x "$SHARED/objects" ] && [ -x "$SHARED/refs" ] || return 0
    V=unsure
    if [ "$strict" -eq 1 ] && [ -d "$SHARED/objects" ] && [ -d "$SHARED/refs" ]; then V=yes; fi
}
```
3. Use it in the three places:
   - **`.git` folder:** first, any `commondir` entry (`-e` or `-L`) gives "the .git folder names another git folder". Then unsure gives "not checked", yes is the repository, and no marks a bad entry and the search goes on.
   - **Folder named by a `.git` file:** only yes passes, and the shared folder is `SHARED`.
   - **The folder itself:** unsure gives "not checked", yes is the bare or inside-git-folder case, and no goes up.
4. In `only_line`, also fail on a NUL byte: `! IFS= read -r -d '' _ <"$1" || return 1`. Keep the rule that nothing but line ends may follow the first line.
5. Settings: collect every `core.worktree` value (`TREE_VALUES+=("$VALUE")`). In an ordinary repository, each one must resolve to the top folder. In a linked worktree, any one is refused. The no-value rule stays.
6. Run the three test files into `t2-test.md`, check `bash -n` and the executable bit, and leave the scan and the helper prompt untouched. Ask the coordinator before any full test run.
7. Tell the coordinator, and say in the pull request text, that a few unusual `HEAD` spellings now give "not checked" where the plan's wording would search further up. This refuses more than the plan's walk, never less, and is what review 2 itself suggests for that finding. I ran no code, so the function above is untested.
