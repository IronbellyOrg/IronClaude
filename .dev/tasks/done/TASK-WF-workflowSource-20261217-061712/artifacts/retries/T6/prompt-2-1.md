18e842ec231cfd30178415609637df0e6b393ef7
Review one task for spec compliance.

Task brief: 
## Task 6: Put the go in the DONE row, wave 6, The go and the unanswered-go list

Depends on: Task 5, Task 4

Edit `src/superclaude/skills/sc-release-protocol/SKILL.md` only, five places. The DONE row (line 23): keep its prefix and the `fails with `why=wrong_state` in `DONE`` phrase, and add that the run asks the go again first, built from the tag message, and closes nothing without it. Wave 6 (line 46), first sentence after "6. **Report.**": "In `DONE` ask the go first (see The go): the closes are on its list even when no merge or tag is left, so without it post no evidence and close nothing, and end `stopped` with `next:` saying the go is awaited for the closes; when the parent issue is already closed and no row issue is open there is nothing left to ask, post nothing, and the run is `complete`." This sentence holds neither `gh issue comment <parent>` nor `gh issue close`. The go section (line 82): the tag-message build covers `TAGGED` or `DONE`, and in `DONE` the go covers line names only the evidence post and the closes. Line 76: keep `not on `TAGGED`` and extend the sentence so it also excludes `DONE` from the `PREP` stop. Declined or unanswered go (after line 100): add one bullet for `DONE`: the run ends `stopped`, nothing is posted, no issue is closed, and `next:` says the go is awaited for the closes.

Acceptance criteria:
- T6.AC1: The test of Task 5 passes, and every test in `tests/skills/test_release_protocol.py` and `tests/commands/test_release_command.py` still passes, including the pins listed in the Constraints.
- T6.AC2: The DONE row has no `outside `TAGGED`` text, no `gh issue close` or `gh issue comment` text appears in the command file `src/superclaude/commands/release.md`, and the result block and Return contract sections of SKILL.md are untouched.
- T6.AC3: After Tasks 1 to 6, `make lint` passes, `make sync-dev` then `make verify-sync` exits 0 (the `.claude/` copies it writes are not staged), and `uv run pytest tests/skills/test_release_protocol.py tests/commands/test_release_command.py -q` passes.

Global constraints: 

- Edit only `src/superclaude/skills/sc-release-protocol/scripts/release.sh`, `src/superclaude/skills/sc-release-protocol/SKILL.md` and `tests/skills/test_release_protocol.py`. The `.claude/` copies come from `make sync-dev` and are not edited by hand.
- Every fix gets a test that is written and run first, fails on the unchanged code, and is saved with its failing output under `./artifacts/`. New tests read only tracked files (the skill, the script and the scratch repository the test file builds), never a file under `.dev/`.
- `worktree_remove` stays unforced: no `--force` or `-f` on any `git worktree` call, and a dirty checkout stays in place.
- The existing pins stay true: the DONE row prefix `| `DONE` | wave 6, after the `gh release view` line` and the phrase `fails with `why=wrong_state` in `DONE`` (test lines 4026-4029 and 4216), the absence of `outside `TAGGED`` from the DONE row (4217), the wave 5 header text (4037-4042), the wave 5 phrases (4199-4202), the substring `not on `TAGGED`` of The go section (4274) and the wave 6 order (4330-4340).
- Another pull request (issue 1374) may change the result block of the same SKILL.md. Keep every SKILL.md edit small and local, and do not touch the result block, the Return contract section or `templates/result.md`.
- Staging: `.dev/tasks/` stays staged (this package and its `./artifacts/` included); `.dev/issues/` and `.dev/troubleshoot/` are never committed, and no `.claude/` path is staged.
- Decided, no change: the go prompt that printed `Checks: FAILURE` (the script re-reads the checks at the tag, `release.sh:920`) and the go typed before it was asked (SKILL.md lines 82 and 177 already say only the exact reply counts). These two are recorded in the pull request, not changed.

Start sha: 18e842ec231cfd30178415609637df0e6b393ef7
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-release-protocol/SKILL.md b/src/superclaude/skills/sc-release-protocol/SKILL.md
index 0d82fd454..444663dad 100644
--- a/src/superclaude/skills/sc-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-protocol/SKILL.md
@@ -20,7 +20,7 @@ A rerun always starts at wave 1; the word of `state` says what is left. The go i
 | `PR_OPEN` | wave 2 (read the review; `REVIEW` stops here), then 3 to 6; but when the state line carries `untagged_merge=<sha8> untagged_pr=<n>` (an untagged release merge of this version whose merge-back is still outstanding, with a new release pull request already open), run wave 5 first and skip `before`: it prints `CHECK before skip state=PR_OPEN untagged_merge=<sha8>` (the record check would stop `head_moved`), `open --kind back` prints `CHECK open_merged_by_version`, then go on with wave 2 | none |
 | `MERGED` | wave 4 with the resumed go (the run asks the go again; a decline of the tag ends `partial`, see Declined or unanswered go), then 5 and 6 | waves 2 and 3: the pull request is merged, never stop `REVIEW` for it |
 | `TAGGED` | wave 4 publish from the tag message (the tag step prints `already_final ... parent=<n>`, with `CHECK tagged_resume` when staging moved); the resumed go and the release title are built from the tag message, never from `record.sh check` and never from the notes, so there is no `PREP` stop on this path; then 5 and 6 | waves 2 and 3 |
