5721e54a9b84c4d980bff27083e2272bd49ebe1b
Review one task for spec compliance.

Task brief: ## Task 1: Extract the reopen-timeline read of `reopen_guard` into a status-returning function

Covers: REQ-1456002

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `reopen_guard` (line 418) reads every page of the issue timeline and exits through `issue_out escalated why=reopened`. Split the timeline read and comparison into a new function that sets a status (reopened, not reopened, lookup failed) for a given proof time and returns, and make `reopen_guard` a thin wrapper that calls it and keeps its present output, exit codes and stderr byte for byte. The only existing caller is `cmd_issue` (line 875). Read `./source.md` section 3.1, step 3 (the reopen check), for why the precedent step needs the status form.

Acceptance criteria:
- `reopen_guard` prints the same `ISSUE escalated why=reopened ... note=already_there` line and exits 1 in the reopened case, and prints nothing and returns in the not-reopened case, exactly as before; the `cmd_issue` flow at lines 870 to 880 is unchanged in output and in the sequence of `gh` calls.
- The new function reports a failed timeline read as a lookup failure, not as "not reopened".
- `tests/skills/test_closeout_protocol.py` gets a test that runs the closeout issue step against the existing fake `gh` (`FAKE_GH`) for a reopened issue, an unreopened one and one whose timeline read fails (the `issue_lookup_failed` path, R-03) and compares the printed line, exit code and recorded `gh` argv with the pre-change golden values; every existing reopen test still passes.
- The closeout issue, task and terminal outputs are unchanged, which shows the closing behaviour of closeout did not change.
Global constraints: - Closeout never commits, stages, pushes or writes a repository file; the new step only posts a GitHub comment through `gh issue comment` and edits or deletes no comment. Create keeps screening and judging every flagged issue at every depth: Waves 1, 1a and 1b of `src/superclaude/skills/sc-issue-protocol/refs/create.md` and the pins at `tests/skills/test_issue_protocol.py:2163-2201` stay unchanged.
- The issue's create criterion as written (one worker instead of six, skipping the related-issue judge) is not delivered, because it cannot hold with the rule above. The plan delivers the amended form from `./source.md` section 9 (a matching precedent removes the missing-flag chooser and puts the precedent's file and test lists into the body). The pull request for this plan therefore says `Refs`, not `Fixes`, until the owner amends that criterion and the acceptance pair of `./source.md` section 7 has been run by the coordinator (it posts to GitHub and is not part of this plan; Task 14 hands it over). Owner decision 2 of `./source.md` section 9 (a second structured marked comment on a solved issue) does not block the plan: Task 4 names the new comment kind in the closeout Will Do bullet.
- Phase 0 of `./source.md` section 7 (read-only checks of the open items) is folded into the tasks that use each item, because a task that only reads is not allowed: Task 7 records O2, O8 and O12 in `./artifacts/t7-open-items.md`, Task 8 records O4, Task 11 records O10, and Task 13 confirms O5; O3 and O7 keep the fallbacks the source declares (`files_truncated` and the warning path), and O1 is quoted as reported.
- No label, no data file in the repository, no cache, no change to any `src/superclaude/agents/` file, no new `/sc:issue` flag, and no change to `src/superclaude/commands/issue.md`.
- `src/superclaude/commands/closeout.md` must stay exactly 100 lines and free of the string `src/superclaude/`; its Will Do and Will Not Do bullets must equal those of `src/superclaude/skills/sc-closeout-protocol/SKILL.md`.
- Installed primitives never name a `src/superclaude/` path: the new reader is called as `"<skill base>/scripts/precedent_lookup.py"` in `refs/create.md` and `refs/claim.md`.
- Python runs only through `uv run`. After edits under `src/superclaude/`, run `make sync-dev` and `make verify-sync`; the synced copies are generated output that is never edited or staged by hand.
- A summary sentence in an entry never names a model: `src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt` refuses model names and `settle.sh` falls back to `<k> files changed.`.
- One rule for dropped paths in every file and every output (Tasks 9, 11, 12): a dropped path with the reason `missing` or `not_regular` is listed as `path (reason)`; a dropped path with the reason `unsafe` is counted only (`unsafe <n>`), including in `<D>/issue-body.md`.
Start sha: 5721e54a9b84c4d980bff27083e2272bd49ebe1b
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
index 241bbdc9d..9c2481b6d 100755
--- a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
+++ b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
@@ -415,24 +415,34 @@ read_issue() {
     jq -e 'type == "object"' >/dev/null 2>&1 <<<"$IV" || issue_out escalated why=issue_lookup_failed none
 }
 
