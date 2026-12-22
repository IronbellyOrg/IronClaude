380acddbe58926236396a015fa272c20a3d90091
Review one task for spec compliance.

Task brief: ## Task 4: Carry a seen merge in the agent's single completion message

Depends on: Task 3

In `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` edit block `submit` step 7 (about line 56): when the run of the monitor printed `merge_seen`, the last step's completion message body starts with the sentence `Pull request <number> in <R> merged.` using the number on the `pull_request:` line (`<R>` is the placeholder the template code already fills), and nothing else is run for the merge; (R2:F6) this merge sentence goes on its own line after step 7, which stays a whole unchanged line. Edit block `result` (about line 91): the completion call is sent once; when it fails or its result is unclear it is not sent again and the final message ends with the line `completion send uncertain: exit <code>`, the code printed only when one was observed; (R2:F6) as a new sentence after "when that is the truth." (its period kept) add that a run whose monitor report printed `merge_seen` and had no other failure never writes `failed` or `blocked` for the merge alone, it writes `succeeded` when the acceptance criteria are met or `partial` when criteria remain, and a separate real failure keeps its truthful outcome. The three result lines and the plain-words rule for the body (no tool or command name, no word ending in `.claude`) stay. In `tests/skills/test_launch_prompt_handoff.py` write the tests first: block `submit` holds `merge_seen` and the sentence; block `result` holds `completion send uncertain` and the outcome rule; the result block still lists exactly the three keys (`test_c9_result_block_still_three_lines`, about line 388, still passes); the new sentences hold no word the plain-words rule forbids. (R2:F6) The new text names no "orca", `--monitor`, `/sc:pr-submit`, `git push` or `git commit`, which protects the pins in `tests/skills/test_launch_prompt_handoff.py` (about lines 90-93, 203, 452 and 617-621) and `tests/skills/test_issue_protocol.py` (about line 358). (F3) In the same step move the whole-file sha256 pin of `templates/launch-prompt.md` in `tests/skills/test_issue_protocol.py` (about lines 2609-2623, checked by `test_stage_text_is_unchanged`, about lines 2669-2676) to the sha256 of the edited file, with a comment that names the previous digest and says the card-moving text (the `stage.md` clause at about lines 32 and 68) is unchanged.

Covers: REQ-1593002, REQ-1593006

Acceptance criteria:
- (T4.AC1) A launched agent whose monitor run printed `merge_seen` sends one completion message that starts `Pull request <number> in <R> merged.`; an unclear send is never repeated and is visible in the final message, so an uncertain delivery is not silently called successful.
- (T4.AC2) `result.md` keeps exactly three lines and the outcome rule does not turn a real failure into success.
- (T4.AC3) The new tests fail on the old template and pass after the edit; `uv run pytest tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_protocol.py -q` passes.
- (T4.AC4) Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:56
Global constraints: - Limited form decided by the owner on 2026-12-22: no longer wait, no new watcher, cron job, sweep step or message type, `pr_gone` stays dropped, `result.md` keeps exactly its three lines, and the coordinator still asks the owner before closeout.
- The wording of every changed rule is the "text of record" in `.dev/brainstorms/20261222-040335-pr-submit-merge-alert/merged-requirements.md` (requirements MON-1 to MON-7 and RCV-1 to RCV-9) as corrected by `./source.md` (the design spec, sections 3 and 5). Where the two differ, `./source.md` wins.
- Defaults taken by the design so the plan builds without the owner's answers: the branch read (RCV-8) is not built and its fall-back limit sentence goes into the coverage sentence; reopened pull requests stay a named limit; the run note has no code reader, so the restart limit is named.
- Edit only `src/superclaude/` sources and `tests/`; the copies that `make sync-dev` makes under `.claude/` are not part of the change. Edit the three test pins named in each task in the same step as their text, red first, then green.
- Every `branch-landed.sh` call in a test is a stub of the whole script, including its `git fetch`; no test merges, closes, releases or removes anything.
- Size: about 35 product lines and about 400 test lines, inside the 500-line plan budget.
Start sha: 380acddbe58926236396a015fa272c20a3d90091
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
index d0b88e2dd..87bc78e11 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
@@ -55,6 +55,8 @@ The owner asked for the commit and push by passing `--submit`. This replaces the
 6. Push the current feature branch with `git push origin <branch>`, never `master` or `main`, and never with `--force` or `--force-with-lease`.
 7. Run `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."` through the Skill tool. Never merge.
 
+If the report of that last run prints a `merge_seen` line, the body of the completion call in the last step starts with the sentence `Pull request <number> in <R> merged.`, using the number on the `pull_request:` line of the result file; nothing else is run for the merge.
+
 <!-- block:research -->
 Stage: research. Step 1 of `next-steps.md` is `/sc:research` on `.dev/issues/<N>/issue-summary.md`. Keep its report under `.dev/issues/<N>/`.
 
