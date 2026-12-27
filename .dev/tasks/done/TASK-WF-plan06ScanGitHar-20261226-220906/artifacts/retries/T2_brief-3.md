pick: advice-3-c.md; runner-up: none; reason: critique adviser
## Task 2: Add the guarded call with its tests
Acceptance criteria:
- `./artifacts/t2-fail.md` shows the seven new tests failing before the script exists; `./artifacts/t2-test.md` shows them and the whole of `tests/unit/test_crash_recovery_bootstrap.py`, `tests/unit/test_cli_install.py` and `tests/skills/test_worker_contract.py` passing after it.
- `src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh` is executable, passes `bash -n`, and every behaviour bullet above is met as written; nothing in it reads or links a settings file of the repository other than through `git config --file`, and no git command is started before the private folder exists.
- Refuses at least what today's code refuses for the same repository: a repository of another user, a settings file that cannot be read, an unknown repository format, a filter that today's check finds, a path that git does not treat as inside a work tree. Each ends without an answer, and each case other than "no repository here" is named on stderr.
- The scan and the helper prompt are not changed by this task.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:16
Steps:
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
differs-by: The search for the repository has three outcomes instead of two (git stops and the script can follow; git certainly goes on; unsure), and it never goes up a folder on "unsure".
