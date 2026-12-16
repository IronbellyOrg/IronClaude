99617b07f171d1e9d4c6486bf0b9a0d64d3ab8d8
Review one task for spec compliance.

Task brief: ## Task 13: Add the temporary `/sc:handoff` command (v0) with its own tests

Create `src/superclaude/commands/handoff.md`, the one source of truth for the command; it is a command only (no `## Activation` section and no skill), so the command-to-skill check of `make lint-architecture` does not apply to it. The file opens with a `---` frontmatter line (`tests/commands/test_frontmatter_delimiters.py` requires it) and carries the keys `name: handoff`, `description`, `category` and `complexity`, as `src/superclaude/commands/explain.md` shows. Its body has a short purpose, the usage line `/sc:handoff <session-log-path> [--output <file>]`, a `## Prompt` section and a short boundaries note. The input is one session log (a Claude transcript `.jsonl` or any text log); the output is one handoff document written to `--output` or, when absent, to `.dev/handoffs/<log file name>.md` under the current directory, and the command prints the path it wrote. The default path and the `--output` flag are choices of this plan (the owner named neither). The `## Prompt` section is the only text under that heading and has one to three non-blank lines; its meaning (wording fixed here): read the log; extract, concisely and in order of importance, everything the next agent needs to resume the work (the goal and current status, the decisions made and why, the files and branches touched, the commands and tests run with their results, the open problems and the exact next steps); never copy a token, password, key or credential into the document; state only what the log shows. Not in v0: no skill, no `## Unattended mode` section, no scoring of the log, no merge of several logs (the coordinator picks one log before it calls the command); these belong to the v2 issue. The file names no `src/superclaude/` path. Run `make sync-dev` to copy it to `.claude/commands/handoff.md` and confirm with `make verify-sync`; the `.claude/` copy is never staged and no plugin mirror is made (22 of 41 commands are mirrored and parity is pinned for five named commands only).

Covers: REQ-1399002

Acceptance criteria:
- `tests/commands/test_handoff_command.py` passes with `uv run pytest tests/commands/test_handoff_command.py -v` and checks: the file starts with `---`; `name` equals the file name; the `## Prompt` section has at most three non-blank lines; the file names the session log and states the credential rule; it contains no `src/superclaude/` path; and `list_available_commands()` of `src/superclaude/cli/install_commands.py` (:163) lists `handoff`.
- `uv run pytest tests/commands/ tests/unit/test_cli_install.py -v` passes (the frontmatter test and the install listing see the new file).
- `make sync-dev` then `make verify-sync` pass, and `make lint-architecture` still passes.
- No `src/superclaude/` path appears in the command text and the `.claude/` copy is not added to any staging command.

AC ids (source order): T13.AC1, T13.AC2, T13.AC3, T13.AC4
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: 99617b07f171d1e9d4c6486bf0b9a0d64d3ab8d8
Diff against the start snapshot: diff --git a/src/superclaude/commands/handoff.md b/src/superclaude/commands/handoff.md
new file mode 100644
index 000000000..410ff30bb
--- /dev/null
+++ b/src/superclaude/commands/handoff.md
@@ -0,0 +1,39 @@
+---
+name: handoff
+description: "Temporary v0: turn one session log into a handoff document for the agent that resumes the work"
+category: workflow
+complexity: basic
+---
+
+# /sc:handoff - Session log to handoff document (temporary v0)
+
+## Purpose
+
+The coordinator restarts an agent in a worktree and gives the new agent a handoff document made from the prior agent's session log. This command is the small first version of that step. The full command (several logs, scoring, an unattended mode) is a separate issue and is not part of this file.
+
+## Usage
+
+```
+/sc:handoff <session-log-path> [--output <file>]
+```
+
+- `<session-log-path>` is one session log: a Claude transcript (`.jsonl`) or any text log. Read the whole log, not a summary of it.
+- `--output <file>` is where the handoff document is written. Without it the document goes to `.dev/handoffs/<log file name>.md` under the current directory. The command prints the path it wrote, as an absolute path.
+
+## Prompt
+
+Read the session log at the given path and write one handoff document for the agent that will resume this work. Put in it, concisely and in order of importance: the goal and current status, the decisions made and why, the files and branches touched, the commands and tests run with their results, the open problems, and the exact next steps.
+State only what the log shows. Never copy a token, password, key or credential into the document: name where one is used, never its value.
+
+## Boundaries
+
+**Will:**
+
+- Read one session log and write one handoff document, then print the path of the document.
+- Create the output folder when it does not exist.
+
+**Will Not:**
+
+- Change the log, the code, git or any file other than the handoff document.
+- Merge several logs, score a log or pick the most relevant one: the caller picks one log before it calls the command.
+- Write a document when the log cannot be read or holds nothing about the work: it says so and writes nothing.

diff --git a/tests/commands/test_handoff_command.py b/tests/commands/test_handoff_command.py
new file mode 100644
index 000000000..c8e20c53b
--- /dev/null
+++ b/tests/commands/test_handoff_command.py
@@ -0,0 +1,71 @@
+"""Task 13 of issue 1399: the temporary ``/sc:handoff`` command (v0)."""
+
+from __future__ import annotations
+
+import re
+from pathlib import Path
+
+from superclaude.cli.install_commands import list_available_commands
+
+ROOT = Path(__file__).resolve().parents[2]
+COMMAND = ROOT / "src/superclaude/commands/handoff.md"
+
+
+def text() -> str:
+    return COMMAND.read_text(encoding="utf-8")
+
+
+def section(name: str) -> str:
+    body = text()
+    start = body.index(f"\n## {name}\n") + len(f"\n## {name}\n")
+    nxt = re.search(r"\n## ", body[start:])
+    return body[start : start + nxt.start()] if nxt else body[start:]
+
+
+def test_the_file_opens_with_frontmatter_and_the_name_is_the_file_name():
+    body = text()
+    assert body.startswith("---\n")
+    head = body.split("\n---\n", 1)[0]
+    keys = dict(line.split(":", 1) for line in head.splitlines()[1:] if ":" in line)
+    assert keys["name"].strip() == "handoff" == COMMAND.stem
+    for key in ("description", "category", "complexity"):
+        assert keys[key].strip()
+
+
+def test_the_prompt_section_has_at_most_three_non_blank_lines():
+    lines = [ln for ln in section("Prompt").splitlines() if ln.strip()]
+    assert 1 <= len(lines) <= 3
+
+
+def test_the_command_names_the_session_log_the_output_and_the_credential_rule():
+    body = text()
+    assert "/sc:handoff <session-log-path> [--output <file>]" in body
+    assert "session log" in body
+    assert ".dev/handoffs/<log file name>.md" in body
+    prompt = section("Prompt")
+    assert "Never copy a token, password, key or credential" in prompt
+    assert "State only what the log shows" in prompt
+    for needed in (
+        "goal and current status",
+        "decisions made",
+        "files and branches",
+        "commands and tests",
+        "open problems",
+        "next steps",
+    ):
+        assert needed in prompt
+
+
+def test_the_command_is_a_command_only_with_no_skill_and_no_unattended_mode():
+    body = text()
+    assert "## Activation" not in body
+    assert "Skill sc:" not in body
+    assert "## Unattended mode" not in body
+
+
+def test_no_source_tree_path_is_named():
+    assert "src/superclaude/" not in text()
+
+
+def test_the_install_listing_sees_the_command():
+    assert "handoff" in list_available_commands()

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
