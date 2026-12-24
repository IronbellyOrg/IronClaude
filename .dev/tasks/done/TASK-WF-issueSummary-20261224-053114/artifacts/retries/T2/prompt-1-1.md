637d43239225aab8765fa129bf465015169caa1d
Review one task for spec compliance.

Task brief: ## Task 2: Pin in the workflow test that the job reports on every pull request into integration

Depends on: Task 1

Covers: REQ-1736002

Add one test to `tests/evidence/test_ci_evidence_guard.py`, which already loads `.github/workflows/test.yml` as `TEXT` and the job as `JOB`. It asserts: the workflow's `pull_request` trigger has the single key `branches` (no `paths`, `paths-ignore` or `types` filter) and that list holds the development role (`superclaude.cli.branch_roles.roles(ROOT)["development"]`); the job has no `needs` (a job skipped because another failed would count as passing); and the job `name` equals the context required by `.github/rulesets/protect-<development>.json`. YAML reads the key `on` as the boolean `True`. The existing test `test_the_job_checks_out_the_whole_history_and_uses_no_secret` already asserts the job has no `if`, and `test_only_a_protected_branch_of_this_repository_is_skipped` already shows that a merge-back head exits 0 and a fork head is scanned, so add nothing for those.

Acceptance criteria:
T2.AC1: The new test fails if the trigger gains a path or type filter, drops the development branch, the job gains `needs`, or the job name and the required context differ.
T2.AC2: `.github/workflows/test.yml` is unchanged.
T2.AC3: `uv run pytest tests/evidence/test_ci_evidence_guard.py` passes.
Global constraints: - The owner's words (chat, 2026-12-24): "Oversized file check should stop merging".
- Scope set by the coordinator on 2026-12-24, narrower than the Source: only `.github/rulesets/protect-integration.json` changes. `.github/rulesets/protect-staging.json` and `.github/rulesets/protect-master.json` stay as they are, because the `Tests` workflow copies on those two branches have no `Evidence guard` job and requiring it there would hold every pull request into them. `docs/developer-guide/branch-protection.md` says those two follow once a release has carried the job there.
- One required check: context `Evidence guard`, from GitHub Actions (app id 15368), not strict (the head need not be up to date with the base).
- `docs/developer-guide/release-procedure.md` may change only where it lets a merge-back go on with no checks, including the two phrases that depend on that exception (named in Task 4).
- No change to `.github/workflows/`, `scripts/`, `src/` or `.github/rulesets/other-repos/`. No write to a live ruleset: the coordinator applies it after the merge.
Start sha: 637d43239225aab8765fa129bf465015169caa1d
Diff against the start snapshot: 
diff --git a/tests/evidence/test_ci_evidence_guard.py b/tests/evidence/test_ci_evidence_guard.py
index ca8461860..e93b25466 100644
--- a/tests/evidence/test_ci_evidence_guard.py
+++ b/tests/evidence/test_ci_evidence_guard.py
@@ -2,6 +2,7 @@
 
 from __future__ import annotations
 
+import json
 import os
 import shutil
 import subprocess
@@ -11,6 +12,8 @@ from pathlib import Path
 import pytest
 import yaml
 
+from superclaude.cli.branch_roles import roles
+
 from .cli_repo import POLICY, ROOT, SCRIPTS, repo_fixture  # noqa: F401
 
 TEXT = (ROOT / ".github/workflows/test.yml").read_text(encoding="utf-8")
@@ -27,6 +30,20 @@ def test_the_job_checks_out_the_whole_history_and_uses_no_secret():
     assert "if" not in JOB and "continue-on-error" not in yaml.safe_dump(JOB)
 
 
+def test_the_job_reports_on_every_pull_request_into_the_development_branch():
+    development = roles(ROOT)["development"]
+    trigger = yaml.safe_load(TEXT)[True]["pull_request"]  # the key `on` parses as True
+    assert set(trigger) == {"branches"}  # a path or type filter would drop some runs
+    assert development in trigger["branches"]
+    # A job skipped because another job failed counts as passing a required check.
+    assert "needs" not in JOB
+    path = ROOT / f".github/rulesets/protect-{development}.json"
+    rules = json.loads(path.read_text(encoding="utf-8"))["rules"]
+    required = next(r for r in rules if r["type"] == "required_status_checks")
+    checks = required["parameters"]["required_status_checks"]
+    assert [c["context"] for c in checks] == [JOB["name"]]
+
+
 def test_the_check_runs_on_pull_requests_and_takes_every_name_from_env():
     assert CHECK["if"] == "${{ github.event_name == 'pull_request' }}"
     assert CHECK["env"] == {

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
