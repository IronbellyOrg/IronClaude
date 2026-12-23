339f8bfae1318e9efd77b06e63bd9a8741266089
Review one task for spec compliance.

Task brief: ## Task 16: Write `tests/skills/test_skill_creator_script.py`, part 1: harness and wave 0, name, proof and rerun tests

Depends on: Task 15

Serves: REQ-09, REQ-10, REQ-15, REQ-21, REQ-22, REQ-37, REQ-39, REQ-43 (design step 6, first part).

Create `tests/skills/test_skill_creator_script.py` with the rehearsal harness of section 6 "Rehearsal harness": a temporary test repository built as the release-testing `ScratchRepo` is (`tests/skills/release_testing_fakes.py`), with a local bare `origin` holding the development, staging and release branches, a feature branch, the IronClaude markers, a copy of the real `.github/branch-roles.conf`, a copy of the shared protected-branch list (F1), a copy of the creator folder and a `.gitignore` with `.dev/skill-creator/`; `FakeGh` and `GIT_WRAPPER` first on `PATH` (imported from `tests/skills/release_testing_fakes.py`); a fake `uv` that forwards a call whose command is `vcs.py` (in the call form `run --no-project python <path to vcs.py> ...`) to the real Python, so a refusal of a listed branch comes from the copied shared list (R1:F3); and stand-in writers for the callees' proof files (brainstorm, design, workflow package and ledger, implement start trees, pr-submit run logs, one fixture per terminal event). The harness plays the session: it runs each verb and acts on its printed line as the refs say. Write the tests of the first block of the table in section 6 group G14: `test_open_run_finds_the_same_folder_for_the_same_line`, `test_preflight_refuses_before_any_write[<case>]`, `test_baseline_and_snapshots_are_written_once`, `test_next_wave_from_proof_files[<case>]`, `test_name_check_runs_only_before_the_build[<wave>]`, `test_rerun_checks_per_wave[<wave>]`, `test_staged_user_work_survives_and_is_not_committed`, `test_branch_and_saved_run`, `test_partially_staged_unrelated_path_stops_untouched[<wave>]`, `test_wave2_brainstorm_status[<status>]`, `test_wave4_review_verdict_and_reflect_status[<case>]`, `test_wave5_final_review_and_archive[<case>]`. Branch values come from the copied roles file or the copied shared list, not typed constants, except the case value of `./source.md` line 835 that `test_preflight_refuses_before_any_write[<case>]` also holds; its expected refusal must come from the copied shared list (F1).

Acceptance criteria:
- The harness runs offline under `tmp_path`; no test touches the repository tree, the network or a real GitHub repository, and the fake `gh` log shows no write call.
- Every test named above exists and passes with `uv run pytest tests/skills/test_skill_creator_script.py -q`, and each asserts the outcome its row of section 6 states (for example the exact refusal codes for each preflight case and no file under `.dev/skill-creator/` after a refusal).
- Breaking one rule of the script in a copy (letting `stage-guard` pass a partly staged path, or letting `wave-check` accept a brainstorm `failed` status) makes the matching test fail; the observed failures are recorded in `./artifacts/t16-mutation.log`.
- `scripts/ruff.sh check` and `scripts/ruff.sh format --check` on the file exit 0.

AC ids: T16.AC1, T16.AC2, T16.AC3, T16.AC4
Global constraints: ## Constraints

- `./source.md` is the design spec and is the only source. A "section" or "Appendix" named in a task is a part of `./source.md`. Where the design gives exact text (strings, tables, template files, test names), the file holds that text, except for the base adaptations listed below. The background files `.dev/brainstorms/20261221-issue-1572-skill-creator/merged-requirements.md` (sections R3 and R4) and `.dev/brainstorms/20261221-issue-1572-skill-creator/design-input.md` may be read for the refs of Phase 4; the spec wins where they differ. Neither file is edited or committed.
- Scope is the fifteen new files of section 1 and the nine existing files of section 9. No edit of the developer guide, of `src/superclaude/templates/documents/skill_template.md`, of `src/superclaude/core/CLAUDE.md`, of `UNATTENDED_EXPECT`, or of any worker permission. No plugin copy of the new skill. No `## Unattended mode` section. No flag `--resume`, `--depth`, `--unattended`, `--name`, `--output`, `--brainstorm` or `--implement`.
- Worker eligibility (REQ-41, owner ruling 14): workers may invoke the command. There is no new worker flag, mode, permission or creator-specific ban. Before each action the session applies the existing worker contract (`src/superclaude/core/WORKER-CONTRACT.md`) including the effect of a nested call; before an action the worker may not perform, the saved run files go to the authorized coordinator, which continues the same run without a new intake; if that is impossible the run stops at that step with `E-SKC-STEP-FAILED`. Invocation, nesting and a passing review grant no rights.
- Safe start and continuation (REQ-39, REQ-42, REQ-44, owner ruling 15): a new run needs a dedicated, clean checkout on a feature branch with no unrelated commits; the creator makes no worktree; exclusive use through completion or resume is a condition of invocation, not a detected lock; a resume uses the saved baseline and records, never a fresh clean-start test; uncertain ownership stops before anything is published; no text may claim that isolation detects concurrent edits.
- Starters are not ceilings (REQ-45, owner rulings 16 and 17): the six templates are substantive starting points. Only mandatory repository checks and owner instructions bind a generated skill. Every accepted addition that no starter covers carries one stable requirement reference, its originating need, rationale, component or output, expected behaviour and functional test through the handoffs, Workflow tasks and acceptance criteria, Workflow's Reflect comparison, Implement's evidence and the final functional verification. A reasoned "Added: none" is valid; no addition is invented; no new routine pause.
- Base adaptation 1, branch roles: branch names are not typed in installed text. `tests/identity/test_no_typed_names.py` fails on a branch name in backticks, after `origin/` or `refs/heads/`, or after `--base`, anywhere under `src/superclaude/{commands,skills,agents,core,hooks,templates}`. The development, staging and release branches are read from `.github/branch-roles.conf` (`git config -f .github/branch-roles.conf --get roles.<role>`; model: function `read_role` in `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`). Wherever `./source.md` types a branch name in text that lands under those roots (the spec lines that name the three protected names, `origin/<name>` and `--base <name>`), write a role phrase or a placeholder instead: "a branch named by a role of the roles file or by the shared protected-branch list" for the protected-branch refusal (F1: that list is the `protected` object of the `preflight` verb of the git protocol helper `vcs.py`, which reads `PROTECTED_BRANCHES` of `vcs_rules.py`; `scripts/creator.sh` runs it with `uv run --no-project`, installed copy `~/.claude/skills/sc-git-protocol/scripts/vcs.py` first, project copy `.claude/skills/sc-git-protocol/scripts/vcs.py` second, as Task 7 does for `remediate.py`, and names no `src/superclaude/` path; the roles file gains no key, because `tests/identity/test_roles_file.py` requires exactly development, staging and release; a list that cannot be read is a stop `E-SKC-NOT-IRONCLAUDE`; refusing the staging branch and refusing the `origin-head-target` branch of that result are deliberate), `origin/<development-branch>` for the base, and `--base <development-branch>` in the pr-submit call, where the value is read from `roles.development`. `scripts/creator.sh` reads the roles itself, so `pr-lookup` and `gate` take no base argument. A roles file that is missing or lacks one of the three roles is a stop `E-SKC-NOT-IRONCLAUDE`. The spec positions that type a protected-branch or base name in text that lands under the installed roots are `./source.md` lines 157, 197, 217, 218, 227, 281, 293, 485, 491, 536, 567, 580, 757 and 1098; each is rewritten as above (the spec's own test text at lines 828, 835, 858 and 861 describes fixtures in a temporary repository and may keep literal names there, but the fixture repository still reads the roles from its copy of the roles file). Where a test of group G5 or G13 pins a spec string that this adaptation changes (the protected-branch phrase, the base value in the pr-submit call, the roles-file clause of the first error row), the test pins the adapted text, never the spec's literal branch names. Test files under `tests/` may name branches of their own temporary repository, and the rehearsal repository carries a copy of the roles file and, beside it, a copy of the shared protected-branch list (F1), so a refusal of a listed branch still comes from that list.
- Base adaptation 2, current tooling: the design predates 165 commits. Linting and formatting go through `scripts/ruff.sh` (`scripts/ruff.sh check src/ tests/`, `scripts/ruff.sh format --check src/ tests/`), not `uv run ruff`. `make lint` runs `lint-architecture` then `scripts/ruff.sh check .`. `make ci-check` (the CI test selection of issue 1420) joins the gate list. Anchors the design gives as line numbers (the routing table, section 3.13 of the guide, the user guide, the catalogue, the G02 step file, `_POST_REFRESH_ADDITIONS`, the write-verb classification, the Makefile) have moved: locate each by its content. The grounded drift table is in `./artifacts/codegraph-grounding.md`.
- Shipped text carries no pointers into other files by line: the design cites many `file:line` positions (for example of the pr-submit skill, the worker contract and the test files) as evidence for the design only. Do not copy a line number, a change code or a requirement id into `SKILL.md`, a ref, the command, a template or the script; name the file and the rule in words (the text rules table of section 7, row "No change code, requirement id, run-folder path or line-number pointer into another skill in a shipped file", and the repository's own cross-file pointer test).
- Mirror order: run `make sync-dev` before any check that compares the `src/superclaude` folders with their mirror copies (`make verify-sync`, the parity tests), because those copies are generated and not committed.
- Local only: no test, rehearsal or task makes a live branch, a push to GitHub, a pull request or an account change. Rehearsals use a local bare `origin`, a fake `gh` that records attempted writes, a fake `uv` and stand-in proof files. The first real creation run is not part of this plan.
- Repository rules for new text: only the five classified write-verb lines of section 9 (R10) may match `WRITE_VERB_RE` (the git and gh write verbs, for example `git add`, `git commit`, `git push`, `gh pr`, as defined in `tests/skills/test_worker_contract.py`), so where an exact design sentence in `SKILL.md`, a ref other than the four git lines of `refs/submit.md`, the command or a template names such a command (for example the commit command in a Will Do item), reword it to name the action (stage, commit, push, look up the pull request) without the command text; every `gh` line names its repository; the one pause line `DECISION NEEDED:` is on exactly one line of `refs/capture.md`, and the command, `SKILL.md`, `refs/handoff.md`, `refs/submit.md` and the script hold none (the only other holders are the sentence of `templates/scaffold/ref.md` and the comment of `templates/run/intake.md`, carried byte for byte from Appendix A.3 and A.5); no double-brace placeholder outside `templates/`; no `src/superclaude/` path that tells an agent to read another primitive; every installed skill path under the home `.claude` folder has its project-folder twin named on the same line (the dual-surface rule that `_home_only_skill_lines` checks). The mirror copies that `make sync-dev` writes are not part of the change.
Start sha: 339f8bfae1318e9efd77b06e63bd9a8741266089
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t16-mutation.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t16-mutation.log
new file mode 100644
index 000000000..c84a60bbf
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t16-mutation.log
@@ -0,0 +1,46 @@
+# Task 16 mutation evidence (generated by /tmp/skc-mutation/run.sh)
+# The harness copies the script named by SKC_CREATOR_SCRIPT over scripts/creator.sh of its temporary repository.
+
+################ 0. control: the unchanged script
+$ uv run pytest tests/skills/test_skill_creator_script.py -q -p no:cacheprovider -k 'partially_staged or wave2_brainstorm_status'
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, anyio-4.16.0
+collected 88 items / 76 deselected / 12 selected
+tests/skills/test_skill_creator_script.py ............                   [100%]
+=============================== warnings summary ===============================
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+================= 12 passed, 76 deselected, 1 warning in 8.64s =================
+
+################ 1. stage-guard passes a partly staged path
+$ diff <original> <copy>
+342c342
+<     both=$(comm -12 <(printf '%s\n' "$a") <(printf '%s\n' "$b") | sed '/^$/d')
+---
+>     both=""
+$ SKC_CREATOR_SCRIPT=/tmp/skc-mutation/creator-stage-guard-passes-partial.sh uv run pytest tests/skills/test_skill_creator_script.py -q -p no:cacheprovider -k partially_staged
+FAILED tests/skills/test_skill_creator_script.py::test_partially_staged_unrelated_path_stops_untouched[0]
+FAILED tests/skills/test_skill_creator_script.py::test_partially_staged_unrelated_path_stops_untouched[4]
+FAILED tests/skills/test_skill_creator_script.py::test_partially_staged_unrelated_path_stops_untouched[5]
+FAILED tests/skills/test_skill_creator_script.py::test_partially_staged_unrelated_path_stops_untouched[5-own-package]
+FAILED tests/skills/test_skill_creator_script.py::test_partially_staged_unrelated_path_stops_untouched[6]
+FAILED tests/skills/test_skill_creator_script.py::test_partially_staged_unrelated_path_stops_untouched[6-approved-file]
+================= 6 failed, 82 deselected, 1 warning in 9.13s ==================
+
+################ 2. wave-check accepts a brainstorm contract with status: failed
+$ diff <original> <copy>
+815c815
+<         success | partial)
+---
+>         success | partial | failed)
+$ SKC_CREATOR_SCRIPT=/tmp/skc-mutation/creator-wave2-accepts-failed.sh uv run pytest tests/skills/test_skill_creator_script.py -q -p no:cacheprovider -k 'wave2_brainstorm_status or next_wave_from_proof_files'
+___________ test_next_wave_from_proof_files[wave2-brainstorm-failed] ___________
+_____________________ test_wave2_brainstorm_status[failed] _____________________
+FAILED tests/skills/test_skill_creator_script.py::test_next_wave_from_proof_files[wave2-brainstorm-failed]
+FAILED tests/skills/test_skill_creator_script.py::test_wave2_brainstorm_status[failed]
+=========== 2 failed, 24 passed, 62 deselected, 1 warning in 20.15s ============
+
+################ 3. the checkout script is unchanged by this run
+$ sha256sum <checkout creator.sh>   (before the run, then after it)
+before: 34a4a985b6054694b38a96eb20f9815a169775803882b9a5935746da4aceafe1  /home/coder/workspaces/worktrees/IronClaude/issue-1572/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
+after:  34a4a985b6054694b38a96eb20f9815a169775803882b9a5935746da4aceafe1  /home/coder/workspaces/worktrees/IronClaude/issue-1572/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
diff --git a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
index a81d2c2fc..f00dc9f23 100755
--- a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
+++ b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
@@ -1646,6 +1646,12 @@ v_snapshot() {
             ;;
         attempt-start)
             [ "$NATT" -ge 1 ] || usage_err "attempt-start needs before-build.txt first"
