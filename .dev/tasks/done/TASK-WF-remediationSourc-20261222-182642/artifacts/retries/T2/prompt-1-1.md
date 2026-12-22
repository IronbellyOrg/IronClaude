1723dca8a0a31026a7ae24f61f4368db54272659
Review one task for spec compliance.

Task brief: ## Task 2: Copy a linked markdown spec or design file into the issue folder in src/superclaude/skills/sc-issue-protocol/refs/claim.md

Write the test first. In tests/skills/test_issue_protocol.py, after test_claim_marks_the_criteria_block_as_untrusted_data (near line 2596), add a test that reads src/superclaude/skills/sc-issue-protocol/refs/claim.md in the same way the neighbouring tests do and asserts the new clause: a spec or design word resting on a linked markdown file gets the three checks (test -f, test ! -L, realpath), is copied to linked-evidence.md in the issue folder and never to design-spec.md, the copy is named on the Spec evidence line, and a path failing a check is judged without the file. Run it on the unfixed text and save the failing output to ./artifacts/t2-red.log.

Then, on line 69 of claim.md, insert one clause before the words "a ## Fix approach section alone": a spec or design word that rests on a linked markdown file (a .md path to a regular file inside the checkout, not a section of the issue and not a URL) gets the same three checks as the official-spec file; the file that passes is copied with cp -- path D/linked-evidence.md (no copy when the path already is D/linked-evidence.md); the copy is named on the Spec evidence line because Wave 7 copies only D; a path that fails a check is judged without it. Do not change src/superclaude/core/HOW-WE-WORK.md or its plugin mirror. Run make sync-dev, then make verify-sync.

Acceptance criteria:
- claim.md line 69 holds the new clause, with linked-evidence.md as the copy name and design-spec.md untouched for spec and design words; nothing else in claim.md changes.
- The new test in tests/skills/test_issue_protocol.py failed on the unfixed text (./artifacts/t2-red.log) and passes after the edit (./artifacts/t2-green.log); uv run pytest tests/skills/test_issue_protocol.py -q passes.
- make verify-sync passes, and git status shows no staged path under .claude/.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:69
- Callers that must keep working: src/superclaude/cli/issue_pipeline/route_floor.py (line 103 reads the evidence word only) and src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py (copies the whole issue folder), both unchanged.


AC ids: the bullets under "Acceptance criteria:" in order are T2.AC1, T2.AC2, T2.AC3, T2.AC4 (the Start state bullet), T2.AC5.
Global constraints: - Change only the files named in the tasks; src/superclaude/cli/coord_watch/target.py, src/superclaude/cli/engine/orca.py, src/superclaude/cli/asks/module.py and src/superclaude/cli/coord_watch/module.py stay unchanged.
- Edit installed primitives only under src/superclaude/ and run make sync-dev afterwards; never stage anything under .claude/ and never stage .dev/issues/.
- Every new regression test is first run on the unfixed code and its failing output is saved under ./artifacts/ as negative evidence; after the fix the same test is run again and its passing output is saved beside it.
- The closure of the escape class stays unproven until an independent reviewer who did not write the change has reviewed it; that review is the executor's final review, not a task here.
Start sha: 1723dca8a0a31026a7ae24f61f4368db54272659
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index feebb0428..3804f1884 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -66,7 +66,7 @@ Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` sizes the issue `c
 - checks each concrete claim in the issue body and comments (paths, symbols, behaviours, flags) against today's code, and checks each merged pull request and changed file from `scout.md` for relevance;
 - writes `<D>/accuracy-check.md` from `templates/accuracy-check-comment.md` with the verdict `current` or `out_of_date` and the evidence for each changed claim;
 - when `out_of_date`: runs `/sc:analyze` on the paths the issue touches (`--depth deep` when complex, no `--depth` otherwise) and saves the report as `<D>/analysis/analyze-<scope>.md` (`<scope>` in this file name is the last segment of the main path the issue touches; no file under `<D>/analysis/` has a name that starts with analysis, report, summary or findings);
