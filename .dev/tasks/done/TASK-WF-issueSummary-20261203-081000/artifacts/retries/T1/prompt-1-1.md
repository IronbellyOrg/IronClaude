3dfe6a9d8ca00ba8c34598330bc8e4ef6ce7d61e
Review one task for spec compliance.

Task brief: ## Task 1: Add the stage chain table and check function

Create `src/superclaude/cli/issue_pipeline/stage_steps.py` per design spec sections 3.1 and 3.2: `STAGE_CHAINS` mapping `(stage, level group)` to allowed command sequences (groups `single` for levels `none` and `worktree`, `chain` for `full` and `full-submit`; rows exactly as the table in section 3.1), `check_next_steps(text: str, stage: str, level: str) -> str | None` returning `None` or one closed reason, and the reason constants (`next-steps-stage-mismatch`, `next-steps-level-mismatch`, `next-steps-chain-mismatch`, `next-steps-fix-mismatch`, `next-steps-boundary-mismatch`, `next-steps-unreadable`, `next-steps-missing`). Check order is fixed by section 3.2: decode and size, headers, steps, fix flag, boundary. The `Level:` value `full --submit` maps to `full-submit`. Add the code comment `shortcut: flags other than --fix are not checked, upgrade if a wrong flag ever reaches an agent` and state the chosen size limit (design suggests 64 KiB) in the module. Reasons must match `_CODE = [a-z][a-z0-9-]{0,63}` in `src/superclaude/cli/issue_pipeline/handoff.py`.

