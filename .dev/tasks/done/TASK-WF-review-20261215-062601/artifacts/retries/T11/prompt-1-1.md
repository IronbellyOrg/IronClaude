1e3058f9b002317231ddfa94988b05e967f20e13
Review one task for spec compliance.

Task brief: ## Task 11: Rebuild the skill tests, retire the wording pins and reclassify the audit rows

Depends on: Task 9, Task 10

Rename the subject of the tests. Rewrite `tests/skills/test_post_release_base_branch.py` to keep only the issue 826 base-branch behaviour at the level of the skill's decisions (the skill reads the default branch live from the script, never hard-codes a branch, reports unverified as unverified, and the old bare-local-branch comparison is gone), and retire the pins that only freeze the old paragraph's wording (the `_paragraph()` helper, the `--prune` and `--tags` ordering pin; the behaviour is now tested in `test_post_release_resolve.py`). Extend `tests/skills/test_post_release_contract.py` (created in Task 3, F-01) with: the tag-resolution, baseline and no-guides sweep tests moved from the old file; the files table, the error table rows, the `mcps_available` definition, the PR clause, the Boundaries sentence, the scanner contract and the additive-diff rules; the protocol directory name test, whose docstring carries the installer reason (`_has_corresponding_command` in the installer strips only the `sc-` prefix, so a bare `sc-post-release` would be skipped as served by the command). In `tests/skills/test_worker_contract.py` re-key the two `deferred:P4` audit rows of the post-release skill (the former line-89 paragraph row and the `git add` guardrail row) to the new lines and give them the class `never-worker` with reasons in the pattern of `_RELEASE_PREP_REASON`: "/sc:post-release is on the never-as-worker list; ... runs only in a person's own session".

