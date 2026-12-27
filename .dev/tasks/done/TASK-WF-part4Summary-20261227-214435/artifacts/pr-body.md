## In plain words

Background: an audit of the `sc-issue-protocol` skill (the scripts behind `/sc:issue`) listed robustness faults. This is part 4 of 4 and covers the five that cut across scripts: half-written state files, uneven checks of the repository name, commands that could hang, three readers of one settings block, and two scripts that only work in this repository.
What each answer does: Merge: the changes below ship. Do not merge: nothing changes and the faults stay.
Risks: the repository name check is now stricter than GitHub (see C-0857), and two recorded freezes of earlier experiments do not match (see "Also affected").

## Findings

- C-0856: fixed. A new helper, `atomic_file.py`, replaces a file in one step. It is used by `estimate_filter.py` (input and pointer), `merge_related_issues.py`, `build_shortlist.py`, `fetch_candidates.py`, `issue_prepare.py` (`write_out`) and `eval_allowed_files.py` (`write_json`); `build_shortlist.py` also looks every number up before it deletes the old group files. A read-only target is refused, and a device or anything under `/dev` or `/proc` is written in place. The writers that were already atomic keep their own rules. <commit>
- C-0857: fixed. One repository pattern, that of `issue_prepare.py`, is used by eight scripts and refuses before any process starts. It refuses a name that starts with `.`, `_` or `-` or is over 100 characters, and an owner that starts with `-`, holds `_` or `.`, or is over 39. A `.github` repository is the realistic case: a claim there would assign the issue and then stop at the ClickUp step. <commit>
- C-0858: fixed. The `git` and `gh` starts that had no time limit now have one, and an expiry is that script's ordinary failure; the trial's `report` fails instead of printing an empty count. <commit>
- C-0859: fixed. One function in `estimate_lookup.py` finds the constants block for `apply`, `classify` and the estimate filter; a fenced example that only mentions the word no longer counts. <commit>
- C-0860: not a defect. `jev_trial.py:1013-1014` (as of `fd2ea381f4`) prints `jev trial: off` where the trial is not set up. `eval_allowed_files.py` must stay beside `issue_allowed_files.py`, which it imports (line 96 at the same commit) and is frozen with, and its tests depend on it.

## Also affected

- The frozen file list of the allowed-files eval (issue 1616) now includes `atomic_file.py`, so one existing test count goes from 7 to 8. That eval's recorded hashes already did not match, and this change adds more differences.
- A measure by `.dev/issues/1104/research/run.py` already refused after part 2 changed `build_shortlist.py`, and this change adds differences: it records hashes of three changed scripts, and its file list lacks `atomic_file.py`.

## Known notes

- A failed write can name the helper's temporary file instead of the target in its error message.
- For `clickup_claim.py`, `find_related_comment.py` and `orca_worktree.py` the new behaviour test would also pass without the change; the test that compares the pattern in all eight scripts still fails without it.
- If `git` is missing altogether, the eval's checkout extraction still ends in a traceback and leaves an empty folder, as before.

Refs IronbellyOrg/IronClaude#1777

🤖 Generated with [Claude Code](https://claude.com/claude-code)
