6d8b738f642767d938176228585a815f323da8c0
Review one task for spec compliance.

Task brief: (the task text below; its acceptance criteria are the bullets under 'Acceptance criteria:', numbered T2.AC1, T2.AC2 ... in order; the plan is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/TASK-WF-issue1471Release-20261219-152655.md and the spec it answers is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/source.md)
## Task 2: Add `scripts/preflight.sh`

Depends on: Task 1

Create `<skill>/scripts/preflight.sh`, one job: every check of Wave 0 and of step 0 of Wave 1 in `<skill>/SKILL.md`, then one output line. It sources `common.sh`, takes only the optional `--commit <sha>` (through `parse_flags`), and runs from the repository root. In this order it:
- reads `origin` with `origin_repo` (refuses `no_origin` and `upstream_origin`, before any `gh` call);
- reads the three roles with `git config -f .github/branch-roles.conf --get roles.development|staging|release`, each a plain branch name by the rule `parse_flags` applies to `--staging` (refuses `no_role` and names what to add);
- refuses `gh_auth` when `gh auth status` fails, and `no_jq` when `jq` is missing;
- runs `git fetch --no-tags origin`, resolves `--commit` (refuses `not_on_development` when it is not a commit), and reads the version `V` from the `version = "..."` line of `pyproject.toml` at that commit, else at `origin/<development>`;
- finds the merged prep pull request: without `--commit`, runs `propose V` through `prep_at` (with `PREP_WITH_GH=1`) on a checkout of `origin/<development>` and takes `pr=<n>` from `PREP_PR_MERGED`; with `--commit C`, takes `n` from the pull request merged into the development branch whose merge commit is C (`gh api repos/<R>/commits/<C>/pulls`) and runs `propose V --pr <n>` first, as step 0 does today;
- reads the merge commit `M` of that pull request (`gh pr view <n> --repo <R> --json mergeCommit`) and runs `check V --pr <n>` through `prep_at` on `M`, so the checker that runs is the copy in the merged prep commit and never the working tree's (security correction of pull request 1483); only `PREP_MERGED` passes, and its `commit=` is the commit to test unless `--commit` was typed;
- makes the private temporary folder with `mktemp -d` (not removed; the session uses it as `$WORK`).

It prints exactly one stdout line, exit 0: `PREFLIGHT repo=<R> development=<d> staging=<s> release=<r> version=<V> commit=<40 hex> work=<dir>`; or one `REFUSE <token>: <what to do>` line, exit 1 (any other prep result is `REFUSE prep: <the RELEASE_PREP line>`; the line is clipped with `clip`). Usage text goes to stderr, exit 2. The header comment of the script states the usage and the output in the style of `promote.sh`, and no more.

Add two tests to `tests/skills/test_release_testing_promote.py` using the fakes in `tests/skills/release_testing_fakes.py`: one run that prints the `PREFLIGHT` line with the commit and version of a merged prep pull request, and one refusal (the upstream origin). They also show that the checker run is the merge commit's copy, not the working tree's, in the one pass test.

Acceptance criteria:
- `<skill>/scripts/preflight.sh` exists and is executable, sources `common.sh`, calls `prep_at` for both `release_prep.py` calls and never runs `scripts/release_prep.py` from the working tree.
- The pass test prints the `PREFLIGHT` line and the refusal test prints one `REFUSE` line; both are in `tests/skills/test_release_testing_promote.py`; no other preflight test is added.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:122

Global constraints:
## Constraints

- Build small (issue order of Clay, 18 Dec). Delete first. Reuse `common.sh`, `promote.sh`, `record.sh`, `sc-closeout-protocol/scripts/branch-landed.sh` and the issue settings helper's `--no-assign`; write no new wait script. The only new script is `scripts/preflight.sh`.
- One small test per behaviour the issue names, added to an existing test file; a section that is removed takes its tests with it. No test pins the wording of skill or command prose, no test per error code, no matrix of edge cases. `/sc:iteration-plan` and `/sc:iteration-clickup` are not models for anything here; the models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Skill text says the steps and what to tell the person; it does not restate a script verb by verb, and it adds no new rule about how skills are designed.
- Every changed text is plain English with no em or en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Edit `src/superclaude/` only, never the gitignored `.claude/` copies. Not changed: `refs/helpers.md` (it names no removed rule), `docs/designs/sc-release-testing.md` and `docs/testing/v6.4.*` (history).
- All skill paths below are relative to `src/superclaude/skills/sc-release-testing-protocol/` and written `<skill>/...`.

