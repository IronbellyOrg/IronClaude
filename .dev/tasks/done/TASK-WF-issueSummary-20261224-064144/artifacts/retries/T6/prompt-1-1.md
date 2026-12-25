2c11e9e996ee1c1fd951ff8d8a72f1b39964885d
Review one task for spec compliance.

Task brief: ## Task 6: Cut a long reason instead of failing the answer

The 150-word limit is already stated to the model (`src/superclaude/skills/sc-decide-protocol/refs/v0-prompt.md:11`), so the remaining choice of the issue is to cut. The estimate in the Source prefers not to cut silently, so the cut is marked. In `finalize_main` (`src/superclaude/cli/review/decide/contract.py:762`), after the reply rows are read, cut a string `rationale` over `MAX_RATIONALE_WORDS` words to one word less than the limit plus `[cut]`. `write_result` and `validate_row` stay as they are, so evaluation scoring does not change.

Acceptance criteria:
T6.AC1: `finalize` with a 151-word rationale exits 0 and writes 149 words followed by `[cut]`; a 150-word rationale is written unchanged.
T6.AC2: A test of the `finalize` command in `tests/review/decide/test_finalize.py` covers both, and the existing tests of that file pass unchanged.
T6.AC3: `uv run pytest tests/review/decide tests/skills/test_decide_debate.py` passes.
Global constraints: - Owner ruling on questions 1 and 2 (chat, 2026-12-24 06:14Z, relayed by the coordinator): the owner's word was "yes." to "may Decide's answers be typed into a worker's terminal automatically, except when he has typed there recently".
- So nothing is sent automatically when the person typed in that session after the question appeared or in the 15 minutes before it, checked again just before typing.
- And a screen question's answer is one line, labelled as Decide's recommendation and starting with `[coordinator]`, typed only into an idle terminal with an empty prompt; otherwise nothing is typed and the question goes to a person; it counts as delivered only after it is read back from the transcript.
- Settled (Decide, high confidence, relayed by the coordinator): look the assignment up in Orca when routing, for both kinds of question, check it belongs to this coordinator's Run, never rely on the ledger's stored `dispatch` field. Anything unproven (unreadable transcript or Orca list, another Run, a Coordinator checkout) goes to a person.
- Rows of the owner's own sessions, of other projects and of unknown sessions never get an automatic answer. Reserved categories and actions, a missing pick and a low confidence still go to a person. Without `--live`, no route is ever `answer`.
- The coordinator never runs `orca terminal send` for an answer; only the command of Task 4 types, through an argument list with no shell. `tests/skills/test_coordinator_protocol.py` stays unchanged and passing.
- In `src/superclaude/cli/asks/decision_decide.py` change only `_rule`, `ROUTE_TOKENS`, the `route` docstring and one new function for the typed line: issue 1720 edits the pick and depth parts of that file at the same time.
- Never run a paid test with GLM 5.4 or give a large model two seats; never run `superclaude install` or copy files into `~/.claude`.
- Merge `origin/integration` into the branch again right before the pull request.
Start sha: 2c11e9e996ee1c1fd951ff8d8a72f1b39964885d
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/contract.py b/src/superclaude/cli/review/decide/contract.py
index 6aee6cac3..2c5ff6c90 100644
--- a/src/superclaude/cli/review/decide/contract.py
+++ b/src/superclaude/cli/review/decide/contract.py
@@ -759,6 +759,16 @@ def intake_main(args: list[str]) -> None:
     sys.exit(EXIT_READY)
 
 
+def _cut_long_rationales(rows: list[Any] | None) -> None:
+    """Cut a reply rationale over the word limit, marked ``[cut]``, so a long one does not fail
+    an otherwise good answer (issue 1685). ``validate_row`` still refuses it elsewhere."""
+    for row in rows or []:
+        text = row.get("rationale") if isinstance(row, dict) else None
+        if isinstance(text, str) and len(text.split()) > MAX_RATIONALE_WORDS:
+            kept = text.split()[: MAX_RATIONALE_WORDS - 1]
+            row["rationale"] = " ".join([*kept, "[cut]"])
+
+
 def finalize_main(args: list[str]) -> None:
     """`finalize --request --rows --models [--dry-run] [--started T] [--finished T]`."""
     parser = _parser("finalize")
@@ -782,6 +792,7 @@ def finalize_main(args: list[str]) -> None:
             rows = _reply_rows(_load(raw.decode("utf-8")))
         except ValueError:
             rows = None
+        _cut_long_rationales(rows)
     now = datetime.now(timezone.utc).strftime(_TIME_FORMAT)
     out = "result.json"
     if isinstance(request, dict) and isinstance(request.get("output_dir"), str):
diff --git a/tests/review/decide/test_finalize.py b/tests/review/decide/test_finalize.py
index 8702f9e65..0ca9fcac3 100644
--- a/tests/review/decide/test_finalize.py
+++ b/tests/review/decide/test_finalize.py
@@ -470,3 +470,15 @@ def test_finalize_refuses_a_symlinked_models_log_and_writes_nothing(tmp_path):
     assert out.exit_code == 2 and "refusing to write through a symlink" in out.output
     assert not (run / "result.json").exists()
     assert target.read_text(encoding="utf-8") == "untouched"
+
+
+@pytest.mark.parametrize("count", [150, 151])
+def test_finalize_cli_cuts_a_long_rationale_and_marks_the_cut(tmp_path, count):
+    out_dir = tmp_path / "run"
+    words = [f"w{i}" for i in range(count)]
+    reply = json.dumps({"decisions": [row(rationale=" ".join(words))]})
+    out = finalize(tmp_path, make_request(out_dir), reply)
+    assert out.exit_code == 0, out.output
+    (decision,) = json.loads((out_dir / "result.json").read_text())["decisions"]
+    want = words if count == 150 else [*words[:149], "[cut]"]
+    assert decision["rationale"] == " ".join(want)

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
