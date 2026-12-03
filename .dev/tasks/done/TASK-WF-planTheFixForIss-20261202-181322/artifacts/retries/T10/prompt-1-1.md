8e258e8c148981275507d43ac694a24cf5bd6d42
Review one task for spec compliance.

Task brief: Task 10: Pin the claimed-session rule in tests (depends on Task 9). Add to `tests/skills/test_worker_contract.py` a phrase pin for the claimed-session binding rule and the stated delivery time, and to `tests/skills/test_launch_prompt_handoff.py` a test that the delivery time in the rendered prompt equals the contract's, and that the prompt for a claim without `--submit` and with `--submit` both carry it.
Acceptance criteria:
- T10.AC1: `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_launch_prompt_handoff.py -q` passes.
- T10.AC2: Changing the delivery time in only one of the two files makes a named new test fail.
Context for the reviewer (paths relative to /home/coder/workspaces/worktrees/IronClaude/issue-980): the rule text is in the contract bullet "Asks from a claimed session (issue 980)" (src/superclaude/core/WORKER-CONTRACT.md:390) and in the `Claimed-session asks:` paragraph of the launch prompt `common` block (src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:26). Evidence logs: `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/t10-test.log` (the two named files: 1111 passed) and `.../artifacts/t10-mutation.log` (the delivery time changed in only the contract, then in only the prompt, with the failing tests named, then a byte-identical revert check). One extra test cross-checks the contract's 10 and 15 minutes with the sweep report constants.
Global constraints: The plan's `## Constraints` section (verbatim):
- The four owner decisions of 2026-12-02 are fixed inputs and are not re-opened by any task: both channels with one id per ask; the marker line `DECISION NEEDED:` in the worker contract and the launch prompt, pinned by a test; asks from `/sc:issue --claim` sessions bound to the Run with a stated delivery time; a safety net that does not depend on one session's memory.
- Edits to `src/superclaude/core/WORKER-CONTRACT.md` need the owner's go, given in chat or by dashboard response and recorded by the agent in that session (Task 1 collects it). No task asks the owner to write a file.
- Edit only the sources under `src/superclaude/` and `tests/`; never stage anything under `.claude/` (run `make sync-dev`, stage only the `src/` side). Installed primitives never name a `src/superclaude/...` path.
- The sweep stays read-only: no new Orca verb joins `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` and `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` stay green.
- Live model runs that are part of this plan are approved by the owner; the paid suite uses no Opus model, a hard cost cap of 25 USD and at most 600 calls including at most 2 retries. Flipping any default or setting stays out of scope.
- Non-goals: building the issue 950 Stop hook writer beyond what Task 1 selects, fixing `start_unknown` (issue 788), and building the dashboard itself (issues 409 and 716); this plan only makes the sweep output usable by the dashboard.
- Line numbers in this plan were read at HEAD 347d0049d; a task re-reads the file before editing it.
Owner ruling of 2026-12-02 ("980 Decision: Go with A", recorded in ./artifacts/brainstorm-decision.md section 9): the relay command with its ask ledger, the installer and the pilot case C0 are added as named parts of Tasks 11 and 13 (the plan file is hash-pinned); the delivery limit is 10 minutes on both channels, 15 when degraded.
Start sha: 8e258e8c148981275507d43ac694a24cf5bd6d42
Diff against the start snapshot: Diff against the start snapshot (the two tracked test files this task changed):
```diff
diff --git a/tests/skills/test_launch_prompt_handoff.py b/tests/skills/test_launch_prompt_handoff.py
index ef8ac107c..8272ebf69 100644
--- a/tests/skills/test_launch_prompt_handoff.py
+++ b/tests/skills/test_launch_prompt_handoff.py
@@ -247,6 +247,90 @@ def test_marker_check_fails_when_the_rule_is_paraphrased_or_dropped(mutate):
         _check_marker_rule(mutate(text))
 
 
+# Issue 980: the claimed-session channel and the delivery time. Both sentences are carried
+# word for word by the worker contract (the "Asks from a claimed session" rule) and by the
+# `common` block of the launch prompt, so a claim without `--submit` and with `--submit`
+# both state them and a change in only one file fails below.
+CLAIMED_SENTENCE = (
+    "The agent that the coordinator starts for a claimed issue with `worker-start` is "
+    "bound to the project's one Run, so an ask it sends with the preamble's `ask` "
+    "arrives in the coordinator's inbox; a session without a live Dispatch, the claim "
+    "session included, has no `ask` and ends its message with the marker line instead."
+)
+DELIVERY_SENTENCE = (
+    "An ask reaches the owner within 10 minutes of the message that holds it "
+    "(15 minutes when degraded), on the push channel and on the polling channel alike."
+)
+DELIVERY_TIME = re.compile(
+    r"within (\d+) minutes of the message that holds it \((\d+) minutes when degraded\)"
+)
+
+
+def _check_claimed_rule(text: str) -> None:
+    assert text.count(CLAIMED_SENTENCE) == 1, (
+        "claimed-session sentence not exactly once"
+    )
+    assert text.count(DELIVERY_SENTENCE) == 1, "delivery sentence not exactly once"
+
+
+def _check_delivery_time_equal(contract: str, prompt: str) -> None:
+    found = DELIVERY_TIME.findall(contract), DELIVERY_TIME.findall(prompt)
+    assert len(found[0]) == 1 and len(found[1]) == 1, "delivery time not stated once"
+    assert found[0] == found[1], f"delivery time differs: {found[0]} vs {found[1]}"
+
+
+@pytest.mark.parametrize("stage", STAGES)
+@pytest.mark.parametrize("submit", [False, True], ids=["no-submit", "submit"])
+@pytest.mark.parametrize("level", LEVELS)
+def test_claimed_session_rule_and_delivery_time_in_every_prompt_equal_the_contract(
+    level, submit, stage
+):
+    contract = CONTRACT.read_text(encoding="utf-8")
+    _check_claimed_rule(contract)
+    prompt = _render(level, submit, stage)
+    _check_claimed_rule(prompt)
+    _check_delivery_time_equal(contract, prompt)
+
+
+@pytest.mark.parametrize(
+    "side, old, new",
+    [
+        (
+            "contract",
+            "within 10 minutes of the message",
+            "within 12 minutes of the message",
+        ),
+        (
+            "prompt",
+            "within 10 minutes of the message",
+            "within 12 minutes of the message",
+        ),
+        ("prompt", "(15 minutes when degraded)", "(20 minutes when degraded)"),
+        ("contract", "(15 minutes when degraded)", "(20 minutes when degraded)"),
+    ],
+    ids=["contract-limit", "prompt-limit", "prompt-degraded", "contract-degraded"],
+)
+def test_changing_the_delivery_time_in_only_one_file_fails(side, old, new):
+    contract = CONTRACT.read_text(encoding="utf-8")
+    prompt = _render("full", True)
+    _check_delivery_time_equal(contract, prompt)
+    if side == "contract":
+        contract = contract.replace(old, new)
+    else:
+        prompt = prompt.replace(old, new)
+    with pytest.raises(AssertionError):
+        _check_delivery_time_equal(contract, prompt)
+
+
+def test_the_claimed_sentence_check_fails_when_the_wording_differs():
+    prompt = _render("worktree", False)
+    _check_claimed_rule(prompt)
+    with pytest.raises(AssertionError):
+        _check_claimed_rule(
+            prompt.replace("the claim session included", "claim sessions too")
+        )
+
+
 def test_worktree_wait_line_is_a_marker_line():
     """The approval wait ends in a marker line, not the old free-text wait phrase."""
     text = _render("worktree", False)
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 6866c3b9e..999974342 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -274,6 +274,15 @@ RULE_PHRASES = {
             "**Never an ask:** a grey suggestion, the startup placeholder, text typed into the prompt",
         ],
     ),
+    "ask-claimed-session": (
+        "**Asks from a claimed session (issue 980).**",
+        [
+            "**Asks from a claimed session (issue 980).** The agent that the coordinator starts for a claimed issue with `worker-start` is bound to the project's one Run, so an ask it sends with the preamble's `ask` arrives in the coordinator's inbox; a session without a live Dispatch, the claim session included, has no `ask` and ends its message with the marker line instead.",
+            "An ask reaches the owner within 10 minutes of the message that holds it (15 minutes when degraded), on the push channel and on the polling channel alike.",
+            "The marker line is WC-19.",
+            "the coordinator's start in H8 is the Run binding, and no handoff step, record or state changes",
+        ],
+    ),
     "ask-s3-terminal-ask": (
         "| S3 idle at prompt |",
         [
@@ -1585,6 +1594,19 @@ def test_marker_check_fails_when_the_literal_is_dropped_from_a_contract_rule(
         _check_rule(_contract(), rule)
 
 
+def test_contract_delivery_limit_equals_the_sweep_constant():
+    """The 10 minutes the contract states (and the 15 degraded) are the report's limits."""
+    from superclaude.cli.sweep import report
+
+    found = re.findall(
+        r"within (\d+) minutes of the message that holds it \((\d+) minutes when degraded\)",
+        _contract(),
+    )
+    assert found == [("10", "15")]
+    assert report.ASK_DELIVERY_LIMIT_S == 10 * 60
+    assert report.ASK_DEGRADED_LIMIT_S == 15 * 60
+
+
 def test_s14_row_keeps_s13_last_and_directly_after_s12():
     """The S14 row sits before S12, so the S13 placement rule still holds."""
     lines = _contract().splitlines()
```
No untracked files in the touched set.
Codegraph context: index_state fresh, checked_at 2026-12-02T19:06:16Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-980; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents: test-only change; no symbol of src changed.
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
