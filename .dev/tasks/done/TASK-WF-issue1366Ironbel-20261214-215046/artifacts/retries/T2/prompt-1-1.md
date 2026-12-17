b32f7ced2d9caa2fd95f78b113bb8c5b06a8d503
Review one task for spec compliance.

Task brief: ## Task 2: Give the three git-heavy scripts a --worktree option

Add `--worktree <path>` to `src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh`, `scripts/finish-merge.sh` and `scripts/collect-conflict-evidence.sh`, and add it to each script's header `Usage` comment, writing "linked worktree" in every comment and message and never `git worktree` or `git rebase`. In `probe-merge.sh` parse it in the Step 1 argument loop and, right after the loop, `cd -- "$WORKTREE" || fail usage "cannot enter ..."` (the probe has no relative path arguments). In `finish-merge.sh` and `collect-conflict-evidence.sh` parse it in the Step 0 loop and compute the existing `TOPLEVEL` from `git -C "${WORKTREE:-.}" rev-parse --show-toplevel`; their `--manifest`, `--message-file` and `--out` paths are already made absolute against the caller's directory before the `cd`, so they keep working from another folder. Record in the loop whether `--worktree` was passed; when it was, a value that is missing, empty or not a directory fails with the script's own `usage` reason (an empty value never falls back to the current folder; the `"${WORKTREE:-.}"` default applies only when the option was not passed) (`PROBE_FAIL usage`, `FINISH_FAIL usage`, `EVIDENCE_FAIL usage`). The five other scripts (`poll-augment-review.sh`, `poll-ci-checks.sh`, `reply-resolve-thread.sh`, `retrigger-review.sh`, `set-draft-state.sh`) only read `git remote get-url origin` for the `$REPO` fallback, which is the same remote in every worktree of one repository, and every `gh` call they make is pinned to that repository, so they stay unchanged: this departs from the spec's "every script start" on purpose. Two ref lines start such a script without `--repo` (`refs/review-retrigger.md` line 51 and `refs/augment-poll.md` line 126): add `--repo "$REPO"` there, so the fallback never runs.

