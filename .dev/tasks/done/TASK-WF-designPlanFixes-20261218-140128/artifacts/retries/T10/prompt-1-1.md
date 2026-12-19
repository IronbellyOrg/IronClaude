3381a40cbd84b31beb4fafe962adea290e20626c
Review one task for spec compliance.

Task brief: ## Task 10: Cover the new script in the release-test docs

Depends on: Task 9

The install test `tests/skills/test_release_testing_e2e_install.py` was already updated in Task 3 (R1:MR-5). Edit `docs/testing/release/G01-routing-help.md` (the presence loop at line 68) to add `scripts/build-template.sh` after `scripts/record.sh`, leaving the Expected result as it is. Edit `docs/testing/release/README.md` (the offline tier near lines 20 to 30) with one sentence that the build helper is tested only with fake GitHub answers and that no release test row dispatches a live build.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_e2e_install.py -q` passes and the installed folder lists the five scripts (the test edit is Task 3's).
- `docs/testing/release/G01-routing-help.md` line 68 lists the file and the guide's Expected result text is unchanged.
- `uv run pytest tests/skills/test_release_testing_*.py -q` passes, and `git diff --stat` shows no change to `src/superclaude/cli/install_skill.py`.

AC ids (in source order):
T10.AC1: `uv run pytest tests/skills/test_release_testing_e2e_install.py -q` passes and the installed folder lists the five scripts (the test edit is Task 3's).
T10.AC2: `docs/testing/release/G01-routing-help.md` line 68 lists the file and the guide's Expected result text is unchanged.
T10.AC3: `uv run pytest tests/skills/test_release_testing_*.py -q` passes, and `git diff --stat` shows no change to `src/superclaude/cli/install_skill.py`.
Global constraints: ## Constraints
- Section numbers below ("section 3.5", "section 7") mean the headings of `./source.md`. Section 10 of the source is the list of findings of the first plan review; every item in it is carried out in the task named for it below.
- Tests come first: for every behavior, write the test, run it, save the failing run output to the `./artifacts/` file the task names, then make it pass. An acceptance bullet names the test file and the tests it needs; it never requires a test that a later task writes.
- Python is run with `uv run` only. No task dispatches a live workflow: every test uses the fake `gh` of `tests/skills/release_testing_fakes.py` (`FakeGh`, `ScratchRepo`) and reads only tracked files.
- `src/superclaude/` is the source of truth. After the edits run `make sync-dev` so the ignored development copies match; the generated development copies under the ignored `.claude/` folder are never staged or committed.
- Plain English in every text file this plan edits, with no em dash and no en dash (the skill tests check this). The skill and the command never print a command for a person to run.
- `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, `templates/` and `refs/result.md` of the release-testing skill, `src/superclaude/cli/install_skill.py` and `docs/developer-guide/release-pipeline.md` are not edited. No file of the Coder repository is touched. `.dev/issues/` is never committed.
- Skill folder in this plan: `src/superclaude/skills/sc-release-testing-protocol/` (written "skill folder"; script paths are `scripts/...` inside it). The protocol test is `tests/skills/test_release_testing_protocol.py`; the command test is `tests/commands/test_release_testing_command.py`; the new test file is `tests/skills/test_release_testing_build_template.py`.
Start sha: 3381a40cbd84b31beb4fafe962adea290e20626c
Diff against the start snapshot: diff --git a/docs/testing/release/G01-routing-help.md b/docs/testing/release/G01-routing-help.md
index d8af2b3c6..3bdd5269f 100644
--- a/docs/testing/release/G01-routing-help.md
+++ b/docs/testing/release/G01-routing-help.md
@@ -65,7 +65,7 @@ B=~/.claude/skills/sc-release-testing-protocol
 test -f "$B/SKILL.md"; echo "exit=$?"
 sed -n '1,4p' "$B/SKILL.md" | grep -c '^name: sc:release-testing-protocol'
 grep -c 'Skill sc:release-testing-protocol' ~/.claude/commands/sc/release-testing.md
