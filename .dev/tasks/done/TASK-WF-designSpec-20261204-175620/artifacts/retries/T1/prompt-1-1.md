f72fa28ba5b02f8bb3825afa51fed9a0ed652980
Review one task for spec compliance.

Task brief: 
T1: Extract `_batch_objects` from `_git_object_hit`
Edit `scripts/worktree_cleanup.py`. Add `_batch_objects(data: bytes) -> Iterator[tuple[str, bytes, int, int]]` that frames the output of `git cat-file --batch` and `--batch-all-objects --batch` (`<oid> <type> <size>` line, body, newline) and yields `(oid, type, start, stop)` per record, with exactly the framing rules of the loop in `_git_object_hit` (2556-2582): a header of three space-separated parts whose third is all digits, and a newline byte after the body. It raises `ValueError` where that loop returns "not readable". Rebuild `_git_object_hit` on it so its return triple `(hit, readable, ids)` is unchanged, including the partial `ids` on an unreadable list (`ValueError` maps back to `(None, False, ids_so_far)`). Dependents: `scan_nested_repos` (2678) and `_object_hit` (2965, called by `_staged_binary_hit` 3015 and `_bundle_local_commits` 3130). Design section 4 and MR section 7 describe the contract.

Acceptance criteria:
T1.AC1: `_batch_objects` exists, is a generator, and raises `ValueError` for each input the old loop reported as unreadable (header not three parts, third part not digits, body not followed by a newline, body running past the data).
T1.AC2: `_git_object_hit` returns exactly the same triple as before for every input, including the partial id set on an unreadable list.
T1.AC3: Every existing test in `tests/worktree_cleanup/test_archive.py` passes unchanged, in particular the unreadable object list test (near line 1479) and the clean packed store test (near line 1288), and `uv run pytest tests/worktree_cleanup tests/commands` passes.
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
Start sha: f72fa28ba5b02f8bb3825afa51fed9a0ed652980
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 2fc928470..c6391b922 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -2553,32 +2553,46 @@ def _display(folder: str, worktree: str | None) -> str:
     return os.path.relpath(folder, os.path.realpath(worktree)).replace(os.sep, "/")
 
 
-def _git_object_hit(data: bytes) -> tuple[str | None, bool, set[str]]:
-    """Scan the output of ``git cat-file --batch-all-objects --batch``.
+def _batch_objects(data: bytes) -> Iterator[tuple[str, bytes, int, int]]:
+    """Frame the output of ``git cat-file --batch`` or ``--batch-all-objects --batch``.
 
