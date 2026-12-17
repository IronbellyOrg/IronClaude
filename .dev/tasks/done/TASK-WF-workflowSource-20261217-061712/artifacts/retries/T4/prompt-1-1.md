14d9574e8aea8512ac363248179aa5b4457e285b
Review one task for spec compliance.

Task brief: 
## Task 4: Spell out the second open in wave 5 and the folder key in the failed-reads row

Depends on: Task 3, Task 2

Edit `src/superclaude/skills/sc-release-protocol/SKILL.md`. In wave 5 (line 38, after "same two commands as wave 2, head the release branch, base the development branch"), say: after the pr-submit run change back to the project folder and run `release.sh open X.Y.Z --kind back` again before the merge, also when the merge-back pull request is already open, because that run removes the checkout and `open` can no longer do so once the state is `DONE`. Keep the wave 5 header text and every phrase listed in the Constraints. In the failed-reads row of `branch_checked_out_elsewhere` (line 154) add that the line carries `folder=` naming the checkout that holds the branch, that `open` itself removes its own older leftover, and that the owner removes any other holder by hand.

Acceptance criteria:
- T4.AC1: The test of Task 3 passes, and every test in `tests/skills/test_release_protocol.py` and `tests/commands/test_release_command.py` still passes.
- T4.AC2: The wave 5 header (`5. **Merge-back** (in `TAGGED`; ... in `DONE` go to wave 6)`) is unchanged, and the result block and Return contract sections are untouched.

Global constraints: 

- Edit only `src/superclaude/skills/sc-release-protocol/scripts/release.sh`, `src/superclaude/skills/sc-release-protocol/SKILL.md` and `tests/skills/test_release_protocol.py`. The `.claude/` copies come from `make sync-dev` and are not edited by hand.
- Every fix gets a test that is written and run first, fails on the unchanged code, and is saved with its failing output under `./artifacts/`. New tests read only tracked files (the skill, the script and the scratch repository the test file builds), never a file under `.dev/`.
- `worktree_remove` stays unforced: no `--force` or `-f` on any `git worktree` call, and a dirty checkout stays in place.
- The existing pins stay true: the DONE row prefix `| `DONE` | wave 6, after the `gh release view` line` and the phrase `fails with `why=wrong_state` in `DONE`` (test lines 4026-4029 and 4216), the absence of `outside `TAGGED`` from the DONE row (4217), the wave 5 header text (4037-4042), the wave 5 phrases (4199-4202), the substring `not on `TAGGED`` of The go section (4274) and the wave 6 order (4330-4340).
- Another pull request (issue 1374) may change the result block of the same SKILL.md. Keep every SKILL.md edit small and local, and do not touch the result block, the Return contract section or `templates/result.md`.
- Staging: `.dev/tasks/` stays staged (this package and its `./artifacts/` included); `.dev/issues/` and `.dev/troubleshoot/` are never committed, and no `.claude/` path is staged.
- Decided, no change: the go prompt that printed `Checks: FAILURE` (the script re-reads the checks at the tag, `release.sh:920`) and the go typed before it was asked (SKILL.md lines 82 and 177 already say only the exact reply counts). These two are recorded in the pull request, not changed.

Start sha: 14d9574e8aea8512ac363248179aa5b4457e285b
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-release-protocol/SKILL.md b/src/superclaude/skills/sc-release-protocol/SKILL.md
index 1cc35ed5a..0d82fd454 100644
--- a/src/superclaude/skills/sc-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-protocol/SKILL.md
@@ -35,7 +35,7 @@ A rerun always starts at wave 1; the word of `state` says what is left. The go i
    gh release create vX.Y.Z --repo IronbellyOrg/IronClaude --verify-tag --title "vX.Y.Z - $(cat <title-file>)" --notes-file <notes-file>
    ```
    `<notes-file>` and `<title-file>` live in the private `<work-dir>` that "The go" makes; an existing release (the `view` succeeds) ends the step. A declined tag skips the tag and the publish: go to wave 5 and see Declined or unanswered go.
-5. **Merge-back** (in `TAGGED`; in `MERGED` after a declined tag; after a declined tag whose merge-back is still outstanding when staging has moved: `state` prints `untagged_merge=` on its `NO_PR` or `PR_OPEN` line; in `DONE` go to wave 6). `release.sh open X.Y.Z --kind back` (same two commands as wave 2, head the release branch, base the development branch), then:
+5. **Merge-back** (in `TAGGED`; in `MERGED` after a declined tag; after a declined tag whose merge-back is still outstanding when staging has moved: `state` prints `untagged_merge=` on its `NO_PR` or `PR_OPEN` line; in `DONE` go to wave 6). `release.sh open X.Y.Z --kind back` (same two commands as wave 2, head the release branch, base the development branch; after the pr-submit run change back to the project folder and run `release.sh open X.Y.Z --kind back` again before the merge, also when the merge-back pull request is already open: that run removes the checkout, which `open` can no longer do once the state is `DONE`), then:
    ```
    gh pr view <m> --repo IronbellyOrg/IronClaude --json url,headRefOid,reviewDecision,latestReviews,statusCheckRollup
    bash <poll-ci-checks.sh> --pr <m> --repo IronbellyOrg/IronClaude
@@ -151,7 +151,7 @@ A `fail` line of `release.sh` (`CHECK <name> fail why=<token>`) or a failed type
 | `jq_missing` | `jq` is not installed; install it and run `/sc:release X.Y.Z` again |
 | `fetch_failed`, `ls_remote_failed`, `gh_failed`, `gh_unreadable` | a read of git or GitHub failed or printed nothing readable; name the token, check the network and `gh auth status`, run again |
 | `staging_missing`, `release_missing` | the staging or release branch is missing on origin; say which and stop |
-| `branch_checked_out_elsewhere`, `checkout_failed`, `inside_checkout`, `local_branch_ahead`, `frozen_head_missing` | the temporary checkout of `open` could not be made or removed; give the token and its `msg=`, nothing was written to the project |
+| `branch_checked_out_elsewhere`, `checkout_failed`, `inside_checkout`, `local_branch_ahead`, `frozen_head_missing` | the temporary checkout of `open` could not be made or removed; give the token and its `msg=` or `folder=`, nothing was written to the project; `branch_checked_out_elsewhere` carries `folder=` naming the checkout that holds the branch: `open` removes its own older leftover itself, so this stop means another checkout holds it, and the owner removes that one by hand |
 | `merge_commit_unreadable`, `tag_commit_unreadable` | a commit that the merge or the tag names cannot be read; run `release.sh state X.Y.Z` and report its word |
 | `merge_refused` | the pinned merge was refused; never retried: the owner merges it by hand in GitHub with the Merge commit button, then runs the command again |
 | `tag_create_failed`, `tag_compare_failed` | the local tag was not made, or its commit could not be read; no push happened; report it, the script never deletes or moves a tag (a tag that names another commit is the `MERGE_SHAPE` stop) |

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
