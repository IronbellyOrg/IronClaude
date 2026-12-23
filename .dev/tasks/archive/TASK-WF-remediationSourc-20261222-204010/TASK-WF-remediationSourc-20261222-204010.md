---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-204010
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Close six open review findings of PR 1610 in the L2 pre-push ignore check (issue 1622)

Source: ./source.md
Goal: The version 6 launch-level pre-push hook no longer lets a governed push publish an ignored path through a symlinked excludes file (F1), a forged remote-tracking ref (F2), a rule directory or exclude file swapped while git decides (F3, two shapes), a shallow marker (F4) or an excludes path ending in a newline (F5), and no longer refuses a clean push because of a backslash in a path (F6); each fix has a regression test that fails on the version 5 hook, and the version 5 to 6 release steps are complete.

## Constraints

- Source files only: never install a hook, never run the claim script against a real worktree, never stage or commit anything under `.claude/`. Use `make sync-dev` and `make verify-sync` for the mirror, and stage only the `src/` and `plugins/` side.
- The seam line `L2_GIT=/usr/bin/git` of `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (line 26) stays a single line, because the tests replace it. The hook header limits stay true except where Task 8 changes them on purpose: git read-only, a cleared environment, no file written, only `/usr/bin/stat` and `/usr/bin/sha256sum` besides git.
- The hook and the Python twin (`_l2_exclude_hash`, `_l2_exclude_state` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`) must give the same word for the same file; if they disagree every governed push is refused.
- Every edit of the hook is also made to the plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` by Task 9 (byte-identical copy), not task by task. Until Task 9 the digest and mirror tests in `tests/cli/test_install_hooks.py` and `tests/hooks/test_launch_level_pre_push.py` (the pin reads at lines 1112 to 1115) are expected to fail; run only the tests a task names.
- Failing-first evidence: before editing the hook or the Python file in a task, run the task's new tests and save the failing output to `./artifacts/t<N>-before.log`; after the edit save the passing output to `./artifacts/t<N>-after.log`.
- Review thread replies on PR 1610 and the decision on how to publish are coordinator actions, not tasks of this plan.

## Phase 1: Freeze the version 5 baseline

## Task 1: Add the digest-pinned version 5 hook fixture

Create `tests/hooks/fixtures/launch-level-pre-push-v5.sh` as a byte-exact copy of the hook as committed at baseline `f7c196369` (run `git show f7c196369:src/superclaude/hooks/scripts/launch-level-pre-push.sh`, which prints the version 5 text; the working copy of the hook is still unchanged when this task runs). Keep its executable bit. In `tests/hooks/test_launch_level_pre_push.py`, next to `V4_HOOK` and `V4_HOOK_SHA256` (lines 1329 and 1330) add `V5_HOOK` and `V5_HOOK_SHA256`, and add `test_vendored_v5_hook_digest` next to `test_vendored_v4_hook_digest` (line 1437) with the same three assertions: the sha256 equals the pin, line 2 is `# launch-level-pre-push-version: 5`, the file is executable. The pin must equal the `L2_HOOK_SHA256` value currently in `tests/cli/test_install_hooks.py:1210` (`226a366791780be081d52a5431fad69c62a3e5039529b44e4d606b308bf83337`). Do not touch the v4 fixture.

Acceptance criteria:
- `tests/hooks/fixtures/launch-level-pre-push-v5.sh` exists, is executable and its sha256 equals the value pinned in `V5_HOOK_SHA256` and in `tests/cli/test_install_hooks.py:1210`
- `uv run pytest tests/hooks/test_launch_level_pre_push.py -k "vendored_v4_hook_digest or vendored_v5_hook_digest" -q` passes, and the v4 fixture file is byte-identical to its committed version (`git diff --stat -- tests/hooks/fixtures/launch-level-pre-push-v4.sh` prints nothing)

## Phase 2: Hash words and paths agree (F1, F6, F5)

## Task 2: Hash a symlinked or backslash-named exclude file the way git reads it in the hook

Depends on: Task 1

