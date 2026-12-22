20c12686f00b6d5da20d20853b954ec91a6a32de
Review one task for spec compliance.

Task brief: 
## Task 3: Count the distinct replies that named each comment target and annotate a repeat

Covers: REQ-1051001

In `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py`, function `merge` (defined at line 112), keep each reply's recommendation lines as their own list instead of one flat list: replace `recs += part_recs` (line 127) so that `recs` becomes a list of per-reply lists. In the recommendation loop (lines 149 to 161) keep the existing rules that decide which phrase a line becomes (`_REC.match` of `_line_text(line)`; `post with the overlap stated`; `comment on #<M> instead` only when #<M> is in the combined `overlaps`; every other line dropped), but for each reply count a phrase at most once, and keep an insertion-ordered count of replies per phrase. Write the section at line 171 from that count: a `comment on #<M> instead` phrase named by N replies with N above 1 is written as `comment on #<M> instead (recommended by <N> replies)`; a count of 1 stays the bare phrase; `post with the overlap stated` stays one bare deduplicated line. Do not add a rejection for a target that another reply ruled, and keep the refusal at lines 124 and 125 (`merge: issue #<N> has two rulings`) and the checks at lines 129 to 137 unchanged. Update the module docstring (lines 22 to 27) so it says a recommendation keeps only the phrase, and that a comment phrase named by more than one reply also keeps that number of replies; the number is built from an integer, so a judge's free text still never reaches the merged file.