Acceptance criteria:
T1.AC1: `stage_steps.py` exists in `src/superclaude/cli/issue_pipeline/` and exports `STAGE_CHAINS`, `check_next_steps` and the reason names.
T1.AC2: The function never raises on bad content and never returns text taken from the file.
T1.AC3: Each reason string passes the `_CODE` pattern of `handoff.py`.
Global constraints: ## Constraints
- Design spec: `.dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md` is the authority for wording and behavior; its section numbers are cited per task. `.dev/brainstorms/20261202-issue-772-stage-flow/merged-requirements.md` is secondary context (R-D1 Full sentence, R-T1 relaunch line).
- No change to `src/superclaude/cli/issue_watch/cycle.py`, `record.py`, `launch.py`, the `END_STATUS` and `STAGE_MOVES` tables, or `orca_worktree.py`.
- Edit installed primitives at their source under `src/superclaude/` (never `.claude/`), then run `make sync-dev`. Never stage anything under `.claude/`. Primitives must not name `src/superclaude/...` paths for another primitive to read.
- Full Submit through the coordinator stays refused until amendment A5, and the ship gate is not changed. The five other out-of-date sentences go to issue 774 and are not touched here.
- The two UNVERIFIED items of the source (what a real stage claim writes into `next-steps.md`; the Pipeline field option text on the Project board) stay marked UNVERIFIED; no text may call Full verified end to end.
- Use `uv run` for every Python command. Make no commit, push or pull request in this plan; the submit step belongs to the caller.
Start sha: 3dfe6a9d8ca00ba8c34598330bc8e4ef6ce7d61e
Diff against the start snapshot: ### src/superclaude/cli/issue_pipeline/stage_steps.py
diff --git a/src/superclaude/cli/issue_pipeline/stage_steps.py b/src/superclaude/cli/issue_pipeline/stage_steps.py
new file mode 100644
index 000000000..d43b7bcd1
--- /dev/null
+++ b/src/superclaude/cli/issue_pipeline/stage_steps.py
@@ -0,0 +1,147 @@
+"""The stage-claim check: does a ``next-steps.md`` match its stage and level?
+
+``check_next_steps`` is pure and never raises on bad content; it returns ``None``
+for a valid file or one closed reason. It never echoes file text. The chain table
+is the data of ``refs/chains.md`` of the issue skill ("Stage chains by level"),
+pinned by a test, so a reword of that table fails a test instead of drifting.
+"""
+
+from __future__ import annotations
+
+import re
+
+STAGES = ("research", "spec", "plan", "implement", "debug")
+LEVELS = ("none", "worktree", "full", "full-submit")
+
+# Closed reasons; every one fits the handoff reason pattern ``[a-z][a-z0-9-]{0,63}``.
+UNREADABLE = "next-steps-unreadable"
+MISSING = "next-steps-missing"
+STAGE_MISMATCH = "next-steps-stage-mismatch"
+LEVEL_MISMATCH = "next-steps-level-mismatch"
+CHAIN_MISMATCH = "next-steps-chain-mismatch"
+FIX_MISMATCH = "next-steps-fix-mismatch"
+BOUNDARY_MISMATCH = "next-steps-boundary-mismatch"
+REASONS = (
+    UNREADABLE,
+    MISSING,
+    STAGE_MISMATCH,
+    LEVEL_MISMATCH,
+    CHAIN_MISMATCH,
+    FIX_MISMATCH,
+    BOUNDARY_MISMATCH,
+)
+
+# shortcut: a design choice, not read from code; raise it if a real file is larger.
+MAX_BYTES = 64 * 1024
+
+_DESIGN = (("/sc:design",), ("/sc:brainstorm", "/sc:design"))
+# (stage, level group) -> allowed command sequences. ``single`` is levels none and
+# worktree (every stage runs only its own command); ``chain`` is levels full and
+# full-submit (research alone; spec, plan, implement; plan, implement; implement
+# alone; debug alone).
+STAGE_CHAINS: dict[tuple[str, str], tuple[tuple[str, ...], ...]] = {
+    ("research", "single"): (("/sc:research",),),
+    ("research", "chain"): (("/sc:research",),),
+    ("spec", "single"): _DESIGN,
+    ("spec", "chain"): tuple(d + ("/sc:workflow", "/sc:implement") for d in _DESIGN),
+    ("plan", "single"): (("/sc:workflow",),),
+    ("plan", "chain"): (("/sc:workflow", "/sc:implement"),),
+    ("implement", "single"): (("/sc:implement",),),
+    ("implement", "chain"): (("/sc:implement",),),
+    ("debug", "single"): (("/sc:troubleshoot",),),
+    ("debug", "chain"): (("/sc:troubleshoot",),),
+}
+
+_IMPLEMENT_COMMANDS = ("/sc:implement", "/task")
+_APPEND = "append"  # internal marker for the one allowed non-slash step
+# The criteria ``append`` step in the exact closed form of the launch prompt.
+_APPEND_FORM = re.compile(
+    r"uv run --no-project python "
+    r"(?:~/\.claude/skills|\.claude/skills)/sc-issue-protocol/scripts/issue_criteria\.py "
+    r"append --criteria \.dev/issues/[0-9]+/criteria\.md --to "
+    r"'?(?:\.dev/issues/[0-9]+/design-spec\.md"
+    r"|\.dev/brainstorms/(?!\.{1,2}/)[A-Za-z0-9._-]+/design-spec\.md)'?"
+)
+_STEP = re.compile(r"^([0-9]+)\. (.*)$", re.MULTILINE)
+_BACKTICKED = re.compile(r"`([^`]+)`")
+_STAGE_LINE = re.compile(r"^Stage:[ \t]*(.*?)[ \t]*$", re.MULTILINE)
+_LEVEL_LINE = re.compile(r"^Level:[ \t]*(.*?)[ \t]*$", re.MULTILINE)
+_BOUNDARY_LINE = re.compile(r"^Plan boundary:[ \t]*(.*?)[ \t]*$", re.MULTILINE)
+
+
+def normalize_level(value: str) -> str:
+    """Map the ``Level:`` line spelling ``full --submit`` to ``full-submit``."""
+    value = " ".join(value.split())
+    return "full-submit" if value == "full --submit" else value
+
+
+def level_group(level: str) -> str:
+    return "single" if level in ("none", "worktree") else "chain"
+
+
+def _steps(text: str) -> list[tuple[int, str, list[str]]] | None:
+    """(number, command, tokens) of every numbered step; ``None`` for a step that is no command."""
+    steps: list[tuple[int, str, list[str]]] = []
+    for match in _STEP.finditer(text):
+        ticked = _BACKTICKED.search(match.group(2))
+        if ticked is None:
+            return None
+        body = ticked.group(1).strip()
+        if _APPEND_FORM.fullmatch(body):
+            steps.append((int(match.group(1)), _APPEND, []))
+            continue
+        tokens = body.split()
+        if not tokens or not tokens[0].startswith("/"):
+            return None
+        steps.append((int(match.group(1)), tokens[0], tokens[1:]))
+    return steps
+
+
+def check_next_steps(text: str, stage: str, level: str) -> str | None:
+    """Return ``None`` when ``text`` is a valid ``next-steps.md`` for STAGE and LEVEL, else one reason."""
+    level = normalize_level(level)
+    stages = _STAGE_LINE.findall(text)
+    if len(stages) != 1 or stages[0] != stage or stage not in STAGES:
+        return STAGE_MISMATCH
+    levels = _LEVEL_LINE.findall(text)
+    if len(levels) != 1 or normalize_level(levels[0]) != level or level not in LEVELS:
+        return LEVEL_MISMATCH
+    group = level_group(level)
+    steps = _steps(text)
+    if steps is None:
+        return CHAIN_MISMATCH
+    commands = tuple(cmd for _, cmd, _ in steps if cmd != _APPEND)
+    if commands not in STAGE_CHAINS[(stage, group)]:
+        return CHAIN_MISMATCH
+    # shortcut: flags other than --fix are not checked, upgrade if a wrong flag ever reaches an agent
+    for _, cmd, args in steps:
+        if cmd == "/sc:troubleshoot" and ("--fix" in args) != (group == "chain"):
+            return FIX_MISMATCH
+    return None if _boundary(text, steps) else BOUNDARY_MISMATCH
+
+
+def _boundary(text: str, steps: list[tuple[int, str, list[str]]]) -> bool:
+    """Whether the single ``Plan boundary:`` line names the step before the first implement step."""
+    lines = _BOUNDARY_LINE.findall(text)
+    if len(lines) != 1 or not steps:
+        return False
+    first = next(
+        (i for i, (_, cmd, _) in enumerate(steps) if cmd in _IMPLEMENT_COMMANDS), None
+    )
+    if first == 0:
+        want = "before step 1"
+    else:
+        last = steps[(first if first is not None else len(steps)) - 1][0]
+        want = f"after step {last}"
+    return lines[0] == want
+
+
+def check_bytes(data: bytes, stage: str, level: str) -> str | None:
+    """``check_next_steps`` on raw bytes: not UTF-8 or too large is ``next-steps-unreadable``."""
+    if len(data) > MAX_BYTES:
+        return UNREADABLE
+    try:
+        text = data.decode("utf-8")
+    except UnicodeDecodeError:
+        return UNREADABLE
+    return check_next_steps(text, stage, level)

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
