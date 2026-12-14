f52c6b85733e2a9d56e9bf42bb71e6a1af0da7e8
Review one task for spec compliance.

Task brief: ## Task 12: Add the exact-tag test and the baseline test

Depends on: Task 3

Covers design section 2.5 rows T1 and T2 in `tests/skills/test_post_release_base_branch.py`.

Add `test_tag_resolution_is_exact_and_untagged_route_is_gone` and `test_baseline_is_the_tag_of_a_prior_manifest` to the existing file, using its helpers (`_lines`, `_line_starting`). T1 asserts that SKILL.md contains the seven strings of the T1 row and contains neither `whose name contains it` nor `pre-tag`. T2 asserts that the line starting `- **Detect previous release tag**` contains `name a `tag``, `version numbers` and `ground-up`, that SKILL.md has no `newest first` and no `under the repo's version scheme`, and that `refs/additive-diff.md` contains `git show <tag>:CHANGELOG.md`. No network, no new file.

Acceptance criteria:
- Both tests pass on the edited tree: `uv run pytest tests/skills/test_post_release_base_branch.py -k "tag_resolution or baseline" -q`.
- Both tests fail when run against the unedited skill text (checked by running them against `git show HEAD:` copies of the two files, or by reverting one string temporarily and restoring it).
- Every existing test of the file still passes without a changed expected string.

AC ids (task T12):
T12.AC1: Both tests pass on the edited tree: `uv run pytest tests/skills/test_post_release_base_branch.py -k "tag_resolution or baseline" -q`.
T12.AC2: Both tests fail when run against the unedited skill text (checked by running them against `git show HEAD:` copies of the two files, or by reverting one string temporarily and restoring it).
T12.AC3: Every existing test of the file still passes without a changed expected string.
Global constraints: ## Constraints

- The design `.dev/designs/20261210-post-release-update/design.md` is the single source of exact wording: each task names its section and edit row (E1 to E24, T1 to T4) and the executor takes the exact replacement text from that row. Its summary is `.dev/designs/20261210-post-release-update/summary.md`. The design folder and the issue files under `.dev/issues/1270/` are not part of the 16 product files.
- The 16 product files are `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, its `refs/additive-diff.md`, `refs/workstream-playbook.md`, `refs/golden-rule-evidence.md`, `templates/post-release-manifest.json`, `templates/post-release-report.md`, the two deleted templates `templates/user-test-guide.md` and `templates/sysop-test-guide.md`, `src/superclaude/commands/post-release.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/recommend/fixtures/routing_refresh_cases.json`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/skills/test_post_release_base_branch.py` and `tests/unit/test_cli_install.py`. Stop and record the reason instead of editing any other product file.
- Cite lines by their text, not by number: the development branch moved since the design was written (design section 4.5 lists the moved lines). Line numbers in the design are those of the older tip unless that section says otherwise.
- Lines that tests pin by text stay unchanged: the Anchor paragraph (starts `**Anchor the scan to the tagged commit.**`), the WARN bullet that ends `then continue, anchored to the tag`, the Output line and the Exit criteria line of Wave 0, the guardrail line `**PR target**` (two of its phrases, "offline fallback" and "ask the user", are pinned), the guardrail line that starts `**Never stage machine-generated / sync-output dirs**` (the second of the two audit rows of `tests/skills/test_worker_contract.py` quotes it; the first quotes the Anchor paragraph), and the six phrases of the S13 routing row (design section 2.6).
- New installed text names no `src/superclaude/...` path and no real branch name, uses role words (development branch, release step), and no command or script that matches the verb audit of design section 3 trap 1 (`git add`, `git commit`, `git push`, `git merge`, `gh pr`, `gh api`).
- Do not edit `refs/fan-out-pattern.md`, `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`, `docs/developer-guide/release-procedure.md`, `tests/docs/test_release_procedure.py`, anything under `docs/testing/`, or `.claude/`. Do not open a pull request, push, or merge.
- Issues 1267, 1269 and 1321 also add rows and entries to the routing guide, its plugin copy, `CHANGELOG.md`, `docs/user-guide/commands.md`, the never-as-worker lists and two routing-test sets. Edit only the post-release rows and sections and keep every other addition that is already on the branch.
- Use a plain hyphen, never an em dash, an en dash or an arrow, in new text of the design's rows (the design writes those characters as words where the file has them).
Start sha: f52c6b85733e2a9d56e9bf42bb71e6a1af0da7e8
Diff against the start snapshot: diff --git a/tests/skills/test_post_release_base_branch.py b/tests/skills/test_post_release_base_branch.py
index fd8a09e38..e36d22576 100644
--- a/tests/skills/test_post_release_base_branch.py
+++ b/tests/skills/test_post_release_base_branch.py
@@ -13,6 +13,7 @@ import pytest
 _SRC = Path(__file__).resolve().parents[2] / "src" / "superclaude"
 _SKILL = _SRC / "skills" / "sc-post-release-protocol" / "SKILL.md"
 _COMMAND = _SRC / "commands" / "post-release.md"
+_ADDITIVE = _SKILL.parent / "refs" / "additive-diff.md"
 
 
 def _lines() -> list[str]:
@@ -84,3 +85,31 @@ def test_guardrails_name_the_offline_fallback_and_ask_the_user():
 def test_post_release_command_has_no_base_flag():
     # A static guard on a file the release work never edits: the command takes no new flag.
     assert "--base" not in _COMMAND.read_text(encoding="utf-8")
+
+
+def test_tag_resolution_is_exact_and_untagged_route_is_gone():
+    # The tag is matched by exact name, locally and on origin; a missing tag stops the run.
+    text = _SKILL.read_text(encoding="utf-8")
+    for required in (
+        "git check-ref-format refs/tags/<version>",
+        "git tag --list -- <version>",
+        "git ls-remote --tags origin refs/tags/<version>",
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
+    text = _SKILL.read_text(encoding="utf-8")
+    assert "newest first" not in text
+    assert "under the repo's version scheme" not in text
+    assert "git show <tag>:CHANGELOG.md" in _ADDITIVE.read_text(encoding="utf-8")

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