Acceptance criteria:
- T3.AC1: Two replies, reply 1 ruling #2 Overlap and reply 2 ruling #3 Related, that both recommend `comment on #2 instead` merge with no problem into a `## Recommendation` section whose only line is `comment on #2 instead (recommended by 2 replies)`; three such replies give `(recommended by 3 replies)`. This Related fixture asserts only the merge's own problem list, exactly one recommendation line and the annotated text, not `check.problems_of` (M1).
- T3.AC2: One reply that repeats `comment on #2 instead` twice gives the bare line `comment on #2 instead`.
- T3.AC3: Two Overlaps (#2 and #3) that each recommend their own comment give two bare lines, one per target, in the order first seen.
- T3.AC4: `post with the overlap stated` named by two replies gives one bare line, and the single-reply assertions at `tests/skills/test_issue_build_shortlist.py` lines 235 and 260 still hold.
- T3.AC5: Two identical complete replies still give `merge: issue #2 has two rulings` and empty text.
- T3.AC6: A recommendation naming #5 (ruled Blocks) or #99 (not ruled) is still dropped silently, as the cases at lines 284 to 299 of that test file require.
- T3.AC7: No `.md` text a judge wrote, such as the words after `because`, appears in the merged file. The annotated-line fixture is two replies that both recommend `comment on #2 instead`: reply 1 rules #2 Overlap and reply 2 rules #3 Duplicate or Blocks with both quotes, or `| #3 | None |` (never `| None | None |`). The merged text of the annotated-line fixture passes `check.problems_of(text) == []` on that named fixture only, because the helper `_row` defaults to kind Related and a merged Related row holds no quote (M1).
- T3.AC8: Lint passes for the file: `make lint`.

Global constraints: 
- Change only these files: `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py`, `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py`, `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `tests/skills/test_issue_build_shortlist.py` and `tests/skills/test_issue_post_guards.py`. Do not touch `src/superclaude/skills/sc-issue-protocol/templates/related-issues.md`, `src/superclaude/agents/issue-judge-t2.md`, `tests/skills/test_worker_contract.py` or any quote-retention behaviour (that is issue 1080).
- Owner ruling (issue 1051, 2026-12-20): two comment recommendations that name one existing issue count once, lead to one comment there, and the second agreement is recorded. The merge keeps its refusal of two identical complete replies and never rejects a comment target that another reply ruled; only the validator binds a comment line to its own reply.
- In `src/superclaude/skills/sc-issue-protocol/refs/create.md` edit only line 34 (Wave 1b paragraph) and line 109 (Contradiction prompt rule paragraph). Leave byte-identical every paragraph that contains the text `gh api` (lines 9, 20, 22, 115, 121 and 122): `tests/skills/test_worker_contract.py` pins such paragraphs by exact text.
- The annotation text is plain ASCII with no dash character: `(recommended by <N> replies)`, written only when N is above 1 on a `comment on #<M> instead` line. A single reply keeps the bare phrase, and `post with the overlap stated` stays bare and deduplicated, so the single-reply assertions of the existing tests keep passing.
- Never stage or commit anything under `.claude/`; run `make sync-dev` before `make verify-sync` and edit only the `src/` side.

Start sha: 20c12686f00b6d5da20d20853b954ec91a6a32de
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py b/src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py
index 1c30be5f2..bfa8d1864 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py
@@ -24,7 +24,9 @@ dropped: the Why cell becomes ``(closed)`` for a closed issue (the state comes f
 ``shortlist.json``) or ``-``, a recommendation keeps only the phrase ``post with the
 overlap stated`` or ``comment on #<M> instead`` (``<M>`` a ruled Overlap), and a
 dependency keeps only ``Blocked by #<M>`` or ``Blocks #<M>`` of a ruling of the same
-kind.
+kind. A comment phrase named by more than one reply also keeps that number of replies,
+as ``comment on #<M> instead (recommended by <N> replies)`` (issue 1051); the number is
+built from an integer, so a judge's free text still never reaches the merged file.
 
 shortcut: a kept quote of an existing issue (of the four kinds above) is that issue's
 own text (at most 200 characters), so an instruction placed inside it still reaches the
@@ -114,7 +116,7 @@ def merge(
 ) -> tuple[list[str], str]:
     """Problems, and the joined text (empty when there are problems)."""
     rows: dict[int, str] = {}
-    recs: list[str] = []
+    recs: list[list[str]] = []  # one list of recommendation lines per reply
     deps: list[str] = []
     problems: list[str] = []
     for text in parts:
@@ -124,7 +126,7 @@ def merge(
             if number in rows:
                 problems.append(f"merge: issue #{number} has two rulings")
             rows[number] = row
-        recs += part_recs
+        recs.append(part_recs)
         deps += part_deps
     flagged = set(shortlist)
     if set(rows) - flagged:
@@ -146,19 +148,27 @@ def merge(
         return problems, ""
     kind_of = {n: _cells(r)[1] for n, r in rebuilt.items()}
     overlaps = {n for n, kind in kind_of.items() if kind == "Overlap"}
-    phrases: list[str] = []
-    for line in recs:
-        found = _REC.match(_line_text(line))
-        if not found:
-            continue
-        if found[1] is None:
-            phrase = "post with the overlap stated"
-        elif int(found[1]) in overlaps:
-            phrase = f"comment on #{found[1]} instead"
-        else:
-            continue
-        if phrase not in phrases:
-            phrases.append(phrase)
+    counts: dict[str, int] = {}  # phrase -> replies that named it, first seen first
+    for reply in recs:
+        named: list[str] = []
+        for line in reply:
+            found = _REC.match(_line_text(line))
+            if not found:
+                continue
+            if found[1] is None:
+                phrase = "post with the overlap stated"
+            elif int(found[1]) in overlaps:
+                phrase = f"comment on #{found[1]} instead"
+            else:
+                continue
+            if phrase not in named:
+                named.append(phrase)
+        for phrase in named:
+            counts[phrase] = counts.get(phrase, 0) + 1
+    phrases = [
+        f"{p} (recommended by {n} replies)" if n > 1 and p.startswith("comment") else p
+        for p, n in counts.items()
+    ]
     pairs: list[str] = []
     for line in deps:
         found = _DEP.match(_line_text(line))

Codegraph context:
index_state: fresh
checked_at: 2026-12-21T01:09:20Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1051
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1051
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: `merge` of merge_related_issues.py keeps its signature and return type; codegraph_callers on `merge` (checked by Grep floor `\bmerge\(`) shows `main` in the same file, and the test files tests/skills/test_issue_build_shortlist.py, tests/skills/test_issue_create_kinds.py (line 701 onward) and tests/skills/test_issue_post_guards.py load the script by file. The merged file now can hold `comment on #<M> instead (recommended by <N> replies)`; its reader in the orchestrator is the prose of refs/create.md (Wave 4 recommendation rule, line 109), and the validator accepts that line (COMMENT_RE is anchored at the line start, Task 1). Evidence logs saved by the implementer: ./artifacts/t3-check.log (the acceptance cases run by hand) and ./artifacts/t3-test.log (91 passed).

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