-reopen_guard() {
+REOPEN_RES=""
+reopen_status() {
+    # reopen_status <proof time>: sets REOPEN_RES to reopened, clear or failed. It prints
+    # nothing and never exits, so both the issue step and the precedent step can use it.
     # Reads every page of the timeline, kept to the closed and reopened events.
-    # A reopen at or after the marker note counts: the times are whole seconds, so a
+    # A reopen at or after the proof time counts: the times are whole seconds, so a
     # reopen in the same second as the note cannot be told from one after it.
-    local tl line ev at reopened=0 re
+    local proof=$1 tl line ev at reopened=0 re
     re=$'^(closed|reopened)\t[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$'
+    REOPEN_RES=failed
     tl=$(gh api --paginate "repos/$GH_REPO/issues/$ISSUE_N/timeline?per_page=100" --jq '.[] | select(.event=="closed" or .event=="reopened") | [.event, .created_at] | @tsv' </dev/null 2>/dev/null) ||
-        issue_out escalated why=issue_lookup_failed already_there
+        return 0
     while IFS= read -r line; do
         [ -n "$line" ] || continue
-        [[ "$line" =~ $re ]] || issue_out escalated why=issue_lookup_failed already_there
+        [[ "$line" =~ $re ]] || return 0
         ev=${line%%"$TAB"*}
         at=${line#*"$TAB"}
-        if [ "$ev" = reopened ] && [[ "$at" > "$MARK_AT" || "$at" == "$MARK_AT" ]]; then reopened=1; fi
+        if [ "$ev" = reopened ] && [[ "$at" > "$proof" || "$at" == "$proof" ]]; then reopened=1; fi
     done <<<"$tl"
-    if [ "$reopened" -eq 1 ]; then
-        issue_out escalated why=reopened already_there
-    fi
+    if [ "$reopened" -eq 1 ]; then REOPEN_RES=reopened; else REOPEN_RES=clear; fi
+}
+
+reopen_guard() {
+    reopen_status "$MARK_AT"
+    case "$REOPEN_RES" in
+        failed) issue_out escalated why=issue_lookup_failed already_there ;;
+        reopened) issue_out escalated why=reopened already_there ;;
+    esac
 }
 
 # ---------------------------------------------------------------------------
diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index 84eb830cd..bb7f8fcb0 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -2603,6 +2603,80 @@ def test_rerun_with_an_unreadable_timeline_stops_and_writes_nothing(
     assert writes(scratch) == []
 
 
+# The line, the exit code and the recorded gh argv of the reopen guard, taken before
+# the timeline read was split into reopen_status (issue 1456, Task 1).
+REOPEN_GOLDEN = {
+    "reopened": (
+        1,
+        "ISSUE escalated n=12 links=closing why=reopened note=already_there",
+        [CLOSED_EVENT, REOPENED_EVENT],
+        None,
+    ),
+    "clear": (
+        0,
+        "ISSUE settled n=12 links=closing how=closed_now note=already_there",
+        [CLOSED_EVENT],
+        None,
+    ),
+    "failed": (
+        1,
+        "ISSUE escalated n=12 links=closing why=issue_lookup_failed note=already_there",
+        [],
+        {"match": "--paginate", "exit": 1, "stderr": "HTTP 502"},
+    ),
+}
+
+
+# The gh calls every case records up to and including the one timeline read.
+REOPEN_GOLDEN_CALLS = [
+    [
+        "pr",
+        "view",
+        "34",
+        "--repo",
+        REPO_SLUG,
+        "--json",
+        "number,title,body,closingIssuesReferences,mergedAt,mergedBy,mergeCommit,changedFiles",
+    ],
+    ["api", f"repos/{REPO_SLUG}/issues/12"],
+    [
+        "issue",
+        "view",
+        "12",
+        "--repo",
+        REPO_SLUG,
+        "--json",
+        "state,stateReason,comments",
+    ],
+    ["api", f"repos/{REPO_SLUG}/collaborators/maint/permission", "--jq", ".role_name"],
+    [
+        "api",
+        "--paginate",
+        f"repos/{REPO_SLUG}/issues/12/timeline?per_page=100",
+        "--jq",
+        '.[] | select(.event=="closed" or .event=="reopened") | [.event, .created_at] | @tsv',
+    ],
+]
+
+
+@pytest.mark.parametrize("case", sorted(REOPEN_GOLDEN))
+def test_reopen_guard_keeps_its_line_exit_code_and_gh_calls(
+    scratch: Scratch, case: str
+) -> None:
+    code, line, timeline, rule = REOPEN_GOLDEN[case]
+    make_world(scratch, comments=[comment(DONE)], timeline=timeline)
+    if rule is not None:
+        scratch.load_state()["rules"] = [rule]
+        scratch.save_state()
+    res = run_issue(scratch)
+    assert (res.code, res.line) == (code, line)
+    state = ["issue", "view", "12", "--repo", REPO_SLUG, "--json", "state"]
+    close = ["issue", "close", "12", "--repo", REPO_SLUG, "--reason", "completed"]
+    assert scratch.gh_calls() == REOPEN_GOLDEN_CALLS + (
+        [] if code else [state, close, state]
+    )
+
+
 @pytest.mark.parametrize(
     ("assoc", "perm", "calls"),
     [


Codegraph context
index_state: fresh
checked_at: 2026-12-22T22:46:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1456
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1456
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: reopen_guard has one caller, cmd_issue (settle.sh, `reopen_guard` call in the issue flow), confirmed by Grep; reopen_status is new and is called only by reopen_guard. No dependent outside the touched files.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index de1edb23d..bb7f8fcb0 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -2627,6 +2627,38 @@ REOPEN_GOLDEN = {
 }
 
 
+# The gh calls every case records up to and including the one timeline read.
+REOPEN_GOLDEN_CALLS = [
+    [
+        "pr",
+        "view",
+        "34",
+        "--repo",
+        REPO_SLUG,
+        "--json",
+        "number,title,body,closingIssuesReferences,mergedAt,mergedBy,mergeCommit,changedFiles",
+    ],
+    ["api", f"repos/{REPO_SLUG}/issues/12"],
+    [
+        "issue",
+        "view",
+        "12",
+        "--repo",
+        REPO_SLUG,
+        "--json",
+        "state,stateReason,comments",
+    ],
+    ["api", f"repos/{REPO_SLUG}/collaborators/maint/permission", "--jq", ".role_name"],
+    [
+        "api",
+        "--paginate",
+        f"repos/{REPO_SLUG}/issues/12/timeline?per_page=100",
+        "--jq",
+        '.[] | select(.event=="closed" or .event=="reopened") | [.event, .created_at] | @tsv',
+    ],
+]
+
+
 @pytest.mark.parametrize("case", sorted(REOPEN_GOLDEN))
 def test_reopen_guard_keeps_its_line_exit_code_and_gh_calls(
     scratch: Scratch, case: str
@@ -2638,13 +2670,10 @@ def test_reopen_guard_keeps_its_line_exit_code_and_gh_calls(
         scratch.save_state()
     res = run_issue(scratch)
     assert (res.code, res.line) == (code, line)
-    calls = scratch.gh_calls()
-    timeline_calls = [c for c in calls if "timeline" in " ".join(c)]
-    assert len(timeline_calls) == 1
-    assert [c for c in calls if tuple(c[:2]) in WRITE_VERBS] == (
-        []
-        if code
-        else [["issue", "close", "12", "--repo", REPO_SLUG, "--reason", "completed"]]
+    state = ["issue", "view", "12", "--repo", REPO_SLUG, "--json", "state"]
+    close = ["issue", "close", "12", "--repo", REPO_SLUG, "--reason", "completed"]
+    assert scratch.gh_calls() == REOPEN_GOLDEN_CALLS + (
+        [] if code else [state, close, state]
     )
 
 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC3 at=tests/skills/test_closeout_protocol.py:2641-2648 anchor="compares the printed line, exit code and recorded `gh` argv with the pre-change golden values" chk=amiss=y,false=n,harm=n,constraint=n family=golden-argv-not-pinned fix=Add the full recorded gh argv list of each case to REOPEN_GOLDEN and assert scratch.gh_calls() equals it first=A1 origin=new: The new test counts timeline calls and compares only the write calls; it never compares the recorded gh argv or the call sequence with golden values.
Saved-probe re-check hit locations (may be empty): 2675:    assert scratch.gh_calls() == REOPEN_GOLDEN_CALLS + (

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
