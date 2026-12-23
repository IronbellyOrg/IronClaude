df244170d294adfdcfacfa687c1424bb694451f3
Review one task for spec compliance.

Task brief: ## Task 3: Make the precedent step repeat-safe and failure-isolated

Covers: REQ-1456001, REQ-1456002

Depends on: Task 2

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, complete `cmd_precedent` as `./source.md` section 3.1 step 5 and section 3.6 describe. Before posting, read every comment page of the issue and look for a marker for the same key (repository, issue, pull request) from an author who passes the closeout author rule (association `OWNER`, `MEMBER` or `COLLABORATOR`, then `perm_lookup`, line 352, roles `admin`, `maintain`, `write`, `triage`): an identical normalized payload prints `already_present how=already_there` and posts nothing; a different payload prints `conflict why=differing_payload` and posts nothing; a failed comment-page read prints `failed why=read_failed` and posts nothing (R-11). After posting, read the comments back and compare the whole payload, not only the marker; a failed post prints `failed why=note_failed`; an unknown post result is read again before any retry and a differing comment prints `failed why=read_back_mismatch`. A registry failure never changes the ISSUE, TASK, AUDIT or TERMINAL line, never prints a raw payload and never edits or deletes a comment. Write the closed set of statuses and tokens that Tasks 2 and 3 can print, one per line with its status word (`failed` for `bad_merge_commit`, `read_failed` and `timeline_unavailable`, `not_written` for the other eligibility refusals; R-01), to `./artifacts/t3-token-set.md` for Task 4 to document.

Acceptance criteria:
- A second run for the same key prints `already_present` and the recorded `gh` calls hold exactly one `gh issue comment`.
- A different trusted payload for the same key prints `conflict` and posts nothing; a comment by an author without close permission is ignored and does not count as a conflict.
- Tests in `tests/skills/test_closeout_protocol.py` cover a failed post, an unknown post result that actually landed, and a failed read-back, each with a fake `gh`, and show the ISSUE, TASK and TERMINAL lines unchanged in each case.
- The entry stays the same when the same inputs are posted again after a partial failure, so an entry is added once and repeat writes are safe.
- `./artifacts/t3-token-set.md` lists every status and token the script of Tasks 2 and 3 can print (the Task 2 tokens, `already_there`, `differing_payload`, `note_failed`, `read_back_mismatch`, `posted`), each with its status word (`failed` for the three tokens named in Task 2; R-01), and every token on that list is printed with that status word by at least one fixture run of the tests of Tasks 2 and 3 (the artifact belongs to this package; no repository test reads it).
- Start state: none, launch path unchanged: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1538
Global constraints: - Closeout never commits, stages, pushes or writes a repository file; the new step only posts a GitHub comment through `gh issue comment` and edits or deletes no comment. Create keeps screening and judging every flagged issue at every depth: Waves 1, 1a and 1b of `src/superclaude/skills/sc-issue-protocol/refs/create.md` and the pins at `tests/skills/test_issue_protocol.py:2163-2201` stay unchanged.
- The issue's create criterion as written (one worker instead of six, skipping the related-issue judge) is not delivered, because it cannot hold with the rule above. The plan delivers the amended form from `./source.md` section 9 (a matching precedent removes the missing-flag chooser and puts the precedent's file and test lists into the body). The pull request for this plan therefore says `Refs`, not `Fixes`, until the owner amends that criterion and the acceptance pair of `./source.md` section 7 has been run by the coordinator (it posts to GitHub and is not part of this plan; Task 14 hands it over). Owner decision 2 of `./source.md` section 9 (a second structured marked comment on a solved issue) does not block the plan: Task 4 names the new comment kind in the closeout Will Do bullet.
- Phase 0 of `./source.md` section 7 (read-only checks of the open items) is folded into the tasks that use each item, because a task that only reads is not allowed: Task 7 records O2, O8 and O12 in `./artifacts/t7-open-items.md`, Task 8 records O4, Task 11 records O10, and Task 13 confirms O5; O3 and O7 keep the fallbacks the source declares (`files_truncated` and the warning path), and O1 is quoted as reported.
- No label, no data file in the repository, no cache, no change to any `src/superclaude/agents/` file, no new `/sc:issue` flag, and no change to `src/superclaude/commands/issue.md`.
- `src/superclaude/commands/closeout.md` must stay exactly 100 lines and free of the string `src/superclaude/`; its Will Do and Will Not Do bullets must equal those of `src/superclaude/skills/sc-closeout-protocol/SKILL.md`.
- Installed primitives never name a `src/superclaude/` path: the new reader is called as `"<skill base>/scripts/precedent_lookup.py"` in `refs/create.md` and `refs/claim.md`.
- Python runs only through `uv run`. After edits under `src/superclaude/`, run `make sync-dev` and `make verify-sync`; the synced copies are generated output that is never edited or staged by hand.
- A summary sentence in an entry never names a model: `src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt` refuses model names and `settle.sh` falls back to `<k> files changed.`.
- One rule for dropped paths in every file and every output (Tasks 9, 11, 12): a dropped path with the reason `missing` or `not_regular` is listed as `path (reason)`; a dropped path with the reason `unsafe` is counted only (`unsafe <n>`), including in `<D>/issue-body.md`.
Start sha: df244170d294adfdcfacfa687c1424bb694451f3
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
index 03853f900..0d1ae2be1 100755
--- a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
+++ b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
@@ -1021,6 +1021,54 @@ prec_entry() {
            other_merged_prs: []}' <<<"$1"
 }
 