-    Returns (the id of the first object with token-shaped bytes, whether the output could
-    be read as a list of objects, the ids of the objects read). The matched text is never
-    kept.
+    Yields (object id, object type, start, stop) per record, ``data[start:stop]`` being the
+    object's bytes. Raises ValueError where the output cannot be read as a list of objects
+    (a header that is not three parts with a numeric size, or an object not followed by a
+    newline).
     """
-    ids: set[str] = set()
     pos, size_all = 0, len(data)
     while pos < size_all:
         end = data.find(b"\n", pos)
         head = data[pos:end].split(b" ") if end >= 0 else []
         if len(head) != 3 or not head[2].isdigit():
-            return None, False, ids
+            raise ValueError("an object header could not be read")
         start = end + 1
         stop = start + int(head[2])
         if stop >= size_all or data[stop] != 10:  # an object is followed by a newline
-            return None, False, ids
-        oid = head[0].decode("ascii", "replace")
-        ids.add(oid)
-        if any(
-            rx.search(data, start, stop)
-            for rx in (*SECRET_CONTENT_RES, _URL_CREDENTIAL_BYTES_RE)
-        ):
-            return oid, True, ids
+            raise ValueError("an object is not followed by a newline")
+        yield head[0].decode("ascii", "replace"), head[1], start, stop
         pos = stop + 1
+
+
+def _git_object_hit(data: bytes) -> tuple[str | None, bool, set[str]]:
+    """Scan the output of ``git cat-file --batch-all-objects --batch``.
+
+    Returns (the id of the first object with token-shaped bytes, whether the output could
+    be read as a list of objects, the ids of the objects read). The matched text is never
+    kept.
+    """
+    ids: set[str] = set()
+    try:
+        for oid, _type, start, stop in _batch_objects(data):
+            ids.add(oid)
+            if any(
+                rx.search(data, start, stop)
+                for rx in (*SECRET_CONTENT_RES, _URL_CREDENTIAL_BYTES_RE)
+            ):
+                return oid, True, ids
+    except ValueError:
+        return None, False, ids
     return None, True, ids
 
 

=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t1-probe.log (full contents, line-numbered) ===
1	OK  _git_object_hit empty: new=(None, True, set()) old=(None, True, set())
2	OK  _git_object_hit good: new=(None, True, {'cccccccccccccccccccccccccccccccccccccccc', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'}) old=(None, True, {'cccccccccccccccccccccccccccccccccccccccc', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'})
3	OK  _git_object_hit token_in_second: new=('bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', True, {'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'}) old=('bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', True, {'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'})
4	OK  _git_object_hit header_two_parts: new=(None, False, set()) old=(None, False, set())
5	OK  _git_object_hit header_four_parts: new=(None, False, set()) old=(None, False, set())
6	OK  _git_object_hit size_not_digits: new=(None, False, set()) old=(None, False, set())
7	OK  _git_object_hit no_newline_after_body: new=(None, False, set()) old=(None, False, set())
8	OK  _git_object_hit body_past_data: new=(None, False, set()) old=(None, False, set())
9	OK  _git_object_hit no_header_newline: new=(None, False, set()) old=(None, False, set())
10	OK  _git_object_hit unreadable_after_good: new=(None, False, {'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}) old=(None, False, {'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'})
11	random differential cases: 5000
12	OK  ValueError for header_two_parts
13	OK  ValueError for header_four_parts
14	OK  ValueError for size_not_digits
15	OK  ValueError for no_newline_after_body
16	OK  ValueError for body_past_data
17	OK  ValueError for no_header_newline
18	OK  ValueError for unreadable_after_good
19	generator: True
20	good records: [('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', b'blob', 48, 53), ('bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', b'tree', 102, 102), ('cccccccccccccccccccccccccccccccccccccccc', b'commit', 153, 156)]
21	RESULT PASS 0
22	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t1-test.log (full contents, line-numbered) ===
1	============================= test session starts ==============================
2	platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
3	SuperClaude: 6.1.0
4	rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1168
5	configfile: pyproject.toml
6	plugins: anyio-4.16.0, superclaude-6.1.0
7	collected 1291 items
8	
9	tests/worktree_cleanup/test_archive.py ................................. [  2%]
10	........................................................................ [  8%]
11	..............................................                           [ 11%]
12	tests/worktree_cleanup/test_automation_definition.py .........           [ 12%]
13	tests/worktree_cleanup/test_facts.py ................................... [ 15%]
14	..............................................................           [ 19%]
15	tests/worktree_cleanup/test_git_facts.py .................               [ 21%]
16	tests/worktree_cleanup/test_pipeline.py ..................               [ 22%]
17	tests/worktree_cleanup/test_removal.py ................................. [ 25%]
18	....................                                                     [ 26%]
19	tests/worktree_cleanup/test_rules.py ................................... [ 29%]
20	........................................................................ [ 35%]
21	........................................................                 [ 39%]
22	tests/worktree_cleanup/test_runner.py .................................. [ 41%]
23	........................................................................ [ 47%]
24	..........................................                               [ 50%]
25	tests/worktree_cleanup/test_safety.py .................................. [ 53%]
26	........................................................                 [ 57%]
27	tests/worktree_cleanup/test_verbs.py ................................... [ 60%]
28	................................................                         [ 64%]
29	tests/commands/test_auggie_review_remediation_chain.py ............      [ 65%]
30	tests/commands/test_auggie_review_revagent.py ............               [ 66%]
31	tests/commands/test_closeout_command.py ..........                       [ 66%]
32	tests/commands/test_coordinator_command.py ...........                   [ 67%]
33	tests/commands/test_frontmatter_delimiters.py .                          [ 67%]
34	tests/commands/test_git_command.py ....................                  [ 69%]
35	tests/commands/test_graph_command.py ................................... [ 72%]
36	.................                                                        [ 73%]
37	tests/commands/test_help_command.py ......                               [ 73%]
38	tests/commands/test_help_text_fixes.py .................                 [ 75%]
39	tests/commands/test_impact_command.py .................................. [ 77%]
40	...............................................                          [ 81%]
41	tests/commands/test_issue_command.py ................................... [ 84%]
42	.............................                                            [ 86%]
43	tests/commands/test_pragmatic_plain_english.py .....                     [ 86%]
44	tests/commands/test_research_command.py ..                               [ 86%]
45	tests/commands/test_routing_plugin_parity.py ......                      [ 87%]
46	tests/commands/test_sweep_command.py ................................... [ 90%]
47	........................................................................ [ 95%]
48	..............                                                           [ 96%]
49	tests/commands/test_workflow_command.py .......................          [ 98%]
50	tests/commands/test_worktrees_command.py ...................             [100%]
51	
52	======================= 1291 passed in 63.68s (0:01:03) ========================
53	

Codegraph context
index_state=fresh checked_at=2026-12-04T18:09:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1168 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1168
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbol `_git_object_hit` (callers confirmed by Grep at the call sites): `scan_nested_repos` and `_object_hit`, both in scripts/worktree_cleanup.py (inside the touched file); no dependent outside the touched files. `_batch_objects` is new and has one caller, `_git_object_hit`.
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
