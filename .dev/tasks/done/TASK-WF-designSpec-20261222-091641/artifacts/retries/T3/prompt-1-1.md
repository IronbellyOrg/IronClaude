3048f8cb7d9f94fa1ab707bfd9f0ce7dd8d6c364
Review one task for spec compliance.

Task brief: ## Task 3: Add the whole-tree reference scan

Depends on: Task 1

Covers: REQ-1583002, REQ-1583003

Append a new section `(l)` at the end of `tests/skills/test_review_severity_rule.py` (after the last line of `test_k_zero_tolerance_only_with_a_qualifier`; appending keeps the lines the developer guide cites, such as `:69-75`, valid). Add `_RETIRED_NAME = "skill_template.md"` (literal), the map `_RETIRED_TEMPLATE_HISTORY` (key to non-empty reason), the tuple `_MUST_NOT_NAME`, a helper `_tracked_hits(name)` and the test `test_retired_template_names_only_in_history`. The helper runs `git grep -l -z -F -e <name>` with `cwd=_REPO`, `capture_output=True`, `text=True`; return code 1 means no hit (empty list); any other non-zero code raises, so the test fails and never skips; stdout is split on NUL. The Git call runs only inside the test, never at import, because `tests/skills/test_implement_severity_static.py`, `tests/skills/test_review_severity_mapping.py`, `tests/skills/test_spec_panel_review_loop.py` and `tests/skills/test_spec_panel_stoprule.py` import names from this module.

The test collects four kinds of problem in one list and asserts it is empty, with the offending paths in the message: a hit that is in `_MUST_NOT_NAME` (both fixtures `tests/skills/fixtures/review_severity_cap_edits.yaml` and `tests/skills/fixtures/review_severity_sweep_edits.yaml`, and both live tables `.dev/review-severity-rule/cap-edits.yaml` and `.dev/review-severity-rule/sweep-edits.yaml`; this takes precedence over a prefix key); a hit that matches no key (an exact key equals the path, a key ending in a slash is a prefix); a key that matches no hit; a blank or whitespace-only reason. Keys now (17): exact `tests/skills/test_review_severity_rule.py`, `tests/unit/test_cli_install.py`, `docs/developer-guide/agent-dispositions.md` (reason: dated snapshot of the issue 572 audit, the column is stale in every row); prefix `docs/releases/`, `docs/testing/` (captured install output of release test runs); and one prefix per `.dev/` group: `.dev/archive/`, `.dev/brainstorms/`, `.dev/cleanup/bundle/`, `.dev/codegraph-migration/evidence/`, `.dev/designs/`, `.dev/estimation/dataset/`, `.dev/issuecleanup/`, `.dev/issues/`, `.dev/launch-level-observations/evidence/`, `.dev/reflect/`, `.dev/review-severity-rule/`, `.dev/tasks/` (reason records the three held stage 4 records and why they stay). There is no blanket `.dev/` key. The key `CHANGELOG.md` is added only by Task 8. One docstring sentence states the known limits: a new plan or script inside an already keyed group, a new live reference inside an exact-key file, a name built from pieces, a future release page telling readers to use the file, and an editable-only run for the duplicate wheel payload are not caught.

Acceptance criteria:
- T3.AC1: The test exists in section `(l)` at the end of the module, uses `cwd=_REPO`, treats git return code 1 as no hit, fails on any other non-zero code, and makes no Git call at import time: `uv run pytest tests/skills/test_implement_severity_static.py tests/skills/test_review_severity_mapping.py -q --collect-only` still collects.
- T3.AC2: Red run before any other edit: `uv run pytest tests/skills/test_review_severity_rule.py -k retired_template_names -q` fails on an assertion whose message names both fixtures and both live tables (must-not-name) and `docs/developer-guide/review-severity-rule.md` (matches no key); the failure lines and the summary line are saved in `./artifacts/t3-red.log`. The run is not an import or collection error.
- T3.AC3: The 17 keys are exactly the groups counted for the design: `git grep -l -F skill_template.md -- .dev` reports hits only under those 12 `.dev/` prefixes (265 files at the baseline), and every key matches at least one tracked hit now.
- T3.AC4: This scan is the regression check that fails against the unchanged old state (its failure is recorded in `./artifacts/t3-red.log`) and passes after the selected cleanup; the passing run is recorded in Task 9.
(AC ids: T3.AC1 to T3.AC4; the plan file is .dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/TASK-WF-designSpec-20261222-091641.md)
Global constraints: ## Constraints

