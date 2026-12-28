de8251372d1af205cba39346f038225f29368f15
Review one task for spec compliance.

Task brief: (AC ids T1.AC1, T1.AC2, T1.AC3, T1.AC4, T1.AC5, T1.AC6, T1.AC7, T1.AC8, T1.AC9, one per acceptance bullet in order; repository root /home/coder/workspaces/worktrees/IronClaude/issue-1774)
## Task 1: Make `load()` ignore an override that git cannot call untracked

In `src/superclaude/pr_submit/detection.py` add `untracked_by_git(path) -> bool` and use it in `DetectionContract.load()` (near lines 205-229) before the override from `_local_override_path()` is read. The helper follows source.md "Required behaviour" items 1 and 2 (where this text differs from item 2, this plan governs: F1, F2, B1): the candidates are the path as written, the resolved path and each parent or grandparent folder that is a symbolic link; for each candidate every folder among it (not itself when it is a symbolic link, F2) and its parents that holds a `.git` entry is asked `git -c safe.bareRepository=explicit -c core.fsmonitor=false -C <root> ls-files -z` with no name filter (B1; git older than 2.38 ignores the first setting); the output is decoded with `os.fsdecode` and both sides are compared after `unicodedata.normalize("NFD", name).casefold()`; true only when every candidate has a root, every call exits 0 and no tracked entry equals the candidate's path under the root or starts with that path plus `/` (any entry, when the candidate is the root) (F1); no `GIT_*` variable in the child environment, a 10 second timeout, false on `OSError` or `subprocess.SubprocessError`. git is never run from a folder without a `.git` entry. When an existing override is ignored for this reason, log one warning naming the path. `load(path=...)` is unchanged. Update the module, `load` and `for_arming` docstrings. In `src/superclaude/pr_submit/__init__.py` (near line 15), state this helper as the one exception to the sentence that the package's modules contain no version-control calls (M2).

Write the tests first in `tests/pr_submit/test_detection_contract.py` and record their failure on the unchanged loader. In that file and in `tests/pr_submit/test_contract_setup_pr_submit_integration.py`, the tests that expect the override to be honoured run `git init` in their temporary folder, as do the tests near lines 123, 138 and 179 of the first file and line 140 of the second, which would otherwise pass without testing their subject (M1); no existing assertion changes.

Acceptance criteria:
- A force-added override in a temporary repository whose `.gitignore` covers it is ignored by `for_arming()`; the same file untracked is used. The first test is seen failing before the change (`./artifacts/t1-red.md`).
- Each of these gives the shipped contract in its own test: a tracked folder link; a link to a tracked file; another letter case of the file name in the index; another letter case of a folder name in the index; a file tracked by the outer repository while `.dev` is its own repository; a file tracked by a `.dev` repository; `.dev` as a real submodule that tracks it; tracked files laid out like a bare repository at `.dev/pr-monitor`; no repository; git not runnable; a git call that times out; a `.git` entry git cannot read.
- A test tracks a file whose name holds U+212A, and the helper returns false for the same name spelled with `k` (F1).
- A folder laid out like a bare repository with an empty `.git` folder, and one with a half-made `.git` folder, each have their own test: the helper returns false and a harmless marker, which would appear only if git acted on that folder's settings, is not written (B1).
- A test shows the warning is logged when an existing override is ignored and not when there is none.
- A person's own untracked folder link to an untracked file in a repository is still used. The settings file is also still used when `.dev` links to a repository top folder that tracks another file (F2).
- A test sets `GIT_DIR` to another repository and shows the answer does not change.
- `uv run pytest tests/pr_submit/test_detection_contract.py tests/pr_submit/test_contract_setup_pr_submit_integration.py tests/pr_submit/test_cosmos_poll.py tests/pr_submit/test_severity_router.py` passes (`./artifacts/t1-test.md`).
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356
Global constraints: ## Constraints

- Every doubt resolves to the shipped contract: tracked, git missing, git error, timeout or no repository.
- No new option or setting, and no weakening of any guard or check.
- The repository is public: tests and published text use inert values and describe the fault in neutral terms.
- Never stage anything under `.claude/` or `.dev/issues/`.
- Known note for the pull request text (M3): the lock writer does not check the probe folder, and no command calls it.
Start sha: de8251372d1af205cba39346f038225f29368f15
Diff against the start snapshot: read the file /home/coder/workspaces/worktrees/IronClaude/issue-1774/.dev/evidence/TASK-WF-part8Source-20261228-201005/t1-r1-2.diff . Codegraph context: index_state: fresh, checked_at 2026-12-28T20:29Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1774; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): read the file /home/coder/workspaces/worktrees/IronClaude/issue-1774/.dev/evidence/TASK-WF-part8Source-20261228-201005/t1-r1-2-delta.diff
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC2 at=tests/pr_submit/test_detection_contract.py:618 anchor="tracked files laid out like a bare repository at `.dev/pr-monitor`" chk=y,n,n,n family=missing-case-test fix=add the tracked bare-layout test first=start origin=new: one of the listed cases has no test.
F1.2 sev=blocking trigger=B3 ac=scope at=tests/pr_submit/test_contract_setup_pr_submit_integration.py:94 anchor=git-init-call chk=n,n,y,n family=test-git-env fix=drop GIT_ variables from both git init calls first=A1 origin=new: the new git init calls inherit the caller's GIT_ variables.
Saved-probe re-check hit locations (may be empty): (empty)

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