Change `l2_fhash` in `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (lines 553 to 564) and its comment (lines 550 to 552). Replace `[[ -f $1 && ! -L $1 ]] || return 0` (line 558) by `[[ -f $1 ]] || return 0` so a link to a regular file is hashed (a dangling link, a link loop, a folder and a pipe still leave the word `irregular`; a missing path still leaves `absent`). Replace the hash command at line 560 by one that reads standard input so the printed name is a dash and never an escaped path: `out=$(/usr/bin/timeout 5 /usr/bin/sha256sum 2>/dev/null <"$1") || return 0`. Rewrite the comment so it says a link is followed as git does. Add four tests to `tests/hooks/test_launch_level_pre_push.py`, using the fixtures `repo`, `make`, `seed_rules`, `publish_feature`, `commit_file`, `governed_full_submit` and `push` of that file: `test_symlinked_excludes_file_target_edit_is_refused` (core.excludesFile is a link to a file that lists `secret.txt`, the claim is made with `repo.install_l2()`, the target is then emptied, a plain `secret.txt` is committed and pushed as a governed full-submit actor; expected refusal `L2-IGNORE-RULES` with the text `the exclude files differ from the claim baseline`; on version 5 the push is allowed), `test_symlinked_excludes_file_unchanged_is_allowed` (same setup, target unchanged, a different clean file is allowed), `test_backslash_in_excludes_path_unchanged_is_allowed` (core.excludesFile is a file whose name holds a backslash, unchanged since the claim, clean push allowed; on version 5 it is refused because the hook word is `unreadable`) and `test_backslash_in_repository_path_unchanged_is_allowed` (the whole clone lives under a directory whose name holds a backslash, so `info/exclude` has a backslash in its path; clean push allowed). Reference for the shapes: `.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/test_m1_m9_probes.py` (the functions `test_m1_symlinked_excludes_file`, `test_m1_control_unchanged_symlink`, `test_m6a_backslash_in_excludes_path`, `test_m6b_backslash_in_repository_path`).

Acceptance criteria:
- Before the hook edit the two refusal-expecting tests fail on version 5 (the first because the push is allowed, the backslash tests because a clean push is refused), saved in `./artifacts/t2-before.log`; after the edit `uv run pytest tests/hooks/test_launch_level_pre_push.py -k "symlinked_excludes_file or backslash_in" -q` passes, saved in `./artifacts/t2-after.log`
- The Python claim side still gives the old words until Task 3, so the two backslash tests and the symlink tests pass only together with Task 3: run them again at the end of Task 3 and record the result in `./artifacts/t3-after.log`
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:760

## Task 3: Give the claim script the same words and the same newline rule

Depends on: Task 2

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` change `_l2_exclude_hash` (line 1570): `os.lstat` the path; when it is a link, `os.stat` it and return `irregular` if that raises (a dangling link or a loop), otherwise treat the result as the file; a result that is not a regular file is `irregular`; a missing path is `absent`; then read and hash as today (`unreadable` when the read fails). Change `_l2_exclude_state` (line 1588): where it strips trailing newlines of the git command output (`rstrip("\n")` at line 1614 and the matching lines for the top and common directory values), remove exactly one trailing newline with `removesuffix("\n")`, and return `None` (state unavailable) when a newline remains in the value. Add tests to `tests/skills/test_issue_l2_install.py`: `test_exclude_hash_agrees_with_the_hook` which, for each of an ordinary file, a link to a file, a dangling link, a folder, a missing path, an unreadable file (mode 000 when the user is not root) and a path with a backslash, computes the hook word by running the hook's own `l2_fhash` function text (extracted from `src/superclaude/hooks/scripts/launch-level-pre-push.sh` with a regular expression, executed in `/bin/bash -p` with a minimal environment, as the helper `hook_word` of `.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/test_m1_m9_probes.py` does) and asserts it equals `_l2_exclude_hash(path)`; and `test_exclude_state_is_unavailable_for_a_path_ending_in_a_newline` (core.excludesFile set to a path that ends in a newline, `_l2_exclude_state` returns `None`, and a path with no newline still returns the state).

Acceptance criteria:
- `_l2_exclude_hash` and the hook's `l2_fhash` give the same word for every case listed in `test_exclude_hash_agrees_with_the_hook`, including a link to a file (a digest on both sides) and a dangling link (`irregular` on both sides)
- `_l2_exclude_state` returns `None` for a path with a trailing newline and the unchanged state for an ordinary path; the dependents `_l2_write_exclude_baseline` (orca_worktree.py:1627) and `_l2_with_baseline` (orca_worktree.py:1668) still pass their existing tests in `tests/skills/test_issue_l2_install.py`
- `uv run pytest tests/skills/test_issue_l2_install.py -q` passes and the failing-before output is in `./artifacts/t3-before.log` and the passing output in `./artifacts/t3-after.log`

