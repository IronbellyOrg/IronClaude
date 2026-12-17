d0ee057ddb1fe8b8e5ade0a7fa0184a67452bbe8
Review one task for spec compliance.

Task brief: ## Task 4: Read pull requests 944 and 946 at the pin and check each criterion of issue 891 against the code
The full task text is in the plan file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md, lines 74 to 87 (the heading above to the line before the next heading); read it there. Writes: `register`, `./artifacts/evidence-891.md`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.
Its acceptance criteria, with their ids in source order:
T4.AC1: `./artifacts/evidence-891.md` lists every acceptance criterion of #891 verbatim, each marked `built` with `path:line` at the pin, partial with the missing part, `not built` or `UNVERIFIED`, and answers each question above with a `path:line` or `UNVERIFIED`.
T4.AC2: The register has rows for #944, #946 and #943 with state, merge SHA and date, and no source has two rows.
T4.AC3: The feed names every gap entry that #891, #944, #946 or #943 changes, with the sub-claim IDs.
T4.AC4: Every gap-N section is byte-equal to its `T1` hash.
Global constraints: the plan's `## Constraints` section, in full: Read lines 18 to 29 of /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md (it is the only constraint section; the plan has no out-of-scope or non-goal section)
Start sha: d0ee057ddb1fe8b8e5ade0a7fa0184a67452bbe8
Diff against the start snapshot: the full diff is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/review-inputs/T4-diff-3-2.txt (line 1: the start sha; line 2: the reviewed tree; then `git diff` output of the start tree against the reviewed tree for the task's touched paths; untracked files appear as new files). Read it. The files themselves are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-761
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/issues/761/gap-coverage-761.draft.md b/.dev/issues/761/gap-coverage-761.draft.md
index 31308dd8b..05441e783 100644
--- a/.dev/issues/761/gap-coverage-761.draft.md
+++ b/.dev/issues/761/gap-coverage-761.draft.md
@@ -277,7 +277,7 @@ Columns: ID, kind, repo, number or path, URL, state at read time, revision, read
 | S-250 | issue | IronClaude | #954 | https://github.com/IronbellyOrg/IronClaude/issues/954 | OPEN | updatedAt 2026-11-30T20:14:49Z | 2026-11-30T23:23:05Z | title "[FEATURE] Keep each worker's return contract before its worktree is removed (superclaude contract keep)"; created 2026-11-30T20:14:46Z, after the draft's read; body read in full, 0 comments; no assignee, label enhancement; project 2 St
 | S-251 | issue | IronClaude | #957 | https://github.com/IronbellyOrg/IronClaude/issues/957 | OPEN | updatedAt 2026-11-30T21:09:22Z | 2026-11-30T23:23:05Z | title "[FEATURE] Plan approval by exception: approve the whole plan stage once and bind the final plan hash at the implement boundary"; created 2026-11-30T21:09:09Z, after the draft's read; body read in full, 0 comments; no assignee, label en
 | S-252 | pull request | IronClaude | #959 | https://github.com/IronbellyOrg/IronClaude/pull/959 | MERGED into `integration` 2026-11-30T23:07:02Z, after the pin | updatedAt 2026-11-30T23:07:02Z; merge commit `a1b03269e51e0717eab0daab3d844475359968df` | 2026-11-30T23:24:33Z to 23:24:54Z | title "test(coordinator): simulated API-error detection and recovery run (issue 901 follow-up)"; created 2026-
-| S-253 | git reads at the pin (post-baseline) | IronClaude | `02076ed80ce47ac078d15bfacec47827b6722953` (`origin/integration` fetched 2026-11-30T21:15Z, the merge commit of PR #948) | https://github.com/IronbellyOrg/IronClaude/tree/02076ed80ce47ac078d15bfacec47827b6722953 | tracked at the pin | `02076ed80ce47ac078d15bfacec47827b6722953` | 2026-12-01T00:09:50Z to 00:28:04Z | Task 4 reads with `gi
+| S-253 | git reads at the pin (post-baseline) | IronClaude | `02076ed80ce47ac078d15bfacec47827b6722953` (`origin/integration` fetched 2026-11-30T21:15Z, the merge commit of PR #948) | https://github.com/IronbellyOrg/IronClaude/tree/02076ed80ce47ac078d15bfacec47827b6722953 | tracked at the pin | `02076ed80ce47ac078d15bfacec47827b6722953` | 2026-12-01T00:09:50Z to 00:41:36Z | Task 4 reads with `gi
 | S-254 | board field list (host command) | IronbellyOrg | Project 2, fields | https://github.com/orgs/IronbellyOrg/projects/2 | list returned at read time | no revision | 2026-12-01T00:09:36Z to 00:09:39Z | `gh project field-list 2 --owner IronbellyOrg --format json --limit 100`: limit 100, count 18, total 18 (`totalCount`), complete; the field `Status` (`PVTSSF_lADODPJUp84Bo16jzhnUH9o`) has the
 
 ### Corrections re-checked at the baseline (FR-4.12)
diff --git a/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md b/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md
index aad3d3757..ffd9bd928 100644
--- a/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md
+++ b/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md
@@ -263,3 +263,4 @@ no change | T4 | git diff -U0 44e877319 02076ed80ce47ac078d15bfacec47827b6722953
 no change | T4 | git diff -U0 44e877319 02076ed80ce47ac078d15bfacec47827b6722953 -- docs/designs/issue-watcher-status-pipelines.md src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md | no change: gap-18 G18.c7: design line 19 (the Research row with one local commit at level full) and launch-prompt.md:28 ("Make no commit", pin line 34) are in no hunk, and the new Plan and Implement
 queue | T4 | ./artifacts/evidence-891.md line 67 (E-17) | gap-18, a new docs sentence that none of the entry's seven sub-claims names: issue-watcher.md:15 and issue-watcher-setup.md:181 at the pin say a person's move to Implement re-arms a claimed issue, while the code needs an approver's move (PR #946 leaves both lines open as Medium follow-ups); a later task decides whether gap 18 gains a sub-c
 queue | T4 | ./artifacts/evidence-891.md line 68 (E-18) | conflicts K-3 (stage flow): side B (#891) is CLOSED completed with its chain and Implement trigger built at the pin by PR #944, side A (#772 (a) and (b)) still has no answer, the second conflict (the launch prompt) is narrowed by launch-prompt.md pin line 31, and the ship-gate bullet still holds for #891's body; affected lines: 2033 (index
+change | T4 | evidence-891.md line 18 (R-12, re-run at 00:41:36Z) | register row S-253: read-time window corrected to end at 2026-12-01T00:41:36Z (repair of review finding F3.1) | register (S-253) | 2026-12-01T00:51:31Z
diff --git a/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt b/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt
index 87525ef58..80ab2f3b9 100644
--- a/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt
+++ b/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt
@@ -2,4 +2,4 @@ T0 whole=b3c0bbadc44118a78c2c7be57d0ac9811704a8c5d638ba9f44cf06fc07e1f19c sectio
 T1 whole=822d158752372c36eb593819bea2d6674bd775c06ace2cae2b5b7e0d15c93a8c section:header=313cafc0b693cc3460ec7d37eceae2998c79f35bbc1805f64bfb8f3f7cddf5c5 section:register=94bbd7b14ae3cd725eb2f7d6ba3370295b944bda24d443dadf57e566dbcc768d section:summary=b4b6e1635d5b335ffb34e2411cd53fe4e0a448e1f81d19591a700a952766bbaf section:gap-1=bbda43119abb5ce4569fe34041c5b344673b5e8fbb5450c433734f9f4716f715 sec
 T2 whole=300d619b3df1f13e241ee36e8fa9fd5f4bfd628768451bb59a752d47d35102fa section:header=313cafc0b693cc3460ec7d37eceae2998c79f35bbc1805f64bfb8f3f7cddf5c5 section:register=e2e704a7a93ddecde98e863a84d55406860a6231ccf277a7f7f20f016a27e6ac section:summary=b4b6e1635d5b335ffb34e2411cd53fe4e0a448e1f81d19591a700a952766bbaf section:gap-1=bbda43119abb5ce4569fe34041c5b344673b5e8fbb5450c433734f9f4716f715 sec
 T3 whole=e1299b1e67846d94904ef0d20ce3e3891083607b4438bb2ff373d243e18f109e section:header=313cafc0b693cc3460ec7d37eceae2998c79f35bbc1805f64bfb8f3f7cddf5c5 section:register=e38203fa05f2d972bf53c6ef3ea9adbaf89ee6d6a72107666a09e41ef7a07afd section:summary=b4b6e1635d5b335ffb34e2411cd53fe4e0a448e1f81d19591a700a952766bbaf section:gap-1=bbda43119abb5ce4569fe34041c5b344673b5e8fbb5450c433734f9f4716f715 sec
-T4 whole=90131efc7f9666d7f80c0abafee37a95466052da76d38de4781eb7ac8697aba4 section:header=313cafc0b693cc3460ec7d37eceae2998c79f35bbc1805f64bfb8f3f7cddf5c5 section:register=11b3ad1ca39402e81e9739519cf54a7dbef5a8a3fd81f632b497bb8f5e7d17a1 section:summary=b4b6e1635d5b335ffb34e2411cd53fe4e0a448e1f81d19591a700a952766bbaf section:gap-1=bbda43119abb5ce4569fe34041c5b344673b5e8fbb5450c433734f9f4716f715 sec
+T4 whole=a2fc6f2dbb88a9f35e1dd3547cf967a9d1cb9a96c1bbdbaed1e873311b1e553c section:header=313cafc0b693cc3460ec7d37eceae2998c79f35bbc1805f64bfb8f3f7cddf5c5 section:register=ea9476a3bf9247f5b024c3680d66a1f4dd1869d6e33b6c6d1e64007905620460 section:summary=b4b6e1635d5b335ffb34e2411cd53fe4e0a448e1f81d19591a700a952766bbaf section:gap-1=bbda43119abb5ce4569fe34041c5b344673b5e8fbb5450c433734f9f4716f715 sec
Earlier blocking findings of this start (empty on the first review): F3.1 sev=blocking trigger=B2 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:280 anchor=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/evidence-891.md:18 chk=n,y,n,n family=register-read-time fix=change the read-time column of row S-253 from "2026-12-01T00:09:50Z to 00:28:04Z" to end at 00:41:36Z, the last read at the pin that evidence-891.md records first=A3 origin=new: row S-253 gives its reads at the pin a window ending 00:28:04Z, while evidence-891.md:18 (R-12) records a re-run at 00:41:36Z of reads the row covers.
Saved-probe re-check hit locations (may be empty): .dev/issues/761/gap-coverage-761.draft.md:280:| S-253 | git 
.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/ar
.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/ar
.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/ar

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