-for f in refs/promote.md refs/run.md templates/catalogue.md templates/parent-body.md templates/test-body.md templates/record.md templates/result.md scripts/promote.sh scripts/file-tests.sh scripts/record.sh; do test -f "$B/$f" || echo "missing $f"; done; echo "files done"
+for f in refs/promote.md refs/run.md templates/catalogue.md templates/parent-body.md templates/test-body.md templates/record.md templates/result.md scripts/promote.sh scripts/file-tests.sh scripts/record.sh scripts/build-template.sh; do test -f "$B/$f" || echo "missing $f"; done; echo "files done"
 ```
 
 **Expected result:** `exit=0`, then `1`, then `1`, then `files done` with no `missing` line before it.
diff --git a/docs/testing/release/README.md b/docs/testing/release/README.md
index ef52254cb..47c3891ea 100644
--- a/docs/testing/release/README.md
+++ b/docs/testing/release/README.md
@@ -29,6 +29,7 @@ The catalogue is `~/.claude/skills/sc-release-testing-protocol/templates/catalog
 - There is no headless fallback. A candidate with no live session leaves every `GnnC` row `MISSING`, and only the owner's waiver (with the owner's own words) lets the verdict pass.
 - Run the tiers of a file in order, **one shell per tier**: the helper functions a Tier B file defines in its first step are used by its later steps. Every cross-cutting entry is one shell of its own.
 - Where a step says "covered by C1", the group's pytest folders already ran in the CI `Tests` workflow on this commit. Cite the path and do not rerun it.
+- The build helper `scripts/build-template.sh` is tested only with fake GitHub answers, and no release test row dispatches a live build.
 
 ## Placeholders
 
diff -- tests/skills/test_release_testing_build_template.py (untracked file, compared with the start snapshot)
--- a/tests/skills/test_release_testing_build_template.py
+++ b/tests/skills/test_release_testing_build_template.py
@@ -1345,3 +1345,30 @@
     assert not states_a_bound("Rows 120 to 130 of the catalogue.", numbers)
     for path in [SKILL_MD, *sorted((SKILL_DIR / "refs").glob("*.md"))]:
         assert not states_a_bound(path.read_text(encoding="utf-8"), numbers), path.name
+
+
+# ---------------------------------------------------------------------------
+# Task 10: the release-test docs name the script and say no row dispatches a live build
+# ---------------------------------------------------------------------------
+
+G01 = REPO_ROOT / "docs" / "testing" / "release" / "G01-routing-help.md"
+RELEASE_README = REPO_ROOT / "docs" / "testing" / "release" / "README.md"
+
+
+def test_the_g01_presence_loop_lists_the_script_after_record_sh_and_keeps_its_expected_result() -> None:
+    text = G01.read_text(encoding="utf-8")
+    (loop,) = [ln for ln in text.splitlines() if ln.startswith("for f in refs/promote.md")]
+    files = re.search(r"for f in (.*?); do", loop).group(1).split()
+    assert files[-2:] == ["scripts/record.sh", "scripts/build-template.sh"], files
+    # every script file of the skill is in the loop
+    on_disk = sorted(f"scripts/{p.name}" for p in SCRIPTS_DIR.glob("*.sh") if p.name != "common.sh")
+    assert [f for f in files if f.startswith("scripts/")] and set(on_disk) <= set(files), on_disk
+    assert "**Expected result:** `exit=0`, then `1`, then `1`, then `files done` with no `missing` line before it." in text
+
+
+def test_the_release_test_readme_says_the_build_helper_is_tested_with_fake_answers_only() -> None:
+    text = " ".join(RELEASE_README.read_text(encoding="utf-8").split())
+    assert (
+        "The build helper `scripts/build-template.sh` is tested only with fake GitHub answers, "
+        "and no release test row dispatches a live build."
+    ) in text

Codegraph context
index_state: fresh
checked_at: 2026-12-18T14:07:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
call codegraph only when index_state: fresh, never to widen scope
Dependents (Q2b, Grep on the floor; context only, not in the touched set):
- docs/testing/release/G01-routing-help.md line 68 is a shell loop run by a human tester; it only checks that files exist (test -f). The new script exists at src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh.
- docs/testing/release/README.md is read by the new test only; other tests in tests/skills/test_release_testing_*.py read the catalogue and the docs and pass (artifacts/t10-green.log: 54 passed e2e_install, 1232 passed whole release_testing set, install_skill.py diff empty).
- The red log artifacts/t10-red.log shows the two new tests failing before the doc edits (2 failed).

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
