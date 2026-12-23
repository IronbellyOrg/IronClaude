review: 2 of 4

Re-review of the regenerated plan TASK-WF-remediationSourc-20261222-214210 (CANDIDATE) against the archived first plan TASK-WF-remediationSourc-20261222-204010 (BASELINE), using .dev/reflect/pre-remediationSourc-20261222204405/REPORT.md (PRIOR). Reviewer: reflect-reviewer agent (read-only). The report below is the reviewer's own text, saved by the coordinator; the evidence block is shortened to the hunks that bear on the four prior blocking findings, and the full diff is in /tmp/sc-workflow-revise.bqWMSNFX/diff.txt (a scratch file outside the repository).

## Step 1: evidence block (changed lines of `diff -w BASELINE CANDIDATE`, shortened)

Task 2 acceptance (diff hunk `45,46c46,47`):
```
BEFORE (baseline)
< - Before the hook edit the two refusal-expecting tests fail on version 5 (the first because the push is allowed, the backslash tests because a clean push is refused), saved in `./artifacts/t2-before.log`; after the edit `uv run pytest tests/hooks/test_launch_level_pre_push.py -k "symlinked_excludes_file or backslash_in" -q` passes, saved in `./artifacts/t2-after.log`
< - The Python claim side still gives the old words until Task 3, so the two backslash tests and the symlink tests pass only together with Task 3: run them again at the end of Task 3 and record the result in `./artifacts/t3-after.log`
AFTER (candidate)
> - Before the hook edit, on version 5, three of the four tests fail and are saved in `./artifacts/t2-before.log`: the refusal test `test_symlinked_excludes_file_target_edit_is_refused` (the push is allowed) and the two backslash tests (a clean push is refused because the hook word is `unreadable`); the unchanged-symlink control passes on version 5 because both sides still say `irregular`, so it is no failing-first test. After the edit, `uv run pytest tests/hooks/test_launch_level_pre_push.py -k "backslash_in" -q` passes, saved in `./artifacts/t2-after.log`
> - The two symlink tests are not a pass requirement of this task. The Python claim side still records a link as `irregular` until Task 3, so after this hook edit alone the unchanged-symlink control is refused for a baseline mismatch, and the target-edit test is refused for the same mismatch with the same text that the real detection prints, which would be a false proof. Both symlink tests (`-k symlinked_excludes_file`) are required to pass at the end of Task 3 and are saved there in `./artifacts/t3-hook-after.log`
```

Task 3 acceptance (diff hunk `58c59,60`): the baseline's single bullet is replaced by a bullet that keeps `t3-before.log` and `t3-after.log` for the skills tests, and a new bullet that runs `-k "symlinked_excludes_file or backslash_in"` at the end of Task 3 into `./artifacts/t3-hook-after.log`, where `test_symlinked_excludes_file_target_edit_is_refused` first proves the fix.

Task 4 (diff hunks `64c66` and `67c69`), excerpt:
```
BEFORE (baseline)
< ... `test_excludes_path_ending_in_a_newline_is_refused` (core.excludesFile set through `git config` to a path ending in a newline, the claim is made, the real file is then emptied, a plain `secret.txt` is pushed as a governed full-submit actor; expected refusal `L2-PATHS-UNKNOWN`; on version 5 the push is allowed because a stripped decoy path was hashed) ...
< - A governed push with a core.excludesFile path that ends in a newline is refused with `L2-PATHS-UNKNOWN`, and the same push is allowed on the unchanged version 5 hook (failing-first, saved in `./artifacts/t4-before.log` and `./artifacts/t4-after.log`)
AFTER (candidate)
> ... The refusal test sets core.excludesFile through `git config` to a path that ends in a newline (the real file at that path lists `secret.txt`; an empty decoy file sits at the same path without the newline). It does not make the claim through the real claim script, because after Task 3 the claim reports `unavailable` for such a path and writes no baseline. It writes the baseline by hand ... line 2 is `excludes-file <stripped decoy path> <digest of the empty decoy file>`. The same test asserts `repo.install_l2() == ("unavailable", "the exclude files could not be read")` ... A plain `secret.txt` commit is then pushed as a governed full-submit actor; expected refusal `L2-PATHS-UNKNOWN`. ...
> - With the hand-written baseline, the push is allowed on the unchanged version 5 hook (the hook strips the newline, hashes the decoy and finds the digest equal) and refused with `L2-PATHS-UNKNOWN` after the edit; the before-log `./artifacts/t4-before.log` is taken on the unchanged hook after Task 3 and the after-log is `./artifacts/t4-after.log`; the `install_l2()` assertion holds in both logs
```

