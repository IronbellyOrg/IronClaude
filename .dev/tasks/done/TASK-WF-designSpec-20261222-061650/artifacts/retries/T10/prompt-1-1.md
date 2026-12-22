2ea7eb60025d8c2f5bdf92194b220cac6dd968f5
Review one task for spec compliance.

Task brief: ## Task 10: Replay the finish route over stubbed script answers

Depends on: Task 9

In `tests/skills/test_worker_contract.py` add one test-local replay whose switches are read from the Post-merge finish text (trigger set, collector order, outcomes saved, add-or-replace, print-then-mark) and whose `branch-landed.sh` answers are a stubbed token list (the stub covers the whole script, including its `git fetch`). Rows: a succeeded result merged in the window with zero, one and two `worker_done` deliveries and a coordinator restart starting from a one-number note: exactly one question, one closeout after a stubbed yes and one cleanup question each; a `partial` result with no grant row merged after the monitor stopped and seen at a wait timeout: one question, zero closeouts, the person told; an O3 pull request: one question; two pull requests for one issue, the first merged after the second was saved: two questions, each naming its own number; negatives `OPEN`, `CLOSED`, `NONE`, `UNKNOWN`, a mismatching merge sentence: zero questions and zero closeouts, and a `CLOSED` number later reopened and merged: zero questions (the named limit); a crash between the print and the mark: one repeated question, never zero; a stage start with `partial` and number 812 and no coordinator running, then a start: one question; saved number 700 `OPEN` and a new `result.md` with number 731 renamed by a Status move: one question for 731; two copies holding 812 and 815: one question per merged number; a stubbed `UNKNOWN reason=foreign_repo`: one notice and none at the second wake. Each row must give zero questions on the old text where the plan says so (partial without grant row, O3, stage start, Status move, two copies); (F2) the two-pull-request row gives 1 question on the old text (the second number replaces the first) and 2 on the new text.

Covers: REQ-1593006, REQ-1593008, REQ-1593009

Acceptance criteria:
- (T10.AC1) On a merged, done and authorized case the replay shows exactly one question, one closeout request and one cleanup request, and repeated polls, deliveries and resume do not duplicate them; (R2:F5) a row with zero `worker_done` deliveries still gives exactly one question, and the send-once rule and the visible uncertain line are Task 4's check.
- (T10.AC2) (R2:F4) The existing walkthrough cases "a not-done result writes remaining.md and sends once", "partial or stopped keeps with not-releasable" and "an unclear closeout keeps the terminal" in `tests/skills/test_worker_contract.py` (about lines 6792, 6828 and 6832) still pass; no replay row merges, closes, releases or removes anything (stubbed external calls only).
- (T10.AC3) The replay fails on the old contract text for the rows named above and passes after Tasks 6 to 9; `uv run pytest tests/skills/test_worker_contract.py -q` passes.
Global constraints: - Limited form decided by the owner on 2026-12-22: no longer wait, no new watcher, cron job, sweep step or message type, `pr_gone` stays dropped, `result.md` keeps exactly its three lines, and the coordinator still asks the owner before closeout.
- The wording of every changed rule is the "text of record" in `.dev/brainstorms/20261222-040335-pr-submit-merge-alert/merged-requirements.md` (requirements MON-1 to MON-7 and RCV-1 to RCV-9) as corrected by `./source.md` (the design spec, sections 3 and 5). Where the two differ, `./source.md` wins.
- Defaults taken by the design so the plan builds without the owner's answers: the branch read (RCV-8) is not built and its fall-back limit sentence goes into the coverage sentence; reopened pull requests stay a named limit; the run note has no code reader, so the restart limit is named.
- Edit only `src/superclaude/` sources and `tests/`; the copies that `make sync-dev` makes under `.claude/` are not part of the change. Edit the three test pins named in each task in the same step as their text, red first, then green.
- Every `branch-landed.sh` call in a test is a stub of the whole script, including its `git fetch`; no test merges, closes, releases or removes anything.
- Size: about 35 product lines and about 400 test lines, inside the 500-line plan budget.
Start sha: 2ea7eb60025d8c2f5bdf92194b220cac6dd968f5
Diff against the start snapshot: diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 1ed0336ee..c6899b803 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -6945,6 +6945,381 @@ def test_walkthrough_cases_are_covered_by_phrases(case):
         assert phrase in block, (case, phrase)
 
 
