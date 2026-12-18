fa39b222e6d79f99aadbeb89aefc557556ba8b13
Review one task for spec compliance.

Task brief: ## Task 1: Add the three Coder flags and the repeat guard to `parse_flags`

Edit `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh` (sections 3.2 and 3.3). In `parse_flags` (line 84) add the flags `--coder-repo`, `--coder-workflow` and `--coder-ref` to the closed list of known flags (line 89), each checked through `usage_error`: `--coder-repo` must match `^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$` and must not equal `$UPSTREAM` (line 52) in any letter case; `--coder-workflow` must match `^[A-Za-z0-9][A-Za-z0-9._-]*\.ya?ml$`; `--coder-ref` follows the branch-name rule of line 102 (`^[A-Za-z0-9._/-]+$`, no leading dash, no `..`). Store the values in new variables `CODER_REPO_ARG`, `CODER_WORKFLOW_ARG` and `CODER_REF_ARG` declared in the State block, and teach `need_set` (line 156) the names `coder-repo`, `coder-workflow` and `coder-ref`. Add a variable `NO_REPEAT` (default empty) and a string of the flag names already seen that `parse_flags` resets at the start of every call; when `NO_REPEAT` is `1` and a name comes a second time, call `usage_error "<flag> is given twice"`. With `NO_REPEAT` empty the behavior stays as today (last value wins). `common.sh` gains no `jq` check (it already uses `jq`).

Create `tests/skills/test_release_testing_build_template.py` with its first cases. They source `common.sh` in a bash subprocess and call `parse_flags` and `need_set` directly: each new flag accepts a good value and stores it; each refuses a malformed value (a repo without a slash, a workflow with a slash or without `.yml` or `.yaml`, a ref with `..`, a value that starts with a dash); `--coder-repo superclaude-org/superclaude_framework` is refused in lower, upper and mixed case; a repeated flag is refused when `NO_REPEAT=1` and the last value is kept when it is not set; one shell calls `parse_flags` twice in a row with `NO_REPEAT=1` and the same flag in each call and neither call is refused (the seen list is reset); a call whose allowed-names string does not list the new names refuses them as unknown, as the existing scripts' calls do.

Moving lines in `common.sh` moves the three line numbers `common.sh:239`, `:243`, `:249` that `docs/testing/release/a6-baseline.md` lists on lines 27 to 29. Run `uv run pytest tests/skills/test_release_testing_baselines.py -q`, let it name the new numbers, and edit those three lines of `docs/testing/release/a6-baseline.md`.

Acceptance criteria:
- The new tests in `tests/skills/test_release_testing_build_template.py` fail before the `common.sh` edit (output saved to `./artifacts/t1-red.log`) and pass after it.
- `uv run pytest tests/skills/test_release_testing_promote.py tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_record.py tests/skills/test_release_testing_baselines.py -q` passes: the existing callers `promote.sh` (lines 230, 534, 573), `file-tests.sh` (lines 372, 659, 824) and `record.sh` (lines 445, 830, 878, 966) pass their own allowed-names lists, so the new names are not options of any of their subcommands.
- `docs/testing/release/a6-baseline.md` lists the new `common.sh` line numbers; `test_a6_baseline_lists_only_existing_files_and_lines` passes.
- `common.sh` has no new line that checks for `jq` and no new `REFUSE` line.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:84