Task 5 (diff hunks `77c79` and `80c82`): new-branch shape with a leak commit and a commit that removes `.env`, the last oid in `shallow`, branch named exactly `feature`, no `publish_feature`; the observed version 5 outcome is recorded, not predicted; the empty-file test fails first by text only; the linked-worktree case is dropped and named a residual.

Task 8 (diff hunks `113c115,119`, `117c123`, `119c125`): memo for the single `ls-remote`, the three non-new-branch rows kept, the `other` row moved to `test_new_branch_record_reads_the_push_url_argument`, the two other records tests named, the dash-URL mechanism through `git_stub(repo)` and `repo.hook`, the empty-remote test, and the `ls-remote` count assertion.

Other changed hunks: Constraints (`21c21`, `23c23,24`), Task 6 (`89c91`, own first-call marker), Task 9 (`132c138`, xfail wording), Task 10 (`140c146`, `143c149`, `145c151`, adds `docs/user-guide/freshness-hooks.md`, a corrected design-doc scope and a wider grep), Task 1 (`6c6`, the slug line only).

## Re-check of the prior blocking findings

**B1: resolved.** After Task 2 only, the symlink tests are no longer a pass requirement; Task 2's after-log covers `-k "backslash_in"` only; both symlink tests move to Task 3's `t3-hook-after.log` with the false-proof reason stated. Checked against `src/superclaude/hooks/scripts/launch-level-pre-push.sh:558,560,598-601`: the baseline mismatch refuses with the text 'the exclude files differ from the claim baseline', so "same text as the real detection" is true; version 5 says `irregular` on both sides, so the unchanged-symlink control passes there.

**B2: open.** The prior defect (a baseline mismatch caused by the Task 3 Python edit) is repaired, and the hand-written baseline layout matches `launch-level-pre-push.sh:590-601`. The acceptance check "the push is allowed on the unchanged version 5 hook" still cannot be shown. See F1.

**B3: resolved.** The new-branch shape is stated (leak commit, then a commit that drops `.env`, last oid in `shallow`); the branch is named `feature`, matching `FS_REC` (`tests/hooks/test_launch_level_pre_push.py:1217`), with no `publish_feature` step; the version 5 outcome is recorded, not predicted; the empty-file case is a text-only failure; the linked-worktree case is dropped and named a residual in Task 5, its acceptance bullet and the CHANGELOG sentence. Checked: `log.showRoot=true` at hook line 269; `observations.jsonl` line 6 (rc 1, no hook lines, non-fast-forward hints).

**B4: resolved.** The four argument tuples are `("--force","-x")`, `("-o","--no-verify")`, `("--","--delete")` and `()` (`tests/hooks/test_launch_level_pre_push_records.py:322-325`); the GOVERNED `other` row is moved to its own test, so the empty-URL rule keeps a test; `test_td1_actor_mapping[GOVERNED]` and `test_td4_final_line_without_newline` are named (records file lines 213-214 and 280-281); `Hook.run` takes `args` (line 87).

## Findings

