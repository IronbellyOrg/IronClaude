3c6c225a5f6b66234b4545e34f704b06e71be466
Review one task for spec compliance.

Task brief: 
T6: Extract `_index_blob_ids` and keep `_new_blob_ids` as a wrapper
Edit `scripts/worktree_cleanup.py`. Generalise `_new_blob_ids` (2973-2997) into `_index_blob_ids(patch: bytes, side: int) -> dict[str, str]` where side 0 is the old id and side 1 the new id of the first `index <old>..<new>` line of each file section, with the same header rule (a quoted name gives no entry). Keep `_new_blob_ids(staged)` as `return _index_blob_ids(staged, 1)` so `_staged_binary_hit` (caller at 3004) and every existing test are untouched. Behaviour-preserving.

Acceptance criteria:
T6.AC1: `_new_blob_ids` returns the same dictionary as before for every input, and `_staged_binary_hit` is not edited.
T6.AC2: `_index_blob_ids(patch, 0)` returns old ids, with the all-zero id kept as printed.
T6.AC3: `uv run pytest tests/worktree_cleanup tests/commands` passes with no test edited.
Global constraints: 
## Constraints

- Scope: `scripts/worktree_cleanup.py` (save step only), `tests/worktree_cleanup/`, one test in `tests/commands/test_worktrees_command.py`, and two sentences of `docs/user-guide/commands.md`. Nothing else changes.
- MR in the tasks below means `.dev/brainstorms/20261204-091840-worktree-archive-secret-leak-gaps/merged-requirements.md`, the normative requirements the source design points at. It holds the exact regexes, probe table, tree-parser contract, reason strings, test names and test-list edits. "Design" means `./source.md`. Line numbers in `scripts/worktree_cleanup.py` and in the test files were read at commit 94f406cbd and still hold at the time of writing; re-read each range before editing it.
- The two Low findings of review 1206 (Augment on MR) are part of this plan and take precedence over MR where they differ. Finding one: the documentation-host exemption of MR section 4 allows at most nine labels before `.test`, `.example`, `.invalid` or `.localhost`, so a valid name such as `a.b.c.d.e.f.g.h.i.j.test` is refused; Task 5 widens the bound. Finding two: MR's sentence S for item 12 omits that `archive --as` also stops when the process scan fails; Task 13 uses the corrected sentence. The same review's High finding (the cut-tail pattern anchored at the start of the tail) was checked and does not reproduce, because the pattern has no start anchor and is applied with `search`; no task changes it.
- No `--force`, no `git branch -D`, no new file deletion in production code. Test fixtures act only inside their own temporary repositories.
- Every refusal reason names a path, a patch, a folder, a tree-entry part or an index part, never matched text.
- Each task lands as its own commit in task order. An extraction task is behaviour-preserving: every existing test passes unchanged. Each fix task holds its tests, and each of its red tests is run against the parent commit and observed failing before the fix is kept; the evidence goes to `./artifacts/` as the task says.
- Gates that every task must leave green: `uv run pytest tests/worktree_cleanup tests/commands`, `uv run ruff check`, `uv run ruff format --check src/ tests/`.
- One new git read shape (`ls-files -z --cached`, nested folders only) and one changed tail (`--root` on `_LOCAL_PATHS_TAIL`); no other git command or shape is added.
- Items 8, 10 and 11 of issue 1168 are closed as accepted with the one-line reasons of MR section 10 and change no code or test: a quoted non-ASCII staged binary path still refuses and names the path (Task 7 extends the same refusal to unstaged changes), a save with only local commits writes no paths file and its reader treats a missing file as empty, and an untracked or tracked `.superclaude/.gitignore` stays counted as saved state. Those reasons, the follow-up candidates of MR section 21 and the red-run evidence go into the pull request description; no follow-up issue is filed by this work.
Start sha: 3c6c225a5f6b66234b4545e34f704b06e71be466
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 9a069016d..8143806c8 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -3088,18 +3088,19 @@ def _object_hit(runner: Runner, worktree: str, ids: Sequence[str]) -> str | None
     return None
 
 
