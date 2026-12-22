33853e8ed229cf9ae46fbab308d1b48af4bef785
Review one task for spec compliance.

Task brief: ## Task 3: Split the exit row, add the merge_seen line and the no-wait sentences

Depends on: Task 1

In `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` section 6 replace the exit-table row `| PR closed or merged | terminal_halted | pr_not_open | The live state |` (about line 352) with two rows ("PR merged (the exit's live read passes merged_read)", and "PR closed without a merge, or its live state unreadable"), both `terminal_halted` with reason `pr_not_open`. After the table add three sentences: `merge_seen: pr=<N> repo=<REPO> state=MERGED observed=<UTC time>` is printed once at exit only when `merged_read` is true (a halt reason, the `pr_state` of a halt record, a missing branch or a failed read never prints it); the run never waits for a merge after its existing windows, never re-reads to look for one, and never runs `/sc:closeout` or `/sc:worktrees`, a merge it reports is finished by the coordinator; within one run the first successful merged read is remembered for the exit report, a later failed live read is reported separately and does not erase it, and a resume assumes nothing survived. Write the words MERGED and CLOSED without backticks anywhere in this ref. In `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` add one Output Contract row for `merge_seen` after the `merge_guard_live` row (about line 284). In `tests/pr_submit/test_merge_guard_protocol.py` write the tests first: the two new rows are present and the old row is gone; exactly one table line starts with a `merge_seen` row in `SKILL.md`; the no-wait and no-closeout sentences are present; the ref holds no backticked MERGED or CLOSED; an optional test that every line of `SKILL.md` and `refs/*.md` naming `/sc:closeout` or `/sc:worktrees` also says "never". Do not edit `test_every_action_name_in_the_tables_is_a_guard_action` (about lines 312-317): it treats every backticked upper-case word except OPEN as a guard action.

Covers: REQ-1593002, REQ-1593004, REQ-1593007

Acceptance criteria:
- (T3.AC1) The exit report names a verified merge on one `merge_seen` line and the halt is unchanged (`terminal_halted`, reason `pr_not_open`, nothing pushed, the local commit that holds unpublished fixes is still named), so the monitor reports the merge and never invokes closeout or worktrees and adds no new monitoring system.
- (T3.AC2) The protocol tests fail on the old text (old row present, sentences absent) and pass after the edit; `test_every_action_name_in_the_tables_is_a_guard_action` still passes unchanged.
- (T3.AC3) `uv run pytest tests/pr_submit/test_merge_guard_protocol.py -q` passes.
- (T3.AC4) Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:284
Global constraints: - Limited form decided by the owner on 2026-12-22: no longer wait, no new watcher, cron job, sweep step or message type, `pr_gone` stays dropped, `result.md` keeps exactly its three lines, and the coordinator still asks the owner before closeout.
- The wording of every changed rule is the "text of record" in `.dev/brainstorms/20261222-040335-pr-submit-merge-alert/merged-requirements.md` (requirements MON-1 to MON-7 and RCV-1 to RCV-9) as corrected by `./source.md` (the design spec, sections 3 and 5). Where the two differ, `./source.md` wins.
- Defaults taken by the design so the plan builds without the owner's answers: the branch read (RCV-8) is not built and its fall-back limit sentence goes into the coverage sentence; reopened pull requests stay a named limit; the run note has no code reader, so the restart limit is named.
- Edit only `src/superclaude/` sources and `tests/`; the copies that `make sync-dev` makes under `.claude/` are not part of the change. Edit the three test pins named in each task in the same step as their text, red first, then green.
- Every `branch-landed.sh` call in a test is a stub of the whole script, including its `git fetch`; no test merges, closes, releases or removes anything.
- Size: about 35 product lines and about 400 test lines, inside the 500-line plan budget.
Start sha: 33853e8ed229cf9ae46fbab308d1b48af4bef785
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
index ec80abe94..757086221 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
@@ -282,6 +282,7 @@ This section applies only when `--worktree <path>` is given. Without it, `WT` is
 | `sync_push_count` | int | Landed Tier 1 sync pushes (`kind: "sync"`, at most `SYNC_CAP = 1`); never counted in `push_count`. |
 | `merge_guard` | enum | `off` / `released` / `held` / `user_override` / `unavailable`: the draft guard's standing at the end of the run (`refs/merge-guard.md` section 6 maps it). A `held` report carries the reason and the clear command from that ref. A fresh `--monitor 2` run that applies fixes and halts before the push also prints: "PR #N is still mergeable; this run's fixes are local only." |
 | `merge_guard_live` | object | The PR's live state read at the exit (state, draft flag, head, observation time, or `unknown`); printed first when it disagrees with `merge_guard` (`refs/merge-guard.md` section 6). |
+| `merge_seen` | line | `merge_seen: pr=<N> repo=<REPO> state=MERGED observed=<UTC time>`, printed once at the exit and only when the exit's live read is a successful read of a merged pull request (`merged_read`); the run never waits for it and never runs closeout or cleanup (`refs/merge-guard.md` section 6). |
 | `reviews_missing` | list | The reviews the final decision released without (`review_unanswered`, `rereview_pending`, `security_review_pending`, `security_review_unobservable`) and, for a missing security review, the last commit Codex reviewed, or `none` (`refs/merge-guard.md`, Final release). |
 | `final_head_reviewed` | enum | `yes` / `no` / `unknown`: whether each reviewer's last attributed review is of the final head (disclosure only). |
 | `unverified_medium_plus_count` | int | Unverified findings of Medium severity or higher, each thread linked in the report (disclosure only). |
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
index 469f68cd6..db72e0dee 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
@@ -349,7 +349,16 @@ ready and not clean prints "ready, not clean: <reason>".
 | Window `auto_merge_armed` | `terminal_halted` | `auto_merge_armed` | Draft (re-drafted) |
 | Timeline unreadable in the window | `terminal_halted` | `timeline_unreadable` | Ready, not re-drafted, reported |
 | Engage unavailable at create or attach | `terminal_halted` | `draft_guard_unavailable` | As found |
