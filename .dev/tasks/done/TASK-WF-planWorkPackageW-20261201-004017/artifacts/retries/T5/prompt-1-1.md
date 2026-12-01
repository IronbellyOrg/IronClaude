23ca006dbcac3e935a9f32984e6110aaac264334
Review one task for spec compliance.

Task brief: 
## Task 5: Pin that the trigger sentence sits in the WC-16 paragraph

Depends on: Task 4

In `tests/skills/test_worker_contract.py`, after the tests of Task 4, add a helper `_check_cap_sentence_in_wc16(text)` and two tests. The helper takes the text from `### WC-16. Coordinator loop` up to `### Issue pipeline duties`, requires the Task 2 sentence to occur once in it, on the same single line as the text `` `/sc:sweep` recommends nothing ``, after `anything else it cannot prove is could not determine.` and before `A missing heartbeat is absence, never death.` Test one runs the helper on `_contract()`. Test two builds patched copies with `_patched_copy` and expects `AssertionError` for each: the sentence removed, the sentence moved after the heartbeat sentence, and the sentence placed on its own line.

Acceptance criteria (ids added by the orchestrator):
T5.AC1: `uv run pytest tests/skills/test_worker_contract.py -k cap_sentence` selects the positive test and the negative test and both pass.
T5.AC2: All three patched copies are rejected.
T5.AC3: The tests read the section only between the two named headings, so a copy of the sentence elsewhere in the file does not satisfy them.

Global constraints: 
- Two files change: `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`. No other file is edited, staged, committed or pushed. The installed copy `~/.claude/WORKER-CONTRACT.md` is refreshed only by `superclaude install`, which this plan never runs.
- WC-7 (the rule bullet that begins `- **WC-7. Run at the top level`), the rule bullet that begins `- **Messages carry no` and `src/superclaude/hooks/scripts/launch-level-guard.sh` stay byte for byte unchanged. The existing pins for the two rules are the RULE_PHRASES keys `WC-7`, `wc7-skill-invocation` and `messages-carry-no-to` in `tests/skills/test_worker_contract.py`.
- The new texts only describe a coordinator reaction. They add no sender: the hook and the sweep send nothing, and no Orca verb is added to the contract.
- Source of the wording: `.dev/issues/950/worker-design/design-addendum-answer4.md` section 3.1 (the S13 row, copied as written) and section 3.2 (the sentence). The sentence differs from section 3.2 in one way, taken from the coordinator's brief: it says "one L1 probe" and repeats the 15-minute rule, so the sentence stands alone. The S13 row keeps the addendum's "or a semantic change" (a defined contract term, in the bullet that begins `- A semantic change is`).
- Two points go to the owner with the plan hash. First, the S13 trigger cell names the kind `retry_cap` (StopFailure retries ended), but no code writes that row yet (owner answer 3 is not designed). Dropping that clause means striking the parenthetical that begins `(or, kind` and ends `retries ended)` in Task 1, and the same words nowhere else. Second, the S13 text is inert until the sweep prints a `cap_reached` rule (addendum section 7, package W8); the addendum allows W9 to land with or before W8.
- Out of scope: the stale line in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that says liveness states run `S0` to `S11` (it was already stale when S12 was added); the sweep code, the hook, the installer, the issue 949 nonce work and the StopFailure hook.
- Run Python through `uv run`. The executor does not stage `.dev/tasks`; the coordinator does.

Start sha: 23ca006dbcac3e935a9f32984e6110aaac264334
Diff against the start snapshot: 
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 5f76929bb..ee14f9b46 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -1295,6 +1295,45 @@ def test_s13_placement_rejects_bad_copies(tmp_path, monkeypatch):
         assert bad != text, name
 
 
+_CAP_SENTENCE = (
+    "A `cap_reached` row in the report is a trigger for one L1 probe under S13, "
+    "repeated only after 15 minutes or a semantic change, and never proof of a stall."
+)
+_BEFORE_CAP = "anything else it cannot prove is could not determine."
+_AFTER_CAP = "A missing heartbeat is absence, never death."
+
+
+def _check_cap_sentence_in_wc16(text: str) -> None:
+    head, tail = "### WC-16. Coordinator loop", "### Issue pipeline duties"
+    assert text.count(head) == 1 and text.count(tail) == 1, "WC-16 section bounds"
+    section = text.split(head, 1)[1].split(tail, 1)[0]
+    assert section.count(_CAP_SENTENCE) == 1, "sentence must occur once in WC-16"
+    line = next(line for line in section.splitlines() if _CAP_SENTENCE in line)
+    assert "`/sc:sweep` recommends nothing" in line, "sentence must share the paragraph line"
+    assert f"{_BEFORE_CAP} {_CAP_SENTENCE} {_AFTER_CAP}" in line, "sentence out of place"
+
+
+def test_cap_sentence_in_wc16_ok():
+    _check_cap_sentence_in_wc16(_contract())
+
+
+def test_cap_sentence_in_wc16_rejects_bad_copies(tmp_path, monkeypatch):
+    text = _contract()
+    removed = text.replace(_CAP_SENTENCE + " ", "", 1)
+    bad_copies = {
+        "sentence removed": removed,
+        "sentence moved after the heartbeat sentence": removed.replace(
+            _AFTER_CAP, f"{_AFTER_CAP} {_CAP_SENTENCE}", 1
+        ),
+        "sentence on its own line": text.replace(" " + _CAP_SENTENCE, "\n" + _CAP_SENTENCE, 1),
+    }
+    for name, bad in bad_copies.items():
+        assert bad != text, name
+        _patched_copy(tmp_path, monkeypatch, bad)
+        with pytest.raises(AssertionError):
+            _check_cap_sentence_in_wc16(_contract())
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
Dependents not in the diff: the diff adds new names only (`_CAP_SENTENCE`, `_BEFORE_CAP`, `_AFTER_CAP`, `_check_cap_sentence_in_wc16`, two tests); it uses the existing `_contract` and `_patched_copy` unchanged. Run output, including the per-copy rejection messages, is in .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-004017/artifacts/t5-test.log (the reviewer may read it).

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
