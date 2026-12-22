a7adb602f379f80ef7136a6f87191b9b9d38c6bd
Review one task for spec compliance.

Task brief: ## Task 8: Update the VG-4 wording in the pr-submit skill and the `run_validation_gates` docstring

Depends on: Task 1

In `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, rewrite line 356 (item "VG-4", currently `uv run ruff format --check src/ tests/` as a separate gate) so it says: run `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` when the repository root has a `.ruff-version` file, otherwise `uv run ruff format --check src/ tests/`. Keep the sentence that VG-4 is a separate gate and that a green VG-3 does not imply a green VG-4; never collapse the two. Name no repository script (the skill is installed into other projects). This file is also one of the files that the reformat task formats, so apply this edit before that task.

In `src/superclaude/pr_submit/fsm.py`, change the docstring of `run_validation_gates` (def at line 542; the sentence at line 551 lists `uv run ruff format --check` among the gate commands) so it names the same pair of forms. Text only: `VALIDATION_GATES` (line 533), `MANDATORY_GATES` (line 539), the function signature and its body stay unchanged. The function's dependents `conflict_validation_status` in `src/superclaude/pr_submit/conflicts.py` (line 1215) and the tests in `tests/pr_submit/test_validation_gate.py` keep working unchanged.

Covers: REQ-618005

Acceptance criteria:
- Line 356 of the skill names both forms and does not contain `scripts/ruff.sh`: `grep -nF 'uvx "ruff@$(cat .ruff-version)" format --check src/ tests/' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` and `grep -nF 'uv run ruff format --check src/ tests/' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` both hit line 356, and `grep -n 'scripts/ruff.sh' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` prints nothing.
- `grep -n 'ruff-version' src/superclaude/pr_submit/fsm.py` hits the docstring, `uv run pytest tests/pr_submit/test_validation_gate.py tests/pr_submit/test_static_grep.py tests/skills/test_worker_contract.py -v` passes (the new docstring text must not contain the words `git` or `gh`, which that test rejects; D-4), and `scripts/ruff.sh format --check src/superclaude/pr_submit/fsm.py` exits 0.
- The sentence that VG-4 is a separate gate, and that a green VG-3 does not imply a green VG-4, is still on line 356 or the lines next to it. The rewritten item keeps its list number and the bold `**VG-4**` marker at its start: `grep -c '\*\*VG-4\*\*' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` prints 1 (D-2).
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356

AC ids (source order):
T8.AC1: Line 356 of the skill names both forms and does not contain `scripts/ruff.sh`: `grep -nF 'uvx "ruff@$(cat .ruff-version)" format --check src/ tests/' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` and `grep -nF 'uv run ruff format --check src/ tests/' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` both hit line 356, and `grep -n 'scripts/ruff.sh' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` prints nothing.
T8.AC2: `grep -n 'ruff-version' src/superclaude/pr_submit/fsm.py` hits the docstring, `uv run pytest tests/pr_submit/test_validation_gate.py tests/pr_submit/test_static_grep.py tests/skills/test_worker_contract.py -v` passes (the new docstring text must not contain the words `git` or `gh`, which that test rejects; D-4), and `scripts/ruff.sh format --check src/superclaude/pr_submit/fsm.py` exits 0.
T8.AC3: The sentence that VG-4 is a separate gate, and that a green VG-3 does not imply a green VG-4, is still on line 356 or the lines next to it. The rewritten item keeps its list number and the bold `**VG-4**` marker at its start: `grep -c '\*\*VG-4\*\*' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` prints 1 (D-2).
T8.AC4: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356
Global constraints: ## Constraints

- Edit installed skill and template text under `src/superclaude/` only, then run `make sync-dev`; the copies under `.claude/` are generated, ignored by git, and must never be staged.
- Do not add an `exclude` for Markdown or for any other new path to `[tool.ruff.format]` in `pyproject.toml`; leave the `[tool.ruff]`, `[tool.ruff.format]` and `[tool.ruff.lint]` tables (lines 175 to 220) unchanged.
- Do not edit the private Coder repository; the matching Coder change is only described in the decision record of the last task.
- Do not add a guard test file for the version source, and do not add an environment variable or any second place that names a ruff version.
- The `/sc:pr-submit` skill text must not name `scripts/ruff.sh`: the skill is installed into other projects that have neither the script nor the version file.
- The ruff version is `0.17.7`, the version the Coder workspace has today (`ruff --version` prints `ruff 0.17.7`); every reformat in this plan is produced by that version through the launcher.
- Dated records that quote 0.15.20 (`docs/designs/issue-watcher.md` lines 97 and 841, `docs/testing/v6.0.0/post-release-report.md` line 141) and `scripts/dependency_baseline.txt` stay unchanged.
- `uv.lock` is not tracked (it is ignored by `.gitignore`), so it has no edit.
- Every acceptance check below must be able to pass at the point where its own task ends: a check that needs the result of a later task is placed in that later task. The full-suite run and the format-gate runs are therefore in the last file-changing task.
- No task commits anything, and no task stages anything except the one `git add scripts/ruff.sh` of Task 2's mode check (D-1). The step that publishes the work stages every changed path, `scripts/ruff.sh` and `.ruff-version` included, and never a path under `.claude/`.
Start sha: a7adb602f379f80ef7136a6f87191b9b9d38c6bd
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
index ec80abe94..243d800d5 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
@@ -353,7 +353,7 @@ non-zero gate blocks the push:
 1. **VG-1** targeted tests (`uv run pytest <changed-area>`). Advisory only: before running them, invoke `> Skill sc:impact-protocol` with `--diff origin/<baseRefName> --tests --output-dir <output-dir>/impact/vg1 --caller sc-pr-submit-protocol`, read only `status`, `degraded`, `tests[]` and `selection_source`, copy its `degraded` tokens into the run-log, and print the `tests[]` paths that fall outside `<changed-area>` as a suggestion for the operator. The VG-1 gate itself is unchanged: it still runs exactly `<changed-area>`, and `status: blocked|failed` counts as `graph:absent`.
 2. **VG-2** cross-cutting change → escalate to `make test`.
 3. **VG-3** `make lint` (ruff check ONLY).
-4. **VG-4** `uv run ruff format --check src/ tests/` (a SEPARATE gate — green VG-3 does NOT imply green VG-4; never collapse the two).
+4. **VG-4** `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` when the repository root has a `.ruff-version` file, otherwise `uv run ruff format --check src/ tests/` (a SEPARATE gate — green VG-3 does NOT imply green VG-4; never collapse the two).
 5. **VG-5** `make verify-sync` (skill-self-edits only; blocks at commit).
 6. **VG-6** PR-target check (blocks at arm; the returned URL's `owner/repo` must equal the resolved origin repo).
 
diff --git a/src/superclaude/pr_submit/fsm.py b/src/superclaude/pr_submit/fsm.py
index 25cff2449..01ab657bb 100644
--- a/src/superclaude/pr_submit/fsm.py
+++ b/src/superclaude/pr_submit/fsm.py
@@ -548,7 +548,8 @@ def run_validation_gates(results: dict[str, bool]) -> str:
     gate (or a missing mandatory gate, i.e. partial-green) yields ``"failed"``.
 
     NFR-6: this function consumes pass/fail RESULTS; the actual gate commands
-    (`uv run pytest` / `make lint` / `uv run ruff format --check`) are executed by the
+    (`uv run pytest` / `make lint` / `uvx "ruff@$(cat .ruff-version)" format --check`
+    when `.ruff-version` exists, else `uv run ruff format --check`) are executed by the
     SKILL's VAL validator, never here — the core stays free of shell tokens. The
     VG-3≠VG-4 split is load-bearing: a green VG-3 with a failing/absent VG-4 is
     ``"failed"`` (T-511 / T-522), so green lint alone can never authorize a push.
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t8-checks.log b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t8-checks.log
new file mode 100644
index 000000000..1d6221335
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t8-checks.log
@@ -0,0 +1,24 @@
+== both VG-4 forms in the skill ==
+356:4. **VG-4** `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` when the repository root has a `.ruff-version` file, otherwise `uv run ruff format --check src/ tests/` (a SEPARATE gate — green VG-3 does NOT imply green VG-4; never collapse the two).
+356:4. **VG-4** `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` when the repository root has a `.ruff-version` file, otherwise `uv run ruff format --check src/ tests/` (a SEPARATE gate — green VG-3 does NOT imply green VG-4; never collapse the two).
+== no launcher name in the skill (expect none) ==
+grep exit=1 (1 means none)
+== VG-4 marker count (expect 1) ==
+1
+== separate-gate sentence ==
+356:4. **VG-4** `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` when the repository root has a `.ruff-version` file, otherwise `uv run ruff format --check src/ tests/` (a SEPARATE gate — green VG-3 does NOT imply green VG-4; never collapse the two).
+== fsm.py docstring ==
+551:    (`uv run pytest` / `make lint` / `uvx "ruff@$(cat .ruff-version)" format --check`
+552:    when `.ruff-version` exists, else `uv run ruff format --check`) are executed by the
+== pytest ==
+tests/skills/test_worker_contract.py::test_the_stated_row_count_equals_the_table PASSED [ 99%]
+tests/skills/test_worker_contract.py::test_the_implement_text_names_no_checkout_path_and_no_orca_command PASSED [100%]
+
+============================= 1613 passed in 7.14s =============================
+pytest rc=0
+== fsm.py format check ==
+1 file already formatted
+rc=0
+== body of run_validation_gates unchanged vs start (code lines outside the docstring) ==
+ src/superclaude/pr_submit/fsm.py | 3 ++-
+ 1 file changed, 2 insertions(+), 1 deletion(-)

Codegraph context
index_state: fresh
checked_at: 2026-12-22T04:12:32Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-618
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-618
call codegraph only when index_state: fresh, never to widen scope
Q2b: only the docstring text of `run_validation_gates` (src/superclaude/pr_submit/fsm.py:542) changed; its signature and body did not. Its dependents (`conflict_validation_status` in src/superclaude/pr_submit/conflicts.py, the tests in tests/pr_submit/test_validation_gate.py) are not reached by a text-only change and are not in the touched set.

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
