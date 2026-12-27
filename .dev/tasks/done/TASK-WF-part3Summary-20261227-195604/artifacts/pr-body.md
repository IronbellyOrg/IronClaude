## In plain words

Background: an audit of the `sc-issue-protocol` skill (the scripts behind `/sc:issue`) listed robustness faults. This is part 3 of 4 and covers 13 of them: files that could be left damaged or unreadable, checks that trusted the wrong thing, and failures reported as success or as a crash.
What each answer does: Merge: the fixes below ship. Do not merge: nothing changes and the faults stay.
Risks: a few commands now refuse where they went on before (listed under "What behaves differently"). Editing `eval_allowed_files.py` changes a hash frozen by the finished eval of issue 1616. `verify --stage inputs` and `select` on that eval's folder already refused before this change (the frozen hashes differ from `integration`), and this adds another difference.

## Findings

- C-0802 (`estimate_lookup.py`): the estimate summary and result record are written and restored through a temporary file with a random name, keeping the file's permissions. <commit>
- C-0803 (`estimate_lookup.py`): partly fixed. A project copy of the estimate agent is accepted against the repository's own file only when the checkout's `origin` is exactly `IronbellyOrg/IronClaude`; the path is still written in pieces, because three tests forbid the joined form in skill files. <commit>
- C-0804 (`eval_allowed_files.py`): `select` recomputes the report and refuses with `results-stale` when `results.json` does not match it. <commit>
- C-0805 (`eval_allowed_files.py`): the proxy counts as ready only when the process it started is running and says it is listening on that port. <commit>
- C-0807 (`issue_criteria.py`, `precedent_lookup.py`): rewriting a file keeps its permissions. <commit>
- C-0808 (`issue_criteria.py`): `append` into an unclosed code block exits 3 and writes nothing. <commit>
- C-0809 (`issue_prepare.py`): the repository name in the watcher config and the defaults file is matched without regard to letter case. <commit>
- C-0810 (`issue_prepare.py`): a failed read of the issue's fields is reported as `lookup failed` or `field not checked`, never as unset, and nothing is posted on it. <commit>
- C-0812 (six scripts): command output that is not valid UTF-8 no longer raises. <commit>
- C-0814 (`orca_worktree.py`): the launch report names pre-push hook version 6 and all four protected branches. <commit>
- C-0816 (`orca_worktree.py`): `enforce --level full-submit` refuses a worktree that is not on the issue's branch, and the module text lists `enforce` and the three missing `prompt` options. <commit>
- C-0817 (`precedent_lookup.py`): a closing reference without a repository no longer crashes the lookup, and an invalid derived entry is reported as `bad_entry`. <commit>
- C-0818 (`precedent_lookup.py`): the revert check ignores letter case. <commit>

## What behaves differently

- `select` can now refuse with `results-stale`; `append` can now exit 3; `enforce --level full-submit` can now refuse with `W-LAUNCH-FAILED`. The coordinator's handoff step calls `enforce` on the issue's own worktree, which passes.
- The estimate `preflight` now says not to run the estimate agent when, in a checkout of another repository, the project copy matches only that repository's own file.
- The eval's proxy start now refuses with `proxy-not-ready` when the process it started is not the one listening.
- The priority check can now read `field unread` and end `unchecked (field not checked)`; one line in `refs/labels.md` says so.

## Known note

- That new line in `refs/labels.md` says a failed read-back "ends the same way". This is about the priority check line; the field items then read `not applied after write`.

## Scope

Part 4 stays open inside this issue.

Refs IronbellyOrg/IronClaude#1777

🤖 Generated with [Claude Code](https://claude.com/claude-code)