+PREC_SAME=0
+PREC_DIFF=0
+PREC_STOP=0
+prec_scan() {
+    # prec_scan <issue json> <entry> <full>: counts the comments that carry the marker of this
+    # key and come from an author who can close the issue (the rule of scan_marker). PREC_SAME
+    # counts those whose payload equals the entry, PREC_DIFF the others (an unreadable payload
+    # included), and PREC_STOP is 1 when a permission lookup failed. With full 0 the summary
+    # and the closing date are left out of the comparison, because a later run words them
+    # again; with full 1 the whole payload must match.
+    local json=$1 want=$2 full=$3 rows row login assoc payload got filter='.'
+    PREC_SAME=0 PREC_DIFF=0 PREC_STOP=0
+    [ "$full" -eq 1 ] || filter='del(.summary, .closed_at)'
+    want=$(jq -S -c "$filter" <<<"$want" 2>/dev/null) || want=""
+    rows=$(jq -c --arg m "$PREC_MARK" '.comments[]? | select((.body // "") | contains($m))
+        | {login: (.author.login // ""), assoc: (.authorAssociation // ""),
+           payload: ((.body // "") | split($m) | (.[1] // "") | split("```json\n") | (.[1] // "")
+                     | split("\n```") | .[0])}' <<<"$json" 2>/dev/null) || {
+        PREC_STOP=1
+        return 0
+    }
+    while IFS= read -r row; do
+        [ -n "$row" ] || continue
+        login=$(jq -r '.login' <<<"$row")
+        assoc=$(jq -r '.assoc' <<<"$row")
+        case "$assoc" in
+            OWNER | MEMBER | COLLABORATOR) ;;
+            *) continue ;;
+        esac
+        perm_lookup "$login"
+        case "$PERM_RES" in
+            yes) ;;
+            fail)
+                PREC_STOP=1
+                continue
+                ;;
+            *) continue ;;
+        esac
+        payload=$(jq -r '.payload' <<<"$row")
+        got=$(jq -S -c "$filter" <<<"$payload" 2>/dev/null) || got=""
+        if [ -n "$got" ] && [ "$got" = "$want" ]; then
+            PREC_SAME=$((PREC_SAME + 1))
+        else
+            PREC_DIFF=$((PREC_DIFF + 1))
+        fi
+    done <<<"$rows"
+}
+
 cmd_precedent() {
     [ $# -ge 1 ] || setfail usage "precedent needs <PR>"
     parse_pr "$1"
@@ -1128,6 +1176,14 @@ cmd_precedent() {
     [[ "$base" =~ ^[A-Za-z0-9._/-]{1,100}$ ]] || base=unknown
     entry=$(prec_entry "$fj" "$mc" "$base" "$kind" "$mode" "$area" "$summary" "$closed") ||
         precedent_out failed why=read_failed
+
+    # Step 5: repeat safety. Read the comments again; a comment of a trusted author with the
+    # marker of this key decides whether to post at all.
+    read_issue
+    prec_scan "$IV" "$entry" 0
+    [ "$PREC_STOP" -eq 0 ] || precedent_out failed why=read_failed
+    [ "$PREC_DIFF" -eq 0 ] || precedent_out conflict why=differing_payload
+    [ "$PREC_SAME" -eq 0 ] || precedent_out already_present how=already_there
     body=$(render "$TEMPLATES_DIR/precedent-note.md" "PR=$PR" "ISSUE=$OPT_ISSUE" "PAYLOAD=$entry") ||
         precedent_out failed why=note_failed
     [ "$(printf '%s' "$body" | wc -c)" -le 49152 ] || precedent_out not_written why=too_large
@@ -1136,14 +1192,16 @@ cmd_precedent() {
         precedent_out not_written why=refused_text
     fi
 
-    # Step 5: post it once and read it back.
-    if ! gh issue comment "$OPT_ISSUE" --repo "$GH_REPO" --body "$body" </dev/null >/dev/null 2>"$WORK/post.err"; then
-        precedent_out failed why=note_failed
-    fi
+    # Post once, then read the comments back whatever the post said: a post whose answer was
+    # lost may have landed, and nothing is posted again in this run. The whole payload is
+    # compared, not only the marker.
+    gh issue comment "$OPT_ISSUE" --repo "$GH_REPO" --body "$body" </dev/null >/dev/null 2>"$WORK/post.err" || true
     IV=$(gh issue view "$OPT_ISSUE" --repo "$GH_REPO" --json state,stateReason,comments </dev/null 2>/dev/null) ||
         precedent_out failed why=note_failed
-    scan_marker "$PREC_MARK" "$IV" 0
-    [ "$MARK_FOUND" -eq 1 ] || precedent_out failed why=note_failed
+    prec_scan "$IV" "$entry" 1
+    [ "$PREC_STOP" -eq 0 ] || precedent_out failed why=note_failed
+    [ "$PREC_DIFF" -eq 0 ] || precedent_out failed why=read_back_mismatch
+    [ "$PREC_SAME" -ge 1 ] || precedent_out failed why=note_failed
     precedent_out recorded how=posted
 }
 
diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index 493a61b87..2fe27c258 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -215,14 +215,19 @@ def handle():
             return fail("could not add comment")
         if not state.get("comment_not_stored"):
             runner = state.get("runner", {"login": "runner", "assoc": "MEMBER"})
+            body = flag("--body")
+            if state.get("comment_altered"):
+                body = body.replace('"pr": 34', '"pr": 35')
             issue["comments"].append(
                 {
-                    "body": flag("--body"),
+                    "body": body,
                     "author": {"login": runner["login"]},
                     "authorAssociation": runner["assoc"],
                     "createdAt": stamp(),
                 }
             )
+        if state.get("comment_answer_lost"):
+            return fail("connection reset by peer")
         return 0, f"https://github.com/{state['repo']}/issues/{argv[2]}#c\n", ""
     if cmd == ["issue", "close"]:
         issue = state["issues"].get(argv[2])
@@ -6518,3 +6523,216 @@ def test_precedent_script_holds_no_label_or_git_write_word() -> None:
     body = _fn_body(SETTLE.read_text(encoding="utf-8"), "cmd_precedent")
     for word in ("label", "--method", "git push", "git commit", "gh issue reopen"):
         assert word not in body, word
+
+
+# ---------------------------------------------------------------------------
+# settle.sh precedent: repeat safety and failure isolation (issue 1456, Task 3)
+# ---------------------------------------------------------------------------
+
+
+def prec_prepare(s: Scratch) -> tuple[Path, Path]:
+    """The real evidence step and a done verdict; returns (verdict file, directory)."""
+    directory = get_evidence(s)
+    return write_verdict(directory, verdict_text()), directory
+
+
+def prec_other_comment(login: str, assoc: str, payload: str = '{"bogus": 1}') -> dict:
+    body = f"{PREC_MARKER}\n```json\n{payload}\n```\n<!-- /sc:precedent -->"
+    return comment(body, login=login, assoc=assoc)
+
+
+def comment_posts(s: Scratch) -> list[list[str]]:
+    return [c for c in s.gh_calls() if c[:2] == ["issue", "comment"]]
+
+
+def test_precedent_second_run_finds_the_entry_and_posts_nothing(
+    scratch: Scratch,
+) -> None:
+    prec_world(scratch)
+    path, directory = prec_prepare(scratch)
+    first = run_precedent(scratch, verdict=path, directory=directory)
+    expect_prec(scratch, first, "recorded", "how", "posted", posted=1)
+    again = run_precedent(
+        scratch, verdict=path, directory=directory, what="Worded another way."
+    )
+    expect_prec(scratch, again, "already_present", "how", "already_there", posted=1)
+    assert len(comment_posts(scratch)) == 1
+
+
+def test_precedent_different_trusted_payload_is_a_conflict_and_posts_nothing(
+    scratch: Scratch,
+) -> None:
+    prec_world(scratch)
+    path, directory = prec_prepare(scratch)
+    run_precedent(scratch, verdict=path, directory=directory)
+    scratch.load_state()  # the first run changed the stored state
+    scratch.state["prs"]["34"]["files"] = [{"path": "a.py"}, {"path": "c.py"}]
+    scratch.save_state()
+    res = run_precedent(scratch, verdict=path, directory=directory)
+    expect_prec(scratch, res, "conflict", "why", "differing_payload", posted=1)
+    assert len(comment_posts(scratch)) == 1
+
+
+@pytest.mark.parametrize(
+    ("login", "assoc", "perm"),
+    [
+        ("stranger", "NONE", "maintain"),
+        ("stranger", "CONTRIBUTOR", "maintain"),
+        ("stranger", "MEMBER", "read"),
+        ("stranger", "MEMBER", None),
+    ],
+)
+def test_precedent_ignores_a_marker_from_an_author_who_cannot_close_the_issue(
+    scratch: Scratch, login: str, assoc: str, perm: str | None
+) -> None:
+    prec_world(scratch, comments=[prec_other_comment(login, assoc)])
+    if perm:
+        scratch.state["perms"][login] = perm
+        scratch.save_state()
+    res = prec_done(scratch)
+    assert res.line.split()[:2] == ["PRECEDENT", "recorded"], res.line
+    assert len(comment_posts(scratch)) == 1
+
+
+def test_precedent_failed_post_is_failed_and_posts_nothing_more(
+    scratch: Scratch,
+) -> None:
+    prec_world(scratch)
+    path, directory = prec_prepare(scratch)
+    scratch.load_state()
+    scratch.state["refuse_comment"] = True
+    scratch.save_state()
+    res = run_precedent(scratch, verdict=path, directory=directory)
+    assert res.code == 0 and res.line.split()[:2] == ["PRECEDENT", "failed"], res.line
+    assert fields(res.line)["why"] == "note_failed"
+    assert prec_entries(scratch) == []
+    assert len(comment_posts(scratch)) == 1  # the one attempt; nothing is retried
+
+
+def test_precedent_unknown_post_result_that_landed_is_read_not_retried(
+    scratch: Scratch,
+) -> None:
+    prec_world(scratch)
+    path, directory = prec_prepare(scratch)
+    scratch.load_state()
+    scratch.state["comment_answer_lost"] = True
+    scratch.save_state()
+    res = run_precedent(scratch, verdict=path, directory=directory)
+    expect_prec(scratch, res, "recorded", "how", "posted", posted=1)
+    assert len(comment_posts(scratch)) == 1
+    # A rerun finds the entry that did land.
+    again = run_precedent(scratch, verdict=path, directory=directory)
+    expect_prec(scratch, again, "already_present", "how", "already_there", posted=1)
+
+
+def test_precedent_read_back_that_differs_is_a_mismatch(scratch: Scratch) -> None:
+    prec_world(scratch)
+    path, directory = prec_prepare(scratch)
+    scratch.load_state()
+    scratch.state["comment_altered"] = True
+    scratch.save_state()
+    res = run_precedent(scratch, verdict=path, directory=directory)
+    expect_prec(scratch, res, "failed", "why", "read_back_mismatch", posted=1)
+
+
+@pytest.mark.parametrize(
+    ("nth", "token"),
+    [(2, "read_failed"), (3, "note_failed")],
+    ids=["scan", "read-back"],
+)
+def test_precedent_failed_comment_read_is_failed(
+    scratch: Scratch, nth: int, token: str
+) -> None:
+    prec_world(scratch)
+    path, directory = prec_prepare(scratch)
+    scratch.load_state()
+    scratch.state["rules"] = [
+        {
+            "match": "state,stateReason,comments",
+            "nth": nth,
+            "exit": 1,
+            "stderr": "HTTP 502",
+        }
+    ]
+    scratch.save_state()
+    res = run_precedent(scratch, verdict=path, directory=directory)
+    assert res.code == 0 and res.line.split()[:2] == ["PRECEDENT", "failed"], res.line
+    assert fields(res.line)["why"] == token, res.line
+    # The scan failed before any post; a failed read-back came after the one post.
+    assert len(comment_posts(scratch)) == (0 if token == "read_failed" else 1)
+
+
+def test_precedent_failure_leaves_the_issue_and_task_lines_to_the_check(
+    scratch: Scratch,
+) -> None:
+    prec_world(scratch, state="OPEN")
+    path, directory = prec_prepare(scratch)
+    issue = run_issue(scratch, verdict=path, directory=directory)
+    _expect_line(issue, "ISSUE", 0, how="closed_now")
+    scratch.load_state()  # the issue step closed the issue in the stored state
+    scratch.state["refuse_comment"] = True
+    scratch.save_state()
+    res = run_precedent(scratch, verdict=path, directory=directory)
+    assert res.code == 0 and res.line.split()[:2] == ["PRECEDENT", "failed"]
+    # No raw payload and no marker text reaches the output.
+    assert "sc:precedent" not in res.stdout and "sc:precedent" not in res.stderr
+    assert '"merge_commit"' not in res.stdout + res.stderr
+    check = _run_check(f"{issue.line}\nTASK none_found\n{res.line}\n")
+    assert check.code == 0 and check.lines == ["CHECK ok"]
+
+
+def _flow_lines(s: Scratch, inject: str | None) -> tuple[list[str], str | None]:
+    """The ISSUE, TASK and TERMINAL lines of one closeout run, and the PRECEDENT line.
+
+    With ``inject`` the precedent step runs between the task and terminal steps, as in
+    the skill, after the named failure is set up; without it the step does not run.
+    """
+    make_world(s)
+    s.install_orca(tasks=[dict(TASK_ROW)], workers=[dict(TERM_ROW)])
+    path, directory = prec_prepare(s)
+    issue = run_issue(s, verdict=path, directory=directory)
+    task = s.run(SETTLE, "task", "34", "--dispatch", "ctx_1")
+    audit = s.run(
+        SETTLE,
+        "audit",
+        "34",
+        "--issue",
+        "12",
+        "--verdict",
+        str(path),
+        "--dir",
+        str(directory),
+    )
+    precedent = None
+    if inject is not None:
+        s.load_state()  # the earlier steps changed the stored state
+        if inject == "post":
+            s.state["refuse_comment"] = True
+        elif inject == "answer":
+            s.state["comment_answer_lost"] = True
+        else:
+            s.state["rules"] = [
+                {"match": "state,stateReason,comments", "nth": 3, "exit": 1}
+            ]
+        s.save_state()
+        precedent = run_precedent(s, verdict=path, directory=directory).line
+    terminal = term_run(s, receipts=[issue.line, task.line, audit.line])
+    return [issue.line, task.line, audit.line, terminal.line], precedent
+
+
+@pytest.mark.parametrize(
+    ("inject", "status"),
+    [("post", "failed"), ("answer", "recorded"), ("read", "failed")],
+    ids=["failed-post", "answer-lost-but-landed", "read-back-failed"],
+)
+def test_precedent_failures_leave_the_issue_task_and_terminal_lines_unchanged(
+    scratch: Scratch, tmp_path: Path, inject: str, status: str
+) -> None:
+    (tmp_path / "control").mkdir()
+    control, none = _flow_lines(Scratch(tmp_path / "control"), None)
+    assert none is None and control[0].startswith("ISSUE settled")
+    assert control[1].startswith("TASK settled")
+    assert control[3].startswith("TERMINAL released")
+    lines, precedent = _flow_lines(scratch, inject)
+    assert precedent is not None and precedent.split()[:2] == ["PRECEDENT", status]
+    assert lines == control

--- new untracked file .dev/tasks/to-do/TASK-WF-designSpec-20261222-224230/artifacts/t3-token-set.md (full contents) ---
# Closed set of `PRECEDENT` statuses and tokens (written by Task 3 for Task 4)

Source: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, functions `cmd_precedent`, `prec_scan` and `prec_issue_out`. One stdout line per run: `PRECEDENT <status> n=<N> pr=<P> how=<token>` or `... why=<token>`. Exit code 0 for every status; exit 2 `SETTLE_FAIL usage` only for bad arguments (and the environment failures every step shares).

| Status word | Key | Token | Meaning | Fixture (tests/skills/test_closeout_protocol.py) |
|---|---|---|---|---|
| `recorded` | how | `posted` | one comment posted and read back with the whole payload equal | `test_precedent_posts_one_comment_with_the_marker_and_every_field` |
| `already_present` | how | `already_there` | a trusted comment of the same key holds the same normalized payload; nothing posted | `test_precedent_second_run_finds_the_entry_and_posts_nothing` |
| `conflict` | why | `differing_payload` | a trusted comment of the same key holds a different payload; nothing posted | `test_precedent_different_trusted_payload_is_a_conflict_and_posts_nothing` |
| `not_written` | why | `merge_differs` | `--match differs` | `test_precedent_merge_differs_reads_nothing` |
| `not_written` | why | `not_merged` | `mergedAt` empty | `test_precedent_refuses_a_pull_request_that_has_not_merged` |
| `not_written` | why | `not_closed` | the issue is not CLOSED | `test_precedent_refuses_an_issue_that_is_not_closed_as_completed[not_closed]` |
| `not_written` | why | `not_completed` | the close reason is not COMPLETED | `test_precedent_refuses_an_issue_that_is_not_closed_as_completed[not_completed]` |
| `not_written` | why | `no_issue` | no `--issue`, or the issue equals the pull request number | `test_precedent_needs_the_issue_of_this_run` |
| `not_written` | why | `no_proof` | neither a done verdict nor a counting done marker | `test_precedent_without_a_verdict_or_a_marker_has_no_proof` |
| `not_written` | why | `not_done` | the current verdict is `not_done` or unclear, whatever an old marker says | `test_precedent_gives_way_to_a_current_unclear_verdict_over_an_old_marker` |
| `not_written` | why | `stale_evidence` | `evidence.md` is not newer than `mergedAt` | `test_precedent_refuses_evidence_older_than_the_merge` |
| `not_written` | why | `reopened` | a `reopened` event at or after the proof time | `test_precedent_refuses_an_issue_reopened_after_the_proof` |
| `not_written` | why | `too_large` | the rendered comment is over 48 KiB | `test_precedent_refuses_a_comment_over_48_kib` |
| `not_written` | why | `refused_text` | the rendered comment holds secret-like text | `test_precedent_refuses_a_comment_with_secret_like_text` |
| `failed` | why | `bad_merge_commit` | the merge commit is not 40 lower-case hex characters | `test_precedent_refuses_a_merge_commit_that_is_not_40_hex` |
| `failed` | why | `read_failed` | a read of the pull request, the files, the issue, a permission or the comments failed | `test_precedent_reports_a_failed_read_as_failed`, `test_precedent_failed_comment_read_is_failed[scan]` |
| `failed` | why | `timeline_unavailable` | the timeline read for the reopen check failed | `test_precedent_reports_an_unreadable_timeline_as_failed` |
| `failed` | why | `note_failed` | the post failed, or the comments could not be read back | `test_precedent_failed_post_is_failed_and_posts_nothing_more`, `test_precedent_failed_comment_read_is_failed[read-back]` |
| `failed` | why | `read_back_mismatch` | the comment is there but its payload differs | `test_precedent_read_back_that_differs_is_a_mismatch` |

Status word rule (R-01): `failed` for `bad_merge_commit`, `read_failed` and `timeline_unavailable` (and `note_failed`, `read_back_mismatch`); `not_written` for the other eligibility refusals.

Normalized payload (repeat scan): the entry without `summary` and `closed_at`, keys sorted, compact. The read-back after a post compares the whole entry.


Codegraph context
index_state: fresh
checked_at: 2026-12-22T22:46:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1456
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1456
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep, word-boundary, then Read of each site): prec_scan is new and is called only inside cmd_precedent; it uses perm_lookup (unchanged, same PERM_CACHE) and does not call scan_marker. read_issue is now called twice inside cmd_precedent (through the stand-in issue_out); its other callers cmd_issue and cmd_audit are unchanged. render and text_refused keep their signatures. The fake gh of the test file gained three optional state flags (comment_altered, comment_answer_lost, and the existing refuse_comment is reused); no existing test sets the new flags.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index a7bc36236..2fe27c258 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -6679,3 +6679,60 @@ def test_precedent_failure_leaves_the_issue_and_task_lines_to_the_check(
     assert '"merge_commit"' not in res.stdout + res.stderr
     check = _run_check(f"{issue.line}\nTASK none_found\n{res.line}\n")
     assert check.code == 0 and check.lines == ["CHECK ok"]
+
+
+def _flow_lines(s: Scratch, inject: str | None) -> tuple[list[str], str | None]:
+    """The ISSUE, TASK and TERMINAL lines of one closeout run, and the PRECEDENT line.
+
+    With ``inject`` the precedent step runs between the task and terminal steps, as in
+    the skill, after the named failure is set up; without it the step does not run.
+    """
+    make_world(s)
+    s.install_orca(tasks=[dict(TASK_ROW)], workers=[dict(TERM_ROW)])
+    path, directory = prec_prepare(s)
+    issue = run_issue(s, verdict=path, directory=directory)
+    task = s.run(SETTLE, "task", "34", "--dispatch", "ctx_1")
+    audit = s.run(
+        SETTLE,
+        "audit",
+        "34",
+        "--issue",
+        "12",
+        "--verdict",
+        str(path),
+        "--dir",
+        str(directory),
+    )
+    precedent = None
+    if inject is not None:
+        s.load_state()  # the earlier steps changed the stored state
+        if inject == "post":
+            s.state["refuse_comment"] = True
+        elif inject == "answer":
+            s.state["comment_answer_lost"] = True
+        else:
+            s.state["rules"] = [
+                {"match": "state,stateReason,comments", "nth": 3, "exit": 1}
+            ]
+        s.save_state()
+        precedent = run_precedent(s, verdict=path, directory=directory).line
+    terminal = term_run(s, receipts=[issue.line, task.line, audit.line])
+    return [issue.line, task.line, audit.line, terminal.line], precedent
+
+
+@pytest.mark.parametrize(
+    ("inject", "status"),
+    [("post", "failed"), ("answer", "recorded"), ("read", "failed")],
+    ids=["failed-post", "answer-lost-but-landed", "read-back-failed"],
+)
+def test_precedent_failures_leave_the_issue_task_and_terminal_lines_unchanged(
+    scratch: Scratch, tmp_path: Path, inject: str, status: str
+) -> None:
+    (tmp_path / "control").mkdir()
+    control, none = _flow_lines(Scratch(tmp_path / "control"), None)
+    assert none is None and control[0].startswith("ISSUE settled")
+    assert control[1].startswith("TASK settled")
+    assert control[3].startswith("TERMINAL released")
+    lines, precedent = _flow_lines(scratch, inject)
+    assert precedent is not None and precedent.split()[:2] == ["PRECEDENT", status]
+    assert lines == control
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T3.AC3 at=tests/skills/test_closeout_protocol.py:6665 anchor="show the ISSUE, TASK and TERMINAL lines unchanged in each case" chk=amiss=y,false=n,harm=n,constraint=n family=ac3-isolation-lines fix=Run the issue, task and terminal steps in each of the three failure tests and assert the lines equal those of a control run first=A1 origin=new: Only the failed-post case touches the lines, in part; no test produces a TERMINAL line.
Saved-probe re-check hit locations (may be empty): 6684:def _flow_lines(s: Scratch, inject: str | None) -> tuple[list[str], str | None]:
6685:    """The ISSUE, TASK and TERMINAL lines of one closeout run, and the PRECEDENT line.
6719:    terminal = term_run(s, receipts=[issue.line, task.line, audit.line])
6732:    control, none = _flow_lines(Scratch(tmp_path / "control"), None)
6735:    assert control[3].startswith("TERMINAL released")
6736:    lines, precedent = _flow_lines(scratch, inject)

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
