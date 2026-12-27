model: claude-opus-5-6 family: claude rung: top launch: sonnet
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Not missed: it is marked met (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:6). The 1999 passing tests still let four blocking faults through (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/extras-2.md:8). | Write the tests first again, with the cases in step 1. |
| T2.AC2 | Only the last `core.worktree` value was compared (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:19). The refusal of a linked `HEAD` also fires in plain folders where git searches on (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:21). | Compare every value. Judge a linked `HEAD` only where `objects` and `refs` exist. |
| T2.AC3 | The implementer assumed a `HEAD` test narrower than git's could only refuse more (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/attempt-2.md:5). But a "no" sends the search up a folder, so the script answers about another repository (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:14). A `commondir` link to nowhere counted as absent (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:12). | One shared test with three answers: yes, no, unsure. Unsure ends as "not checked". |
| T2.AC4 | Not missed: it is marked met (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:9). | Leave the scan and the helper prompt unchanged. |
| T2.AC5 | Not missed: it is a start-state line with nothing to deliver (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:10). | None. |

differs-by: The search for the repository has three outcomes instead of two (git stops and the script can follow; git certainly goes on; unsure), and it never goes up a folder on "unsure".

steps:
1. Write the tests first, under the same seven test names: all of attempt 2's, including the earlier fixes and both coordinator additions, plus the cases below. Record the failing run in `t2-fail.md` before the script exists. In each new case, ask plain git first. Put each hand-made folder shape inside an outer repository with one untracked file, so a wrong walk upwards shows in the output.
   - `commondir` as a link to nowhere, in three places: a `.git` folder (reason `the .git folder names another git folder`), the folder a `.git` file names, and a bare-shaped subfolder (both `the .git entry names no git folder`).
   - `HEAD` written as `ref:refs/heads/main`, with a tab after `ref:`, as a commit id plus a space plus `junk`, as an upper-case commit id, and with a NUL byte inside. All give "not checked".
   - A subfolder holding only a link named `HEAD` answers like plain git.
   - Settings: `config` names another folder, `config.worktree` names the top folder, and `extensions.worktreeConfig` is not set.
   - Settings: `bare = maybe` followed by `bare = false`, expecting `the repository's settings cannot be read`.
   - A `.git` file with a correct `gitdir:` line followed by more than 1 MiB of line ends.
2. Build the script as in attempt 2, but replace `head_ok` and `linked_head` with one function:
```bash
# V=yes: git stops here and this check can follow. V=no: git goes on. V=unsure: git may
# stop here, so never search past it. SHARED: the folder that holds objects and refs.
verdict() {
    local LC_ALL=C head=$1/HEAD strict=0 rest nul
    V=no SHARED=$1
    if [ ! -L "$head" ]; then
        first_line "$head" || return 0
        if IFS= read -r -d '' nul <"$head"; then
            :   # a NUL byte: bash and git would read different text
        elif [[ $LINE =~ ^'ref: refs/'. || $LINE =~ ^([0-9a-f]{40}|[0-9a-f]{64})$ ]]; then
            strict=1
        else
            rest=${LINE#ref:}
            rest=${rest#"${rest%%[![:space:]]*}"}
            [[ $LINE == ref:* && ( -z $rest || $rest == refs/* ) || $LINE =~ ^[0-9a-fA-F]{40} ]] || return 0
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
3. Use it in all three places.
   - A `.git` folder: first, any `commondir` entry (`-e` or `-L`) gives `the .git folder names another git folder`. Then unsure is "not checked", yes is the repository, and no sets the passed-a-bad-entry flag and searches on.
   - The folder a `.git` file names: only yes passes, and the shared folder is `SHARED`.
   - The folder itself: unsure is "not checked", yes is the bare or inside-a-git-folder case, and no goes up.
4. File reads:
   - In `only_line`, after the regular-file check, also fail on a NUL byte (`! IFS= read -r -d '' _ <"$1" || return 1`), because bash silently drops it.
   - Before reading a `.git` file, give "not checked" when `wc -c` says it is over 1048576 bytes. I recall git refusing such a file. If the plain-git run answers instead, drop this check and its case.
5. Settings:
   - Collect every `core.worktree` value in a list. In an ordinary repository each one must resolve to the top folder. In a linked worktree any one is refused. The no-value rule stays.
   - Do not add a rule against repeated keys. I recall `git config --get` with `--type` rejecting an earlier bad value too, and the `bare = maybe` then `false` case checks this. If that case gets an answer, the script refuses less than plain git, so reject the bad value before going on.
6. Run the three test files into `t2-test.md`, run `bash -n`, and set mode 755. Ask the coordinator before a full test run.
7. Say in the pull request text that a few unusual `HEAD` spellings give "not checked" where the plan's wording would search further up. This refuses more, never less, and is one of the two fixes the reviewer offered. I ran no code: the function is untested, and any git behaviour that review 2 did not probe comes from memory, so the plain-git runs decide.

Note to the parent: I also tried to send this with SendMessage, and the session's launch-level guard blocked it. This reply is the only copy.