+# --- Replay of the Post-merge finish route (issue 1593) ---
+# A test-local model of the coordinator's merge route. Its switches are read from the
+# Post-merge finish text and the O3 bullet, and the answers of branch-landed.sh (the stub
+# covers the whole script, including its `git fetch`) are a table of tokens. The model holds
+# nothing but the run note (saved numbers, merge-asked marks, told marks) and logs. It cannot
+# merge, close, release or remove anything: the only calls it records are the stubbed read,
+# the closeout request after a stubbed yes and the cleanup question.
+
+_SW_BLOCK_PHRASES = {
+    "save_every_outcome": "shows any outcome word",
+    "save_first": "before step (1) of any issue",
+    "read_every_copy": "in the `worktree_path` of each of the issue's handoff records",
+    "add_number": "adds its number beside the saved ones",
+    "all_triggers": "At every start, wake and wait timeout, for each pull request number",
+    "none_keeps_saved": "a `none` line never replaces a saved number",
+    "unknown_told_once": "told to the person once per number and reason",
+    "print_then_mark": "only after that print",
+}
+_SW_O3_PHRASES = {
+    "o3_saves": "saves that pull request's number in the issue's run note",
+    "o3_same_turn": "runs the Merge check for that number in the same turn",
+}
+
+
+def _o3_bullet() -> str:
+    return next(
+        ln
+        for ln in _standing_orders(_contract()).splitlines()
+        if ln.startswith("- 2026-12-03 (O3):")
+    )
+
+
+def _replay_switches(block: str, o3: str) -> dict:
+    sw = {k: p in block for k, p in _SW_BLOCK_PHRASES.items()}
+    sw.update({k: p in o3 for k, p in _SW_O3_PHRASES.items()})
+    merge = next(
+        ln for ln in block.splitlines() if ln.lstrip().startswith("- **Merge check.**")
+    )
+    # the order of the print and the mark is a switch of its own: both phrases, in order
+    sw["print_then_mark"] = sw["print_then_mark"] and merge.index(
+        "first prints the question"
+    ) < merge.index("sets the mark for that number")
+    return sw
+
+
+def _current_switches() -> dict:
+    return _replay_switches(_post_merge_block(), _o3_bullet())
+
+
+def _old_switches() -> dict:
+    """The switches of a text that lacks every phrase of issue 1593 (the old contract)."""
+    block, o3 = _post_merge_block(), _o3_bullet()
+    for phrase in (*_SW_BLOCK_PHRASES.values(), *_SW_O3_PHRASES.values()):
+        block, o3 = block.replace(phrase, ""), o3.replace(phrase, "")
+    return _replay_switches(block, o3)
+
+
+_NON_TRANSIENT = ("foreign_repo", "no_origin", "usage", "no_jq")
+
+
+class _Replay:
+    def __init__(self, sw, grant=True, saved=None):
+        self.sw, self.grant = sw, grant
+        self.saved = dict(saved or {})  # run note: number -> outcome word
+        self.asked, self.told = set(), set()  # run note: merge-asked and told marks
+        self.tokens = {}  # stubbed answers of branch-landed.sh, by number
+        self.prints, self.questioned = [], set()  # questions shown to the person
+        self.told_msgs, self.closeouts, self.cleanups, self.calls = [], [], [], []
+        self.crash_next_mark = False
+
+    def _save(self, sources):
+        for s in sources:
+            pr = s["pr"]
+            if pr is None:
+                if not self.sw["none_keeps_saved"]:
+                    self.saved.clear()
+                continue
+            if (s["file"] == "result.done" or s["copies"] > 1) and not self.sw[
+                "read_every_copy"
+            ]:
+                continue
+            if s["moved"] and not self.sw["save_first"]:
+                continue
+            if s["outcome"] != "succeeded" and not self.sw["save_every_outcome"]:
+                continue
+            if pr in self.saved or pr in self.asked:
+                continue
+            if not self.sw["add_number"]:
+                for old in [n for n in self.saved if n not in self.asked]:
+                    del self.saved[old]
+            self.saved[pr] = s["outcome"]
+
+    def _ask(self, pr) -> bool:
+        if self.sw["print_then_mark"]:
+            self.prints.append(pr)
+            self.questioned.add(pr)
+            if self.crash_next_mark:
+                self.crash_next_mark = False
+                return False
+            self.asked.add(pr)
+            return True
+        self.asked.add(pr)
+        if self.crash_next_mark:
+            self.crash_next_mark = False
+            return False
+        self.prints.append(pr)
+        self.questioned.add(pr)
+        return True
+
+    def merge_check(self):
+        for pr in sorted(self.saved):
+            if pr in self.asked:
+                continue
+            self.calls.append("branch-landed")
+            token = self.tokens.get(pr, "OPEN")
+            if token == "MERGED":
+                if not self._ask(pr):
+                    return
+            elif token in ("CLOSED", "NONE"):
+                self.told_msgs.append((token, pr))
+                self.asked.add(pr)
+            elif token.startswith("UNKNOWN:"):
+                reason = token.split(":", 1)[1]
+                key = ("unknown", pr, reason)
+                if (
+                    reason in _NON_TRANSIENT
+                    and self.sw["unknown_told_once"]
+                    and key not in self.told
+                ):
+                    self.told.add(key)
+                    self.told_msgs.append(key)
+
+    def turn(self, kind, sources=()):
+        if kind != "wake" and not self.sw["all_triggers"]:
+            return
+        self._save(sources)
+        self.merge_check()
+
+    def hint(self, sentence_pr, result_pr):
+        if sentence_pr != result_pr:
+            key = ("mismatch", result_pr, sentence_pr)
+            if key not in self.told:
+                self.told.add(key)
+                self.told_msgs.append(key)
+            return
+        self.merge_check()
+
+    def o3_open(self, pr, merge_seen):
+        if self.sw["o3_saves"]:
+            self.saved[pr] = "o3"
+        if merge_seen and self.sw["o3_same_turn"]:
+            self.merge_check()
+
+    def person_yes(self, pr):
+        if pr not in self.questioned or pr in self.closeouts:
+            return
+        if not self.grant:
+            self.told_msgs.append(("no-grant", pr))
+            return
+        self.calls.append("closeout")
+        self.closeouts.append(pr)
+        self.cleanups.append(pr)
+        self.calls.append("cleanup-question")
+
+
+def _src(pr, outcome="succeeded", file="result.md", copies=1, moved=False):
+    return {
+        "pr": pr,
+        "outcome": outcome,
+        "file": file,
+        "copies": copies,
+        "moved": moved,
+    }
+
+
+def _row_merged_in_the_window(sw, deliveries=0):
+    # a coordinator restarted from a note that holds the one number
+    r = _Replay(sw, saved={812: "succeeded"})
+    r.tokens[812] = "MERGED"
+    for _ in range(deliveries):
+        r.hint(812, 812)
+    for _ in range(3):
+        r.turn("wake", [_src(812)])
+    r.person_yes(812)
+    r.person_yes(812)
+    return r
+
+
+def _row_partial_without_grant_row(sw):
+    r = _Replay(sw, grant=False)
+    r.tokens[812] = "MERGED"
+    r.turn("timeout", [_src(812, "partial")])
+    r.turn("timeout", [_src(812, "partial")])
+    r.person_yes(812)
+    return r
+
+
+def _row_o3(sw):
+    r = _Replay(sw)
+    r.o3_open(900, merge_seen=False)
+    r.tokens[900] = "MERGED"
+    r.turn("wake")
+    return r
+
+
+def _row_o3_merge_seen(sw):
+    r = _Replay(sw)
+    r.tokens[900] = "MERGED"
+    r.o3_open(900, merge_seen=True)
+    return r
+
+
+def _row_two_pull_requests(sw):
+    r = _Replay(sw)
+    r.turn("wake", [_src(812)])
+    r.turn("wake", [_src(812), _src(815)])
+    r.tokens.update({812: "MERGED", 815: "MERGED"})
+    r.turn("wake", [_src(812), _src(815)])
+    return r
+
+
+def _row_stage_start(sw):
+    r = _Replay(sw)
+    r.tokens[812] = "MERGED"
+    r.turn("start", [_src(812, "partial", "result.done")])
+    return r
+
+
+def _row_status_move(sw):
+    r = _Replay(sw, saved={700: "succeeded"})
+    r.tokens.update({700: "OPEN", 731: "MERGED"})
+    r.turn("wake", [_src(731, moved=True)])
+    return r
+
+
+def _row_two_copies(sw):
+    r = _Replay(sw)
+    r.tokens.update({812: "MERGED", 815: "MERGED"})
+    r.turn("wake", [_src(812, copies=2), _src(815, copies=2)])
+    return r
+
+
+def _row_none_line(sw):
+    r = _Replay(sw, saved={812: "succeeded"})
+    r.tokens[812] = "MERGED"
+    r.turn("wake", [_src(None, "stopped")])
+    return r
+
+
+def _row_crash_between_print_and_mark(sw):
+    r = _Replay(sw, saved={812: "succeeded"})
+    r.tokens[812] = "MERGED"
+    r.crash_next_mark = True
+    r.turn("wake")
+    r.turn("wake")
+    return r
+
+
+# (row, builder, questions on the current text, questions on the old text or None)
+_REPLAY_ROWS = [
+    ("merged, no delivery", lambda sw: _row_merged_in_the_window(sw, 0), [812], None),
+    ("merged, one delivery", lambda sw: _row_merged_in_the_window(sw, 1), [812], None),
+    (
+        "merged, two deliveries",
+        lambda sw: _row_merged_in_the_window(sw, 2),
+        [812],
+        None,
+    ),
+    ("partial without a grant row", _row_partial_without_grant_row, [812], []),
+    ("pull request opened under O3", _row_o3, [900], []),
+    ("O3 run whose exit report prints merge_seen", _row_o3_merge_seen, [900], []),
+    ("two pull requests for one issue", _row_two_pull_requests, [812, 815], [815]),
+    ("stage start with a partial result.done", _row_stage_start, [812], []),
+    ("result renamed by a Status move", _row_status_move, [731], []),
+    ("two copies holding two numbers", _row_two_copies, [812, 815], []),
+    ("a none line after a saved number", _row_none_line, [812], None),
+    (
+        "crash between the print and the mark",
+        _row_crash_between_print_and_mark,
+        [812, 812],
+        None,
+    ),
+]
+
+
+@pytest.mark.parametrize(
+    "row,build,new,old", _REPLAY_ROWS, ids=[r[0] for r in _REPLAY_ROWS]
+)
+def test_the_replay_gives_the_planned_questions_on_the_current_text(
+    row, build, new, old
+):
+    assert build(_current_switches()).prints == new
+
+
+@pytest.mark.parametrize(
+    "row,build,new,old",
+    [r for r in _REPLAY_ROWS if r[3] is not None],
+    ids=[r[0] for r in _REPLAY_ROWS if r[3] is not None],
+)
+def test_the_replay_gives_other_answers_on_the_old_text(row, build, new, old):
+    assert build(_old_switches()).prints == old
+
+
+@pytest.mark.parametrize("deliveries", [0, 1, 2])
+def test_a_merged_done_and_authorized_case_asks_closes_and_cleans_once(deliveries):
+    r = _row_merged_in_the_window(_current_switches(), deliveries)
+    assert (r.prints, r.closeouts, r.cleanups) == ([812], [812], [812])
+    assert r.calls.count("cleanup-question") == 1
+
+
+def test_a_partial_result_without_a_grant_row_asks_once_runs_no_closeout_and_tells():
+    r = _row_partial_without_grant_row(_current_switches())
+    assert (r.prints, r.closeouts) == ([812], [])
+    assert r.told_msgs == [("no-grant", 812)]
+
+
+@pytest.mark.parametrize(
+    "token", ["OPEN", "CLOSED", "NONE", "UNKNOWN:gh_failed", "UNKNOWN:bad_json"]
+)
+def test_a_token_that_is_not_merged_gives_no_question_and_no_closeout(token):
+    r = _Replay(_current_switches(), saved={812: "succeeded"})
+    r.tokens[812] = token
+    r.turn("wake", [_src(812)])
+    r.turn("wake", [_src(812)])
+    r.person_yes(812)
+    assert (r.prints, r.closeouts, r.cleanups) == ([], [], [])
+
+
+def test_a_closed_number_later_reopened_and_merged_is_not_read_again():
+    r = _Replay(_current_switches(), saved={812: "succeeded"})
+    r.tokens[812] = "CLOSED"
+    r.turn("wake")
+    r.tokens[812] = "MERGED"
+    r.turn("wake")
+    assert r.prints == [] and r.told_msgs == [("CLOSED", 812)]
+
+
+def test_a_merge_sentence_with_another_number_starts_nothing_and_is_told_once():
+    r = _Replay(_current_switches(), saved={812: "succeeded"})
+    r.hint(999, 812)
+    r.hint(999, 812)
+    assert (r.prints, r.closeouts) == ([], [])
+    assert r.told_msgs == [("mismatch", 812, 999)]
+
+
+def test_an_unknown_for_a_foreign_repository_is_told_once_and_not_at_the_second_wake():
+    r = _Replay(_current_switches(), saved={812: "succeeded"})
+    r.tokens[812] = "UNKNOWN:foreign_repo"
+    r.turn("wake")
+    r.turn("wake")
+    assert r.prints == [] and r.told_msgs == [("unknown", 812, "foreign_repo")]
+
+
+def test_a_saved_700_that_is_open_and_a_new_731_ask_one_question_for_731():
+    # the row of a Status move: 700 stays saved and open, 731 is added and asked
+    r = _row_status_move(_current_switches())
+    assert r.prints == [731] and sorted(r.saved) == [700, 731]
+
+
+def test_the_replay_keeps_a_question_after_a_crash_between_the_print_and_the_mark():
+    sw = dict(_current_switches(), print_then_mark=False)
+    assert (
+        _row_crash_between_print_and_mark(sw).prints == []
+    )  # a mark before the print loses it
+
+
+def test_the_replay_records_only_stubbed_reads_requests_and_questions():
+    for _row, build, _new, _old in _REPLAY_ROWS:
+        assert set(build(_current_switches()).calls) <= {
+            "branch-landed",
+            "closeout",
+            "cleanup-question",
+        }
+
+
 # --- Terminal settlement under the standing order of 2026-12-04 (issue 771) ---
 
 _NEVER_SETTLEMENT = (


Codegraph context
index_state: fresh
checked_at: 2026-12-22T06:23:09Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1593
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1593
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor; no dependent outside the touched files was found.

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
