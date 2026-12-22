# Task 4: probe results and the fallbacks every later task follows

Host: git 2.47.3 (/usr/bin/git), bash 5.2.37. Probe module: `tests/hooks/test_launch_level_pre_push_probes.py`.
Probe 2 of the source (version 4 hook publishes a force-added file) is carried by Task 6 and is not in this table.

Pytest summary line of the probe module after the corrections (`uv run pytest tests/hooks/test_launch_level_pre_push_probes.py -q`):

```
============================== 20 passed in 1.41s ==============================
```

Before the corrections the module ran 17 tests: 14 passed, 3 failed (probes 11, 12, 15). The 20 tests now are the 17 probes plus three supplements (`test_probe_12_supplement_literal_pathspecs_per_command`, `test_probe_12_supplement_rule_files_without_glob_on_ls_tree`, `test_probe_15_supplement_colon_names_with_dot_slash_prefix`). `ruff format --check` and `ruff check` on the module are clean.

## Table

"First run" is the result against the source's expectation. A FAIL row's test now asserts the real behaviour and keeps the old expectation in its message.

| # | Probe | First run | Fallback every later task must follow |
|---|---|---|---|
| 1 | probe_git_path_and_discovery | pass | none: `env -i /usr/bin/git -C <linked worktree top>` works |
| 3 | probe_parent_dir_patterns | pass | none: `check-ignore --no-index` reports `secrets/token.txt` and `logs/a.txt` with nothing on disk; no leading-directory feeding |
| 4 | probe_procsub_wait_mapfile | pass | none: `exec {fd}< <(...)`, `$!`, `mapfile -d ''`, `wait "$pid"` give the child's status and the full list (also over 64 KiB) |
| 5 | probe_combined_diff_filter_a | pass | none: `log -c --no-renames --diff-filter=A` lists the evil-merge add only |
| 6 | probe_log_z_empty_records | pass | none: `log -z --format=` leaves no empty record between commits; `check-ignore` with an empty path exits 128, so still drop empty records |
| 7 | probe_check_ignore_exit_codes | pass | none: 0 ignored, 1 none, 128 fatal (path outside the repository), empty stdin exits 1 with no output |
| 8 | probe_diff_u0_shape | pass | none: letters M/D/A, `-b` and `+!keep.env` and `+c` hunk lines, binary shows "Binary files ... differ" |
| 9 | probe_untracked_rules_listing | pass | none: `ls-files -z -o --exclude-standard -- ':(glob)**/.gitignore'` (no flag) omits `.codegraph/.gitignore` and lists `sub/.gitignore` |
| 10 | probe_lower_precedence_cannot_unignore | pass | none |
| 11 | probe_grafts_and_replace | FAIL | see F11 |
| 12 | probe_glob_magic_with_literal_pathspecs | FAIL | see F12 (it also settles runner and P2) |
| 13 | probe_lazy_fetch_env | pass | none: `GIT_NO_LAZY_FETCH=1` stops the fetch of a missing blob |
| 14 | probe_seconds_import | pass | none needed: bash -p imports `SECONDS=-100000` from the environment, so the stage's `SECONDS=0` is required in practice |
| 15 | probe_symlink_submodule_candidates | FAIL (2 of 3 parts) | see F15 |
| 16 | probe_apply_intent_to_add_ignored | pass | none: `git apply -N` stages an empty intent-to-add `.env`; `git commit -a` records its content |
| 17 | probe_ls_tree_exact_entry | pass | none: lists exactly the named blob; a directory pathspec lists blobs below it, never a `tree` entry (the hook still checks name and type) |
| 18 | probe_cat_file_batch_check_missing | pass | none: prints `<oid> missing`, exit 0 |

## Fallbacks (one rule per failing probe)

