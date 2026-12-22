6ba29a1f2ba03402cc89e5a2c4abe02a5135f4c7
Review one task for spec compliance.

Task brief: ## Task 12: Implement the candidate, ignore-decision and allowance stages P5 and P6

Depends on: Task 11

Covers: REQ-1169001

In `l2_paths` add stage P5 `l2_candidates`: two separate `log` calls so that `--not --remotes` never narrows an update: for update records `log -c --no-renames --diff-filter=A --format= --name-only -z <L2_UPD_LOCAL...> ^<L2_UPD_REMOTE...>`, for new refs `log -c --no-renames --diff-filter=A --format= --name-only -z <L2_NEW_LOCAL...> --not --remotes`. Read each NUL list file-free with `exec {fd}< <(...)`, the process id from `$!`, `mapfile -d '' -t` and `wait "$pid"` for the status (a non-zero status refuses `git failed`; no pipeline hides a half-failed `log`); drop empty records; merge the two lists without duplicates; cap the candidate list at 1 MiB counted in bytes with separators (over the cap refuses "output too large", never a partial verdict). Stage P6 `l2_ignored` and `l2_allow`: with no candidates allow; otherwise feed the list through `printf '%s\0'` into `check-ignore --no-index --stdin -z` read the same way (status 1 means none ignored, status 0 means the output lists ignored paths, anything else refuses `git failed`); apply the fallbacks of `./artifacts/t4-probe-decisions.md` for probes 3, 5, 6, 7 and 17 (for example also feed each candidate's leading directories with a trailing slash). For each ignored path look in the tree of each non-zero remote oid of the push with one `ls-tree -r -z <remote oid> -- <paths>` per oid (chunks of at most 512 paths and 64 KiB of arguments); a path is grandfathered only when the listed entry's type is `blob` (or `commit` for a submodule) and its name equals the path exactly; a new ref has no allowance. Any path left refuses `L2-IGNORED`, naming the first path only when it has no control bytes, else "a path".

Acceptance criteria:
- T12.AC1: The five-shape and plumbing end-to-end tests of Task 6 pass: each refuses with `L2-IGNORED` naming `.env`, and the remote refs stay unchanged; this is the committed-path check that refuses a newly committed ignored file however it was staged.
- T12.AC2: The allowed, history and commit-set tests of Task 7 pass, including `allowed_rebase_keeps_published_ignored`, `allowed_delete_then_readd`, `allowed_merge_clean_integration`, `refused_merge_integration_gained_ignored`, `refused_forged_tracking_ref_on_update`, `refused_parent_dir_pattern`, `refused_sha256_repository` and the tag cases.
- T12.AC3: The runner, bound and byte-safety tests of Task 9 pass, including `pathcheck_log_fails_after_output`, `cap_is_complete`, `path_named_rc0`, `path_leading_colon`, `path_with_newline`, `no_write_no_network`, `hostile_home_config` and the extended `test_t24_no_bypass_hint_in_any_refusal`.
- T12.AC4: `uv run pytest tests/hooks/test_launch_level_pre_push.py tests/hooks/test_launch_level_pre_push_probes.py -q -k "not test_t23_hook_sha256_pinned_with_version_line"` is green apart from the cases that Task 17 and Task 18 change; the excluded digest-pin test is the one the Constraints name and Task 14 fixes.
- T12.AC5: Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:238
Global constraints: ## Constraints

- Scope: the only behaviour change is one new stage, `l2_paths`, in `src/superclaude/hooks/scripts/launch-level-pre-push.sh` and its byte-equal plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`. The first-layer guard `src/superclaude/hooks/scripts/launch-level-guard.sh` (version 6) is not edited; its xargs and parallel refusal (lines 324-327) and its tests (`tests/hooks/test_launch_level_guard.py` lines 2403-2411) stay as they are. No pre-commit hook, no change to the claim's install logic in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` except the version constant, no unknown-actor policy change, no content scanning, no network call from the hook, no file written by the hook.
- Owner choices: the five open owner decisions of the source (new-ref route, unknown actors, stale-hook replacement, a `.gitignore` negation for issue logs, residual sentences) are built at their recommended defaults, which keep today's behaviour. Nothing in this plan waits on an owner answer; a non-default choice is a separate change.
- Source of truth: edit `src/superclaude/` and `plugins/superclaude/` only. `.claude/` holds gitignored copies made by `make sync-dev`; nothing under `.claude/` is ever staged.
- Python and tests: all Python runs through `uv run` (`uv run pytest <path> -v`); never `python -m`, bare `pip` or `python script.py`.
- The agent's own shell runs under the launch guard, which refuses forced adds and other git forms. Every git operation of a test (preparing leak shapes with `git add -f`, plumbing commits, probes) runs inside pytest through Python `subprocess`, the way the `Repo` fixture in `tests/hooks/test_launch_level_pre_push.py` already does; the plan never asks the agent to run a forced add in its own shell.
- Test environment and evidence: a red gate is fixed by fixing the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as mode 755). Run one full test run alone, in the background, and wait on the process itself or bound the wait. Keep only the summary and failure lines of full test runs as evidence in `./artifacts/` (never a whole verbose log). A failure that remains is shown to fail identically on a clean copy of `origin/integration` and is named.
- Git: feature branch only, never `master` or `main`; `.dev/tasks/` is staged by the executor; no commit or push happens inside these tasks.
- Every behavioural test is written before the hook change and must fail against the version 4 hook; a probe that contradicts the source's design records the fallback named in the source's probe table and the later tasks follow it.
- Version constants move with the hook: Task 10 changes `L2_VERSION_LINE` in `orca_worktree.py` and in the `tests/cli` install-hooks test file together with the hook's own version line, so the `Repo` fixture can still install the hook. From Task 10 until Task 14 re-pins the sha256, exactly two digest-pin tests are expected to fail because the hook bytes change with every edit: `test_t23_hook_sha256_pinned_with_version_line` in `tests/hooks/test_launch_level_pre_push.py` and the sha256 pin test of the `tests/cli` install-hooks test file. Every pytest acceptance of Tasks 10 to 12 that runs `tests/hooks/test_launch_level_pre_push.py` adds `-k "not test_t23_hook_sha256_pinned_with_version_line"`; the pin tests of the `tests/cli` folder are run only in Tasks 13 and 14, selected with `-k "launch_level_pre_push_script"`, and show the sha256 pin failing until Task 14.
- Shell commands and the launch guard: the agent's shell refuses any command whose text contains the name of the install-hooks test file (the guard reads it as tampering with hooks). No shell command in any task names that file: run the `tests/cli` folder (`uv run pytest tests/cli -q`) or select with `-k`, and read or edit the file only with the file tools. If a file tool is also refused for it, stop that task, report blocked with the guard's text and do not work around it.
Start sha: 6ba29a1f2ba03402cc89e5a2c4abe02a5135f4c7
Diff against the start snapshot: diff --git a/src/superclaude/hooks/scripts/launch-level-pre-push.sh b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
index 91f594546..4d81f8b0d 100755
--- a/src/superclaude/hooks/scripts/launch-level-pre-push.sh
+++ b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
@@ -252,13 +252,15 @@ l2_read() {
 }
 
 # Issue 1169: the one git runner. Cleared environment, no lazy fetch, no replace objects, no
