# Coordinator review of the part 6 plan (not approved)

## In plain words

Background: the coordinator refused plan hash 5d5b30b19e2b (decision 20261228T020259Z-1774-p6-plan) and named the changes it wants.
What each answer does: No answer needed.
Risks: an empty repository name would let a pull request open on the public parent repository.

verdict: FAIL

## Findings

- C1 Blocking (Safety): the new create block can run with `REPO` empty, and gh treats `--repo ""` as not given, so a pull request could open on the public parent repository. Required: every new or changed command block, and every command this part moves, sets every value it uses in the same shell call and refuses an empty one with `"${NAME:?}"`: `REPO`, the base and head names, the protected names, and `WT` under `--worktree` (the rule at `SKILL.md` line 283 and each `$WT` command; `git -C ""` means the current folder, so the operator's typed path is read non-empty first). The lines of a block are chained with `&&` so a failed read stops the call. A test must fail without it: run the create command lines under bash and zsh with a stub `gh` in a repository with no origin and assert no `gh` call is made, plus a static check that each variable a new or changed block uses is assigned there and used with `:?`.
- C2 Blocking (Missing): in `refs/thread-reply.md` (the conversation comment near line 97 and the fallback follow-up near line 108) the comment text is passed from a file, with `--body-file` or `-F body=@<file>`, written by the Write tool. The pinned line in `tests/skills/test_worker_contract.py` moves with it.
- C3 Blocking (Missing): the pull request body lists as known notes the unquoted file paths, code symbols and reply text this part does not change: `refs/conflict-intent.md` lines 21, 29 and 65-66; `refs/conflict-mechanical.md` lines 103 and 140; `SKILL.md` lines 363 and 390; `refs/thread-reply.md` line 12. It also lists that commands this part does not touch still pass `--repo "$REPO"` without refusing an empty value.
- C4 Blocking (Missing): the lost-create lookup in `refs/merge-guard.md` stays inline, not a fenced block (`tests/pr_submit/test_merge_guard_protocol.py` line 92 refuses a fenced line that does not start with an allowed program). The inline command sets `REPO` and `HEAD_BRANCH` itself and refuses empty values.
- C5 Blocking (Missing): the plan adds two test assertions: the Python environment-variable sentence in `SKILL.md`, and the level 0 `git rebase "origin/${BASE:?}"` command.

## Findings block

```findings-v1
{"id": "C1", "severity": "CRITICAL", "blocking": true, "category": "safety", "anchor": "The create command reads its two names in its own shell call.", "refs": ["Task 2"], "claim": "An empty REPO lets gh open a pull request on the public parent repository."}
{"id": "C2", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "Widen the scan to every `.md` of the skill", "refs": ["Task 3"], "claim": "Comment text is still pasted into two commands."}
{"id": "C3", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "Pull request body: the places changed", "refs": ["Constraints"], "claim": "The known notes leave out other unquoted values."}
{"id": "C4", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "write the lost-create lookup of the create path as", "refs": ["Task 3"], "claim": "A fenced form would fail the merge guard test."}
{"id": "C5", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "A test in `tests/pr_submit/test_static_grep.py` fails when the lookup command", "refs": ["Task 2", "Task 3"], "claim": "No check requires the Python sentence or the rebase command."}
```
