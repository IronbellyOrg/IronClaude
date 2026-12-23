e7b45a6d2e9319c3c6b20d65750d5e594c0210c2
Review one task for spec compliance.

Task brief: T3 (Task 3: Replace the whole-file handed-off filter with adjacency-only removal). Package folder: .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-185141/ (plan file TASK-WF-remediationSourc-20261222-185141.md, lines 49-62 hold Task 3; `./artifacts/` in the AC means that folder's artifacts/ subfolder). Covers: REQ-1612001.
Task text: In `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`, function `cmd_append` (lines 554 to 592 before the change): delete the list comprehension that follows `record = _handed_off_lines(Path(args.criteria))` (lines 578 to 583), which drops every line equal to `_HANDED_HEADER` or matching `_HANDED_LINE` across the whole target. In the `if blocks:` branch, build the set of line indexes to drop from each `(start, end)` pair of `find_blocks(lines)`: the block lines themselves plus the contiguous run of lines starting at `end + 1` whose text (after `rstrip("\r\n")`) equals `_HANDED_HEADER` or matches `_HANDED_LINE`, stopping at the first line that is neither. Skip a line when its index is in that set, and keep the existing rule that the new block is written where the first old block stood. Leave the `else` branch (no block in the target) removing nothing. Keep `record = _handed_off_lines(...)` and the insertion of `_HANDED_HEADER` and the carried records directly after the new block. `find_blocks` already ignores fenced code, so fenced text is never adjacent to a block. The only callers are `build_parser` (`append.set_defaults(func=cmd_append)`) and `main` (`args.func(args)`); neither changes.
Acceptance criteria:
T3.AC1: `uv run pytest tests/skills/test_issue_criteria.py -v` passes in full, including the three tests from Tasks 1 and 2 and the existing carry, two-block and fenced-block tests; the output is saved to `./artifacts/t3-test.log`.
T3.AC2: Running `append` with a source that has no records on a target holding a fenced handed-off example and an unrelated record leaves both lines in the file, and the printed summary keeps its keys `status`, `items`, `replaced` (and `handed_off` only when a record is carried).
T3.AC3: `_handed_off_lines`, `_HANDED_HEADER`, `_HANDED_LINE`, `render_block`, `find_blocks` and `check_block` are unchanged, and `build_parser` and `main` are not edited.
T3.AC4: No new mypy errors (R1:M-1): `uv run --extra dev mypy src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` reports no error that is absent from the baseline `./artifacts/t3-mypy-baseline.log` saved before this task.
T3.AC5: Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:605
Evidence available: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-185141/artifacts/t3-test.log` (56 passed), `.../artifacts/t3-mypy.log` (the same single no-any-return error as the baseline, line shifted from 665 to 671), `.../artifacts/t3-mypy-baseline.log`.
Global constraints: ## Constraints (plan lines 17-21)
- The only product file changed is `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`; the only test file changed is `tests/skills/test_issue_criteria.py`. The development copy under `.claude/` is refreshed by `make sync-dev` and is never staged or edited by hand.
- `_handed_off_lines`, `_HANDED_HEADER`, `_HANDED_LINE`, the record format and the JSON summary printed by `append` (`status`, `items`, `replaced`, and `handed_off` when a record is carried) stay unchanged.
- The tests run the real script through the `run(...)` helper of `tests/skills/test_issue_criteria.py` and build criteria files with its `_block(tmp_path)` helper, which gives three items with ids `REQ-899001` to `REQ-899003`.
Start sha: e7b45a6d2e9319c3c6b20d65750d5e594c0210c2
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
index 26de58f4a..48898277a 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
@@ -559,9 +559,21 @@ def cmd_append(args: argparse.Namespace) -> int:
     new_block = [line.rstrip("\r\n") + "\n" for line in block]
     if blocks:
         first = blocks[0][0]
+        # Drop each old block and the hand-off run the claim wrote right after it;
+        # a header or record anywhere else in the file is the author's text.
+        drop: set[int] = set()
+        for start, end in blocks:
+            drop.update(range(start, end + 1))
+            index = end + 1
+            while index < len(lines):
+                text = lines[index].rstrip("\r\n")
+                if text != _HANDED_HEADER and not _HANDED_LINE.match(text):
+                    break
+                drop.add(index)
+                index += 1
         kept: list[str] = []
         for index, line in enumerate(lines):
-            if any(start <= index <= end for start, end in blocks):
+            if index in drop:
                 if index == first:
                     kept.extend(new_block)
                 continue
@@ -575,12 +587,6 @@ def cmd_append(args: argparse.Namespace) -> int:
             result.append("\n")
         result.extend(new_block)
     record = _handed_off_lines(Path(args.criteria))
-    result = [
-        line
-        for line in result
-        if line.rstrip("\r\n") != _HANDED_HEADER
-        and not _HANDED_LINE.match(line.rstrip("\r\n"))
-    ]
     if record:
         end = find_blocks(result)[0][1]
         result[end + 1 : end + 1] = [line + "\n" for line in [_HANDED_HEADER, *record]]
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