- Delete, do not replace. No new starter, redirect stub, alias or migration is added. No installer module changes: `src/superclaude/cli/install_templates.py`, `src/superclaude/cli/install_retired_files.py`, `pyproject.toml` and `Makefile` stay as they are. The retire step covers commands, skills and agents only, so an installed `~/.claude/templates/documents/skill_template.md` on upgraded workspaces stays; that is an accepted risk.
- Files this plan may change: `src/superclaude/templates/documents/skill_template.md` (deleted), `tests/skills/test_review_severity_rule.py`, `tests/skills/fixtures/review_severity_cap_edits.yaml`, `tests/skills/fixtures/review_severity_sweep_edits.yaml`, `tests/unit/test_cli_install.py`, `docs/developer-guide/review-severity-rule.md`; and only with the owner's yes: `.dev/review-severity-rule/cap-edits.yaml`, `.dev/review-severity-rule/sweep-edits.yaml` (owner decision 1) and `CHANGELOG.md` (owner decision 2).
- Not edited: `docs/developer-guide/agent-dispositions.md` (frozen audit snapshot), `docs/releases/v6.1.0.md` (published release record), the six install transcripts under `docs/testing/`, every other `.dev/` record, and the three held stage 4 records of issue 552 (the older and the revised plan `TASK-WF-blockerStage4-20261116-030206` and `TASK-WF-blockerStage4-20261117-170451` and the request `stage4-request.md` of the `BLOCKER-CLASSIFICATION-PROGRAM-20261115` folder): they check text inside the template, their review-cap check already prints 0 on today's tree, and issue 552 is closed with stage 4 held. They stay unchanged; their disposition goes into the reason text of the `.dev/tasks/` scan key and into the retirement evidence file.
- Issue 1572 (the skill creator, assigned to another person) is not touched in any way. Its work in progress could not be read when this plan was written. If it turns out to load, copy or name the old template, stop and record that as an open owner decision; nothing in this plan edits its files.
- Order matters. The new tests are added and run red before the template is deleted. The template is deleted (by `git rm` or plain removal) before the first `make sync-dev` of the implementation, because `make sync-dev` copies but never deletes and a leftover ignored copy `.claude/templates/documents/skill_template.md` makes `make verify-sync` fail (Makefile reverse loop) and with it `tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero` inside `make test`. Never stage `.claude/` copies.
- The literal `skill_template.md` stays a plain string literal in the scan needle and in the absence test; never build it from pieces, or the exact scan keys of those two files go stale.
- Red evidence must come from assertion failures. An import error, collection error or missing fixture is not a valid red run.
- Test evidence goes under `./artifacts/`, the `artifacts/` folder of this plan's own package (never the project-root `artifacts/` folder). For any full test run keep only the summary line and the failure lines (issue 1591), never a whole verbose log.
- Environment: fix a red gate by fixing the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as 755), then run one full test run alone, in the background. When waiting on that run, wait on the process itself or bound the wait; a wait loop on a marker line must also stop when the test process is gone. A failure that remains must be shown to fail identically on a clean copy of `origin/integration` and be named in the evidence file.
- If the session's launch guard blocks a command that names a `.claude` path, check or remove the one generated file through the file tools or end the message with a `DECISION NEEDED:` line naming that exact file; never widen the removal to the directory.
- Plain English, no em or en dashes in any changed text (guide row, changelog bullet, test docstrings and comments).
Start sha: 3048f8cb7d9f94fa1ab707bfd9f0ce7dd8d6c364
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t3-red.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t3-red.log
new file mode 100644
index 000000000..a61703687
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t3-red.log
@@ -0,0 +1,7 @@
+E   AssertionError: must not name the retired starter: .dev/review-severity-rule/cap-edits.yaml
+E     must not name the retired starter: .dev/review-severity-rule/sweep-edits.yaml
+E     unexplained reference: docs/developer-guide/review-severity-rule.md
+E     must not name the retired starter: tests/skills/fixtures/review_severity_cap_edits.yaml
+E     must not name the retired starter: tests/skills/fixtures/review_severity_sweep_edits.yaml
+FAILED tests/skills/test_review_severity_rule.py::test_retired_template_names_only_in_history
+======================= 1 failed, 59 deselected in 0.83s =======================
diff --git a/tests/skills/test_review_severity_rule.py b/tests/skills/test_review_severity_rule.py
index c381d8ab2..39e0cdbc8 100644
--- a/tests/skills/test_review_severity_rule.py
+++ b/tests/skills/test_review_severity_rule.py
@@ -521,3 +521,103 @@ def test_k_zero_tolerance_only_with_a_qualifier():
     assert used == set(ZERO_TOLERANCE_ALLOW), (
         f"stale allowlist entries: {set(ZERO_TOLERANCE_ALLOW) - used}"
     )