-def _new_blob_ids(staged: bytes) -> dict[str, str]:
-    """path -> new-side blob id, from the ``index <old>..<new>`` line of each file section.
-
-    The staged patch is made with ``--full-index``, so the ids are complete (``diff --raw``
-    prints abbreviated ids even with that flag, and ``cat-file --batch`` is allowed full ids
-    only). With ``--no-renames`` a section header is ``diff --git a/<path> b/<path>``; a
-    header that does not have that shape (a quoted name) gives no entry, so the path is
-    refused later rather than read wrongly.
+def _index_blob_ids(patch: bytes, side: int) -> dict[str, str]:
+    """path -> blob id of one side, from the ``index <old>..<new>`` line of each file section.
+
+    ``side`` is 0 for the old id and 1 for the new id. The patch is made with
+    ``--full-index``, so the ids are complete (``diff --raw`` prints abbreviated ids even
+    with that flag, and ``cat-file --batch`` is allowed full ids only); an all-zero id means
+    the file is absent on that side. With ``--no-renames`` a section header is
+    ``diff --git a/<path> b/<path>``; a header that does not have that shape (a quoted name)
+    gives no entry, so the path is refused later rather than read wrongly.
     """
     out: dict[str, str] = {}
     path: str | None = None
-    for line in staged.split(b"\n"):
+    for line in patch.split(b"\n"):
         if line.startswith(b"diff --git "):
             rest = line[len(b"diff --git ") :]
             half = (len(rest) - 5) // 2
@@ -3111,10 +3112,15 @@ def _new_blob_ids(staged: bytes) -> dict[str, str]:
         elif path is not None and path not in out and line.startswith(b"index "):
             ids = line.split(b" ")[1].split(b"..")
             if len(ids) == 2:
-                out[path] = ids[1].decode("ascii", "replace")
+                out[path] = ids[side].decode("ascii", "replace")
     return out
 
 
+def _new_blob_ids(staged: bytes) -> dict[str, str]:
+    """path -> new-side blob id of the staged patch (see ``_index_blob_ids``)."""
+    return _index_blob_ids(staged, 1)
+
+
 def _staged_binary_hit(
     runner: Runner, worktree: str, staged: bytes, binary: Sequence[str]
 ) -> str | None:

=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t6-probe.log (full contents, line-numbered) ===
1	new ids : {'mod.dat': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'new.dat': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'gone.dat': '0000000000000000000000000000000000000000'}
2	old ids : {'mod.dat': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'new.dat': '0000000000000000000000000000000000000000', 'gone.dat': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}
3	OK  new ids as before
4	OK  new ids side 1
5	OK  old ids side 0
6	OK  all-zero old id kept as printed
7	OK  quoted name gives no entry
8	random differential cases: 8000
9	RESULT PASS 0
10	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t6-test.log (full contents, line-numbered) ===
1	============================= test session starts ==============================
2	platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
3	SuperClaude: 6.1.0
4	rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1168
5	configfile: pyproject.toml
6	plugins: anyio-4.16.0, superclaude-6.1.0
7	collected 1369 items
8	
9	tests/worktree_cleanup/test_archive.py ................................. [  2%]
10	........................................................................ [  7%]
11	........................................................................ [ 12%]
12	....................................................                     [ 16%]
13	tests/worktree_cleanup/test_automation_definition.py .........           [ 17%]
14	tests/worktree_cleanup/test_facts.py ................................... [ 19%]
15	..............................................................           [ 24%]
16	tests/worktree_cleanup/test_git_facts.py .................               [ 25%]
17	tests/worktree_cleanup/test_pipeline.py ..................               [ 27%]
18	tests/worktree_cleanup/test_removal.py ................................. [ 29%]
19	....................                                                     [ 30%]
20	tests/worktree_cleanup/test_rules.py ................................... [ 33%]
21	........................................................................ [ 38%]
22	........................................................                 [ 42%]
23	tests/worktree_cleanup/test_runner.py .................................. [ 45%]
24	........................................................................ [ 50%]
25	..........................................                               [ 53%]
26	tests/worktree_cleanup/test_safety.py .................................. [ 56%]
27	........................................................                 [ 60%]
28	tests/worktree_cleanup/test_verbs.py ................................... [ 62%]
29	................................................                         [ 66%]
30	tests/commands/test_auggie_review_remediation_chain.py ............      [ 67%]
31	tests/commands/test_auggie_review_revagent.py ............               [ 68%]
32	tests/commands/test_closeout_command.py ..........                       [ 68%]
33	tests/commands/test_coordinator_command.py ...........                   [ 69%]
34	tests/commands/test_frontmatter_delimiters.py .                          [ 69%]
35	tests/commands/test_git_command.py ....................                  [ 71%]
36	tests/commands/test_graph_command.py ................................... [ 73%]
37	.................                                                        [ 74%]
38	tests/commands/test_help_command.py ......                               [ 75%]
39	tests/commands/test_help_text_fixes.py .................                 [ 76%]
40	tests/commands/test_impact_command.py .................................. [ 79%]
41	...............................................                          [ 82%]
42	tests/commands/test_issue_command.py ................................... [ 85%]
43	.............................                                            [ 87%]
44	tests/commands/test_pragmatic_plain_english.py .....                     [ 87%]
45	tests/commands/test_research_command.py ..                               [ 87%]
46	tests/commands/test_routing_plugin_parity.py ......                      [ 88%]
47	tests/commands/test_sweep_command.py ................................... [ 90%]
48	........................................................................ [ 95%]
49	..............                                                           [ 96%]
50	tests/commands/test_workflow_command.py .......................          [ 98%]
51	tests/commands/test_worktrees_command.py ...................             [100%]
52	
53	======================= 1369 passed in 68.83s (0:01:08) ========================
54	

Codegraph context
index_state=fresh checked_at=2026-12-04T18:09:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1168 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1168
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbol `_new_blob_ids` (caller confirmed by Grep): `_staged_binary_hit` in scripts/worktree_cleanup.py (inside the touched file, not edited by this task). `_index_blob_ids` is new; its only caller is `_new_blob_ids`.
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
