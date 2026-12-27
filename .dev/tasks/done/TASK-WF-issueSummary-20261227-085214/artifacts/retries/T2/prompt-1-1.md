44f5ddd0f16b3637b811d86dbc6842ccd1e44a01
Review one task for spec compliance.

Task brief: ## Task 2: Drop every test line that names a root copy

Covers: REQ-1787002

Edit only test files, keeping their coverage of the maintained copies:

- `tests/commands/test_help_text_fixes.py`: remove the root entries at lines 17, 41, 92 and 93.
- `tests/skills/test_issue_worker_agents.py`: remove `"agents"`, `"commands"`, `"skills"` from `_SURFACE_DIRS` (lines 798-800) and the two root labels expected at lines 967-968; adjust the test's name or docstring if it still says it covers the repository root.
- `tests/skills/test_review_severity_rule.py`: remove `"commands"`, `"agents"`, `"skills"` from `_SCAN_TREES` (line 28), the root arguments in the scan at line 174, and the `SWEEP_ALLOW` entry for `agents/sc-pm-agent.md` (lines 403-406).
- `tests/cli/test_install_retired_files.py`: remove the optional root `skills/` read (lines 89-91).

Acceptance criteria:
- No test reads or expects a file under the root `agents/`, `commands/` or `skills/` folders, apart from the retirement list in `tests/docs/test_retired_docs_absent.py`.
- `uv run pytest tests/commands/test_help_text_fixes.py tests/skills/test_issue_worker_agents.py tests/skills/test_review_severity_rule.py tests/cli/test_install_retired_files.py -q` passes.