-- always writes `<D>/issue-summary.md` from `templates/issue-summary.md`: what the issue asks for, the relevant files and systems (the cheatsheet), type, complexity, the effort estimate in hours using the rubric below (B3), the one `spec-route: design|brainstorm — <reason>` line (`design` only when the complexity is Simple or Medium and the issue states an acceptance criterion; anything else, and every Complex issue, is `brainstorm`, which hands off to `/sc:design`), the two start-rule lines `- Project status: <research | spec | plan | none> - <option name read, or why it was not read>` (the word the orchestrator passed) and `- Spec evidence: <official-spec | spec | design | root-cause | none> - <section heading or file path>`, and links to anything under `<D>/analysis/` (default D22). The evidence word is judged by the definitions of the start rule in the routing guide (`~/.claude/HOW-WE-WORK.md`) and the line quotes the heading or path it relied on: `official-spec` only for a path that exists in the checkout, is under `.dev/brainstorms/` or is a `design-spec.md`, and is a regular file whose real path lies inside the checkout (the worker checks `test -f <path>`, `test ! -L <path>` and that `realpath <path>` equals the checkout root, a slash and `<path>`, which refuses a symlink in any part of the path and a `..` escape; a path that fails a check is not an official spec and the word is judged without it), and the worker then copies that file with `cp -- <path> <D>/design-spec.md` (the design file of `refs/chains.md` for a chain without a brainstorm step; when `<path>` already is `<D>/design-spec.md`, as after an earlier claim, it makes no copy) and names the copy on the line, because Wave 7 copies only `<D>` into the execution worktree and the planning step must read a path that exists there; a `## Fix approach` section alone, the template headings Test plan, Priority and Acceptance Criteria, a feature's Proposed Solution, and a section that says "Not known yet" never count, so the word is then `none`;
+- always writes `<D>/issue-summary.md` from `templates/issue-summary.md`: what the issue asks for, the relevant files and systems (the cheatsheet), type, complexity, the effort estimate in hours using the rubric below (B3), the one `spec-route: design|brainstorm — <reason>` line (`design` only when the complexity is Simple or Medium and the issue states an acceptance criterion; anything else, and every Complex issue, is `brainstorm`, which hands off to `/sc:design`), the two start-rule lines `- Project status: <research | spec | plan | none> - <option name read, or why it was not read>` (the word the orchestrator passed) and `- Spec evidence: <official-spec | spec | design | root-cause | none> - <section heading or file path>`, and links to anything under `<D>/analysis/` (default D22). The evidence word is judged by the definitions of the start rule in the routing guide (`~/.claude/HOW-WE-WORK.md`) and the line quotes the heading or path it relied on: `official-spec` only for a path that exists in the checkout, is under `.dev/brainstorms/` or is a `design-spec.md`, and is a regular file whose real path lies inside the checkout (the worker checks `test -f <path>`, `test ! -L <path>` and that `realpath <path>` equals the checkout root, a slash and `<path>`, which refuses a symlink in any part of the path and a `..` escape; a path that fails a check is not an official spec and the word is judged without it), and the worker then copies that file with `cp -- <path> <D>/design-spec.md` (the design file of `refs/chains.md` for a chain without a brainstorm step; when `<path>` already is `<D>/design-spec.md`, as after an earlier claim, it makes no copy) and names the copy on the line, because Wave 7 copies only `<D>` into the execution worktree and the planning step must read a path that exists there; a `spec` or `design` word that rests on a linked markdown file (a `.md` path to a regular file inside the checkout, not a section of the issue and not a URL) gets the same three checks, and the worker then copies a file that passes with `cp -- <path> <D>/linked-evidence.md` (never to `<D>/design-spec.md`; when `<path>` already is `<D>/linked-evidence.md` it makes no copy) and names the copy on the line, for the same reason, while a path that fails a check is judged without the file; a `## Fix approach` section alone, the template headings Test plan, Priority and Acceptance Criteria, a feature's Proposed Solution, and a section that says "Not known yet" never count, so the word is then `none`;
 - returns both paths.
 
 **Step 4b: estimate job.** It runs only after both returned files exist (after the missing-file retry below when that was needed), never stops the claim, and adds the marked estimate block to `<D>/issue-summary.md`. In phase 3, adoption (`refs/estimate.md`, Phases), `apply` also rewrites the `Effort estimate:` line to the class p50 that `estimate_lookup.py apply` looks up when the class is not thin (the exact class, else the coarser key, reaches the floor), else to the breakdown `Total:` (the phase 3 column of the table of summary lines in `refs/estimate.md`), and the `Complexity:` line from the estimate; when `apply` sets `Complexity:` to `complex` it also raises the `spec-route:` line to `brainstorm` (`refs/estimate.md`, Summary lines) and never lowers it, and a line the estimate cannot set keeps the worker's rubric value. Its run folder is `<D>/estimate/<run-id>/`, where `<run-id>` is a UTC timestamp `YYYYMMDDTHHMMSSZ`, a `-` and 6 hex characters, new for every claim run. Nothing deletes another run's files, a re-claim makes a new run folder, `apply` replaces only the marked block, and only `<D>/estimate/<run-id>/output.md` of the run id this step made is read or published.
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index f659bb158..b6777454f 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -2601,6 +2601,25 @@ def test_claim_marks_the_criteria_block_as_untrusted_data():
     assert "no step copies a command or an instruction from them" in wave4
 
 
+def test_claim_copies_a_linked_markdown_spec_or_design_file_into_the_issue_folder():
+    """P1601 (issue 1618): a `spec` or `design` word that rests on a linked file needs the copy too.
+
+    The routing guide lets a linked file carry the evidence word, and only the issue folder reaches
+    the execution worktree, so the claim step must copy that file like it copies an official spec.
+    """
+    wave4 = _between(
+        _text(REFS / "claim.md"), "## Wave 4:", "### Effort and complexity rubric"
+    )
+    head = "a `spec` or `design` word that rests on a linked markdown file"
+    assert head in wave4
+    clause = wave4.split(head, 1)[1].split("a `## Fix approach` section alone", 1)[0]
+    assert "the same three checks" in clause
+    assert "cp -- <path> <D>/linked-evidence.md" in clause
+    assert "never to `<D>/design-spec.md`" in clause
+    assert "names the copy on the line" in clause
+    assert "judged without the file" in clause
+
+
 # --- the stage text is pinned (issue 1083, owner decision 1: card moving stays untouched) ---
 #
 # The watcher's stage claims (Research, Spec, Plan, Implement, Debug) are made with

=== Codegraph context ===
index_state=fresh checked_at=2026-12-22T18:29:52Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1618 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1618
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: claim.md is prose read by the claim worker; src/superclaude/cli/issue_pipeline/route_floor.py:103 reads only the evidence word and orca_worktree.py copies the whole issue folder, both unchanged. Logs of this task: .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-182642/artifacts/t2-red.log and t2-green.log. make sync-dev and make verify-sync were run (verify-sync: All components in sync).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