## Task 4: Refuse an excludes path that ends in a newline in the hook

Depends on: Task 3

Change `l2_exclude_state` in `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (lines 569 to 585). Replace the substitution at line 577 by `cfg=$(l2_git config --type=path --get core.excludesFile </dev/null; printf '.%d' "$?")`, take the status from after the last dot, remove exactly one trailing newline from the value, keep the refusal `[[ $cfg != *$'\n'* ]] || l2_refuse PATHS-UNKNOWN 'git failed'` so a value that still holds a newline is refused, and keep the status handling of lines 578 and 579 (status 0 or 1 accepted, anything else goes to `l2_gitfail`). Add to `tests/hooks/test_launch_level_pre_push.py`: `test_excludes_path_ending_in_a_newline_is_refused` (core.excludesFile set through `git config` to a path ending in a newline, the claim is made, the real file is then emptied, a plain `secret.txt` is pushed as a governed full-submit actor; expected refusal `L2-PATHS-UNKNOWN`; on version 5 the push is allowed because a stripped decoy path was hashed) and a control `test_unset_and_ordinary_excludes_paths_are_allowed` (no core.excludesFile, then an ordinary file path: clean push allowed).

Acceptance criteria:
- A governed push with a core.excludesFile path that ends in a newline is refused with `L2-PATHS-UNKNOWN`, and the same push is allowed on the unchanged version 5 hook (failing-first, saved in `./artifacts/t4-before.log` and `./artifacts/t4-after.log`)
- The existing test `test_claim_records_the_exclude_baseline` and `test_refused_exclude_file_edited_after_the_claim` in `tests/hooks/test_launch_level_pre_push.py` still pass
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:760

## Phase 3: History and rule integrity (F4, F3)

## Task 5: Refuse a shallow marker in the common directory

Depends on: Task 4

In `src/superclaude/hooks/scripts/launch-level-pre-push.sh` keep the common directory that `l2_grafts` computes (lines 360 to 367) in a new global `L2_COMMON`, declared next to `L2_XS=` (line 306). Add `l2_shallow` that calls `l2_refuse PATHS-UNKNOWN 'history is shallow'` when `$L2_COMMON/shallow` exists or is a link (git treats an empty `shallow` file as shallow, so presence is the test; no git call, bash builtins only). Call it at the end of `l2_grafts`, after `l2_rule_changes`, after `l2_candidates` and first in `l2_rule_recheck` (lines 746 to 755 hold the call order of `l2_paths`). Add to `tests/hooks/test_launch_level_pre_push.py`: `test_persistent_shallow_file_is_refused` (a leak is prepared with `prepare_leak(repo, "plumbing")` after `publish_feature`, the tip oid is written to `<git-common-dir>/shallow`, a governed push expects `L2-PATHS-UNKNOWN` with `history is shallow`; on version 5 the hook does not refuse), `test_empty_shallow_file_is_refused` (an empty file gives the same refusal), `test_shallow_file_seen_from_a_linked_worktree_is_refused` (a linked worktree of the clone with the file in the common directory is refused), a control `test_no_shallow_file_leaves_a_clean_push_allowed`, and `test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual` which uses `git_stub` (line 2377) to write the file before the history walk and remove it afterwards and is marked `pytest.mark.xfail(strict=False, reason="stated residual: a marker that exists only inside one git call is seen by no recheck point")`, so the residual is named in the suite. Reference for the shapes: `test_m4_shallow_persistent_and_in_call` in `.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/test_m1_m9_probes.py`.

Acceptance criteria:
- A persistent `shallow` file (also an empty one, also one seen from a linked worktree) makes a governed push of a leak-carrying branch refuse with `L2-PATHS-UNKNOWN` and the text `history is shallow`, which version 5 does not emit (failing-first logs `./artifacts/t5-before.log` and `./artifacts/t5-after.log`)
- The existing graft test `test_graft_made_after_the_check_cannot_hide_a_commit` and the control `test_allowed_new_branch` still pass
- The in-call toggle is recorded as an xfail residual test, and the plan's final report says the in-call case is not covered
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:760

## Task 6: Recheck the identity of info/exclude and the excludes file

Depends on: Task 5

In `l2_exclude_state` of `src/superclaude/hooks/scripts/launch-level-pre-push.sh`, when it runs for the first time in a push (called from `l2_exclude_baseline` at line 752 of `l2_paths`), record `/usr/bin/stat -L -c '%i %s %z'` of `$common/info/exclude` and of the resolved excludes file in two new scalar globals declared next to `L2_XS=`; a missing file is recorded as an empty string. When it runs the second time (from `l2_rule_recheck`, line 619), compare the values taken now with the recorded ones before comparing the digests, and refuse with `l2_refuse IGNORE-RULES 'the exclude files differ from the claim baseline'` on any difference; a missing file that is still missing compares equal and is never refused. Keep the stat call style of line 418 (`2>/dev/null </dev/null`). Add to `tests/hooks/test_launch_level_pre_push.py`: `test_info_exclude_blanked_and_restored_inside_check_ignore_is_refused` (`.git/info/exclude` lists `secret.txt`, a fake git made with `git_stub` blanks the file when it sees `check-ignore` and restores it afterwards, a plain `secret.txt` commit is pushed as a governed full-submit actor; expected refusal `L2-IGNORE-RULES`; the control run without the stub is already refused with `L2-IGNORED`; on version 5 the swapped run is allowed) and `test_unchanged_exclude_files_leave_a_clean_push_allowed`. Reference: `test_m7_exclude_source_swapped_and_restored` in `.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/test_m1_m9_probes.py`.

Acceptance criteria:
- The swap of `info/exclude` inside `check-ignore` is refused with `L2-IGNORE-RULES` after the change and was allowed before (failing-first logs `./artifacts/t6-before.log` and `./artifacts/t6-after.log`)
- A push with no exclude file at all, and a push with an ordinary unchanged `info/exclude`, are allowed; `test_refused_exclude_file_edited_after_the_claim` still passes
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:760

## Task 7: Recheck the identity of the directory that holds each rule file, or report it not covered

Depends on: Task 6

In `l2_rule_bytes` (lines 415 to 419 of `src/superclaude/hooks/scripts/launch-level-pre-push.sh`) record next to each rule file's `%i %s %z` the identity `%i %z` of the directory that holds it (`/usr/bin/stat -c '%i %z' -- "${p%/*}"`, the directory `.` when the file is at the top), in a new array parallel to `L2_RSTAT`; compare it in `l2_rule_recheck` (lines 607 to 616) with the same `l2_refuse IGNORE-RULES "rule file $L2_SHOWN changed while the hook read it"`. Add to `tests/hooks/test_launch_level_pre_push.py`: `test_nested_rule_directory_renamed_away_and_back_inside_check_ignore_is_refused` (a nested `sub/.gitignore` listing `secret.env` and a plain commit of `sub/secret.env`; a fake git made with `git_stub` renames `sub` away, puts a copy with a weaker `.gitignore` in its place during `check-ignore` and renames the original back afterwards; the control without the stub is refused with `L2-IGNORED`; on version 5 the swapped run is allowed) and its control `test_unchanged_nested_rule_directory_leaves_a_clean_push_allowed`. This check is new and has not been run: the test decides it. If, on this filesystem, the directory identity does not move for the rename-away-and-back shape and the test still passes only by the stub trick, do not claim closure: mark the test `xfail(strict=False)` with a reason naming the shape, write the observed result in `./artifacts/t7-not-covered.md` (what was tried, the `stat` values before and after) and report the shape as not covered in the final plan report. Ancestors above the immediate directory are a stated residual either way. Reference: `test_m3b_nested_rule_dir_renamed_away_and_back` in `.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/test_m1_m9_probes.py`.

Acceptance criteria:
- Either the nested-directory test is a passing failing-first regression test (refused after the change, allowed before; logs `./artifacts/t7-before.log` and `./artifacts/t7-after.log`), or `./artifacts/t7-not-covered.md` records why the shape is not covered and the test is an xfail that names it
- The existing test `test_rule_file_swapped_while_git_decides` and the controls `test_allowed_new_branch` and `test_unchanged_nested_rule_directory_leaves_a_clean_push_allowed` pass
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:760

## Phase 4: Close the forged remote-tracking ref (F2)

## Task 8: Exclude only the commits the push URL's remote reports for a new branch

Depends on: Task 7

In `src/superclaude/hooks/scripts/launch-level-pre-push.sh` read the hook's second argument (the URL git pushes to) into a new global at the top of the script, directly after the `L2_GIT=` line (the top-level `$2` is still the script argument there). Add `l2_remote_oids`, called once per push by `l2_rule_changes` (line 473 onward) and `l2_candidates` (line 655 onward) before their new-branch walks. It refuses with `L2-PATHS-UNKNOWN` when the URL is empty or starts with a dash; runs `l2_git ls-remote --refs -- "$url"` with a status suffix, refusing with the text `the remote's refs could not be read (ls-remote status <n>)` when the status is not 0 (use `l2_tick` first, as `l2_run` does); keeps each reported object id that matches 40 or 64 lowercase hex digits; asks `l2_run $'\n' cat-file --batch-check` which of them the clone holds as a commit or tag and drops the others (`git log ^<missing>` fails); and fills `L2_REMOTE_OIDS` with `^<oid>` entries. Replace `--not --remotes` at line 476 and line 656 by `"${L2_REMOTE_OIDS[@]}"`; the update walks (lines 470, 471 and 652) stay judged against their own remote id. Rewrite the header comment (lines 13 to 16) and the comment above `l2_candidates` (lines 642 to 645) to say that a new-branch push reads the remote's refs through git ls-remote and that the push URL argument is used for that. In `tests/hooks/test_launch_level_pre_push_records.py` rename `test_option_named_remote_and_args_are_ignored` (line 326) to say the arguments are ignored for updates, update its comment, and keep its rows. Add to `tests/hooks/test_launch_level_pre_push.py`: `test_forged_tracking_ref_on_a_new_branch_is_refused` (`seed_rules`, `prepare_leak(repo, "plumbing")`, `git update-ref refs/remotes/origin/forge <leak>`, governed full-submit push of `feature`; expected `L2-IGNORED` for `.env` and no remote branch; on version 5 it is allowed), `test_clean_new_branch_is_allowed_with_the_remote_reporting_its_refs`, `test_clean_new_branch_is_allowed_while_the_remote_holds_a_commit_the_clone_lacks` (a second clone pushes a branch `other` to the same bare remote; the first clone never fetches it), `test_unreachable_remote_refuses_with_a_clear_message` (a fake git made with `git_stub` exits 128 on `ls-remote`; expected `L2-PATHS-UNKNOWN` and the text above), `test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote` (the recorded stream is run directly with a URL argument that starts with a dash, through the `args` parameter of `Hook.run` in `tests/hooks/test_launch_level_pre_push_records.py` (line 87), whose default arguments are `("origin", "https://example.invalid/r.git")`; the stub records no `ls-remote` call) and `test_pushurl_differs_from_url_uses_the_push_url` (`remote.origin.url` points at a second bare repository that holds the leak commit, `remote.origin.pushurl` at the real remote; the leak is still refused because the lookup uses the push URL). Then run the whole hook test files and fix every existing test that streams a new branch to the hook directly without a URL argument by passing the path of a local bare repository as the second argument, so no test ever resolves the default `https://example.invalid/r.git` (a network lookup) of `Hook.run` for a new-branch stream (the probe file `tests/hooks/test_launch_level_pre_push_probes.py` and the records file are the candidates). Reference for the first four shapes: `.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/test_f2_closure_probe.py`. State in a comment above `l2_remote_oids` the two residuals that no test here can show: a remote that needs credentials the cleared environment lacks refuses every governed new-branch push, and the remote's ref count may exceed the argument or record caps.

