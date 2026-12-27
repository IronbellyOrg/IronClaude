# Task 7: the trial on five pull requests closed without a merge

Run by the coordinator, not by the worker. The results below are copied from the coordinator's message `msg_7269e1498d0b` (subject "Re: Part 03: Task 6 recorded; Task 7 command line (issue 1673)"; the same text came a second time as `msg_0fa8092e1554`). The worker read both on 2026-12-27 at 02:39 UTC.

## The command

Run in `/home/coder/workspaces/worktrees/IronClaude/issue-1673`:

```
uv run python .dev/eval-workspaces/exp-claim-preflight/collect.py trial-unmerged --prs 1933,1850,1761,439,464
```

- Start: 2026-12-27T02:38:45Z. End: 2026-12-27T02:38:53Z.
- Exit code: 0.
- Checkout, in the coordinator's words: "checkout at 61270085f0 on ironbelly/issue-1673-p03".

## The printed lines

Standard output, word for word as the coordinator sent it (5 lines):

```
pull request 439: its 1 commits and their files came back
pull request 464: its 2 commits and their files came back
pull request 1761: its 2 commits and their files came back
pull request 1850: its 3 commits and their files came back
pull request 1933: its 1 commits and their files came back
```

Standard error: empty (the coordinator's words: "STANDARD ERROR, word for word: (empty)").

## Pull requests that did not come back

None. Every one of the five lines says "came back", so no end record had to be read for a failure and no rerun was asked for.

The worker read the saved end records all the same (local files, no GitHub call), with `/tmp/ic1673/p6/t7-read.py` at 02:39 UTC. The folder `.dev/eval-workspaces/exp-claim-preflight/raw/` holds 14 folders whose names start with `trial-` and nothing else: 5 folders `trial-pr-<number>-commits` (439, 464, 1761, 1850, 1933) and 9 folders `trial-commit-<id>`, which is 1 + 2 + 2 + 3 + 1, the commits the printed lines count. Every one of the 14 `end.json` files says `state: complete`, `reason: ok`.

## The result in one sentence

GitHub returned the commits and their files for 5 of the 5 tried pull requests.

Every tried pull request came back and five were tried (at least three are needed), so the assumption holds by the rule of this task.

## The trial ran before round 1

- The coordinator's check before the run, word for word: ".dev/eval-workspaces/exp-claim-preflight/raw/collection.json did not exist (the raw folder was empty or absent)".
- The worker's local read after the run (02:39 UTC): `raw/collection.json` does not exist, and the experiment folder holds no `cases.jsonl`, `prs.jsonl` or `raw.sha256`.

## Nothing was written to GitHub

The command makes read requests only: it reads the commit list of each pull request and the file list of each commit and saves the replies. The collector and the plan were the frozen ones when the worker read them after the run: `collect.py` sha256 `f363a9693dc03870aa3b826a5ab517ac437051b4dd87e012b65d6e234fecedfb`, `plan.md` sha256 `8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1`. The folder `raw/` is ignored by git (`.dev/eval-workspaces/exp-claim-preflight/.gitignore`, line `raw/`) and enters no commit.