Start sha: 6d8b738f642767d938176228585a815f323da8c0
Diff against the start snapshot:
```diff
diff --git a/tests/skills/release_testing_fakes.py b/tests/skills/release_testing_fakes.py
index bdbcbe954..28d7f2654 100644
--- a/tests/skills/release_testing_fakes.py
+++ b/tests/skills/release_testing_fakes.py
@@ -299,6 +299,12 @@ import re
 import subprocess
 import sys
 
+if sys.argv[1] == "propose":  # preflight.sh: the merged prep pull request
+    print(f"RELEASE_PREP PREP_PR_MERGED version=6.2.0 pr={os.environ.get('FAKE_PREP_PR', '7')} next: ok")
+    sys.exit(0)
+if "--pr" in sys.argv and "--at" not in sys.argv:  # preflight.sh: the merge commit to test
+    print(f"RELEASE_PREP PREP_MERGED version=6.2.0 pr=7 commit={os.environ['FAKE_PREP_COMMIT']} next: ok")
+    sys.exit(0)
 at = sys.argv[sys.argv.index("--at") + 1]
 if os.environ.get("FAKE_PREP_FETCH_TAGS"):  # what the real checker does first
     subprocess.run(["git", "fetch", "origin", "--tags", "--quiet"], check=False)
diff --git a/tests/skills/test_release_testing_promote.py b/tests/skills/test_release_testing_promote.py
index 2cf8b3832..c20f4c0dd 100644
--- a/tests/skills/test_release_testing_promote.py
+++ b/tests/skills/test_release_testing_promote.py
@@ -377,6 +377,58 @@ def test_check_runs_the_checker_of_the_candidate_and_not_the_working_tree(
     assert repo.git(repo.work, "worktree", "list").count("\n") == 0
 
 
+# ---------------------------------------------------------------------------
+# preflight.sh
+# ---------------------------------------------------------------------------
+
+PREFLIGHT = SCRIPTS_DIR / "preflight.sh"
+
+
+def write_roles(repo: ScratchRepo) -> None:
+    r = repo.roles
+    folder = repo.work / ".github"
+    folder.mkdir(exist_ok=True)
+    (folder / "branch-roles.conf").write_text(
+        f"[roles]\n\tdevelopment = {r.development}\n\tstaging = {r.staging}\n"
+        f"\trelease = {r.release}\n",
+        encoding="utf-8",
+    )
+
+
+def test_preflight_prints_one_line_for_a_merged_prep_pull_request(
+    repo: ScratchRepo,
+) -> None:
+    write_roles(repo)
+    # a changed checker in the working tree must not run: only the merged commit's copy does
+    marker = repo.root / "working-tree-checker-ran"
+    (repo.work / "scripts" / "release_prep.py").write_text(
+        f"open({str(marker)!r}, 'w').close()\n", encoding="utf-8"
+    )
+    repo.gh.on(r"^auth status")
+    repo.gh.on(
+        rf"^pr view 7 --repo {REPO_SLUG} --json mergeCommit",
+        stdout={"mergeCommit": {"oid": repo.x}},
+    )
+    res = repo.run(PREFLIGHT, env={"FAKE_PREP_COMMIT": repo.x})
+    assert res.code == 0, (res.stdout, res.stderr)
+    r = repo.roles
+    work = res.line.rsplit(" work=", 1)[1]
+    assert res.line == (
+        f"PREFLIGHT repo={REPO_SLUG} development={r.development} staging={r.staging} "
+        f"release={r.release} version=6.2.0 commit={repo.x} work={work}"
+    )
+    assert Path(work).is_dir() and not marker.exists()
+    assert repo.git(repo.work, "worktree", "list").count("\n") == 0
+
+
+def test_preflight_refuses_the_public_upstream_before_any_gh_call(
+    repo: ScratchRepo,
+) -> None:
+    res = repo.run(PREFLIGHT, env={"FAKE_ORIGIN_URL": UPSTREAM_ORIGIN_URL})
+    refused(res, "upstream_origin")
+    assert repo.gh.calls() == []
+
+
 # ---------------------------------------------------------------------------
 # Text checks on the script and the harness
 # ---------------------------------------------------------------------------
@@ -422,7 +474,10 @@ def test_no_script_holds_a_banned_flag() -> None:
 
 
 def test_no_script_reads_the_identity_file() -> None:
+    # preflight.sh is the one script that reads it: it reads the three roles once (Wave 0)
     for path in script_files():
+        if path == PREFLIGHT:
+            continue
         text = path.read_text(encoding="utf-8")
         assert "branch-roles" not in text, path.name
         assert ".github/" not in text, path.name
diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index e2203b046..a15147119 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -565,6 +565,8 @@ def test_a_library_is_sourced_has_no_dispatcher_and_writes_nothing() -> None:
         assert "branch-roles" not in text, name
         assert "\ndispatch() {" not in text, name
         code = "\n".join(code_lines(name))
+        # prep_at makes a private detached checkout and removes it again (the one write of the library)
+        code = re.sub(r"^prep_at\(\) \{.*?^\}\n", "", code, flags=re.M | re.S)
         assert WRITE_CALL.findall(code) == [], name
     assert WRITE_CALL.search("gh issue create --repo x")  # the rule is not empty
 
--- new file src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh (full contents) ---
#!/bin/bash
# preflight.sh: every check of Wave 0 and of the prep check of Wave 1, in one call.
#
# Usage   : preflight.sh [--commit <sha>]     (run from the repository root)
# Output  : one stdout line, exit 0:
#   PREFLIGHT repo=<R> development=<role> staging=<role> release=<role> version=<V> commit=<40 hex> work=<dir>
#           or one line, exit 1:  REFUSE <token>: <what to do>
#           usage text on stderr only, exit 2
# Tokens  : no_origin upstream_origin (origin_repo), no_role gh_auth no_jq, not_on_development,
#           gh_failed, prep (the merged prep pull request is not ready: the RELEASE_PREP line follows).
# Contract: reads origin, the identity file of the branch roles, gh auth status, the version of
#           pyproject.toml, and runs release_prep.py propose and check --pr as the commit holds
#           it (prep_at in common.sh, a private detached checkout, never the working tree's copy).
#           It writes only the remote-tracking refs that git fetch --no-tags origin brings, the
#           temporary prep checkouts that prep_at removes again, and the private work folder,
#           which stays for the session to use and to remove at the end.

set -u -o pipefail

SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
# shellcheck source=common.sh
. "$SELF_DIR/common.sh"
USAGE_LINES=('usage: preflight.sh [--commit <sha>]')
SUBCMD=preflight

# read_role <name> <variable>: the plain branch name of roles.<name>, else refuse no_role.
read_role() {
    local v
    v=$(git config -f "$TOP/.github/branch-roles.conf" --get "roles.$1" </dev/null 2>/dev/null) || v=""
    [[ "$v" =~ ^[A-Za-z0-9._/-]+$ ]] && [[ "$v" != -* ]] && [[ "$v" != *..* ]] ||
        refuse no_role "roles.$1 is missing or is not a plain branch name in .github/branch-roles.conf: add it, then run again."
    printf -v "$2" '%s' "$v"
}

parse_flags "commit" "$@"
origin_repo
TOP=$(git rev-parse --show-toplevel </dev/null 2>/dev/null) || refuse gh_failed "this is not a git checkout"
read_role development DEV
read_role staging STG
read_role release REL
gh auth status </dev/null >/dev/null 2>&1 || refuse gh_auth "gh is not logged in: run gh auth login, then run again."
command -v jq >/dev/null 2>&1 || refuse no_jq "jq is not installed: install it, then run again."
git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse gh_failed "git fetch origin failed"

C=""
BASE="origin/$DEV"
if [ -n "$COMMIT" ]; then
    C=$(git rev-parse --verify --quiet "${COMMIT}^{commit}" </dev/null 2>/dev/null) ||
        refuse not_on_development "$COMMIT is not a commit in this checkout, so it is not on the development branch ($DEV)."
    BASE=$C
fi
V=$(git show "$BASE:pyproject.toml" </dev/null 2>/dev/null | sed -n '/^version = "/{s/^version = "\([^"]*\)".*/\1/p;q}')
[ -n "$V" ] || refuse prep "pyproject.toml at ${BASE:0:12} has no version line."

# The prep pull request. With --commit it is the merged pull request into the development branch
# whose merge commit is that commit (so a merged fix pull request is checked too); otherwise propose finds it.
export PREP_WITH_GH=1
N=""
ARGS=(propose "$V")
if [ -n "$C" ]; then
    N=$(gh api "repos/$R/commits/$C/pulls" </dev/null 2>/dev/null |
        jq -r --arg b "$DEV" '[.[]? | select(.merged_at != null and .base.ref == $b)][0].number // empty' 2>/dev/null)
    [[ "$N" =~ ^[0-9]+$ ]] ||
        refuse prep "${C:0:7} is not the merge commit of a merged pull request into the development branch ($DEV)."
    ARGS+=(--pr "$N")
fi
line=$(prep_at "$BASE" "${ARGS[@]}")
case "$line" in
    "RELEASE_PREP PREP_PR_MERGED "*) N=$(sed -n 's/.* pr=\([0-9][0-9]*\).*/\1/p' <<<"$line") ;;
    *) refuse prep "$(clip "${line:-release_prep.py printed no result line}")" ;;
esac
[[ "$N" =~ ^[0-9]+$ ]] || refuse prep "the prep line names no pull request: $(clip "$line")"

# The checker that runs is the copy in the merged prep commit.
M=$(gh pr view "$N" --repo "$R" --json mergeCommit </dev/null 2>/dev/null | jq -r '.mergeCommit.oid // empty' 2>/dev/null)
[[ "$M" =~ ^[0-9a-f]{40}$ ]] || refuse prep "cannot read the merge commit of pull request $N."
line=$(prep_at "$M" check "$V" --pr "$N")
case "$line" in
    "RELEASE_PREP PREP_MERGED "*) T=$(sed -n 's/.* commit=\([0-9a-f]\{40\}\).*/\1/p' <<<"$line") ;;
    *) refuse prep "$(clip "${line:-release_prep.py printed no result line}")" ;;
esac
[ -n "$C" ] || C=$T
[[ "$C" =~ ^[0-9a-f]{40}$ ]] || refuse prep "the prep check named no commit to test: $(clip "$line")"

WORK=$(mktemp -d "${TMPDIR:-/tmp}/release-testing.XXXXXXXX" 2>/dev/null) || refuse gh_failed "cannot make a temporary folder"
printf 'PREFLIGHT repo=%s development=%s staging=%s release=%s version=%s commit=%s work=%s\n' \
    "$R" "$DEV" "$STG" "$REL" "$V" "$C" "$WORK"
```

