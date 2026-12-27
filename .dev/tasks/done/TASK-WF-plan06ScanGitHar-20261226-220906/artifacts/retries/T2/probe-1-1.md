ad6b65af77fa9d47132ebdd06e2c2541a7f9b3c4
# Family probe for review r1-1 of Task 2

## family: reads-git-files-looser-than-git (F1.1, F1.2, F1.3)

Defect form: the script reads only the first line (or the first two lines) of a file that git reads whole, or reads it through a link that git does not accept, so a file that git rejects is accepted.

Search command (over the touched script):

    grep -n -E 'first_line|read -r' src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh

before:

    96:first_line() {
    99:    IFS= read -r LINE <"$1" 2>/dev/null || [ -n "$LINE" ]
    103:    first_line "$1" || return 1
    109:    first_line "$1" && [ -n "$LINE" ] || return 1
    116:IFS=: read -r -a named <<<"${GIT_CEILING_DIRECTORIES-}"
    150:            IFS= read -r line1 || [ -n "$line1" ] || line1=''
    151:            IFS= read -r line2 || line2=${line2-}
    234:    while IFS= read -r -d '' record; do

Sites of the family:

- line 103, `head_ok`: reads `HEAD` through a link (F1.2). Used at lines 138, 157 and 167.
- line 109, `folder_named_by`: first line of `commondir` only (F1.3). Used at lines 159 and 170.
- lines 150 to 154: the `.git` file, first two lines only (F1.1).

Not of the family: line 116 reads an environment value, line 234 reads the NUL-ended records that git prints.

Coupled sites:

- line 138 (a `.git` folder), line 157 (the folder a `.git` file names) and line 167 (the folder itself) call `head_ok`; a `HEAD` that is a link must end as "not checked" at all three, never as "search further up", because git accepts some linked `HEAD` files and a search further up could answer for another repository.
- line 170: a `commondir` file that fails the read makes the folder "not a git folder here" and the search goes further up, as git's own search does; that stays.
- The private copy of `HEAD` (the `cp` after the private folder is made) follows a link; after the fix no linked `HEAD` reaches it.
- tests: `UNCHECKED_OTHER` and `test_guarded_call_names_what_it_does_not_check` in `tests/unit/test_crash_recovery_bootstrap.py` get one failing-first case per finding, each with a plain-git control.

after:

    96:first_line() {
    99:    IFS= read -r LINE <"$1" 2>/dev/null || [ -n "$LINE" ]
    108:        IFS= read -r LINE || [ -n "$LINE" ] || return 1
    109:        while IFS= read -r rest || [ -n "$rest" ]; do
    118:    first_line "$1" || return 1
    136:IFS=: read -r -a named <<<"${GIT_CEILING_DIRECTORIES-}"
    251:    while IFS= read -r -d '' record; do