Create `tests/pr_submit/test_worktree_scripts.py` with the `make_repos` fixture, set up as in Task 1: the coordinator checkout on branch `coordinator`, a pushed commit on `pr`, a linked worktree on `pr`. The shared helpers and `run_finish` hardcode `repos.work` and its `.git`, so start each conflicted merge inside the linked worktree and write this file's own helpers (`MERGE_HEAD` path, head read, tmp-folder check) against the linked worktree; do not edit the shared ones. Cases: the full probe run from the coordinator checkout with `--worktree <linked>` reports the linked worktree's `head_sha`, not the coordinator's; `probe-merge.sh --ops-only` (it prints only `ok`, `mode`, `foreign_op` and `merge_head`, never `head_sha`) with a merge started in the linked worktree reports its `merge_head` and a `foreign_op` with `--worktree` and `null` for both without it; a merge with a conflict started in the linked worktree makes `collect-conflict-evidence.sh` from the coordinator checkout fail with `EVIDENCE_FAIL foreign_merge` without `--worktree` and succeed with it; `finish-merge.sh --precheck --base-sha <the linked worktree's MERGE_HEAD>` from the coordinator checkout fails with `FINISH_FAIL no_merge_head` without `--worktree` and prints `{"precheck":"ok"}` with it (precheck allows unresolved paths, so `FINISH_FAIL unmerged` is not tested); a bad `--worktree` value, an empty one included, gives each script's `usage` failure.

Acceptance criteria:
- The new tests pass and each fails if the script ignores `--worktree`.
- Running each script without `--worktree` behaves as before: `tests/pr_submit/test_conflict_scripts.py` and `tests/pr_submit/test_conflict_e2e.py` (they import `PROBE`, `FINISH`, `EVIDENCE` and `make_repos`) pass unchanged.
- The `Usage` header of each of the three scripts names `--worktree`.
- `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` and `src/superclaude/pr_submit/merge_guard.py` are not touched.

AC ids: T2.AC1 = The new tests pass and each fails if the script ignores `--worktree`.; T2.AC2 = Running each script without `--worktree` behaves as before: `tests/pr_submit/test_conflict_scripts.py` and `tests/pr_submit/test_conflict_e2e.py` (they import `PROBE`, `FINISH`, `EVIDENCE` and `make_repos`) pass unchanged.; T2.AC3 = The `Usage` header of each of the three scripts names `--worktree`.; T2.AC4 = `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` and `src/superclaude/pr_submit/merge_guard.py` are not touched.
Global constraints: ## Constraints

- Allowed files only: `src/superclaude/commands/pr-submit.md`, `src/superclaude/skills/sc-pr-submit-protocol/**`, `src/superclaude/pr_submit/**`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/pr_submit/**`, `tests/skills/test_worker_contract.py`. No `plugins/superclaude/` copy of any of these exists, so there is nothing to mirror. Keep the whole diff under 800 changed lines.
- Do not edit `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` or `src/superclaude/pr_submit/merge_guard.py`: the open work for issue 1047 (branch `ironbelly/issue-1047-guard`) changes both. If a change to either seems unavoidable, stop and report it instead of editing.
- Never relax the head binding: `pr_head_ok`, `pr_branch_ok`, the Wave 0 head binding and the Wave 6 pre-push head guard keep their rules; only the folder they read changes.
- A supervised worker's brief keeps "Outward actions: none" and `/sc:pr-submit` stays off workers; only the coordinator's O3 wording changes.
- The core files `src/superclaude/pr_submit/fsm.py` and the refs in the core-pure set of `tests/pr_submit/test_static_grep.py` must hold no `git` or `gh` token, in code or docstrings.
- Existing byte-exact pins in `tests/pr_submit/test_static_grep.py` and `tests/skills/test_worker_contract.py` must keep passing: add text, do not reword the pinned sentences. The one other change allowed in `tests/skills/test_worker_contract.py` besides Task 7's O3 row is re-keying a whole-line `WRITE_VERB_CLASSIFICATION` entry for a line this plan edits, or adding a `never-worker` entry for an unavoidable new line (Task 4) (M-2).
- Run and edit everything from this worktree. Do not stage anything under `.claude/` or `.dev/issues/`.
Start sha: b32f7ced2d9caa2fd95f78b113bb8c5b06a8d503
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/augment-poll.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/augment-poll.md
index b35b158f1..6bf9970a5 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/augment-poll.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/augment-poll.md
@@ -123,7 +123,7 @@ only one `reviewer_absent` event.
   absence deadline. Partial activity (summary/comment but no classified review) still times out
   as `TERMINAL_TIMEOUT`. L3 may consider one poke: pass `rerequested=` / `rerequested_at=` from
   `rebuild_state()`, then `check_idempotent("silence_rerequest_invoked")` → append
-  `{event_type: silence_rerequested, pr_number, elapsed}` → `retrigger-review.sh --body "augment review"`.
+  `{event_type: silence_rerequested, pr_number, elapsed}` → `retrigger-review.sh --repo "$REPO" --body "augment review"`.
 - **Exponential backoff on 403 / 429 / secondary-limit:** `30 → 60 → 120 → … → cap 300s`, resetting
   on a successful poll (T-231). The backoff **counts toward the wall-clock timeout**.
 
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/review-retrigger.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/review-retrigger.md
index 676edb080..bf8e13b7d 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/review-retrigger.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/review-retrigger.md
@@ -48,7 +48,7 @@ gh api --method POST repos/<owner/repo>/issues/<N>/comments -f body="auggie revi
   `rereview_request_count` or `round_counter`. `S5C_SILENCE_REREQUEST` is consider-once, not POST-now.
   Never treat an Augment decline comment as this POST (unreachable: decline is activity). The silence
   poke is Augment-only; Codex is never poked.
-- The actual POST is performed by `scripts/retrigger-review.sh --pr <N> [--body <phrase>]` (the script wraps this in the
+- The actual POST is performed by `scripts/retrigger-review.sh --pr <N> --repo "$REPO" [--body <phrase>]` (the script wraps this in the
   shared `set -euo pipefail` / `die()` / arg-guard / `command -v gh` shape with a SoT footer).
 
 ## 3. Watermark / attribution
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/scripts/collect-conflict-evidence.sh b/src/superclaude/skills/sc-pr-submit-protocol/scripts/collect-conflict-evidence.sh
index e1839adae..90b450b65 100755
--- a/src/superclaude/skills/sc-pr-submit-protocol/scripts/collect-conflict-evidence.sh
+++ b/src/superclaude/skills/sc-pr-submit-protocol/scripts/collect-conflict-evidence.sh
@@ -14,7 +14,9 @@
 #           removed on exit.
 # Usage   : collect-conflict-evidence.sh --path <p> --out <dir> --base-sha <40hex>
 #                                        --merge-base <40hex> [--max-bytes 204800]
-#           <p> is relative to the top of the work tree.
+#           <p> is relative to the top of the work tree. Add [--worktree <path>] to act on
+#           that linked worktree (a folder of the same repository) instead of the
+#           current folder.
 # Output  : exactly one stdout line. Success is one JSON object:
 #           {"dir":"<out>","files":["stage1",..],"missing":["stage3"],"truncated":false}
 #           Files, in this order when present: stage1, stage2, stage3, worktree,
@@ -112,11 +114,14 @@ OUT=""
 BASE_SHA=""
 MERGE_BASE=""
 MAX_BYTES=204800
+WORKTREE=""
+WORKTREE_SET=0
 while [ $# -gt 0 ]; do
     case "$1" in
-        --path|--out|--base-sha|--merge-base|--max-bytes)
+        --path|--out|--base-sha|--merge-base|--max-bytes|--worktree)
             [ $# -ge 2 ] || fail usage "missing value for $1"
             case "$1" in
+                --worktree) WORKTREE="$2"; WORKTREE_SET=1 ;;
                 --path) P="$2" ;;
                 --out) OUT="$2" ;;
                 --base-sha) BASE_SHA="$2" ;;
@@ -151,7 +156,12 @@ MERGE_BASE="$(lower "$MERGE_BASE")"
 
 # --out is resolved against the caller's directory before the directory changes.
 case "$OUT" in /*) OUT_ABS="$OUT" ;; *) OUT_ABS="$PWD/$OUT" ;; esac
-TOPLEVEL="$(git rev-parse --show-toplevel 2>/dev/null)" || TOPLEVEL=""
+# A passed --worktree names the linked worktree to act on; an empty value never means
+# the current folder.
+if [ "$WORKTREE_SET" -eq 1 ]; then
+    [ -n "$WORKTREE" ] && [ -d "$WORKTREE" ] || fail usage "--worktree is not a directory: $WORKTREE"
+fi
+TOPLEVEL="$(git -C "${WORKTREE:-.}" rev-parse --show-toplevel 2>/dev/null)" || TOPLEVEL=""
 [ -n "$TOPLEVEL" ] || fail usage "not inside a git work tree"
 cd -- "$TOPLEVEL" || fail usage "cannot enter $TOPLEVEL"
 git rev-parse -q --verify "${MERGE_BASE}^{commit}" >/dev/null 2>&1 \
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh b/src/superclaude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh
index 4f8e0d21b..889e82879 100755
--- a/src/superclaude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh
+++ b/src/superclaude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh
@@ -14,6 +14,8 @@
 # Usage   : finish-merge.sh --base-sha <40hex> --precheck
 #           finish-merge.sh --base-sha <40hex> --merge-tree-oid <40hex> \
 #                           --manifest <file> --message-file <file>
+#           Either form takes [--worktree <path>]: act on that linked worktree (a folder
+#           of the same repository) instead of the current folder.
 #           The manifest is the finish_manifest text: one "<stage-1 oid or ->\t<path>"
 #           line per resolved path. Precheck mode accepts none of --merge-tree-oid,
 #           --manifest or --message-file; commit mode requires all three.
@@ -75,11 +77,14 @@ MANIFEST=""
 MESSAGE_FILE=""
 PRECHECK=0
 COMMIT_OPTS=0
+WORKTREE=""
+WORKTREE_SET=0
 while [ $# -gt 0 ]; do
     case "$1" in
-        --base-sha|--merge-tree-oid|--manifest|--message-file)
+        --base-sha|--merge-tree-oid|--manifest|--message-file|--worktree)
             [ $# -ge 2 ] || fail usage "missing value for $1"
             case "$1" in
+                --worktree) WORKTREE="$2"; WORKTREE_SET=1 ;;
                 --base-sha) BASE_SHA="$2" ;;
                 --merge-tree-oid) MT_OID="$2"; COMMIT_OPTS=1 ;;
                 --manifest) MANIFEST="$2"; COMMIT_OPTS=1 ;;
@@ -111,7 +116,12 @@ if [ "$PRECHECK" -eq 0 ]; then
     case "$MANIFEST" in /*) ;; *) MANIFEST="$PWD/$MANIFEST" ;; esac
     case "$MESSAGE_FILE" in /*) ;; *) MESSAGE_FILE="$PWD/$MESSAGE_FILE" ;; esac
 fi
-TOPLEVEL="$(git rev-parse --show-toplevel 2>/dev/null)" || TOPLEVEL=""
+# A passed --worktree names the linked worktree to act on; an empty value never means
+# the current folder.
+if [ "$WORKTREE_SET" -eq 1 ]; then
+    [ -n "$WORKTREE" ] && [ -d "$WORKTREE" ] || fail usage "--worktree is not a directory: $WORKTREE"
+fi
+TOPLEVEL="$(git -C "${WORKTREE:-.}" rev-parse --show-toplevel 2>/dev/null)" || TOPLEVEL=""
 [ -n "$TOPLEVEL" ] || fail usage "not inside a git work tree"
 cd -- "$TOPLEVEL" || fail usage "cannot enter $TOPLEVEL"
 
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh b/src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh
index 4db4a378d..cbd0fc755 100755
--- a/src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh
+++ b/src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh
@@ -10,7 +10,9 @@
 #           refs/remotes/origin/<base>.
 # Usage   : probe-merge.sh --repo <owner/repo> --ops-only
 #           probe-merge.sh --repo <owner/repo> --base <branch> [--program <name>]...
-# Output  : exactly one stdout line. Success is one JSON object:
+#           Either form takes [--worktree <path>]: probe that linked worktree (a folder
+#           of the same repository) instead of the current folder.
+# Output : exactly one stdout line. Success is one JSON object:
 #           ops mode  {"ok":true,"mode":"ops","foreign_op":..,"merge_head":..}
 #           full mode {"ok":true,"mode":"full","merge_tree_supported":..,"base_ref":..,
 #           "base_sha":..,"head_sha":..,"merge_base":..,"behind":N,"ahead":N,
@@ -58,14 +60,17 @@ REPO=""
 BASE=""
 OPS_ONLY=0
 PROGRAMS=()
+WORKTREE=""
+WORKTREE_SET=0
 while [ $# -gt 0 ]; do
     case "$1" in
-        --repo|--base|--program)
+        --repo|--base|--program|--worktree)
             [ $# -ge 2 ] || fail usage "missing value for $1"
             case "$1" in
                 --repo) REPO="$2" ;;
                 --base) BASE="$2" ;;
                 --program) PROGRAMS+=("$2") ;;
+                --worktree) WORKTREE="$2"; WORKTREE_SET=1 ;;
             esac
             shift 2
             ;;
@@ -73,6 +78,12 @@ while [ $# -gt 0 ]; do
         *) fail usage "unknown argument: $1" ;;
     esac
 done
+# A passed --worktree names the linked worktree to probe; an empty value never means
+# the current folder. The probe has no relative path arguments, so entering it is safe.
+if [ "$WORKTREE_SET" -eq 1 ]; then
+    [ -n "$WORKTREE" ] && [ -d "$WORKTREE" ] || fail usage "--worktree is not a directory: $WORKTREE"
+    cd -- "$WORKTREE" || fail usage "cannot enter $WORKTREE"
+fi
 [ -n "$REPO" ] || fail usage "missing required --repo <owner/repo>"
 [ "$OPS_ONLY" -eq 1 ] || [ -n "$BASE" ] || fail usage "missing required --base <branch> (or pass --ops-only)"
 command -v jq >/dev/null 2>&1 || fail usage "jq not found on PATH"
diff --git a/tests/pr_submit/test_worktree_scripts.py b/tests/pr_submit/test_worktree_scripts.py
new file mode 100644
index 000000000..7f226c291
--- /dev/null
+++ b/tests/pr_submit/test_worktree_scripts.py
@@ -0,0 +1,210 @@
+"""The three conflict scripts act on a named linked worktree (issue 1366, ``--worktree``).
+
+Setup as in ``test_worktree_binding.py``: the coordinator checkout is on branch
+``coordinator`` and the pull request branch ``pr`` is checked out only in a linked
+worktree. Every merge here starts inside that linked worktree, and the scripts run
+from the coordinator checkout, so each case fails when a script ignores ``--worktree``.
+The shared helpers of ``test_conflict_scripts.py`` hardcode ``repos.work``, so this file
+has its own helpers that read the linked worktree. All repositories live in pytest
+temporary folders (``make_repos``).
+"""
+
+from __future__ import annotations
+
+import json
+import subprocess
+from dataclasses import dataclass
+from pathlib import Path
+
+import pytest
+
+from tests.pr_submit.test_conflict_scripts import (
+    EVIDENCE,
+    FINISH,
+    PROBE,
+    ProbeRun,
+    Repos,
+    _merge_tree_works,
+    make_repos,
+)
+
+pytestmark = pytest.mark.skipif(
+    not _merge_tree_works(),
+    reason="git merge-tree --write-tree (or jq) is not available here",
+)
+
+BAD_SHA = "0" * 40
+
+
+@dataclass
+class Bound:
+    repos: Repos
+    linked: Path
+    base_sha: str
+    merge_base: str
+
+
+def _git_dir(repos: Repos, folder: Path) -> Path:
+    out = repos.git(folder, "rev-parse", "--path-format=absolute", "--git-dir")
+    return Path(out.strip())
+
+
+def _merge_head(repos: Repos, folder: Path) -> Path:
+    return _git_dir(repos, folder) / "MERGE_HEAD"
+
+
+def _head(repos: Repos, folder: Path) -> str:
+    return repos.git(folder, "rev-parse", "HEAD").strip()
+
+
+def _make_bound(tmp_path: Path, *, start_merge: bool) -> Bound:
+    repos = make_repos(tmp_path)
+    repos.git(repos.work, "checkout", "-q", "-b", "coordinator")
+    linked = tmp_path / "linked"
+    repos.git(repos.work, "worktree", "add", "-q", str(linked), "pr")
+    repos.commit(linked, {"pr.txt": "pr\n"}, "pr change")
+    repos.git(linked, "push", "-q", "origin", "pr:pr")
+    # A conflict between the base branch and the linked worktree's branch.
+    repos.advance_base({"f.txt": "line1\nTHEIRS\nline3\n"})
+    repos.commit(linked, {"f.txt": "line1\nOURS\nline3\n"}, "pr conflicting change")
+    repos.git(linked, "fetch", "-q", "origin", "main")
+    base_sha = repos.git(linked, "rev-parse", "origin/main").strip()
+    merge_base = repos.git(linked, "merge-base", "HEAD", base_sha).strip()
+    if start_merge:
+        repos.git(
+            linked, "merge", "-q", "--no-commit", "--no-ff", base_sha, check=False
+        )
+        assert _merge_head(repos, linked).exists(), "the setup merge did not start"
+    return Bound(repos, linked, base_sha, merge_base)
+
+
+@pytest.fixture
+def clean(tmp_path: Path) -> Bound:
+    return _make_bound(tmp_path, start_merge=False)
+
+
+@pytest.fixture
+def merging(tmp_path: Path) -> Bound:
+    return _make_bound(tmp_path, start_merge=True)
+
+
+def _run(b: Bound, script: Path, *args: str) -> ProbeRun:
+    """Run ``script`` from the coordinator checkout; check the shared rules."""
+    res = subprocess.run(
+        [str(script), *args],
+        cwd=b.repos.work,
+        env=b.repos.env,
+        text=True,
+        capture_output=True,
+        timeout=120,
+    )
+    # No temporary folder is left under either git directory; gh is never called.
+    for folder in (b.repos.work, b.linked):
+        assert not (_git_dir(b.repos, folder) / "sc-pr-submit-tmp").exists()
+    assert b.repos.gh_call_lines() == []
+    assert len(res.stdout.splitlines()) == 1, res.stdout
+    return ProbeRun(res.returncode, res.stdout, res.stderr)
+
+
+def _ops(b: Bound, *extra: str) -> ProbeRun:
+    return _run(b, PROBE, "--repo", b.repos.repo_slug, "--ops-only", *extra)
+
+
+def _evidence(b: Bound, out: Path, *extra: str) -> ProbeRun:
+    return _run(
+        b,
+        EVIDENCE,
+        "--path",
+        "f.txt",
+        "--out",
+        str(out),
+        "--base-sha",
+        b.base_sha,
+        "--merge-base",
+        b.merge_base,
+        *extra,
+    )
+
+
+def _precheck(b: Bound, *extra: str) -> ProbeRun:
+    return _run(b, FINISH, "--base-sha", b.base_sha, "--precheck", *extra)
+
+
+def test_full_probe_reports_the_linked_worktree_head(clean: Bound):
+    b = clean
+    args = ("--repo", b.repos.repo_slug, "--base", "main")
+    linked_head = _head(b.repos, b.linked)
+    coordinator_head = _head(b.repos, b.repos.work)
+    assert linked_head != coordinator_head
+    assert _run(b, PROBE, *args).payload["head_sha"] == coordinator_head
+    named = _run(b, PROBE, *args, "--worktree", str(b.linked)).payload
+    assert named["head_sha"] == linked_head
+    assert named["clean"] is False  # the linked branch conflicts with main
+
+
+def test_ops_only_reads_the_linked_worktree_merge(merging: Bound):
+    b = merging
+    named = _ops(b, "--worktree", str(b.linked)).payload
+    assert named["foreign_op"] == "MERGE_HEAD"
+    assert named["merge_head"] == b.base_sha
+    plain = _ops(b).payload
+    assert plain["foreign_op"] is None
+    assert plain["merge_head"] is None
+
+
+def test_evidence_needs_the_linked_worktree_for_its_merge(merging: Bound, tmp_path):
+    b = merging
+    without = _evidence(b, tmp_path / "ev-plain")
+    assert without.returncode == 2
+    assert without.stdout.strip() == "EVIDENCE_FAIL foreign_merge"
+    with_wt = _evidence(b, tmp_path / "ev-named", "--worktree", str(b.linked))
+    payload = with_wt.payload
+    assert payload["missing"] == []
+    assert {"stage1", "stage2", "stage3", "worktree"} <= set(payload["files"])
+    ours = (tmp_path / "ev-named" / "stage2").read_text(encoding="utf-8")
+    assert "OURS" in ours
+    assert "<<<<<<<" in (tmp_path / "ev-named" / "worktree").read_text("utf-8")
+    assert not (tmp_path / "ev-plain").exists()
+
+
+def test_finish_precheck_needs_the_linked_worktree_for_its_merge(merging: Bound):
+    b = merging
+    without = _precheck(b)
+    assert without.returncode == 2
+    assert without.stdout.strip() == "FINISH_FAIL no_merge_head"
+    named = _precheck(b, "--worktree", str(b.linked))
+    assert named.returncode == 0, named.stderr
+    assert json.loads(named.stdout) == {"precheck": "ok"}
+    # Precheck changes nothing: the merge is still in progress in the linked worktree.
+    assert _merge_head(b.repos, b.linked).exists()
+
+
+def _usage_cases(b: Bound, tmp_path: Path):
+    not_a_dir = tmp_path / "a-file"
+    not_a_dir.write_text("x\n", encoding="utf-8")
+    missing = str(tmp_path / "does-not-exist")
+    # (label, runner taking the --worktree arguments, expected failure token)
+    return [
+        ("probe", lambda *w: _ops(b, *w), "PROBE_FAIL usage"),
+        ("finish", lambda *w: _precheck(b, *w), "FINISH_FAIL usage"),
+        (
+            "evidence",
+            lambda *w: _evidence(b, tmp_path / "ev-usage", *w),
+            "EVIDENCE_FAIL usage",
+        ),
+    ], [("--worktree", ""), ("--worktree", missing), ("--worktree", str(not_a_dir))]
+
+
+def test_bad_worktree_value_is_a_usage_failure(clean: Bound, tmp_path):
+    runners, bad_options = _usage_cases(clean, tmp_path)
+    for label, runner, token in runners:
+        for option in bad_options:
+            res = runner(*option)
+            assert res.returncode == 2, (label, option, res.stderr)
+            assert res.stdout.strip() == token, (label, option)
+            assert "unknown argument" not in res.stderr, (label, option)
+            assert "--worktree" in res.stderr, (label, option)
+        # An option with no value at all.
+        res = runner("--worktree")
+        assert res.stdout.strip() == token, label
+        assert "missing value for --worktree" in res.stderr, label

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
