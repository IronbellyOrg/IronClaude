7d4e55d7451786c140d6a45e71e64dde9ac66327
Review one task for spec compliance.

Task brief: ## Task 7: Create the script test harness and promote.sh check

Depends on: Task 4

Covers D3.1, D3.2, D11 and the `check` part of D12 item 1. Create `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh` with subcommand `check --commit <X> --development <role value> --staging <role value> --release <role value>`: the arguments have no default and no file path (a missing one is a usage error); the remote is the typed word `origin`. It implements the six lines of D3.2 (the staging branch exists on the remote; `X` is an ancestor of the development role; `X` is not already an ancestor of staging; the three version files and the newest versioned changelog section agree, `## [Unreleased]` holds no entries and the tag is not listed by `git ls-remote --tags origin`; `git merge-tree --write-tree` prints the tree of `X`, testing the exit code first and then comparing the printed tree; the release role is an ancestor of `X`), the refusal tokens `no_staging`, `not_on_development`, `already_on_staging`, `version_not_ready`, `staging_differs`, `release_not_contained` and the generic `git_old`, `gh_failed`, and the three-case `version_not_ready` text exactly as D3.2 gives it: the entries case names `/sc:release-prep V` and `--commit <sha>`; the tag case names `/sc:release-prep` with no version and no `--commit`; the file case names the disagreeing file and `/sc:release-prep V`. Derive `<R>` from the URL of `origin`. Also create the harness `tests/skills/release_testing_fakes.py` (a fake `gh` and thin `git` first on `PATH`, builders for a scratch repository with a development, staging and release branch under fixture role names passed as arguments) and `tests/skills/test_release_testing_promote.py` with a test per refusal token and one for the pass case.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_promote.py -q` passes with a test for each refusal token and the pass case on a real scratch git repository built in a pytest temporary directory.
- The three `version_not_ready` texts appear verbatim, and a test asserts each case's own strings: the entries case holds `/sc:release-prep V` and `--commit <sha>`, the tag case holds `/sc:release-prep` and no `--commit`, the file case holds the disagreeing file name and `/sc:release-prep V`.
- A test shows `check` creates or moves no local branch, no tag and no remote ref (`git for-each-ref` outside `refs/remotes/` is identical before and after, and the fixture clone is fetched first so the fetch inside `check` changes nothing it compares).
- A text test shows no script of the skill contains the strings `integration` or `master` or a literal role value as a branch name (refusal tokens such as `no_staging` and the words development, staging and release as role words are allowed), and none contains `--admin`, `--squash`, `--rebase`, `--auto` or `--delete-branch`.
- A missing role argument is a usage error, and no script reads `.github/branch-roles.conf` (asserted by a text test).

Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: 7d4e55d7451786c140d6a45e71e64dde9ac66327
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
new file mode 100755
index 000000000..e4cee0dcd
--- /dev/null
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
@@ -0,0 +1,288 @@
+#!/bin/bash
+# promote.sh: put a tested commit X from the development branch onto the staging branch.
+#
+# Usage   : promote.sh check --commit <X> --development <role value> --staging <role value>
+#                            --release <role value>
+# Roles   : the three role arguments have no default and no file path; a missing one is a
+#           usage error. The values come from the caller (SKILL.md Wave 0 reads the identity
+#           file); this script never reads it and types no branch name. The remote is the
+#           typed word origin; <R> (owner/repo) is read from the URL of origin.
+# Output  : one stdout line.
+#   CHECK_OK commit=<40 hex> version=<V> tree=<40 hex>        exit 0
+#   REFUSE <token>: <what to do>                              exit 1
+#   usage text on stderr only                                 exit 2
+# Tokens  : no_staging not_on_development already_on_staging version_not_ready
+#           staging_differs release_not_contained (the six lines of check, in that order);
+#           git_old gh_failed git_failed no_origin (generic, shared by every subcommand).
+# Contract: no stdin read, no prompt. check changes no remote and no ref: it runs
+#           git fetch --no-tags origin (remote-tracking copies only), read-only git calls
+#           and one read of a gh api path under repos/<R>/.
+#
+# Layout  : one cmd_<name> function per subcommand and small shared helpers, so later
+#           subcommands (run, merge) are added to dispatch() without touching check.
+
+set -u -o pipefail
+
+SUBCMD=""
+DEV=""
+STG=""
+REL=""
+COMMIT=""
+PARENT=""
+PR=""
+R=""
+X=""
+
+# ---------------------------------------------------------------------------
+# Shared helpers
+# ---------------------------------------------------------------------------
+
+# usage_error <text>: usage text on stderr, exit 2.
+usage_error() {
+    printf 'promote.sh: %s\n' "$1" >&2
+    printf '%s\n' \
+        'usage: promote.sh check --commit <X> --development <role value> --staging <role value> --release <role value>' >&2
+    exit 2
+}
+
+# refuse <token> <text>: the one REFUSE line on stdout, exit 1.
+refuse() {
+    printf 'REFUSE %s: %s\n' "$1" "$2"
+    exit 1
+}
+
+# parse_flags <allowed names, space separated> <args...>
+# Fills DEV, STG, REL, COMMIT, PARENT, PR. Every value is checked here so no later git
+# or gh call can see an option-shaped or odd-looking value.
+parse_flags() {
+    local allowed=" $1 " name value
+    shift
+    while [ $# -gt 0 ]; do
+        case "$1" in
+            --development | --staging | --release | --commit | --parent | --pr) ;;
+            *) usage_error "unknown argument: $1" ;;
+        esac
+        name=${1#--}
+        case "$allowed" in
+            *" $name "*) ;;
+            *) usage_error "$1 is not an option of $SUBCMD" ;;
+        esac
+        [ $# -ge 2 ] || usage_error "$1 needs a value"
+        value=$2
+        [ -n "$value" ] || usage_error "$1 needs a value"
+        case "$name" in
+            development | staging | release)
+                [[ "$value" =~ ^[A-Za-z0-9._/-]+$ ]] && [[ "$value" != -* ]] && [[ "$value" != *..* ]] ||
+                    usage_error "the value of $1 is not a branch name"
+                ;;
+            commit)
+                [[ "$value" =~ ^[0-9a-fA-F]{7,40}$ ]] || usage_error "--commit needs a commit sha (7 to 40 hex digits)"
+                ;;
+            parent | pr)
+                [[ "$value" =~ ^[0-9]+$ ]] || usage_error "$1 needs an issue or pull request number"
+                ;;
+        esac
+        case "$name" in
+            development) DEV=$value ;;
+            staging) STG=$value ;;
+            release) REL=$value ;;
+            commit) COMMIT=$value ;;
+            parent) PARENT=$value ;;
+            pr) PR=$value ;;
+        esac
+        shift 2
+    done
+}
+
+# need_set <names...>: usage error when one of the named options was not given.
+need_set() {
+    local n v
+    for n in "$@"; do
+        case "$n" in
+            development) v=$DEV ;;
+            staging) v=$STG ;;
+            release) v=$REL ;;
+            commit) v=$COMMIT ;;
+            parent) v=$PARENT ;;
+            pr) v=$PR ;;
+            *) v="" ;;
+        esac
+        [ -n "$v" ] || usage_error "missing --$n"
+    done
+}
+
+# need_git_version: git 2.38 or newer ('git merge-tree --write-tree').
+need_git_version() {
+    local v maj rest min
+    v=$(git --version 2>/dev/null </dev/null) || refuse git_old "cannot run git"
+    v=${v#git version }
+    maj=${v%%.*}
+    rest=${v#*.}
+    min=${rest%%.*}
+    case "$maj$min" in
+        '' | *[!0-9]*) refuse git_old "cannot read the git version: $v" ;;
+    esac
+    if [ "$maj" -lt 2 ] || { [ "$maj" -eq 2 ] && [ "$min" -lt 38 ]; }; then
+        refuse git_old "git $maj.$min is too old: 'git merge-tree --write-tree' needs git 2.38 or newer"
+    fi
+}
+
+# origin_repo: R = owner/repo, read from the URL of origin.
+origin_repo() {
+    local url
+    url=$(git remote get-url origin 2>/dev/null </dev/null) || refuse no_origin "this checkout has no remote named origin"
+    url=${url%.git}
+    url=${url#git@github.com:}
+    url=${url#https://github.com/}
+    url=${url#ssh://git@github.com/}
+    [[ "$url" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] ||
+        refuse no_origin "cannot read a GitHub owner/repo from the URL of origin"
+    R=$url
+}
+
+# preflight: what every subcommand needs before its first read.
+preflight() {
+    need_git_version
+    origin_repo
+}
+
+# is_ancestor <a> <b>: exit status of git merge-base --is-ancestor (0 yes, 1 no, other error).
+is_ancestor() {
+    git merge-base --is-ancestor "$1" "$2" </dev/null >/dev/null 2>&1
+}
+
+# file_at <path>: the content of <path> at X (empty when the file is absent there).
+file_at() {
+    git show "${X}:$1" 2>/dev/null </dev/null
+}
+
+# ---------------------------------------------------------------------------
+# check
+# ---------------------------------------------------------------------------
+
+# check_version_files: line 4 of D3.2. Refuses version_not_ready in its three cases.
+check_version_files() {
+    local sha7=${X:0:7} v_py v_init v_log bad="" file ver entries tags
+    v_py=$(file_at pyproject.toml | awk '/^version[ \t]*=[ \t]*"/ { split($0, a, "\""); print a[2]; exit }')
+    v_init=$(file_at src/superclaude/__init__.py | awk '/^__version__[ \t]*=[ \t]*"/ { split($0, a, "\""); print a[2]; exit }')
+    v_log=$(file_at CHANGELOG.md | awk '/^## \[[0-9]/ { s = $0; sub(/^## \[/, "", s); sub(/\].*/, "", s); print s; exit }')
+
+    # Case 3: the three version files differ. pyproject.toml is the reference.
+    if [ -z "$v_py" ]; then
+        refuse version_not_ready "on $sha7 pyproject.toml has no version line; fix it, then run '/sc:release-prep V' for the intended version V."
+    fi
+    for file in src/superclaude/__init__.py CHANGELOG.md; do
+        case "$file" in
+            CHANGELOG.md) ver=$v_log ;;
+            *) ver=$v_init ;;
+        esac
+        if [ "$ver" != "$v_py" ]; then
+            bad="${bad}${bad:+; }$file says ${ver:-nothing readable}"
+        fi
+    done
+    if [ -n "$bad" ]; then
+        refuse version_not_ready "on $sha7 $bad but pyproject.toml says $v_py; run '/sc:release-prep $v_py' so the three version files agree."
+    fi
+    VERSION=$v_py
+
+    # Case 2: the tag already exists (checked before the entries case: a tagged version
+    # with new entries means the next release has not been prepared, not that prep is open).
+    tags=$(git ls-remote --tags origin "refs/tags/v$VERSION" </dev/null 2>/dev/null) ||
+        refuse git_failed "git ls-remote --tags origin failed"
+    if [ -n "$tags" ]; then
+        refuse version_not_ready "tag v$VERSION exists, so no release prep is merged on $sha7; start the next release with '/sc:release-prep' (no version prints a proposal)."
+    fi
+
+    # Case 1: '## [Unreleased]' still holds entries (a line that is not a heading or comment).
+    entries=$(file_at CHANGELOG.md | awk '
+        /^## \[Unreleased\]/ { in_u = 1; next }
+        /^## \[/ { in_u = 0 }
+        in_u && NF && $0 !~ /^#/ && $0 !~ /^<!--/ { n++ }
+        END { print n + 0 }')
+    if [ "$entries" -gt 0 ]; then
+        refuse version_not_ready "on $sha7 pyproject.toml says $VERSION but '## [Unreleased]' still holds entries. If the prep PR for $VERSION is merged and development moved since, run '/sc:release-prep $VERSION' (it prints the prep merge sha) and rerun '/sc:release-testing --commit <that sha>'. If prep is not merged, run '/sc:release-prep $VERSION' and merge its PR first."
+    fi
+}
+
+cmd_check() {
+    local out rc tree_x merged printed
+    parse_flags "commit development staging release" "$@"
+    need_set commit development staging release
+    preflight
+
+    # The fetch only refreshes the remote-tracking copies (no tags, so no local tag appears).
+    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse git_failed "git fetch origin failed"
+
+    # Line 1: the staging branch exists on the remote.
+    out=$(gh api "repos/$R/git/ref/heads/$STG" --silent </dev/null 2>&1)
+    rc=$?
+    if [ "$rc" -ne 0 ]; then
+        case "$out" in
+            *"HTTP 404"* | *"Not Found"*)
+                refuse no_staging "origin has no staging branch ($STG): create it (the staging branch is a prerequisite of this skill), then run again."
+                ;;
+            *) refuse gh_failed "gh api repos/$R/git/ref/heads/$STG failed: ${out:-no message}" ;;
+        esac
+    fi
+    git rev-parse --verify --quiet "refs/remotes/origin/$STG" </dev/null >/dev/null 2>&1 ||
+        refuse no_staging "origin lists the staging branch ($STG) but the fetch did not bring it; run again."
+
+    # Line 2: X is an ancestor of the development branch.
+    X=$(git rev-parse --verify --quiet "${COMMIT}^{commit}" </dev/null 2>/dev/null) ||
+        refuse not_on_development "$COMMIT is not a commit in this checkout, so it is not on the development branch ($DEV)."
+    is_ancestor "$X" "origin/$DEV" ||
+        refuse not_on_development "${X:0:7} is not on the development branch ($DEV) of origin: pass a commit that development holds."
+
+    # Line 3: X is not already an ancestor of the staging branch.
+    is_ancestor "$X" "origin/$STG"
+    rc=$?
+    if [ "$rc" -eq 0 ]; then
+        refuse already_on_staging "${X:0:7} is already on the staging branch ($STG): there is nothing to promote."
+    elif [ "$rc" -ne 1 ]; then
+        refuse git_failed "git merge-base --is-ancestor failed on ${X:0:7} and origin/$STG"
+    fi
+
+    # Line 4: version files, changelog, tag.
+    VERSION=""
+    check_version_files
+
+    # Line 5: putting X on staging adds nothing and loses nothing. A conflict exits 1 and a
+    # different tree exits 0, so the exit code is tested first, then the printed tree.
+    tree_x=$(git rev-parse --verify "${X}^{tree}" </dev/null 2>/dev/null) ||
+        refuse git_failed "cannot read the tree of ${X:0:7}"
+    merged=$(git merge-tree --write-tree "origin/$STG" "$X" </dev/null 2>/dev/null)
+    rc=$?
+    case "$rc" in
+        0) ;;
+        1) refuse staging_differs "merging ${X:0:7} into the staging branch ($STG) conflicts: staging holds changes development lacks. Open a pull request from staging into development, a person merges it, then run again." ;;
+        *) refuse git_failed "git merge-tree --write-tree failed (exit $rc)" ;;
+    esac
+    printed=${merged%%$'\n'*}
+    if [ "$printed" != "$tree_x" ]; then
+        refuse staging_differs "staging holds changes development lacks: open a pull request from staging into development, a person merges it, then run again."
+    fi
+
+    # Line 6: the release branch is an ancestor of X.
+    is_ancestor "origin/$REL" "$X" ||
+        refuse release_not_contained "the release branch ($REL) holds changes ${X:0:7} lacks: merge the release branch into development first, then pick a newer commit."
+
+    printf 'CHECK_OK commit=%s version=%s tree=%s\n' "$X" "$VERSION" "$tree_x"
+}
+
+# ---------------------------------------------------------------------------
+# Dispatcher: one function per subcommand.
+# ---------------------------------------------------------------------------
+
+dispatch() {
+    if [ $# -eq 0 ]; then
+        usage_error "a subcommand is needed (check)"
+    fi
+    SUBCMD=$1
+    shift
+    case "$SUBCMD" in
+        check) cmd_check "$@" ;;
+        *) usage_error "unknown subcommand: $SUBCMD" ;;
+    esac
+}
+
+dispatch "$@"
diff --git a/tests/skills/release_testing_fakes.py b/tests/skills/release_testing_fakes.py
new file mode 100644
index 000000000..9ef9ed08c
--- /dev/null
+++ b/tests/skills/release_testing_fakes.py
@@ -0,0 +1,452 @@
+"""Shared test harness for the scripts of the sc-release-testing-protocol skill.
+
+Not a test file (pytest does not collect it). The test files for ``promote.sh``,
+``file-tests.sh`` and ``record.sh`` import from here:
+
+* ``random_roles()`` picks arbitrary branch names for the development, staging and
+  release roles, so no test file types the names a repository uses.
+* ``FakeGh`` writes a fake ``gh`` executable. It records every call to a log file,
+  answers from a per-test response table (a regular expression over the joined
+  arguments), and can be told to fail.
+* ``GIT_WRAPPER`` is a thin ``git`` that records every call and forwards it to the real
+  git. It only injects three behaviours: the URL of ``origin`` (the real ``origin`` is a
+  local bare repository), the answer of ``git --version`` and of ``git ls-remote``, and a
+  failure of one named subcommand.
+* ``ScratchRepo`` builds a real scratch repository in a pytest temporary directory: a
+  bare ``origin``, a seed clone that makes commits, and a ``work`` clone the script runs
+  in, with development, staging and release branches under the role names it was given.
+
+Nothing here touches the network, a real GitHub repository or the operator's
+``~/.claude``. ``GIT_CONFIG_GLOBAL=/dev/null``, ``GIT_CONFIG_NOSYSTEM=1`` and a fixed
+author and committer are set for every git call.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+import re
+import secrets
+import shutil
+import string
+import subprocess
+import sys
+from dataclasses import dataclass
+from pathlib import Path
+
+GIT = shutil.which("git")
+BASH = shutil.which("bash")
+JQ = shutil.which("jq")
+
+REPO_SLUG = "acme/widgets"
+FAKE_ORIGIN_URL = f"git@github.com:{REPO_SLUG}.git"
+
+# ---------------------------------------------------------------------------
+# Role names
+# ---------------------------------------------------------------------------
+
+
+@dataclass(frozen=True)
+class Roles:
+    """The three branch names a fixture repository uses for the three roles."""
+
+    development: str
+    staging: str
+    release: str
+
+    def args(self) -> list[str]:
+        return [
+            "--development",
+            self.development,
+            "--staging",
+            self.staging,
+            "--release",
+            self.release,
+        ]
+
+
+def _word(n: int = 6) -> str:
+    return "".join(secrets.choice(string.ascii_lowercase) for _ in range(n))
+
+
+def random_roles() -> Roles:
+    """Random-looking role names; the staging one holds a slash on purpose."""
+    return Roles(
+        development=f"{_word()}{secrets.randbelow(90) + 10}",
+        staging=f"{_word(4)}/{_word(5)}",
+        release=_word(7),
+    )
+
+
+# ---------------------------------------------------------------------------
+# The fake gh
+# ---------------------------------------------------------------------------
+
+FAKE_GH = r"""
+import json
+import os
+import re
+import sys
+
+STATE = os.environ["FAKE_GH_STATE"]
+CALLS = os.environ["FAKE_GH_CALLS"]
+argv = sys.argv[1:]
+
+with open(CALLS, "a", encoding="utf-8") as fh:
+    fh.write(json.dumps(argv) + "\n")
+
+with open(STATE, encoding="utf-8") as fh:
+    state = json.load(fh)
+
+
+def answer(resp):
+    out = resp.get("stdout", "")
+    if not isinstance(out, str):
+        out = json.dumps(out)
+    sys.stdout.write(out)
+    sys.stderr.write(resp.get("stderr", ""))
+    sys.exit(resp.get("code", 0))
+
+
+if state.get("fail_all"):
+    answer(state["fail_all"])
+
+text = " ".join(argv)
+for rule in reversed(state["rules"]):
+    if re.search(rule["pattern"], text):
+        i = min(rule["used"], len(rule["responses"]) - 1)
+        rule["used"] += 1
+        with open(STATE, "w", encoding="utf-8") as fh:
+            json.dump(state, fh)
+        answer(rule["responses"][i])
+
+sys.stderr.write("fake gh: no response for: " + text + "\n")
+sys.exit(1)
+"""
+
+GIT_WRAPPER = """#!/bin/bash
+# Records every git call (arguments joined by the unit separator) and forwards it.
+{ printf '%s\\037' "$@"; printf '\\n'; } >> "$FAKE_GIT_LOG"
+# FAKE_ORIGIN_URL: the answer of 'git remote get-url origin' ('none' means no origin).
+if [ "${1:-}" = "remote" ] && [ "${2:-}" = "get-url" ] && [ "${3:-}" = "origin" ] \\
+    && [ -n "${FAKE_ORIGIN_URL:-}" ]; then
+    if [ "$FAKE_ORIGIN_URL" = "none" ]; then
+        exit 2
+    fi
+    printf '%s\\n' "$FAKE_ORIGIN_URL"
+    exit 0
+fi
+# FAKE_GIT_VERSION: the line printed for 'git --version'.
+if [ "${1:-}" = "--version" ] && [ -n "${FAKE_GIT_VERSION:-}" ]; then
+    printf '%s\\n' "$FAKE_GIT_VERSION"
+    exit 0
+fi
+# FAKE_GIT_LS_REMOTE: the text printed for any 'git ls-remote' call; FAIL exits 128.
+if [ "${1:-}" = "ls-remote" ] && [ -n "${FAKE_GIT_LS_REMOTE+x}" ]; then
+    if [ "$FAKE_GIT_LS_REMOTE" = "FAIL" ]; then
+        echo "fatal: unable to access remote" >&2
+        exit 128
+    fi
+    [ -z "$FAKE_GIT_LS_REMOTE" ] || printf '%s\\n' "$FAKE_GIT_LS_REMOTE"
+    exit 0
+fi
+# FAKE_GIT_FAIL_SUBCOMMAND: a call whose first argument is this word fails with 128.
+if [ -n "${FAKE_GIT_FAIL_SUBCOMMAND:-}" ] && [ "${1:-}" = "$FAKE_GIT_FAIL_SUBCOMMAND" ]; then
+    echo "fatal: injected failure of git $1" >&2
+    exit 128
+fi
+exec "$REAL_GIT" "$@"
+"""
+
+
+class FakeGh:
+    """A fake ``gh`` executable with a per-test response table.
+
+    ``on(pattern, ...)`` adds a rule: a regular expression searched in the call's
+    arguments joined by one space. When several rules match, the one added last wins.
+    ``on_seq`` answers a repeated call with a list of responses in order (the last one
+    repeats). ``fail_all`` makes every call fail whatever the table says. A call no
+    rule matches exits 1 with a message on stderr.
+    """
+
+    def __init__(self, bin_dir: Path, root: Path) -> None:
+        self.bin_dir = bin_dir
+        self.state_path = root / "gh-state.json"
+        self.calls_path = root / "gh-calls.jsonl"
+        self.state: dict = {"rules": [], "fail_all": None}
+        bin_dir.mkdir(parents=True, exist_ok=True)
+        exe = bin_dir / "gh"
+        exe.write_text(f"#!{sys.executable}\n{FAKE_GH}", encoding="utf-8")
+        exe.chmod(0o755)
+        self.calls_path.write_text("", encoding="utf-8")
+        self._save()
+
+    def _save(self) -> None:
+        self.state_path.write_text(json.dumps(self.state), encoding="utf-8")
+
+    def env(self) -> dict[str, str]:
+        return {
+            "FAKE_GH_STATE": str(self.state_path),
+            "FAKE_GH_CALLS": str(self.calls_path),
+        }
+
+    def on(
+        self,
+        pattern: str,
+        stdout: object = "",
+        stderr: str = "",
+        code: int = 0,
+    ) -> None:
+        self.on_seq(pattern, [{"stdout": stdout, "stderr": stderr, "code": code}])
+
+    def on_seq(self, pattern: str, responses: list[dict]) -> None:
+        self.state["rules"].append(
+            {"pattern": pattern, "responses": responses, "used": 0}
+        )
+        self._save()
+
+    def fail(
+        self, pattern: str, stderr: str = "fake gh failure", code: int = 1
+    ) -> None:
+        self.on(pattern, stderr=stderr, code=code)
+
+    def fail_all(self, stderr: str = "fake gh failure", code: int = 1) -> None:
+        self.state["fail_all"] = {"stdout": "", "stderr": stderr, "code": code}
+        self._save()
+
+    def calls(self) -> list[list[str]]:
+        text = self.calls_path.read_text(encoding="utf-8")
+        return [json.loads(line) for line in text.splitlines() if line.strip()]
+
+
+# ---------------------------------------------------------------------------
+# The scratch repository
+# ---------------------------------------------------------------------------
+
+
+@dataclass
+class Result:
+    stdout: str
+    stderr: str
+    code: int
+
+    @property
+    def lines(self) -> list[str]:
+        return self.stdout.splitlines()
+
+    @property
+    def line(self) -> str:
+        assert len(self.lines) == 1, f"expected one stdout line: {self.stdout!r}"
+        return self.lines[0]
+
+
+def version_files(
+    version: str, unreleased: tuple[str, ...] = (), previous: str = "6.1.0"
+) -> dict[str, str]:
+    """The three files a version check reads, all saying ``version``."""
+    entries = "".join(f"- {line}\n" for line in unreleased)
+    return {
+        "pyproject.toml": f'[project]\nname = "demo"\nversion = "{version}"\n',
+        "src/superclaude/__init__.py": f'__version__ = "{version}"\n',
+        "CHANGELOG.md": (
+            "# Changelog\n\n## [Unreleased]\n\n"
+            f"{entries}{chr(10) if entries else ''}"
+            f"## [{version}] - 2026-12-01\n\n- the {version} change\n\n"
+            f"## [{previous}] - 2026-11-18\n\n- the old change\n"
+        ),
+    }
+
+
+class ScratchRepo:
+    """A scratch git world: bare ``origin``, a ``seed`` clone, a ``work`` clone.
+
+    Built state (the "ready" candidate): the release and staging branches sit on the
+    base commit (version 6.1.0), the development branch holds one more commit, the
+    candidate ``x`` (version 6.2.0, empty ``[Unreleased]``). ``work`` is a clone made
+    after that, so it is already fetched. Tests change ``origin`` through ``commit``,
+    ``push_branch``, ``delete_remote_branch`` and ``tag_origin`` and call ``fetch`` when
+    the clone should see it. The fake ``gh`` answers that the staging branch exists.
+    """
+
+    def __init__(self, root: Path, roles: Roles | None = None) -> None:
+        self.root = root
+        self.roles = roles or random_roles()
+        self.origin = root / "origin.git"
+        self.seed = root / "seed"
+        self.work = root / "work"
+        self.bin_dir = root / "bin"
+        self.home = root / "home"
+        self.tmp = root / "tmp"
+        self.git_log = root / "git-calls.log"
+        for d in (self.home, self.tmp):
+            d.mkdir(parents=True, exist_ok=True)
+        self.git_log.write_text("", encoding="utf-8")
+        self.gh = FakeGh(self.bin_dir, root)
+        wrapper = self.bin_dir / "git"
+        wrapper.write_text(GIT_WRAPPER, encoding="utf-8")
+        wrapper.chmod(0o755)
+        self.extra_env: dict[str, str] = {}
+        self._build()
+        self.gh_staging_exists(True)
+
+    # -- plumbing ---------------------------------------------------------
+
+    def env(self, **extra: str) -> dict[str, str]:
+        system_dirs = ["/usr/bin", "/bin"]
+        for tool in ("git", "jq", "bash"):
+            found = shutil.which(tool)
+            if found and str(Path(found).parent) not in system_dirs:
+                system_dirs.append(str(Path(found).parent))
+        env = {
+            "PATH": os.pathsep.join([str(self.bin_dir), *system_dirs]),
+            "HOME": str(self.home),
+            "TMPDIR": str(self.tmp),
+            "LC_ALL": "C",
+            "GIT_CONFIG_GLOBAL": "/dev/null",
+            "GIT_CONFIG_NOSYSTEM": "1",
+            "GIT_AUTHOR_NAME": "Release Test",
+            "GIT_AUTHOR_EMAIL": "release-test@example.com",
+            "GIT_COMMITTER_NAME": "Release Test",
+            "GIT_COMMITTER_EMAIL": "release-test@example.com",
+            "GIT_TERMINAL_PROMPT": "0",
+            "REAL_GIT": str(GIT),
+            "FAKE_GIT_LOG": str(self.git_log),
+            "FAKE_ORIGIN_URL": FAKE_ORIGIN_URL,
+            # Canary values: no script may print them.
+            "GH_TOKEN": "canary-gh-token-0001",
+            **self.gh.env(),
+        }
+        env.update(self.extra_env)
+        env.update(extra)
+        return env
+
+    def git(self, cwd: Path, *args: str, check: bool = True) -> str:
+        """The real git (no wrapper, no fake origin URL) for building and reading."""
+        env = {k: v for k, v in self.env().items() if k != "FAKE_ORIGIN_URL"}
+        res = subprocess.run(
+            [str(GIT), *args],
+            cwd=cwd,
+            env=env,
+            text=True,
+            capture_output=True,
+            timeout=60,
+        )
+        if check and res.returncode != 0:
+            raise AssertionError(f"git {args} failed: {res.stderr}")
+        return res.stdout.strip()
+
+    def run(
+        self,
+        script: Path,
+        *args: str,
+        cwd: Path | None = None,
+        env: dict[str, str] | None = None,
+    ) -> Result:
+        """Run ``script`` itself (its shebang and mode are part of the test)."""
+        res = subprocess.run(
+            [str(script), *args],
+            cwd=cwd or self.work,
+            env={**self.env(), **(env or {})},
+            text=True,
+            capture_output=True,
+            stdin=subprocess.DEVNULL,
+            timeout=120,
+        )
+        return Result(res.stdout, res.stderr, res.returncode)
+
+    # -- building ---------------------------------------------------------
+
+    def _write(self, files: dict[str, str | None]) -> None:
+        for name, text in files.items():
+            path = self.seed / name
+            if text is None:
+                path.unlink(missing_ok=True)
+                continue
+            path.parent.mkdir(parents=True, exist_ok=True)
+            path.write_text(text, encoding="utf-8")
+
+    def _build(self) -> None:
+        r = self.roles
+        self.git(self.root, "init", "--bare", "-b", r.development, str(self.origin))
+        self.git(self.root, "init", "-b", r.release, str(self.seed))
+        self.git(self.seed, "remote", "add", "origin", str(self.origin))
+        self._write(version_files("6.1.0", previous="6.0.0"))
+        self.git(self.seed, "add", "-A")
+        self.git(self.seed, "commit", "-q", "-m", "base: version 6.1.0")
+        self.base = self.git(self.seed, "rev-parse", "HEAD")
+        self.git(self.seed, "branch", r.staging)
+        self.git(self.seed, "checkout", "-q", "-b", r.development)
+        self._write(version_files("6.2.0"))
+        self.git(self.seed, "add", "-A")
+        self.git(self.seed, "commit", "-q", "-m", "prep: version 6.2.0")
+        self.x = self.git(self.seed, "rev-parse", "HEAD")
+        self.git(self.seed, "push", "-q", "origin", r.release, r.staging, r.development)
+        self.git(self.root, "clone", "-q", str(self.origin), str(self.work))
+
+    def commit(
+        self,
+        branch: str,
+        files: dict[str, str | None],
+        message: str = "change",
+        start: str | None = None,
+    ) -> str:
+        """Commit ``files`` (None deletes) on ``branch`` in the seed and push it.
+
+        With ``start`` the branch is first (re)created at that commit.
+        """
+        if start is None:
+            self.git(self.seed, "checkout", "-q", branch)
+        else:
+            self.git(self.seed, "checkout", "-q", "-B", branch, start)
+        self._write(files)
+        self.git(self.seed, "add", "-A")
+        self.git(self.seed, "commit", "-q", "-m", message)
+        self.git(self.seed, "push", "-q", "origin", branch)
+        return self.git(self.seed, "rev-parse", "HEAD")
+
+    def push_branch(self, name: str, sha: str) -> None:
+        """Create or force a branch of ``origin`` at ``sha``."""
+        self.git(self.seed, "push", "-q", "-f", "origin", f"{sha}:refs/heads/{name}")
+
+    def delete_remote_branch(self, name: str) -> None:
+        self.git(self.origin, "update-ref", "-d", f"refs/heads/{name}")
+
+    def tag_origin(self, name: str, sha: str) -> None:
+        self.git(self.origin, "tag", name, sha)
+
+    def fetch(self) -> None:
+        """Fetch ``origin`` into ``work`` (without tags), as a clone at rest would."""
+        self.git(self.work, "fetch", "-q", "--no-tags", "origin")
+
+    # -- reading ----------------------------------------------------------
+
+    def local_refs(self) -> list[str]:
+        """Every ref of ``work`` outside ``refs/remotes/``, with its object."""
+        out = self.git(self.work, "for-each-ref", "--format=%(refname) %(objectname)")
+        return [
+            line for line in out.splitlines() if not line.startswith("refs/remotes/")
+        ]
+
+    def remote_refs(self) -> list[str]:
+        out = self.git(self.origin, "for-each-ref", "--format=%(refname) %(objectname)")
+        return out.splitlines()
+
+    def git_calls(self) -> list[list[str]]:
+        """Every call the git wrapper saw, as an argument list."""
+        text = self.git_log.read_text(encoding="utf-8")
+        return [
+            [a for a in line.split("\x1f") if a != ""]
+            for line in text.splitlines()
+            if line
+        ]
+
+    # -- the fake gh ------------------------------------------------------
+
+    def gh_staging_exists(self, exists: bool) -> None:
+        """Answer the read of the staging branch ref: present, or HTTP 404."""
+        path = re.escape(f"repos/{REPO_SLUG}/git/ref/heads/{self.roles.staging}")
+        pattern = rf"api {path}(?: |$)"
+        if exists:
+            self.gh.on(pattern)
+        else:
+            self.gh.on(pattern, stderr="gh: Not Found (HTTP 404)", code=1)
diff --git a/tests/skills/test_release_testing_promote.py b/tests/skills/test_release_testing_promote.py
new file mode 100644
index 000000000..1c16ff7c2
--- /dev/null
+++ b/tests/skills/test_release_testing_promote.py
@@ -0,0 +1,472 @@
+"""Tests for ``scripts/promote.sh`` of the sc-release-testing-protocol skill.
+
+Task 7 covers ``check``: one test per refusal token, the pass case, the usage errors,
+the no-write proof and the text checks on the script. Later tasks append the ``run``
+and ``merge`` tests to this file and reuse ``tests/skills/release_testing_fakes.py``.
+
+Each test builds a real scratch git repository (a bare ``origin``, a seed clone and a
+work clone) in a pytest temporary directory under random role names, and runs the real
+script with a fake ``gh`` and a thin ``git`` first on ``PATH``. No network, no real push.
+"""
+
+from __future__ import annotations
+
+import os
+import re
+from pathlib import Path
+
+import pytest
+
+from tests.skills.release_testing_fakes import (
+    BASH,
+    GIT,
+    JQ,
+    REPO_SLUG,
+    Result,
+    ScratchRepo,
+    random_roles,
+    version_files,
+)
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-release-testing-protocol"
+SCRIPTS_DIR = SKILL_DIR / "scripts"
+PROMOTE = SCRIPTS_DIR / "promote.sh"
+
+pytestmark = pytest.mark.skipif(
+    GIT is None or BASH is None or JQ is None,
+    reason="git, bash and jq are all needed to run the promote script",
+)
+
+EM_DASH = chr(0x2014)
+EN_DASH = chr(0x2013)
+
+
+@pytest.fixture()
+def repo(tmp_path: Path) -> ScratchRepo:
+    return ScratchRepo(tmp_path, random_roles())
+
+
+def check(
+    repo: ScratchRepo,
+    commit: str | None = None,
+    *,
+    drop: str | None = None,
+    env: dict[str, str] | None = None,
+) -> Result:
+    """Run ``promote.sh check`` for ``commit`` (default: the ready candidate)."""
+    args = ["check", "--commit", commit or repo.x, *repo.roles.args()]
+    if drop is not None:
+        i = args.index(drop)
+        del args[i : i + 2]
+    return repo.run(PROMOTE, *args, env=env)
+
+
+def refused(res: Result, token: str) -> str:
+    """Assert one ``REFUSE <token>:`` line, exit 1, nothing on stderr; return the line."""
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.stderr == ""
+    assert len(res.lines) == 1, res.stdout
+    assert res.line.startswith(f"REFUSE {token}: "), res.line
+    return res.line
+
+
+# The three version_not_ready texts of D3.2, with V and <sha7> filled in.
+ENTRIES_TEXT = (
+    "REFUSE version_not_ready: on {sha7} pyproject.toml says {v} but "
+    "'## [Unreleased]' still holds entries. If the prep PR for {v} is merged and "
+    "development moved since, run '/sc:release-prep {v}' (it prints the prep merge sha) "
+    "and rerun '/sc:release-testing --commit <that sha>'. If prep is not merged, run "
+    "'/sc:release-prep {v}' and merge its PR first."
+)
+TAG_TEXT = (
+    "REFUSE version_not_ready: tag v{v} exists, so no release prep is merged on "
+    "{sha7}; start the next release with '/sc:release-prep' (no version prints a "
+    "proposal)."
+)
+
+
+# ---------------------------------------------------------------------------
+# The pass case
+# ---------------------------------------------------------------------------
+
+
+def test_pass_prints_the_commit_version_and_tree(repo: ScratchRepo) -> None:
+    res = check(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    tree = repo.git(repo.work, "rev-parse", f"{repo.x}^{{tree}}")
+    assert res.line == f"CHECK_OK commit={repo.x} version=6.2.0 tree={tree}"
+    assert res.stderr == ""
+    # The one gh call is a read of a path under repos/<R>/, with <R> read from origin.
+    assert repo.gh.calls() == [
+        ["api", f"repos/{REPO_SLUG}/git/ref/heads/{repo.roles.staging}", "--silent"]
+    ]
+
+
+def test_pass_accepts_a_short_sha_and_a_moved_development(repo: ScratchRepo) -> None:
+    repo.commit(repo.roles.development, {"later.txt": "later\n"}, "development moved")
+    res = check(repo, repo.x[:9])
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.line.startswith(f"CHECK_OK commit={repo.x} ")
+
+
+def test_pass_after_an_earlier_promotion_only(repo: ScratchRepo) -> None:
+    """Staging holding an earlier promotion adds nothing: the merged tree is X's."""
+    earlier = repo.commit(
+        repo.roles.development, {"earlier.txt": "e\n"}, "earlier candidate"
+    )
+    repo.push_branch(repo.roles.staging, earlier)
+    repo.commit(repo.roles.development, version_files("6.3.0"), "prep 6.3.0")
+    later = repo.git(repo.seed, "rev-parse", "HEAD")
+    res = check(repo, later)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert " version=6.3.0 " in res.line
+
+
+# ---------------------------------------------------------------------------
+# One test per refusal token
+# ---------------------------------------------------------------------------
+
+
+def test_no_staging_when_the_remote_has_no_such_branch(repo: ScratchRepo) -> None:
+    repo.delete_remote_branch(repo.roles.staging)  # the clone still holds a stale copy
+    repo.gh_staging_exists(False)
+    refused(check(repo), "no_staging")
+
+
+def test_gh_failed_when_the_staging_read_fails_for_another_reason(
+    repo: ScratchRepo,
+) -> None:
+    repo.gh.fail(r"api repos/", stderr="gh: Server Error (HTTP 500)")
+    line = refused(check(repo), "gh_failed")
+    assert "HTTP 500" in line
+
+
+def test_gh_failed_when_gh_is_told_to_fail_every_call(repo: ScratchRepo) -> None:
+    repo.gh.fail_all("gh: could not reach the server")
+    refused(check(repo), "gh_failed")
+
+
+def test_not_on_development_for_a_commit_on_another_branch(repo: ScratchRepo) -> None:
+    side = repo.commit(
+        "side-" + repo.roles.release, {"side.txt": "s\n"}, "side work", start=repo.base
+    )
+    refused(check(repo, side), "not_on_development")
+
+
+def test_not_on_development_for_an_unknown_commit(repo: ScratchRepo) -> None:
+    refused(check(repo, "0123456789abcdef"), "not_on_development")
+
+
+def test_already_on_staging(repo: ScratchRepo) -> None:
+    repo.push_branch(repo.roles.staging, repo.x)
+    line = refused(check(repo), "already_on_staging")
+    assert "nothing to promote" in line
+
+
+def test_version_not_ready_entries_case(repo: ScratchRepo) -> None:
+    sha = repo.commit(
+        repo.roles.development,
+        version_files("6.2.0", unreleased=("a new change",)),
+        "change after prep",
+    )
+    line = refused(check(repo, sha), "version_not_ready")
+    assert line == ENTRIES_TEXT.format(sha7=sha[:7], v="6.2.0")
+    assert "/sc:release-prep 6.2.0" in line
+    assert "--commit <that sha>" in line
+
+
+@pytest.mark.parametrize("how", ["on origin", "injected ls-remote"])
+def test_version_not_ready_tag_case(repo: ScratchRepo, how: str) -> None:
+    env = None
+    if how == "on origin":
+        repo.tag_origin("v6.2.0", repo.x)
+    else:
+        env = {"FAKE_GIT_LS_REMOTE": f"{repo.x}\trefs/tags/v6.2.0"}
+    line = refused(check(repo, env=env), "version_not_ready")
+    assert line == TAG_TEXT.format(sha7=repo.x[:7], v="6.2.0")
+    assert "/sc:release-prep" in line
+    assert "--commit" not in line
+
+
+def test_the_tag_case_wins_when_entries_and_the_tag_both_apply(
+    repo: ScratchRepo,
+) -> None:
+    """A tagged version with new entries is the next release, not an open prep."""
+    sha = repo.commit(
+        repo.roles.development,
+        version_files("6.2.0", unreleased=("next change",)),
+        "work after the tagged release",
+    )
+    repo.tag_origin("v6.2.0", repo.x)
+    line = refused(check(repo, sha), "version_not_ready")
+    assert line == TAG_TEXT.format(sha7=sha[:7], v="6.2.0")
+
+
+@pytest.mark.parametrize(
+    ("changed", "name"),
+    [
+        (
+            {"src/superclaude/__init__.py": '__version__ = "6.2.1"\n'},
+            "src/superclaude/__init__.py",
+        ),
+        (
+            {"CHANGELOG.md": version_files("6.3.0")["CHANGELOG.md"]},
+            "CHANGELOG.md",
+        ),
+    ],
+)
+def test_version_not_ready_file_case(
+    repo: ScratchRepo, changed: dict[str, str | None], name: str
+) -> None:
+    sha = repo.commit(repo.roles.development, changed, "versions drift apart")
+    line = refused(check(repo, sha), "version_not_ready")
+    assert f"on {sha[:7]} {name} says " in line
+    assert "but pyproject.toml says 6.2.0" in line
+    assert "'/sc:release-prep 6.2.0'" in line
+    assert "--commit" not in line
+    other = {"CHANGELOG.md", "src/superclaude/__init__.py"} - {name}
+    assert not any(o in line for o in other)
+
+
+def test_staging_differs_when_staging_holds_a_fix_development_lacks(
+    repo: ScratchRepo,
+) -> None:
+    repo.commit(repo.roles.staging, {"fix.txt": "a fix\n"}, "fix on staging only")
+    line = refused(check(repo), "staging_differs")
+    assert "open a pull request from staging into development" in line
+
+
+def test_staging_differs_when_the_merge_conflicts(repo: ScratchRepo) -> None:
+    repo.commit(
+        repo.roles.staging,
+        {"pyproject.toml": '[project]\nname = "demo"\nversion = "6.1.1"\n'},
+        "fix that touches the version line",
+    )
+    line = refused(check(repo), "staging_differs")
+    assert "conflicts" in line
+
+
+def test_release_not_contained(repo: ScratchRepo) -> None:
+    repo.commit(repo.roles.release, {"hotfix.txt": "h\n"}, "release only change")
+    line = refused(check(repo), "release_not_contained")
+    assert repo.roles.release in line
+
+
+@pytest.mark.parametrize(
+    "version", ["git version 2.37.9", "git version 1.9.0", "git version x"]
+)
+def test_git_old(repo: ScratchRepo, version: str) -> None:
+    res = check(repo, env={"FAKE_GIT_VERSION": version})
+    refused(res, "git_old")
+    # It stops before the first read of the remote.
+    assert not [c for c in repo.git_calls() if c[0] in {"fetch", "ls-remote"}]
+    assert repo.gh.calls() == []
+
+
+@pytest.mark.parametrize(
+    "version", ["git version 2.38.0", "git version 2.47.3 (Apple)"]
+)
+def test_git_new_enough_passes(repo: ScratchRepo, version: str) -> None:
+    res = check(repo, env={"FAKE_GIT_VERSION": version})
+    assert res.code == 0, (res.stdout, res.stderr)
+
+
+def test_git_failed_when_the_fetch_fails(repo: ScratchRepo) -> None:
+    refused(check(repo, env={"FAKE_GIT_FAIL_SUBCOMMAND": "fetch"}), "git_failed")
+
+
+def test_git_failed_when_the_tag_listing_fails(repo: ScratchRepo) -> None:
+    refused(check(repo, env={"FAKE_GIT_LS_REMOTE": "FAIL"}), "git_failed")
+
+
+@pytest.mark.parametrize("url", ["none", "/srv/not/a/github/url", "git@example.com:x"])
+def test_no_origin_when_the_origin_url_is_not_github(
+    repo: ScratchRepo, url: str
+) -> None:
+    refused(check(repo, env={"FAKE_ORIGIN_URL": url}), "no_origin")
+
+
+def test_the_repository_is_read_from_the_url_of_origin(repo: ScratchRepo) -> None:
+    repo.gh.on(r"repos/other/place/", stdout="")
+    check(repo, env={"FAKE_ORIGIN_URL": "https://github.com/other/place.git"})
+    assert repo.gh.calls()[0][1].startswith("repos/other/place/")
+
+
+# ---------------------------------------------------------------------------
+# Usage errors
+# ---------------------------------------------------------------------------
+
+
+@pytest.mark.parametrize(
+    "drop", ["--commit", "--development", "--staging", "--release"]
+)
+def test_a_missing_argument_is_a_usage_error(repo: ScratchRepo, drop: str) -> None:
+    res = check(repo, drop=drop)
+    assert res.code == 2
+    assert res.stdout == ""
+    assert f"missing {drop}" in res.stderr
+    assert "usage:" in res.stderr
+    # Nothing is read before the arguments are known.
+    assert repo.git_calls() == []
+    assert repo.gh.calls() == []
+
+
+@pytest.mark.parametrize(
+    "argv",
+    [
+        [],
+        ["frobnicate"],
+        ["check", "--bogus", "x"],
+        ["check", "--pr", "3"],
+        ["check", "--commit"],
+        ["check", "--commit", "not-hex"],
+        ["check", "--commit", "abc"],
+        ["check", "--development", "--staging"],
+        ["check", "--development", "-x", "--staging", "s", "--release", "r"],
+        ["check", "--development", "a..b", "--staging", "s", "--release", "r"],
+        ["check", "--development", "", "--staging", "s", "--release", "r"],
+    ],
+)
+def test_bad_arguments_are_a_usage_error(repo: ScratchRepo, argv: list[str]) -> None:
+    res = repo.run(PROMOTE, *argv)
+    assert res.code == 2, (res.stdout, res.stderr)
+    assert res.stdout == ""
+    assert "usage:" in res.stderr
+    assert repo.git_calls() == []
+
+
+# ---------------------------------------------------------------------------
+# check writes nothing
+# ---------------------------------------------------------------------------
+
+READ_ONLY_GIT = {
+    "--version",
+    "remote",
+    "fetch",
+    "rev-parse",
+    "merge-base",
+    "merge-tree",
+    "show",
+    "ls-remote",
+}
+GH_WRITE_FLAGS = {"-X", "--method", "-f", "-F", "--field", "--raw-field", "--input"}
+
+
+@pytest.mark.parametrize("outcome", ["pass", "refusal"])
+def test_check_creates_or_moves_no_ref_and_writes_no_remote(
+    repo: ScratchRepo, outcome: str
+) -> None:
+    if outcome == "refusal":
+        repo.commit(repo.roles.staging, {"fix.txt": "f\n"}, "fix on staging only")
+    # A tag that only origin has: a plain 'git fetch' would follow it into refs/tags/.
+    repo.tag_origin("v0.0.1", repo.base)
+    repo.fetch()  # the clone is fetched first, so check's own fetch changes nothing
+    before_local = repo.local_refs()
+    before_remote = repo.remote_refs()
+    before_remote_tracking = repo.git(
+        repo.work, "for-each-ref", "--format=%(refname) %(objectname)", "refs/remotes/"
+    )
+    res = check(repo)
+    assert res.code == (0 if outcome == "pass" else 1), (res.stdout, res.stderr)
+    assert repo.local_refs() == before_local
+    assert not any(r.startswith("refs/tags/") for r in repo.local_refs()), (
+        "check must not fetch tags"
+    )
+    assert repo.remote_refs() == before_remote
+    assert (
+        repo.git(
+            repo.work,
+            "for-each-ref",
+            "--format=%(refname) %(objectname)",
+            "refs/remotes/",
+        )
+        == before_remote_tracking
+    )
+    assert repo.git(repo.work, "status", "--porcelain") == ""
+    # Only read-only git subcommands ran, and the gh calls were plain reads.
+    assert {c[0] for c in repo.git_calls()} <= READ_ONLY_GIT
+    for call in repo.gh.calls():
+        assert call[0] == "api"
+        assert not GH_WRITE_FLAGS & set(call)
+        assert call[1].startswith(f"repos/{REPO_SLUG}/")
+
+
+# ---------------------------------------------------------------------------
+# Text checks on the script and the harness
+# ---------------------------------------------------------------------------
+
+# Built by joining so that this file does not type the words it forbids.
+BRANCH_WORDS = ["integ" + "ration", "mas" + "ter", "ma" + "in"]
+BANNED_FLAGS = [
+    "--" + w for w in ("ad" + "min", "squ" + "ash", "reb" + "ase", "au" + "to")
+]
+BANNED_FLAGS.append("--delete-" + "branch")
+
+HARNESS_FILES = [
+    Path(__file__).with_name("release_testing_fakes.py"),
+    Path(__file__),
+]
+
+
+def script_files() -> list[Path]:
+    return sorted(p for p in SCRIPTS_DIR.iterdir() if p.is_file())
+
+
+def test_promote_is_executable_and_has_a_shebang() -> None:
+    assert os.access(PROMOTE, os.X_OK)
+    assert PROMOTE.read_text(encoding="utf-8").startswith("#!/bin/bash\n")
+
+
+def test_no_file_types_a_branch_name() -> None:
+    pattern = re.compile(r"\b(" + "|".join(BRANCH_WORDS) + r")\b")
+    for path in [*script_files(), *HARNESS_FILES]:
+        hits = pattern.findall(path.read_text(encoding="utf-8"))
+        assert not hits, (path.name, hits)
+    # A remote ref is always built from a variable, never from a typed name.
+    for path in script_files():
+        text = path.read_text(encoding="utf-8")
+        assert not re.search(r"origin/[A-Za-z0-9]", text), path.name
+
+
+def test_no_script_holds_a_banned_flag() -> None:
+    for path in script_files():
+        text = path.read_text(encoding="utf-8")
+        for flag in BANNED_FLAGS:
+            assert flag not in text, (path.name, flag)
+
+
+def test_no_script_reads_the_identity_file() -> None:
+    for path in script_files():
+        text = path.read_text(encoding="utf-8")
+        assert "branch-roles" not in text, path.name
+        assert ".github/" not in text, path.name
+
+
+def test_scripts_name_no_source_tree_path_and_no_dashes() -> None:
+    for path in [*script_files(), *HARNESS_FILES]:
+        text = path.read_text(encoding="utf-8")
+        assert EM_DASH not in text and EN_DASH not in text, path.name
+    for path in script_files():
+        assert "src/superclaude/skills" not in path.read_text(encoding="utf-8")
+
+
+def test_every_gh_call_reads_a_repos_path_of_origin() -> None:
+    text = PROMOTE.read_text(encoding="utf-8")
+    # A call is a line that runs gh: at the start of a command or inside $( ).
+    calls = [
+        line
+        for line in text.splitlines()
+        if re.search(r"(^\s*|\$\(|\|\s*)gh\s", line)
+        and not line.lstrip().startswith("#")
+    ]
+    assert calls, "promote.sh should call gh"
+    for line in calls:
+        assert 'gh api "repos/$R/' in line, line
+
+
+def test_the_fixture_roles_are_not_typed_in_the_script() -> None:
+    text = PROMOTE.read_text(encoding="utf-8")
+    roles = random_roles()
+    for value in (roles.development, roles.staging, roles.release):
+        assert value not in text

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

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