AC ids: T2.AC1.. are the Acceptance criteria bullets in order.
Global constraints: - Question D1 is answered "retire" (the repository root is no longer meant to load as a Claude Code plugin): the coordinator's reply of 2026-12-27, from decision run 20261227T084256Z-1787-top-folders made on the owner's order. No file outside `.dev/` is changed until the plan is approved.
- Do not change anything under `plugins/superclaude/`. Do not change `src/superclaude/` except the two root-folder fallbacks in `src/superclaude/cli/install_skill.py`.
- File no follow-up issue (owner's standing order, 2026-12-27). Anything left open is written as a known note in the pull request text; no audit statement gets the outcome "moved to an issue".
- Dated records (`docs/releases/`, `docs/designs/spec-panel-review-loop.md`, `docs/testing/`, `tests/skills/fixtures/review_severity_sweep_edits.yaml` and its twin `.dev/review-severity-rule/sweep-edits.yaml`) stay as written.
- Use `uv run` for every Python command. A full suite run (`uv run pytest -q` or `make test`) needs a slot from the coordinator first: ask before starting it.
- Ledger note: the full-suite runs written in Task 1 and Task 4 are replaced by targeted tests, lint, verify-sync and tests/cli/test_verify_sync_hooks.py (coordinator approval of 2026-12-27). Baseline and after-change results are summaries under ./artifacts/.
Start sha: 44f5ddd0f16b3637b811d86dbc6842ccd1e44a01
Diff against the start snapshot: 
diff --git a/tests/cli/test_install_retired_files.py b/tests/cli/test_install_retired_files.py
index 977c6dade8..2590191540 100644
--- a/tests/cli/test_install_retired_files.py
+++ b/tests/cli/test_install_retired_files.py
@@ -86,9 +86,6 @@ def sha(content: bytes) -> str:
 def _shipped_sources() -> dict[str, set[str]]:
     src = REPO / "src" / "superclaude"
     skills = {p.name for p in (src / "skills").iterdir() if p.is_dir()}
-    root_skills = REPO / "skills"
-    if root_skills.is_dir():
-        skills |= {p.name for p in root_skills.iterdir() if p.is_dir()}
     return {
         "commands": {p.stem for p in (src / "commands").glob("*.md")},
         "agents": {p.stem for p in (src / "agents").glob("*.md")},
diff --git a/tests/commands/test_help_text_fixes.py b/tests/commands/test_help_text_fixes.py
index bd6a08b782..5ab9b31aa1 100644
--- a/tests/commands/test_help_text_fixes.py
+++ b/tests/commands/test_help_text_fixes.py
@@ -14,7 +14,6 @@ _COMMANDS = _REPO / "src/superclaude/commands"
 _BUSINESS_PANEL_FILES = (
     "src/superclaude/commands/business-panel.md",
     "plugins/superclaude/commands/business-panel.md",
-    "commands/sc-business-panel.md",
 )
 
 
@@ -38,7 +37,6 @@ def test_business_panel_supplies_a_description_the_help_listing_reads(relative):
 _CLEANUP_FILES = (
     "src/superclaude/commands/cleanup.md",
     "plugins/superclaude/commands/cleanup.md",
-    "commands/sc-cleanup.md",
 )
 
 
@@ -89,8 +87,6 @@ _PM_FILES = (
     "src/superclaude/skills/sc-pm-protocol/SKILL.md",
     "plugins/superclaude/commands/pm.md",
     "plugins/superclaude/agents/pm-agent.md",
-    "commands/sc-pm.md",
-    "agents/sc-pm-agent.md",
 )
 
 # Wording that told users PM starts by itself or restores memory by itself.
diff --git a/tests/skills/test_issue_worker_agents.py b/tests/skills/test_issue_worker_agents.py
index c61f132c0b..3cd16c44c4 100644
--- a/tests/skills/test_issue_worker_agents.py
+++ b/tests/skills/test_issue_worker_agents.py
@@ -773,8 +773,8 @@ def test_repo_scan_fails_on_a_judgement_job_that_drops_repo(tmp_path):
 # Claude Code refuses a helper's Write of a new .md file whose name starts with
 # REPORT, SUMMARY, FINDINGS or ANALYSIS (any letter case). The check above
 # covers only the sc:issue surfaces. The scanner below covers every skill,
-# agent, command, rule, template, mode and output style, the plugin mirror and
-# the repository-root copies. A name is a violation only when its own clause
+# agent, command, rule, template, mode and output style, and the plugin
+# mirror. A name is a violation only when its own clause
 # (the text between sentence ends) holds a write word and no reader or
 # publication marker tied to that name. Shortcut: a write instruction split
 # across two lines is not caught; the allowlist and the mutation cases are the
@@ -795,9 +795,6 @@ _SURFACE_DIRS = (
     "plugins/superclaude/core",
     "plugins/superclaude/rules",
     "plugins/superclaude/modes",
-    "agents",
-    "commands",
-    "skills",
 )
 # A name token: a path or word ending in .md that is not followed by another
 # extension (REPORT.md.draft is an allowed draft name, not a refused one).
@@ -959,13 +956,11 @@ def test_scanner_passes_readers_drafts_and_publication(text):
     assert scan_text_for_refused_names(text) == [], text
 
 
-def test_scanner_covers_mirror_and_repo_root_surfaces():
+def test_scanner_covers_source_and_mirror_surfaces():
     labels = set(instruction_surface_texts())
     for expected in (
         "src/superclaude/agents/pm-agent.md",
         "plugins/superclaude/agents/pm-agent.md",
-        "agents/sc-pm-agent.md",
-        "commands/sc-pm.md",
         "src/superclaude/core/RULES.md",
         "src/superclaude/templates/workflow/99_mdtm_template_generic_task_old.md",
         "src/superclaude/skills/sc-reflect-protocol/SKILL.md",
diff --git a/tests/skills/test_review_severity_rule.py b/tests/skills/test_review_severity_rule.py
index 7894e46002..314f244962 100644
--- a/tests/skills/test_review_severity_rule.py
+++ b/tests/skills/test_review_severity_rule.py
@@ -25,7 +25,7 @@ _REPO = Path(__file__).resolve().parents[2]
 _FIXTURES = Path(__file__).resolve().parent / "fixtures"
 STYLE = _REPO / "src/superclaude/output-styles/pragmatic.md"
 
-_SCAN_TREES = ("src", "plugins", "commands", "agents", "skills")
+_SCAN_TREES = ("src", "plugins")
 
 
 def _flat(text: str) -> str:
@@ -170,9 +170,7 @@ def test_a_matcher_ignores_the_new_rule_text():
 
 
 def test_a_no_any_severity_wording_in_tracked_primitives():
-    hits = _scan_phrases(
-        _files_under("src", "plugins", "commands", "agents"), BANNED_SEVERITY_PHRASES
-    )
+    hits = _scan_phrases(_files_under("src", "plugins"), BANNED_SEVERITY_PHRASES)
     assert not hits, "any-severity wording survives:\n" + "\n".join(hits)
 
 
@@ -400,10 +398,6 @@ FIX_LOOP_PATTERNS = {
 _FIX_LOOP_RES = {k: re.compile(p, re.IGNORECASE) for k, p in FIX_LOOP_PATTERNS.items()}
 _PM_EXAMPLE_REASON = "pm-agent example: describes the PM agent's self-improvement doc update after a mistake, not a review fix loop"
 SWEEP_ALLOW = {
-    (
-        "agents/sc-pm-agent.md",
-        "- Adds prevention checklist if issues found",
-    ): _PM_EXAMPLE_REASON,
     (
         "src/superclaude/agents/pm-agent.md",
         "- Adds prevention checklist if issues found",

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