Delta diff from the previous reviewed tree (empty on the first review):
```diff
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh
deleted file mode 100755
index 87390963b..000000000
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh
+++ /dev/null
@@ -1,85 +0,0 @@
-#!/bin/bash
-# preflight.sh: every check of Wave 0 and of the prep check of Wave 1, in one call.
-#
-# Usage   : preflight.sh [--commit <sha>]     (run from the repository root)
-# Output  : one stdout line, exit 0:
-#   PREFLIGHT repo=<R> development=<role> staging=<role> release=<role> version=<V> commit=<40 hex> work=<dir>
-#           or one line, exit 1:  REFUSE <token>: <what to do>
-#           usage text on stderr only, exit 2
-# Tokens  : no_origin upstream_origin (origin_repo), no_role gh_auth no_jq, not_on_development,
-#           gh_failed, prep (the merged prep pull request is not ready: the RELEASE_PREP line follows).
-# Contract: reads origin, the identity file of the branch roles, gh auth status, the version of
-#           pyproject.toml, and runs release_prep.py propose and check --pr as the commit holds
-#           it (prep_at in common.sh, a private detached checkout, never the working tree's copy).
-#           It writes nothing but the private work folder, which the session removes at the end.
-
-set -u -o pipefail
-
-SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
-# shellcheck source=common.sh
-. "$SELF_DIR/common.sh"
-USAGE_LINES=('usage: preflight.sh [--commit <sha>]')
-SUBCMD=preflight
-
-# read_role <name> <variable>: the plain branch name of roles.<name>, else refuse no_role.
-read_role() {
-    local v
-    v=$(git config -f "$TOP/.github/branch-roles.conf" --get "roles.$1" </dev/null 2>/dev/null) || v=""
-    [[ "$v" =~ ^[A-Za-z0-9._/-]+$ ]] && [[ "$v" != -* ]] && [[ "$v" != *..* ]] ||
-        refuse no_role "roles.$1 is missing or is not a plain branch name in .github/branch-roles.conf: add it, then run again."
-    printf -v "$2" '%s' "$v"
-}
-
-parse_flags "commit" "$@"
-origin_repo
-TOP=$(git rev-parse --show-toplevel </dev/null 2>/dev/null) || refuse gh_failed "this is not a git checkout"
-read_role development DEV
-read_role staging STG
-read_role release REL
-gh auth status </dev/null >/dev/null 2>&1 || refuse gh_auth "gh is not logged in: run gh auth login, then run again."
-command -v jq >/dev/null 2>&1 || refuse no_jq "jq is not installed: install it, then run again."
-git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse gh_failed "git fetch origin failed"
-
-C=""
-BASE="origin/$DEV"
-if [ -n "$COMMIT" ]; then
-    C=$(git rev-parse --verify --quiet "${COMMIT}^{commit}" </dev/null 2>/dev/null) ||
-        refuse not_on_development "$COMMIT is not a commit in this checkout, so it is not on the development branch ($DEV)."
-    BASE=$C
-fi
-V=$(git show "$BASE:pyproject.toml" </dev/null 2>/dev/null | sed -n '/^version = "/{s/^version = "\([^"]*\)".*/\1/p;q}')
-[ -n "$V" ] || refuse prep "pyproject.toml at ${BASE:0:12} has no version line."
-
-# The prep pull request. With --commit it is the merged pull request into the development branch
-# whose merge commit is that commit (so a merged fix pull request is checked too); otherwise propose finds it.
-export PREP_WITH_GH=1
-N=""
-ARGS=(propose "$V")
-if [ -n "$C" ]; then
-    N=$(gh api "repos/$R/commits/$C/pulls" </dev/null 2>/dev/null |
-        jq -r --arg b "$DEV" '[.[]? | select(.merged_at != null and .base.ref == $b)][0].number // empty' 2>/dev/null)
-    [[ "$N" =~ ^[0-9]+$ ]] ||
-        refuse prep "${C:0:7} is not the merge commit of a merged pull request into the development branch ($DEV)."
-    ARGS+=(--pr "$N")
-fi
-line=$(prep_at "$BASE" "${ARGS[@]}")
-case "$line" in
-    "RELEASE_PREP PREP_PR_MERGED "*) N=$(sed -n 's/.* pr=\([0-9][0-9]*\).*/\1/p' <<<"$line") ;;
-    *) refuse prep "$(clip "${line:-release_prep.py printed no result line}")" ;;
-esac
-[[ "$N" =~ ^[0-9]+$ ]] || refuse prep "the prep line names no pull request: $(clip "$line")"
-
-# The checker that runs is the copy in the merged prep commit.
-M=$(gh pr view "$N" --repo "$R" --json mergeCommit </dev/null 2>/dev/null | jq -r '.mergeCommit.oid // empty' 2>/dev/null)
-[[ "$M" =~ ^[0-9a-f]{40}$ ]] || refuse prep "cannot read the merge commit of pull request $N."
-line=$(prep_at "$M" check "$V" --pr "$N")
-case "$line" in
-    "RELEASE_PREP PREP_MERGED "*) T=$(sed -n 's/.* commit=\([0-9a-f]\{40\}\).*/\1/p' <<<"$line") ;;
-    *) refuse prep "$(clip "${line:-release_prep.py printed no result line}")" ;;
-esac
-[ -n "$C" ] || C=$T
-[[ "$C" =~ ^[0-9a-f]{40}$ ]] || refuse prep "the prep check named no commit to test: $(clip "$line")"
-
-WORK=$(mktemp -d "${TMPDIR:-/tmp}/release-testing.XXXXXXXX" 2>/dev/null) || refuse gh_failed "cannot make a temporary folder"
-printf 'PREFLIGHT repo=%s development=%s staging=%s release=%s version=%s commit=%s work=%s\n' \
-    "$R" "$DEV" "$STG" "$REL" "$V" "$C" "$WORK"
```
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh:13 anchor="It writes nothing but the private work folder, which the session removes at the end." chk=n,y,n,n family=header-claim fix=say what it writes first=start origin=new: header claim not true: git fetch updates remote-tracking refs and prep_at adds and removes a detached worktree
Saved-probe re-check hit locations (may be empty): (none: no remaining hit of the probe pattern 'writes nothing')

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
