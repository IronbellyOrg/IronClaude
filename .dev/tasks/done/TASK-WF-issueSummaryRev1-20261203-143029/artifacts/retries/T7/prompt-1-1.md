38698a5658b6a93fa435ef84b8f0b498de8f6a9a
Review one task for spec compliance.

Task brief: 
## Task 7: Write the reply for the Codex thread on PR 1125

Depends on: Task 5

Write `./artifacts/pr1125-thread-reply.md` in this package: the reply text for the Codex security thread at https://github.com/IronbellyOrg/IronClaude/pull/1125#discussion_r4782991563. It states which refusals now exist (off-branch push in both layers, forced add), that the branch is read from the worktree by the script on both routes, what is still not covered (the `.gitignore` edit route and the rename-then-plain-add route, with the approved-path list as the follow-up), and the pull request that carries the fix once its number is known. The executor does not post it and does not resolve the thread; the coordinator posts the reply and resolves the thread after merge, and records that in the issue's result file.

Acceptance criteria:
- The file exists under `./artifacts/`, names both guard layers and the message ids `LL-OFF-BRANCH`, `LL-FORCE-ADD` and `L2-OFF-BRANCH`, and states both declared limits from Task 4.
- The file names the coordinator as the owner of posting and resolving; nothing is posted to GitHub by this task.

Global constraints: 

- Level records for `worktree` and `full` stay exactly one word; only a `full-submit` record gains a second line holding the branch. No lower level gains a permission or a new refusal, and a launch at `worktree` or `full` must behave exactly as today.
- Fail closed: a `full-submit` record whose second line is missing or invalid allows commits but refuses every push, in both layers.
- The branch is never taken from agent-typed text. It is read from the worktree with `git -C <worktree path> symbolic-ref --short HEAD` by the script that writes the record, and must be the issue's own branch: its last path component is `issue-<N>` or starts with `issue-<N>-`.
- Forced-add handling is the narrower option the issue allows (refuse the forced add at level full-submit). An approved-path list is not built; the limits of the refusal are declared in the design document.
- Each hook script under `src/superclaude/hooks/scripts/` has a byte-identical copy under `plugins/superclaude/hooks/scripts/`; every task that edits a script copies it over its mirror. Edit installed primitives under `src/superclaude/` only; run `make sync-dev` afterwards and stage nothing under `.claude/`.
- Posting to GitHub, including the reply on the PR 1125 thread, is the coordinator's step and is not done by the executor.

Start sha: 38698a5658b6a93fa435ef84b8f0b498de8f6a9a
Diff against the start snapshot: 
New untracked file (full contents), .dev/tasks/to-do/TASK-WF-issueSummaryRev1-20261203-143029/artifacts/pr1125-thread-reply.md:

# Reply for the Codex security thread on PR 1125 (issue 1143)

Thread: https://github.com/IronbellyOrg/IronClaude/pull/1125#discussion_r4782991563 (attached to `src/superclaude/cli/issue_pipeline/handoff.py` line 528).

Owner of posting and resolving: the coordinator, after the pull request that fixes this is merged. The executor that wrote this file posts nothing and resolves nothing. The coordinator records the post in the issue's result file.

## Text to post

The three commands in the finding are now refused for a launched session at level full-submit, in both guard layers. The fix is in pull request <number of the pull request that carries the fix; fill in when it is open>.

- `git push origin HEAD:attacker-controlled-branch` and any push to another branch: the launch-level guard (first layer) refuses it with `LL-OFF-BRANCH`, and the git pre-push hook (second layer) refuses it with `L2-OFF-BRANCH`. A full-submit session may push only the branch recorded for its issue, and only from that branch or from `HEAD`. With no usable recorded branch it pushes nothing, though it can still commit. The refusals for `main`, `master` and `integration` are unchanged and still come first, and levels below full-submit are unchanged.
- The recorded branch is not typed by an agent. The script that writes the launch record reads it from the issue's worktree (`git symbolic-ref`) and refuses anything that is not the issue's own branch (`issue-<N>` or `issue-<N>-...` as the last path component). The launch route and the coordinator route (`pending --level full-submit --number <N> --worktree <path> --handoff-branch <branch>`) use the same check. The flag is spelled `--handoff-branch` because an existing test forbids the string `--branch` in that script.
- `git add -f .env`: the first layer refuses it with `LL-FORCE-ADD`. It also refuses the forms that stage or store ignored files the same way (`git add --force` and its prefixes, short-option clusters holding `f`, `git apply --index`, `--cached`, `-3` and `--3way`, `git stash -a` and `--all`). It checks every `git` word of a command, so `find ... -exec git add -f {} +` is seen, and it refuses an add, apply or stash whose options contain a variable, a substitution, a glob or a brace, because the guard cannot read the option behind them.

## What is still not covered (declared limits)

- Editing `.gitignore` so a secret is no longer ignored, then a plain `git add`.
- Copying or renaming an ignored secret to a name that is not ignored, then a plain `git add`.

Both need a check of the committed paths against an approved list. That is the follow-up that would close them; this fix takes the narrower option the issue allows (refuse the forced add) and does not build the path list.

## After posting

Resolve the thread only when the pull request is merged and the coordinator accepts the two declared limits above, or when a follow-up issue for the approved-path list exists.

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