Acceptance criteria:
- `uv run pytest tests/skills/test_post_release_base_branch.py tests/skills/test_post_release_contract.py tests/skills/test_post_release_resolve.py tests/skills/test_post_release_manifest.py tests/skills/test_worker_contract.py tests/unit/test_cli_install.py -q` passes. Evidence of failing first is recorded: each new contract test is run once against the pre-change skill text (a copy of the old file read with `git show origin/integration:<path>` into a `mktemp -d` folder, pointed at through the test's path constants) before the text edits of Tasks 9 and 10 are kept.
- No test asserts a size, a line count or a file count of the command or the skill.
- The write-verb scan test in `tests/skills/test_worker_contract.py` passes with no unclassified hit and no stale row for the new `resolve.py` and the edited SKILL.md.

AC ids: T11.AC1, T11.AC2, T11.AC3
T11.AC1 = `uv run pytest tests/skills/test_post_release_base_branch.py tests/skills/test_post_release_contract.py tests/skills/test_post_release_resolve.py tests/skills/test_post_release_manifest.py tests/skills/test_worker_contract.py tests/unit/test_cli_install.py -q` passes. Evidence of failing first is recorded: each new contract test is run once against the pre-change skill text (a copy of the old file read with `git show origin/integration:<path>` into a `mktemp -d` folder, pointed at through the test's path constants) before the text edits of Tasks 9 and 10 are kept.
T11.AC2 = No test asserts a size, a line count or a file count of the command or the skill.
T11.AC3 = The write-verb scan test in `tests/skills/test_worker_contract.py` passes with no unclassified hit and no stale row for the new `resolve.py` and the edited SKILL.md.
Global constraints: ## Constraints

- Add no size, line-count or file-count limit to the command, the skill, its references or their tests. Pull request 1381 (issue 1379) removes the invented caps; do not touch or re-add those assertions.
- The Blocking worker-stance finding takes the review's recommendation: `/sc:post-release` is person-run and joins the never-as-worker list, with no `--unattended` section. The list cannot guard a governed work agent's brief or a command called by another command, and the skill says so; the supported caller is a person's own session, directly or through a command that person ran (F-02).
- Do not build the issue 1374 nesting (an `--anchor` flag, or `/sc:release-prep` calling post-release). Keep every edit compatible with it: no new flag, and no wording that forbids a caller from passing a version.
- Installed primitives (the command, the skill, its refs and its script) never name a `src/superclaude/...` path. They name the skill folder as `<skill base>` (installed `~/.claude/skills/sc-post-release-protocol/` first, then the project `.claude/skills/sc-post-release-protocol/`).
- Never stage or commit anything under `.claude/`. Edit `src/superclaude/` and the tests, then run `make sync-dev` and `make verify-sync` only to check.
- Python tests run with `uv run pytest`; the script is called in skill text as `uv run --no-project python "<skill base>/scripts/resolve.py" ...`. No `rm` command is used anywhere; scratch folders come from `mktemp -d` or pytest's `tmp_path`.
- Shared files (the never-as-worker list, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`) are edited by other workers: keep every addition and merge `origin/integration` before each push.
- Plain English, no em dashes or en dashes, times in US Central.
Start sha: 1e3058f9b002317231ddfa94988b05e967f20e13
Diff against the start snapshot: 
diff --git a/tests/skills/test_post_release_base_branch.py b/tests/skills/test_post_release_base_branch.py
index 913ef31cc..ceb907474 100644
--- a/tests/skills/test_post_release_base_branch.py
+++ b/tests/skills/test_post_release_base_branch.py
@@ -1,75 +1,59 @@
-"""Pin how /sc:post-release resolves the default branch and checks the tag lineage (issue 826).
-
-The skill must resolve the default branch live from the remote, compare the tag with the remote
-ref (never a bare local branch that can be far behind), report an unverified check as unverified,
-and name no branch. CI-safe, no network.
+"""The base-branch decisions of /sc:post-release (issue 826), at the level of what the skill tells the run.
+
+The skill must read the default branch live from the remote, compare the tag with the remote ref
+(never a bare local branch that can be far behind), report an unverified check as unverified,
+never use the offline fallback as a pull request base, and name no branch. The git steps behind
+those decisions run in scripts/resolve.py and are tested against real repositories in
+test_post_release_resolve.py; wording pins of the old one-paragraph check are retired. CI-safe,
+no network.
 """
 
-import json
 import re
 from pathlib import Path
 
 _SRC = Path(__file__).resolve().parents[2] / "src" / "superclaude"
 _SKILL = _SRC / "skills" / "sc-post-release-protocol" / "SKILL.md"
 _COMMAND = _SRC / "commands" / "post-release.md"
-_ADDITIVE = _SKILL.parent / "refs" / "additive-diff.md"
-_MANIFEST = _SKILL.parent / "templates" / "post-release-manifest.json"
-
-# Patterns that find a leftover of the deleted guide workstreams D and E. Case-sensitive on purpose
-# (a case-blind "A.E" pattern matches the word "are"). The en dash and the arrow are written as
-# escapes so this file stays ASCII.
-_SWEEP_TIER_ONE = [
-    re.compile(p)
-    for p in (
-        r"\bfive[ -]workstreams?\b",
-        r"\bA[-\N{EN DASH}\N{RIGHTWARDS ARROW}]E\b",
-        r"A/B/C/D/E",
-        r"\b[DE]_(?:user|sysop)_e2e_guides\b",
-        r"(?:user|sysop)-test-guide",
-        r"[Ww]orkstreams? [DE]\b",
-        r"\([DE]\)",
-        r"\bwhile D\b",
-        r"\brelease gate\b",
-        r'"[DE]":\{',
-    )
-]
-_SWEEP_TIER_TWO = [
-    re.compile(p)
-    for p in (
-        r"[Tt]est guides?",
-        r"[Ss]ysop[- ](?:guides?|surface|facing|only)",
-        r"\bA/D\b",
-        r"and/or E",
-        r"\bupdate guide\b",
-    )
-]
-
-
-def _lines() -> list[str]:
-    return _SKILL.read_text(encoding="utf-8").splitlines()
+
+
+def _text() -> str:
+    return _SKILL.read_text(encoding="utf-8")
 
 
 def _line_starting(prefix: str) -> str:
-    (line,) = [ln for ln in _lines() if ln.startswith(prefix)]
+    (line,) = [ln for ln in _text().splitlines() if ln.startswith(prefix)]
     return line
 
 
 def _guardrails() -> str:
-    text = "\n".join(_lines())
+    text = _text()
     return text[text.index("## Guardrails") :]
 
 
-# The wording pins of the old one-paragraph lineage check are retired: the git steps now run in
-# scripts/resolve.py and are tested against real repositories in test_post_release_resolve.py
-# (explicit fetch mapping, no --tags, a local tag the remote lacks survives the refresh). The
-# decisions the skill text hands to the run are pinned in test_post_release_contract.py.
+def test_default_branch_is_read_live_and_the_stale_pointer_is_only_a_fallback():
+    text = _text()
+    assert "git ls-remote --symref origin HEAD" in text
+    assert "git symbolic-ref refs/remotes/origin/HEAD" in text and "stale" in text
 
 
-def test_old_local_branch_comparison_is_gone():
-    text = _SKILL.read_text(encoding="utf-8")
+def test_tag_is_compared_with_the_remote_ref_never_a_bare_local_branch():
+    text = _text()
+    assert "refs/remotes/origin/<default-branch>" in text
+    assert "never compares against a bare local branch name" in text
     assert "git merge-base --is-ancestor <tag> <default-branch>" not in text
 
 
+def test_an_unverified_check_is_reported_as_unverified_never_as_passed():
+    text = _text()
+    assert "never report it as passed" in text
+    assert "unverified" in text
+
+
+def test_skill_text_names_no_literal_branch():
+    # The word "mainline" is allowed; a literal branch name is not.
+    assert re.search(r"\b(main|master|integration)\b", _text()) is None
+
+
 def test_output_and_exit_lines_say_resolved_with_source():
     output = _line_starting("**Output:** resolved tag")
     exit_criteria = _line_starting("**Exit criteria:** tag anchored")
@@ -78,7 +62,9 @@ def test_output_and_exit_lines_say_resolved_with_source():
 
 
 def test_warn_line_still_ends_with_the_tag():
-    (line,) = [ln for ln in _lines() if "then continue, anchored to the tag" in ln]
+    (line,) = [
+        ln for ln in _text().splitlines() if "then continue, anchored to the tag" in ln
+    ]
     assert line.rstrip().rstrip(".").endswith("then continue, anchored to the tag")
 
 
@@ -89,73 +75,5 @@ def test_guardrails_name_the_offline_fallback_and_ask_the_user():
 
 
 def test_post_release_command_has_no_base_flag():
-    # A static guard on a file the release work never edits: the command takes no new flag.
+    # A static guard: the command takes no base-branch flag.
     assert "--base" not in _COMMAND.read_text(encoding="utf-8")
-
-
-def test_tag_resolution_is_exact_and_untagged_route_is_gone():
-    # The tag is matched by exact name, locally and on origin; a missing tag stops the run.
-    text = _SKILL.read_text(encoding="utf-8")
-    for required in (
-        'scripts/resolve.py" tag <version>',
-        "tag exists only locally",
-        "origin could not be reached",
-        "No tag `<version>` found locally or on origin",
-        "The tag must be local after the fetch.",
-    ):
-        assert required in text, required
-    assert "whose name contains it" not in text
-    assert "pre-tag" not in text
-
-
-def test_baseline_is_the_tag_of_a_prior_manifest():
-    # The diff baseline is the highest tag below the version among manifests that name a tag.
-    line = _line_starting("- **Detect previous release tag**")
-    for required in ("name a `tag`", "version numbers", "ground-up"):
-        assert required in line, required
-    text = _SKILL.read_text(encoding="utf-8")
-    assert "newest first" not in text
-    assert "under the repo's version scheme" not in text
-    assert "git show <tag>:CHANGELOG.md" in _ADDITIVE.read_text(encoding="utf-8")
-
-
-def _sweep_files() -> list[Path]:
-    # Text files only: a compiled __pycache__ file is not source and cannot be read as text.
-    files = sorted(
-        p
-        for p in _SKILL.parent.rglob("*")
-        if p.is_file() and "__pycache__" not in p.parts
-    )
-    return files + [_COMMAND]
-
-
-def test_guides_d_and_e_are_gone():
-    # Workstreams D and E (the hand-run guides) are deleted from the skill and the command.
-    templates = _SKILL.parent / "templates"
-    assert not (templates / "user-test-guide.md").exists()
-    assert not (templates / "sysop-test-guide.md").exists()
-    hits = []
-    for patterns in (_SWEEP_TIER_ONE, _SWEEP_TIER_TWO):
-        for path in _sweep_files():
-            for number, line in enumerate(
-                path.read_text(encoding="utf-8").splitlines(), 1
-            ):
-                if path == _ADDITIVE and "D_user_e2e_guides" in line:
-                    continue  # the one named exception: Step 5 names the old keys on purpose
-                hits += [
-                    f"{path.name}:{number}: {p.pattern}"
-                    for p in patterns
-                    if p.search(line)
-                ]
-    assert not hits, hits
-
-
-def test_manifest_template_has_only_a_b_c():
-    data = json.loads(_MANIFEST.read_text(encoding="utf-8"))
-    assert set(data["workstreams"]) == {
-        "A_user_docs",
-        "B_tech_docs",
-        "C_install_deploy",
-    }
-    for row in data["coverage_checklist"]:
-        assert not [key for key in row if "guide" in key], row
diff --git a/tests/skills/test_post_release_contract.py b/tests/skills/test_post_release_contract.py
index 4fd198734..017c6a39a 100644
--- a/tests/skills/test_post_release_contract.py
+++ b/tests/skills/test_post_release_contract.py
@@ -5,17 +5,20 @@ and test_post_release_manifest.py; this file pins the decisions the text hands t
 1386). It pins words a reader acts on, never a length.
 """
 
+import os
 import re
 from pathlib import Path
 
 import pytest
 
-_SKILL_DIR = (
-    Path(__file__).resolve().parents[2]
-    / "src"
-    / "superclaude"
-    / "skills"
-    / "sc-post-release-protocol"
+_REPO = Path(__file__).resolve().parents[2]
+# POST_RELEASE_SKILL_DIR points the cases at another copy of the skill folder, for example the
+# text of an earlier release read with `git show` into a temporary folder, to see a case fail.
+_SKILL_DIR = Path(
+    os.environ.get(
+        "POST_RELEASE_SKILL_DIR",
+        _REPO / "src" / "superclaude" / "skills" / "sc-post-release-protocol",
+    )
 )
 _SKILL = _SKILL_DIR / "SKILL.md"
 _ADDITIVE = _SKILL_DIR / "refs" / "additive-diff.md"
@@ -243,7 +246,7 @@ def test_mode_detection_calls_baseline_and_says_how_far_behind_the_checkout_is()
 
 # --- SKILL.md: files table, skill-wide sections, error table, boundaries (findings N1, N4, M5) ----
 
-_COMMAND = _SKILL_DIR.parents[1] / "commands" / "post-release.md"
+_COMMAND = _REPO / "src" / "superclaude" / "commands" / "post-release.md"
 
 
 def _section(title: str) -> str:
@@ -339,7 +342,7 @@ def test_error_table_has_a_row_for_each_path(scenario):
 
 def test_error_table_rows_all_have_the_three_columns():
     rows = [ln for ln in _section("Error handling").splitlines() if ln.startswith("|")]
-    assert len(rows) > 10
+    assert rows and rows[0].startswith("| Scenario | Behavior | Fallback |")
     assert all(ln.count("|") == 4 for ln in rows)
 
 
@@ -437,3 +440,111 @@ def test_playbook_says_to_run_the_host_repos_own_install_script_first():
     ]
     assert "run that script first" in line and "do not write a second one" in line
     assert "superclaude" not in line and "src/" not in line
+
+
+# --- tag resolution, baseline, the deleted guide workstreams, the folder name (moved here) -------
+
+
+def _line_starting(prefix: str) -> str:
+    (line,) = [ln for ln in _skill().splitlines() if ln.startswith(prefix)]
+    return line
+
+
+def test_tag_resolution_is_exact_and_untagged_route_is_gone():
+    # The tag is matched by exact name, locally and on origin; a missing tag stops the run.
+    text = _skill()
+    for required in (
+        'scripts/resolve.py" tag <version>',
+        "tag exists only locally",
+        "origin could not be reached",
+        "No tag `<version>` found locally or on origin",
+        "The tag must be local after the fetch.",
+    ):
+        assert required in text, required
+    assert "whose name contains it" not in text
+    assert "pre-tag" not in text
+
+
+def test_baseline_is_the_tag_of_a_prior_manifest():
+    # The diff baseline is the highest tag below the version among manifests that name a tag.
+    line = _line_starting("- **Detect previous release tag**")
+    for required in ("name a `tag`", "version numbers", "ground-up"):
+        assert required in line, required
+    text = _skill()
+    assert "newest first" not in text
+    assert "under the repo's version scheme" not in text
+    assert "git show <tag>:CHANGELOG.md" in _additive()
+
+
+# Patterns that find a leftover of the deleted guide workstreams D and E. Case-sensitive on purpose
+# (a case-blind "A.E" pattern matches the word "are"). The en dash and the arrow are written as
+# escapes so this file stays ASCII.
+_SWEEP_TIER_ONE = [
+    re.compile(p)
+    for p in (
+        r"\bfive[ -]workstreams?\b",
+        r"\bA[-\N{EN DASH}\N{RIGHTWARDS ARROW}]E\b",
+        r"A/B/C/D/E",
+        r"\b[DE]_(?:user|sysop)_e2e_guides\b",
+        r"(?:user|sysop)-test-guide",
+        r"[Ww]orkstreams? [DE]\b",
+        r"\([DE]\)",
+        r"\bwhile D\b",
+        r"\brelease gate\b",
+        r'"[DE]":\{',
+    )
+]
+_SWEEP_TIER_TWO = [
+    re.compile(p)
+    for p in (
+        r"[Tt]est guides?",
+        r"[Ss]ysop[- ](?:guides?|surface|facing|only)",
+        r"\bA/D\b",
+        r"and/or E",
+        r"\bupdate guide\b",
+    )
+]
+
+
+def _sweep_files() -> list[Path]:
+    # Text files only: a compiled __pycache__ file is not source and cannot be read as text.
+    files = sorted(
+        p for p in _SKILL_DIR.rglob("*") if p.is_file() and "__pycache__" not in p.parts
+    )
+    return files + [_COMMAND]
+
+
+def test_guides_d_and_e_are_gone():
+    # Workstreams D and E (the hand-run guides) are deleted from the skill and the command.
+    templates = _SKILL_DIR / "templates"
+    assert not (templates / "user-test-guide.md").exists()
+    assert not (templates / "sysop-test-guide.md").exists()
+    hits = []
+    for patterns in (_SWEEP_TIER_ONE, _SWEEP_TIER_TWO):
+        for path in _sweep_files():
+            for number, line in enumerate(
+                path.read_text(encoding="utf-8").splitlines(), 1
+            ):
+                if path == _ADDITIVE and "D_user_e2e_guides" in line:
+                    continue  # the one named exception: Step 5 names the old keys on purpose
+                hits += [
+                    f"{path.name}:{number}: {p.pattern}"
+                    for p in patterns
+                    if p.search(line)
+                ]
+    assert not hits, hits
+
+
+def test_skill_folder_is_named_with_the_protocol_suffix():
+    """The skill folder must be `sc-post-release-protocol`, not the bare `sc-post-release`.
+
+    The installer's `_has_corresponding_command` helper (in the superclaude package's skill
+    installer) strips only the `sc-` prefix when it decides whether a skill is "served by a
+    command". A bare `sc-post-release` would be taken as served by the command `post-release` and
+    silently skipped during a standalone `superclaude install`. The `-protocol` suffix defeats that
+    match, so the skill is installed on its own. This reason used to be a guardrail sentence in
+    SKILL.md; it belongs here, with the check, because an installed skill needs no installer notes.
+    """
+    assert _SKILL_DIR.name == "sc-post-release-protocol"
+    assert (_SKILL_DIR / "SKILL.md").is_file()
+    assert not (_SKILL_DIR.parent / "sc-post-release").exists()
diff --git a/tests/skills/test_post_release_manifest.py b/tests/skills/test_post_release_manifest.py
index cd9823032..e3e0f7d79 100644
--- a/tests/skills/test_post_release_manifest.py
+++ b/tests/skills/test_post_release_manifest.py
@@ -59,6 +59,9 @@ def test_manifest_template_workstreams_are_still_only_a_b_c():
         "B_tech_docs",
         "C_install_deploy",
     }
+    # No row of the coverage checklist carries a guide column (the guide workstreams are gone).
+    for row in _template()["coverage_checklist"]:
+        assert not [key for key in row if "guide" in key], row
 
 
 def test_report_template_first_line_is_the_run_status():
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 17b7fb821..1f23d4a77 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -3219,6 +3219,10 @@ _POST_RELEASE_REASON = (
     "/sc:post-release is on the never-as-worker list; its temporary checkout of the tag and its "
     "other git writes run only in a person's own session, where a person confirms each outward step"
 )
+_POST_RELEASE_STAGE_REASON = (
+    "/sc:post-release is on the never-as-worker list; this guardrail only tells a person's own "
+    "session which host-repo paths it must not stage, and the run commits only when asked"
+)
 _RELEASE_WRITE_REASON = (
     "/sc:release is on the never-as-worker list; this merge, tag, push or temporary checkout "
     "runs only in the person's own session, after the owner's go"
@@ -3763,8 +3767,8 @@ WRITE_VERB_CLASSIFICATION = {
         "git add",
         "- **Never stage machine-generated / sync-output dirs** — respect whatever the host repo marks as generated or vendored (check its `.gitignore` and docs) and don't `git add` those paths. Note the convention varies: some repos gitignore such dirs, others commit them — follow the host repo's actual practice, don't assume.",
     ): (
-        "deferred:P4",
-        "/sc:post-release is converted in P4 with every outward and git-writing step off under --unattended (decision D4)",
+        "never-worker",
+        _POST_RELEASE_STAGE_REASON,
     ),
     (
         "src/superclaude/skills/sc-pr-submit-protocol/SKILL.md",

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
