60339463e82a8a472b86569ad7f1ffb68df94caf
Review one task for spec compliance.

Task brief: ## Task 6: Write the pull request text and run the checks

Depends on: Task 5

Write `./artifacts/pr-body.md`: an `## In plain words` section, one line per finding of this part (with the slot `<commit>`), one line saying part 4 stays open inside this issue, one line saying that editing `eval_allowed_files.py` changes a hash frozen by the finished eval of issue 1616, so `verify --stage inputs` and `select` on that eval's folder now refuse (F3), and the line `Refs IronbellyOrg/IronClaude#1777`.

Acceptance criteria:
- The file has thirteen finding lines, one `Refs` line and no `Fixes`.
- `uv run pytest tests/skills -q -k issue`, `make lint` and `make sync-dev && make verify-sync` pass.
- Only files under `src/superclaude/skills/sc-issue-protocol/`, `tests/skills/`, `tests/hooks/` and `.dev/tasks/` are changed.

AC ids in order:
T6.AC1: The file has thirteen finding lines, one `Refs` line and no `Fixes`.
T6.AC2: `uv run pytest tests/skills -q -k issue`, `make lint` and `make sync-dev && make verify-sync` pass.
T6.AC3: Only files under `src/superclaude/skills/sc-issue-protocol/`, `tests/skills/`, `tests/hooks/` and `.dev/tasks/` are changed.

Coordinator instruction given during the build; it overrides the task text where they differ: "[coordinator] While you build part 3, from my review (not blocking): match the whole origin address as origin_repo.py:66-69 does and test a lookalike name such as IronClaude-x; check repo is text before lower-casing it in issue_prepare.py:528 so a malformed config does not crash; report the estimate helper copy finding as partly fixed."
Global constraints: 

- One pull request for this part; no follow-up issues. Part 4 is not touched.
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Do not run the formatter on `eval_allowed_files.py`; `pyproject.toml` freezes its formatting.
- Do not edit `refs/estimate.md`: the shipped estimate table holds a hash of its text.
- Change no stop code, output key or command line of a script unless its task says so.
- Scripts named below are under `src/superclaude/skills/sc-issue-protocol/scripts/`.


