bacd3e56858cdb390e1491eb99dcbac4f3e52bc8
Review one task for spec compliance.

Task brief: 
## Task 3: Trim the codegraph paragraph and pin the warning

In `src/superclaude/core/CLAUDE.md` replace the single paragraph between `<!-- SUPERCLAUDE_CODEGRAPH_BEGIN -->` and `<!-- SUPERCLAUDE_CODEGRAPH_END -->` (line 29, 1,264 bytes) with a paragraph of about 560 to 700 bytes that keeps: the six codegraph tool names (or `codegraph_*` with `codegraph_status` named as the indexed-or-not check), the fallback to Read/Grep with `codegraph init --yes` in the directory printed by `git rev-parse --show-toplevel` when a tool says no project is loaded or the index belongs to another working tree, the exact warning that `codegraph status`, `codegraph index` or `codegraph sync` must never run while an init or index may be running, given with the literal `pgrep -f 'codegraph\.js (init|index)'` check and the reason (they can empty the index), the note that the tools are read-only, and the pointer to `~/.claude/CODEGRAPH.md` (which already holds the `~/.codegraph/.superclaude-bin` binary-path rule and the rest). The two marker lines and the `| codegraph` row of the table above stay as they are. In `tests/core/test_codegraph_guide.py` add a test that the marked block still contains the literal `pgrep -f 'codegraph\.js (init|index)'`, the words `codegraph status`, `codegraph index` and `codegraph sync`, and `~/.claude/CODEGRAPH.md`, and that the block is at most 760 bytes.

Acceptance criteria:
- T3.AC1: The marked block is between 560 and 760 bytes (record the new byte count), `src/superclaude/core/CLAUDE.md` is about 500 to 700 bytes shorter than its 14,320 bytes, and the two markers still appear exactly once each.
- T3.AC2: The new test passes, and it fails on an in-memory copy of the block with the `pgrep` text removed (one negative check on a string).
- T3.AC3: The existing tests in `tests/core/test_codegraph_guide.py`, `tests/core/test_claude_md_routing_block.py`, `tests/core/test_how_we_work_routing_table.py` and `tests/core/test_orca_session_launch_guidance.py` pass unchanged.
Global constraints: 
- Edit only `src/superclaude/hooks/scripts/freshness-subagent-start.sh`, `tests/hooks/test_freshness_subagent_start_policy.py`, `src/superclaude/core/CLAUDE.md`, `tests/core/test_codegraph_guide.py` and `docs/user-guide/freshness-hooks.md`. Do not touch `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh` (an older counter-only variant), `hooks.json` (the 1-second timeout stays; raising it is an open owner decision), the routing level table or any `.claude/` path.
- The hook stays fail-open and synchronous: it always exits 0, never blocks on a lock for more than the existing 0.2 seconds, and keeps counting every start in `~/.claude/state/bg-agents/<session>.txt` whatever it prints.
- Run Python only through `uv run`; no live model run. Do not stage anything under `.claude/` (edit `src/`, then `make sync-dev`).
- Work on branch `ironbelly/issue-769-hk3`, based on origin/integration.
Start sha: bacd3e56858cdb390e1491eb99dcbac4f3e52bc8
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T10:18:54Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff: none (Q2b: the task edits one markdown paragraph and adds module-level helpers and two tests to one test file; the existing tests that read src/superclaude/core/CLAUDE.md were run and pass).

diff --git a/src/superclaude/core/CLAUDE.md b/src/superclaude/core/CLAUDE.md
index bb8d71ce9..4d01613f3 100644
--- a/src/superclaude/core/CLAUDE.md
+++ b/src/superclaude/core/CLAUDE.md
@@ -26,7 +26,7 @@ uv run python script.py          # execute scripts
 The Flag column is advisory: these are hints Claude may honour, not options every command accepts. A command's own flags are in its file under `~/.claude/commands/sc/`; check there before passing one.
 
 <!-- SUPERCLAUDE_CODEGRAPH_BEGIN -->
