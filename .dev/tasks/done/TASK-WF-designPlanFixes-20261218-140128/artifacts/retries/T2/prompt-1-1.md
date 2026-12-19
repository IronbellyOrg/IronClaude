8c92e17f2ab957c278c215947c32ba6d6de3d085
Review one task for spec compliance.

Task brief: ## Task 2: Add the three settings rows to the skill parameter table with the test changes they force

Depends on: Task 1

Edit `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` (section 4.1, "Shared skill parameters", lines 51 to 55): add three rows after `DOCS_DRIFT`: `CODER_REPO` (default `IronbellyOrg/Coder`, the Coder repository that holds the staging template workflow; the command option `--coder-repo` replaces it), `CODER_WORKFLOW` (default `coder-staging-template.yml`; replaced by `--coder-workflow`) and `CODER_REF` (default `main`, the branch of `CODER_REPO` the workflow runs from; no option). This is the one place that holds the defaults.

Make the test changes these rows force, in this task, in `tests/skills/test_release_testing_protocol.py`: add `CODER_REPO`, `CODER_WORKFLOW` and `CODER_REF` to `NOT_OUTPUT` (lines 81 to 93) with a comment that they are parameter names like `DOCS_DRIFT`, because the line-word tests (lines 991 to 1019) treat every backticked all-capital word outside that set as a word a script prints; change `test_no_file_of_the_skill_types_a_branch_name` (lines 623 to 627) to cut exactly the `CODER_REF` table row out of `SKILL.md` before it scans, and add a check that the row is the only place the word `main` occurs in the skill folder and that the cut row holds nothing but the parameter. Add to `tests/skills/test_release_testing_build_template.py` the test of design test 3 that needs no script: read the three defaults from the parameter table of `SKILL.md` and assert that they are `IronbellyOrg/Coder`, `coder-staging-template.yml` and `main`, and that each default appears in the skill folder as a table cell only, nowhere else.

Acceptance criteria:
- The new and changed tests fail before the `SKILL.md` edit (output in `./artifacts/t2-red.log`) and `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_build_template.py -q` passes after it, in full.
- `grep -nw main` over the skill folder finds exactly one place, the `CODER_REF` row of `SKILL.md`.
- The parameter-table tests near protocol-test line 1531 (the `DOCS_DRIFT` row and the Wave 4 order) still pass with three more rows.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:55

