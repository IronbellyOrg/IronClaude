f7cf84096f6cd0e6f397a3ed06f8f66143ee7375
Review one task for spec compliance.

Task brief: 
## Task 1: Refuse a comment recommendation whose target the same reply does not rule Overlap

Covers: REQ-1051001, REQ-1051003

In `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py`, function `problems_of` (defined at line 81; its line loop runs from line 126 and its dependency check sits at lines 192 to 203), read the `## Recommendation` section and bind each comment line to a ruling of the same reply.

Add a module constant beside `DEPENDENCY_RE` (line 46): `COMMENT_RE = re.compile(r"comment on #(\d+) instead")`. In the line loop, where the `SECTIONS` branch (lines 128 to 131) sets `in_rulings` and `in_dependencies`, also set an `in_recommendation` flag that is true only after the heading `## Recommendation`, and reset it to false on any other line that starts with `#`, so a comment under an unknown heading such as `### x` is ignored exactly as the merge ignores it (`merge_related_issues.py` lines 81 to 83) (R2:M3). For a nonblank line inside that section that does not start with `<!--`, and before the `continue` at lines 144 and 145 (as the dependency block at lines 132 to 143 does, because a check placed after that `continue` never runs on a recommendation line) (R2:M3), normalise it exactly as `_line_text` of `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py` does (line 108: remove a leading `- `, then strip backticks, asterisks and spaces) and `COMMENT_RE.match` it at the start of the normalised line (first target only, as the merge reads it with `_REC.match` at lines 61 and 151). Record the line number and the integer target of each match. After the loop, next to the dependency check, add one problem for each recorded line whose target has no completed Overlap ruling in this reply (`kind_of.get(target) != "Overlap"`): the reason text is exactly `the comment recommendation has no completed Overlap ruling for that issue`. The check runs with and without the `members` argument. Lines that do not match (`post with the overlap stated`, `None`, a capitalised `Comment on ...` line, the placeholder `comment on #<M> instead`, a line that only mentions the phrase mid-sentence) are ignored, as the merge ignores them. Update the module docstring (lines 15 to 23) with one sentence that says a comment recommendation must name an issue that the same reply rules Overlap.

Acceptance criteria:
- T1.AC1: A reply that rules #702 as Overlap and recommends `comment on #702 instead, because x` returns no problem from `problems_of(text, {702})` and none from `problems_of(text)`.
- T1.AC2: A reply that rules #702 as Related, Blocks, Blocked by, Duplicate or None and recommends `comment on #702 instead` returns exactly one problem with the reason `the comment recommendation has no completed Overlap ruling for that issue`, reported at the recommendation line.
- T1.AC3: A reply that rules only #703 and recommends `comment on #702 instead` returns that same single problem, with and without `members`.
- T1.AC4: `comment on #7020 instead` is checked against #7020, never against #702.
- T1.AC5: The bullet, backtick and bold shapes (`- comment on #702 instead`, `` `comment on #702 instead` ``, `**comment on #702 instead**`) bind exactly like the bare line; `post with the overlap stated`, `None`, `Comment on #702 instead` and `comment on #<M> instead` produce no problem.
- T1.AC6: The existing check of an unfilled template (`tests/skills/test_issue_post_guards.py` lines 214 to 223, exactly one problem `the file holds no completed ruling row`) still holds, and `uv run pytest tests/skills/test_issue_post_guards.py` passes.

Global constraints: 
- Change only these files: `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py`, `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py`, `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `tests/skills/test_issue_build_shortlist.py` and `tests/skills/test_issue_post_guards.py`. Do not touch `src/superclaude/skills/sc-issue-protocol/templates/related-issues.md`, `src/superclaude/agents/issue-judge-t2.md`, `tests/skills/test_worker_contract.py` or any quote-retention behaviour (that is issue 1080).
- Owner ruling (issue 1051, 2026-12-20): two comment recommendations that name one existing issue count once, lead to one comment there, and the second agreement is recorded. The merge keeps its refusal of two identical complete replies and never rejects a comment target that another reply ruled; only the validator binds a comment line to its own reply.
- In `src/superclaude/skills/sc-issue-protocol/refs/create.md` edit only line 34 (Wave 1b paragraph) and line 109 (Contradiction prompt rule paragraph). Leave byte-identical every paragraph that contains the text `gh api` (lines 9, 20, 22, 115, 121 and 122): `tests/skills/test_worker_contract.py` pins such paragraphs by exact text.
- The annotation text is plain ASCII with no dash character: `(recommended by <N> replies)`, written only when N is above 1 on a `comment on #<M> instead` line. A single reply keeps the bare phrase, and `post with the overlap stated` stays bare and deduplicated, so the single-reply assertions of the existing tests keep passing.
- Never stage or commit anything under `.claude/`; run `make sync-dev` before `make verify-sync` and edit only the `src/` side.