-**codegraph.** For code-structure questions use the codegraph MCP tools: `codegraph_search` (find a symbol by name), `codegraph_node` (one symbol, or a file's outline), `codegraph_callers` and `codegraph_callees`, `codegraph_impact` (what a change reaches) and `codegraph_files`; `codegraph_status` says whether this checkout is indexed. If a codegraph tool says "No CodeGraph project is loaded for this session" or that the index belongs to a different working tree, use Read/Grep for now and run `codegraph init --yes` in the directory printed by `git rev-parse --show-toplevel` (safe to repeat; a session-start hook usually does this already). Run codegraph as the path in `~/.codegraph/.superclaude-bin` when that file exists, else as `codegraph`. Never run `codegraph status`, `codegraph index` or `codegraph sync` while an init or index may be running (`pgrep -f 'codegraph\.js (init|index)'` prints a line): they can empty the index. An interrupted index is repaired by the codegraph MCP server on its next connection. In a checkout indexed for the first time, answers in the first minute can be missing or incomplete; ask again after the init finishes. codegraph tools are read-only; edit with Edit/Write. Skills and agents follow `~/.claude/CODEGRAPH.md`.
+**codegraph.** For code-structure questions use the codegraph MCP tools (`codegraph_search`, `codegraph_node`, `codegraph_callers`, `codegraph_callees`, `codegraph_impact`, `codegraph_files`); `codegraph_status` says whether this checkout is indexed. If a tool says no project is loaded or the index belongs to another working tree, use Read/Grep and run `codegraph init --yes` in the directory printed by `git rev-parse --show-toplevel`. Never run `codegraph status`, `codegraph index` or `codegraph sync` while an init or index may be running (`pgrep -f 'codegraph\.js (init|index)'` prints a line): they can empty the index. The tools are read-only. Rules and binary path: `~/.claude/CODEGRAPH.md`.
 <!-- SUPERCLAUDE_CODEGRAPH_END -->
 
 ## Core Rules
diff --git a/tests/core/test_codegraph_guide.py b/tests/core/test_codegraph_guide.py
index b54470daa..864790760 100644
--- a/tests/core/test_codegraph_guide.py
+++ b/tests/core/test_codegraph_guide.py
@@ -158,6 +158,45 @@ def test_core_claude_marked_block_names_guide_once():
     assert "~/.claude/CODEGRAPH.md" in block
 
 
+_PGREP_WARNING = "pgrep -f 'codegraph\\.js (init|index)'"
+_BLOCK_MAX_BYTES = 760  # issue 769: the paragraph stays short; the guide holds the rest
+
+
+def _marked_block(text: str) -> str:
+    lines = text.splitlines()
+    return "\n".join(lines[lines.index(_BEGIN) + 1 : lines.index(_END)])
+
+
+def _block_problems(block: str) -> list[str]:
+    needed = [
+        _PGREP_WARNING,
+        "`codegraph status`",
+        "`codegraph index`",
+        "`codegraph sync`",
+        "~/.claude/CODEGRAPH.md",
+    ]
+    problems = [f"missing {item!r}" for item in needed if item not in block]
+    if len(block.encode("utf-8")) > _BLOCK_MAX_BYTES:
+        problems.append(f"block is over {_BLOCK_MAX_BYTES} bytes")
+    return problems
+
+
+def test_core_claude_codegraph_block_keeps_the_pgrep_warning_and_stays_short():
+    block = _marked_block(_CORE_CLAUDE.read_text(encoding="utf-8"))
+    assert _block_problems(block) == [], (
+        "the codegraph paragraph of src/superclaude/core/CLAUDE.md lost its pgrep "
+        "warning, a command name or the guide pointer, or grew; issue 769 trimmed it"
+    )
+
+
+def test_codegraph_block_check_fails_without_the_pgrep_text():
+    block = _marked_block(_CORE_CLAUDE.read_text(encoding="utf-8"))
+    assert _block_problems(block) == []
+    assert _block_problems(block.replace(_PGREP_WARNING, "")) == [
+        f"missing {_PGREP_WARNING!r}"
+    ]
+
+
 def test_refresh_tool_row_puts_codegraph_above_grep():
     text = _CORE_CLAUDE.read_text(encoding="utf-8")
     section = text.split("### Refresh-tool selection", 1)[1].split("\n### ", 1)[0]

Task-owned evidence file (full contents on disk): .dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t3-checks.log: marked block 702 bytes (the old paragraph line was 1264), core CLAUDE.md 13757 bytes (was 14320), and 149 passed for tests/core/test_codegraph_guide.py plus test_claude_md_routing_block.py, test_how_we_work_routing_table.py and test_orca_session_launch_guidance.py.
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
