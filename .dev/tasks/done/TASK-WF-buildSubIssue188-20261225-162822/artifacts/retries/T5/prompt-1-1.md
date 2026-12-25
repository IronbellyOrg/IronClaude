35b5f3549e5c1f365541d75fb2b94d26e94541a2
Review one task for spec compliance.

Task brief: 
## Task 5: Write `inputs` so that no historical advice or step reaches a run

Depends on: Task 1

Add `inputs(case: dict, root: Path = ROOT) -> dict` to `.dev/eval-workspaces/exp-subtract-first/cases.py` (specification FR-4). For a case with `package` and `task` it finds the package under `<root>/.dev/tasks/done/` or `<root>/.dev/tasks/to-do/` and returns: `task_text` (the `## Task <n>:` section of the package's plan file `<package>.md`), `constraints` (the plan's `## Constraints` section, empty when there is none), `criteria` (from `artifacts/retries/T<task>_brief-3.md`, the line `Acceptance criteria:` and the lines after it, ending before the first line that starts with `steps:` in any letter case), and `attempts`: for attempt 1 and attempt 2 the text of `review-<n>.md`, of `attempt-<n>.diff` or `attempt-<n>.md`, and of `extras-<n>.log` from `artifacts/retries/T<task>/`, each `None` when the file does not exist. The function reads only these named files. It raises an error naming the case when the brief has no `Acceptance criteria:` line or no steps line, or when a line starting with `differs-by:` or `pick:` would fall inside the criteria block; it never returns a block cut by guess. Of the third briefs in this checkout, 79 write `Steps:` and 2 use another spelling (one is `steps:`).