**F1. Blocking (Decision). Origin: changed. Task 4 acceptance bullet 1 (the hand-written baseline repair of B2).**
- Grading check: an implementer who follows the stated text as written builds a Task 4 test with a real file at the newline path that still lists `secret.txt` and a hand-written baseline holding the decoy digest, and pushes a plain `secret.txt` commit. That test is wrong because on the unchanged version 5 hook the push is refused with `L2-IGNORED`, not allowed, so the bullet "the push is allowed on the unchanged version 5 hook" and the `t4-before.log` it requires cannot be produced.
- The hook hashes the stripped decoy and finds it equal to the baseline, but git still reads the real file at the newline path, which lists `secret.txt`, so the committed ignored path is refused.
- The baseline plan had "the claim is made, the real file is then emptied"; the candidate says only "the real file at that path lists `secret.txt`". Nothing empties or weakens the real file, so the version 5 allow cannot happen. The probe `test_m5_trailing_newline_in_excludes_path` writes `real.write_text("")` before the push (probes file line 230), and `observations.jsonl` line 7 shows `git_check_ignore_after_edit: ""` and push rc 0.
- The version 6 after-run is refused with `L2-PATHS-UNKNOWN` whether or not the file is emptied, so only the before-log and the failing-first claim break.
- Fix: add the step "after the hand-written baseline is in place, empty the real file at the newline path, then commit and push `secret.txt`".
- Evidence: Task 4 text and acceptance bullet 1 in the candidate (lines 66 and 69); `src/superclaude/hooks/scripts/launch-level-pre-push.sh:577-584,598-601`; `.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/test_m1_m9_probes.py:216-242`; `.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/observations.jsonl:7`.

**F2. Note (minor). Origin: changed. Task 8, the two tests that run `repo.hook` directly.** The text does not say how the direct run becomes a governed full-submit actor (`set_record(repo, FS_REC)` and the environment `repo.env`), nor which baseline the direct run uses. Evidence: `tests/hooks/test_launch_level_pre_push.py:1357-1360`.

**F3. Note (minor). Origin: changed. Task 4.** The before-log is taken "on the unchanged hook after Task 3"; that hook already carries Task 2's `l2_fhash` edit, so it is not byte-identical to version 5. The newline behaviour under test is unchanged, so this is wording only.

## Verdict

verdict: FAIL

The coverage line is "scoped review: changed lines + prior blockers"; it is not a scoped PASS, because 1 blocking finding is open (F1, tied to B2).

Covered: every changed hunk in the diff (Constraints, Tasks 2, 3, 4, 5, 6, 8, 9 and 10); B1 to B4 against the AFTER text, checked against the hook (lines 269, 553-602), `tests/hooks/test_launch_level_pre_push.py` (Repo fixture, `FS_REC`, `prepare_leak`, `git_stub`, `calls_made`), the records test file (`Hook`, `real_other`, lines 199-338), the probe file and `observations.jsonl` lines 6 and 7; the doc lines Task 10 names and its grep patterns.

Not covered: runtime behaviour (nothing was run); Task 7, which is unchanged apart from Task 9's xfail wording (its possible xfail was treated as an allowed branch).

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "With the hand-written baseline, the push is allowed on the unchanged version 5 hook (the hook strips the newline, hashes the decoy and finds the digest equal)", "refs": ["launch-level-pre-push.sh:577-584", "launch-level-pre-push.sh:598-601", ".dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/test_m1_m9_probes.py:216-242", ".dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/observations.jsonl:7"], "claim": "Task 4 never empties the real file at the newline path, so on version 5 the push is refused with L2-IGNORED and the required allowed-on-version-5 before-log cannot be produced."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "test_new_branch_to_a_remote_without_refs_is_allowed` (runs `repo.hook` directly with the arguments", "refs": ["tests/hooks/test_launch_level_pre_push.py:1357-1360"], "claim": "The direct-run tests of Task 8 do not say how the actor is made governed or which baseline applies."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the before-log `./artifacts/t4-before.log` is taken on the unchanged hook after Task 3", "refs": ["tests/hooks/test_launch_level_pre_push.py"], "claim": "The Task 4 before-log runs on a hook that already holds Task 2's edit, so it is not byte-identical to version 5."}
{"prior": "B1", "status": "resolved"}
{"prior": "B2", "status": "open"}
{"prior": "B3", "status": "resolved"}
{"prior": "B4", "status": "resolved"}
```
