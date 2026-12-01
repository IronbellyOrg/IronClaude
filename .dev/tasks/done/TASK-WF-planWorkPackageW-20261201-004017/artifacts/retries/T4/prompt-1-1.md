bc70b4d0a19c271e04108e4cd5b621eb04f7ffdb
Review one task for spec compliance.

Task brief: 
## Task 4: Pin that S13 is the row directly after S12

Depends on: Task 3

In `tests/skills/test_worker_contract.py`, directly after `test_rule_check_fails_when_rule_removed` (lines 1241 to 1248), add a helper `_check_s13_placement(text)` and two tests. The helper splits the text into lines, requires exactly one line starting `| S12 API-error halt |`, requires the next line to start with `| S13 hook cap reached |` and to hold exactly four `|` characters, requires the line after it not to be a table row (so S13 closes the table), and requires the S13 row text to occur once in the whole file. Test one runs the helper on `_contract()`. Test two builds three patched copies with `_patched_copy` (line 1172) and expects `AssertionError` for each: a blank line inserted between the S12 and S13 rows, the S13 row moved to the end of the file, and the S13 row duplicated.

Acceptance criteria (ids added by the orchestrator):
T4.AC1: `uv run pytest tests/skills/test_worker_contract.py -k s13_placement` selects the positive test and the negative test and both pass.
T4.AC2: The negative test fails if its helper is made to return without asserting (each of the three patched copies is rejected for its own reason).
T4.AC3: No existing helper or test in the file is renamed or changed.

Global constraints: 
- Two files change: `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`. No other file is edited, staged, committed or pushed. The installed copy `~/.claude/WORKER-CONTRACT.md` is refreshed only by `superclaude install`, which this plan never runs.
- WC-7 (the rule bullet that begins `- **WC-7. Run at the top level`), the rule bullet that begins `- **Messages carry no` and `src/superclaude/hooks/scripts/launch-level-guard.sh` stay byte for byte unchanged. The existing pins for the two rules are the RULE_PHRASES keys `WC-7`, `wc7-skill-invocation` and `messages-carry-no-to` in `tests/skills/test_worker_contract.py`.
- The new texts only describe a coordinator reaction. They add no sender: the hook and the sweep send nothing, and no Orca verb is added to the contract.
- Source of the wording: `.dev/issues/950/worker-design/design-addendum-answer4.md` section 3.1 (the S13 row, copied as written) and section 3.2 (the sentence). The sentence differs from section 3.2 in one way, taken from the coordinator's brief: it says "one L1 probe" and repeats the 15-minute rule, so the sentence stands alone. The S13 row keeps the addendum's "or a semantic change" (a defined contract term, in the bullet that begins `- A semantic change is`).
- Two points go to the owner with the plan hash. First, the S13 trigger cell names the kind `retry_cap` (StopFailure retries ended), but no code writes that row yet (owner answer 3 is not designed). Dropping that clause means striking the parenthetical that begins `(or, kind` and ends `retries ended)` in Task 1, and the same words nowhere else. Second, the S13 text is inert until the sweep prints a `cap_reached` rule (addendum section 7, package W8); the addendum allows W9 to land with or before W8.
- Out of scope: the stale line in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that says liveness states run `S0` to `S11` (it was already stale when S12 was added); the sweep code, the hook, the installer, the issue 949 nonce work and the StopFailure hook.
- Run Python through `uv run`. The executor does not stage `.dev/tasks`; the coordinator does.

Start sha: bc70b4d0a19c271e04108e4cd5b621eb04f7ffdb
Diff against the start snapshot: 
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 6a5d0e18e..5f76929bb 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -1260,6 +1260,41 @@ def test_rule_check_fails_when_rule_removed(rule, tmp_path, monkeypatch):
         _check_rule(_contract(), rule)
 
 
+_S12_ROW = "| S12 API-error halt |"
+_S13_ROW = "| S13 hook cap reached |"
+
+
+def _check_s13_placement(text: str) -> None:
+    lines = text.splitlines()
+    s12 = [i for i, line in enumerate(lines) if line.startswith(_S12_ROW)]
+    assert len(s12) == 1, "expected exactly one S12 row"
+    i = s12[0]
+    assert lines[i + 1].startswith(_S13_ROW), "S13 must be the row directly after S12"
+    assert lines[i + 1].count("|") == 4, "S13 row must have three cells"
+    after = lines[i + 2 : i + 3]
+    assert not (after and after[0].startswith("|")), "S13 must be the last row"
+    assert text.count(lines[i + 1]) == 1, "S13 row must occur once in the file"
+
+
+def test_s13_placement_ok():
+    _check_s13_placement(_contract())
+
+
+def test_s13_placement_rejects_bad_copies(tmp_path, monkeypatch):
+    text = _contract()
+    row = next(line for line in text.splitlines() if line.startswith(_S13_ROW))
+    bad_copies = {
+        "blank line between S12 and S13": text.replace(row, "\n" + row, 1),
+        "S13 row moved to the end": text.replace(row + "\n", "", 1) + "\n" + row + "\n",
+        "S13 row duplicated": text.replace(row, row + "\n" + row, 1),
+    }
+    for name, bad in bad_copies.items():
+        _patched_copy(tmp_path, monkeypatch, bad)
+        with pytest.raises(AssertionError):
+            _check_s13_placement(_contract())
+        assert bad != text, name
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
Dependents not in the diff: the diff adds new names only (`_S12_ROW`, `_S13_ROW`, `_check_s13_placement`, two tests); it uses the existing `_contract`, `_patched_copy` (tests/skills/test_worker_contract.py:864, 1184) unchanged. Run output, including the per-copy rejection messages, is in .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-004017/artifacts/t4-test.log (the reviewer may read it).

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