Start sha: f7cf84096f6cd0e6f397a3ed06f8f66143ee7375
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py b/src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py
index 54fa3b754..7e9b879a5 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py
@@ -17,7 +17,9 @@ With ``--group`` (the records of the judge's group, written by
 ruling about any other issue is refused, so a crafted issue cannot steer a
 dependency write to an unrelated issue and no flagged issue goes unjudged. Every
 line of ``## Dependencies`` must name an issue that has a completed ruling of the
-same kind (Blocks or Blocked by) in the rulings table. With ``--description`` every
+same kind (Blocks or Blocked by) in the rulings table, and a ``comment on #<M> instead``
+line of ``## Recommendation`` must name an issue that the same reply rules Overlap
+(issue 1051). With ``--description`` every
 quote about the new description must occur in it, and every quote about an existing
 issue must occur in that issue's title or body in the group records (compared
 without case and with the whitespace collapsed), so a fabricated quote is refused.
@@ -44,6 +46,7 @@ MAX_QUOTE = 200
 MAX_WHY = 400
 MAX_CHARS = 30000
 DEPENDENCY_RE = re.compile(r"(Blocked by|Blocks) #(\d+)(?::.*)?")
+COMMENT_RE = re.compile(r"comment on #(\d+) instead")
 
 
 def _scan_kinds(text: str) -> list[str]:
@@ -120,15 +123,20 @@ def problems_of(
     ruled_numbers: set[int] = set()
     kind_of: dict[int, str] = {}
     dependencies: list[tuple[int, str, int]] = []
+    comments: list[tuple[int, int]] = []  # (line, target)
     completed = 0
     in_rulings = table_first
     in_dependencies = False
+    in_recommendation = False
     for number, line in enumerate(lines, start=1):
         stripped = line.strip()
         if stripped in SECTIONS:
             in_rulings = stripped == "## Rulings"
             in_dependencies = stripped == "## Dependencies"
+            in_recommendation = stripped == "## Recommendation"
             continue
+        if stripped.startswith("#"):
+            in_recommendation = False  # the merge also ends the section at any '#' line
         if in_dependencies and stripped and not stripped.startswith("<!--"):
             entry = stripped.removeprefix("- ").strip("`").strip()
             match = DEPENDENCY_RE.fullmatch(entry)
@@ -141,6 +149,11 @@ def problems_of(
                 )
             elif match:
                 dependencies.append((number, match[1], int(match[2])))
+        if in_recommendation and stripped and not stripped.startswith("<!--"):
+            # same normalisation as _line_text of merge_related_issues.py
+            comment = COMMENT_RE.match(stripped.removeprefix("- ").strip("`* ").strip())
+            if comment:
+                comments.append((number, int(comment[1])))
         if not (in_rulings and stripped.startswith("|")):
             continue
         cells = _cells(stripped)
@@ -201,6 +214,14 @@ def problems_of(
                     f"the dependency has no completed {kind} ruling for that issue",
                 )
             )
+    for number, target in comments:
+        if kind_of.get(target) != "Overlap":
+            found.append(
+                (
+                    number,
+                    "the comment recommendation has no completed Overlap ruling for that issue",
+                )
+            )
     if completed and members is not None:
         missing = members - ruled_numbers
         if missing:

Codegraph context:
index_state: fresh
checked_at: 2026-12-21T01:09:20Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1051
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1051
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents of problems_of whose file is not in the diff (codegraph_callers found one caller, main, in the same file; Grep floor over tests/ and src/): tests/skills/test_issue_build_shortlist.py:32, tests/skills/test_issue_create_kinds.py:701 and tests/skills/test_issue_post_guards.py:28 load the script by file; src/superclaude/skills/sc-issue-protocol/SKILL.md:220 and refs/create.md:34 name it in prose. The signature of problems_of is unchanged; only a reply with a comment recommendation can produce the new reason.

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
