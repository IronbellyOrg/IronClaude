# T5: what history GitHub keeps (issue 1668, part 01)

## Command

Run by the coordinator in this worktree at 05:02Z on 2026-12-27; its printed result was "found 3 pull requests, saved 3", exit 0.

`cd /home/coder/workspaces/worktrees/IronClaude/issue-1668 && uv run python .dev/eval-workspaces/exp-readiness-verdict/collect.py --repo IronbellyOrg/IronClaude --pr 1906 --pr 1923 --pr 1952 --out .dev/eval-workspaces/exp-readiness-verdict/raw/probe`

## Replies read

| Pull request | File (not in git) | sha256 |
|---|---|---|
| 1906 | raw/probe/pr-1906.json | ee4079f750951c5ba11e826602086a4b46c7a8e771a1436a89e6e7a8801c4018 |
| 1923 | raw/probe/pr-1923.json | f17c8e12cf2cf0351819c5601aa9996ff82b4c1cca8dad8679f960a9bdc425d5 |
| 1952 | raw/probe/pr-1952.json | ab05155156346fe25974e56333dabbf3c2559a2f2a21c42f774a0e6beb4aa342 |

## Each time the rules use

| Time | 1906 | 1923 | 1952 |
|---|---|---|---|
| Pull request opened and merged | present | present | present |
| Marked ready for review | present (2) | present (2) | present (1) |
| Force push | none happened | none happened | none happened |
| Check run start and end | present, 44 of 44 | present, 108 of 108 | present, 22 of 22 |
| Formal review submitted, with commit | present | present | present |
| Thread root and reply time, author, path, original commit | present | present | no threads |
| Trigger comment | present | present | present |
| Edit times of the Codex summary comment | present, 8 | present, 32 | present, 8 |
| Codex clean summary ("Didn't find any major issues"), never edited: creation time and shortened commit id | no such comment | present (2) | present (1) |

## Codex comment edit history

It can be read. Every saved edit returned its full text (`userContentEdits.diff`) and time (`editedAt`), so each change from `running` to `completed` or `failed` has a time and a commit, for the code review and the security review. The `codex-security-review:v1` marker is in those edits for 1923 and 1952. 1906 has no such marker; its security review status reads `failed`. 1923 held 32 edits, more than one page of 30, and all were read.

## Codex security finding outside a thread

None of the three holds one. Whether such a comment carries a commit and a path could not be seen, so `plan.md` marks it not rebuildable and only thread roots count.

## Other observations

- No summary comment has any reaction, and no Augment comment names a commit: that acknowledgement is not rebuildable. A start by Augment is seen from a trigger comment or an automatic review.
- Codex also posts "usage limit" comments. The rules do not treat one as an answer. The detection contract says "Codex has no decline state" (`src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md:140`), so no different wait is claimed for it.
- Effect of the not-rebuildable rows: a review with no trigger comment, no running edit and no answer stays invisible, as `plan.md` already states.

## Raw replies and git

`git check-ignore` reports `raw/probe/pr-1906.json` as ignored by the experiment's `.gitignore`.
