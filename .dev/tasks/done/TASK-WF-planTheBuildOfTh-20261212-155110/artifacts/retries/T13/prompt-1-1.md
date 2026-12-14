cb2d9c38657cf8dd7cc13c981a9ad4798bbc5a27
Review one task for spec compliance.

Task brief: ## Task 13: Add the guide-removal sweep and the manifest-template test

Depends on: Task 11

Covers design section 2.5 rows T3 and T4 and the sweep of section 3 in `tests/skills/test_post_release_base_branch.py`.

Add `test_guides_d_and_e_are_gone` and `test_manifest_template_has_only_a_b_c`. T3 asserts that both guide templates are absent and that the tier-one and tier-two patterns of design section 3 find nothing in the skill folder and the command, with the scopes the section gives (tier two does not scan `refs/golden-rule-evidence.md` or `refs/fan-out-pattern.md`) and the one named exception (lines of `refs/additive-diff.md` that contain `D_user_e2e_guides`); write the en dash and the arrow as the Python escapes `\N{EN DASH}` and `\N{RIGHTWARDS ARROW}` so the test file stays ASCII, and keep the patterns case-sensitive. T4 loads the manifest template with `json.loads`, asserts the `workstreams` keys are exactly `A_user_docs`, `B_tech_docs` and `C_install_deploy`, and that no coverage-checklist row has a key containing `guide`.

Acceptance criteria:
- `uv run pytest tests/skills/test_post_release_base_branch.py -q` passes with all four new tests and every existing test.
- T3 fails if any one of the patterns is made to match (checked by adding the word `five workstreams` to a scratch copy of the text the test reads, then removing it).
- The test file contains no non-ASCII character.

AC ids (task T13):
T13.AC1: `uv run pytest tests/skills/test_post_release_base_branch.py -q` passes with all four new tests and every existing test.
T13.AC2: T3 fails if any one of the patterns is made to match (checked by adding the word `five workstreams` to a scratch copy of the text the test reads, then removing it).
T13.AC3: The test file contains no non-ASCII character.
Global constraints: ## Constraints

- The design `.dev/designs/20261210-post-release-update/design.md` is the single source of exact wording: each task names its section and edit row (E1 to E24, T1 to T4) and the executor takes the exact replacement text from that row. Its summary is `.dev/designs/20261210-post-release-update/summary.md`. The design folder and the issue files under `.dev/issues/1270/` are not part of the 16 product files.
- The 16 product files are `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, its `refs/additive-diff.md`, `refs/workstream-playbook.md`, `refs/golden-rule-evidence.md`, `templates/post-release-manifest.json`, `templates/post-release-report.md`, the two deleted templates `templates/user-test-guide.md` and `templates/sysop-test-guide.md`, `src/superclaude/commands/post-release.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/recommend/fixtures/routing_refresh_cases.json`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/skills/test_post_release_base_branch.py` and `tests/unit/test_cli_install.py`. Stop and record the reason instead of editing any other product file.
- Cite lines by their text, not by number: the development branch moved since the design was written (design section 4.5 lists the moved lines). Line numbers in the design are those of the older tip unless that section says otherwise.
- Lines that tests pin by text stay unchanged: the Anchor paragraph (starts `**Anchor the scan to the tagged commit.**`), the WARN bullet that ends `then continue, anchored to the tag`, the Output line and the Exit criteria line of Wave 0, the guardrail line `**PR target**` (two of its phrases, "offline fallback" and "ask the user", are pinned), the guardrail line that starts `**Never stage machine-generated / sync-output dirs**` (the second of the two audit rows of `tests/skills/test_worker_contract.py` quotes it; the first quotes the Anchor paragraph), and the six phrases of the S13 routing row (design section 2.6).
- New installed text names no `src/superclaude/...` path and no real branch name, uses role words (development branch, release step), and no command or script that matches the verb audit of design section 3 trap 1 (`git add`, `git commit`, `git push`, `git merge`, `gh pr`, `gh api`).
- Do not edit `refs/fan-out-pattern.md`, `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`, `docs/developer-guide/release-procedure.md`, `tests/docs/test_release_procedure.py`, anything under `docs/testing/`, or `.claude/`. Do not open a pull request, push, or merge.
- Issues 1267, 1269 and 1321 also add rows and entries to the routing guide, its plugin copy, `CHANGELOG.md`, `docs/user-guide/commands.md`, the never-as-worker lists and two routing-test sets. Edit only the post-release rows and sections and keep every other addition that is already on the branch.
- Use a plain hyphen, never an em dash, an en dash or an arrow, in new text of the design's rows (the design writes those characters as words where the file has them).
Start sha: cb2d9c38657cf8dd7cc13c981a9ad4798bbc5a27
Diff against the start snapshot: diff --git a/tests/skills/test_post_release_base_branch.py b/tests/skills/test_post_release_base_branch.py
index e36d22576..f3b93bf55 100644
--- a/tests/skills/test_post_release_base_branch.py
+++ b/tests/skills/test_post_release_base_branch.py
@@ -5,6 +5,7 @@ ref (never a bare local branch that can be far behind), report an unverified che
 and name no branch. CI-safe, no network.
 """
 
+import json
 import re
 from pathlib import Path
 
@@ -14,6 +15,38 @@ _SRC = Path(__file__).resolve().parents[2] / "src" / "superclaude"
 _SKILL = _SRC / "skills" / "sc-post-release-protocol" / "SKILL.md"
 _COMMAND = _SRC / "commands" / "post-release.md"
 _ADDITIVE = _SKILL.parent / "refs" / "additive-diff.md"
+_MANIFEST = _SKILL.parent / "templates" / "post-release-manifest.json"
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
+# These two files use "test guide" and "guide" as plain words, so tier two skips them.
+_SWEEP_SKIP_TIER_TWO = {"golden-rule-evidence.md", "fan-out-pattern.md"}
 
 
 def _lines() -> list[str]:
@@ -113,3 +146,42 @@ def test_baseline_is_the_tag_of_a_prior_manifest():
     assert "newest first" not in text
     assert "under the repo's version scheme" not in text
     assert "git show <tag>:CHANGELOG.md" in _ADDITIVE.read_text(encoding="utf-8")
+
+
+def _sweep_files(tier_two: bool) -> list[Path]:
+    files = sorted(p for p in _SKILL.parent.rglob("*") if p.is_file()) + [_COMMAND]
+    if tier_two:
+        files = [p for p in files if p.name not in _SWEEP_SKIP_TIER_TWO]
+    return files
+
+
+def test_guides_d_and_e_are_gone():
+    # Workstreams D and E (the hand-test guides) are deleted from the skill and the command.
+    templates = _SKILL.parent / "templates"
+    assert not (templates / "user-test-guide.md").exists()
+    assert not (templates / "sysop-test-guide.md").exists()
+    hits = []
+    for patterns, tier_two in ((_SWEEP_TIER_ONE, False), (_SWEEP_TIER_TWO, True)):
+        for path in _sweep_files(tier_two):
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
+def test_manifest_template_has_only_a_b_c():
+    data = json.loads(_MANIFEST.read_text(encoding="utf-8"))
+    assert set(data["workstreams"]) == {
+        "A_user_docs",
+        "B_tech_docs",
+        "C_install_deploy",
+    }
+    for row in data["coverage_checklist"]:
+        assert not [key for key in row if "guide" in key], row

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