+
+
+# --- (l) the retired skill starter is named only by explained history --------
+
+_RETIRED_NAME = "skill_template.md"
+
+# Files that carry the review-rule edit rows. They must never name the retired
+# starter, so a row that edits it can not come back. This wins over a prefix key.
+_MUST_NOT_NAME = (
+    "tests/skills/fixtures/review_severity_cap_edits.yaml",
+    "tests/skills/fixtures/review_severity_sweep_edits.yaml",
+    ".dev/review-severity-rule/cap-edits.yaml",
+    ".dev/review-severity-rule/sweep-edits.yaml",
+)
+
+# Tracked files that may still name the retired starter, and why. An exact key
+# equals the path; a key that ends in a slash is a prefix. A blank reason fails.
+_RETIRED_TEMPLATE_HISTORY = {
+    "tests/skills/test_review_severity_rule.py": (
+        "this scan names the starter as its needle and in its own notes"
+    ),
+    "tests/unit/test_cli_install.py": (
+        "the install tests name the starter to prove it is gone"
+    ),
+    "docs/developer-guide/agent-dispositions.md": (
+        "dated snapshot of the issue 572 audit; the column is stale in every row"
+    ),
+    "docs/releases/": "published release pages that record the starter as shipped",
+    "docs/testing/": "captured install output of release test runs",
+    ".dev/archive/": "archived worktree records",
+    ".dev/brainstorms/": "brainstorm records that discuss the starter",
+    ".dev/cleanup/bundle/": "cleanup audit evidence",
+    ".dev/codegraph-migration/evidence/": "migration evidence",
+    ".dev/designs/": "design research notes",
+    ".dev/estimation/dataset/": "estimation dataset rows",
+    ".dev/issuecleanup/": "open-issue review evidence",
+    ".dev/issues/": "per-issue work records",
+    ".dev/launch-level-observations/evidence/": "launch-level probe evidence",
+    ".dev/reflect/": "review run records",
+    ".dev/review-severity-rule/": (
+        "the rule's inventory and site notes (the two edit tables are excluded"
+        " by _MUST_NOT_NAME)"
+    ),
+    ".dev/tasks/": (
+        "plan and ledger records; the older and the revised stage 4 plans of"
+        " issue 552 and its stage 4 request check text inside the starter, stay"
+        " unchanged because issue 552 is closed with stage 4 held, and their"
+        " disposition is recorded in the retirement evidence of issue 1583"
+    ),
+}
+
+
+def _tracked_hits(name: str) -> list[str]:
+    """Tracked files whose text holds ``name``; git exit code 1 means no hit."""
+    proc = subprocess.run(
+        ["git", "grep", "-l", "-z", "-F", "-e", name],
+        cwd=_REPO,
+        capture_output=True,
+        text=True,
+    )
+    if proc.returncode == 1:
+        return []
+    if proc.returncode != 0:
+        raise RuntimeError(f"git grep failed ({proc.returncode}): {proc.stderr}")
+    return sorted(filter(None, proc.stdout.split("\0")))
+
+
+def _history_key(path: str) -> str | None:
+    for key in _RETIRED_TEMPLATE_HISTORY:
+        if path == key or (key.endswith("/") and path.startswith(key)):
+            return key
+    return None
+
+
+def test_retired_template_names_only_in_history():
+    """Every tracked file that names the retired starter is explained by a key.
+
+    Known limits: a new plan or script inside an already keyed group, a new live
+    reference inside an exact-key file, a name built from pieces, a future
+    release page that tells readers to use the file, and an editable-only run
+    for the duplicate wheel payload are not caught.
+    """
+    problems = []
+    keys_hit = set()
+    for path in _tracked_hits(_RETIRED_NAME):
+        if path in _MUST_NOT_NAME:
+            problems.append(f"must not name the retired starter: {path}")
+            continue
+        key = _history_key(path)
+        if key is None:
+            problems.append(f"unexplained reference: {path}")
+        else:
+            keys_hit.add(key)
+    for key in _RETIRED_TEMPLATE_HISTORY:
+        if key not in keys_hit:
+            problems.append(f"stale key, no tracked hit: {key}")
+    for key, reason in _RETIRED_TEMPLATE_HISTORY.items():
+        if not reason.strip():
+            problems.append(f"blank reason for key: {key}")
+    assert not problems, "\n".join(problems)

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
