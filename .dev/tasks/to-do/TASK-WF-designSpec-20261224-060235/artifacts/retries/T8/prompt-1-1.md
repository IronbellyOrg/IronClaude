2112a862ae0bf9023ce2380afb2f6b61bb89a210
Review one task for spec compliance.

Task brief: 
## Task 8: Take GLM out of the direct run

`DIRECT_SEATS["direct-t3"]` in `src/superclaude/cli/review/decide/pipeline/resolve.py:38` is `decide-seat-glm-5-4`. Point it at `decide-seat-qwen4-max`. Update the direct-run test setup in `tests/review/decide/test_preflight.py` (about lines 407-466), which builds a GLM seat file. Correct the comment at `eval/decide_arm.py:179` that says the decide commands start no child program: the evidence check starts `gh`.

Acceptance criteria:
T8.AC1: No entry of `DIRECT_SEATS` names GLM.
T8.AC2: The users of the table pass with it: `tests/review/decide/test_decide_arm.py`, `test_quick_pipeline.py`, `test_preflight.py`, `test_switched_off.py`, `test_decide_permissions.py`, `eval/test_runner.py` and `tests/skills/test_decide_dispatch.py`.
T8.AC3: The eval still refuses an arm that seats GLM (`eval/runner.py:94-95`).

Explicit instructions given with this run (coordinator): never call a GLM model in a test; make no paid call; install nothing; never switch live answering on; the real Decide runs stay with the coordinator.
Note for this task: the first two sentences of the task were already done on the base branch before this task started (issue 1717, merged), so `DIRECT_SEATS["direct-t3"]` and the direct-run test setup already name `decide-seat-qwen4-max` at the start snapshot and are not in the diff. Judge those criteria on the live files.

Global constraints: 
## Constraints

- Files that may change: `src/superclaude/cli/review/decide/**`, `src/superclaude/cli/asks/decision_*.py`, `src/superclaude/cli/asks/decide_commands.py`, `src/superclaude/skills/sc-decide-protocol/**`, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, `src/superclaude/agents/decide-*.md`, `src/superclaude/commands/decide.md`, `docs/reference/decision-ledger.md`, `docs/reference/model-aliases.md`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `src/superclaude/skills/ccsession-tag/README.md`, and the tests of these files.
- The side-by-side trial is no longer wanted (owner, 2026-12-24, through the coordinator). `SHADOW_ENABLED_DEFAULT` stays `False`; no trial code is deleted or changed, and the trial section of `refs/watch.md` stays as it is.
- Live answering is on through issue 1685, which edits `_rule` in `src/superclaude/cli/asks/decision_decide.py`. This work does not touch `_rule`, `_pick` or live answering.
- The proxy's existing `REQUEST`, `RESPONSE`, `TIER` and `STAND-IN` log lines stay byte for byte.
- Nothing is installed on this machine before the study of issue 1402 has ended: no `superclaude install` and no copy into `~/.claude`. `make sync-dev`, which writes only inside the checkout, is allowed.
- The executor makes no paid or live model call and no GitHub write. The coordinator does the real runs, pushes and pull requests.
- No GLM model answers any test run. No large model holds two seats in a test.
- No secret is printed or written to a file.
- Merge order: the Phase 1 change merges on its own. Phase 2 merges only after the id proof: one real run by the coordinator, with a helper that reads a file and starts a second helper that reads a file, where the id the session got, the `agent-<id>.jsonl` name and every `agent=` value in the proxy log agree and every request has a line. The proof means "reported by the gateway", no more. The executor stops after Task 1 and reports, so Phase 1 can merge and the proof can run; Task 2 merges only with the proof note in `./artifacts/`. Phase 4 merges only as a whole, after the real runs, and needs issue 1717 merged, the study of issue 1402 ended and an install.
- Python runs through `uv`. After a change under `src/superclaude/{skills,agents,commands}`, `make sync-dev` and `make verify-sync` pass.
Start sha: 2112a862ae0bf9023ce2380afb2f6b61bb89a210
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/review/decide/eval/decide_arm.py b/src/superclaude/cli/review/decide/eval/decide_arm.py
index a8b46e2ad..2e783cff3 100644
--- a/src/superclaude/cli/review/decide/eval/decide_arm.py
+++ b/src/superclaude/cli/review/decide/eval/decide_arm.py
@@ -176,7 +176,8 @@ def guarded_cli(scratch: str, log: str, closed: list[str], home: str) -> None:
 
     It writes only in the run folder. It does not read `closed` or the real home, except the
     session's scratch folder, its own proxy log and the program's own code.
-    shortcut: the hook does not follow a child process; the decide commands start none."""
+    shortcut: the hook does not follow a child process. The quick paths an arm runs start
+    none; the full pipeline's evidence check starts `gh` to read a listed comment."""
     from superclaude.cli.main import main
 
     # the eval measures the quick paths, which are switched off for normal use
diff --git a/tests/review/decide/test_preflight.py b/tests/review/decide/test_preflight.py
index b1b26396e..49f0cdcfd 100644
--- a/tests/review/decide/test_preflight.py
+++ b/tests/review/decide/test_preflight.py
@@ -413,6 +413,14 @@ def direct_dirs(tmp_path, name="decide-seat-qwen4-max", picker="claude-gw-qwen4-
     return [folder]
 
 
+def test_no_direct_seat_is_a_glm_seat_and_each_has_its_shipped_file():
+    """The owner, 2026-12-23: "remove glm 5.4 from all testing"."""
+    for config, seat in rs.DIRECT_SEATS.items():
+        assert "glm" not in seat.lower(), config
+        assert (REAL_AGENTS / f"{seat}.md").is_file(), seat
+    assert rs.DIRECT_SEATS["direct-t3"] == "decide-seat-qwen4-max"
+
+
 def test_direct_t3_resolves_nothing_and_asserts_only_the_seat_file_and_environment(
     tmp_path,
 ):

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