-# fsmonitor program, no pager, a per-call timeout. It carries no --literal-pathspecs: the
+# fsmonitor program, no pager, a per-call timeout. log.showRoot and diff.ignoreSubmodules are pinned
+# because the user's ~/.gitconfig could otherwise hide a root commit or an added gitlink from log.
+# It carries no --literal-pathspecs: the
 # constant :(glob) calls need the magic, and check-ignore rejects the flag (probe 12 and 15);
 # a caller that needs it passes it as its first argument. Stdin belongs to the caller.
 l2_git() {
     /usr/bin/env -i HOME="$L2_HOME" PATH=/usr/bin:/bin LC_ALL=C GIT_CONFIG_NOSYSTEM=1 \
         GIT_TERMINAL_PROMPT=0 GIT_NO_LAZY_FETCH=1 GIT_NO_REPLACE_OBJECTS=1 \
-        /usr/bin/timeout "$L2_T" "$L2_GIT" -c core.fsmonitor=false --no-pager -C "$L2_WT" "$@" 2>/dev/null
+        /usr/bin/timeout "$L2_T" "$L2_GIT" -c core.fsmonitor=false -c log.showRoot=true -c diff.ignoreSubmodules=none --no-pager -C "$L2_WT" "$@" 2>/dev/null
 }
 
 # Set L2_T to the smaller of 10 and the seconds left of the 30-second total; fail when under 2 remain.
@@ -444,9 +446,122 @@ l2_rule_untracked() {
     done
 }
 
