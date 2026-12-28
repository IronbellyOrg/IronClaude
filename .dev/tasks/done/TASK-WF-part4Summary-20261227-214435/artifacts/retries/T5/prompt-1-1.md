7a059c8563b8fec40dd654678b42f1f16a3c0f29
Review one task for spec compliance.

Task brief: ## Task 5: Write the pull request text and run the checks

Depends on: Task 4

Write `./artifacts/pr-body.md`: an `## In plain words` section; one line for each of C-0856 to C-0860; C-0856 says which writers changed and that the already atomic ones keep their own rules; C-0857 names the refused cases listed in Task 3, with a `.github` repository as the realistic one (R2:F4); C-0860 says it is not a defect (F3): `jev_trial.py:1013-1014` prints `jev trial: off` where the trial is not set up; `eval_allowed_files.py` must stay beside `issue_allowed_files.py`, which it imports (`eval_allowed_files.py:96`) and is frozen with, and its tests depend on it; the eval's recorded freeze hashes already did not match and this change adds more differences (F3, R1:N2); a measure by `.dev/issues/1104/research/run.py` already refused after part 2 changed `build_shortlist.py`, and this change adds differences (F8): it records hashes of three changed scripts, and its file list lacks `atomic_file.py` (R2:F6); and the line `Refs IronbellyOrg/IronClaude#1777`. Each of the C-0856 to C-0859 lines carries a `<commit>` slot, replaced with the commit id before the pull request is opened (F3).

Acceptance criteria:
- The file has five finding lines, one `Refs` line and no `Fixes`.
- `uv run pytest tests/skills -q -k issue`, `make lint` and `make sync-dev && make verify-sync` pass.
- Only files under `src/superclaude/skills/sc-issue-protocol/`, `tests/skills/` and `.dev/tasks/` are changed.

AC ids in order:
T5.AC1: The file has five finding lines, one `Refs` line and no `Fixes`.
T5.AC2: `uv run pytest tests/skills -q -k issue`, `make lint` and `make sync-dev && make verify-sync` pass.
T5.AC3: Only files under `src/superclaude/skills/sc-issue-protocol/`, `tests/skills/` and `.dev/tasks/` are changed.

Coordinator instruction given during the build; it overrides the task text where they differ: [coordinator] Part 4 approved; the exact line is in your orchestration messages. In the build: a link pointing to nothing is replaced. The task is still yours.
Global constraints: 

- One pull request for this part; no follow-up issues.
- Not a task (F7): after `/sc:implement` and the checks, commit the change, fill the `<commit>` slots, and open the pull request with `/sc:pr-submit --monitor 3` against `integration` with `--repo IronbellyOrg/IronClaude`.
- Do not weaken any guard or check. Do not edit an existing test to make a change pass, except to add cases, and to raise the frozen-file count in `test_allowed_files_eval.py` from 7 to 8 (F2).
- `issue_criteria.py`, `precedent_lookup.py` and `origin_repo.py` stay on the standard library only: they import no sibling script.
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Do not run the formatter on `eval_allowed_files.py`. Do not edit `refs/estimate.md`.
- Change no stop code, output key or command line of a script unless its task says so.
- Scripts named below are under `src/superclaude/skills/sc-issue-protocol/scripts/`.


Start sha: 7a059c8563b8fec40dd654678b42f1f16a3c0f29
Diff against the start snapshot: 
(repository root /home/coder/workspaces/worktrees/IronClaude/issue-1777)
diff --git a/.dev/tasks/to-do/TASK-WF-part4Summary-20261227-214435/artifacts/pr-body.md b/.dev/tasks/to-do/TASK-WF-part4Summary-20261227-214435/artifacts/pr-body.md
new file mode 100644
index 0000000000..822b726f3e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-part4Summary-20261227-214435/artifacts/pr-body.md
@@ -0,0 +1,28 @@
+## In plain words
+
+Background: an audit of the `sc-issue-protocol` skill (the scripts behind `/sc:issue`) listed robustness faults. This is part 4 of 4 and covers the five that cut across scripts: half-written state files, uneven checks of the repository name, commands that could hang, three readers of one settings block, and two scripts that only work in this repository.
+What each answer does: Merge: the changes below ship. Do not merge: nothing changes and the faults stay.
+Risks: the repository name check is now stricter than GitHub (see C-0857), and two recorded freezes of earlier experiments do not match (see C-0860 and "Also affected").
+
+## Findings
+
+- C-0856: fixed. A new helper, `atomic_file.py`, replaces a file in one step. It is used by `estimate_filter.py` (input and pointer), `merge_related_issues.py`, `build_shortlist.py`, `fetch_candidates.py`, `issue_prepare.py` (`write_out`) and `eval_allowed_files.py` (`write_json`); `build_shortlist.py` also looks every number up before it deletes the old group files. A read-only target is refused, and a device or anything under `/dev` or `/proc` is written in place. The writers that were already atomic keep their own rules. <commit>
+- C-0857: fixed. One repository pattern, that of `issue_prepare.py`, is used by eight scripts and refuses before any process starts. It refuses a name that starts with `.`, `_` or `-` or is over 100 characters, and an owner that starts with `-`, holds `_` or `.`, or is over 39. A `.github` repository is the realistic case: a claim there would assign the issue and then stop at the ClickUp step. <commit>
+- C-0858: fixed. The `git` and `gh` starts that had no time limit now have one, and an expiry is that script's ordinary failure; the trial's `report` fails instead of printing an empty count. <commit>
+- C-0859: fixed. One function in `estimate_lookup.py` finds the constants block for `apply`, `classify` and the estimate filter; a fenced example that only mentions the word no longer counts. <commit>
+- C-0860: not a defect. `jev_trial.py:1013-1014` (as of `fd2ea381f4`) prints `jev trial: off` where the trial is not set up. `eval_allowed_files.py` must stay beside `issue_allowed_files.py`, which it imports (line 96 at the same commit) and is frozen with, and its tests depend on it.
+
+## Also affected
+
+- The frozen file list of the allowed-files eval (issue 1616) now includes `atomic_file.py`, so one existing test count goes from 7 to 8. That eval's recorded hashes already did not match, and this change adds more differences.
+- A measure by `.dev/issues/1104/research/run.py` already refused after part 2 changed `build_shortlist.py`, and this change adds differences: it records hashes of three changed scripts, and its file list lacks `atomic_file.py`.
+
+## Known notes
+
+- A failed write can name the helper's temporary file instead of the target in its error message.
+- For `clickup_claim.py` and `find_related_comment.py` the new behaviour test would also pass without the change; the test that compares the pattern in all eight scripts still fails without it.
+- If `git` is missing altogether, the eval's checkout extraction still ends in a traceback and leaves an empty folder, as before.
+
+Refs IronbellyOrg/IronClaude#1777
+
+🤖 Generated with [Claude Code](https://claude.com/claude-code)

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
