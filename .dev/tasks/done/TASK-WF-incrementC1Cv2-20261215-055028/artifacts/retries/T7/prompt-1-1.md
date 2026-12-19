c20c506a54481bf0245f7e476c84de71d2e5243c
Review one task for spec compliance.

Task brief: ## Task 7: Pin the new paragraph to `READ_CONTRACT` with a test and failing cases (R-4)

Depends on: Task 6

Edit `tests/skills/iteration_clickup/test_inputs_contract.py` (it already imports `inputs` and uses `inputs.READ_CONTRACT` at about lines 434 to 478): add a check function `check_read_section(text, contract)` that finds the section `## What this skill reads of a planning run` in the ref text, splits it into one block per file, and matches whole backticked tokens inside each file's block. It returns a problem for a file with no block, for a key flagged `True` that is not a token under "read" in its file's block, for a missing schema word, and for a key flagged `False` that is in a file's "read" list (a key flagged `False` under one file and `True` under another, such as `plan_hash`, is judged per file). Add one test that runs it on the real ref and the real `inputs.READ_CONTRACT`, and failing cases built on distinctive keys: a section with one file's block removed, a section with a `True` key removed from its "read" list, a section that lists a `False` key under "read".

Acceptance criteria:
T7.AC1: The test passes on the ref of Task 6 and each failing case returns a non-empty problem list.
T7.AC2: `env -u CLICKUP_API_TOKEN uv run pytest tests/skills/iteration_clickup/test_inputs_contract.py -q` passes.
Global constraints: - The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1c.md`; its evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup.md` (findings F-1 to F-5, N-1, N-2). The first plan of this increment failed its review; the report is `.dev/reflect/pre-incrementC1CForT-20261215043934/REPORT.md` and this plan fixes its findings. Verify each cited line before editing it; the lines in the brief were true at commit `1ba4ac196`.
- No replacement size number anywhere: a count may appear only as a measured fact, never as a limit, and a closed list is compared by name.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Do not edit: any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, the planning skill or its tests (`tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), anything under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` (the driver's behaviour is fixed; the S9 tests only document it), the audit items 9 to 11, or the brainstorm history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md` and the result file.
- Finding F-6 (the C-1b plan review ran as Tier 1 with one reviewer) is not fixed here. It is recorded in the result file only.
- Open question on S9 (brief line 14 says to stop and write the question in the result file when the driver is wrong against the design). The design is split: page rows 493, 817, 819 and 821 of `docs/designs/sc-iteration-clickup.md` agree with the driver (only the page cap is a note at S9), and rows 864 to 866 say "stop (in S9 a note only)" for `E-CLK-RATE-LIMITED`, `E-CLK-READ` and the page cap. Brief line 7 orders the data corrected from the driver, and this increment changes neither the driver nor those design rows, so its edits are the same whatever the owner answers and the run does not halt. Task 11 writes the question into the result file with both row sets.
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`). No em dash or en dash anywhere; plain English.
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch (Task 11). Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the ruff pinned by the project (`uvx ruff@0.15.20`). No pull request is opened.
- Tasks 1 to 10 leave their edits uncommitted, so no task undoes an edit with `git checkout`, `git restore` or `git stash`; a temporary edit is made and undone with the Edit tool only.
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1c.md`.
Start sha: c20c506a54481bf0245f7e476c84de71d2e5243c
Diff against the start snapshot: diff --git a/tests/skills/iteration_clickup/test_inputs_contract.py b/tests/skills/iteration_clickup/test_inputs_contract.py
index 3c89e8da0..bc6fcdc9d 100644
--- a/tests/skills/iteration_clickup/test_inputs_contract.py
+++ b/tests/skills/iteration_clickup/test_inputs_contract.py
@@ -449,6 +449,92 @@ def test_the_contract_flags_every_key_and_names_the_keys_i1_does_not_write():
     assert "plan/map.json: schema" not in unwritten  # I-1 does write the schema word
 
 
+# ---------------------------------------------------------------- the ref states what the contract says
+RETURN_CONTRACT_REF = (
+    REPO
+    / "src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md"
+)
+READ_SECTION = "## What this skill reads of a planning run"
+
+
+def _read_section(text):
+    """The text of the section, or None when the ref has no such heading."""
+    start = text.find(READ_SECTION)
+    if start < 0:
+        return None
+    body = text[start + len(READ_SECTION) :]
+    after = re.search(r"(?m)^## ", body)
+    return body[: after.start()] if after else body
+
+
+def _read_blocks(section):
+    """File name -> the whole backticked tokens of its ``- read:`` and ``- not read:`` bullets."""
+    blocks = {}
+    for part in re.split(r"(?m)^### ", section)[1:]:
+        heading, _, rest = part.partition("\n")
+        lists = {}
+        for line in rest.splitlines():
+            found = re.match(r"- (read|not read): (.*)$", line)
+            if found:
+                lists[found.group(1)] = re.findall(r"`([^`]+)`", found.group(2))
+        blocks[heading.strip().strip("`")] = lists
+    return blocks
+
+
+def check_read_section(text, contract):
+    """Problems of the ref's section against ``READ_CONTRACT``, judged per file block: a file with no block, a key flagged
+    True that is not a token under ``read`` in its file's block, a key flagged False that is, a missing schema word."""
+    section = _read_section(text)
+    if section is None:
+        return [f"no section {READ_SECTION!r}"]
+    found = []
+    if contract["schema"] not in section:
+        found.append(f"the schema word {contract['schema']} is not named")
+    blocks = _read_blocks(section)
+    for name, keys in contract["files"].items():
+        block = blocks.get(name)
+        if block is None:
+            found.append(f"{name}: no block")
+            continue
+        for key, flagged in keys.items():
+            listed = key in block.get("read", [])
+            if flagged and not listed:
+                found.append(f"{name}: {key!r} is flagged True and is not under read")
+            if not flagged and listed:
+                found.append(f"{name}: {key!r} is flagged False and is under read")
+    return found
+
+
+READ_SECTION_BREAKS = {
+    "a file's block is gone": lambda t: re.sub(
+        r"(?ms)^### `facts.json`.*?(?=^### )", "", t
+    ),
+    "a True key is gone from read": lambda t: t.replace(", `iteration.end`", ""),
+    "a False key is listed under read": lambda t: t.replace(
+        "- read: `waves.<n>.status`, `qa.plan`",
+        "- read: `waves.<n>.status`, `qa.plan`, `waves.<n>.ended`",
+    ),
+    "the schema word is gone": lambda t: t.replace("iteration-plan-read/1", "x"),
+    "the section is gone": lambda t: t.replace(READ_SECTION, "## Something else"),
+}
+
+
+def test_the_return_contract_ref_states_what_the_contract_says_per_file():
+    text = RETURN_CONTRACT_REF.read_text(encoding="utf-8")
+    assert check_read_section(text, inputs.READ_CONTRACT) == []
+    # a key flagged False in one file and True in another is judged per file
+    assert "plan_hash" in _read_blocks(_read_section(text))["approvals.tsv"]["read"]
+    assert "plan_hash" in _read_blocks(_read_section(text))["state.json"]["not read"]
+
+
+@pytest.mark.parametrize("name", sorted(READ_SECTION_BREAKS))
+def test_the_read_section_check_fails_on(name):
+    text = RETURN_CONTRACT_REF.read_text(encoding="utf-8")
+    broken = READ_SECTION_BREAKS[name](text)
+    assert broken != text
+    assert check_read_section(broken, inputs.READ_CONTRACT) != []
+
+
 def test_the_module_opens_only_the_files_the_contract_names_and_changes_nothing(
     tmp_path, monkeypatch
 ):

Codegraph context
index_state: fresh
checked_at: 2026-12-15T15:34:56Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
call codegraph only when index_state: fresh, never to widen scope
Q2b: the new names (RETURN_CONTRACT_REF, READ_SECTION, _read_section, _read_blocks, check_read_section, READ_SECTION_BREAKS) are used only in this file; the ref it reads is the one written by Task 6. Grep/Read floor.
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