**F12 (Task 10 runner, Task 11 P2 to P4, Task 12 P6).** Under `--literal-pathspecs` the `:(glob)**/.gitignore` pathspec matches nothing: diff, log and `ls-files -o` exit 0 with an empty list, silently (a fail-open if the flag stayed on). Without the flag diff, log and `ls-files -o` list the right files; `git ls-tree` without the flag rejects `:(glob)` magic outright (exit 128), and with the flag it exits 0 with an empty list (also silent), so it cannot list rule files either way.
- Task 10: the runner `l2_git` does NOT carry `--literal-pathspecs`. Remove it from the runner command line of source section 4. The only call that passes candidate names as pathspecs is the P6 allowance `ls-tree`; it passes the flag itself as the first argument after the runner's `-C "$L2_WT"`: `l2_git --literal-pathspecs ls-tree -r -z "$oid" -- "${chunk[@]}"` (this exact shape is tested). Every other call runs without it. Tests must prove the constant-glob calls run without the flag.
- Task 11 P3 and P4: keep the constant glob pathspec on `diff --raw`, `diff -U0`, `log --name-only` and `ls-files -z -o --exclude-standard`, without the flag.
- Task 11 P2 (rule files of a tip): do not use `ls-tree ... ':(glob)...'`. Use `diff --raw -z --no-abbrev --no-renames <empty tree> <tip> -- ':(glob)**/.gitignore'`, no flag. The empty tree id comes from one `hash-object -t tree --stdin </dev/null` call (right for SHA-1 and SHA-256; never hardcode it). Records are `:<oldmode> <newmode> <oldoid> <newoid> A` NUL `<path>` NUL with full-length ids. Refuse `L2-IGNORE-RULES` when a mode is not 100644 or 100755 (a symlinked rule file shows 120000), and compare each `<newoid>` with the `hash-object --no-filters -- <paths>` output in the same order (proved equal for SHA-1 and SHA-256, 7 nested rule files including `:c/`, a space and a newline in names). Decoys `x.gitignore`, `a/not.gitignore`, `a/.gitignore.bak`, `.gitignorex` and a directory named `.gitignore` are not listed.
- Equivalent but not chosen: `ls-tree -r -z <tip>` (records `<mode> <type> <oid>` TAB name) filtered in bash to name `.gitignore` or `*/.gitignore`. It gives the same names and ids (proved), but a full listing of a whole tree is unbounded (it grows with the repository; for this repository's HEAD it is megabytes), which breaks the hook's bounded-memory design. Use it only if the diff form is unavailable.

**F11 (Task 10 and Task 11 gate).** `GIT_NO_REPLACE_OBJECTS=1` ignores `refs/replace/` (log shows the real history; a push sends the real object and no replace ref) but does NOT disable `info/grafts`: the grafted log is `[c3, c1]` with or without it.
- Refuse a governed push when `<git-common-dir>/info/grafts` exists (test with `-e`), before the object and path stages, with code `L2-PATHS-UNKNOWN`. The source names no why for this; use the new why `history grafts present` (my wording, add it to the refusal table and to the tests of Task 9).
- Find the directory with `l2_git rev-parse --git-common-dir`: it prints a path relative to `-C` in a main worktree (`.git`) and an absolute path in a linked worktree; join with `$L2_WT/` when it does not start with `/`. A linked worktree does apply the common directory's grafts (proved), so the worktree's own git directory is the wrong place to look.
- Observed alternative, NOT adopted: `GIT_GRAFT_FILE=/dev/null` in the runner environment makes grafts inert (log `[c3, c2, c1]`). Adopting it instead of the refusal is a design change for the owner; do not mix both.
- Keep `GIT_NO_REPLACE_OBJECTS=1` in the runner.

**F15 (Task 9 byte tests, Task 10 runner, Task 12 P6 and its tests).**
- `check-ignore` rejects `--literal-pathspecs` (exit 128, `pathspec magic not supported by this command: 'literal'`) even for a plain name, and also rejects `GIT_LITERAL_PATHSPECS=1`. The runner of source section 4 would refuse every governed push; F12 removes the flag from the default runner, so `check-ignore` never gets it.
- Without the flag a name that starts with `:` is read as a pathspec, not literally: `:weird.key` is parsed as `weird.key` (the `:` is eaten), so a file that git ignores through a rule `:*.key` is reported NOT ignored (exit 1; an under-block); `:(top)zz.key` the same; `:!x.log` is fatal (exit 128). `:weird.log` and `:(top)a.log` only look literal because `*.log` and `a.log` also match the stripped name.
- Rule for Task 12: feed every candidate to `check-ignore --no-index --stdin -z` as `./<path>`. The printed record is `./<path>`; strip exactly one leading `./` to get the path back (git forbids a `.` component, so this is unambiguous). Proved: with the prefix all four colon cases give exit 0 and the full original name; an anchored rule (`/anch.txt`), a directory rule (`secrets/`) and a nested rule file (`sub/.gitignore`) match as before, and an unignored path still gives exit 1. Ask git itself: `status --ignored` lists `:weird.key` as ignored. Apply the same `./` prefix to a name passed to `ls-tree` without the flag; with the flag the plain name works.
- Submodule: a candidate inside a submodule does NOT make `check-ignore` exit 128; it is an ordinary path (exit 0 and reported when a rule matches, exit 1 otherwise; same for an unpopulated submodule folder). `log --diff-filter=A` never lists a path inside a submodule: it lists only `.gitmodules` and the gitlink path. So the design's "path in a submodule gives `L2-PATHS-UNKNOWN`" does not exist. Task 9 `path_in_submodule` must not expect `L2-PATHS-UNKNOWN` or "git failed": build it with a gitlink added at a name a rule matches (`update-index --add --cacheinfo 160000,<oid>,<name>` then commit) and expect `L2-IGNORED`. Task 15 (docs) and source section 12 must not name a submodule over-block.
- Kept as designed: a candidate below a symlinked folder that exists on disk exits 128 (`pathspec ... is beyond a symbolic link`), so `L2-PATHS-UNKNOWN` with why `git failed` stays for `path_below_symlinked_folder`.

## Supplement answers in one line each

- (a) `--literal-pathspecs` is accepted (exit 0) by `cat-file --batch-check`, `ls-tree`, `diff --raw`, `diff -U0`, `log`, `ls-files -o`, `hash-object` and `rev-parse`; rejected (128) only by `check-ignore`. `ls-tree -r -z <tip> -- :weird.log` finds the entry only with the flag (without it: exit 0, empty) or as `./:weird.log`.
- (b) Rule files of a tip: the empty-tree `diff --raw` form above (bounded), proved equal to the `ls-tree` name filter on SHA-1 and SHA-256.
- (c) Submodule candidate: plain path for `check-ignore`; `log` never lists paths inside it (only the gitlink and `.gitmodules`), so no 128 case and no `L2-PATHS-UNKNOWN`.
- (d) `:`-leading names are parsed as magic without the flag; neutralise with the `./` prefix and strip it from the printed record.

## Where each later task reads this

- Task 9: `path_in_submodule` (F15), `path_leading_colon` (F15: prefix `./`), a grafts refusal test (F11), a test that constant-glob calls run without the flag (F12).
- Task 10: runner without `--literal-pathspecs` (F12), grafts gate and `rev-parse --git-common-dir` join (F11).
- Task 11: P2 empty-tree diff (F12), P3 and P4 unchanged, no flag.
- Task 12: `./` prefix for `check-ignore`, flag only on the allowance `ls-tree` (F12, F15), no submodule refusal.
