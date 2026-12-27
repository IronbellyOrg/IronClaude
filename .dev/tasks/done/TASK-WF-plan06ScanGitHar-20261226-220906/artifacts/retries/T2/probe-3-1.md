ad6b65af77fa9d47132ebdd06e2c2541a7f9b3c4
# Family probe for review r3-1 of Task 2

## family: work-tree-setting-without-a-value-in-a-linked-worktree (F3.1)

Defect form: a `core.worktree` record without a value is kept apart from the records with a value, and a branch of the work tree rules tests only one of the two.

Search command (over the touched script):

    grep -n -E 'TREE_NO_VALUE|TREE_VALUES' src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh

before:

    299:BARE_SHARED='' BARE_OWN='' TREE_NO_VALUE=0 TREE_VALUES=()
    329:                if [ "$HAS_VALUE" -eq 1 ]; then TREE_VALUES+=("$VALUE"); else TREE_NO_VALUE=1; fi
    354:    [ "$TREE_NO_VALUE" -eq 0 ] || not_checked "$OTHER_TREE"
    362:    [ "$TREE_NO_VALUE" -eq 0 ] || not_checked "$OTHER_TREE"
    363:    for value in ${TREE_VALUES[@]+"${TREE_VALUES[@]}"}; do
    369:    [ "${#TREE_VALUES[@]}" -eq 0 ] || not_checked "$OTHER_TREE"

Sites of the family:

- the linked-worktree branch (`else` of `[ "$OWN" = "$COMMON" ]`): tests `TREE_VALUES` only (F3.1).

Not of the family: the bare branch and the ordinary-repository branch each test `TREE_NO_VALUE`.

Coupled sites:

- the three tests of `TREE_NO_VALUE` become one test placed before the bare branch, so every kind of repository gets it.
- tests: `UNCHECKED_OTHER` and `test_guarded_call_names_what_it_does_not_check` in `tests/unit/test_crash_recovery_bootstrap.py` get two failing-first cases with a plain-git control (the record in the shared `config`, and in `config.worktree`).

after:

    299:BARE_SHARED='' BARE_OWN='' TREE_NO_VALUE=0 TREE_VALUES=()
    329:                if [ "$HAS_VALUE" -eq 1 ]; then TREE_VALUES+=("$VALUE"); else TREE_NO_VALUE=1; fi
    353:[ "$TREE_NO_VALUE" -eq 0 ] || not_checked "$OTHER_TREE"
    360:    for value in ${TREE_VALUES[@]+"${TREE_VALUES[@]}"}; do
    366:    [ "${#TREE_VALUES[@]}" -eq 0 ] || not_checked "$OTHER_TREE"
