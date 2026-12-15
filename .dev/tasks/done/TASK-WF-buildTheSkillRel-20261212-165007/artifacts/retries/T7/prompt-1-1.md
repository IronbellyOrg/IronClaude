63db0be41d56e20f46f8bea27dd0243d92d1c62f
Review one task for spec compliance.

Task brief: Task 7 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (section "## Task 7: Add the tag subcommand with create, compare, push and prove", plan lines 116-128; read them). Work asked: in `src/superclaude/skills/sc-release-protocol/scripts/release.sh` add `tag <version> --go <sha8> --title "<short description>"`. Order: ORIGIN; `state` is MERGED or TAGGED; PR_SELECT unless a merged pull request exists with this version, a head equal to the current staging tip and a head that starts with `--go`; find the merge commit M two ways (a first-parent walk of the release branch, capped at 200 commits and stated in a `shortcut:` comment, for the commit whose second parent starts with `--go`, and `mergeCommit.oid` of the merged pull request; the two must agree, else MERGE_SHAPE); `shape`; `record.sh check --head <M^2>` with the same version (RECORD, which also gives `parent=<n>`); CHECKS on the merged pull request; read the remote tag by exact ref (peels to M prints `already_final`, elsewhere is MERGE_SHAPE, a local tag with another peel stops and tells the owner; a local tag that peels to M and is not on the remote skips `git tag -a` and goes to compare and push); then `git tag -a vX.Y.Z <M> -m "Release vX.Y.Z - <title> (parent issue #<n>)"`, compare `git rev-parse vX.Y.Z^{commit}` with M, `git push origin vX.Y.Z`, and prove the remote with `git ls-remote origin 'refs/tags/vX.Y.Z^{}'` and `git cat-file -t vX.Y.Z` printing `tag`. The script never deletes or moves a tag. Extend `tests/skills/test_release_protocol.py`. Builder's choices to judge against the plan: the remote-tag read happens BEFORE the record and CHECKS checks (when the tag is already on the remote the parent issue may already be closed and `record.sh check` would refuse; the design says the parent number is then read from the tag message); state DONE prints `already_final` at once; the merged-pull-request lookup was factored out of `state` into `find_merged_pr` (shared); the two writer functions are `do_merge` and `do_tag`. Design reference: `.dev/designs/20261210-release/design.md` sections 7, 9 and 10 (untracked, read-only).
AC ids in bullet order:
T7.AC1: A stub release pull request merged by someone else as a two-parent merge of the record commit makes `state` print `MERGED` and `tag` create the tag; the same pull request merged as a squash, with another head, or with a red or empty check list stops with `MERGE_SHAPE`, `RECORD` or `CHECKS` and the log shows no `git tag` call (issue criteria REQ-1269002, REQ-1269003 and REQ-1269004).
T7.AC2: The create, compare, push, prove order is asserted from the call log, and a rerun after a crash at each step prints `already_final` or resumes without a second tag.
T7.AC3: A local tag with another peel stops and the script makes no delete or move call.
T7.AC4: A test with an older untagged merged pull request of the same version, and a `--go` that names the newer staging head, shows `tag` stopping with `PR_SELECT` when the go names the older head and passing when it names the newer one (second review M7).
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach.
Start sha: 63db0be41d56e20f46f8bea27dd0243d92d1c62f
Diff against the start snapshot: Both files are untracked; the review package is their full current contents. Start snapshot tree 63db0be41d56e20f46f8bea27dd0243d92d1c62f holds the Task 6 versions: compare with `git show 63db0be41d56e20f46f8bea27dd0243d92d1c62f:<path> | diff - <path>` for `src/superclaude/skills/sc-release-protocol/scripts/release.sh` and `tests/skills/test_release_protocol.py`. You may run read-only commands and the test suite (no edits, no git writes; the tests build their own temporary repositories under pytest's temp folder): `uv run pytest tests/skills/test_release_protocol.py -q` (about 45 s), `-k tag`, `bash -n` on the script, `uv run ruff check tests/skills/test_release_protocol.py`. Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill. Codegraph context: index_state=fresh checked_at=2026-12-14T19:48:09Z; graph rows are leads only.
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