Acceptance criteria:
- A test with a fixture package shows the returned task text, constraints, criteria and the attempt 1 and attempt 2 files.
- A test puts marker words in the brief after `Steps:`, on the `differs-by:` line and on the `pick:` line, and in `advice-3-a.md` and `advice-3-b.md`, and finds none of them anywhere in the returned value.
- A test with a brief that writes `steps:` in lower case still ends the criteria before it.
- A test with a brief that has no steps line, and one with no `Acceptance criteria:` line, each raise an error naming the case.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes, and the failing-first run of these tests is saved as `./artifacts/t5-red.log`.
Global constraints: 
- The rules come from `.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md` (the sub-issue), `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` (the specification: sections 5.5 and 5.9, requirements FR-1 to FR-4) and `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` (the design: sections 3 to 5). Read the cited section before building a task.
- New files go only under `.dev/eval-workspaces/exp-subtract-first/`, plus the one listing file of Task 6. No file under `src/` changes. No installed command, skill, agent or hook changes. No new dependency: Python standard library plus imports from this repository's package.
- No model call anywhere in this plan.
- Reuse, do not rewrite: `seeded`, `sha256_file`, `atomic_write` and `write_json_atomic` from `src/superclaude/cli/review/decide/eval/runner_env.py` (lines 181, 155, 159 and 175), imported as `from superclaude.cli.review.decide.eval.runner_env import ...`.
- Tests run with `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`. Use `uv` for every Python command. Each test named in a task is written first and seen to fail before the code that makes it pass.
- Tests never touch this repository's own objects: every test that needs a repository builds a small throwaway one under pytest's `tmp_path` and passes its path in.
- An "archive" in this plan is one pack file (the version-control tool's own object container), named `<40-character tree id>.pack`. Reason, measured in this checkout: every snapshot tree holds one submodule link, which a tar file cannot carry, so a tar could never restore to the recorded tree id; a tar of one snapshot is also about 1.1 GiB against about 240 MiB for a pack.
- A worker session must not run, or hide inside a script, the pack-writing command against this repository: the session guard refused it when typed (specification section 4). The real `save` run on this repository is done by the coordinator (Task 7). Running `prepare` here is allowed: it only reads ledgers and asks for object types.
- Never invent a case or a snapshot: a missing one is named in the output and left out.
- The folder `.dev/eval-workspaces/exp-subtract-first/private/` is ignored by `.gitignore:171` (`private/`); nothing under it is ever staged.
- Keep the code small: the whole experiment folder has a budget of 1,300 lines across all eight parts (specification NFR-1). This part aims at no more than 300 lines of code and 250 lines of tests.
- No value of the two open owner decisions (the pass rule and the model seats) is written anywhere in this part.
Start sha: 35b5f3549e5c1f365541d75fb2b94d26e94541a2
Diff against the start snapshot: 
diff --git a/.dev/eval-workspaces/exp-subtract-first/cases.py b/.dev/eval-workspaces/exp-subtract-first/cases.py
index a3370b320..483fcbb28 100644
--- a/.dev/eval-workspaces/exp-subtract-first/cases.py
+++ b/.dev/eval-workspaces/exp-subtract-first/cases.py
@@ -162,6 +162,8 @@ def save(case: dict, private: Path, repo: Path = ROOT) -> dict:
 
 def export(archive: Path, tree_id: str, dest: Path) -> Path:
     """Make `dest` a new repository with exactly one commit of the snapshot, checked out (FR-3)."""
+    if dest.exists() and any(dest.iterdir()):
+        raise ValueError(f"export folder {dest} is not empty; nothing was changed there")
     load(archive, dest)
     made = git(dest, "commit-tree", tree_id, "-m", f"snapshot {tree_id}")
     commit = made.stdout.decode().strip()
@@ -170,3 +172,36 @@ def export(archive: Path, tree_id: str, dest: Path) -> Path:
     if made.returncode or git(dest, "rev-parse", "HEAD^{tree}").stdout.decode().strip() != tree_id:
         raise ValueError(f"archive {archive} does not restore to tree {tree_id}: {made.stderr.decode().strip()}")
     return dest
+
+
+def inputs(case: dict, root: Path = ROOT) -> dict:
+    """What a replay of the case may see (FR-4): the task, the plan's constraints, the criteria of the third
+    brief up to its steps, and the files of attempts 1 and 2. It reads only these files: the historical
+    advice, the steps and the `differs-by:` and `pick:` lines of the third brief never reach a run."""
+    name, task = f"{case['package']}/T{case['task']}", case["task"]
+    pkg = next((p for p in (root / ".dev/tasks" / d / case["package"] for d in ("done", "to-do")) if p.is_dir()), None)
+    plan = pkg / f"{case['package']}.md" if pkg else None
+    if not plan or not plan.exists():
+        raise ValueError(f"case {name}: no plan file under .dev/tasks/done or .dev/tasks/to-do in {root}")
+
+    def section(head: str) -> str:
+        found = re.search(rf"^{head}.*?(?=^## |\Z)", plan.read_text(errors="replace"), re.S | re.M)
+        return found.group(0).strip() if found else ""
+
+    def text(*names: str) -> str | None:
+        found = [p for p in (pkg / "artifacts/retries" / f"T{task}" / n for n in names) if p.exists()]
+        return found[0].read_text(errors="replace") if found else None
+
+    brief = pkg / "artifacts/retries" / f"T{task}_brief-3.md"
+    lines = brief.read_text(errors="replace").splitlines() if brief.exists() else []
+    first = next((i for i, x in enumerate(lines) if x.startswith("Acceptance criteria:")), len(lines))
+    last = next((i for i, x in enumerate(lines) if i > first and x.lower().startswith("steps:")), None)
+    block = lines[first:last] if last else []
+    if not block or any(x.lower().startswith(("differs-by:", "pick:")) for x in block):
+        raise ValueError(f"case {name}: {brief} has no 'Acceptance criteria:' block that ends cleanly at a steps line")
+    task_text = section(rf"## Task {re.escape(task)}:")
+    if not task_text:
+        raise ValueError(f"case {name}: {plan} has no section '## Task {task}:'")
+    return {"task_text": task_text, "constraints": section("## Constraints"), "criteria": "\n".join(block).strip(),
+            "attempts": {str(n): {"review": text(f"review-{n}.md"), "extras": text(f"extras-{n}.log"),
+                                  "attempt": text(f"attempt-{n}.diff", f"attempt-{n}.md")} for n in (1, 2)}}
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
index c7ca126d2..0714d5a6d 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
@@ -196,6 +196,8 @@ def test_save_and_export_round_trip(repo, tmp_path):
     assert git(out, "rev-list", "--count", "HEAD") == "1" and git(out, "remote") == ""
     assert os.access(out / "run.sh", os.X_OK) and (out / "ignored.txt").read_text() == "i\n"
     assert (out / "link").is_symlink() and not (out / ".git/objects/info/alternates").exists()
+    with pytest.raises(ValueError, match="not empty"):
+        cases.export(pack, tree_id, out)  # never into a folder that already holds something
 
 
 def test_save_names_a_missing_snapshot(repo, tmp_path):
@@ -279,6 +281,44 @@ def test_save_command_keeps_an_entry_whose_snapshot_left_the_repository(repo, tm
     assert (frozen / "snapshots.json").read_text() == before
 
 
+BRIEF = ("pick: advice-3-b.md MARK-PICK\n## Task 1: do it\n\nAcceptance criteria:\nT1.AC1: it works\n\n"
+         "{steps}\n1. MARK-STEP\n\ndiffers-by: MARK-DIFF\n")
+
+
+def package(repo, brief):
+    pkg = repo / ".dev/tasks/done/PKG"
+    write(pkg / "PKG.md", "# plan\n\n## Constraints\n\n- small\n\n## Task 1: do it\n\nbody\n\n## Task 2: x\n\ny\n")
+    write(pkg / "artifacts/retries/T1_brief-3.md", brief)
+    for name in ("review-1.md", "attempt-1.md", "extras-1.log", "review-2.md", "attempt-2.diff",
+                 "advice-3-a.md", "advice-3-b.md"):
+        write(pkg / "artifacts/retries/T1" / name, f"{name} MARK-ADVICE\n" if "advice" in name else f"{name}\n")
+    return {"package": "PKG", "task": "1"}
+
+
+def test_inputs_hold_the_task_and_no_historical_advice(repo):
+    got = cases.inputs(package(repo, BRIEF.format(steps="Steps:")), repo)
+    assert got["task_text"] == "## Task 1: do it\n\nbody" and got["constraints"] == "## Constraints\n\n- small"
+    assert got["criteria"] == "Acceptance criteria:\nT1.AC1: it works"
+    assert got["attempts"] == {
+        "1": {"review": "review-1.md\n", "attempt": "attempt-1.md\n", "extras": "extras-1.log\n"},
+        "2": {"review": "review-2.md\n", "attempt": "attempt-2.diff\n", "extras": None}}
+    assert "MARK-" not in json.dumps(got)
+
+
+def test_inputs_end_the_criteria_at_a_lower_case_steps_line(repo):
+    assert cases.inputs(package(repo, BRIEF.format(steps="steps:")), repo)["criteria"].endswith("it works")
+
+
+@pytest.mark.parametrize("brief", [
+    BRIEF.format(steps="Then:"),  # no steps line
+    BRIEF.format(steps="Steps:").replace("Acceptance criteria:", "Criteria:"),
+    BRIEF.format(steps="pick: x\nSteps:"),  # a pick line inside the block
+])
+def test_inputs_refuse_a_brief_without_a_clean_criteria_block(repo, brief):
+    with pytest.raises(ValueError, match="PKG/T1"):
+        cases.inputs(package(repo, brief), repo)
+
+
 def test_help_lists_the_commands(capsys):
     with pytest.raises(SystemExit):
         run.main(["--help"])
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/additions.md b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/additions.md
index 3380664b1..7ed7af6c9 100644
--- a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/additions.md
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/additions.md
@@ -13,3 +13,7 @@ Risks: items 1 and 2 are tests only. Items 3 and 5 change what a command writes
 3. Task 2, key `left_out`. The same approval said: "The missing key left_out in the key list: write it as an empty list when nothing is left out and say so in the pull request text." `prepare` always writes `left_out`, as an empty list when nothing is left out.
 4. Task 2, one call for all object types. `census` asks for the type of every snapshot id in one call (`kinds` in `cases.py`) instead of one call per id. The results are the same; the same function serves the archive proof of Task 3.
 5. Task 4, an unknown `--case` id. `save --case <id>` with an id that is not in `cases.json` prints a `not saved:` line for it and exits non-zero, like a missing snapshot.
+6. Task 5, `export` refuses a folder that is not empty. The Task 3 review noted (finding F1.2 in `./artifacts/retries/T3/notes.md`) that `export` would reset an existing repository if given one. It now raises before it touches such a folder; `test_save_and_export_round_trip` checks it.
+7. Task 5, `inputs` also raises, naming the case, when the package has no plan file or the plan has no `## Task <n>:` section, instead of returning an empty task text.
+8. Task 5, a read-only check on the real cases. `./artifacts/t5-real.log` shows `inputs` returning without error for all 22 cases of `frozen/cases.json`.
+9. Task 4, a test from its first review. `test_save_command_keeps_an_entry_whose_snapshot_left_the_repository` checks that a case that cannot be saved again keeps its old entry while its archives are on disk (finding F1.1 in `./artifacts/retries/T4/review-1.md`).
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t5-green.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t5-green.log
new file mode 100644
index 000000000..b17edca8b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t5-green.log
@@ -0,0 +1,2 @@
+.....................                                                    [100%]
+21 passed in 3.35s
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t5-real.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t5-real.log
new file mode 100644
index 000000000..e57030c70
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t5-real.log
@@ -0,0 +1,23 @@
+ok   scored  TASK-WF-issueSummaryR1-20261224-202257/T2: task 2215 chars, criteria 4 lines, files 1:review 2:review 2:extras 2:attempt
+ok   scored  TASK-WF-planInputR2-20261223-041523/T10: task 2212 chars, criteria 7 lines, files 1:review 1:extras 2:review 2:extras 2:attempt
+ok   scored  TASK-WF-designSpec-20261224-005112/T1: task 2610 chars, criteria 10 lines, files 1:review 2:review 2:extras 2:attempt
+ok   scored  TASK-WF-issueSummary-20261224-200100/T2: task 1951 chars, criteria 6 lines, files 1:review 2:review 2:extras 2:attempt
+ok   scored  TASK-WF-issueSummary-20261224-202441/T1: task 4461 chars, criteria 7 lines, files 1:review 2:review 2:extras 2:attempt
+ok   scored  TASK-WF-plan2Source-20261223-014047/T8: task 5220 chars, criteria 10 lines, files 1:review 2:review 2:extras
+ok   scored  TASK-WF-fixC4C5Brief-20261223-070222/T1: task 4076 chars, criteria 7 lines, files 1:review 2:review 2:extras 2:attempt
+ok   scored  TASK-WF-designSpecR1-20261223-034832/T15: task 1323 chars, criteria 6 lines, files 1:review 2:review 2:extras 2:attempt
+ok   scored  TASK-WF-issueSummary-20261224-063005/T1: task 1871 chars, criteria 8 lines, files 1:review 2:review 2:extras 2:attempt
+ok   scored  TASK-WF-designSpecR1-20261223-034832/T14: task 1438 chars, criteria 4 lines, files 1:review 2:review 2:extras 2:attempt
+ok   scored  TASK-WF-designSpecRev1-20261217-230307/T20: task 5034 chars, criteria 6 lines, files 1:review 2:review 2:extras 2:attempt
+ok   scored  TASK-WF-designSpec-20261223-003354/T5: task 2085 chars, criteria 6 lines, files 1:review 2:review 2:extras 2:attempt
+ok   pilot   TASK-WF-planInputR2-20261223-041523/T7: task 1468 chars, criteria 8 lines, files 1:review 2:review 2:extras 2:attempt
+ok   pilot   TASK-WF-designSpec-20261223-003354/T16: task 3366 chars, criteria 8 lines, files 1:review 2:review 2:extras
+ok   reserve TASK-WF-issueSummaryR1-20261224-202257/T4: task 2325 chars, criteria 4 lines, files 1:review 2:review 2:extras 2:attempt
+ok   reserve TASK-WF-issueSummary-20261224-064840/T1: task 1342 chars, criteria 6 lines, files 1:review 2:review 2:extras 2:attempt
+ok   reserve TASK-WF-designSpecRev1-20261217-230307/T10: task 2286 chars, criteria 4 lines, files 1:review 2:review 2:extras 2:attempt
+ok   reserve TASK-WF-designSpecR1-20261223-001711/T7: task 3167 chars, criteria 8 lines, files 1:review 2:review 2:extras 2:attempt
+ok   reserve TASK-WF-plan2Source-20261223-014047/T9: task 4381 chars, criteria 7 lines, files 1:review 2:review 2:extras
+ok   reserve TASK-WF-issueSummary-20261224-202441/T2: task 2125 chars, criteria 7 lines, files 1:review 2:review 2:extras 2:attempt
+ok   reserve TASK-WF-remediationSourc-20261222-215446/T3: task 8955 chars, criteria 10 lines, files 1:review 2:review 2:extras 2:attempt
+ok   reserve TASK-WF-issueSummary-20261224-032925/T1: task 3731 chars, criteria 4 lines, files 1:review 2:review 2:extras 2:attempt
+cases with an error: 0
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t5-red.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t5-red.log
new file mode 100644
index 000000000..254b89ba7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t5-red.log
@@ -0,0 +1,39 @@
+........F......FFFFF.                                                    [100%]
+=================================== FAILURES ===================================
+_______________________ test_save_and_export_round_trip ________________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:199: in test_save_and_export_round_trip
+    with pytest.raises(ValueError, match="not empty"):
+E   Failed: DID NOT RAISE ValueError
+______________ test_inputs_hold_the_task_and_no_historical_advice ______________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:299: in test_inputs_hold_the_task_and_no_historical_advice
+    got = cases.inputs(package(repo, BRIEF.format(steps="Steps:")), repo)
+          ^^^^^^^^^^^^
+E   AttributeError: module 'cases' has no attribute 'inputs'
+___________ test_inputs_end_the_criteria_at_a_lower_case_steps_line ____________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:309: in test_inputs_end_the_criteria_at_a_lower_case_steps_line
+    assert cases.inputs(package(repo, BRIEF.format(steps="steps:")), repo)["criteria"].endswith("it works")
+           ^^^^^^^^^^^^
+E   AttributeError: module 'cases' has no attribute 'inputs'
+______ test_inputs_refuse_a_brief_without_a_clean_criteria_block[brief0] _______
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:319: in test_inputs_refuse_a_brief_without_a_clean_criteria_block
+    cases.inputs(package(repo, brief), repo)
+    ^^^^^^^^^^^^
+E   AttributeError: module 'cases' has no attribute 'inputs'
+______ test_inputs_refuse_a_brief_without_a_clean_criteria_block[brief1] _______
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:319: in test_inputs_refuse_a_brief_without_a_clean_criteria_block
+    cases.inputs(package(repo, brief), repo)
+    ^^^^^^^^^^^^
+E   AttributeError: module 'cases' has no attribute 'inputs'
+______ test_inputs_refuse_a_brief_without_a_clean_criteria_block[brief2] _______
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:319: in test_inputs_refuse_a_brief_without_a_clean_criteria_block
+    cases.inputs(package(repo, brief), repo)
+    ^^^^^^^^^^^^
+E   AttributeError: module 'cases' has no attribute 'inputs'
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_save_and_export_round_trip
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_inputs_hold_the_task_and_no_historical_advice
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_inputs_end_the_criteria_at_a_lower_case_steps_line
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_inputs_refuse_a_brief_without_a_clean_criteria_block[brief0]
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_inputs_refuse_a_brief_without_a_clean_criteria_block[brief1]
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_inputs_refuse_a_brief_without_a_clean_criteria_block[brief2]
+6 failed, 15 passed in 3.49s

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
