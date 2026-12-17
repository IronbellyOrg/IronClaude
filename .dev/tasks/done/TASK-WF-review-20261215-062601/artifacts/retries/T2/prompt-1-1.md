3e94e342398c01c1c4a46007b3309a020039e2ff
Review one task for spec compliance.

Task brief: ## Task 2: Add run status, lineage and schema version 2 to the templates

Edit `src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json`: set `schema_version` to 2 and add top-level `status` (default `incomplete`; the allowed values are `incomplete` and `complete`) and `lineage` (default `unverified`; allowed `passed`, `failed`, `unverified`), both described in `_comment`. Edit `src/superclaude/skills/sc-post-release-protocol/templates/post-release-report.md`: add a first line `Status: incomplete` above the existing content, with one sentence in the template's own comment saying that Wave 5 replaces it with `Status: complete` and that the RESULT header stays the first HTML comment block. Keep the report's "never assume an owner/name" line as it is.

Acceptance criteria:
- `json.loads` of the manifest template gives `schema_version == 2`, `status == "incomplete"` and `lineage == "unverified"`, and the workstreams still have only `A_user_docs`, `B_tech_docs` and `C_install_deploy`.
- The report template's first line is `Status: incomplete`.
- A test in `tests/skills/test_post_release_manifest.py` (created here with the template case, F-01) fails against the old template and passes against the new one.

AC ids: T2.AC1, T2.AC2, T2.AC3
T2.AC1 = `json.loads` of the manifest template gives `schema_version == 2`, `status == "incomplete"` and `lineage == "unverified"`, and the workstreams still have only `A_user_docs`, `B_tech_docs` and `C_install_deploy`.
T2.AC2 = The report template's first line is `Status: incomplete`.
T2.AC3 = A test in `tests/skills/test_post_release_manifest.py` (created here with the template case, F-01) fails against the old template and passes against the new one.
Global constraints: ## Constraints