+            # An attempt that has a start record, no end record and no ledger line written
+            # since has not run: a second call is the same point, so it is kept as written.
+            if [ ! -f "$(rec_end "$NATT")" ] && [ "$(rec_ledger_lines "$(rec_start "$NATT")")" = "$ll" ]; then
+                printf 'snapshot: kept %s\n' "$(rec_start "$NATT")"
+                return 0
+            fi
             n=$((NATT + 1))
             file=build-$n-start.txt
             [ -f "$(rec_end "$NATT")" ] || evid=$NATT
diff --git a/tests/skills/test_skill_creator_script.py b/tests/skills/test_skill_creator_script.py
new file mode 100644
index 000000000..81bbad49a
--- /dev/null
+++ b/tests/skills/test_skill_creator_script.py
@@ -0,0 +1,1954 @@
+"""Rehearsals of ``scripts/creator.sh`` (group G14 of the creator's design, part 1).
+
+The harness builds a temporary test repository under ``tmp_path`` the way the
+release-testing ``ScratchRepo`` does (``tests/skills/release_testing_fakes.py``): a local
+bare ``origin`` that holds the development, staging and release branches, a work clone on
+a feature branch, the IronClaude markers, a copy of the real ``.github/branch-roles.conf``,
+a copy of the shared protected-branch helper (``vcs.py`` and its siblings, under the
+repository's project ``.claude/skills/sc-git-protocol/scripts/``), a copy of the creator
+folder and a ``.gitignore`` that holds ``.dev/skill-creator/``. ``HOME`` is an empty
+temporary folder, so every copy the script looks for is the one in the temporary
+repository. First on ``PATH``: the fake ``gh`` and the git wrapper of the release-testing
+harness, and a fake ``uv`` that forwards the call form ``run --no-project python
+<path>/vcs.py ...`` to the real Python (so a refusal of a listed branch comes from the
+copied shared list) and answers the plan gate and ``archive_workspace.py --print-state``
+from a case table.
+
+Stand-ins write exactly the proof files each callee's own files document: brainstorm's
+contract and ``merged-requirements.md``, design's contract and spec, workflow's contract
+and package, implement's ledger (with real whole-tree start snapshots taken through a
+private temporary index, as implement's first step does), and pr-submit's run logs. The
+harness plays the session: it runs each verb and acts on the printed line as the refs say.
+
+Nothing here touches the repository tree, the network or a real GitHub repository. The
+fake ``gh`` records every call, and every test fixture checks that it shows no write call
+other than the ``pr create`` of the pr-submit stand-in.
+
+To rehearse a changed copy of the script (mutation evidence), set
+``SKC_CREATOR_SCRIPT`` to its path; the harness copies it over ``scripts/creator.sh`` of
+the temporary repository. The checkout is never edited.
+"""
+
+from __future__ import annotations
+
+import hashlib
+import json
+import os
+import shlex
+import shutil
+import subprocess
+import sys
+import tempfile
+from collections.abc import Callable, Iterator
+from pathlib import Path
+from typing import NamedTuple
+
+import pytest
+
+from tests.skills.release_testing_fakes import (
+    BASH,
+    FAKE_ORIGIN_URL,
+    GIT,
+    GIT_WRAPPER,
+    REPO_SLUG,
+    FakeGh,
+    Result,
+)
+
+pytestmark = pytest.mark.skipif(
+    GIT is None or BASH is None, reason="git and bash are needed to run the script"
+)
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+SKILLS_SRC = REPO_ROOT / "src" / "superclaude" / "skills"
+CREATOR_DIR = SKILLS_SRC / "sc-skill-creator-protocol"
+# Mutation evidence: a changed copy of the script, kept outside the checkout.
+SCRIPT_UNDER_TEST = os.environ.get("SKC_CREATOR_SCRIPT")
+
+NAME = "sample"
+DESC = "make a sample skill"
+PKG_ID = "TASK-WF-sample-20261201-000000"
+OTHER_PKG = "TASK-WF-other-20261101-000000"
+PR_NUMBER = 7
+FEATURE = "feature/sample"
+DIGEST = "d" * 64
+START_FILES = {
+    "notes.md": "notes of the person\n",
+    "notes2.md": "more notes\n",
+    "src/foo.py": "print(1)\n",
+    "src/bar.py": "print(2)\n",
+}
+# The files each stand-in task writes; the first task edits a file the repository holds
+# (a registration file), the others create the new command and the new skill folder.
+BUILD_TASKS = {
+    "1": ["src/superclaude/commands/sample.md", "src/foo.py"],
+    "2": [
+        "src/superclaude/skills/sc-sample-protocol/SKILL.md",
+        "src/superclaude/skills/sc-sample-protocol/refs/work.md",
+    ],
+}
+PRODUCT_FILES = [f for files in BUILD_TASKS.values() for f in files]
+
+# ---------------------------------------------------------------------------
+# The fake uv
+# ---------------------------------------------------------------------------
+
+FAKE_UV_PY = r"""
+import json
+import os
+import sys
+
+argv = sys.argv[1:]
+with open(os.environ["FAKE_UV_LOG"], "a", encoding="utf-8") as fh:
+    fh.write("".join(a + "\x1f" for a in argv) + "\n")
+with open(os.environ["FAKE_UV_STATE"], encoding="utf-8") as fh:
+    state = json.load(fh)
+
+
+def answer(reply):
+    sys.stdout.write(reply["stdout"])
+    sys.exit(reply["code"])
+
+
+# the call form of the shared git helper: the real Python runs the copied helper
+if argv[:3] == ["run", "--no-project", "python"] and len(argv) > 3:
+    name = os.path.basename(argv[3])
+    if name == "vcs.py":
+        os.execv(sys.executable, [sys.executable, *argv[3:]])
+    if name == "archive_workspace.py" and "--print-state" in argv:
+        answer(state["print_state"])
+# the plan gate script of the workflow skill
+if argv[:2] == ["run", "--no-project"] and len(argv) > 3:
+    if os.path.basename(argv[2]) == "remediate.py" and argv[3] == "gate":
+        answer(state["gate"])
+sys.stderr.write("fake uv: unexpected arguments: " + " ".join(argv) + "\n")
+sys.exit(97)
+"""
+
+GATE_OK = {
+    "code": 0,
+    "stdout": json.dumps(
+        {"status": "ok", "base": "x", "packages": [], "refusals": [], "unreviewed": []}
+    )
+    + "\n",
+}
+GATE_REFUSED = {
+    "code": 1,
+    "stdout": json.dumps(
+        {
+            "status": "refused",
+            "base": "x",
+            "packages": [],
+            "refusals": [{"package": "P1", "code": "E-PLAN-GATE", "message": "m"}],
+            "unreviewed": [],
+        }
+    )
+    + "\n",
+}
+
+# ---------------------------------------------------------------------------
+# Stand-in texts
+# ---------------------------------------------------------------------------
+
+INTAKE_TEXT = """Status: complete
+
+# Intake for a new IronClaude skill
+
+## Proposed name and shape
+
+- Name: sample
+
+## Complexity
+
+Sum: 6
+Rating: Medium
+Brainstorm depth: standard
+Workflow depth: standard
+"""
+
+SPEC_TOPICS = [
+    "In plain words",
+    "Name",
+    "Command",
+    "Files of the new skill",
+    "Waves",
+    "Nesting",
+    "Error handling",
+    "Will Do",
+    "Tests",
+    "Registration",
+    "Verify",
+    "Evaluation",
+    "Template use",
+    "Open items",
+    "Shape",
+]
+
+
+def spec_text() -> str:
+    """A spec that holds the fifteen topics, ten registration lines, the four starters in
+    ``Template use`` with an added row, and the line ``Shape: pair``."""
+    out = ["# Design spec: sample", ""]
+    for topic in SPEC_TOPICS:
+        out += [f"## {topic}", ""]
+        if topic == "Registration":
+            out += [f"- registration file {i} needed for the sample" for i in range(10)]
+        elif topic == "Template use":
+            out += [
+                "| Starter | Decision | Reason |",
+                "|---|---|---|",
+                "| command.md | Kept | the command shape fits |",
+                "| skill-body.md | Changed | the waves differ |",
+                "| ref.md | Kept | one ref per wave |",
+                "| test_skill.py | Dropped | a script test replaces it |",
+                "| new script | Added | ADD-01, a need no starter covers |",
+            ]
+        elif topic == "Shape":
+            out += ["Shape: pair"]
+        else:
+            out += [f"The {topic} of the sample."]
+        out += [""]
+    return "\n".join(out)
+
+
+def package_plan(pkg: str) -> str:
+    targets = "\n".join(f"- `{p}`" for p in PRODUCT_FILES)
+    return f"# Plan {pkg}\n\nThe build changes these files:\n\n{targets}\n"
+
+
+def complete_line(task: str, files: list[str]) -> str:
+    return (
+        f"T{task}: complete verdict=compliant ac=T{task}.AC1 evidence={files[0]}:1 "
+        f"extras=lint:skip,typecheck:skip,test:pass files={','.join(files)}"
+    )
+
+
+# ---------------------------------------------------------------------------
+# Plain helpers
+# ---------------------------------------------------------------------------
+
+
+def _env_base(home: Path) -> dict[str, str]:
+    return {
+        "HOME": str(home),
+        "LC_ALL": "C",
+        "PYTHONDONTWRITEBYTECODE": "1",  # the copied helper must leave no cache file
+        "GIT_CONFIG_GLOBAL": "/dev/null",
+        "GIT_CONFIG_NOSYSTEM": "1",
+        "GIT_AUTHOR_NAME": "Creator Test",
+        "GIT_AUTHOR_EMAIL": "creator-test@example.com",
+        "GIT_COMMITTER_NAME": "Creator Test",
+        "GIT_COMMITTER_EMAIL": "creator-test@example.com",
+        "GIT_TERMINAL_PROMPT": "0",
+    }
+
+
+def _system_path() -> list[str]:
+    dirs = ["/usr/bin", "/bin"]
+    for tool in ("git", "bash"):
+        found = shutil.which(tool)
+        if found and str(Path(found).parent) not in dirs:
+            dirs.append(str(Path(found).parent))
+    return dirs
+
+
+def real_git(
+    cwd: Path, *args: str, check: bool = True, home: Path | None = None
+) -> str:
+    """The real git (no wrapper) for building and reading."""
+    env = {**_env_base(home or cwd), "PATH": os.pathsep.join(_system_path())}
+    res = subprocess.run(
+        [str(GIT), *args],
+        cwd=cwd,
+        env=env,
+        text=True,
+        capture_output=True,
+        stdin=subprocess.DEVNULL,
+        timeout=60,
+    )
+    if check and res.returncode != 0:
+        raise AssertionError(f"git {args} failed: {res.stderr}")
+    return res.stdout.rstrip("\n")
+
+
+def role_of(work: Path, role: str) -> str:
+    """The branch name a role of the copied roles file holds."""
+    return real_git(
+        work, "config", "-f", ".github/branch-roles.conf", "--get", f"roles.{role}"
+    )
+
+
+def put(path: Path, text: str) -> None:
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(text, encoding="utf-8")
+
+
+def tree_digest(root: Path) -> str:
+    """One digest of every file under ``root`` (names and bytes), for 'nothing changed'."""
+    h = hashlib.sha256()
+    for p in sorted(root.rglob("*")) if root.exists() else []:
+        if p.is_file() or p.is_symlink():
+            h.update(str(p.relative_to(root)).encode())
+            h.update(p.read_bytes() if p.is_file() else b"link")
+    return h.hexdigest()
+
+
+# ---------------------------------------------------------------------------
+# The template repository (built once per process, copied for every test)
+# ---------------------------------------------------------------------------
+
+
+def build_template(root: Path) -> None:
+    """A bare ``origin`` and a work clone on the feature branch, nothing of a run yet."""
+    work, origin = root / "work", root / "origin.git"
+    home = root / "home-build"
+    home.mkdir(parents=True)
+    dev = role_of(REPO_ROOT, "development")
+    stg = role_of(REPO_ROOT, "staging")
+    rel = role_of(REPO_ROOT, "release")
+
+    def g(cwd: Path, *args: str) -> str:
+        return real_git(cwd, *args, home=home)
+
+    g(root, "init", "-q", "--bare", "-b", dev, str(origin))
+    g(root, "init", "-q", "-b", dev, str(work))
+    shutil.copytree(
+        CREATOR_DIR,
+        work / "src/superclaude/skills/sc-skill-creator-protocol",
+        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
+    )
+    if SCRIPT_UNDER_TEST:
+        shutil.copyfile(
+            SCRIPT_UNDER_TEST,
+            work
+            / "src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh",
+        )
+    (work / "src/superclaude/commands").mkdir(parents=True)
+    put(work / "src/superclaude/commands/.gitkeep", "")
+    (work / "src/superclaude/cli").mkdir(parents=True)
+    shutil.copyfile(
+        REPO_ROOT / "src/superclaude/cli/install_retired_data.py",
+        work / "src/superclaude/cli/install_retired_data.py",
+    )
+    put(
+        work / ".github/branch-roles.conf",
+        (REPO_ROOT / ".github/branch-roles.conf").read_text(),
+    )
+    helper = work / ".claude/skills/sc-git-protocol/scripts"
+    helper.mkdir(parents=True)
+    for py in (SKILLS_SRC / "sc-git-protocol/scripts").glob("*.py"):
+        shutil.copyfile(py, helper / py.name)
+    stand_in = "# stand-in: the fake uv answers this call\n"
+    put(
+        work / ".claude/skills/sc-implement-protocol/scripts/archive_workspace.py",
+        stand_in,
+    )
+    put(work / ".claude/skills/sc-workflow-protocol/scripts/remediate.py", stand_in)
+    put(work / "Makefile", "lint-architecture:\n\t@true\n")
+    put(work / ".gitignore", ".dev/skill-creator/\n")
+    for name, text in START_FILES.items():
+        put(work / name, text)
+    other = work / ".dev/tasks/to-do" / OTHER_PKG
+    put(other / "notes.md", "".join(f"line {i}\n" for i in range(1, 21)))
+    g(work, "add", "-A")
+    g(work, "commit", "-q", "-m", "seed")
+    g(work, "remote", "add", "origin", str(origin))
+    g(work, "branch", stg)
+    g(work, "branch", rel)
+    g(work, "push", "-q", "origin", dev, stg, rel)
+    g(work, "fetch", "-q", "origin")
+    g(work, "remote", "set-head", "origin", dev)
+    g(work, "checkout", "-q", "-b", FEATURE)
+    shutil.rmtree(home)
+
+
+class Next(NamedTuple):
+    wave: int
+    folder: str
+
+
+class Rehearsal:
+    """One temporary test repository and the session that drives the script in it."""
+
+    script_rel = "src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh"
+
+    def __init__(self, root: Path, source: Path) -> None:
+        self.root = root
+        self.work = root / "work"
+        self.origin = root / "origin.git"
+        self.home = root / "home"
+        self.bin = root / "bin"
+        self.tmp = root / "tmp"
+        self.git_log = root / "git-calls.log"
+        self.uv_log = root / "uv-calls.log"
+        self.uv_state = root / "uv-state.json"
+        shutil.copytree(source / "work", self.work, symlinks=True)
+        shutil.copytree(source / "origin.git", self.origin, symlinks=True)
+        for d in (self.home, self.tmp, self.bin):
+            d.mkdir(parents=True, exist_ok=True)
+        real_git(
+            self.work, "remote", "set-url", "origin", str(self.origin), home=self.home
+        )
+        for log in (self.git_log, self.uv_log):
+            log.write_text("", encoding="utf-8")
+        self.gh = FakeGh(self.bin, root)
+        wrapper = self.bin / "git"
+        wrapper.write_text(GIT_WRAPPER, encoding="utf-8")
+        wrapper.chmod(0o755)
+        uv = self.bin / "uv"
+        uv.write_text(f"#!{sys.executable}\n{FAKE_UV_PY}", encoding="utf-8")
+        uv.chmod(0o755)
+        self.set_uv(gate=GATE_OK, print_state={"code": 0, "stdout": ""})
+        self.dev = role_of(self.work, "development")
+        self.stg = role_of(self.work, "staging")
+        self.rel = role_of(self.work, "release")
+        # run from a copy beside the repository: a test may remove the creator folder
+        self.script = root / "creator.sh"
+        shutil.copyfile(self.work / self.script_rel, self.script)
+        self.verbs: list[str] = []
+        self.results: list[tuple[str, Result]] = []
+        self.standin_gh: list[list[str]] = []
+        self.run = ""
+        self.pkg = PKG_ID
+        self.name = NAME
+        self.last_next = Next(0, "-")
+        created = False
+        meta_file = source / "meta.json"
+        if meta_file.exists():
+            meta = json.loads(meta_file.read_text(encoding="utf-8"))
+            self.run = meta["run"]
+            created = meta["pr_created"]
+            self.uv_state.write_text(json.dumps(meta["uv"]), encoding="utf-8")
+        # no pull request exists until the pr-submit stand-in has created one
+        self.gh.on(r"^pr list ", stdout="")
+        self.gh.on(
+            r"^pr create ", stdout=f"https://github.com/{REPO_SLUG}/pull/{PR_NUMBER}\n"
+        )
+        self.gh.on(
+            r"^pr list ",
+            stdout=self.pr_row(),
+            after=None if created else r"^pr create ",
+        )
+
+    # -- plumbing ---------------------------------------------------------
+
+    def pr_row(self, state: str = "OPEN") -> str:
+        url = f"https://github.com/{REPO_SLUG}/pull/{PR_NUMBER}"
+        return f"{PR_NUMBER}\t{state}\t{url}\t{FEATURE}\t{self.dev}\tfalse\n"
+
+    def set_uv(self, **replies: dict) -> None:
+        state = (
+            json.loads(self.uv_state.read_text("utf-8"))
+            if self.uv_state.exists()
+            else {}
+        )
+        state.update(replies)
+        self.uv_state.write_text(json.dumps(state), encoding="utf-8")
+
+    def env(self, **extra: str) -> dict[str, str]:
+        env = {
+            **_env_base(self.home),
+            "PATH": os.pathsep.join([str(self.bin), *_system_path()]),
+            "TMPDIR": str(self.tmp),
+            "REAL_GIT": str(GIT),
+            "FAKE_GIT_LOG": str(self.git_log),
+            "FAKE_ORIGIN_URL": FAKE_ORIGIN_URL,
+            "FAKE_UV_LOG": str(self.uv_log),
+            "FAKE_UV_STATE": str(self.uv_state),
+            **self.gh.env(),
+        }
+        env.update(extra)
+        return env
+
+    def git(self, *args: str, check: bool = True) -> str:
+        return real_git(self.work, *args, check=check, home=self.home)
+
+    def wgit(
+        self, *args: str, check: bool = True, env: dict[str, str] | None = None
+    ) -> Result:
+        """A git call through the wrapper (logged), as the session's plain git lines are."""
+        res = subprocess.run(
+            [str(self.bin / "git"), *args],
+            cwd=self.work,
+            env={**self.env(), **(env or {})},
+            text=True,
+            capture_output=True,
+            stdin=subprocess.DEVNULL,
+            timeout=120,
+        )
+        if check and res.returncode != 0:
+            raise AssertionError(f"git {args} failed: {res.stderr}")
+        return Result(res.stdout, res.stderr, res.returncode)
+
+    def git_calls(self) -> list[list[str]]:
+        text = self.git_log.read_text(encoding="utf-8")
+        return [
+            [a for a in ln.split("\x1f") if a != ""] for ln in text.splitlines() if ln
+        ]
+
+    def uv_calls(self) -> list[list[str]]:
+        text = self.uv_log.read_text(encoding="utf-8")
+        return [
+            [a for a in ln.split("\x1f") if a != ""] for ln in text.splitlines() if ln
+        ]
+
+    def git_write_calls(self, start: int = 0) -> list[list[str]]:
+        """Calls (after the first ``start`` ones) whose subcommand changes a repository."""
+        writes = {
+            "add",
+            "commit",
+            "push",
+            "reset",
+            "stash",
+            "checkout",
+            "restore",
+            "rm",
+            "mv",
+            "clean",
+        }
+        return [c for c in self.git_calls()[start:] if c and c[0] in writes]
+
+    def gh_writes(self) -> list[list[str]]:
+        """Fake-gh calls that are neither a read (a pull request list) nor a stand-in call."""
+        return [
+            c
+            for c in self.gh.calls()
+            if c[:2] != ["pr", "list"] and c not in self.standin_gh
+        ]
+
+    def cr(
+        self,
+        *args: str,
+        stdin: str | None = None,
+        cwd: Path | None = None,
+        env: dict[str, str] | None = None,
+    ) -> Result:
+        """Run one verb of the script (its shebang is not under test; bash runs it)."""
+        assert str(cwd or self.work).startswith(str(self.root)), (
+            "outside the temporary tree"
+        )
+        label = args[0] if args else "none"
+        if "--at" in args:
+            label += " --at " + args[args.index("--at") + 1]
+        self.verbs.append(label)
+        res = subprocess.run(
+            [str(BASH), str(self.script), *args],
+            cwd=cwd or self.work,
+            env={**self.env(), **(env or {})},
+            input=stdin,
+            stdin=None if stdin is not None else subprocess.DEVNULL,
+            text=True,
+            capture_output=True,
+            timeout=180,
+        )
+        result = Result(res.stdout, res.stderr, res.returncode)
+        self.results.append((label, result))
+        return result
+
+    def say(self, verb: str, *args: str, **kw: str) -> Result:
+        return self.cr(verb, "--run", self.run, *args, **kw)
+
+    def last(self, label: str) -> Result:
+        """The newest result of the verb ``label`` (as the verb list names it)."""
+        return next(r for lab, r in reversed(self.results) if lab == label)
+
+    def partial(self, rel: str) -> str:
+        """Stage part of a tracked or new file: the index holds one version, the working
+        tree a later one, so the path is in both diff name lists. Returns the staged text."""
+        staged = self.read(rel) + "staged line\n"
+        self.put(rel, staged)
+        self.git("add", "--", rel)
+        self.put(rel, staged + "later line\n")
+        return staged
+
+    def path(self, rel: str) -> Path:
+        return self.work / rel
+
+    def read(self, rel: str) -> str:
+        return (self.work / rel).read_text(encoding="utf-8")
+
+    def put(self, rel: str, text: str) -> None:
+        put(self.work / rel, text)
+
+    def status(self) -> str:
+        return self.git("status", "--porcelain", "--untracked-files=all")
+
+    def run_files(self) -> list[str]:
+        base = self.work / ".dev" / "skill-creator"
+        return (
+            sorted(str(p.relative_to(base)) for p in base.rglob("*"))
+            if base.exists()
+            else []
+        )
+
+    # -- wave 0 -----------------------------------------------------------
+
+    def wave0(
+        self,
+        desc: str = DESC,
+        *,
+        capture: str = "no",
+        froms: tuple[str, ...] = (),
+    ) -> Next | Result:
+        """The verbs of wave 0: returns what ``next`` printed, or the refusing result."""
+        from_args = [a for f in froms for a in ("--from", f)]
+        res = self.cr("preflight", *from_args)
+        if res.code:
+            return res
+        res = self.cr("open-run", "--capture", capture, *from_args, stdin=desc + "\n")
+        if res.code:
+            return res
+        parts = res.line.split()
+        assert parts[0] == "open-run:" and parts[2] in ("first", "rerun"), res.stdout
+        self.run = parts[1]
+        res = self.say("baseline")
+        if res.code:
+            return res
+        res = self.say("stage-guard", "--at", "start")
+        if res.code:
+            return res
+        self.last_next = self.next()
+        return self.last_next
+
+    def next(self) -> Next:
+        res = self.say("next")
+        assert res.code == 0, res.stderr
+        _, wave, folder = res.line.split()
+        return Next(int(wave), folder)
+
+    # -- stand-ins --------------------------------------------------------
+
+    def write_intake(self) -> None:
+        self.put(f"{self.run}/intake.md", INTAKE_TEXT)
+
+    def brainstorm(
+        self,
+        folder: str,
+        status: str = "success",
+        *,
+        merged: bool = True,
+        contract: bool = True,
+        reason: str = "",
+    ) -> None:
+        d = self.path(folder)
+        d.mkdir(parents=True, exist_ok=True)
+        if contract:
+            text = f"status: {status}\n"
+            text += f"reason: {reason}\n" if reason else ""
+            put(d / "return-contract.yaml", text)
+        if merged:
+            put(d / "merged-requirements.md", "# Merged requirements\n\nThe need.\n")
+
+    def design(
+        self, folder: str, worker_status: str = "succeeded", *, spec: str | None = None
+    ) -> None:
+        d = self.path(folder)
+        d.mkdir(parents=True, exist_ok=True)
+        put(d / "return-contract.yaml", f"worker_status: {worker_status}\n")
+        put(d / f"{NAME}-spec.md", spec if spec is not None else spec_text())
+
+    def workflow(
+        self,
+        folder: str,
+        *,
+        worker_status: str = "succeeded",
+        reason: str = "",
+        status: str = "success",
+        reflect: str = "success",
+        verdict: str | None = None,
+        slug: str | None = None,
+        package: bool = True,
+    ) -> None:
+        """The workflow stand-in: its contract, and a new package with plan and ledger."""
+        d = self.path(folder)
+        d.mkdir(parents=True, exist_ok=True)
+        text = f"worker_status: {worker_status}\n"
+        text += f"reason: {reason}\n" if reason else ""
+        text += f"report_path: .dev/tasks/to-do/{self.pkg}/{self.pkg}.md\n"
+        put(d / "return-contract.yaml", text)
+        if not package:
+            return
+        pkg = self.path(f".dev/tasks/to-do/{self.pkg}")
+        put(pkg / f"{self.pkg}.md", package_plan(self.pkg))
+        contract = (
+            f"slug: {slug or self.pkg}\nstatus: {status}\nreflect_status: {reflect}\n"
+        )
+        contract += f"review_verdict: {verdict}\n" if verdict else ""
+        contract += (
+            "reflect_report_path: .dev/reflect/sample.md\n"
+            if reflect != "success"
+            else ""
+        )
+        put(pkg / "return-contract.yaml", contract)
+        put(
+            pkg / "progress.md",
+            f"# implement ledger - source: ./{self.pkg}.md - created: 2026-12-01T00:00:00Z\n"
+            f"PLAN: sha256={'0' * 64} source_sha256={'1' * 64}\n",
+        )
+
+    def pkg_dir(self) -> str:
+        for loc in ("to-do", "done"):
+            if self.path(f".dev/tasks/{loc}/{self.pkg}").is_dir():
+                return f".dev/tasks/{loc}/{self.pkg}"
+        raise AssertionError("the package folder is in neither location")
+
+    def tree(self) -> str:
+        """The whole working tree as a tree id, through a private index (implement's Q0)."""
+        with tempfile.TemporaryDirectory(dir=self.tmp) as d:
+            env = {**self.env(), "GIT_INDEX_FILE": str(Path(d) / "index")}
+            for args in (["read-tree", "HEAD"], ["add", "-A"]):
+                subprocess.run(
+                    [str(GIT), *args],
+                    cwd=self.work,
+                    env=env,
+                    check=True,
+                    capture_output=True,
+                )
+            out = subprocess.run(
+                [str(GIT), "write-tree"],
+                cwd=self.work,
+                env=env,
+                check=True,
+                capture_output=True,
+                text=True,
+            )
+        return out.stdout.strip()
+
+    def ledger(self, *lines: str) -> None:
+        led = self.path(f"{self.pkg_dir()}/progress.md")
+        with led.open("a", encoding="utf-8") as fh:
+            for ln in lines:
+                fh.write(ln + "\n")
+
+    def build(
+        self,
+        *,
+        tasks: int = 2,
+        midtask: bool = False,
+        final: str | None = "pass",
+        archive: str | None = "done",
+        stale: bool = False,
+        blocked_last: bool = False,
+        partial_stage: tuple[str, ...] = (),
+    ) -> None:
+        """The implement stand-in: per task a start record with a real whole-tree snapshot,
+        the product files and a ``complete`` record; then ``FINAL``, ``git add .dev/tasks``
+        and the move of the package (or ``ARCHIVE: failed``). Called again, it resumes from
+        the ledger: a complete task is skipped and a started task keeps its start record."""
+        for i in range(1, tasks + 1):
+            task = str(i)
+            files = BUILD_TASKS[task]
+            led = self.read(f"{self.pkg_dir()}/progress.md")
+            if f"T{task}: complete" in led:
+                continue
+            if f"T{task}: start sha=" not in led:
+                self.ledger(f"T{task}: start sha={self.tree()}")
+            for f in files:
+                self.put(f, f"# task {task} of the sample build\nprint({task!r})\n")
+                if f in partial_stage:  # the task itself leaves its file staged in part
+                    self.partial(f)
+            if blocked_last and i == tasks:
+                self.ledger(
+                    complete_line(task, files).replace(": complete", ": blocked", 1)
+                )
+            elif not (midtask and i == tasks):
+                self.ledger(complete_line(task, files))
+        if final:
+            self.ledger(
+                f"FINAL: {final} evidence=./artifacts/final.md:1 state={DIGEST}"
+            )
+            self.set_uv(
+                print_state={
+                    "code": 0,
+                    "stdout": json.dumps(
+                        {"status": "state", "state": DIGEST, "files": PRODUCT_FILES}
+                    )
+                    + "\n",
+                }
+            )
+        if stale:
+            self.ledger("T2: Ruling: a later record - none - none")
+        self.git("add", ".dev/tasks")
+        if final == "pass" and archive == "done":
+            self.ledger(f"ARCHIVE: start id={self.pkg} token=abc123")
+            done = self.path(".dev/tasks/done")
+            done.mkdir(parents=True, exist_ok=True)
+            shutil.move(
+                str(self.path(f".dev/tasks/to-do/{self.pkg}")), str(done / self.pkg)
+            )
+        elif final == "pass" and archive == "failed":
+            self.ledger(
+                f"ARCHIVE: failed id={self.pkg} token=abc123 reason=E-ARCHIVE-MOVE"
+            )
+
+    def pr_log(
+        self,
+        folder: str,
+        terminal: str | None = "terminal_clean",
+        *,
+        reason: str | None = None,
+        number: int = PR_NUMBER,
+        run_id: str = "run-a",
+        start: str = "2026-12-22T10:00:00Z",
+    ) -> Path:
+        """A pr-submit run log fixture: events, and the terminal event unless ``None``."""
+        commit = self.git("rev-parse", "HEAD")
+        pr = {
+            "repo": REPO_SLUG,
+            "number": number,
+            "url": f"https://github.com/{REPO_SLUG}/pull/{number}",
+            "base": self.dev,
+            "head": FEATURE,
+        }
+        events = [
+            ("run_started", start, {}, {}),
+            ("push_completed", "2026-12-22T10:01:00Z", {"target_sha": commit}, {}),
+        ]
+        if terminal:
+            extra = {"reason": reason} if reason else {}
+            events.append((terminal, "2026-12-22T10:05:00Z", {}, extra))
+        lines = []
+        for i, (etype, ts, payload, top) in enumerate(events, 1):
+            lines.append(
+                json.dumps(
+                    {
+                        "event_id": f"e{i}",
+                        "event_type": etype,
+                        "timestamp": ts,
+                        "run_id": run_id,
+                        "pr": pr,
+                        "payload": payload,
+                        **top,
+                    }
+                )
+            )
+        log = self.path(folder) / f"monitor-run-{number}.jsonl"
+        put(log, "\n".join(lines) + "\n")
+        return log
+
+    def pr_submit(
+        self, folder: str, terminal: str | None = "terminal_clean", **kw: object
+    ) -> Path:
+        """The pr-submit stand-in on a create form: one fake ``gh pr create``, then the log."""
+        call = [
+            "pr", "create", "--repo", REPO_SLUG, "--base", self.dev, "--head", FEATURE,
+            "--title", "t", "--body", "b",
+        ]  # fmt: skip
+        self.standin_gh.append(call)
+        res = subprocess.run(
+            [str(self.bin / "gh"), *call],
+            cwd=self.work,
+            env=self.env(),
+            capture_output=True,
+            text=True,
+            stdin=subprocess.DEVNULL,
+        )
+        assert res.returncode == 0, res.stderr
+        return self.pr_log(folder, terminal, **kw)  # type: ignore[arg-type]
+
+    # -- the four git lines of refs/submit.md -----------------------------
+
+    def stage_list(self) -> list[str]:
+        out: list[str] = []
+        on = False
+        for ln in self.read(f"{self.run}/stage.txt").splitlines():
+            if ln.endswith(":") and not ln.startswith("- "):
+                on = ln == "stage:"
+            elif on and ln.startswith("- "):
+                out.append(ln[2:])
+        return out
+
+    def git_lines(self) -> list[list[str]]:
+        """The four git lines, read from the fenced block of ``refs/submit.md``, with the
+        run's values written out."""
+        text = self.read(
+            "src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md"
+        )
+        block = (
+            text.split("## The four git lines", 1)[1]
+            .split("```bash", 1)[1]
+            .split("```", 1)[0]
+        )
+        key = self.run.rsplit("/", 1)[1]
+        branch = self.git("symbolic-ref", "--short", "HEAD")
+        lines = []
+        for raw in block.strip().splitlines():
+            raw = raw.replace("<each path of the stage list, written out>", "@@STAGE@@")
+            argv: list[str] = []
+            for tok in shlex.split(raw):
+                if tok == "@@STAGE@@":
+                    argv += self.stage_list()
+                else:
+                    argv.append(
+                        tok.replace("<x>", NAME)
+                        .replace("<key>", key)
+                        .replace("<branch>", branch)
+                    )
+            assert argv[0] == "git"
+            lines.append(argv[1:])
+        assert len(lines) == 4, lines
+        return lines
+
+    # -- the waves, as the session plays them ------------------------------
+
+    def refused(self, res: Result) -> bool:
+        return res.code != 0
+
+    def do_wave(self, n: int, *, rerun: bool = False, **kw: object) -> Result | None:
+        """Play wave ``n`` with its stand-ins; the refusing result of the first verb that
+        does not succeed, else ``None``. A rerun adds the checks the table of the resume
+        section lists for it."""
+        return getattr(self, f"_wave{n}")(rerun, **kw)
+
+    def _name_check(self) -> Result:
+        return self.say("name-check", "--name", self.name)
+
+    def _folder(self, rerun: bool) -> str:
+        """The folder the callee of this wave uses: what ``next`` printed in wave 0 on a
+        rerun, else a new ``next`` call (the session asks after the wave before)."""
+        return self.last_next.folder if rerun else self.next().folder
+
+    def _wave1(self, rerun: bool, **kw: object) -> Result | None:
+        self.write_intake()
+        res = self._name_check()
+        return res if res.code else None
+
+    def _wave2(self, rerun: bool, **kw: object) -> Result | None:
+        if rerun:
+            res = self._name_check()
+            if res.code:
+                return res
+        folder = self._folder(rerun)
+        self.brainstorm(folder, **kw)  # type: ignore[arg-type]
+        res = self.say("wave-check", "--wave", "2")
+        return res if res.code else None
+
+    def _wave3(self, rerun: bool, **kw: object) -> Result | None:
+        if rerun:
+            res = self._name_check()
+            if res.code:
+                return res
+        folder = self._folder(rerun)
+        self.put(f"{self.run}/design-input.md", "Status: complete\n\n# Design input\n")
+        self.design(folder, **kw)  # type: ignore[arg-type]
+        res = self.say("wave-check", "--wave", "3")
+        return res if res.code else None
+
+    def _wave4(self, rerun: bool, **kw: object) -> Result | None:
+        if rerun and self.last_next.folder == "-":
+            # the saved package identity is unresolved: the stop is the proof's own line;
+            # no name check, no staging check, no new plan
+            res = self.say("wave-check", "--wave", "4")
+            return res if res.code else None
+        if rerun:
+            res = self._name_check()
+            if res.code:
+                return res
+        res = self.say("stage-guard", "--at", "plan")
+        if res.code:
+            return res
+        folder = self._folder(rerun)
+        self.workflow(folder, **kw)  # type: ignore[arg-type]
+        res = self.say("wave-check", "--wave", "4")
+        return res if res.code else None
+
+    def _wave5(self, rerun: bool, **kw: object) -> Result | None:
+        res = self.say("build-check")
+        if res.code:
+            return res
+        res = self.say("stage-guard", "--at", "build")
+        if res.code:
+            return res
+        first = not self.path(f"{self.run}/before-build.txt").exists()
+        res = self.say("snapshot", "--at", "before-build" if first else "attempt-start")
+        if res.code:
+            return res
+        self.build(**kw)  # type: ignore[arg-type]
+        res = self.say("snapshot", "--at", "attempt-end")
+        if res.code:
+            return res
+        res = self.say("wave-check", "--wave", "5")
+        if res.code:
+            return res
+        res = self.say("snapshot", "--at", "after-build")
+        return res if res.code else None
+
+    def _wave6(self, rerun: bool, **kw: object) -> Result | None:
+        key = self.run.rsplit("/", 1)[1]
+        if not self.path(f"{self.run}/commit.md").exists():
+            res = self.say("stage-plan", "--plan-id", self.pkg, "--key", key)
+            if res.code:
+                return res
+            adopt = res.line.startswith("stage-plan: adopt")
+            res = self.say("stage-guard", "--at", "commit")
+            if res.code:
+                return res
+            if not adopt:
+                for argv in self.git_lines()[:3]:
+                    self.wgit(*argv)
+            res = self.say(
+                "record-commit", "--key", key, *(["--adopt"] if adopt else [])
+            )
+            if res.code:
+                return res
+        res = self.say("gate")
+        if res.code:
+            return res
+        res = self.say("push-check")
+        if res.code:
+            return res
+        if res.line.startswith("push-check: needed"):
+            self.wgit(*self.git_lines()[3])
+        res = self.say("record-push")
+        return res if res.code else None
+
+    def _wave7(self, rerun: bool, **kw: object) -> Result | None:
+        res = self.say("pr-lookup")
+        if res.code:
+            return res
+        words = res.line.split()
+        if words[1] == "create":
+            self.pr_submit(words[2], **kw)  # type: ignore[arg-type]
+        elif words[1] == "done":
+            return None
+        res = self.say("wave-check", "--wave", "7")
+        if res.code:
+            return res
+        res = self.say("pr-lookup")
+        return res if res.code else None
+
+    def stopped_build(self, tasks: int = 1) -> None:
+        """A first build attempt that ended on a STOP of implement after ``tasks`` tasks:
+        the session ran its checks and the start snapshot, the stand-in left no ``FINAL``,
+        and the session recorded the end of the attempt."""
+        for args in (
+            ("build-check",),
+            ("stage-guard", "--at", "build"),
+            ("snapshot", "--at", "before-build"),
+        ):
+            res = self.say(*args)
+            assert res.code == 0, res.stdout
+        self.build(tasks=tasks, final=None, archive=None)
+        res = self.say("snapshot", "--at", "attempt-end")
+        assert res.code == 0, res.stdout
+
+    def reach(self, n: int) -> None:
+        """The state of a run whose waves 1 to ``n - 1`` are finished (wave 0 ran)."""
+        nxt = self.wave0()
+        assert isinstance(nxt, Next), nxt
+        for w in range(1, n):
+            res = self.do_wave(w)
+            assert res is None, f"wave {w}: {res.stdout if res else ''}"
+        self.verbs.clear()
+
+    def rerun(self, desc: str = DESC) -> tuple[Next | Result, Result | None]:
+        """A rerun of the same line: wave 0, then the first unfinished wave as the table
+        'What a rerun checks, wave by wave' says. Returns what ``next`` printed (or the
+        refusing result of wave 0) and the refusing result of the wave, if any."""
+        nxt = self.wave0(desc)
+        if not isinstance(nxt, Next):
+            return nxt, None
+        if nxt.wave in range(1, 8):
+            return nxt, self.do_wave(nxt.wave, rerun=True)
+        return nxt, None
+
+    def save(self, dest: Path) -> None:
+        dest.mkdir(parents=True)
+        shutil.copytree(self.work, dest / "work", symlinks=True)
+        shutil.copytree(self.origin, dest / "origin.git", symlinks=True)
+        uv = json.loads(self.uv_state.read_text(encoding="utf-8"))
+        created = any(c[:2] == ["pr", "create"] for c in self.gh.calls())
+        meta = {"run": self.run, "uv": uv, "pr_created": created}
+        (dest / "meta.json").write_text(json.dumps(meta), encoding="utf-8")
+
+
+# ---------------------------------------------------------------------------
+# Fixtures
+# ---------------------------------------------------------------------------
+
+_STATES: dict[int, Path] = {}
+
+
+@pytest.fixture(scope="session")
+def template_root(tmp_path_factory: pytest.TempPathFactory) -> Path:
+    root = tmp_path_factory.mktemp("skc-template")
+    build_template(root)
+    return root
+
+
+@pytest.fixture
+def make(
+    tmp_path: Path, template_root: Path, tmp_path_factory: pytest.TempPathFactory
+) -> Iterator[Callable[..., Rehearsal]]:
+    """``make()`` is a fresh rehearsal repository; ``make(wave=n)`` one whose waves 1 to
+    n - 1 are finished (built once per process, then copied). On exit every rehearsal is
+    checked: the fake ``gh`` shows no write call."""
+    made: list[Rehearsal] = []
+
+    def factory(wave: int | None = None) -> Rehearsal:
+        root = tmp_path / f"rep{len(made)}"
+        if wave is None:
+            rep = Rehearsal(root, template_root)
+        else:
+            if wave not in _STATES:
+                builder = Rehearsal(
+                    tmp_path_factory.mktemp(f"skc-build{wave}"), template_root
+                )
+                builder.reach(wave)
+                _STATES[wave] = tmp_path_factory.mktemp(f"skc-state{wave}") / "state"
+                builder.save(_STATES[wave])
+            rep = Rehearsal(root, _STATES[wave])
+        made.append(rep)
+        return rep
+
+    yield factory
+    for rep in made:
+        assert rep.gh_writes() == [], (
+            f"the script made a gh write call: {rep.gh_writes()}"
+        )
+
+
+# ---------------------------------------------------------------------------
+# Wave 0: the run folder, the refusals before any write, the written-once records
+# ---------------------------------------------------------------------------
+
+W0 = ["preflight", "open-run", "baseline", "stage-guard --at start", "next"]
+OTHER_FILE = f".dev/tasks/to-do/{OTHER_PKG}/notes.md"
+# The one branch name a test types: the case value of the design's refusal test. It is in
+# the shared protected-branch list and in no role of the roles file, so a refusal of it can
+# only come from the copy of that list (the test also removes it there to show that).
+LISTED_ONLY_BRANCH = "main"
+
+
+def refusal(res: Result, verb: str, expect: str) -> None:
+    """One stdout line ``<verb>: refused <expect>...`` and exit 1."""
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert len(res.lines) == 1, res.stdout
+    assert res.line.startswith(f"{verb}: refused {expect}"), res.stdout
+
+
+def opened(res: Result, kind: str) -> str:
+    """The run folder an ``open-run`` line names; ``kind`` is first or rerun."""
+    words = res.line.split()
+    assert res.code == 0 and words[0] == "open-run:" and words[2] == kind, res.stdout
+    return words[1]
+
+
+def test_open_run_finds_the_same_folder_for_the_same_line(make):
+    rep = make()
+
+    def open_run(desc: str, *flags: str) -> Result:
+        return rep.cr("open-run", *flags, stdin=desc)
+
+    run = opened(open_run("Make A Thing\n", "--capture", "no"), "first")
+    assert run.startswith(".dev/skill-creator/") and not run.endswith("/")
+    # other spacing and other capitals: the same folder
+    again = open_run("  make   a\tTHING \n\n", "--capture", "no")
+    assert opened(again, "rerun") == run
+    # one changed word: a new folder, the old one untouched
+    other = opened(open_run("make a new thing", "--capture", "no"), "first")
+    assert other != run
+    # --capture --from a and --from a are the same run, and so are the forms of the path
+    with_from = opened(
+        open_run("read the notes", "--capture", "yes", "--from", "notes.md"), "first"
+    )
+    for form in ("notes.md", "./notes.md", str(rep.path("notes.md"))):
+        res = open_run("read the notes", "--capture", "no", "--from", form)
+        assert opened(res, "rerun") == with_from
+    # another list of files, and no file at all, are other runs
+    two = open_run(
+        "read the notes",
+        "--capture",
+        "yes",
+        "--from",
+        "notes.md",
+        "--from",
+        "notes2.md",
+    )
+    assert opened(two, "first") not in (run, with_from)
+    bare = open_run("read the notes", "--capture", "yes")
+    assert opened(bare, "first") not in (run, with_from)
+    # a preflight.md that holds another command line under the same key: a collision
+    pf = rep.path(f"{run}/preflight.md")
+    pf.write_text(
+        pf.read_text(encoding="utf-8").replace(
+            "description: make a thing", "description: make another thing"
+        ),
+        encoding="utf-8",
+    )
+    refusal(
+        open_run("make a thing", "--capture", "no"),
+        "open-run",
+        "E-SKC-RUN-FOLDER key_collision",
+    )
+    # a rerun on another branch names the first branch
+    rep.git("checkout", "-q", "-b", "feature/other")
+    res = open_run("make a new thing", "--capture", "no")
+    refusal(res, "open-run", "E-SKC-BRANCH branch_changed")
+    assert FEATURE in res.line
+    assert rep.git_write_calls() == []
+
+
+class PreCase(NamedTuple):
+    setup: Callable[[Rehearsal], tuple[str, tuple[str, ...], Path | None]]
+    expect: str
+    after: Callable[[Rehearsal], None] | None = None
+
+
+def _checkout(branch_of: Callable[[Rehearsal], str]):
+    def setup(rep: Rehearsal):
+        rep.git("checkout", "-q", branch_of(rep))
+        return "preflight", (), None
+
+    return setup
+
+
+def _edit(fn: Callable[[Rehearsal], None]):
+    def setup(rep: Rehearsal):
+        fn(rep)
+        return "preflight", (), None
+
+    return setup
+
+
+def _from(make_arg: Callable[[Rehearsal], str]):
+    def setup(rep: Rehearsal):
+        return "preflight", ("--from", make_arg(rep)), None
+
+    return setup
+
+
+def _not_a_checkout(rep: Rehearsal):
+    plain = rep.root / "plain"
+    plain.mkdir()
+    return "preflight", (), plain
+
+
+def _detach(rep: Rehearsal):
+    rep.git("checkout", "-q", "--detach")
+    return "preflight", (), None
+
+
+def _long_file(rep: Rehearsal) -> str:
+    put(rep.root / "long.txt", "line\n" * 2001)
+    return str(rep.root / "long.txt")
+
+
+def _big_file(rep: Rehearsal) -> str:
+    put(rep.root / "big.txt", "x" * 1_048_577)
+    return str(rep.root / "big.txt")
+
+
+def _symlinked_run_folder(rep: Rehearsal):
+    elsewhere = rep.root / "elsewhere"
+    elsewhere.mkdir()
+    (rep.work / ".dev" / "skill-creator").symlink_to(elsewhere)
+    return "open-run", ("--capture", "no"), None
+
+
+def _nothing_written_through_the_link(rep: Rehearsal) -> None:
+    assert (rep.work / ".dev" / "skill-creator").is_symlink()
+    assert list((rep.root / "elsewhere").iterdir()) == []
+
+
+def _main_comes_from_the_copied_list(rep: Rehearsal) -> None:
+    """Remove the branch from the copy of the shared list: the same checkout now passes,
+    so the refusal came from that copy and from no typed name in the script."""
+    rules = rep.path(".claude/skills/sc-git-protocol/scripts/vcs_rules.py")
+    text = rules.read_text(encoding="utf-8")
+    assert f'"{LISTED_ONLY_BRANCH}", ' in text
+    rules.write_text(text.replace(f'"{LISTED_ONLY_BRANCH}", ', "", 1), encoding="utf-8")
+    res = rep.cr("preflight")
+    assert res.code == 0 and res.line == "preflight: ok", res.stdout
+
+
+PREFLIGHT_CASES: dict[str, PreCase] = {
+    "not-a-checkout": PreCase(_not_a_checkout, "E-SKC-NOT-IRONCLAUDE not_a_checkout"),
+    "no-skills-folder": PreCase(
+        _edit(lambda r: shutil.rmtree(r.path("src/superclaude/skills"))),
+        "E-SKC-NOT-IRONCLAUDE no_skills_folder",
+    ),
+    "no-commands-folder": PreCase(
+        _edit(lambda r: shutil.rmtree(r.path("src/superclaude/commands"))),
+        "E-SKC-NOT-IRONCLAUDE no_commands_folder",
+    ),
+    "no-lint-architecture-line": PreCase(
+        _edit(lambda r: r.put("Makefile", "all:\n\t@true\n")),
+        "E-SKC-NOT-IRONCLAUDE no_lint_architecture_line",
+    ),
+    "roles-file-missing": PreCase(
+        _edit(lambda r: r.path(".github/branch-roles.conf").unlink()),
+        "E-SKC-NOT-IRONCLAUDE roles_file",
+    ),
+    "roles-file-lacks-a-role": PreCase(
+        _edit(
+            lambda r: r.put(
+                ".github/branch-roles.conf",
+                "[roles]\n\tdevelopment = a\n\trelease = b\n",
+            )
+        ),
+        "E-SKC-NOT-IRONCLAUDE roles_file",
+    ),
+    "protected-list-unreadable": PreCase(
+        _edit(lambda r: shutil.rmtree(r.path(".claude/skills/sc-git-protocol"))),
+        "E-SKC-NOT-IRONCLAUDE protected_list",
+    ),
+    "detached-head": PreCase(_detach, "E-SKC-BRANCH detached_head"),
+    "release-branch": PreCase(_checkout(lambda r: r.rel), "E-SKC-BRANCH role_branch"),
+    "development-branch": PreCase(
+        _checkout(lambda r: r.dev), "E-SKC-BRANCH role_branch"
+    ),
+    "staging-branch": PreCase(_checkout(lambda r: r.stg), "E-SKC-BRANCH role_branch"),
+    "listed-only-branch": PreCase(
+        _edit(lambda r: r.git("checkout", "-q", "-b", LISTED_ONLY_BRANCH)),
+        "E-SKC-BRANCH protected_branch",
+        _main_comes_from_the_copied_list,
+    ),
+    "from-file-missing": PreCase(
+        _from(lambda r: "no-such-file.md"), "E-SKC-FROM-MISSING not_a_readable_file"
+    ),
+    "from-is-a-folder": PreCase(
+        _from(lambda r: "src"), "E-SKC-FROM-MISSING not_a_readable_file"
+    ),
+    "from-over-2000-lines": PreCase(
+        _from(_long_file), "E-SKC-FROM-MISSING too_many_lines"
+    ),
+    "from-over-1-mb": PreCase(_from(_big_file), "E-SKC-FROM-MISSING too_many_bytes"),
+    "template-missing-from-both-copies": PreCase(
+        _edit(
+            lambda r: r.path(
+                "src/superclaude/skills/sc-skill-creator-protocol/templates/run/intake.md"
+            ).unlink()
+        ),
+        "E-SKC-TEMPLATE-MISSING templates/run/intake.md",
+    ),
+    "symlinked-run-folder": PreCase(
+        _symlinked_run_folder,
+        "E-SKC-RUN-FOLDER symlink .dev/skill-creator",
+        _nothing_written_through_the_link,
+    ),
+}
+
+
+@pytest.mark.parametrize("case", list(PREFLIGHT_CASES))
+def test_preflight_refuses_before_any_write(make, case):
+    rep = make()
+    c = PREFLIGHT_CASES[case]
+    verb, args, cwd = c.setup(rep)
+    res = rep.cr(
+        verb,
+        *args,
+        cwd=cwd,
+        stdin="make a sample skill\n" if verb == "open-run" else None,
+    )
+    refusal(res, verb, c.expect)
+    # nothing was written: no run folder content, no staging, no commit, no gh call
+    assert rep.run_files() == []
+    assert rep.git_write_calls() == []
+    assert rep.gh.calls() == []
+    if c.after:
+        c.after(rep)
+
+
+def test_baseline_and_snapshots_are_written_once(make):
+    rep = make()
+    assert isinstance(rep.wave0(), Next)
+    run = rep.run
+    assert rep.last("baseline").line == "baseline: written 0"
+
+    def edit() -> None:
+        with rep.path("notes.md").open("a", encoding="utf-8") as fh:
+            fh.write("an edit between the two calls\n")
+
+    first = rep.path(f"{run}/baseline.txt").read_bytes()
+    edit()
+    assert rep.say("baseline").line == "baseline: kept"
+    assert rep.path(f"{run}/baseline.txt").read_bytes() == first
+    # the four points, each followed by its own second call (attempt 1 ends, attempt 2 starts)
+    for point, name in (
+        ("before-build", "before-build.txt"),
+        ("attempt-end", "build-1-end.txt"),
+        ("attempt-start", "build-2-start.txt"),
+        ("after-build", "after-build.txt"),
+    ):
+        res = rep.say("snapshot", "--at", point)
+        assert res.code == 0 and res.line.startswith(
+            f"snapshot: written {run}/{name} "
+        ), res.stdout
+        saved = rep.path(f"{run}/{name}").read_bytes()
+        edit()
+        res = rep.say("snapshot", "--at", point)
+        assert res.line == f"snapshot: kept {run}/{name}", res.stdout
+        assert rep.path(f"{run}/{name}").read_bytes() == saved
+    assert rep.git_write_calls() == []
+    # an attempt that did run (its ledger grew) and was cut off is followed by a new attempt
+    rep = make(wave=5)
+    for args in (
+        ("build-check",),
+        ("stage-guard", "--at", "build"),
+        ("snapshot", "--at", "before-build"),
+    ):
+        assert rep.say(*args).code == 0
+    rep.build(
+        tasks=1, final=None, archive=None
+    )  # no end record: the session was cut off
+    res = rep.say("snapshot", "--at", "attempt-start")
+    assert res.line.startswith(f"snapshot: written {rep.run}/build-2-start.txt "), (
+        res.stdout
+    )
+
+
+# ---------------------------------------------------------------------------
+# The first unfinished wave, from the proof files
+# ---------------------------------------------------------------------------
+
+NEXT_FOLDER = {
+    1: "-",
+    2: "brainstorm",
+    3: "design",
+    4: "workflow",
+    5: "-",
+    6: "-",
+    7: "pr-submit",
+    8: "-",
+}
+
+
+def _next_missing(wave: int):
+    def setup(make):
+        rep = make(wave=wave)
+        return rep, wave, NEXT_FOLDER[wave]
+
+    return setup
+
+
+def _next_failed(wave: int, folder: str, fail: Callable[[Rehearsal], object]):
+    def setup(make):
+        rep = make(wave=wave)
+        fail(rep)
+        return rep, wave, folder
+
+    return setup
+
+
+def _gate_refused(rep: Rehearsal):
+    rep.set_uv(gate=GATE_REFUSED)
+    return rep.do_wave(6)
+
+
+def _package_case(change: Callable[[Rehearsal], None], wave: int):
+    def setup(make):
+        rep = make(wave=6)
+        change(rep)
+        return rep, wave, "-"
+
+    return setup
+
+
+def _in_both_locations(rep: Rehearsal) -> None:
+    shutil.copytree(
+        rep.path(f".dev/tasks/done/{PKG_ID}"), rep.path(f".dev/tasks/to-do/{PKG_ID}")
+    )
+    rep.git("add", ".dev/tasks")  # both folders staged in full: no partial staging
+
+
+def _in_neither_location(rep: Rehearsal) -> None:
+    shutil.rmtree(rep.path(f".dev/tasks/done/{PKG_ID}"))
+
+
+def _contract_names_another_package(rep: Rehearsal) -> None:
+    contract = rep.path(f".dev/tasks/done/{PKG_ID}/return-contract.yaml")
+    contract.write_text(
+        contract.read_text(encoding="utf-8").replace(
+            f"slug: {PKG_ID}", "slug: TASK-WF-other-1"
+        ),
+        encoding="utf-8",
+    )
+
+
+def _archive_blocked(make):
+    rep = make(wave=5)
+    assert rep.do_wave(5, archive="failed") is None
+    return rep, 6, "-"
+
+
+NEXT_CASES = {
+    **{f"wave{w}": _next_missing(w) for w in range(1, 9)},
+    "wave2-brainstorm-failed": _next_failed(
+        2,
+        "brainstorm-2",
+        lambda r: r.brainstorm(f"{r.run}/brainstorm", "failed", reason="x"),
+    ),
+    "wave3-design-failed": _next_failed(
+        3, "design-2", lambda r: r.design(f"{r.run}/design", "failed")
+    ),
+    "wave4-package-failed": _next_failed(
+        4, "workflow-2", lambda r: r.do_wave(4, status="failed")
+    ),
+    "wave5-final-issues": _next_failed(
+        5, "-", lambda r: r.do_wave(5, final="issues", archive=None)
+    ),
+    "wave6-gate-refused": _next_failed(6, "-", _gate_refused),
+    "wave7-halted": _next_failed(
+        7,
+        "-",
+        lambda r: r.do_wave(
+            7, terminal="terminal_halted", reason="needs_human_decision"
+        ),
+    ),
+    "wave7-no-terminal-event": _next_failed(
+        7, "pr-submit", lambda r: r.do_wave(7, terminal=None)
+    ),
+    "archived-success": _package_case(lambda r: None, 6),
+    "archive-blocked": _archive_blocked,
+    "package-in-both-locations": _package_case(_in_both_locations, 4),
+    "package-in-neither-location": _package_case(_in_neither_location, 4),
+    "package-contract-names-another-id": _package_case(
+        _contract_names_another_package, 4
+    ),
+}
+
+
+@pytest.mark.parametrize("case", list(NEXT_CASES))
+def test_next_wave_from_proof_files(make, case):
+    rep, wave, folder = NEXT_CASES[case](make)
+    run = rep.run
+    before = tree_digest(rep.path(".dev/tasks"))
+    res = rep.say("next")
+    expect_folder = folder if folder == "-" else f"{run}/{folder}"
+    assert res.code == 0 and res.line == f"next: {wave} {expect_folder}", res.stdout
+    # next only reads
+    assert tree_digest(rep.path(".dev/tasks")) == before
+    if case == "wave1":
+        # The script prints wave 1's unfinished states as `refused ... E-SKC-STEP-FAILED
+        # <status>`, though the design's table says an unfinished intake "is continued,
+        # not failed" (row 1 of the table 'When a wave counts as finished'). It implements
+        # that row through `next`: the line is only the "not finished" signal that `next`
+        # reads, and `next` answers wave 1 each time, so the session continues the intake
+        # in place and no stop is printed. What the script prints is pinned here.
+        intake = f"{run}/intake.md"
+        template = (
+            "src/superclaude/skills/sc-skill-creator-protocol/templates/run/intake.md"
+        )
+        for text, status in (
+            (None, "no_intake"),
+            (rep.read(template), "intake_unfinished"),
+            (INTAKE_TEXT.replace("Rating: Medium", "Rating: Huge"), "complexity_lines"),
+        ):
+            if text is not None:
+                rep.put(intake, text)
+            res = rep.say("wave-check", "--wave", "1")
+            refusal(res, "wave-check", f"1 E-SKC-STEP-FAILED {status}")
+            assert rep.say("next").line == "next: 1 -"
+    if case in ("archived-success", "archive-blocked"):
+        # publication is pending: wave 6, with no intake, name check, replanning or rebuilding
+        contract = rep.read(f"{run}/workflow/return-contract.yaml")
+        assert f"report_path: .dev/tasks/to-do/{PKG_ID}/{PKG_ID}.md" in contract
+        assert rep.run_files().count("workflow-2") == 0
+    if case.startswith("package-"):
+        # an identity that cannot be resolved stops at wave 4: nothing is written, the name is
+        # not checked and nothing is planned again
+        rep.verbs.clear()
+        nxt, stop = rep.rerun()
+        assert isinstance(nxt, Next) and nxt.wave == 4 and stop is not None
+        assert stop.line.startswith(
+            "wave-check: refused 4 E-SKC-STEP-FAILED package_"
+        ), stop.stdout
+        assert rep.verbs == [*W0, "wave-check"]
+        assert not rep.path(f"{run}/workflow-2").exists()
+        assert tree_digest(rep.path(".dev/tasks")) == before
+
+
+# ---------------------------------------------------------------------------
+# What a rerun checks, wave by wave
+# ---------------------------------------------------------------------------
+
+RERUN_VERBS = {
+    0: W0,
+    1: [*W0, "name-check"],
+    2: [*W0, "name-check", "wave-check"],
+    3: [*W0, "name-check", "wave-check"],
+    4: [*W0, "name-check", "stage-guard --at plan", "wave-check"],
+    5: [
+        *W0,
+        "build-check",
+        "stage-guard --at build",
+        "snapshot --at before-build",
+        "snapshot --at attempt-end",
+        "wave-check",
+        "snapshot --at after-build",
+    ],
+    6: [
+        *W0,
+        "stage-plan",
+        "stage-guard --at commit",
+        "record-commit",
+        "gate",
+        "push-check",
+        "record-push",
+    ],
+    7: [*W0, "pr-lookup", "wave-check", "pr-lookup"],
+    8: W0,
+}
+
+
+@pytest.mark.parametrize("wave", range(0, 9))
+def test_rerun_checks_per_wave(make, wave):
+    if wave == 0:
+        rep = make()
+        res = rep.cr(
+            "open-run", "--capture", "no", stdin=DESC + "\n"
+        )  # cut off before the baseline
+        rep.run = opened(res, "first")
+        assert not rep.path(f"{rep.run}/baseline.txt").exists()
+    else:
+        rep = make(wave=wave)
+    rep.verbs.clear()
+    nxt, stop = rep.rerun()
+    assert isinstance(nxt, Next), nxt
+    assert nxt.wave == (1 if wave == 0 else wave)
+    assert stop is None, stop.stdout
+    # a cut-off wave 0 goes on into wave 1 once its own five verbs have run
+    assert rep.verbs[: len(RERUN_VERBS[wave])] == RERUN_VERBS[wave], rep.verbs
+    assert wave == 0 or rep.verbs == RERUN_VERBS[wave]
+    # the name check only before the build; the baseline kept on every rerun
+    assert ("name-check" in rep.verbs) == (wave in (0, 1, 2, 3, 4))
+    assert rep.last("baseline").line == (
+        "baseline: written 0" if wave == 0 else "baseline: kept"
+    )
+    if wave == 5:
+        assert rep.say("wave-check", "--wave", "5").line == "wave-check: ok 5"
+    if wave == 6:
+        assert rep.read(f"{rep.run}/commit.md").count("pushed: yes") == 1
+    if wave == 7:
+        assert rep.last("pr-lookup").line.startswith(f"pr: done {PR_NUMBER} ")
+        creates = [c for c in rep.gh.calls() if c[:2] == ["pr", "create"]]
+        assert len(creates) == 1  # the stand-in's own
+    # the script never writes to git; only the session's own four git lines of wave 6 do
+    writes = [c[0] for c in rep.git_write_calls()]
+    assert writes == (["add", "add", "commit", "push"] if wave == 6 else [])
+
+
+# ---------------------------------------------------------------------------
+# The name check runs only while nothing of the run is in the tree
+# ---------------------------------------------------------------------------
+
+COMMAND_FILE = "src/superclaude/commands/sample.md"
+
+
+def _person_command_file(rep: Rehearsal) -> str:
+    rep.put(COMMAND_FILE, "# a person's file\n")
+    return f"E-SKC-NAME-TAKEN taken {COMMAND_FILE} is in the working tree"
+
+
+def _command_file_in_head(rep: Rehearsal) -> str:
+    rep.put(COMMAND_FILE, "# a person's file\n")
+    rep.git("add", "--", COMMAND_FILE)
+    rep.git("commit", "-q", "-m", "a person's command")
+    rep.git("rm", "-q", "--", COMMAND_FILE)
+    return f"E-SKC-NAME-TAKEN taken {COMMAND_FILE} is in the HEAD"
+
+
+def _command_file_staged_only(rep: Rehearsal) -> str:
+    rep.put(COMMAND_FILE, "# a person's file\n")
+    rep.git("add", "--", COMMAND_FILE)
+    rep.path(COMMAND_FILE).unlink()
+    return f"E-SKC-NAME-TAKEN taken {COMMAND_FILE} is in the index"
+
+
+def _retired_name(rep: Rehearsal) -> str:
+    rep.name = "build"
+    return "E-SKC-NAME-TAKEN retired build"
+
+
+def _issue_name(rep: Rehearsal) -> str:
+    rep.name = "issue-tracker"
+    return "E-SKC-NAME-TAKEN issue_prefix issue-tracker"
+
+
+NAME_CASES = {
+    "1": (1, _person_command_file),
+    "2": (2, _person_command_file),
+    "3": (3, _person_command_file),
+    "4": (4, _person_command_file),
+    "2-in-head": (2, _command_file_in_head),
+    "2-staged-only": (2, _command_file_staged_only),
+    "2-retired": (2, _retired_name),
+    "2-issue-prefix": (2, _issue_name),
+    "5": (5, None),
+    "6": (6, None),
+    "7": (7, None),
+    "8": (8, None),
+}
+CALLEE_FOLDER = {1: "intake.md", 2: "brainstorm", 3: "design", 4: "workflow"}
+
+
+@pytest.mark.parametrize("case", list(NAME_CASES))
+def test_name_check_runs_only_before_the_build(make, case):
+    wave, setup = NAME_CASES[case]
+    rep = make(wave=wave)
+    if setup is None and wave == 5:
+        rep.stopped_build(1)  # the stand-in build has made the command file
+    if setup is not None:
+        expect = setup(rep)
+    nxt, stop = rep.rerun()
+    assert nxt.wave == wave
+    if setup is not None:
+        # waves 1 to 4: the check runs and refuses; the callee of the wave is never called
+        assert stop is not None and rep.verbs[-1] == "name-check"
+        refusal(stop, "name-check", expect)
+        if case in ("1", "2", "3", "4"):
+            callee = rep.path(f"{rep.run}/{CALLEE_FOLDER[wave]}")
+            assert callee.exists() == (wave == 1)  # only intake.md is kept
+        else:
+            assert not rep.path(f"{rep.run}/brainstorm").exists()
+    else:
+        # waves 5 to 8: the run's own files are in the tree, the check is not run, and the
+        # rerun passes; a direct call would refuse them, which is why it is not made
+        assert stop is None and "name-check" not in rep.verbs
+        assert rep.path(COMMAND_FILE).exists()
+        direct = rep.say("name-check", "--name", NAME)
+        refusal(direct, "name-check", f"E-SKC-NAME-TAKEN taken {COMMAND_FILE}")
+
+
+# ---------------------------------------------------------------------------
+# The person's own work and the saved run
+# ---------------------------------------------------------------------------
+
+
+def test_staged_user_work_survives_and_is_not_committed(make):
+    def staged(rep: Rehearsal) -> str:
+        rep.put("mine.txt", "a staged new file\n")
+        rep.git("add", "--", "mine.txt")
+        return "mine.txt"
+
+    def unstaged(rep: Rehearsal) -> str:
+        rep.put("notes.md", "edited by the person\n")
+        return "notes.md"
+
+    def untracked(rep: Rehearsal) -> str:
+        rep.put("scratch.txt", "an untracked file\n")
+        return "scratch.txt"
+
+    for setup in (staged, unstaged, untracked):
+        rep = make()
+        path = setup(rep)
+        status, index, head = (
+            rep.status(),
+            rep.git("diff", "--cached"),
+            rep.git("rev-parse", "HEAD"),
+        )
+        content = rep.path(path).read_bytes()
+        res = rep.cr("open-run", "--capture", "no", stdin=DESC + "\n")
+        # refused before the run folder is written, nothing staged, committed or built
+        refusal(res, "open-run", f"E-SKC-BRANCH dirty_checkout entries=1 first={path}")
+        assert not rep.path(".dev/skill-creator").exists()
+        assert rep.status() == status and rep.git("diff", "--cached") == index
+        assert (
+            rep.git("rev-parse", "HEAD") == head
+            and rep.path(path).read_bytes() == content
+        )
+        assert rep.git_write_calls() == []
+        assert rep.gh.calls() == []
+
+
+def test_branch_and_saved_run(make):
+    # a clean checkout with an unrelated prior commit, or a base that cannot be verified
+    rep = make()
+    rep.git("commit", "--allow-empty", "-q", "-m", "an unrelated commit")
+    res = rep.cr("open-run", "--capture", "no", stdin=DESC + "\n")
+    refusal(
+        res, "open-run", f"E-SKC-BRANCH unrelated_commits count=1 base=origin/{rep.dev}"
+    )
+    assert not rep.path(".dev/skill-creator").exists()
+    rep = make()
+    rep.git("update-ref", "-d", f"refs/remotes/origin/{rep.dev}")
+    res = rep.cr("open-run", "--capture", "no", stdin=DESC + "\n")
+    refusal(res, "open-run", "E-SKC-BRANCH unknown_base")
+    assert not rep.path(".dev/skill-creator").exists()
+    # a clean start, then a rerun with the run's own build changes, and with its own commit:
+    # the saved run resumes from its records, with no new clean-start test and no worktree
+    for wave, own in ((6, "build changes"), (7, "recorded commit")):
+        rep = make(wave=wave)
+        assert rep.status() or wave == 7  # the build changes are in the tree
+        if wave == 7:
+            ahead = rep.git("rev-list", "--count", f"origin/{rep.dev}..HEAD")
+            assert ahead == "1"
+        res = rep.cr("open-run", "--capture", "no", stdin=DESC + "\n")
+        assert opened(res, "rerun") == rep.run, own
+        assert len(rep.git("worktree", "list").splitlines()) == 1
+        assert all(c[0] != "worktree" for c in rep.git_calls())
+    # adopting a commit whose parent is not the run's baseline is refused
+    rep = make(wave=6)
+    key = rep.run.rsplit("/", 1)[1]
+    rep.git("commit", "--allow-empty", "-q", "-m", "a person's commit")
+    rep.git(
+        "commit",
+        "--allow-empty",
+        "-q",
+        "-m",
+        "feat: x",
+        "-m",
+        f"Skill-creator-run: {key}",
+    )
+    res = rep.say("record-commit", "--key", key, "--adopt")
+    refusal(res, "record-commit", "E-SKC-COMMIT parent_not_baseline")
+    res = rep.say("stage-plan", "--plan-id", PKG_ID, "--key", key)
+    refusal(res, "stage-plan", "E-SKC-OWNERSHIP head_moved")
+    assert not rep.path(f"{rep.run}/commit.md").exists()
+
+
+@pytest.mark.parametrize(
+    "case", ["0", "4", "5", "5-own-package", "6", "6-approved-file"]
+)
+def test_partially_staged_unrelated_path_stops_untouched(make, case):
+    wave = int(case[0])
+    own_plan = f".dev/tasks/to-do/{PKG_ID}/{PKG_ID}.md"
+    if case == "0":
+        rep = make()
+        path = OTHER_FILE
+    elif case == "6-approved-file":
+        # the build itself leaves an approved product file staged in part
+        rep = make(wave=5)
+        assert rep.do_wave(5, partial_stage=("src/foo.py",)) is None
+        path = "src/foo.py"
+    else:
+        rep = make(wave=wave)
+        path = own_plan if case == "5-own-package" else OTHER_FILE
+    if case != "6-approved-file":
+        rep.partial(path)
+    in_index = rep.git("diff", "--cached", "--", path)
+    content = rep.path(path).read_bytes()
+    assert in_index and rep.git("diff", "--name-only", "--", path) == path  # both lists
+    head = rep.git("rev-parse", "HEAD")
+    calls = len(rep.git_calls())
+    ledger = rep.read(f"{rep.pkg_dir()}/progress.md") if wave >= 5 else ""
+    files = rep.run_files()
+    # the first check of the wave refuses; the wave's callee and the git lines never run
+    res = rep.wave0() if wave == 0 else rep.do_wave(wave)
+    assert isinstance(res, Result)
+    verb, when = (
+        ("open-run", "before the run")
+        if wave == 0
+        else ("stage-guard", "during the run")
+    )
+    refusal(res, verb, f"E-SKC-PARTIAL-STAGE {path} ({when})")
+    assert rep.git("diff", "--cached", "--", path) == in_index
+    assert rep.path(path).read_bytes() == content
+    assert rep.git_write_calls(calls) == [] and rep.git("rev-parse", "HEAD") == head
+    if wave == 0:
+        assert rep.run_files() == [] and not rep.path(".dev/skill-creator").exists()
+    if wave == 4:  # the workflow stand-in was not called: no folder, no new package
+        assert (
+            rep.run_files() == files
+            and not rep.path(f".dev/tasks/to-do/{PKG_ID}").exists()
+        )
+    if wave == 5:  # no snapshot, and the implement stand-in wrote nothing to the ledger
+        assert not rep.path(f"{rep.run}/before-build.txt").exists()
+        assert rep.read(f"{rep.pkg_dir()}/progress.md") == ledger
+    if wave == 6:
+        assert not rep.path(f"{rep.run}/commit.md").exists()
+
+
+# ---------------------------------------------------------------------------
+# The result of a wave from its proof files
+# ---------------------------------------------------------------------------
+
+BRAINSTORM_CASES = {
+    "success": ({}, "wave-check: ok 2"),
+    "partial": (
+        {"status": "partial"},
+        "wave-check: warn 2 W-SKC-BRAINSTORM-PARTIAL {run}/brainstorm",
+    ),
+    "failed": ({"status": "failed", "reason": "no proposal converged"}, "failed"),
+    "dry-run": ({"status": "dry-run"}, "dry-run"),
+    "no-merged-requirements": ({"merged": False}, "no_merged_requirements"),
+    "no-contract": ({"contract": False, "merged": False}, "no_contract"),
+}
+
+
+@pytest.mark.parametrize("status", list(BRAINSTORM_CASES))
+def test_wave2_brainstorm_status(make, status):
+    kw, expect = BRAINSTORM_CASES[status]
+    rep = make(wave=2)
+    res = rep.do_wave(2, **kw)
+    check = rep.last("wave-check")
+    if status in ("success", "partial"):
+        assert res is None and check.code == 0
+        assert check.line == expect.format(run=rep.run), check.stdout
+        assert rep.next().wave == 3
+        return
+    # a failed call: refused, and next names the retry folder
+    assert res is check
+    refusal(check, "wave-check", f"2 E-SKC-STEP-FAILED {expect}")
+    if status == "failed":
+        assert "reason=no proposal converged" in check.line
+    assert rep.say("next").line == f"next: 2 {rep.run}/brainstorm-2"
+
+
+WORKFLOW_CASES = {
+    "success": ({}, "wave-check: ok 4"),
+    "reflect-partial": ({"reflect": "partial"}, "reflect_status=partial"),
+    "reflect-failed": ({"reflect": "failed"}, "reflect_status=failed"),
+    "reflect-skipped": ({"reflect": "skipped"}, "reflect_status=skipped"),
+    "review-verdict-fail": ({"verdict": "FAIL"}, "review_fail"),
+    "package-status-failed": ({"status": "failed"}, "package_status_failed"),
+    "outer-status-partial": ({"worker_status": "partial"}, "worker_partial"),
+}
+
+
+@pytest.mark.parametrize("case", list(WORKFLOW_CASES))
+def test_wave4_review_verdict_and_reflect_status(make, case):
+    kw, expect = WORKFLOW_CASES[case]
+    rep = make(wave=4)
+    res = rep.do_wave(4, **kw)
+    check = rep.last("wave-check")
+    if case == "success":
+        assert res is None and check.line == expect
+        return
+    if case.startswith("reflect-"):
+        # the advisory review: a warning, the wave is finished
+        assert res is None and check.code == 0
+        assert check.line.startswith(
+            "wave-check: warn 4 W-SKC-REVIEW-SKIPPED " + expect
+        ), check.stdout
+        assert rep.next().wave == 5
+        return
+    # the binding results: refused, and the retry goes into the next free folder
+    assert res is check
+    refusal(check, "wave-check", f"4 E-SKC-STEP-FAILED {expect}")
+    assert rep.say("next").line == f"next: 4 {rep.run}/workflow-2"
+
+
+LEDGER_CASES = {
+    "all-complete-final-pass-in-done": ({}, "wave-check: ok 5"),
+    "archive-failed-in-to-do": (
+        {"archive": "failed"},
+        "wave-check: warn 5 W-SKC-ARCHIVE-BLOCKED package=to-do",
+    ),
+    "final-issues": ({"final": "issues", "archive": None}, "final_issues"),
+    "stale-final": ({"stale": True, "archive": None}, "stale_final"),
+    "no-final": ({"final": None, "archive": None}, "no_final"),
+    "one-task-not-complete": (
+        {"midtask": True, "final": None, "archive": None},
+        "task_not_complete T2=none",
+    ),
+}
+
+
+@pytest.mark.parametrize("case", list(LEDGER_CASES))
+def test_wave5_final_review_and_archive(make, case):
+    kw, expect = LEDGER_CASES[case]
+    rep = make(wave=5)
+    res = rep.do_wave(5, **kw)
+    check = rep.last("wave-check")
+    after = rep.path(f"{rep.run}/after-build.txt")
+    if expect.startswith("wave-check:"):
+        assert res is None and check.line == expect, check.stdout
+        assert after.exists()  # the finished build's record
+        return
+    # a build that is not finished: refused, and snapshot --at after-build is not written
+    assert res is check
+    refusal(check, "wave-check", f"5 E-SKC-STEP-FAILED {expect}")
+    assert not after.exists()
+    assert rep.say("next").line == "next: 5 -"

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
