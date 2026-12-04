740579ef3d9ae7ceac8cf3c1ab3c7f00b38ed419
Review one task for spec compliance.

Task brief: ## Task 6: Update and extend the pins in tests/commands/test_sweep_command.py

Depends on: Task 3, Task 4

Edit `tests/commands/test_sweep_command.py`, the `_COMMON_PINS` list.

- Add one new entry after the "exempt-reply-precedence-for-that-one-reply" entry, in the existing tuple form (id, part, style phrase, skill phrase): id "open-questions-block-still-printed-in-the-exempt-reply", part "exception", style phrase "is still required at the end of that reply, after the counts and the report path", skill phrase "is still printed after the counts and the report path".

Acceptance criteria:
- T6.AC1: `uv run pytest tests/commands/test_sweep_command.py -q` passes with the new pin in both `test_style_carries_common_rule_clause` and `test_skill_carries_common_rule_clause`, and the new pin fails if either new sentence is removed.
Global constraints: - Edit only the files named in the tasks. Never edit the installed `~/.claude/output-styles/pragmatic.md`, and never stage anything under `.claude/` (gitignored sync output of `src/`).
- `src/superclaude/hooks/scripts/pragmatic-subagent.js` is not edited: it strips the frontmatter and injects the whole style body into every subagent, so the scope sentence written in the style (the rule binds the top-level session only) is what keeps subagents from printing the block.
- The style rule that starts "- EVERY response includes a DONE / NEXT table." stays exactly one primary bullet plus four sub-bullets, and the pinned sentences of that rule stay word for word, including "in any other response it closes the response" (pragmatic.md line 22) and "Non-exempt replies keep the ordinary table and its placement" (pragmatic.md line 25). The block is made to follow them by a precedence sentence in the new section, not by editing them.
- Counted text in the style stays true (tests/commands/test_sweep_command.py lines 552-556, 622-624 and 627-632): "Except for the sweep chat-summary exception above," occurs exactly 6 times and never inside the primary rule (new text must not reuse that phrase), "non-exempt example" occurs exactly 4 times (never write "non-exempt examples"), "| Status | Result |" occurs 4 times and "| NEXT | None. |" twice.
- No em dash and no en dash anywhere in the style text. The sweep skill must not contain the words stop, retry, release, merge or removal (a test bans them) and must not contain the path `src/superclaude/`.
- Chosen form for an empty list: the block is always printed and reads "None.". Chosen heading: "**Open questions for you:**" (the phrase "waiting on you" is banned inside the section, so the heading must not contain it).
- Chosen rule for the file: `.dev/open-asks.md` is never committed. It is kept out of git by adding one line to the file that `git rev-parse --git-path info/exclude` prints, not by editing `.gitignore`. `.dev/tasks/` stays staged as the owner rule says; this file is a different path.
- Steps that belong to the session after this plan is implemented and are not tasks here: commit, push, `/sc:pr-submit --monitor 3`, then writing `.dev/issues/pragmatic-open-asks/result.md` (outcome, pull request link, what changed, anything not done) and telling the coordinator that the pull request is open. They need the pull request link, which this plan is barred from creating.
Start sha: 740579ef3d9ae7ceac8cf3c1ab3c7f00b38ed419
Diff against the start snapshot: diff --git a/tests/commands/test_sweep_command.py b/tests/commands/test_sweep_command.py
index e8291c14d..783c6d33e 100644
--- a/tests/commands/test_sweep_command.py
+++ b/tests/commands/test_sweep_command.py
@@ -273,6 +273,13 @@ _COMMON_PINS = [
         "sentence, a recommended action and a gloss of every label; nothing else about "
         "those rules changes.",
     ),
+    # The open questions block still ends the exempt reply.
+    (
+        "open-questions-block-still-printed-in-the-exempt-reply",
+        "exception",
+        "is still required at the end of that reply, after the counts and the report path",
+        "is still printed after the counts and the report path",
+    ),
     # What does and does not establish the assignment.
     (
         "not-established-by-invoking-quoting-table-request-or-word",
=== new untracked file: .dev/tasks/to-do/TASK-WF-implementTheBrie-20261204-013653/artifacts/t6-checks.log ===
## with the new pin
============================= 123 passed in 0.23s ==============================
=========================== 123 deselected in 0.06s ============================
## mutation: style sentence removed
======================== 1 failed, 122 passed in 0.25s =========================
## mutation: skill sentence removed
======================== 1 failed, 122 passed in 0.25s =========================
## restored
============================= 123 passed in 0.23s ==============================
src/superclaude/output-styles/pragmatic.md: OK
src/superclaude/skills/sc-sweep-protocol/SKILL.md: OK
## ruff
All checks passed!
1 file already formatted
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