-| PR closed or merged | `terminal_halted` | `pr_not_open` | The live state |
+| PR merged (the exit's live read passes `merged_read`) | `terminal_halted` | `pr_not_open` | The live state |
+| PR closed without a merge, or its live state unreadable | `terminal_halted` | `pr_not_open` | The live state |
+
+The exit prints `merge_seen: pr=<N> repo=<REPO> state=MERGED observed=<UTC time>` once, and only when the
+exit's live read passes `merged_read` (a successful read of a merged pull request): a halt reason, the
+`pr_state` of a halt record, a missing branch or a failed read never prints it. The run never waits for a
+merge after its existing windows, never re-reads to look for one, and
+never runs `/sc:closeout` or `/sc:worktrees`: a merge it reports is finished by the coordinator. Within one
+run the first successful merged read is remembered for the exit report, a later failed live read is reported
+apart and does not erase it, and a resume assumes nothing survived.
 
 For a fresh `--monitor 2` run that applies fixes and halts before the push, the final report also
 carries the L2 line. Its literal text lives in the output table of `SKILL.md`, which every run loads;
diff --git a/tests/pr_submit/test_merge_guard_protocol.py b/tests/pr_submit/test_merge_guard_protocol.py
index 6c339c48d..2fa88f0be 100644
--- a/tests/pr_submit/test_merge_guard_protocol.py
+++ b/tests/pr_submit/test_merge_guard_protocol.py
@@ -1341,3 +1341,61 @@ def test_the_skill_never_merges_or_enables_auto_merge():
         text = path.read_text(encoding="utf-8", errors="ignore")
         hits += [(str(path), word) for word in forbidden if word in text]
     assert not hits, hits
+
+
+# --- The exit report names a merge only on a verified read (issue 1593) -----------
+
+MERGE_SEEN_LINE = "merge_seen: pr=<N> repo=<REPO> state=MERGED observed=<UTC time>"
+NOT_OPEN_ROW = "| `terminal_halted` | `pr_not_open` |"
+
+
+def test_the_exit_table_splits_the_not_open_row_into_merged_and_closed_or_unreadable():
+    text = _text()
+    assert "| PR closed or merged |" not in text
+    rows = [line for line in text.splitlines() if NOT_OPEN_ROW in line]
+    assert len(rows) == 2, rows
+    assert rows[0].startswith(
+        "| PR merged (the exit's live read passes `merged_read`) |"
+    )
+    assert rows[1].startswith(
+        "| PR closed without a merge, or its live state unreadable |"
+    )
+
+
+def test_the_output_table_has_one_merge_seen_row_right_after_merge_guard_live():
+    lines = _skill().splitlines()
+    rows = [n for n, line in enumerate(lines) if line.startswith("| `merge_seen` |")]
+    assert len(rows) == 1, rows
+    live = [n for n, ln in enumerate(lines) if ln.startswith("| `merge_guard_live` |")]
+    assert rows == [live[0] + 1]
+    assert MERGE_SEEN_LINE in lines[rows[0]]
+
+
+def test_the_exit_report_names_the_merge_line_and_neither_waits_nor_cleans_up():
+    report = _section("Exit report")
+    assert f"`{MERGE_SEEN_LINE}`" in report
+    assert "only when the exit's live read passes `merged_read`" in report
+    assert "a failed read never prints it" in report
+    assert "never waits for a merge after its existing windows" in report
+    assert "never runs `/sc:closeout` or `/sc:worktrees`" in report
+    assert (
+        "the first successful merged read is remembered for the exit report" in report
+    )
+    assert "a resume assumes nothing survived" in report
+
+
+def test_the_ref_writes_the_state_words_merged_and_closed_without_backticks():
+    # test_every_action_name_in_the_tables_is_a_guard_action treats a backticked
+    # upper-case word as an action name, so a PR state word is written plain.
+    assert not re.search(r"`(MERGED|CLOSED)`", _text())
+
+
+@pytest.mark.parametrize(
+    "path",
+    [SKILL, *sorted((SKILL_DIR / "refs").glob("*.md"))],
+    ids=lambda path: path.name,
+)
+def test_every_line_naming_closeout_or_worktrees_says_never(path):
+    for line in path.read_text(encoding="utf-8").splitlines():
+        if "/sc:closeout" in line or "/sc:worktrees" in line:
+            assert "never" in line, (path.name, line)


Codegraph context
index_state: fresh
checked_at: 2026-12-22T06:23:09Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1593
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1593
call codegraph only when index_state: fresh, never to widen scope
Q2b: the edited rows and sentences are prose; the tests that read refs/merge-guard.md and SKILL.md (test_merge_guard_protocol.py, test_static_grep.py, and the other tests that read the pr-submit skill files) were run and pass; test_every_action_name_in_the_tables_is_a_guard_action is unchanged.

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
