6100a2024526acef3c3daded685200205802d607
Review one task for spec compliance.

Task brief: 
## Task 6: Pin that S13 grants only L1 and that WC-7 and the no-`--to` rule stay

Depends on: Task 5

In `tests/skills/test_worker_contract.py`, after the tests of Task 5, add a helper `_check_s13_read_only(text)` and two tests. The helper finds the S13 row, splits it into its three cells, and requires: the Trigger cell contains `not an Orca fact`; the Response cell starts with `L1 only`, contains `Never L2, L3 or L4 on the row alone`, and contains none of `orca orchestration`, `--wait-submit`, `terminal send`, `worker-start` and `worker-stop`. It then calls `_check_rule(text, "WC-7")`, `_check_rule(text, "wc7-skill-invocation")` and `_check_rule(text, "messages-carry-no-to")` so that the same run proves the S13 edit left both rules intact. Test one runs the helper on `_contract()`. Test two builds patched copies with `_patched_copy` and expects `AssertionError` for each: `L1 only` replaced by `L1, then L2`, the text `orca orchestration send` added to the Response cell, and the WC-7 phrase `Run at the top level, never inside a subagent` removed.

Acceptance criteria (ids added by the orchestrator):
T6.AC1: `uv run pytest tests/skills/test_worker_contract.py -k s13_read_only` selects the positive test and the negative test and both pass.
T6.AC2: All three patched copies are rejected.
T6.AC3: After all six tasks, `git diff --name-only` lists exactly `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`; `src/superclaude/hooks/scripts/launch-level-guard.sh` and every hook, installer and sweep file are absent from it.
T6.AC4: After all six tasks, `uv run pytest tests/skills/test_worker_contract.py tests/commands/test_worktrees_command.py tests/issue_pipeline/test_brief.py tests/skills/test_implement_commit_rules.py` passes (the four test files that read the contract), and `uv run ruff check tests/skills/test_worker_contract.py` reports nothing.

Global constraints: 
- Two files change: `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`. No other file is edited, staged, committed or pushed. The installed copy `~/.claude/WORKER-CONTRACT.md` is refreshed only by `superclaude install`, which this plan never runs.
- WC-7 (the rule bullet that begins `- **WC-7. Run at the top level`), the rule bullet that begins `- **Messages carry no` and `src/superclaude/hooks/scripts/launch-level-guard.sh` stay byte for byte unchanged. The existing pins for the two rules are the RULE_PHRASES keys `WC-7`, `wc7-skill-invocation` and `messages-carry-no-to` in `tests/skills/test_worker_contract.py`.
- The new texts only describe a coordinator reaction. They add no sender: the hook and the sweep send nothing, and no Orca verb is added to the contract.
- Source of the wording: `.dev/issues/950/worker-design/design-addendum-answer4.md` section 3.1 (the S13 row, copied as written) and section 3.2 (the sentence). The sentence differs from section 3.2 in one way, taken from the coordinator's brief: it says "one L1 probe" and repeats the 15-minute rule, so the sentence stands alone. The S13 row keeps the addendum's "or a semantic change" (a defined contract term, in the bullet that begins `- A semantic change is`).
- Two points go to the owner with the plan hash. First, the S13 trigger cell names the kind `retry_cap` (StopFailure retries ended), but no code writes that row yet (owner answer 3 is not designed). Dropping that clause means striking the parenthetical that begins `(or, kind` and ends `retries ended)` in Task 1, and the same words nowhere else. Second, the S13 text is inert until the sweep prints a `cap_reached` rule (addendum section 7, package W8); the addendum allows W9 to land with or before W8.
- Out of scope: the stale line in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that says liveness states run `S0` to `S11` (it was already stale when S12 was added); the sweep code, the hook, the installer, the issue 949 nonce work and the StopFailure hook.
- Run Python through `uv run`. The executor does not stage `.dev/tasks`; the coordinator does.

Start sha: 6100a2024526acef3c3daded685200205802d607
Diff against the start snapshot: 
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index ee14f9b46..9e237548f 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -1334,6 +1334,46 @@ def test_cap_sentence_in_wc16_rejects_bad_copies(tmp_path, monkeypatch):
             _check_cap_sentence_in_wc16(_contract())
 
 
+_S13_FORBIDDEN = ("orca orchestration", "--wait-submit", "terminal send", "worker-start", "worker-stop")
+_WC7_PHRASE = "Run at the top level, never inside a subagent"
+
+
+def _check_s13_read_only(text: str) -> None:
+    row = next(line for line in text.splitlines() if line.startswith(_S13_ROW))
+    cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
+    assert len(cells) == 3, "S13 row must have three cells"
+    trigger, response = cells[1], cells[2]
+    assert "not an Orca fact" in trigger, "S13 trigger must say it is not an Orca fact"
+    assert response.startswith("L1 only"), "S13 response must start with L1 only"
+    assert "Never L2, L3 or L4 on the row alone" in response
+    for word in _S13_FORBIDDEN:
+        assert word not in response, f"S13 response must not name {word!r}"
+    # phrase checks only: they show these two rules still state their key phrases
+    for rule in ("WC-7", "wc7-skill-invocation", "messages-carry-no-to"):
+        _check_rule(text, rule)
+
+
+def test_s13_read_only_ok():
+    _check_s13_read_only(_contract())
+
+
+def test_s13_read_only_rejects_bad_copies(tmp_path, monkeypatch):
+    text = _contract()
+    row = next(line for line in text.splitlines() if line.startswith(_S13_ROW))
+    bad_copies = {
+        "L1 only replaced by L1, then L2": text.replace(row, row.replace("L1 only", "L1, then L2", 1), 1),
+        "orca orchestration send added to the response": text.replace(
+            row, row.rstrip("|").rstrip() + "; orca orchestration send |", 1
+        ),
+        "WC-7 phrase removed": text.replace(_WC7_PHRASE, ""),
+    }
+    for name, bad in bad_copies.items():
+        assert bad != text, name
+        _patched_copy(tmp_path, monkeypatch, bad)
+        with pytest.raises(AssertionError):
+            _check_s13_read_only(_contract())
+
+
 @pytest.mark.parametrize(
     "ungated",
     [

Codegraph context
index_state: fresh
checked_at: 2026-12-01T01:28:45Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-950
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-950
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff: the diff adds new names only (`_S13_FORBIDDEN`, `_WC7_PHRASE`, `_check_s13_read_only`, two tests); it calls the existing `_check_rule`, `_contract`, `_patched_copy` unchanged. The final-check log (name-only diff, contract hunks, protected-line comparison against HEAD, four-file pytest run, ruff, per-copy rejection messages) is .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-004017/artifacts/t6-test.log (the reviewer may read it; "2 xfailed" in the four-file run comes from existing tests, not from this diff).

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