-# The committed-path check for a governed push: stages P1 to P4 so far (P5 and P6 follow). Each
-# stage refuses at once, so a later stage runs only when the earlier ones passed. The gate in the
-# main flow below decides whether it runs. SECONDS is reset because bash -p imports it.
+L2_CAP=1048576   # the candidate list may hold 1 MiB, counted in bytes with one separator per path
+L2_CAND=()       # P5: the paths that a pushed commit adds
+L2_CAND_N=0      # their byte count so far
+L2_IGN=()        # P6: the candidates that the ignore rules match
+declare -A L2_SEEN=()   # keys are "k" plus a path: the prefix keeps odd names ("@", "*") plain keys
+declare -A L2_PUB=()    # the same, for the paths that a remote tree of the push holds
+
+# Keep the records of the last l2_run as candidates: no empty record, no duplicate, at most L2_CAP
+# bytes in all. Over the cap refuses; a partial list is never judged (LC_ALL=C: ${#rec} is bytes).
+l2_cand_add() {
+    local rec
+    for rec in "${L2_OUT[@]}"; do
+        [[ -n $rec && -z ${L2_SEEN["k$rec"]+x} ]] || continue
+        L2_SEEN["k$rec"]=1
+        L2_CAND_N=$((L2_CAND_N + ${#rec} + 1))
+        (( L2_CAND_N <= L2_CAP )) || l2_refuse PATHS-UNKNOWN 'output too large'
+        L2_CAND+=("$rec")
+    done
+}
+
+# P5: the paths that the pushed commits add, whatever way they were staged. -c and --no-renames make a
+# rename or an evil merge show its added path; every commit of the range is listed, not just the tip.
+# Updates and new refs use two calls so that --not --remotes never narrows an update (a forged
+# tracking ref could hide a commit there); an update is judged against its own remote oid.
+l2_candidates() {
+    local r rev=() flags=(log -c --no-renames --diff-filter=A --format= --name-only -z --no-ext-diff --no-textconv --no-color)
+    if (( ${#L2_UPD_LOCAL[@]} > 0 )); then
+        for r in "${L2_UPD_REMOTE[@]}"; do
+            rev+=("^$r")
+        done
+        l2_run '' "${flags[@]}" "${L2_UPD_LOCAL[@]}" "${rev[@]}" --
+        l2_cand_add
+    fi
+    if (( ${#L2_NEW_LOCAL[@]} > 0 )); then
+        l2_run '' "${flags[@]}" "${L2_NEW_LOCAL[@]}" --not --remotes --
+        l2_cand_add
+    fi
+}
+
+# P6, the ignore decision: set L2_IGN to the candidates the rules match. Each is fed as "./<path>" so
+# that a name starting with ":" is read as a name and not as pathspec magic (probe 15), and one
+# leading "./" is stripped from each printed record. check-ignore exits 1 for "none ignored" and 0
+# with the ignored paths printed; any other status refuses. Read file-free like l2_run, which
+# cannot be used here because it treats status 1 as a failure.
+l2_ignored() {
+    local fd pid rc rec
+    L2_IGN=()
+    (( ${#L2_CAND[@]} > 0 )) || return 0
+    l2_tick
+    exec {fd}< <(l2_git check-ignore --no-index --stdin -z < <(printf './%s\0' "${L2_CAND[@]}"))
+    pid=$!
+    mapfile -d '' -t L2_OUT <&"$fd"
+    exec {fd}<&-
+    wait "$pid"
+    rc=$?
+    (( rc == 0 || rc == 1 )) || l2_gitfail "$rc"
+    (( rc == 0 )) || return 0
+    for rec in "${L2_OUT[@]}"; do
+        [[ -z $rec ]] || L2_IGN+=("${rec#./}")
+    done
+}
+
+# One ls-tree of remote oid $1 for the paths that follow it (literal pathspecs: the runner has no flag,
+# so it goes first after the runner's own options). A record is "<mode> <type> <oid>" TAB "<name>"; the
+# path counts as published only for a blob (or a submodule's commit) whose name is exactly the path.
+l2_published() {
+    local oid=$1 rec meta type
+    shift
+    l2_run '' --literal-pathspecs ls-tree -r -z "$oid" -- "$@"
+    for rec in "${L2_OUT[@]}"; do
+        [[ $rec == *$'\t'* ]] || continue
+        meta=${rec%%$'\t'*}
+        type=${meta#* }
+        type=${type%% *}
+        [[ $type == blob || $type == commit ]] || continue
+        L2_PUB["k${rec#*$'\t'}"]=1
+    done
+}
+
+# P6, the allowance: an ignored path that a remote tree of this push already holds is public already
+# (a rebase, or a delete and re-add, adds it again). All remote oids of one push come from one server,
+# so a path in any of their trees counts. A new ref has no remote tree and so no allowance. Chunks of
+# at most 512 paths and 64 KiB of arguments. Any path left refuses.
+l2_allow() {
+    local oid p chunk bytes oids=() todo
+    (( ${#L2_IGN[@]} > 0 )) || return 0
+    for oid in "${L2_UPD_REMOTE[@]}"; do
+        [[ " ${oids[*]} " == *" $oid "* ]] || oids+=("$oid")
+    done
+    for oid in "${oids[@]}"; do
+        todo=()
+        for p in "${L2_IGN[@]}"; do
+            [[ -n ${L2_PUB["k$p"]+x} ]] || todo+=("$p")
+        done
+        (( ${#todo[@]} > 0 )) || break
+        chunk=()
+        bytes=0
+        for p in "${todo[@]}"; do
+            if (( ${#chunk[@]} > 0 && (${#chunk[@]} >= 512 || bytes + ${#p} + 1 > 65536) )); then
+                l2_published "$oid" "${chunk[@]}"
+                chunk=()
+                bytes=0
+            fi
+            chunk+=("$p")
+            bytes=$((bytes + ${#p} + 1))
+        done
+        l2_published "$oid" "${chunk[@]}"
+    done
+    for p in "${L2_IGN[@]}"; do
+        [[ -n ${L2_PUB["k$p"]+x} ]] || l2_refuse IGNORED '' "$p"
+    done
+}
+
+# The committed-path check for a governed push: stages P1 to P6. Each stage refuses at once, so a
+# later stage runs only when the earlier ones passed. The gate in the main flow below decides whether
+# it runs. SECONDS is reset because bash -p imports it.
 l2_paths() {
     SECONDS=0
     l2_grafts
@@ -454,6 +569,9 @@ l2_paths() {
     l2_rule_bytes
     l2_rule_changes
     l2_rule_untracked
+    l2_candidates
+    l2_ignored
+    l2_allow
     return 0
 }
diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index 40f0a13d9..8c73eab79 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -2391,6 +2391,55 @@ def test_hostile_home_config(repo):
     assert not marker.exists()
 
 
+@pytest.mark.parametrize("case", ["root_commit", "gitlink"])
+def test_hostile_home_hides_nothing_root_and_gitlink(repo, case):
+    # log.showRoot=false hides the diff of a ROOT commit from `git log`, and
+    # diff.ignoreSubmodules=all hides an added gitlink: either would give an empty
+    # candidate list and let the push through. The runner must pin both.
+    (repo.home / ".gitconfig").write_text(
+        "[log]\n\tshowRoot = false\n[diff]\n\tignoreSubmodules = all\n"
+    )
+
+    def plumbing(*args, stdin=None):
+        done = subprocess.run(
+            ["git", "-C", str(repo.work), *args],
+            env=repo.env,
+            input=stdin,
+            capture_output=True,
+            text=True,
+            timeout=20,
+        )
+        assert done.returncode == 0, done.stderr
+        return done.stdout.strip()
+
+    if case == "root_commit":
+        # A brand-new orphan root commit on the recorded branch, which has no remote ref
+        # (a new-ref push). It adds only .env: a root commit that carried its own
+        # .gitignore would refuse earlier (P3, a new ref may not touch a rule file), so
+        # the rules that match .env are the committed ones on disk and the remote.
+        seed_rules(repo)
+        (repo.work / ".env").write_text(SECRET)
+        blob = repo.git("hash-object", "-w", ".env")
+        tree = plumbing("mktree", stdin=f"100644 blob {blob}\t.env\n")
+        root = repo.git("commit-tree", tree, "-m", "orphan root")
+        repo.git("update-ref", "refs/heads/feature", root)
+        assert repo.git("rev-list", "--max-parents=0", "feature") == root
+        assert_in_commit(repo, root, ".env")
+        assert repo.remote_ref("feature") is None
+        expected = ".env"
+    else:
+        publish_feature(repo)
+        repo.git(
+            "update-index", "--add", "--cacheinfo", f"160000,{'1' * 40},vendor.log"
+        )
+        repo.git("commit", "-q", "-m", "add a submodule named like an ignored file")
+        assert repo.git("ls-tree", "HEAD", "--", "vendor.log").startswith("160000 ")
+        assert ignores(repo, "vendor.log")
+        expected = "vendor.log"
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, expected)
+
+
 def test_refused_replace_ref_substitute(repo):
     # `git replace` shows an innocent commit in place of the leak commit; the push still sends
     # the real object, so the hook must read history without replacements.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T12.AC3 at=src/superclaude/hooks/scripts/launch-level-pre-push.sh:472 anchor=tests/hooks/test_launch_level_pre_push.py:2364 "the user's own git configuration cannot change the verdict" chk=n,y,n,n family=config-hostile-log fix=pin log.showRoot=true and diff.ignoreSubmodules=none in the runner and add a root-commit and gitlink case: with log.showRoot=false an orphan root commit adding .env gives no candidates and is allowed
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