Acceptance criteria:
- A governed push of a new branch that carries `.env`, with a forged `refs/remotes/origin/forge` ref present, is refused with `L2-IGNORED` after the change and was allowed before (failing-first logs `./artifacts/t8-before.log` and `./artifacts/t8-after.log`)
- A clean new branch is allowed, also while the remote holds a commit the clone never fetched; an `ls-remote` failure is refused with the clear text; a URL argument starting with a dash is refused with no `ls-remote` call recorded; a differing push URL is the one used
- No `--not --remotes` remains on a command line of the hook (`grep -n -e '--not --remotes' src/superclaude/hooks/scripts/launch-level-pre-push.sh` prints only comment lines or nothing)
- `tests/hooks/test_launch_level_pre_push.py`, `tests/hooks/test_launch_level_pre_push_probes.py` and `tests/hooks/test_launch_level_pre_push_records.py` pass except for the digest, mirror and version-pin tests that Task 9 repairs; the existing controls `test_allowed_new_branch`, `test_allowed_new_branch_no_remote_refs_clean`, `test_refused_forged_tracking_ref_on_update` and `test_publication_contract` still pass
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:760

## Phase 5: Release version 6

## Task 9: Bump the hook to version 6, mirror it and re-pin the digest

Depends on: Task 8

In `src/superclaude/hooks/scripts/launch-level-pre-push.sh` change line 2 to `# launch-level-pre-push-version: 6`. Copy the hook byte for byte to `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` (`cmp` must print nothing; keep the executable bit). In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` change `L2_VERSION_LINE` (line 1023) to the version 6 line. In `tests/cli/test_install_hooks.py` change `L2_VERSION_LINE` (line 1209) to the version 6 line and `L2_HOOK_SHA256` (line 1210) to the sha256 of the new hook (`sha256sum src/superclaude/hooks/scripts/launch-level-pre-push.sh`). In `tests/hooks/test_launch_level_pre_push.py` add `test_version_5_hook_is_reported_stale` modelled on the version 4 part of `test_rollout_ownership` (line 3116): a clone with `V5_HOOK` placed through `place_hook` reports `conflict` with the text `stale:` and the exact `rm` command from `rm_command`, the entry is left byte for byte untouched, and `install_l2` does not replace it; keep the existing version 4 part. Update the comments of `test_publication_contract` (line 3194, "version 5 trusts it as published") to say version 6 judges a new branch against the remote's own refs. Run `make sync-dev` then `make verify-sync`.

Acceptance criteria:
- `cmp src/superclaude/hooks/scripts/launch-level-pre-push.sh plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` prints nothing and both files carry `# launch-level-pre-push-version: 6` on line 2
- `uv run pytest tests/hooks/test_launch_level_pre_push.py tests/hooks/test_launch_level_pre_push_probes.py tests/hooks/test_launch_level_pre_push_records.py tests/cli/test_install_hooks.py tests/skills/test_issue_l2_install.py tests/identity/test_staging_parity.py -q` passes, with the one expected-failure marks of Tasks 5 and 7 reported as xfail, saved in `./artifacts/t9-after.log`
- `make verify-sync` passes and `git status --short` shows no path under `.claude/` as a change to stage (the mirror under `.claude/` is gitignored output)
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:760