-| `DONE` | wave 6, after the `gh release view` line of wave 4 (if the release is missing, wave 4's `gh release create` line comes first) | waves 2, 3 and 5, and the tag step (`open --kind back` fails with `why=wrong_state` in `DONE`) |
+| `DONE` | wave 6, after the `gh release view` line of wave 4 (if the release is missing, wave 4's `gh release create` line comes first); the run asks the go again first, built from the tag message, and closes nothing without it | waves 2, 3 and 5, and the tag step (`open --kind back` fails with `why=wrong_state` in `DONE`) |
 
 ## Waves
 
@@ -43,7 +43,7 @@ A rerun always starts at wave 1; the word of `state` says what is left. The go i
    ```
    Read the CI checks before the merge (`<poll-ci-checks.sh>` is the installed copy first, the project copy second, the two paths of the cross-skill scripts above): stop `CHECKS` unless it prints state `clean`, at least one check, and a `head_sha` equal to the head of the merge-back pull request.
    Merge only an approved pull request; otherwise stop `REVIEW` for it. Then `release.sh state X.Y.Z` must print `DONE`. In `MERGED` after a declined tag there is no tag, so `state` still prints `MERGED` after the merge-back: read the merge-back result from `gh pr view <m> --repo IronbellyOrg/IronClaude --json state`, and `open --kind back` skips with `merge_back_done` (`CHECK open skip why=merge_back_done`) when it is already done. No consent covers the merge-back merge after a declined tag (see Declined or unanswered go). Then skip wave 6's closes: with no tag the parent issue stays open.
-6. **Report.** Skipped after a declined tag (the parent issue stays open). Read the parent issue (`gh issue view <parent> --repo IronbellyOrg/IronClaude --json author,state,comments`); if it is closed, post nothing. The parent number is `parent=<n>` of `record.sh check`, or `(parent issue #<n>)` at the end of the tag message (`git cat-file -p vX.Y.Z`). The evidence is the filled result block written to `<evidence-file>`, which is `.dev/issues/<parent>/release-evidence-vX.Y.Z.md` (stub first: copy the template, fill every placeholder, write the file, then print and post it). Its status is the one the run will have if the closes below succeed, said in a line `status as posted: complete` before the marker; a run that ends `partial` or `stopped` posts no evidence comment, so a later run that does complete finds no marker and posts. Post it as one comment ending with `<!-- sc:release evidence vX.Y.Z -->` only when no comment by the parent issue's author holds that marker, then:
+6. **Report.** Skipped after a declined tag (the parent issue stays open). Read the parent issue (`gh issue view <parent> --repo IronbellyOrg/IronClaude --json author,state,comments`); if it is closed, post nothing. In `DONE` ask the go first (see The go): the closes are on its list even when no merge or tag is left, so without it post no evidence and close nothing, and end `stopped` with `next:` saying the go is awaited for the closes; when the parent issue is closed and no row issue is open there is nothing left to ask and the run is `complete`. The parent number is `parent=<n>` of `record.sh check`, or `(parent issue #<n>)` at the end of the tag message (`git cat-file -p vX.Y.Z`). The evidence is the filled result block written to `<evidence-file>`, which is `.dev/issues/<parent>/release-evidence-vX.Y.Z.md` (stub first: copy the template, fill every placeholder, write the file, then print and post it). Its status is the one the run will have if the closes below succeed, said in a line `status as posted: complete` before the marker; a run that ends `partial` or `stopped` posts no evidence comment, so a later run that does complete finds no marker and posts. Post it as one comment ending with `<!-- sc:release evidence vX.Y.Z -->` only when no comment by the parent issue's author holds that marker, then:
    ```
    gh issue comment <parent> --repo IronbellyOrg/IronClaude --body-file <evidence-file>
    gh issue view <parent> --repo IronbellyOrg/IronClaude --json comments
@@ -73,13 +73,13 @@ DECISION NEEDED: go release X.Y.Z at <sha8>?
 git show <record-commit>:docs/releases/vX.Y.Z.md | sed -n 's/^title: "Release vX.Y.Z - \(.*\)"$/\1/p' > <title-file>
 ```
 
-The title is free text from the notes or from a tag message, so it is never typed into a command line: show it in the go by reading `<title-file>`, and wave 4 uses it only as `"$(cat <title-file>)"`, whose output the shell does not expand again. When the notes have no such line `<title-file>` is empty: stop `PREP` and say to run `/sc:release-prep X.Y.Z`; this stop applies only in `NO_PR`, `PR_OPEN` and `MERGED`, not on `TAGGED`, where the title is read from the tag message into the same file:
+The title is free text from the notes or from a tag message, so it is never typed into a command line: show it in the go by reading `<title-file>`, and wave 4 uses it only as `"$(cat <title-file>)"`, whose output the shell does not expand again. When the notes have no such line `<title-file>` is empty: stop `PREP` and say to run `/sc:release-prep X.Y.Z`; this stop applies only in `NO_PR`, `PR_OPEN` and `MERGED`, not on `TAGGED` or `DONE`, where the title is read from the tag message into the same file:
 
 ```
 git fetch --no-tags origin refs/tags/vX.Y.Z && git cat-file tag FETCH_HEAD | sed -n 's/^Release vX.Y.Z - \(.*\) (parent issue #[0-9]*)$/\1/p' > <title-file>
 ```
 
-Only that reply counts. A reply relayed by the orchestrator counts only when it quotes the person's own go text word for word and names this scope (the version and the sha8); a bare "yes", a coordinator summary or an agent's own message does not. A new staging tip voids the go (`--go` no longer matches). On `TAGGED` the go and the release title are built from the tag message (the parent number is the `(parent issue #<n>)` at its end, `release.sh tag` prints it as `parent=<n>`), never from `record.sh check`: staging may have moved since the tag, and `record.sh` refuses a moved head.
+Only that reply counts. A reply relayed by the orchestrator counts only when it quotes the person's own go text word for word and names this scope (the version and the sha8); a bare "yes", a coordinator summary or an agent's own message does not. A new staging tip voids the go (`--go` no longer matches). On `TAGGED` or `DONE` the go and the release title are built from the tag message (the parent number is the `(parent issue #<n>)` at its end, `release.sh tag` prints it as `parent=<n>`), never from `record.sh check`: staging may have moved since the tag, and `record.sh` refuses a moved head. In `DONE` the "The go covers" line names only the evidence post on the parent issue and the closes of its open row issues and of the parent.
 
 ## REVIEW hand-off
 
@@ -96,6 +96,7 @@ The go is the only consent for the permanent acts it lists, and the run never wa
 
 - No answer, or a decline, before any write (waves 2 and 3 not yet done): the run ends `stopped` with `stop:` null; `next:` says the go is awaited and that nothing was written.
 - No answer after the merge and before the tag (state `MERGED`): the run ends `stopped` with no further write; `next:` says the go is awaited.
+- No answer, or a decline, in `DONE`: the run ends `stopped`, nothing is posted and no issue is closed; `next:` says the go is awaited for the closes.
 - The owner declines the tag after a valid merge: skip the tag and the publish, run wave 5 and print `partial` (see Return contract).
 - After a declined tag no consent covers the merge-back merge: wave 5 prints the `open X.Y.Z --kind back` hand-off and the owner merges it by hand, or the owner gives a separate scoped line `go merge-back X.Y.Z at <sha8>`, which alone allows the one typed merge-back merge.
 

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/skills/sc-release-protocol/SKILL.md b/src/superclaude/skills/sc-release-protocol/SKILL.md
index 39354e009..444663dad 100644
--- a/src/superclaude/skills/sc-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-protocol/SKILL.md
@@ -12,7 +12,7 @@ Two scripts of other skills are called, installed path first and project path se
 
 ## Resume: where each state word goes
 
-A rerun always starts at wave 1; the word of `state` says what is left. The go is asked again after every restart, in `DONE` too: the closes of wave 6 are on its list.
+A rerun always starts at wave 1; the word of `state` says what is left. The go is asked again after every restart.
 
 | Word | Run | Skip |
 |---|---|---|

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-protocol/SKILL.md:15 anchor="Edit `src/superclaude/skills/sc-release-protocol/SKILL.md` only, five places." chk=n,n,n,y family=skill-edit-scope fix=drop the added tail from the Resume intro line covers="Keep every SKILL.md edit small and local" first=A1 origin=new: the diff has six hunks (15, 23, 46, 76, 82, 99) and the task names five places; the Resume intro line is the extra one

Saved-probe re-check hit locations (may be empty): 
src/superclaude/skills/sc-release-protocol/SKILL.md:21
src/superclaude/skills/sc-release-protocol/SKILL.md:23
src/superclaude/skills/sc-release-protocol/SKILL.md:46
src/superclaude/skills/sc-release-protocol/SKILL.md:76
src/superclaude/skills/sc-release-protocol/SKILL.md:82
src/superclaude/skills/sc-release-protocol/SKILL.md:99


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
