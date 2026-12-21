865d53538cd6c74e3a18ff125faf4fce30b503d9
Review one task for spec compliance.

Task brief: ## Task 2: Skip the implement-command fallback for a refusal in `policy_of` in src/superclaude/cli/sweep/classify.py

Covers: REQ-1363001

Depends on: Task 1

In `policy_of` in `src/superclaude/cli/sweep/classify.py` (lines 528 to 540), change only the blocked branch (lines 536 to 539). After `implement` is computed, add `refused = any(c in _REFUSAL_CODES for c in _stop_codes(contract))` and change the test to `if other_codes or (implement and not refused):`, so a blocked panel FAIL that names only an exempt code (for example `E-PLAN-NOT-REVIEWED`) is no longer frozen by the `sc:implement` command text alone. Keep the failed branch (lines 534 to 535) and the docstring meaning as they are. A blocked `/sc:implement` record that names no code stays frozen because `refused` is false, and a record that also names a freezing code stays frozen through `other_codes`.

After the edit, re-run the read-only probe from the repository root and save its `PROBE` and `REF` lines to `./artifacts/t2-probe-after.txt`: `uv run pytest .dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_policy.py -q -s -p no:cacheprovider`.

Acceptance criteria:
- The blocked branch of `policy_of` reads `if other_codes or (implement and not refused):` with `refused` computed from `_stop_codes(contract)` against `_REFUSAL_CODES`; no other line of `policy_of` changes.
- `./artifacts/t2-probe-after.txt` shows `policy=None` for the failed rows with `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED`, `policy=None` for the blocked rows with `E-PLAN-NOT-REVIEWED` and `E-NO-SOURCE`, and `policy=frozen` for the rows with `E-NO-RULING`, `E-HALT-QA`, `E-NO-SOURCE E-QA-FAIL` and for the blocked row with no code; the control row `E-RESUME-NEEDED` still shows `policy=None`.
- `uv run pytest tests/sweep/test_classify.py -q` still passes, including the controls at lines 453 to 455.
Global constraints: 
- Edit only `src/superclaude/cli/sweep/classify.py` and `tests/sweep/test_classify.py`. Do not edit `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/sweep/report.py`, `contract.py`, `models.py`, anything under `src/superclaude/cli/coord_watch/` or `src/superclaude/cli/observe/`, any documentation file, or any pipeline or dispatch wiring. The `policy` value set stays `frozen` or none, so those consumers need no change.
- The exemption is narrow and compares whole tokens by equality against the four codes `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED` (`src/superclaude/core/WORKER-CONTRACT.md`, line 355). Never match by substring. `E-NO-RULING`, `E-HALT-QA`, `E-NO-TASKS` and every other code stay frozen, and the `E-RESUME-NEEDED` behaviour does not change.
- A record that names an exempt code and a freezing code, for example `E-NO-SOURCE E-QA-FAIL`, stays frozen. A blocked `/sc:implement` record that names no code at all stays frozen (the control at `tests/sweep/test_classify.py`, line 455).
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. The read-only probe `.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_policy.py` and its pre-fix output `probe_before.txt` and `probe_before_ref.txt` in the same folder already exist; do not edit them.
- The review of the finished change (post-execution reflect and the pull request reviewers) must include both files listed above.
Start sha: 865d53538cd6c74e3a18ff125faf4fce30b503d9
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-233226/artifacts/t2-probe-after.txt b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-233226/artifacts/t2-probe-after.txt
new file mode 100644
index 000000000..b6d5a5b0a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-233226/artifacts/t2-probe-after.txt
@@ -0,0 +1,24 @@
+REF status=failed reason=E-NO-SOURCE -> stop_codes=('E-NO-SOURCE',) freeze_codes=()
+PROBE status=failed reason=E-NO-SOURCE -> policy=None class=could not determine rule=fallback kind=None
+REF status=failed reason=E-SOURCE-MISSING -> stop_codes=('E-SOURCE-MISSING',) freeze_codes=()
+PROBE status=failed reason=E-SOURCE-MISSING -> policy=None class=could not determine rule=fallback kind=None
+REF status=failed reason=E-LEGACY -> stop_codes=('E-LEGACY',) freeze_codes=()
+PROBE status=failed reason=E-LEGACY -> policy=None class=could not determine rule=fallback kind=None
+REF status=failed reason=E-PLAN-NOT-REVIEWED -> stop_codes=('E-PLAN-NOT-REVIEWED',) freeze_codes=()
+PROBE status=failed reason=E-PLAN-NOT-REVIEWED -> policy=None class=could not determine rule=fallback kind=None
+REF status=blocked reason=E-PLAN-NOT-REVIEWED -> stop_codes=('E-PLAN-NOT-REVIEWED',) freeze_codes=()
+PROBE status=blocked reason=E-PLAN-NOT-REVIEWED -> policy=None class=could not determine rule=fallback kind=None
+REF status=blocked reason=E-NO-SOURCE -> stop_codes=('E-NO-SOURCE',) freeze_codes=()
+PROBE status=blocked reason=E-NO-SOURCE -> policy=None class=could not determine rule=fallback kind=None
+REF status=failed reason=E-NO-RULING -> stop_codes=('E-NO-RULING',) freeze_codes=('E-NO-RULING',)
+PROBE status=failed reason=E-NO-RULING -> policy=frozen class=waiting on a person rule=waiting_signal kind=b
+REF status=failed reason=E-HALT-QA -> stop_codes=('E-HALT-QA',) freeze_codes=('E-HALT-QA',)
+PROBE status=failed reason=E-HALT-QA -> policy=frozen class=waiting on a person rule=waiting_signal kind=b
+REF status=blocked reason=E-HALT-QA -> stop_codes=('E-HALT-QA',) freeze_codes=('E-HALT-QA',)
+PROBE status=blocked reason=E-HALT-QA -> policy=frozen class=waiting on a person rule=blocked_contract kind=a
+REF status=failed reason=E-NO-SOURCE E-QA-FAIL -> stop_codes=('E-NO-SOURCE', 'E-QA-FAIL') freeze_codes=('E-QA-FAIL',)
+PROBE status=failed reason=E-NO-SOURCE E-QA-FAIL -> policy=frozen class=waiting on a person rule=waiting_signal kind=b
+REF status=failed reason=E-RESUME-NEEDED -> stop_codes=('E-RESUME-NEEDED',) freeze_codes=()
+PROBE status=failed reason=E-RESUME-NEEDED -> policy=None class=could not determine rule=fallback kind=None
+REF status=blocked reason=None -> stop_codes=() freeze_codes=()
+PROBE status=blocked reason=None -> policy=frozen class=could not determine rule=fallback kind=None
diff --git a/src/superclaude/cli/sweep/classify.py b/src/superclaude/cli/sweep/classify.py
index e49f0b07d..5c3fd8a45 100644
--- a/src/superclaude/cli/sweep/classify.py
+++ b/src/superclaude/cli/sweep/classify.py
@@ -541,7 +541,8 @@ def policy_of(row: SessionRow) -> str | None:
         return POLICY_FROZEN
     if contract.worker_status == "blocked":
         implement = contract.command is not None and "sc:implement" in contract.command
-        if other_codes or implement:
+        refused = any(c in _REFUSAL_CODES for c in _stop_codes(contract))
+        if other_codes or (implement and not refused):
             return POLICY_FROZEN
     return None
 

Codegraph context
index_state: fresh
checked_at: 2026-12-20T23:38:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1363
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1363
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbol policy_of not in the diff (Q2b, Grep on word boundary, each Read): classify_all in src/superclaude/cli/sweep/classify.py (frozen-worktree set and row policy read policy_of); no other module calls it. They are intentionally unchanged by Task 2.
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