- Add no size, line-count or file-count limit to the command, the skill, its references or their tests. Pull request 1381 (issue 1379) removes the invented caps; do not touch or re-add those assertions.
- The Blocking worker-stance finding takes the review's recommendation: `/sc:post-release` is person-run and joins the never-as-worker list, with no `--unattended` section. The list cannot guard a governed work agent's brief or a command called by another command, and the skill says so; the supported caller is a person's own session, directly or through a command that person ran (F-02).
- Do not build the issue 1374 nesting (an `--anchor` flag, or `/sc:release-prep` calling post-release). Keep every edit compatible with it: no new flag, and no wording that forbids a caller from passing a version.
- Installed primitives (the command, the skill, its refs and its script) never name a `src/superclaude/...` path. They name the skill folder as `<skill base>` (installed `~/.claude/skills/sc-post-release-protocol/` first, then the project `.claude/skills/sc-post-release-protocol/`).
- Never stage or commit anything under `.claude/`. Edit `src/superclaude/` and the tests, then run `make sync-dev` and `make verify-sync` only to check.
- Python tests run with `uv run pytest`; the script is called in skill text as `uv run --no-project python "<skill base>/scripts/resolve.py" ...`. No `rm` command is used anywhere; scratch folders come from `mktemp -d` or pytest's `tmp_path`.
- Shared files (the never-as-worker list, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`) are edited by other workers: keep every addition and merge `origin/integration` before each push.
- Plain English, no em dashes or en dashes, times in US Central.
Start sha: 3e94e342398c01c1c4a46007b3309a020039e2ff
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json b/src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json
index 7d0626399..d2933170a 100644
--- a/src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json
+++ b/src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json
@@ -1,6 +1,8 @@
 {
-  "schema_version": 1,
-  "_comment": "Machine-readable record of a release's external-surface pass. The NEXT run diffs against this to stay incremental. Carry forward unchanged entries so this stays a complete picture of the surface, not just one release's delta. Fill every field from real evidence; leave arrays empty rather than inventing entries.",
+  "schema_version": 2,
+  "status": "incomplete",
+  "lineage": "unverified",
+  "_comment": "Machine-readable record of a release's external-surface pass. The NEXT run diffs against this to stay incremental. Carry forward unchanged entries so this stays a complete picture of the surface, not just one release's delta. Fill every field from real evidence; leave arrays empty rather than inventing entries. status is incomplete while the run is still working (a stub left by an aborted run) and complete only after the run recorded every workstream, honest red results and open gaps included; only a complete manifest can be the next run's baseline. lineage is passed, failed or unverified: the result of the tag-on-mainline check. schema_version 2 added status and lineage; a manifest of schema_version 1 has neither key and was written once at the end of its run, so it counts as complete.",
   "repo": "<repo-name>",
   "version": "<version, e.g. v1.4.1>",
   "tag": "<git tag>",
diff --git a/src/superclaude/skills/sc-post-release-protocol/templates/post-release-report.md b/src/superclaude/skills/sc-post-release-protocol/templates/post-release-report.md
index c34f88248..4296b8145 100644
--- a/src/superclaude/skills/sc-post-release-protocol/templates/post-release-report.md
+++ b/src/superclaude/skills/sc-post-release-protocol/templates/post-release-report.md
@@ -1,7 +1,10 @@
+Status: incomplete
+
 <!--
 Template: post-release-report.md
 Fill every section from real evidence. Gaps and red results are correct outcomes — report them, don't hide them (see refs/golden-rule-evidence.md).
 Replace <bracketed> placeholders. Delete these comment blocks in the final file.
+The first line is the run status. The run writes this file as a stub when the RUN header is emitted, and `scripts/resolve.py finish` replaces the line with `Status: complete` at the end of Wave 5. The SC:POST-RELEASE:RESULT header stays the first HTML-comment block of the finished report.
 -->
 
 # Post-Release Report — `<version>`
diff --git a/tests/skills/test_post_release_manifest.py b/tests/skills/test_post_release_manifest.py
new file mode 100644
index 000000000..28551e322
--- /dev/null
+++ b/tests/skills/test_post_release_manifest.py
@@ -0,0 +1,54 @@
+"""Manifest and report templates of /sc:post-release, and the baseline rules that read them.
+
+The template cases pin the run status, the lineage result and the schema version (issue 1386,
+findings M2, M3 and N6). The baseline, stub and finish cases run `scripts/resolve.py` against
+real git repositories; they are added with the script.
+"""
+
+import json
+from pathlib import Path
+
+_SKILL = (
+    Path(__file__).resolve().parents[2]
+    / "src"
+    / "superclaude"
+    / "skills"
+    / "sc-post-release-protocol"
+)
+_MANIFEST = _SKILL / "templates" / "post-release-manifest.json"
+_REPORT = _SKILL / "templates" / "post-release-report.md"
+
+
+def _template() -> dict:
+    return json.loads(_MANIFEST.read_text(encoding="utf-8"))
+
+
+def test_manifest_template_is_schema_two_and_starts_incomplete():
+    data = _template()
+    assert data["schema_version"] == 2
+    # A stub left by an aborted run must never read as a finished inventory.
+    assert data["status"] == "incomplete"
+    assert data["lineage"] == "unverified"
+
+
+def test_manifest_template_comment_names_the_allowed_values():
+    comment = _template()["_comment"]
+    for word in ("incomplete", "complete", "passed", "failed", "unverified"):
+        assert word in comment, word
+
+
+def test_manifest_template_workstreams_are_still_only_a_b_c():
+    assert set(_template()["workstreams"]) == {
+        "A_user_docs",
+        "B_tech_docs",
+        "C_install_deploy",
+    }
+
+
+def test_report_template_first_line_is_the_run_status():
+    first = _REPORT.read_text(encoding="utf-8").splitlines()[0]
+    assert first == "Status: incomplete"
+
+
+def test_report_template_keeps_the_never_assume_an_owner_line():
+    assert "never assume an owner/name" in _REPORT.read_text(encoding="utf-8")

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