Start sha: 60339463e82a8a472b86569ad7f1ffb68df94caf
Diff against the start snapshot: 
(repository root /home/coder/workspaces/worktrees/IronClaude/issue-1777)
diff --git a/.dev/tasks/to-do/TASK-WF-part3Summary-20261227-195604/artifacts/pr-body.md b/.dev/tasks/to-do/TASK-WF-part3Summary-20261227-195604/artifacts/pr-body.md
new file mode 100644
index 0000000000..5520a83fa5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-part3Summary-20261227-195604/artifacts/pr-body.md
@@ -0,0 +1,40 @@
+## In plain words
+
+Background: an audit of the `sc-issue-protocol` skill (the scripts behind `/sc:issue`) listed robustness faults. This is part 3 of 4 and covers 13 of them: files that could be left damaged or unreadable, checks that trusted the wrong thing, and failures reported as success or as a crash.
+What each answer does: Merge: the fixes below ship. Do not merge: nothing changes and the faults stay.
+Risks: a few commands now refuse where they went on before (listed under "What behaves differently"). Editing `eval_allowed_files.py` changes a hash frozen by the finished eval of issue 1616. `verify --stage inputs` and `select` on that eval's folder already refused before this change (the frozen hashes differ from `integration`), and this adds another difference.
+
+## Findings
+
+- C-0802 (`estimate_lookup.py`): the estimate summary and result record are written and restored through a temporary file with a random name, keeping the file's permissions. <commit>
+- C-0803 (`estimate_lookup.py`): partly fixed. A project copy of the estimate agent is accepted against the repository's own file only when the checkout's `origin` is exactly `IronbellyOrg/IronClaude`; the path is still written in pieces, because three tests forbid the joined form in skill files. <commit>
+- C-0804 (`eval_allowed_files.py`): `select` recomputes the report and refuses with `results-stale` when `results.json` does not match it. <commit>
+- C-0805 (`eval_allowed_files.py`): the proxy counts as ready only when the process it started is running and says it is listening on that port. <commit>
+- C-0807 (`issue_criteria.py`, `precedent_lookup.py`): rewriting a file keeps its permissions. <commit>
+- C-0808 (`issue_criteria.py`): `append` into an unclosed code block exits 3 and writes nothing. <commit>
+- C-0809 (`issue_prepare.py`): the repository name in the watcher config and the defaults file is matched without regard to letter case. <commit>
+- C-0810 (`issue_prepare.py`): a failed read of the issue's fields is reported as `lookup failed` or `field not checked`, never as unset, and nothing is posted on it. <commit>
+- C-0812 (six scripts): command output that is not valid UTF-8 no longer raises. <commit>
+- C-0814 (`orca_worktree.py`): the launch report names pre-push hook version 6 and all four protected branches. <commit>
+- C-0816 (`orca_worktree.py`): `enforce --level full-submit` refuses a worktree that is not on the issue's branch, and the module text lists `enforce` and the three missing `prompt` options. <commit>
+- C-0817 (`precedent_lookup.py`): a closing reference without a repository no longer crashes the lookup, and an invalid derived entry is reported as `bad_entry`. <commit>
+- C-0818 (`precedent_lookup.py`): the revert check ignores letter case. <commit>
+
+## What behaves differently
+
+- `select` can now refuse with `results-stale`; `append` can now exit 3; `enforce --level full-submit` can now refuse with `W-LAUNCH-FAILED`. The coordinator's handoff step calls `enforce` on the issue's own worktree, which passes.
+- The estimate `preflight` now says not to run the estimate agent when, in a checkout of another repository, the project copy matches only that repository's own file.
+- The eval's proxy start now refuses with `proxy-not-ready` when the process it started is not the one listening.
+- The priority check can now read `field unread` and end `unchecked (field not checked)`; one line in `refs/labels.md` says so.
+
+## Known note
+
+- That new line in `refs/labels.md` says a failed read-back "ends the same way". This is about the priority check line; the field items then read `not applied after write`.
+
+## Scope
+
+Part 4 stays open inside this issue.
+
+Refs IronbellyOrg/IronClaude#1777
+
+🤖 Generated with [Claude Code](https://claude.com/claude-code)

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-part3Summary-20261227-195604/artifacts/pr-body.md b/.dev/tasks/to-do/TASK-WF-part3Summary-20261227-195604/artifacts/pr-body.md
index d3dda6a158..5520a83fa5 100644
--- a/.dev/tasks/to-do/TASK-WF-part3Summary-20261227-195604/artifacts/pr-body.md
+++ b/.dev/tasks/to-do/TASK-WF-part3Summary-20261227-195604/artifacts/pr-body.md
@@ -2,7 +2,7 @@
 
 Background: an audit of the `sc-issue-protocol` skill (the scripts behind `/sc:issue`) listed robustness faults. This is part 3 of 4 and covers 13 of them: files that could be left damaged or unreadable, checks that trusted the wrong thing, and failures reported as success or as a crash.
 What each answer does: Merge: the fixes below ship. Do not merge: nothing changes and the faults stay.
-Risks: a few commands now refuse where they went on before (listed under "What behaves differently"). Editing `eval_allowed_files.py` changes a hash frozen by the finished eval of issue 1616, so `verify --stage inputs` and `select` on that eval's folder now refuse.
+Risks: a few commands now refuse where they went on before (listed under "What behaves differently"). Editing `eval_allowed_files.py` changes a hash frozen by the finished eval of issue 1616. `verify --stage inputs` and `select` on that eval's folder already refused before this change (the frozen hashes differ from `integration`), and this adds another difference.
 
 ## Findings
 
@@ -14,7 +14,7 @@ Risks: a few commands now refuse where they went on before (listed under "What b
 - C-0808 (`issue_criteria.py`): `append` into an unclosed code block exits 3 and writes nothing. <commit>
 - C-0809 (`issue_prepare.py`): the repository name in the watcher config and the defaults file is matched without regard to letter case. <commit>
 - C-0810 (`issue_prepare.py`): a failed read of the issue's fields is reported as `lookup failed` or `field not checked`, never as unset, and nothing is posted on it. <commit>
-- C-0812 (five scripts): command output that is not valid UTF-8 no longer raises. <commit>
+- C-0812 (six scripts): command output that is not valid UTF-8 no longer raises. <commit>
 - C-0814 (`orca_worktree.py`): the launch report names pre-push hook version 6 and all four protected branches. <commit>
 - C-0816 (`orca_worktree.py`): `enforce --level full-submit` refuses a worktree that is not on the issue's branch, and the module text lists `enforce` and the three missing `prompt` options. <commit>
 - C-0817 (`precedent_lookup.py`): a closing reference without a repository no longer crashes the lookup, and an invalid derived entry is reported as `bad_entry`. <commit>
@@ -23,6 +23,8 @@ Risks: a few commands now refuse where they went on before (listed under "What b
 ## What behaves differently
 
 - `select` can now refuse with `results-stale`; `append` can now exit 3; `enforce --level full-submit` can now refuse with `W-LAUNCH-FAILED`. The coordinator's handoff step calls `enforce` on the issue's own worktree, which passes.
+- The estimate `preflight` now says not to run the estimate agent when, in a checkout of another repository, the project copy matches only that repository's own file.
+- The eval's proxy start now refuses with `proxy-not-ready` when the process it started is not the one listening.
 - The priority check can now read `field unread` and end `unchecked (field not checked)`; one line in `refs/labels.md` says so.
 
 ## Known note

Earlier blocking findings of this start (empty on the first review): 
F1.1 the hash sentence said verify and select now refuse, but they already refused before this part. F1.2 the refusal list left out the preflight and the proxy-not-ready refusals. F1.3 said five scripts, six are changed.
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
