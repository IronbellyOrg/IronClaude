e2b4b100be5e6fc3d21af8eb459e08fd0851a6e5
Review one task for spec compliance.

Task brief: 
## Task 4: Update the lookup script docstring for the raise and the two headline fallbacks

Depends on: Task 1

In the module docstring of LK, Phases paragraph (lines 247 to 262), after the sentence "A line the summary does not have is not added." add: "In phases 2 and 3, when this call sets the Complexity line to ``complex`` and the summary holds exactly one ``- spec-route:`` line whose first word is not ``brainstorm``, that line is raised to ``brainstorm`` and the worker's text is kept on it; a not-complex word never changes it, and no output key records the raise." (Docs edit 8 of MR; the output list at lines 266 to 274 does not change.) In the same docstring (lines 258 to 260) replace "else (no level reaches it) to the Total" with "else (no level reaches the floor, or the table header's ``adopted_arm`` is null) to the Total" (FR-013, matching `_headline` and `SK/refs/estimate.md:63`).

Add the test `test_docstring_names_both_headline_fallbacks` (T-26) to the static checks section of `tests/skills/test_issue_estimate_apply.py` (after line 1713): `el.__doc__` contains "``adopted_arm`` is null" (and the new raise sentence's first words "when this call sets the Complexity line to ``complex``").

Acceptance criteria:
- T4.AC1: `uv run pytest tests/skills/test_issue_estimate_apply.py -v -k docstring` passes and fails before the docstring edit.
- T4.AC2: The docstring still states the "second run gives the same bytes" rule near line 241, which the raise keeps true (Task 1, T-08).

Global constraints: 
- Requirements live in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (called MR below; it holds FR-001 to FR-018, tests T-01 to T-28 and the acceptance matrix). `./source.md` is the design that points to it. Line numbers below were read on base `048751421`; locate each place by its quoted text when a number has moved.
- Path shorthand used by every task: SK is `src/superclaude/skills/sc-issue-protocol`; LK is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; ET is `src/superclaude/cli/estimate/estimate_table.py`; EV is `.dev/estimation/evidence`.
- Owner answers of 2026-12-04 (in chat to the coordinator): the route raise is one-way, `brainstorm` is never lowered to `design` by code; item 5 is document only, the headline grammar stays; item 6 is not left as "no investigation planned": the decision record says the cause of the refused rebuild is to be investigated as separate, separately authorized work, and the rebuild keeps refusing; the coordinator, not the implementer, posts the owner's 3 December 2026 decision on issue 721.
- Non-goals: no change to who writes `Complexity:` or `Effort estimate:`; no change to the headline line grammar, to `RESULT_KEYS`, to the `headline` dict or to the shadow record `result.json`; no change to the route floor, the launch level rule, `src/superclaude/cli/issue_pipeline/brief.py`, `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`; no GitHub write by the implementer; no investigation of `survey-local.json` in this change; no change to the code or error text of the rebuild refusal.
- The reference table `SK/data/estimate-table.json` is tied to the text of `SK/refs/estimate.md` by a hash that ignores only the constants block. Every edit of `SK/refs/estimate.md` therefore needs the table regenerated afterwards (the last edit task before regeneration is Task 6).
- Edit sources under `src/`, `docs/`, `tests/` and `.dev/estimation/`; the sync-dev mirror folder is changed only by `make sync-dev` in Task 15. Run Python through `uv run`. Write each test first and see it fail for the stated reason before the code change that makes it pass.

Start sha: e2b4b100be5e6fc3d21af8eb459e08fd0851a6e5
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
index 9f1821f1e..423635cb3 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
@@ -256,10 +256,16 @@ only file written, and ``result.json`` when ``--out`` is given.
     ``Effort estimate`` to the
     class p50 of the level used (active hours at the primary idle threshold)
     when the table header's ``adopted_arm`` is not null and a level reaches the
-    floor, else (no level reaches it) to the Total, and then the basis starts
+    floor, else (no level reaches the floor, or the table header's
+    ``adopted_arm`` is null) to the Total, and then the basis starts
     with ``no adopted reference class: worker breakdown total``. This is the
     design's "class p50, else coarser key, else Total". A line the summary
     does not have is not added.
+    In phases 2 and 3, when this call sets the Complexity line to ``complex``
+    and the summary holds exactly one ``- spec-route:`` line whose first word
+    is not ``brainstorm``, that line is raised to ``brainstorm`` and the
+    worker's text is kept on it; a not-complex word never changes it, and no
+    output key records the raise.
 
     Failures (decision 8). A missing or bad table, a failed check, a summary
     that cannot be read (basis ``no table: summary unreadable``, nothing
diff --git a/tests/skills/test_issue_estimate_apply.py b/tests/skills/test_issue_estimate_apply.py
index e6ac191b7..c6226b1a1 100644
--- a/tests/skills/test_issue_estimate_apply.py
+++ b/tests/skills/test_issue_estimate_apply.py
@@ -1933,3 +1933,9 @@ def test_script_imports_only_the_standard_library_and_no_network_module():
     }
     for module in ("subprocess", "socket", "urllib", "http", "os"):
         assert module not in imported
+
+
+def test_docstring_names_both_headline_fallbacks():
+    doc = " ".join(el.__doc__.split())  # the docstring is wrapped: compare unwrapped
+    assert "``adopted_arm`` is null" in doc
+    assert "when this call sets the Complexity line to ``complex``" in doc


Codegraph context
index_state: fresh
checked_at: 2026-12-04T19:02:34Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1183
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1183
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: the task changes a module docstring (comment text) in estimate_lookup.py and adds one static test; no symbol definition, signature or behaviour changed, so there are no dependents outside the touched set. The only reader of the docstring is the new test (`el.__doc__`).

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
