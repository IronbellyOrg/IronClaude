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
