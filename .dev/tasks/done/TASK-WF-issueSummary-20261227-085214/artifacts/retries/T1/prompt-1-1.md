59c7f84d85f3834429e834e9ea4c895057e5524f
Review one task for spec compliance.

Task brief: ## Task 1: Remove both root-skills fallbacks from the skill installer

Covers: REQ-1787002

Before the first edit of any task, get a full-suite slot, run `uv run pytest -q` and record each failing test by name in `./artifacts/baseline-tests.md` (F3).

In `src/superclaude/cli/install_skill.py` delete the source-checkout block in `_get_skill_source` (lines 144-148) and the one in `list_available_skills` (lines 185-187), so both read only the packaged `skills/` folder next to the package. Add one test to `tests/cli/test_install_skill_safety.py` that builds a fake checkout (a `src/superclaude/` layout plus a root `skills/<name>/SKILL.md`) in a temporary folder and points the module at it. In `scripts/gen_retired_install_data.py` remove `ROOT_SKILLS_DIR` (line 43), its comment and its use in `_shipped_skills` (line 112), which exist only to mirror that fallback. This script is outside the issue's allowed file list; record it as an exception with this reason. The new test's file, `tests/cli/test_install_skill_safety.py`, is also outside that list; record it as an exception too (F2).

Acceptance criteria:
- A skill that exists only in the root `skills/` folder of a source checkout is neither listed nor resolved; the new test fails before the change and passes after it.
- Every packaged skill is listed and installed as before: `uv run pytest tests/cli/test_install_skill_safety.py tests/cli/test_install_retired_files.py -q` passes.
- The callers of `list_available_skills` and `_get_skill_source` (the install-skill command in `src/superclaude/cli/main.py` and `src/superclaude/cli/install_skills.py`) need no change.
- Running `scripts/gen_retired_install_data.py` in its check mode, as `tests/cli/test_install_retired_files.py` does, reports no change to `src/superclaude/cli/install_retired_data.py`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/install_skill.py:180

AC ids: T1.AC1.. are the Acceptance criteria bullets in order.
Global constraints: - Question D1 is answered "retire" (the repository root is no longer meant to load as a Claude Code plugin): the coordinator's reply of 2026-12-27, from decision run 20261227T084256Z-1787-top-folders made on the owner's order. No file outside `.dev/` is changed until the plan is approved.
- Do not change anything under `plugins/superclaude/`. Do not change `src/superclaude/` except the two root-folder fallbacks in `src/superclaude/cli/install_skill.py`.
- File no follow-up issue (owner's standing order, 2026-12-27). Anything left open is written as a known note in the pull request text; no audit statement gets the outcome "moved to an issue".
- Dated records (`docs/releases/`, `docs/designs/spec-panel-review-loop.md`, `docs/testing/`, `tests/skills/fixtures/review_severity_sweep_edits.yaml` and its twin `.dev/review-severity-rule/sweep-edits.yaml`) stay as written.
- Use `uv run` for every Python command. A full suite run (`uv run pytest -q` or `make test`) needs a slot from the coordinator first: ask before starting it.
- Ledger note: the full-suite runs written in Task 1 and Task 4 are replaced by targeted tests, lint, verify-sync and tests/cli/test_verify_sync_hooks.py (coordinator approval of 2026-12-27). Baseline and after-change results are summaries under ./artifacts/.
Start sha: 59c7f84d85f3834429e834e9ea4c895057e5524f
Diff against the start snapshot: 
diff --git a/scripts/gen_retired_install_data.py b/scripts/gen_retired_install_data.py
index 1572744386..9b5e2dce75 100644
--- a/scripts/gen_retired_install_data.py
+++ b/scripts/gen_retired_install_data.py
@@ -39,8 +39,6 @@ OUTPUT = "src/superclaude/cli/install_retired_data.py"
 COMMANDS_DIR = "src/superclaude/commands"
 SKILLS_DIR = "src/superclaude/skills"
 AGENTS_DIR = "src/superclaude/agents"
-# ``install_skill.list_available_skills`` also scans this folder in a source checkout.
-ROOT_SKILLS_DIR = "skills"
 
 # The installers skip these files (install_commands.py, install_agents.py).
 COMMAND_EXCLUDE = {"README.md"}
@@ -109,10 +107,9 @@ def _skill_folders(repo: Path, folder: str, ref: str | None) -> list[str]:
 
 def _shipped_skills(repo: Path, ref: str | None = None) -> set[str]:
     names: set[str] = set()
-    for folder in (SKILLS_DIR, ROOT_SKILLS_DIR):
-        for name in _skill_folders(repo, folder, ref):
-            names.add(name)
-            names.add(name.replace("_", "-"))
+    for name in _skill_folders(repo, SKILLS_DIR, ref):
+        names.add(name)
+        names.add(name.replace("_", "-"))
     return names
 
 
diff --git a/src/superclaude/cli/install_skill.py b/src/superclaude/cli/install_skill.py
index 9bd00b5b10..70539beea1 100644
--- a/src/superclaude/cli/install_skill.py
+++ b/src/superclaude/cli/install_skill.py
@@ -141,12 +141,6 @@ def _get_skill_source(skill_name: str) -> Optional[Path]:
     # Packaged skills (src/superclaude/skills/…)
     skill_dirs.extend(_candidate_paths(package_root / "skills"))
 
-    # Repository root skills/ when running from source checkout
-    repo_root = package_root.parent  # -> src/
-    if repo_root.name == "src":
-        project_root = repo_root.parent
-        skill_dirs.extend(_candidate_paths(project_root / "skills"))
-
     for candidate in skill_dirs:
         if _is_valid_skill_dir(candidate):
             return candidate
@@ -182,10 +176,6 @@ def list_available_skills() -> list[str]:
         package_root / "skills",
     ]
 
-    repo_root = package_root.parent
-    if repo_root.name == "src":
-        candidate_dirs.append(repo_root.parent / "skills")
-
     skills: List[str] = []
     seen: set[str] = set()
 
diff --git a/tests/cli/test_install_skill_safety.py b/tests/cli/test_install_skill_safety.py
index ac85f86bfb..0bfea4dfef 100644
--- a/tests/cli/test_install_skill_safety.py
+++ b/tests/cli/test_install_skill_safety.py
@@ -363,3 +363,20 @@ def test_skill_served_by_a_command_is_kept_and_named(home, skills_mod, monkeypat
     assert (older / "SKILL.md").read_text() == "old copy"
     assert "rm -r" in message
     assert str(older) in message
+
+
+def test_root_skills_folder_of_a_checkout_is_not_read(
+    home, skill_mod, monkeypatch, tmp_path
+):
+    checkout = tmp_path / "checkout"
+    for base, name in (("src/superclaude/skills", "packaged"), ("skills", "rootonly")):
+        (checkout / base / name).mkdir(parents=True)
+        (checkout / base / name / "SKILL.md").write_text(name)
+    monkeypatch.setattr(
+        skill_mod,
+        "__file__",
+        str(checkout / "src" / "superclaude" / "cli" / "install_skill.py"),
+    )
+
+    assert skill_mod.list_available_skills() == ["packaged"]
+    assert skill_mod._get_skill_source("rootonly") is None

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
