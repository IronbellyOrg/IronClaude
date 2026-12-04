cb57d02d48b8d6ac5fd3492426f4cc241228466e
Review one task for spec compliance.

Task brief: 
T4: Extract `_hunk_lines` and rebuild `_added_text` on it
Edit `scripts/worktree_cleanup.py`. Add `_hunk_lines(patch: bytes) -> Iterator[tuple[bytes, bytes]]`, the one walker of a unified patch. It splits on newline; a line starting `diff --git ` leaves the hunk; a line starting `@@` enters a hunk and yields `(b"@", tail)` where `tail` is the text after the second `@@` (leading space kept) or `b""`; inside a hunk a line whose first byte is `+`, space or `-` yields `(that byte, line[1:])`; every other line (file headers, `index`, mode lines, `GIT binary patch` base85 lines, the `\` no-newline marker) is skipped. It never raises, is linear, and never changes or returns the patch bytes. Rewrite `_added_text` (2934-2949) as `b"\n".join(p for k, p in _hunk_lines(patch) if k == b"+")`. Its only caller is `_scan_tracked` (3029). Design section 4 and MR section 4 give the contract.

Acceptance criteria:
T4.AC1: `_added_text` returns byte-identical output for every input; its direct test (near `tests/worktree_cleanup/test_archive.py` 1852-1865, including the `++` line case) and every added-line URL and token test pass unchanged.
T4.AC2: `_hunk_lines` yields kind `b"@"` entries carrying the header tail, and never yields lines of a base85 binary block or file headers.
T4.AC3: `uv run pytest tests/worktree_cleanup tests/commands` passes with no test edited.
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
Start sha: cb57d02d48b8d6ac5fd3492426f4cc241228466e
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index b9badaf8d..0cca36482 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -3011,6 +3011,27 @@ def _binary_paths(numstat: bytes) -> list[str]:
     return out
 
 
+def _hunk_lines(patch: bytes) -> Iterator[tuple[bytes, bytes]]:
+    """Walk a unified patch, yielding (kind, text) for every hunk line and header tail.
+
+    kind is ``b"@"`` for a hunk header (text: what follows its second ``@@``, leading space
+    kept, or ``b""``), and ``b"+"``, ``b" "`` or ``b"-"`` for an added, context or removed
+    line inside a hunk (text: the line without that byte). File headers, ``index`` and mode
+    lines, binary-patch blocks and the no-newline marker are skipped. Never raises; the patch
+    itself is only read, so the bytes that are saved are never changed.
+    """
+    in_hunk = False
+    for line in patch.split(b"\n"):
+        if line.startswith(b"diff --git "):
+            in_hunk = False
+        elif line.startswith(b"@@"):
+            in_hunk = True
+            parts = line.split(b"@@", 2)
+            yield b"@", parts[2] if len(parts) == 3 else b""
+        elif in_hunk and line[:1] in (b"+", b" ", b"-"):
+            yield line[:1], line[1:]
+
+
 def _added_text(patch: bytes) -> bytes:
     """The text of every added line of a patch, joined by newlines.
 
@@ -3018,15 +3039,7 @@ def _added_text(patch: bytes) -> bytes:
     whose own text starts with ``++`` counts; the ``+++ `` and ``--- `` file header lines
     come before the first ``@@`` of a file section and are skipped.
     """
-    added, in_hunk = [], False
-    for line in patch.split(b"\n"):
-        if line.startswith(b"diff --git "):
-            in_hunk = False
-        elif line.startswith(b"@@"):
-            in_hunk = True
-        elif in_hunk and line.startswith(b"+"):
-            added.append(line[1:])
-    return b"\n".join(added)
+    return b"\n".join(text for kind, text in _hunk_lines(patch) if kind == b"+")
 
 
 def _object_hit(runner: Runner, worktree: str, ids: Sequence[str]) -> str | None:

=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t4-probe.log (full contents, line-numbered) ===
1	hunk lines: [(b'@', b' def func(x):'), (b' ', b'ctx one'), (b'-', b'old line'), (b'+', b'new line'), (b'+', b'+plus plus'), (b' ', b'ctx two'), (b'@', b''), (b'-', b'a'), (b'+', b'b')]
2	OK  yield contract (header tail kept with leading space, '@' empty tail, no file headers, no base85, no marker)
3	generator: True
4	OK  patch bytes unchanged
5	random differential cases: 8000 (and _hunk_lines never raised)
6	RESULT PASS 0
7	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t4-test.log (full contents, line-numbered) ===
1	============================= test session starts ==============================
2	platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
3	SuperClaude: 6.1.0
4	rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1168
5	configfile: pyproject.toml
6	plugins: anyio-4.16.0, superclaude-6.1.0
7	collected 1329 items
8	
9	tests/worktree_cleanup/test_archive.py ................................. [  2%]
10	........................................................................ [  7%]
11	........................................................................ [ 13%]
12	............                                                             [ 14%]
13	tests/worktree_cleanup/test_automation_definition.py .........           [ 14%]
14	tests/worktree_cleanup/test_facts.py ................................... [ 17%]
15	..............................................................           [ 22%]
16	tests/worktree_cleanup/test_git_facts.py .................               [ 23%]
17	tests/worktree_cleanup/test_pipeline.py ..................               [ 24%]
18	tests/worktree_cleanup/test_removal.py ................................. [ 27%]
19	....................                                                     [ 28%]
20	tests/worktree_cleanup/test_rules.py ................................... [ 31%]
21	........................................................................ [ 36%]
22	........................................................                 [ 41%]
23	tests/worktree_cleanup/test_runner.py .................................. [ 43%]
24	........................................................................ [ 49%]
25	..........................................                               [ 52%]
26	tests/worktree_cleanup/test_safety.py .................................. [ 54%]
27	........................................................                 [ 58%]
28	tests/worktree_cleanup/test_verbs.py ................................... [ 61%]
29	................................................                         [ 65%]
30	tests/commands/test_auggie_review_remediation_chain.py ............      [ 66%]
31	tests/commands/test_auggie_review_revagent.py ............               [ 67%]
32	tests/commands/test_closeout_command.py ..........                       [ 67%]
33	tests/commands/test_coordinator_command.py ...........                   [ 68%]
34	tests/commands/test_frontmatter_delimiters.py .                          [ 68%]
35	tests/commands/test_git_command.py ....................                  [ 70%]
36	tests/commands/test_graph_command.py ................................... [ 72%]
37	.................                                                        [ 74%]
38	tests/commands/test_help_command.py ......                               [ 74%]
39	tests/commands/test_help_text_fixes.py .................                 [ 75%]
40	tests/commands/test_impact_command.py .................................. [ 78%]
41	...............................................                          [ 81%]
42	tests/commands/test_issue_command.py ................................... [ 84%]
43	.............................                                            [ 86%]
44	tests/commands/test_pragmatic_plain_english.py .....                     [ 87%]
45	tests/commands/test_research_command.py ..                               [ 87%]
46	tests/commands/test_routing_plugin_parity.py ......                      [ 87%]
47	tests/commands/test_sweep_command.py ................................... [ 90%]
48	........................................................................ [ 95%]
49	..............                                                           [ 96%]
50	tests/commands/test_workflow_command.py .......................          [ 98%]
51	tests/commands/test_worktrees_command.py ...................             [100%]
52	
53	======================= 1329 passed in 69.11s (0:01:09) ========================
54	

Codegraph context
index_state=fresh checked_at=2026-12-04T18:09:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1168 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1168
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbol `_added_text` (confirmed by Grep at the call site and in tests): `_scan_tracked` in scripts/worktree_cleanup.py (inside the touched file) and the direct test in tests/worktree_cleanup/test_archive.py (not edited by this task). `_hunk_lines` is new; its only caller is `_added_text`.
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
