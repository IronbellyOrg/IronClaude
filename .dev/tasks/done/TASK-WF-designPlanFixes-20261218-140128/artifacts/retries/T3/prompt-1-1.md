8337c3798365ec13ddc7096932aa8f1347634c77
Review one task for spec compliance.

Task brief: ## Task 3: Create `scripts/build-template.sh` with its header, argument rules, gh runner and Files-table row

Depends on: Task 1, Task 2

Create `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` (sections 3.1, 3.3, 3.4 and 3.7), mode 755, `#!/bin/bash`, laid out like `scripts/promote.sh` (lines 52 to 75 and 586 to 600): `set -u -o pipefail`, `SELF_DIR` from `BASH_SOURCE`, `. "$SELF_DIR/common.sh"`, `USAGE_LINES=( ... )` with the one usage line of section 3.1, a `cmd_run` and a `dispatch()` that accepts only `run`. A header comment in the style of `promote.sh` lines 1 to 50 documents usage, the output lines of section 3.4 (one quoted literal per state: `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD dispatched`, `TEMPLATE_BUILD done`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started`, `TEMPLATE_BUILD uncertain`), the exit codes, the contract of section 3.7 (session login only, no file written, no `git` call, only `gh workflow run`, `gh run list` and `gh run view`) and the constants and test-only settings of section 3.5: poll interval 30, wait bound 3600, find bound 120, one `gh` call 120 (`GH_TIMEOUT`), scan bound 600 (`SCAN_BOUND`), list size 20, with the environment names `RELEASE_TESTING_BUILD_BOUND`, `RELEASE_TESTING_BUILD_INTERVAL`, `RELEASE_TESTING_BUILD_FIND_BOUND`, `RELEASE_TESTING_BUILD_GH_TIMEOUT` and `RELEASE_TESTING_BUILD_SCAN_BOUND` (a non-number is a usage error). The script holds no default for the repo, the workflow or the ref: it never writes `IronbellyOrg/Coder`, `coder-staging-template.yml` or the word `main`.

`cmd_run` sets `NO_REPEAT=1`, calls `parse_flags "commit coder-repo coder-workflow coder-ref" "$@"` and `need_set commit coder-repo coder-workflow coder-ref`, then requires `--commit` to match `^[0-9a-f]{40}$` (usage error otherwise). Add a function that runs every `gh` call under `timeout "$GH_TIMEOUT"` when `command -v timeout` finds it (the pattern of `src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh` line 51) and without it otherwise, and counts a timeout as a failed read; every printed free-text part goes through `clip` (`common.sh` line 189). After validation `cmd_run` has an interim body, declared here as interim and replaced by Task 4: it prints `TEMPLATE_BUILD uncertain why=run_unreadable: the build steps are not installed yet` and exits 1, so the script is never silent and never claims a build.

Add a row for `scripts/build-template.sh` to the Files table of `SKILL.md` (lines 21 to 40: `wave 1 and wave 3: run`), because the existing test `test_files_table_names_every_file_and_every_named_path_exists` requires every file of the skill folder to be listed. In the same Files table, reword the `common.sh` row (`SKILL.md` line 40, "the helpers the three scripts share") and, in `common.sh`, the comment on line 9 ("the flags of the three scripts") in place on the same line so they say the scripts, without a count; no line number moves (R1:MR-6). Do not add the script to `SCRIPTS` in the protocol test yet (Task 8 does).

Also in this task edit `tests/skills/test_release_testing_e2e_install.py` (function `test_the_installed_skill_folder_holds_common_sh_next_to_the_three_scripts`, lines 811 to 848), because it asserts exactly four installed scripts and fails as soon as the script exists (R1:MR-5): the installed `scripts/` folder must list `build-template.sh`, `common.sh`, `file-tests.sh`, `promote.sh`, `record.sh`; `bash -n` runs for `build-template.sh` too; the usage run (exit 2 and `usage: build-template.sh` on stderr) covers it. Change the test first and save its failing run in `./artifacts/t3-red.log` with the other red output. `src/superclaude/cli/install_skill.py` copies the whole skill folder (`shutil.copytree`, line 52) and is not edited in this plan: if the installed folder lacks the script after the test change, stop the task and report that in `./artifacts/t3-install-gap.md`, without editing the installer.

Add to `tests/skills/test_release_testing_build_template.py` (design test 1 and the whole-word part of design test 3): with the fake `gh` recording calls, each of these exits 2 with usage text on stderr, nothing on stdout and an empty `gh` call log: each flag missing in turn; a short commit; an uppercase commit; a commit with a non-hex character; a repeated flag; an option-shaped value for each of the four flags; a malformed `--coder-repo`; the upstream project as `--coder-repo` in any letter case; a `--coder-workflow` with a slash, without `.yml` or `.yaml`, and with a leading dash; a `--coder-ref` containing `..`; an unknown flag; an unknown subcommand; no arguments. Add a test that the script text holds none of the three default strings as whole words (a `\b` word check, so `main` inside another word does not count).

Acceptance criteria:
- `scripts/build-template.sh` exists with mode 755, passes `bash -n`, and running it with no arguments exits 2 and prints a line starting `usage: build-template.sh` on stderr.
- The argument and whole-word tests fail before the script exists (output saved to `./artifacts/t3-red.log`) and pass after; each argument case shows an empty `gh` call log.
- `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_build_template.py tests/skills/test_release_testing_baselines.py tests/skills/test_release_testing_e2e_install.py -q` passes in full: the Files table lists the new file, the script is not yet in `SCRIPTS`, and the installed folder lists the five scripts (R1:MR-5).
- The script text has no `gh api`, `enable`, `disable`, `rerun`, `cancel` or `allow_unreleased_tree` on a `gh` line and no `git` call; `promote.sh`, `file-tests.sh` and `record.sh` are unchanged (`git diff --stat` for them is empty).
- `uv run pytest tests/skills/test_worker_contract.py -q` passes (R2:F1).
- Start state: none, reads no runtime id at start: .dev/designs/20261218-release-testing-starts-coder-build/design.md:38

AC ids (in source order):
T3.AC1: `scripts/build-template.sh` exists with mode 755, passes `bash -n`, and running it with no arguments exits 2 and prints a line starting `usage: build-template.sh` on stderr.
T3.AC2: The argument and whole-word tests fail before the script exists (output saved to `./artifacts/t3-red.log`) and pass after; each argument case shows an empty `gh` call log.
T3.AC3: `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_build_template.py tests/skills/test_release_testing_baselines.py tests/skills/test_release_testing_e2e_install.py -q` passes in full: the Files table lists the new file, the script is not yet in `SCRIPTS`, and the installed folder lists the five scripts (R1:MR-5).
T3.AC4: The script text has no `gh api`, `enable`, `disable`, `rerun`, `cancel` or `allow_unreleased_tree` on a `gh` line and no `git` call; `promote.sh`, `file-tests.sh` and `record.sh` are unchanged (`git diff --stat` for them is empty).
T3.AC5: `uv run pytest tests/skills/test_worker_contract.py -q` passes (R2:F1).
T3.AC6: Start state: none, reads no runtime id at start: .dev/designs/20261218-release-testing-starts-coder-build/design.md:38
Global constraints: ## Constraints
- Section numbers below ("section 3.5", "section 7") mean the headings of `./source.md`. Section 10 of the source is the list of findings of the first plan review; every item in it is carried out in the task named for it below.
- Tests come first: for every behavior, write the test, run it, save the failing run output to the `./artifacts/` file the task names, then make it pass. An acceptance bullet names the test file and the tests it needs; it never requires a test that a later task writes.
- Python is run with `uv run` only. No task dispatches a live workflow: every test uses the fake `gh` of `tests/skills/release_testing_fakes.py` (`FakeGh`, `ScratchRepo`) and reads only tracked files.
- `src/superclaude/` is the source of truth. After the edits run `make sync-dev` so the ignored development copies match; the generated development copies under the ignored `.claude/` folder are never staged or committed.
- Plain English in every text file this plan edits, with no em dash and no en dash (the skill tests check this). The skill and the command never print a command for a person to run.
- `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, `templates/` and `refs/result.md` of the release-testing skill, `src/superclaude/cli/install_skill.py` and `docs/developer-guide/release-pipeline.md` are not edited. No file of the Coder repository is touched. `.dev/issues/` is never committed.
- Skill folder in this plan: `src/superclaude/skills/sc-release-testing-protocol/` (written "skill folder"; script paths are `scripts/...` inside it). The protocol test is `tests/skills/test_release_testing_protocol.py`; the command test is `tests/commands/test_release_testing_command.py`; the new test file is `tests/skills/test_release_testing_build_template.py`.
Start sha: 8337c3798365ec13ddc7096932aa8f1347634c77
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh
new file mode 100755
index 000000000..47f8020fb
--- /dev/null
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh
@@ -0,0 +1,124 @@
+#!/bin/bash
+# build-template.sh: start the Coder test template build for a promoted commit, find the run
+# it made, wait for it and report the template version it built.
+#
+# Usage   : build-template.sh run --commit <40 lowercase hex> --coder-repo <owner/repo>
+#                                 --coder-workflow <file> --coder-ref <name>
+# Settings: the four values come from the caller (SKILL.md, "Shared skill parameters"). This
+#           script holds no default for the repository, the workflow file or the branch, and
+#           types none of them. It takes no role flag and reads no branch of origin. A missing,
+#           malformed, repeated or option-shaped value is a usage error (exit 2, nothing on
+#           stdout, no gh call). The public upstream project is refused as --coder-repo.
+# Output  : one stdout line per state, free text clipped to one line. Every line starts with
+#           the words TEMPLATE_BUILD and a state:
+#   TEMPLATE_BUILD resumed     a finished successful run already built this commit   exit 0
+#   TEMPLATE_BUILD dispatched  the run this call started was identified (progress line)
+#   TEMPLATE_BUILD done        the run finished and its log proves the version        exit 0
+#   TEMPLATE_BUILD failed      the run finished with any other conclusion             exit 1
+#   TEMPLATE_BUILD timeout     the run had not finished when the wait bound passed    exit 1
+#   TEMPLATE_BUILD not_started the dispatch was refused; nothing was started          exit 1
+#   TEMPLATE_BUILD uncertain   the state cannot be proven; nothing is guessed         exit 1
+#           The text version= is printed only by resumed and done. usage text goes on stderr
+#           only (exit 2). This script prints no refusal line and adds no refusal token.
+# Contract: it uses only the login of the running session (no token, no credential file, no
+#           environment value is read or printed), writes no file and makes no git call. It
+#           calls gh workflow run, gh run list and gh run view and nothing else, always with
+#           --repo set to the configured Coder repository. It never passes the input that
+#           allows an unreleased tree and never touches the schedule of the workflow.
+#           It reads first and writes at most one dispatch, so a rerun is safe.
+# Bounds  : constants below, in seconds: poll interval 30, wait bound 3600, find bound 120,
+#           one gh call 120 (GH_TIMEOUT), the look-first scan as a whole 600 (SCAN_BOUND),
+#           and a list size of 20 runs. The skill text states none of these numbers.
+# Test-only settings (environment, a number of seconds, a non-number is a usage error):
+#           RELEASE_TESTING_BUILD_INTERVAL, RELEASE_TESTING_BUILD_BOUND,
+#           RELEASE_TESTING_BUILD_FIND_BOUND, RELEASE_TESTING_BUILD_GH_TIMEOUT and
+#           RELEASE_TESTING_BUILD_SCAN_BOUND shorten the bounds above.
+#
+# Layout  : like promote.sh: one cmd_<name> function and small helpers, and a dispatch() that
+#           takes the one subcommand run. The helpers that more than one script uses
+#           (usage_error, parse_flags, need_set, clip) are in common.sh next to this file.
+
+set -u -o pipefail
+
+SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
+# shellcheck source=common.sh
+. "$SELF_DIR/common.sh"
+USAGE_LINES=(
+    'usage: build-template.sh run --commit <40 lowercase hex> --coder-repo <owner/repo> --coder-workflow <file> --coder-ref <name>'
+)
+
+# ---------------------------------------------------------------------------
+# Bounds (seconds) and the test-only settings that shorten them
+# ---------------------------------------------------------------------------
+
+POLL_INTERVAL=30
+WAIT_BOUND=3600
+FIND_BOUND=120
+GH_TIMEOUT=120
+SCAN_BOUND=600
+LIST_SIZE=20
+
+# apply_settings: replace a bound by its test-only setting when the environment holds one.
+apply_settings() {
+    local pair var env val
+    for pair in POLL_INTERVAL:RELEASE_TESTING_BUILD_INTERVAL WAIT_BOUND:RELEASE_TESTING_BUILD_BOUND \
+        FIND_BOUND:RELEASE_TESTING_BUILD_FIND_BOUND GH_TIMEOUT:RELEASE_TESTING_BUILD_GH_TIMEOUT \
+        SCAN_BOUND:RELEASE_TESTING_BUILD_SCAN_BOUND; do
+        var=${pair%%:*}
+        env=${pair#*:}
+        [ -n "${!env+x}" ] || continue
+        val=${!env}
+        [[ "$val" =~ ^[0-9]+([.][0-9]+)?$ ]] || usage_error "$env needs a number of seconds"
+        printf -v "$var" '%s' "$val"
+    done
+}
+
+# ---------------------------------------------------------------------------
+# The one way this script calls gh
+# ---------------------------------------------------------------------------
+
+# gh_call <gh arguments...>: run gh with the login of this session. Each call is bounded by
+# GH_TIMEOUT when timeout is on PATH (the pattern of probe-merge.sh); without timeout the call
+# runs unbounded and only the loops of the caller bound it. A timeout is a failed call (exit
+# 124 from timeout), which the caller counts as a failed read. No input is read from stdin.
+gh_call() {
+    if command -v timeout >/dev/null 2>&1; then
+        timeout "$GH_TIMEOUT" gh "$@" </dev/null
+    else
+        gh "$@" </dev/null
+    fi
+}
+
+# ---------------------------------------------------------------------------
+# run
+# ---------------------------------------------------------------------------
+
+cmd_run() {
+    NO_REPEAT=1
+    parse_flags "commit coder-repo coder-workflow coder-ref" "$@"
+    need_set commit coder-repo coder-workflow coder-ref
+    [[ "$COMMIT" =~ ^[0-9a-f]{40}$ ]] || usage_error "--commit needs a full 40-digit lowercase hex commit sha"
+    apply_settings
+    # Interim body: the look-first scan, the dispatch and the wait are installed by the next
+    # tasks of the plan. Until then the script says so and claims no build.
+    printf 'TEMPLATE_BUILD uncertain why=run_unreadable: %s\n' "$(clip "the build steps are not installed yet")"
+    exit 1
+}
+
+# ---------------------------------------------------------------------------
+# Dispatcher: the one subcommand run
+# ---------------------------------------------------------------------------
+
+dispatch() {
+    if [ $# -eq 0 ]; then
+        usage_error "a subcommand is needed (run)"
+    fi
+    SUBCMD=$1
+    shift
+    case "$SUBCMD" in
+        run) cmd_run "$@" ;;
+        *) usage_error "unknown subcommand: $SUBCMD" ;;
+    esac
+}
+
+dispatch "$@"
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
index 39ca904f0..78fa6317e 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
@@ -1,12 +1,12 @@
 # common.sh: the helpers that more than one script of this skill uses. It is sourced and never
-# run. promote.sh, file-tests.sh and record.sh each set SELF_DIR (their own folder) and source
-# this file from there, so the four files sit side by side and no script needs another script.
+# run. Each script sets SELF_DIR (its own folder) and sources
+# this file from there, so the files sit side by side and no script needs another script.
 #
 # What a script does before it uses a helper of this file:
 #   SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
 #   . "$SELF_DIR/common.sh"
 #   USAGE_LINES=( 'usage: <script> ...' ... )      the lines usage_error prints (an array)
-# parse_flags takes the union of the flags of the three scripts; the caller names the ones its
+# parse_flags takes the union of the flags of the scripts; the caller names the ones its
 # subcommand allows. need_set knows the same names. A function of this file is defined here and
 # in no script; the dispatch and cmd_* functions belong to their script.
 #
diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
index 8e09dd913..9e9e3c5f5 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -37,7 +37,8 @@ The command (`~/.claude/commands/sc/release-testing.md`) has validated the argum
 | `scripts/promote.sh` | wave 1 and wave 3: `check`, `run`, `merge` |
 | `scripts/file-tests.sh` | wave 1 and wave 2: `propose`, `open`, `rows` |
 | `scripts/record.sh` | waves 2 to 4: `result`, `build`, `post`, `check` |
-| `scripts/common.sh` | the helpers the three scripts share (flags, refusals, origin, the row expansion); each script loads it from its own folder, nothing runs it by hand |
+| `scripts/build-template.sh` | wave 1 and wave 3: `run` |
+| `scripts/common.sh` | the helpers the scripts share (flags, refusals, origin, the row expansion); each script loads it from its own folder, nothing runs it by hand |
 
 ## Repository and GitHub call rules
 
diff -- tests/skills/test_release_testing_build_template.py (untracked file, compared with the start snapshot)
--- a/tests/skills/test_release_testing_build_template.py
+++ b/tests/skills/test_release_testing_build_template.py
@@ -12,12 +12,13 @@
 from __future__ import annotations
 
 import re
+import stat
 import subprocess
 from pathlib import Path
 
 import pytest
 
-from tests.skills.release_testing_fakes import BASH
+from tests.skills.release_testing_fakes import BASH, Result, ScratchRepo, random_roles
 
 REPO_ROOT = Path(__file__).resolve().parents[2]
 SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-release-testing-protocol"
@@ -222,3 +223,156 @@
         assert path == "SKILL.md" and cells[0] == f"`{name}`", (name, hits)
         assert cells[1] == f"`{default}`", (name, cells)
 
+
+# ---------------------------------------------------------------------------
+# Task 3: the script, its argument rules, its files-table row
+# ---------------------------------------------------------------------------
+
+SCRIPT = SCRIPTS_DIR / "build-template.sh"
+UPSTREAM_MIXED = "SuperClaude-Org/SuperClaude_Framework"
+GOOD = {
+    "--commit": GOOD_COMMIT,
+    "--coder-repo": "acme/tools",
+    "--coder-workflow": "build.yml",
+    "--coder-ref": "stage",
+}
+
+
+def good_args(**changes: str | None) -> list[str]:
+    """``run`` with the four good flags; a keyword (``commit``, ``coder_repo``, ...) replaces
+    its value, and ``None`` leaves the flag out."""
+    values = dict(GOOD)
+    for key, value in changes.items():
+        flag = "--" + key.replace("_", "-")
+        if value is None:
+            del values[flag]
+        else:
+            values[flag] = value
+    return ["run", *[x for pair in values.items() for x in pair]]
+
+
+@pytest.fixture()
+def repo(tmp_path: Path) -> ScratchRepo:
+    return ScratchRepo(tmp_path, random_roles())
+
+
+def usage_refused(res: Result, repo: ScratchRepo) -> None:
+    assert res.code == 2, (res.stdout, res.stderr)
+    assert res.stdout == ""
+    assert "usage: build-template.sh" in res.stderr, res.stderr
+    assert repo.gh.calls() == []
+
+
+def test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n() -> None:
+    assert stat.S_IMODE(SCRIPT.stat().st_mode) == 0o755
+    assert SCRIPT.read_text(encoding="utf-8").startswith("#!/bin/bash\n")
+    syntax = subprocess.run([str(BASH), "-n", str(SCRIPT)], capture_output=True, text=True)
+    assert syntax.returncode == 0, syntax.stderr
+
+
+@pytest.mark.parametrize("flag", list(GOOD))
+def test_each_missing_flag_is_a_usage_error_before_any_gh_call(repo: ScratchRepo, flag: str) -> None:
+    args = good_args(**{flag[2:].replace("-", "_"): None})
+    usage_refused(repo.run(SCRIPT, *args), repo)
+
+
+@pytest.mark.parametrize(
+    "commit",
+    [
+        GOOD_COMMIT[:39],  # short
+        GOOD_COMMIT[:7],
+        GOOD_COMMIT.upper(),  # uppercase
+        GOOD_COMMIT[:39] + "g",  # a non-hex character
+        GOOD_COMMIT + "0",  # too long
+    ],
+)
+def test_a_commit_that_is_not_forty_lowercase_hex_is_a_usage_error(repo: ScratchRepo, commit: str) -> None:
+    usage_refused(repo.run(SCRIPT, *good_args(commit=commit)), repo)
+
+
+@pytest.mark.parametrize("flag", list(GOOD))
+def test_a_repeated_flag_is_a_usage_error(repo: ScratchRepo, flag: str) -> None:
+    usage_refused(repo.run(SCRIPT, *good_args(), flag, GOOD[flag]), repo)
+
+
+@pytest.mark.parametrize("flag", list(GOOD))
+def test_an_option_shaped_value_is_a_usage_error_for_each_flag(repo: ScratchRepo, flag: str) -> None:
+    args = good_args(**{flag[2:].replace("-", "_"): "--coder-ref"})
+    usage_refused(repo.run(SCRIPT, *args), repo)
+
+
+@pytest.mark.parametrize(
+    "changes",
+    [
+        {"coder_repo": "acme"},
+        {"coder_repo": "acme/"},
+        {"coder_repo": UPSTREAM_MIXED},
+        {"coder_repo": UPSTREAM_MIXED.lower()},
+        {"coder_repo": UPSTREAM_MIXED.upper()},
+        {"coder_workflow": "dir/build.yml"},
+        {"coder_workflow": "build"},
+        {"coder_workflow": "build.json"},
+        {"coder_workflow": "-build.yml"},
+        {"coder_ref": "a..b"},
+        {"coder_ref": "-stage"},
+    ],
+)
+def test_a_malformed_coder_value_is_a_usage_error(repo: ScratchRepo, changes: dict[str, str]) -> None:
+    usage_refused(repo.run(SCRIPT, *good_args(**changes)), repo)
+
+
+def test_an_unknown_flag_an_unknown_subcommand_and_no_arguments_are_usage_errors(repo: ScratchRepo) -> None:
+    usage_refused(repo.run(SCRIPT, *good_args(), "--nope", "x"), repo)
+    usage_refused(repo.run(SCRIPT, "build", *good_args()[1:]), repo)
+    usage_refused(repo.run(SCRIPT), repo)
+    # the role flags belong to the other scripts: this one takes none of them
+    usage_refused(repo.run(SCRIPT, *good_args(), "--development", "stage"), repo)
+
+
+@pytest.mark.parametrize(
+    "setting",
+    [
+        "RELEASE_TESTING_BUILD_BOUND",
+        "RELEASE_TESTING_BUILD_INTERVAL",
+        "RELEASE_TESTING_BUILD_FIND_BOUND",
+        "RELEASE_TESTING_BUILD_GH_TIMEOUT",
+        "RELEASE_TESTING_BUILD_SCAN_BOUND",
+    ],
+)
+def test_a_test_setting_that_is_not_a_number_is_a_usage_error(repo: ScratchRepo, setting: str) -> None:
+    res = repo.run(SCRIPT, *good_args(), env={setting: "soon"})
+    usage_refused(res, repo)
+    assert setting in res.stderr
+
+
+def test_the_script_text_holds_none_of_the_three_defaults_as_a_whole_word() -> None:
+    text = SCRIPT.read_text(encoding="utf-8")
+    for default in ("IronbellyOrg/Coder", "coder-staging-template.yml", "main"):
+        assert not re.search(rf"\b{re.escape(default)}\b", text), default
+
+
+def code_lines(text: str) -> list[str]:
+    return [ln for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
+
+
+def test_the_script_has_no_forbidden_gh_word_and_no_git_call() -> None:
+    lines = code_lines(SCRIPT.read_text(encoding="utf-8"))
+    for ln in lines:
+        if re.search(r"\bgh\b", ln):
+            assert not re.search(
+                r"\b(api|enable|disable|rerun|cancel|allow_unreleased_tree)\b", ln
+            ), ln
+        assert not re.search(r"(^|[\s;&|(`$])git\s", ln), ln
+
+
+def test_the_files_table_lists_the_script_and_no_text_counts_the_scripts() -> None:
+    skill = SKILL_MD.read_text(encoding="utf-8")
+    files = skill[skill.index("## Files of this skill") : skill.index("## Repository and GitHub")]
+    assert "| `scripts/build-template.sh` |" in files
+    # the shared-helpers row and the header of common.sh do not count the scripts (R1:MR-6)
+    common_row = next(ln for ln in files.splitlines() if ln.startswith("| `scripts/common.sh` |"))
+    stale = re.compile(r"\b(?:two|three|four|five) (?:scripts|files)\b")
+    assert not stale.search(common_row), common_row
+    header = "\n".join(COMMON.read_text(encoding="utf-8").splitlines()[:12])
+    assert not stale.search(header), header
+
diff --git a/tests/skills/test_release_testing_e2e_install.py b/tests/skills/test_release_testing_e2e_install.py
index c110194eb..b278db765 100644
--- a/tests/skills/test_release_testing_e2e_install.py
+++ b/tests/skills/test_release_testing_e2e_install.py
@@ -814,10 +814,10 @@ def test_a4_with_a_private_origin_keeps_its_injection_and_goes_green(
 # ---------------------------------------------------------------------------
 
 
-def test_the_installed_skill_folder_holds_common_sh_next_to_the_three_scripts(
+def test_the_installed_skill_folder_holds_common_sh_next_to_the_scripts(
     tmp_path,
 ):
-    """The three scripts source ``common.sh`` from their own folder, so the install must carry it."""
+    """The scripts source ``common.sh`` from their own folder, so the install must carry it."""
     from superclaude.cli.install_skill import install_skill_command
 
     skills = tmp_path / "installed-skills"
@@ -825,18 +825,25 @@ def test_the_installed_skill_folder_holds_common_sh_next_to_the_three_scripts(
     assert ok, message
     scripts = skills / "sc-release-testing-protocol" / "scripts"
     assert sorted(p.name for p in scripts.iterdir()) == [
+        "build-template.sh",
         "common.sh",
         "file-tests.sh",
         "promote.sh",
         "record.sh",
     ]
-    for name in ("common.sh", "file-tests.sh", "promote.sh", "record.sh"):
+    for name in (
+        "build-template.sh",
+        "common.sh",
+        "file-tests.sh",
+        "promote.sh",
+        "record.sh",
+    ):
         syntax = subprocess.run(
             [BASH, "-n", str(scripts / name)], capture_output=True, text=True
         )
         assert syntax.returncode == 0, (name, syntax.stderr)
     # Run from the installed folder, each script loads its library and prints its own usage.
-    for name in ("file-tests.sh", "promote.sh", "record.sh"):
+    for name in ("build-template.sh", "file-tests.sh", "promote.sh", "record.sh"):
         run = subprocess.run(
             [BASH, str(scripts / name)],
             capture_output=True,


Codegraph context
index_state: fresh
checked_at: 2026-12-18T14:07:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed text and code (Q2b, Grep on the floor: shell and markdown, which codegraph does not index; context only, not in the touched set):
- scripts/build-template.sh is a new file; SKILL.md "Files of this skill" must list every file of the skill folder (test_files_table_names_every_file_and_every_named_path_exists in tests/skills/test_release_testing_protocol.py); the script is deliberately NOT yet in SCRIPTS of that test (Task 8 adds it).
- tests/skills/test_release_testing_promote.py and test_release_testing_record.py scan every file of the scripts folder for branch words, "--auto", dashes and origin/<name> (the new script holds none).
- tests/skills/test_worker_contract.py audits write-verb lines of every file under src/superclaude/skills (the new script header and SKILL.md row add none).
- common.sh header comment lines 2-3 and 9 and the SKILL.md common.sh row were reworded in place (no line moved) so they no longer count the scripts.
- the sweep of the release-testing test files, the worker-contract test and the lint run are in .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-140128/artifacts/t3-green.log.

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