## Task 10: Update the docs and the changelog and run the final checks

Depends on: Task 9

Edit only the lines that name the pre-push hook version or the hook's network and arguments promise: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (line 230: the pre-push hook is at version 6), `docs/developer-guide/release-pipeline.md` (line 56: the pre-push hook at version 6), `docs/developer-guide/branch-protection.md` (line 92: `launch-level-pre-push.sh` reads version 6), and `docs/designs/sc-issue-launch-level-hook.md` (the lines near 36 and 524 that describe the hook: version 6 and the statement that a governed push of a new branch reads the push remote's refs with `git ls-remote`, and that the second argument is the push URL). Add a section at the top of `CHANGELOG.md` above the existing issue 1169 entry (line 7), headed as a change of the launch-level pre-push hook for issue 1622, which lists: the hook is bumped from version 5 to version 6; the five fixes (symlinked excludes file followed, backslash in a path, newline at the end of the excludes path, shallow marker refused, exclude-file and rule-directory identity rechecked) and the new-branch change (the push URL's remote is asked for its refs, so a forged remote-tracking ref no longer hides a commit); the stated residuals (a marker that exists only inside one git call, ancestor directories above a rule file's directory, a remote that needs credentials the cleared environment lacks refuses every governed new-branch push, the remote's ref count may exceed the caps); and that no existing install is covered until a person claims again, with the exact `rm` command the stale report prints. Do not word any line as a fix of issue 1622 as a whole. Then run the final checks of the plan.

Acceptance criteria:
- `grep -n "launch-level-pre-push-version: 5\|pre-push hook at version 5\|pre-push-version: 5" docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md docs/developer-guide/release-pipeline.md docs/developer-guide/branch-protection.md docs/designs/sc-issue-launch-level-hook.md` prints nothing; the CHANGELOG entry names the version bump, the residuals above and the re-claim step
- `uv run pytest tests/hooks/test_launch_level_pre_push.py tests/hooks/test_launch_level_pre_push_probes.py tests/hooks/test_launch_level_pre_push_records.py tests/cli/test_install_hooks.py tests/skills/test_issue_l2_install.py tests/identity/test_staging_parity.py -q`, `uv run pytest tests/skills/test_issue_protocol.py -q`, `make lint` and `make verify-sync` all pass, with their output saved in `./artifacts/t10-final.log`
- `git diff --stat` lists only files named in the source's Files section plus the new v5 fixture, and no path under `.claude/`

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: latched
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)