AC ids (in source order):
T2.AC1: The new and changed tests fail before the `SKILL.md` edit (output in `./artifacts/t2-red.log`) and `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_build_template.py -q` passes after it, in full.
T2.AC2: `grep -nw main` over the skill folder finds exactly one place, the `CODER_REF` row of `SKILL.md`.
T2.AC3: The parameter-table tests near protocol-test line 1531 (the `DOCS_DRIFT` row and the Wave 4 order) still pass with three more rows.
T2.AC4: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:55
Global constraints: ## Constraints
- Section numbers below ("section 3.5", "section 7") mean the headings of `./source.md`. Section 10 of the source is the list of findings of the first plan review; every item in it is carried out in the task named for it below.
- Tests come first: for every behavior, write the test, run it, save the failing run output to the `./artifacts/` file the task names, then make it pass. An acceptance bullet names the test file and the tests it needs; it never requires a test that a later task writes.
- Python is run with `uv run` only. No task dispatches a live workflow: every test uses the fake `gh` of `tests/skills/release_testing_fakes.py` (`FakeGh`, `ScratchRepo`) and reads only tracked files.
- `src/superclaude/` is the source of truth. After the edits run `make sync-dev` so the ignored development copies match; the generated development copies under the ignored `.claude/` folder are never staged or committed.
- Plain English in every text file this plan edits, with no em dash and no en dash (the skill tests check this). The skill and the command never print a command for a person to run.
- `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, `templates/` and `refs/result.md` of the release-testing skill, `src/superclaude/cli/install_skill.py` and `docs/developer-guide/release-pipeline.md` are not edited. No file of the Coder repository is touched. `.dev/issues/` is never committed.
- Skill folder in this plan: `src/superclaude/skills/sc-release-testing-protocol/` (written "skill folder"; script paths are `scripts/...` inside it). The protocol test is `tests/skills/test_release_testing_protocol.py`; the command test is `tests/commands/test_release_testing_command.py`; the new test file is `tests/skills/test_release_testing_build_template.py`.
Start sha: 8c92e17f2ab957c278c215947c32ba6d6de3d085
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
index 4109c3311..8e09dd913 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -53,6 +53,9 @@ The command (`~/.claude/commands/sc/release-testing.md`) has validated the argum
 | Name | Default | Meaning |
 |---|---|---|
 | `DOCS_DRIFT` | `/sc:post-release drift --manifest docs/testing/vX.Y.Z/post-release-manifest.json --head <40-hex>` | The read-only command that Wave 4 runs through the Skill tool before the go question. `<40-hex>` and `X.Y.Z` come from the `head=` and `version=` of the `BUILD` line of `record.sh build`. |
+| `CODER_REPO` | `IronbellyOrg/Coder` | The Coder repository that holds the staging template workflow. The command option `--coder-repo` replaces it for one run. |
+| `CODER_WORKFLOW` | `coder-staging-template.yml` | The workflow file of `CODER_REPO` that builds the Coder test template. The command option `--coder-workflow` replaces it for one run. |
+| `CODER_REF` | `main` | The branch of `CODER_REPO` that the workflow runs from. It has no command option. |
 
 ## Waves
 
diff --git a/tests/skills/test_release_testing_build_template.py b/tests/skills/test_release_testing_build_template.py
deleted file mode 100644
index ca231eb31..000000000
--- a/tests/skills/test_release_testing_build_template.py
+++ /dev/null
@@ -1,179 +0,0 @@
-"""Tests for ``scripts/build-template.sh`` of the sc-release-testing-protocol skill.
-
-The script starts the Coder test template build for a promoted commit and reads the run
-back. Every test here uses the fake ``gh`` of ``tests/skills/release_testing_fakes.py`` and
-reads only tracked files: no workflow is ever dispatched and nothing touches the network.
-
-This file grows with the plan tasks: Task 1 (the three Coder flags and the repeat guard of
-``parse_flags``), Task 2 (the defaults in the skill parameter table), Task 3 (the argument
-rules of the script), then the look-first scan, the dispatch and the guard tests.
-"""
-
-from __future__ import annotations
-
-import subprocess
-from pathlib import Path
-
-import pytest
-
-from tests.skills.release_testing_fakes import BASH
-
-REPO_ROOT = Path(__file__).resolve().parents[2]
-SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-release-testing-protocol"
-SCRIPTS_DIR = SKILL_DIR / "scripts"
-COMMON = SCRIPTS_DIR / "common.sh"
-
-pytestmark = pytest.mark.skipif(BASH is None, reason="bash is needed to run the scripts")
-
-ALLOWED = "commit coder-repo coder-workflow coder-ref"
-GOOD_COMMIT = "0123456789abcdef0123456789abcdef01234567"
-
-
-def sh(body: str) -> subprocess.CompletedProcess[str]:
-    """Run ``body`` in a bash that has sourced ``common.sh`` (its path is ``$1``)."""
-    prelude = '. "$1"; USAGE_LINES=("usage: test-script run"); SUBCMD=run; '
-    return subprocess.run(
-        [str(BASH), "-c", prelude + body, "sh", str(COMMON)],
-        text=True,
-        capture_output=True,
-        stdin=subprocess.DEVNULL,
-        timeout=60,
-    )
-
-
-def parse(*args: str, allowed: str = ALLOWED, no_repeat: bool = False):
-    """Call ``parse_flags`` and print the three Coder values and the commit."""
-    setup = "NO_REPEAT=1; " if no_repeat else ""
-    quoted = " ".join("'" + a.replace("'", "'\\''") + "'" for a in args)
-    return sh(
-        f"{setup}parse_flags '{allowed}' {quoted}; "
-        'printf "%s|%s|%s|%s\\n" "$COMMIT" "$CODER_REPO_ARG" "$CODER_WORKFLOW_ARG" "$CODER_REF_ARG"'
-    )
-
-
-def refused(res: subprocess.CompletedProcess[str], text: str) -> None:
-    assert res.returncode == 2, (res.stdout, res.stderr)
-    assert res.stdout == ""
-    assert text in res.stderr, res.stderr
-    assert "usage: test-script run" in res.stderr
-
-
-# ---------------------------------------------------------------------------
-# Task 1: the three Coder flags of parse_flags
-# ---------------------------------------------------------------------------
-
-
-def test_each_coder_flag_accepts_a_good_value_and_stores_it() -> None:
-    res = parse(
-        "--commit",
-        GOOD_COMMIT,
-        "--coder-repo",
-        "acme/tools.v2",
-        "--coder-workflow",
-        "build-it.yaml",
-        "--coder-ref",
-        "stage/ref-1",
-    )
-    assert res.returncode == 0, res.stderr
-    assert res.stdout == f"{GOOD_COMMIT}|acme/tools.v2|build-it.yaml|stage/ref-1\n"
-    yml = parse("--coder-workflow", "one.two_three-4.yml")
-    assert yml.returncode == 0 and yml.stdout.split("|")[2] == "one.two_three-4.yml"
-
-
-@pytest.mark.parametrize(
-    "repo",
-    ["acme", "acme/", "/tools", "acme/too/many", "ac me/tools", "acme/tools;x", "a b/c"],
-)
-def test_a_malformed_coder_repo_is_refused(repo: str) -> None:
-    refused(parse("--coder-repo", repo), "--coder-repo needs owner/repo")
-
-
-@pytest.mark.parametrize(
-    "workflow",
-    ["a/b.yml", "build", "build.yml.txt", "build.json", ".yml", "-x.yml", "a b.yml", "x.yml;y"],
-)
-def test_a_malformed_coder_workflow_is_refused(workflow: str) -> None:
-    refused(parse("--coder-workflow", workflow), "--coder-workflow needs a workflow file name")
-
-
-@pytest.mark.parametrize("ref", ["a..b", "..", "-x", "a b", "a;b", "a~1"])
-def test_a_malformed_coder_ref_is_refused(ref: str) -> None:
-    refused(parse("--coder-ref", ref), "the value of --coder-ref is not a branch name")
-
-
-@pytest.mark.parametrize(
-    ("flag", "value", "message"),
-    [
-        # each value is valid except for its leading dash, so only the dash can refuse it
-        ("--coder-repo", "-acme/tools", "--coder-repo needs owner/repo"),
-        ("--coder-workflow", "-build.yml", "--coder-workflow needs a workflow file name"),
-        ("--coder-ref", "-stage", "the value of --coder-ref is not a branch name"),
-        # an option-shaped value
-        ("--coder-repo", "--commit", "--coder-repo needs owner/repo"),
-        ("--coder-workflow", "--commit", "--coder-workflow needs a workflow file name"),
-        ("--coder-ref", "--commit", "the value of --coder-ref is not a branch name"),
-    ],
-)
-def test_a_value_that_starts_with_a_dash_is_refused_for_each_coder_flag(
-    flag: str, value: str, message: str
-) -> None:
-    refused(parse(flag, value), message)
-
-
-def test_the_upstream_project_is_refused_as_coder_repo_in_any_letter_case() -> None:
-    for value in (
-        "superclaude-org/superclaude_framework",
-        "SuperClaude-Org/SuperClaude_Framework",
-        "SUPERCLAUDE-ORG/SUPERCLAUDE_FRAMEWORK",
-        "superClaude-org/superclaude_Framework",
-    ):
-        refused(parse("--coder-repo", value), "--coder-repo is the public upstream project")
-
-
-def test_a_repeated_flag_is_refused_only_when_no_repeat_is_on() -> None:
-    twice = ("--coder-ref", "one", "--coder-ref", "two")
-    refused(parse(*twice, no_repeat=True), "--coder-ref is given twice")
-    kept = parse(*twice)
-    assert kept.returncode == 0, kept.stderr
-    assert kept.stdout.split("|")[3] == "two\n"
-    # every flag of the list counts, not only the new ones
-    refused(parse("--commit", GOOD_COMMIT, "--commit", GOOD_COMMIT, no_repeat=True), "--commit is given twice")
-    # with the guard off an old flag keeps its behaviour too: the last value wins
-    old = sh(
-        "parse_flags 'development coder-ref' --development a --coder-ref x --development b; "
-        'printf "%s %s\\n" "$DEV" "$CODER_REF_ARG"'
-    )
-    assert old.returncode == 0, old.stderr
-    assert old.stdout == "b x\n"
-
-
-def test_the_seen_list_is_reset_at_the_start_of_every_call() -> None:
-    res = sh(
-        "NO_REPEAT=1; "
-        "parse_flags 'coder-ref coder-repo' --coder-ref one --coder-repo acme/tools; "
-        "parse_flags 'coder-ref coder-repo' --coder-ref two --coder-repo acme/other; "
-        'printf "%s %s\\n" "$CODER_REF_ARG" "$CODER_REPO_ARG"'
-    )
-    assert res.returncode == 0, res.stderr
-    assert res.stdout == "two acme/other\n"
-
-
-def test_names_not_in_the_allowed_list_are_refused_as_unknown_options() -> None:
-    for flag, value in (
-        ("--coder-repo", "acme/tools"),
-        ("--coder-workflow", "build.yml"),
-        ("--coder-ref", "stage"),
-    ):
-        refused(parse(flag, value, allowed="commit parent pr"), f"{flag} is not an option of run")
-
-
-def test_need_set_knows_the_three_coder_names() -> None:
-    for name, flag, value in (
-        ("coder-repo", "--coder-repo", "acme/tools"),
-        ("coder-workflow", "--coder-workflow", "build.yml"),
-        ("coder-ref", "--coder-ref", "stage"),
-    ):
-        refused(sh(f"need_set {name}"), f"missing --{name}")
-        ok = sh(f"parse_flags '{ALLOWED}' {flag} {value}; need_set {name}; echo fine")
-        assert ok.returncode == 0 and ok.stdout == "fine\n", (name, ok.stderr)
-
diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index a5897f495..2be64b814 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -92,6 +92,11 @@ NOT_OUTPUT = {
     # A parameter name and a line of the post-release helper, not of this skill's scripts.
     "DOCS_DRIFT",
     "DRIFT_UNKNOWN",
+    # Parameter names of the same table, like DOCS_DRIFT: the Coder repository, the workflow
+    # file and the branch the template build uses. No script prints them.
+    "CODER_REPO",
+    "CODER_WORKFLOW",
+    "CODER_REF",
     # Lines of the repository script scripts/release_prep.py that step 0 of Wave 1 runs.
     "PREP_PR_MERGED",
     "PREP_PR_OPEN",
@@ -620,11 +625,55 @@ def test_every_row_id_named_exists_in_the_catalogue() -> None:
     assert expand_ids(listed.group(1)) == ids
 
 
+def without_coder_ref_row(path: Path) -> str:
+    """The text of a skill file, with the one ``CODER_REF`` row of the parameter table cut out.
+
+    The row names the branch of the Coder repository (a default of the skill, not a branch of
+    the repository under test), so it is the one place a branch name may be typed.
+    """
+    text = read(path)
+    if path != SKILL_MD:
+        return text
+    return "\n".join(
+        ln for ln in text.splitlines() if not ln.startswith("| `CODER_REF` |")
+    )
+
+
 def test_no_file_of_the_skill_types_a_branch_name() -> None:
     # The names are joined from parts so that this file types none of them either.
     names = "|".join(("integr" + "ation", "mas" + "ter", "ma" + "in"))
+    # the cut must cut something: exactly one CODER_REF row is in the file
+    assert read(SKILL_MD).count("\n| `CODER_REF` |") == 1
+    assert without_coder_ref_row(SKILL_MD) != read(SKILL_MD)
     for path in skill_files():
-        assert re.findall(rf"\b(?:{names})\b", read(path)) == [], rel(path)
+        assert re.findall(rf"\b(?:{names})\b", without_coder_ref_row(path)) == [], rel(
+            path
+        )
+
+
+def test_the_coder_ref_row_is_the_one_place_the_skill_names_the_main_branch() -> None:
+    word = "ma" + "in"
+    other_names = ("integr" + "ation", "mas" + "ter")
+    hits = [
+        (rel(p), ln)
+        for p in skill_files()
+        for ln in read(p).splitlines()
+        if re.search(rf"\b{word}\b", ln)
+    ]
+    assert len(hits) == 1, hits
+    path, line = hits[0]
+    assert path == "SKILL.md" and line.startswith("| `CODER_REF` |"), hits
+    cells = [c.strip() for c in line.strip("|").split("|")]
+    assert cells[0] == "`CODER_REF`" and cells[1] == f"`{word}`", cells
+    # the row holds the parameter and its meaning, nothing else that names a branch
+    assert not any(re.search(rf"\b{n}\b", line) for n in other_names), line
+
+
+def test_the_coder_parameter_names_are_table_rows_and_not_script_output() -> None:
+    names = {r[0].strip("`") for r in table_rows(read(SKILL_MD), "Shared skill parameters")}
+    coder = {"CODER_REPO", "CODER_WORKFLOW", "CODER_REF"}
+    assert coder <= names, names
+    assert coder <= NOT_OUTPUT
 
 
 def test_no_dash_characters_and_no_bypass_flag_in_the_text_or_this_test() -> None:


Codegraph context
index_state: fresh
checked_at: 2026-12-18T14:07:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed text (Q2b, Grep on the floor: markdown and test code; context only, not in the touched set):
- The "Shared skill parameters" table of SKILL.md is read by test_docs_drift_is_a_parameter_outside_the_waves_and_wave_4_runs_it_before_go_or_no_go and by the line-word tests (they treat backticked all-capital words not in NOT_OUTPUT as words a script prints).
- tests/skills/test_release_testing_command.py and the other release-testing test files read SKILL.md; the acceptance run of the protocol and build-template test files is in artifacts/t2-green.log.
- The word main may appear in the skill folder only in the CODER_REF row (test_no_file_of_the_skill_types_a_branch_name and the new test).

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
