8ef03820507c2d9ba6ee1404e8e040f288149cf4
Review one task for spec compliance.

Task brief: Task 4 (id T4): Test startup ordering, precedence and the absence of a vendored guide. Depends on Tasks 2 and 3 (complete). Create `tests/skills/test_coordinator_startup_contract.py`. Every check is a function that takes a skill directory; the real tests call it with `REPO_ROOT / "src" / "superclaude" / "skills" / "sc-coordinator-protocol"`, and each mutation case copies that directory with `shutil.copytree` into `tmp_path`, applies one edit and asserts the function raises. The checks: Ordering: in `SKILL.md` the first wave heading is Wave 0, the wave numbers run on without a gap, the first Bash command in the Wave 0 section names `load-guide.sh`, none of `worker-start`, `task-create`, `dispatch` or `run-create` appears in any text before the Wave 0 heading, and the first line of every later wave section says it starts only after Wave 0 succeeded. The Wave 0 reference is exempt from the verb check by section (it states the rule), not by sentence meaning. Refusal: the reference says exit 3 and exit 4 dispatch nothing and report `E-COORD-NO-GUIDE`. Precedence: the reference states that the worker contract and the approved plan win, and each of `Run rule`, `WC-8` and `WC-13` named in it is found as a heading or rule label in `src/superclaude/core/WORKER-CONTRACT.md`, located from the repository root by the test. No vendored guide: no skill file has more than 200 lines, and no skill file and no file under `tests/skills/fixtures/` contains `Handoff owner` or `Classify the role`. Installed-path rule: no skill file contains the text `src/superclaude/`.
AC ids:
T4.AC1: `uv run pytest tests/skills/test_coordinator_startup_contract.py -v` passes, and its mutation cases fail the matching check when Wave 0 and Wave 1 are swapped in a copy, when `E-COORD-NO-GUIDE` is removed from the reference copy, when a file containing `Handoff owner` is added to the copy, and when a `src/superclaude/` path is added to a copy.
T4.AC2: `uv run pytest tests/skills -q` passes with the two new files added, and `uv run pytest tests/skills/test_worker_contract.py -q` still passes unchanged.
Global constraints: No copy, excerpt or paraphrase of Orca's guide is stored under `src/superclaude/skills/sc-coordinator-protocol/` or `tests/`; the guide text lives only in the loader's standard output at run time. The two role headings `Handoff owner` and `Classify the role` may appear in the test file only as detection needles. The refusal code `E-COORD-NO-GUIDE` is provisional until issue 783 names its row; it lives only in the loader and the Wave 0 reference, never in the worker contract. Do not edit `src/superclaude/core/WORKER-CONTRACT.md` or `src/superclaude/hooks/scripts/launch-level-guard.sh`. Skill files name other installed primitives by installed path only, never by a `src/superclaude/` path. Do not touch the Coder repository, and do not create or comment on a GitHub issue. Edit distributable primitives under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
Start sha: 8ef03820507c2d9ba6ee1404e8e040f288149cf4
Diff against the start snapshot: One new untracked file, the only file changed by this task: `tests/skills/test_coordinator_startup_contract.py` (read it from disk at that path; its full contents are the diff). The skill files it checks (`src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, `refs/wave-0-load-guide.md`) are unchanged by this task. Evidence (the orchestrator ran these): `uv run pytest tests/skills/test_coordinator_startup_contract.py tests/skills/test_coordinator_guide_load.py -q` printed `1068 passed` after the fix (the new file, the loader tests and tests/skills/test_worker_contract.py together; the new file now has 13 tests); `uv run pytest tests/skills -q` printed `4484 passed, 2 skipped, 2 xfailed` before the fix, with the same skill and contract files since (saved in `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-081956/artifacts/t4-skills-suite.log:4`), and that run includes `tests/skills/test_worker_contract.py`, which is unchanged; `uv run ruff check` printed `All checks passed!`. A repo-wide search found no file under `tests/` other than the new test file that contains the two role-heading needles. Codegraph context: index_state: unresolved; checked_at: 2026-12-03T08:26Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-785; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-785. Call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: none (Q2b ran on the Grep/Read floor).
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/tests/skills/test_coordinator_startup_contract.py b/tests/skills/test_coordinator_startup_contract.py
index 1e7f33a06..7b3e44bd4 100644
--- a/tests/skills/test_coordinator_startup_contract.py
+++ b/tests/skills/test_coordinator_startup_contract.py
@@ -21,6 +21,11 @@ THIS_FILE = Path(__file__).resolve()
 
 DISPATCH_VERBS = ("worker-start", "task-create", "dispatch", "run-create")
 GUIDE_NEEDLES = ("Handoff owner", "Classify the role")
+CONTRACT_LABELS = {
+    "Run rule": r"^(#+ |- \*\*)Run rule\b",
+    "WC-8": r"^- \*\*WC-8\.",
+    "WC-13": r"^- \*\*WC-13\.",
+}
 LATER_WAVE_FIRST_LINE = "Starts only after Wave 0 succeeded."
 WAVE_HEADING = re.compile(r"^## Wave (\d+)\b", re.MULTILINE)
 
@@ -53,8 +58,17 @@ def check_ordering(skill_dir: Path) -> None:
         if verb in before:
             raise AssertionError(f"{verb} appears before the Wave 0 heading")
     fence = re.search(r"```bash\n(.*?)```", sections[0][1], re.DOTALL)
-    if not fence or "load-guide.sh" not in fence.group(1):
-        raise AssertionError("the first bash block of Wave 0 must run load-guide.sh")
+    commands = [
+        line.strip()
+        for line in (fence.group(1) if fence else "").splitlines()
+        if line.strip() and not line.strip().startswith("#")
+    ]
+    if (
+        not commands
+        or not commands[0].startswith("bash ")
+        or "load-guide.sh" not in commands[0]
+    ):
+        raise AssertionError("the first bash command of Wave 0 must run load-guide.sh")
     for number, section in sections[1:]:
         body = section.split("\n", 1)[1].strip().split("\n", 1)[0]
         if body != LATER_WAVE_FIRST_LINE:
@@ -73,15 +87,16 @@ def check_refusal(skill_dir: Path) -> None:
 def check_precedence(skill_dir: Path, contract: Path) -> None:
     ref = (skill_dir / "refs" / "wave-0-load-guide.md").read_text()
     contract_text = contract.read_text()
-    if "~/.claude/WORKER-CONTRACT.md" not in ref or "override" not in ref:
-        raise AssertionError(
-            "the reference must say the worker contract overrides the guide"
-        )
-    for label in ("Run rule", "WC-8", "WC-13"):
+    for needle in ("~/.claude/WORKER-CONTRACT.md", "approved plan", "override"):
+        if needle not in ref:
+            raise AssertionError(f"the reference precedence rule lacks: {needle}")
+    for label, definition in CONTRACT_LABELS.items():
         if label not in ref:
             raise AssertionError(f"the reference does not name {label}")
-        if label not in contract_text:
-            raise AssertionError(f"{label} is not in the worker contract")
+        if not re.search(definition, contract_text, re.MULTILINE):
+            raise AssertionError(
+                f"{label} is not a heading or rule label in the contract"
+            )
 
 
 def check_no_vendored_guide(skill_dir: Path, scanned_tests: list[Path]) -> None:
@@ -179,10 +194,34 @@ def test_a_guide_role_heading_in_the_skill_fails_the_no_vendored_check(tmp_path)
 
 
 def test_a_guide_role_heading_in_a_test_file_fails_the_no_vendored_check(tmp_path):
+    skill = _copy(tmp_path)
     other = tmp_path / "test_other.py"
     other.write_text('GUIDE = "Classify the role"\n')
     with pytest.raises(AssertionError):
-        check_no_vendored_guide(SKILL_DIR, [other])
+        check_no_vendored_guide(skill, [other])
+
+
+def test_a_command_before_the_loader_fails_ordering(tmp_path):
+    skill = _copy(tmp_path)
+    path = skill / "SKILL.md"
+    path.write_text(path.read_text().replace("```bash\n", "```bash\necho hello\n", 1))
+    with pytest.raises(AssertionError):
+        check_ordering(skill)
+
+
+def test_removing_the_approved_plan_rule_fails_the_precedence_check(tmp_path):
+    skill = _copy(tmp_path)
+    ref = skill / "refs" / "wave-0-load-guide.md"
+    ref.write_text(ref.read_text().replace("approved plan", "agreed notes"))
+    with pytest.raises(AssertionError):
+        check_precedence(skill, CONTRACT)
+
+
+def test_a_label_that_is_not_a_contract_rule_label_fails_the_precedence_check(tmp_path):
+    contract = tmp_path / "contract.md"
+    contract.write_text("WC-8 and WC-13 and Run rule are only mentioned here.\n")
+    with pytest.raises(AssertionError):
+        check_precedence(SKILL_DIR, contract)
 
 
 def test_a_long_skill_file_fails_the_no_vendored_check(tmp_path):
Earlier blocking findings of this start (empty on the first review):
F4.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_coordinator_startup_contract.py:55 anchor="the first Bash command in the Wave 0 section names `load-guide.sh`" chk=n,n,n,y family=startup-order-check fix=Check the first Bash command, not whether the first block contains the loader name first=A1 origin=new: A preceding command or a loader-name comment satisfies the check.
F4.2 sev=blocking trigger=B4 ac=scope at=tests/skills/test_coordinator_startup_contract.py:76 anchor="the reference states that the worker contract and the approved plan win, and each of `Run rule`, `WC-8` and `WC-13` named in it is found as a heading or rule label" chk=n,n,n,y family=precedence-check fix=Check approved-plan precedence explicitly and match contract headings or rule labels rather than arbitrary substrings first=A1 origin=new: Required precedence and rule-definition checks are absent.
F4.3 sev=blocking trigger=B4 ac=scope at=tests/skills/test_coordinator_startup_contract.py:181 anchor="each mutation case copies that directory with `shutil.copytree` into `tmp_path`" chk=n,n,n,y family=mutation-arrangement fix=Pass a copied skill directory to the test-file contamination check first=A1 origin=new: This mutation case does not follow the required copy-based arrangement. (Reviewer labelled it a note; the parent derives blocking from constraint=y with a task-instruction anchor.)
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