@@ -88,4 +90,4 @@ artifacts: <repo-relative paths, comma separated, or empty>
 pull_request: <the number, or none>
 ```
 
-Use `failed`, `blocked` or `partial` in place of `succeeded` when that is the truth. When you have a Dispatch, after the result file is written send one completion call as a single Bash line: `orca orchestration send --from <handle> --type worker_done --subject "<subject>" --body "<body>" --task-id <task_id> --dispatch-id <dispatch_id> --outcome succeeded --report-path .dev/issues/<N>/result.md`. Take the handle, task id and dispatch id from the preamble, and use --outcome failed when the outcome in the result file is failed or blocked, and --outcome succeeded when it is succeeded or partial. Plain words only; no tool or command names and no word that ends in .claude or .claude/ in the subject or body. A session without a Dispatch sends nothing and ends with the result file. The coordinator reads this file and does everything on GitHub itself.
+Use `failed`, `blocked` or `partial` in place of `succeeded` when that is the truth. A run whose monitor report printed `merge_seen` and had no other failure never writes `failed` or `blocked` for the merge alone: it writes `succeeded` when the acceptance criteria are met or `partial` when criteria remain, and a separate real failure keeps its truthful outcome. When you have a Dispatch, after the result file is written send one completion call as a single Bash line: `orca orchestration send --from <handle> --type worker_done --subject "<subject>" --body "<body>" --task-id <task_id> --dispatch-id <dispatch_id> --outcome succeeded --report-path .dev/issues/<N>/result.md`. Take the handle, task id and dispatch id from the preamble, and use --outcome failed when the outcome in the result file is failed or blocked, and --outcome succeeded when it is succeeded or partial. Plain words only; no tool or command names and no word that ends in .claude or .claude/ in the subject or body. A session without a Dispatch sends nothing and ends with the result file. Send the completion call once: when it fails or its result is unclear, do not send it again, and end your final message with the line `completion send uncertain: exit <code>`, writing the code only when you observed one. The coordinator reads this file and does everything on GitHub itself.
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index e2ebc1e6e..e5d22b629 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -2620,7 +2620,10 @@ STAGE_TEXT_PINS = {
             # text is unchanged. The previous digest was 084214b0367274d9c1d8bc40bbfae820aa9dd541e8cb8fd72449ac40789ec1c0.
             # Issue 1298 changed the marker sentence of the common block (an ask block, not one line);
             # the card-moving text is unchanged. The previous digest was 248c91c5a6e8b3f8df132d94311808f6a0c42e582863b7181014be668a5e0f7c.
-            "05140e0297f7d9c1703d0061990be697a33e70cbce44604c65fe952de13bf4b6",
+            # Issue 1593 added the merge sentence to the --submit block and the outcome and send-once
+            # sentences to the result block; the card-moving text (the stage.md clause at lines 32 and
+            # 68) is unchanged. The previous digest was 05140e0297f7d9c1703d0061990be697a33e70cbce44604c65fe952de13bf4b6.
+            "fd8407a51af4ad4d7f5760df724c3ea97258234abd7231b9009b115a1bb6c71f",
         ),
     ],
 }
diff --git a/tests/skills/test_launch_prompt_handoff.py b/tests/skills/test_launch_prompt_handoff.py
index 5947537f5..40eb34c91 100644
--- a/tests/skills/test_launch_prompt_handoff.py
+++ b/tests/skills/test_launch_prompt_handoff.py
@@ -399,6 +399,58 @@ def test_c9_skill_states_no_script_checks_the_choice():
     assert SKILL_SENTENCE in SKILL.read_text(encoding="utf-8")
 
 
+# --- issue 1593: a merge the monitor saw travels in the one completion message ----
+
+MERGE_BODY_START = f"Pull request <number> in {REPO} merged."
+
+
+def test_1593_the_merge_sentence_has_its_own_line_after_step_seven():
+    lines = _render("full", True).splitlines()
+    at = lines.index(PR_SUBMIT_STEP)  # step 7 stays a whole unchanged line
+    assert lines[at + 1] == ""  # the merge sentence is a paragraph of its own
+    line = lines[at + 2]
+    assert line.startswith("If the report of that last run prints a `merge_seen` line")
+    assert MERGE_BODY_START in line
+    assert "`pull_request:` line" in line
+    assert "nothing else is run for the merge" in line
+    # the line sits outside step 7 and holds none of the words the prompt keeps in submit
+    for token in (*PR_TOKENS, "orca"):
+        assert token not in line, token
+
+
+def test_1593_the_completion_call_is_sent_once_and_an_unclear_send_stays_visible():
+    text = _render("full", True)
+    added = text[
+        text.index("when that is the truth.") : text.index("The coordinator reads this")
+    ]
+    assert "Send the completion call once" in added
+    assert "do not send it again" in added
+    assert "`completion send uncertain: exit <code>`" in added
+    assert "writing the code only when you observed one" in added
+
+
+def test_1593_a_seen_merge_alone_never_makes_the_outcome_failed_or_blocked():
+    text = _render("full", True)
+    rule = "never writes `failed` or `blocked` for the merge alone"
+    assert rule in text
+    assert text.index("when that is the truth.") < text.index(rule)
+    assert "it writes `succeeded` when the acceptance criteria are met" in text
+    assert "`partial` when criteria remain" in text
+    assert "a separate real failure keeps its truthful outcome" in text
+
+
+@pytest.mark.parametrize("level", LEVELS)
+def test_1593_the_added_result_text_keeps_the_plain_words_rule(level):
+    text = _render(level, level == "full")
+    added = text[
+        text.index("when that is the truth.") : text.index("The coordinator reads this")
+    ]
+    rest = added.replace(f"`{_call_in(added)}`", "")
+    for word in ("orca", *PR_TOKENS):
+        assert word not in rest, word
+    assert text.rstrip().endswith("does everything on GitHub itself.")
+
+
 # --- issue 1446: the completion call of the brief and of the prompt are one text ---
 
 COMPLETION_CALL = re.compile(r"`(orca orchestration send --from [^`\n]*)`")


Codegraph context
index_state: fresh
checked_at: 2026-12-22T06:23:09Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1593
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1593
call codegraph only when index_state: fresh, never to widen scope
Q2b: launch-prompt.md is rendered by orca_worktree.py render_prompt and read by the tests that were run and pass (test_launch_prompt_handoff.py, test_issue_protocol.py, test_issue_orca_worktree.py, test_worker_contract.py); the whole-file digest pin in test_issue_protocol.py was moved.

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
