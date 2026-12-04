064c6bc40e20d8905d0ce341c498e84b01413401
Review one task for spec compliance.

Task brief: ## Task 18: Test closeout without a Fix approach criterion

Depends on: Task 12, Task 15, Task 17

Add tests to `tests/skills/test_closeout_protocol.py` (requirements TR-22, TR-23, TR-24; `./source.md` sections 4.8 and 8), using the file's existing verdict harness (`verdict_text`, `issue_with_verdict`, `make_world`, `scratch`, the `MALFORMED` mutation table at lines 1700-1744 and `_no_write_and_refused`):

- A `done` verdict with an `[acceptance]` and a `[test_plan]` criterion, both `delivered` by a pull request whose files differ from the files a Fix approach in the issue body names, is accepted by `settle.sh`. `make_world` fixes the issue body, so set the issue body with a Fix approach through `scratch.state` directly.
- A verdict that has a `[fix_approach]` criterion with any delivered word is refused with a reason on stderr (add a `fix_approach_source` entry to `MALFORMED` that replaces `[done_when]` with `[fix_approach]`).
- The source list in `refs/done-check.md`, in `templates/done-verdict.md` and in `scripts/settle.sh` is the same four words, and none holds `fix_approach`.
- The sentence about judging a Test plan item by its behaviour is present in `refs/done-check.md`.

Acceptance criteria:
- `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py` passes.
- Putting `fix_approach` back into the `settle.sh` source list in a temporary copy makes the new refusal test fail.
- After the last skill edit of Tasks 12 to 17, `make sync-dev && make verify-sync` exits 0 (requirement acceptance criterion 9 of `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md`).

AC ids (source order):
T18.AC1: `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py` passes.
T18.AC2: Putting `fix_approach` back into the `settle.sh` source list in a temporary copy makes the new refusal test fail.
T18.AC3: After the last skill edit of Tasks 12 to 17, `make sync-dev && make verify-sync` exits 0 (requirement acceptance criterion 9 of `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md`).
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: 064c6bc40e20d8905d0ce341c498e84b01413401
Diff against the start snapshot: diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index a2993e4bb..0dc45bc87 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -1733,6 +1733,7 @@ MALFORMED = {
         " | The issue lists one done criterion.", ""
     ),
     "source_outside_the_set": lambda t: t.replace("[done_when]", "[hunch]"),
+    "fix_approach_source": lambda t: t.replace("[done_when]", "[fix_approach]"),
     "pr_not_in_the_fixed_form": lambda t: t.replace(
         "[target_pr] PR #34", "[target_pr] 34"
     ),
@@ -4318,3 +4319,80 @@ def test_not_merged_check_accepts_the_new_why_token() -> None:
     line = "ISSUE escalated n=12 why=not_merged note=none\n"
     res = _run_check(GOOD_LINES.replace(GOOD_LINES.split("\n", 1)[0] + "\n", line))
     assert res.code == 0 and res.lines == ["CHECK ok"]
+
+
+# ---------------------------------------------------------------------------
+# Closeout judges done by the criteria, not by the Fix approach (issue 1083)
+# ---------------------------------------------------------------------------
+
+FOUR_SOURCES = ["test_plan", "acceptance", "done_when", "other"]
+
+
+def test_a_different_approach_that_meets_the_criteria_is_done(scratch: Scratch) -> None:
+    make_world(scratch)
+    # the issue body names a Fix approach whose files are not the files the merged change touches
+    scratch.state["issues"][str(ISSUE_N)]["body"] = (
+        "## Fix approach\n1. Edit `src/other.py` and `src/more.py`.\n"
+        "## Test plan\n- A test covers the widget.\n"
+        "## Acceptance criteria\n- The widget works\n"
+    )
+    scratch.save_state()
+    criteria = [
+        "- [acceptance] The widget works | delivered | PR #34: a.py, b.py",
+        "- [test_plan] A test covers the widget | delivered | PR #34: a.py",
+    ]
+    res = issue_with_verdict(scratch, verdict_text(criteria=criteria))
+    _expect_line(res, "ISSUE", 0, how="closed_now")
+
+
+@pytest.mark.parametrize(
+    ("word", "delivered", "delivery"),
+    [
+        ("done", "delivered", "PR #34: a.py"),
+        ("not_done", "partly", "PR #34: a.py"),
+        ("not_done", "not_delivered", "none"),
+        ("unclear_escalate", "unknown", "none"),
+    ],
+)
+def test_a_fix_approach_criterion_is_refused_with_any_delivered_word(
+    scratch: Scratch, word: str, delivered: str, delivery: str
+) -> None:
+    make_world(scratch)
+    extra = {"unsettled": "x", "question": "y"} if word == "unclear_escalate" else {}
+    criteria = [f"- [fix_approach] Follow the planned steps | {delivered} | {delivery}"]
+    res = issue_with_verdict(scratch, verdict_text(word, criteria=criteria, **extra))
+    _no_write_and_refused(res, scratch)
+    assert res.stderr.strip(), "the reason of a refusal goes to stderr"
+
+
+def test_the_source_list_is_the_same_four_words_in_the_script_the_ref_and_the_template() -> (
+    None
+):
+    script = SETTLE.read_text(encoding="utf-8")
+    ref = (REFS_DIR / "done-check.md").read_text(encoding="utf-8")
+    template = (TEMPLATES_DIR / "done-verdict.md").read_text(encoding="utf-8")
+    in_script = re.search(r'SOURCES = "([^"]*)"', script)
+    in_ref = re.search(r"The source is one of ([^.]*)\.", ref)
+    in_template = re.search(
+        r"^- \[<([^>]*)>\] <the issue's own criterion", template, re.M
+    )
+    in_comment = re.search(r"Sources for criteria: ([^.]*)\.", template)
+    assert in_script and in_ref and in_template and in_comment
+    assert in_script.group(1).split() == FOUR_SOURCES
+    assert [w.strip("` ") for w in in_ref.group(1).split(",")] == FOUR_SOURCES
+    assert [w.strip() for w in in_template.group(1).split("|")] == FOUR_SOURCES
+    assert [w.strip() for w in in_comment.group(1).split(",")] == FOUR_SOURCES
+    for text in (script, ref, template):
+        assert "fix_approach" not in text
+
+
+def test_done_check_says_the_fix_approach_is_never_a_criterion_and_judges_by_behaviour() -> (
+    None
+):
+    flat = " ".join((REFS_DIR / "done-check.md").read_text(encoding="utf-8").split())
+    for phrase in (
+        "The Fix approach is read to see what was planned and is never a criterion",
+        "a change that meets the criteria by a different approach is judged `done`",
+        "Judge a Test plan item by the behaviour it checks, not by the file or command it names",
+    ):
+        assert phrase in flat, phrase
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