AC ids (in source order):
T1.AC1: The new tests in `tests/skills/test_release_testing_build_template.py` fail before the `common.sh` edit (output saved to `./artifacts/t1-red.log`) and pass after it.
T1.AC2: `uv run pytest tests/skills/test_release_testing_promote.py tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_record.py tests/skills/test_release_testing_baselines.py -q` passes: the existing callers `promote.sh` (lines 230, 534, 573), `file-tests.sh` (lines 372, 659, 824) and `record.sh` (lines 445, 830, 878, 966) pass their own allowed-names lists, so the new names are not options of any of their subcommands.
T1.AC3: `docs/testing/release/a6-baseline.md` lists the new `common.sh` line numbers; `test_a6_baseline_lists_only_existing_files_and_lines` passes.
T1.AC4: `common.sh` has no new line that checks for `jq` and no new `REFUSE` line.
T1.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:84
Global constraints: ## Constraints
- Section numbers below ("section 3.5", "section 7") mean the headings of `./source.md`. Section 10 of the source is the list of findings of the first plan review; every item in it is carried out in the task named for it below.
- Tests come first: for every behavior, write the test, run it, save the failing run output to the `./artifacts/` file the task names, then make it pass. An acceptance bullet names the test file and the tests it needs; it never requires a test that a later task writes.
- Python is run with `uv run` only. No task dispatches a live workflow: every test uses the fake `gh` of `tests/skills/release_testing_fakes.py` (`FakeGh`, `ScratchRepo`) and reads only tracked files.
- `src/superclaude/` is the source of truth. After the edits run `make sync-dev` so the ignored development copies match; the generated development copies under the ignored `.claude/` folder are never staged or committed.
- Plain English in every text file this plan edits, with no em dash and no en dash (the skill tests check this). The skill and the command never print a command for a person to run.
- `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, `templates/` and `refs/result.md` of the release-testing skill, `src/superclaude/cli/install_skill.py` and `docs/developer-guide/release-pipeline.md` are not edited. No file of the Coder repository is touched. `.dev/issues/` is never committed.
- Skill folder in this plan: `src/superclaude/skills/sc-release-testing-protocol/` (written "skill folder"; script paths are `scripts/...` inside it). The protocol test is `tests/skills/test_release_testing_protocol.py`; the command test is `tests/commands/test_release_testing_command.py`; the new test file is `tests/skills/test_release_testing_build_template.py`.
Start sha: fa39b222e6d79f99aadbeb89aefc557556ba8b13
Diff against the start snapshot: diff --git a/docs/testing/release/a6-baseline.md b/docs/testing/release/a6-baseline.md
index aaccb7db9..bb9fc3788 100644
--- a/docs/testing/release/a6-baseline.md
+++ b/docs/testing/release/a6-baseline.md
@@ -24,9 +24,9 @@ src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:121
 src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:669
 src/superclaude/skills/sc-issue-protocol/refs/prepare.md:48
 src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:72
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:239
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:243
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:249
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:266
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:270
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:276
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:172
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:515
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:617
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
index 07a82c2eb..39ca904f0 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
@@ -37,6 +37,11 @@ DECISION=""
 FOLLOW_ARG=""
 REPO_ARG=""
 HEAD_ARG=""
+CODER_REPO_ARG=""
+CODER_WORKFLOW_ARG=""
+CODER_REF_ARG=""
+NO_REPEAT=""    # a script sets 1 to make parse_flags refuse a flag given twice (default: last value wins)
+SEEN_FLAGS=""   # the flag names parse_flags has seen in the current call
 USAGE_LINES=()
 
 # Set by origin_repo, find_candidates, make_work and read_subs.
@@ -84,9 +89,10 @@ refuse() {
 parse_flags() {
     local allowed=" $1 " name value
     shift
+    SEEN_FLAGS=" "
     while [ $# -gt 0 ]; do
         case "$1" in
-            --development | --staging | --release | --commit | --parent | --pr | --team | --assignees | --row | --file | --decision | --repo | --head | --follow-up) ;;
+            --development | --staging | --release | --commit | --parent | --pr | --team | --assignees | --row | --file | --decision | --repo | --head | --follow-up | --coder-repo | --coder-workflow | --coder-ref) ;;
             *) usage_error "unknown argument: $1" ;;
         esac
         name=${1#--}
@@ -94,11 +100,17 @@ parse_flags() {
             *" $name "*) ;;
             *) usage_error "$1 is not an option of $SUBCMD" ;;
         esac
+        if [ "$NO_REPEAT" = 1 ]; then
+            case "$SEEN_FLAGS" in
+                *" $name "*) usage_error "$1 is given twice" ;;
+            esac
+            SEEN_FLAGS="$SEEN_FLAGS$name "
+        fi
         [ $# -ge 2 ] || usage_error "$1 needs a value"
         value=$2
         [ -n "$value" ] || usage_error "$1 needs a value"
         case "$name" in
-            development | staging | release)
+            development | staging | release | coder-ref)
                 [[ "$value" =~ ^[A-Za-z0-9._/-]+$ ]] && [[ "$value" != -* ]] && [[ "$value" != *..* ]] ||
                     usage_error "the value of $1 is not a branch name"
                 ;;
@@ -128,6 +140,15 @@ parse_flags() {
             repo)
                 [[ "$value" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] || usage_error "--repo needs owner/repo"
                 ;;
+            coder-repo)
+                [[ "$value" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ && "$value" != -* ]] || usage_error "--coder-repo needs owner/repo"
+                [ "${value,,}" != "$UPSTREAM" ] ||
+                    usage_error "--coder-repo is the public upstream project ($UPSTREAM); this skill never reads or writes there"
+                ;;
+            coder-workflow)
+                [[ "$value" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*\.ya?ml$ ]] ||
+                    usage_error "--coder-workflow needs a workflow file name (ending .yml or .yaml)"
+                ;;
             head)
                 [[ "$value" =~ ^[0-9a-f]{40}$ ]] || usage_error "--head needs a 40-digit lowercase hex commit sha"
                 ;;
@@ -147,6 +168,9 @@ parse_flags() {
             repo) REPO_ARG=$value ;;
             head) HEAD_ARG=$value ;;
             follow-up) FOLLOW_ARG=$value ;;
+            coder-repo) CODER_REPO_ARG=$value ;;
+            coder-workflow) CODER_WORKFLOW_ARG=$value ;;
+            coder-ref) CODER_REF_ARG=$value ;;
         esac
         shift 2
     done
@@ -163,6 +187,9 @@ need_set() {
             commit) v=$COMMIT ;;
             parent) v=$PARENT_ARG ;;
             pr) v=$PR ;;
+            coder-repo) v=$CODER_REPO_ARG ;;
+            coder-workflow) v=$CODER_WORKFLOW_ARG ;;
+            coder-ref) v=$CODER_REF_ARG ;;
             *) v="" ;;
         esac
         [ -n "$v" ] || usage_error "missing --$n"
diff --git a/tests/skills/test_release_testing_build_template.py b/tests/skills/test_release_testing_build_template.py
new file mode 100644
index 000000000..ca231eb31
--- /dev/null
+++ b/tests/skills/test_release_testing_build_template.py
@@ -0,0 +1,179 @@
+"""Tests for ``scripts/build-template.sh`` of the sc-release-testing-protocol skill.
+
+The script starts the Coder test template build for a promoted commit and reads the run
+back. Every test here uses the fake ``gh`` of ``tests/skills/release_testing_fakes.py`` and
+reads only tracked files: no workflow is ever dispatched and nothing touches the network.
+
+This file grows with the plan tasks: Task 1 (the three Coder flags and the repeat guard of
+``parse_flags``), Task 2 (the defaults in the skill parameter table), Task 3 (the argument
+rules of the script), then the look-first scan, the dispatch and the guard tests.
+"""
+
+from __future__ import annotations
+
+import subprocess
+from pathlib import Path
+
+import pytest
+
+from tests.skills.release_testing_fakes import BASH
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-release-testing-protocol"
+SCRIPTS_DIR = SKILL_DIR / "scripts"
+COMMON = SCRIPTS_DIR / "common.sh"
+
+pytestmark = pytest.mark.skipif(BASH is None, reason="bash is needed to run the scripts")
+
+ALLOWED = "commit coder-repo coder-workflow coder-ref"
+GOOD_COMMIT = "0123456789abcdef0123456789abcdef01234567"
+
+
+def sh(body: str) -> subprocess.CompletedProcess[str]:
+    """Run ``body`` in a bash that has sourced ``common.sh`` (its path is ``$1``)."""
+    prelude = '. "$1"; USAGE_LINES=("usage: test-script run"); SUBCMD=run; '
+    return subprocess.run(
+        [str(BASH), "-c", prelude + body, "sh", str(COMMON)],
+        text=True,
+        capture_output=True,
+        stdin=subprocess.DEVNULL,
+        timeout=60,
+    )
+
+
+def parse(*args: str, allowed: str = ALLOWED, no_repeat: bool = False):
+    """Call ``parse_flags`` and print the three Coder values and the commit."""
+    setup = "NO_REPEAT=1; " if no_repeat else ""
+    quoted = " ".join("'" + a.replace("'", "'\\''") + "'" for a in args)
+    return sh(
+        f"{setup}parse_flags '{allowed}' {quoted}; "
+        'printf "%s|%s|%s|%s\\n" "$COMMIT" "$CODER_REPO_ARG" "$CODER_WORKFLOW_ARG" "$CODER_REF_ARG"'
+    )
+
+
+def refused(res: subprocess.CompletedProcess[str], text: str) -> None:
+    assert res.returncode == 2, (res.stdout, res.stderr)
+    assert res.stdout == ""
+    assert text in res.stderr, res.stderr
+    assert "usage: test-script run" in res.stderr
+
+
+# ---------------------------------------------------------------------------
+# Task 1: the three Coder flags of parse_flags
+# ---------------------------------------------------------------------------
+
+
+def test_each_coder_flag_accepts_a_good_value_and_stores_it() -> None:
+    res = parse(
+        "--commit",
+        GOOD_COMMIT,
+        "--coder-repo",
+        "acme/tools.v2",
+        "--coder-workflow",
+        "build-it.yaml",
+        "--coder-ref",
+        "stage/ref-1",
+    )
+    assert res.returncode == 0, res.stderr
+    assert res.stdout == f"{GOOD_COMMIT}|acme/tools.v2|build-it.yaml|stage/ref-1\n"
+    yml = parse("--coder-workflow", "one.two_three-4.yml")
+    assert yml.returncode == 0 and yml.stdout.split("|")[2] == "one.two_three-4.yml"
+
+
+@pytest.mark.parametrize(
+    "repo",
+    ["acme", "acme/", "/tools", "acme/too/many", "ac me/tools", "acme/tools;x", "a b/c"],
+)
+def test_a_malformed_coder_repo_is_refused(repo: str) -> None:
+    refused(parse("--coder-repo", repo), "--coder-repo needs owner/repo")
+
+
+@pytest.mark.parametrize(
+    "workflow",
+    ["a/b.yml", "build", "build.yml.txt", "build.json", ".yml", "-x.yml", "a b.yml", "x.yml;y"],
+)
+def test_a_malformed_coder_workflow_is_refused(workflow: str) -> None:
+    refused(parse("--coder-workflow", workflow), "--coder-workflow needs a workflow file name")
+
+
+@pytest.mark.parametrize("ref", ["a..b", "..", "-x", "a b", "a;b", "a~1"])
+def test_a_malformed_coder_ref_is_refused(ref: str) -> None:
+    refused(parse("--coder-ref", ref), "the value of --coder-ref is not a branch name")
+
+
+@pytest.mark.parametrize(
+    ("flag", "value", "message"),
+    [
+        # each value is valid except for its leading dash, so only the dash can refuse it
+        ("--coder-repo", "-acme/tools", "--coder-repo needs owner/repo"),
+        ("--coder-workflow", "-build.yml", "--coder-workflow needs a workflow file name"),
+        ("--coder-ref", "-stage", "the value of --coder-ref is not a branch name"),
+        # an option-shaped value
+        ("--coder-repo", "--commit", "--coder-repo needs owner/repo"),
+        ("--coder-workflow", "--commit", "--coder-workflow needs a workflow file name"),
+        ("--coder-ref", "--commit", "the value of --coder-ref is not a branch name"),
+    ],
+)
+def test_a_value_that_starts_with_a_dash_is_refused_for_each_coder_flag(
+    flag: str, value: str, message: str
+) -> None:
+    refused(parse(flag, value), message)
+
+
+def test_the_upstream_project_is_refused_as_coder_repo_in_any_letter_case() -> None:
+    for value in (
+        "superclaude-org/superclaude_framework",
+        "SuperClaude-Org/SuperClaude_Framework",
+        "SUPERCLAUDE-ORG/SUPERCLAUDE_FRAMEWORK",
+        "superClaude-org/superclaude_Framework",
+    ):
+        refused(parse("--coder-repo", value), "--coder-repo is the public upstream project")
+
+
+def test_a_repeated_flag_is_refused_only_when_no_repeat_is_on() -> None:
+    twice = ("--coder-ref", "one", "--coder-ref", "two")
+    refused(parse(*twice, no_repeat=True), "--coder-ref is given twice")
+    kept = parse(*twice)
+    assert kept.returncode == 0, kept.stderr
+    assert kept.stdout.split("|")[3] == "two\n"
+    # every flag of the list counts, not only the new ones
+    refused(parse("--commit", GOOD_COMMIT, "--commit", GOOD_COMMIT, no_repeat=True), "--commit is given twice")
+    # with the guard off an old flag keeps its behaviour too: the last value wins
+    old = sh(
+        "parse_flags 'development coder-ref' --development a --coder-ref x --development b; "
+        'printf "%s %s\\n" "$DEV" "$CODER_REF_ARG"'
+    )
+    assert old.returncode == 0, old.stderr
+    assert old.stdout == "b x\n"
+
+
+def test_the_seen_list_is_reset_at_the_start_of_every_call() -> None:
+    res = sh(
+        "NO_REPEAT=1; "
+        "parse_flags 'coder-ref coder-repo' --coder-ref one --coder-repo acme/tools; "
+        "parse_flags 'coder-ref coder-repo' --coder-ref two --coder-repo acme/other; "
+        'printf "%s %s\\n" "$CODER_REF_ARG" "$CODER_REPO_ARG"'
+    )
+    assert res.returncode == 0, res.stderr
+    assert res.stdout == "two acme/other\n"
+
+
+def test_names_not_in_the_allowed_list_are_refused_as_unknown_options() -> None:
+    for flag, value in (
+        ("--coder-repo", "acme/tools"),
+        ("--coder-workflow", "build.yml"),
+        ("--coder-ref", "stage"),
+    ):
+        refused(parse(flag, value, allowed="commit parent pr"), f"{flag} is not an option of run")
+
+
+def test_need_set_knows_the_three_coder_names() -> None:
+    for name, flag, value in (
+        ("coder-repo", "--coder-repo", "acme/tools"),
+        ("coder-workflow", "--coder-workflow", "build.yml"),
+        ("coder-ref", "--coder-ref", "stage"),
+    ):
+        refused(sh(f"need_set {name}"), f"missing --{name}")
+        ok = sh(f"parse_flags '{ALLOWED}' {flag} {value}; need_set {name}; echo fine")
+        assert ok.returncode == 0 and ok.stdout == "fine\n", (name, ok.stderr)
+


Codegraph context
index_state: fresh
checked_at: 2026-12-18T14:07:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (Q2b, Grep on the floor because the files are shell, which codegraph does not index; context only, not in the touched set):
- parse_flags callers: scripts/promote.sh:230,534,573 ; scripts/file-tests.sh:372,659,824 ; scripts/record.sh:445,830,878,966 (each passes its own allowed-names list; none lists a coder-* name).
- need_set callers: scripts/promote.sh, scripts/file-tests.sh, scripts/record.sh (unchanged behaviour for their names).
- docs/testing/release/a6-baseline.md lines 27-29 list common.sh line numbers that moved with this edit (updated in the diff).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
index 103b637df..39ca904f0 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
@@ -141,7 +141,7 @@ parse_flags() {
                 [[ "$value" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] || usage_error "--repo needs owner/repo"
                 ;;
             coder-repo)
-                [[ "$value" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] || usage_error "--coder-repo needs owner/repo"
+                [[ "$value" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ && "$value" != -* ]] || usage_error "--coder-repo needs owner/repo"
                 [ "${value,,}" != "$UPSTREAM" ] ||
                     usage_error "--coder-repo is the public upstream project ($UPSTREAM); this skill never reads or writes there"
                 ;;
--- a/tests/skills/test_release_testing_build_template.py
+++ b/tests/skills/test_release_testing_build_template.py
@@ -102,12 +102,22 @@
 
 
 @pytest.mark.parametrize(
-    "flag",
-    ["--coder-repo", "--coder-workflow", "--coder-ref"],
+    ("flag", "value", "message"),
+    [
+        # each value is valid except for its leading dash, so only the dash can refuse it
+        ("--coder-repo", "-acme/tools", "--coder-repo needs owner/repo"),
+        ("--coder-workflow", "-build.yml", "--coder-workflow needs a workflow file name"),
+        ("--coder-ref", "-stage", "the value of --coder-ref is not a branch name"),
+        # an option-shaped value
+        ("--coder-repo", "--commit", "--coder-repo needs owner/repo"),
+        ("--coder-workflow", "--commit", "--coder-workflow needs a workflow file name"),
+        ("--coder-ref", "--commit", "the value of --coder-ref is not a branch name"),
+    ],
 )
-def test_a_value_that_starts_with_a_dash_is_refused_for_each_coder_flag(flag: str) -> None:
-    res = parse(flag, "--commit")
-    assert res.returncode == 2 and res.stdout == "", (res.stdout, res.stderr)
+def test_a_value_that_starts_with_a_dash_is_refused_for_each_coder_flag(
+    flag: str, value: str, message: str
+) -> None:
+    refused(parse(flag, value), message)
 
 
 def test_the_upstream_project_is_refused_as_coder_repo_in_any_letter_case() -> None:
@@ -128,6 +138,13 @@
     assert kept.stdout.split("|")[3] == "two\n"
     # every flag of the list counts, not only the new ones
     refused(parse("--commit", GOOD_COMMIT, "--commit", GOOD_COMMIT, no_repeat=True), "--commit is given twice")
+    # with the guard off an old flag keeps its behaviour too: the last value wins
+    old = sh(
+        "parse_flags 'development coder-ref' --development a --coder-ref x --development b; "
+        'printf "%s %s\\n" "$DEV" "$CODER_REF_ARG"'
+    )
+    assert old.returncode == 0, old.stderr
+    assert old.stdout == "b x\n"
 
 
 def test_the_seen_list_is_reset_at_the_start_of_every_call() -> None:
@@ -160,19 +177,3 @@
         ok = sh(f"parse_flags '{ALLOWED}' {flag} {value}; need_set {name}; echo fine")
         assert ok.returncode == 0 and ok.stdout == "fine\n", (name, ok.stderr)
 
-
-def test_the_other_flags_and_scripts_keep_their_behaviour_without_no_repeat() -> None:
-    res = sh(
-        "parse_flags 'development commit' --development a --commit abc1234 --development b; "
-        'printf "%s %s\\n" "$DEV" "$COMMIT"'
-    )
-    assert res.returncode == 0, res.stderr
-    assert res.stdout == "b abc1234\n"
-
-
-def test_common_sh_gains_no_jq_check_and_no_refuse_line_for_the_new_flags() -> None:
-    text = COMMON.read_text(encoding="utf-8")
-    assert "command -v jq" not in text
-    assert "jq --version" not in text
-    new_block = text[text.index("parse_flags()") : text.index("need_set()")]
-    assert "refuse " not in new_block

Earlier blocking findings of this start (empty on the first review): F2.1 ac=T1.AC1 at=tests/skills/test_release_testing_build_template.py:108 anchor="The new tests in `tests/skills/test_release_testing_build_template.py` fail before the `common.sh` edit (output saved to `./artifacts/t1-red.log`) and pass after it." chk=y,n,n,n family=red-evidence fix=Make test_a_value_that_starts_with_a_dash_is_refused_for_each_coder_flag assert the flag-specific message through refused(...), then rerun the red run and re-save t1-red.log: the three dash-value cases pass at the start sha because unknown argument also exits 2 with empty stdout, so they do not show the new refusal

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
