# Argument audit: values given to jq on the command line (Task 5)

Linux refuses one command-line argument above 131,072 bytes ("Argument list too long"). This
audit lists every `--arg` and `--argjson` use in the four scripts of
`src/superclaude/skills/sc-release-testing-protocol/scripts/` (`common.sh`, `file-tests.sh`,
`promote.sh`, `record.sh`), the size class of the value, and what was decided. It starts from
`grep -n -- '--arg\|--argjson'` over that folder. Line numbers are those of the tree after
Tasks 2 to 4.

Size classes: **fixed** (a constant sentence), **short** (one login, id, sha, number, name or
flag value: tens of bytes), **bounded** (a list with a hard upper size), **grows** (grows with the
catalogue, the comments, the issues or the steps).

| Script:line | Option and value | Size class | Decision |
|---|---|---|---|
| common.sh:245 | `--arg me "$ME"` | short (login) | kept |
| common.sh:259 | `--arg me "$ME"` | short (login) | kept |
| common.sh:269 | `--arg m "<!-- sc:release-testing row=$1 parent=$P -->"` | short (marker line) | kept |
| common.sh:377 | `--arg id "$R_ID"` | short (row id) | kept |
| common.sh:377 | `--arg check "$R_CHECK"` | short (one check name) | kept |
| common.sh:377 | `--arg steps "$R_STEPS"` | short (a step file path) | kept |
| common.sh:378 | `--arg covers "$R_COVERS"` | short (one catalogue cell) | kept |
| common.sh:378 | `--arg paths "$R_PATHS"` | short (one catalogue cell) | kept |
| common.sh:378 | `--arg safety "$R_SAFETY"` | short (yes or no) | kept |
| common.sh:379 | `--arg cx`, `--arg prio`, `--arg runner`, `--arg tiers` | short (one word each) | kept |
| common.sh:380 | `--arg tests "$R_TESTS"` | short (one list of test names) | kept |
| common.sh:380 | `--rawfile crit <(printf '%s' "$crit")` | grows (the criteria text, one checkbox per step) | **moved to a file** (Task 4); was `--arg crit "$crit"` |
| common.sh:380 | `--arg login "$login"`, `--arg human "$R_HUMAN"` | short (login, 0 or 1) | kept |
| common.sh:401 | `--arg id "$id"` (the humans list goes in by stdin, `<<<"$humans"`) | short (row id) | kept |
| file-tests.sh:280 | `--arg repo "$R"` | short (owner/name) | kept |
| file-tests.sh:406 | `--arg repo "$R"` | short (owner/name) | kept |
| file-tests.sh:409-410 | `--slurpfile rows <(printf '%s' "$rows")`, `--slurpfile humans <(printf '%s' "$humans")` | grows (the catalogue rows) and bounded (human ids) | **moved to files** (Task 4); were `--argjson rows`, `--argjson humans` |
| file-tests.sh:410 | `--arg key "$key"` | short (a repository key) | kept |
| file-tests.sh:613 | `--arg t "$want"` | short (an issue type name) | kept |
| file-tests.sh:618 | `--arg l "$PARENT_LABEL"` | short (a label name) | kept |
| file-tests.sh:738 | `--arg f "$1"` | short (a field name) | kept |
| file-tests.sh:757 | `--arg me "$ME"` | short (login) | kept |
| file-tests.sh:833 | `--argjson p "$P"` | short (an issue number) | kept |
| file-tests.sh:866, 872, 894, 902 | `--argjson i "$i"` | short (an index) | kept |
| file-tests.sh:893 | `--argjson n "$num"` | short (an issue number) | kept |
| promote.sh:266 | `--argjson n "$PR"` | short (a PR number) | kept |
| promote.sh:267 | `--argjson n "$PR"` | short (a PR number) | kept |
| record.sh:277 | `--arg id "$ROW_ARG"` | short (row id) | kept |
| record.sh:386 | `--arg me "$PARENT_AUTHOR"` | short (login) | kept |
| record.sh:414 | `--arg id "$id"` | short (row id) | kept |
| record.sh:421 | `--arg p "$P"` | short (an issue number) | kept |
| record.sh:646 | `--arg h "$HEAD_SHA"` | short (40 hex) | kept |
| record.sh:662 | `--slurpfile subs "$WORK/subs.json"`, `--arg p "$P"` | grows (all row issue bodies, 156,408 bytes in the first rehearsal), short | **moved to a file** (Task 2); was `--argjson subs "$SUBS"` |
| record.sh:685 | `--arg id "$id"` | short (row id) | kept |
| record.sh:743 | `--arg h "$HEAD_SHA"` | short (40 hex) | kept |
| record.sh:824-825 | `--arg H "$HEAD_SHA"`, `--slurpfile rows`, `--slurpfile carry`, `--slurpfile w` | short, and three that grow (rows with parsed results, carry decisions, waivers) | **moved to files** (Task 3); were `--argjson rows`, `--argjson carry`, `--argjson w` |
| record.sh:833 | `--arg P`, `--arg H`, `--arg V` | short (issue number, sha, version) | kept |
| record.sh:833 | `--arg cap "$CAP_SENTENCE"` | fixed (one sentence) | kept |
| record.sh:833 | `--arg warns "$WARNS"` | bounded: at most one WARN line of up to 500 short hashes (about 4 KB) plus one fixed line, from `git log -n 500` in `read_fixes` | kept (cannot reach 131,072 bytes) |
| record.sh:857 | `--arg m "<!-- sc:release-testing record commit=$HEAD_SHA decision=$DECISION -->"` | short (marker line) | kept |

## Other ways a large value could become an argument

- `gh` calls: the scripts send every body with `--body-file` (`gh_comment` in `record.sh`,
  `gh issue create --body-file` in `file-tests.sh`), never `--body "<text>"`. The one `--body`
  in `promote.sh` (line 551) is inside a `printf` that prints a short command for the person
  to run, not a `gh` call of the script.
- The growing variables (`SUBS`, `ROWS_JSON`, `ROWSX`, `ROWSR`, `COMMENTS`, `CAND`, `CANDP`,
  `NEWEST`, `EXISTING`, `FIXES`, `STEP_TEXT`, `F`) are only ever given to jq as standard input
  (`<<<"$VAR"`), written to a file with `printf '%s'` (a shell builtin, no argument limit), or
  tested with `[ -n "$VAR" ]` (also a builtin). A search for `"$VAR"` outside `<<<` finds only
  those uses. `render_record "$F" ...` is a shell function call, not a program start.
- Result: no value that grows is still an argument, so no row above says "grows" next to "kept".
  The static test `test_no_growing_value_is_given_to_jq_as_an_argument` in
  `tests/skills/test_release_testing_record.py` keeps it that way.
