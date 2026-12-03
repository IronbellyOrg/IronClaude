496750c7defc1e9e2ae405382b89ad3bc1aad214
Review one task for spec compliance.

Task brief: Task 4: Pin the marker in tests (depends on Task 3). Add pin tests. In `tests/skills/test_worker_contract.py` add a phrase entry for the marker rule to `RULE_PHRASES` (so `test_contract_states_rule` covers it) and a removal test in the style of `test_rule_check_fails_when_rule_removed` that fails when the literal `DECISION NEEDED:` line is dropped from either contract rule. In `tests/skills/test_launch_prompt_handoff.py` add a test that every rendered prompt contains the marker rule, that the rule in the template equals the rule in the contract (the same equality approach as `test_c9_secrets_line_in_every_prompt_equals_the_contract`), and that it fails when the marker is paraphrased.
Acceptance criteria:
- T4.AC1: `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_orca_worktree.py -v` passes.
- T4.AC2: Removing `DECISION NEEDED:` from `src/superclaude/core/WORKER-CONTRACT.md` or from `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` makes a named new test fail (shown by a temporary edit reverted before the task ends).
Context for the reviewer (paths relative to /home/coder/workspaces/worktrees/IronClaude/issue-980): evidence logs `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/t4-test.log` (full -v run) and `.../artifacts/t4-mutation.log` (the three temporary edits, the named tests that failed, and the byte-identical revert check). To make the "rule in the template equals the rule in the contract" equality possible, the contract's WC-19 sentence was re-worded in this task to carry the one canonical sentence word for word (`src/superclaude/core/WORKER-CONTRACT.md` WC-19); the owner's go for WC-19 edits is in `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm-decision.md` section 9. The tests were formatted with `ruff format`.
Global constraints: The plan's `## Constraints` section (verbatim):
- The four owner decisions of 2026-12-02 are fixed inputs and are not re-opened by any task: both channels with one id per ask; the marker line `DECISION NEEDED:` in the worker contract and the launch prompt, pinned by a test; asks from `/sc:issue --claim` sessions bound to the Run with a stated delivery time; a safety net that does not depend on one session's memory.
- Edits to `src/superclaude/core/WORKER-CONTRACT.md` need the owner's go, given in chat or by dashboard response and recorded by the agent in that session (Task 1 collects it). No task asks the owner to write a file.
- Edit only the sources under `src/superclaude/` and `tests/`; never stage anything under `.claude/` (run `make sync-dev`, stage only the `src/` side). Installed primitives never name a `src/superclaude/...` path.
- The sweep stays read-only: no new Orca verb joins `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` and `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` stay green.
- Live model runs that are part of this plan are approved by the owner; the paid suite uses no Opus model, a hard cost cap of 25 USD and at most 600 calls including at most 2 retries. Flipping any default or setting stays out of scope.
- Non-goals: building the issue 950 Stop hook writer beyond what Task 1 selects, fixing `start_unknown` (issue 788), and building the dashboard itself (issues 409 and 716); this plan only makes the sweep output usable by the dashboard.
- Line numbers in this plan were read at HEAD 347d0049d; a task re-reads the file before editing it.
Owner ruling of 2026-12-02 ("980 Decision: Go with A", recorded in ./artifacts/brainstorm-decision.md section 9): the relay command with its ask ledger, the installer and the pilot case C0 are added as named parts of Tasks 11 and 13 (the plan file is hash-pinned); the delivery limit is 10 minutes on both channels, 15 when degraded.
Start sha: 496750c7defc1e9e2ae405382b89ad3bc1aad214
Diff against the start snapshot: Full diff (tracked files; no untracked files in the touched set):
```diff
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index f3a1db9de..5096e6eca 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -64,7 +64,7 @@ These bind the top-level session that received the dispatch preamble. This secti
 - **WC-12. Coordinator follow-ups are pulled, not pushed.** The worker runs the preamble's `check` at natural checkpoints and once before `worker_done`; if `check` returns `consumer_fenced` it stops without sending `worker_done`. Commands need no change for this. When `check` returns a batch, the worker handles every message in it before acknowledging the batch. For each coordinator message that answers or directs it, the worker first sends `status` with a body starting `ack <message_id> applied|queued|refused`, then acts. A message ID already applied gets only `ack <message_id> applied (duplicate)`.
 - **WC-13. No Orca fan-out from the worker session.** The worker's top-level session never calls `worker-start`, `dispatch` or `task-create`, Orca's low-level dispatch, or `orca-cli` `worktree create --agent` or `agent launch`, at any depth setting. Work it finds that needs another worker is stated in its `worker_done` body; the coordinator decides (section 4).
 - **WC-14. No turn ends between chain steps.** The worker session ends its turn only after `worker_done`, while blocked in the preamble's `ask`, or on `consumer_fenced`. The one exception is a coordinator interrupt that asks for a handoff (the S6 nudge, section 4): the worker writes its handoff file (WC-15), then ends its turn without `worker_done`. When a `Command:` line finishes, the next action in the same turn is the next `Command:` line, or the WC-5 steps after the last one.
-- **WC-19. A worker that needs the owner or the coordinator ends its message with the marker line.** Decision of the owner, 2026-12-02 (issue 980). Any worker session, with or without a Dispatch, that needs a decision, an approval or an answer from the owner or the coordinator ends that message with one line that starts exactly `DECISION NEEDED:` at the beginning of the line, followed by the question (and, for a choice, the options). This is the line the sweep matches; nothing else counts as an ask, so a worker never relies on free text.
+- **WC-19. A worker that needs the owner or the coordinator ends its message with the marker line.** Decision of the owner, 2026-12-02 (issue 980). Any worker session, with or without a Dispatch, that needs a decision, an approval or an answer from the owner or the coordinator must end that message with one line that starts exactly `DECISION NEEDED:` at the start of the line, followed by the question and, for a choice, the options. The launch prompt carries this same sentence word for word, and a test keeps the two equal. This is the line the sweep matches; nothing else counts as an ask, so a worker never relies on free text.
   - Where a Dispatch is bound the worker still asks with the preamble's `ask` (WC-3, WC-14) and puts the same line first in the ask body. The marker adds a second channel; it never replaces `ask`.
   - One id per ask across both channels. The id is built from the worker's own transcript and the worker never types or invents one: `ask1:<session id>:rec:<assistant record uuid>#<n>` for the n-th marker line of a record, and `ask1:<session id>:tu:<tool use id>` for an interactive selection or an `ask` call. An optional `[ask_id=<alias>]` at the end of the marker line is stored as an alias only, never as the id. An ask seen on the Dispatch channel and by polling is one question.
   - A grey suggestion, the startup placeholder and text typed into the prompt are screen state, not asks; they need no marker and never match it. The same words inside a quote, a code fence or a tool result are not a marker.
diff --git a/tests/skills/test_launch_prompt_handoff.py b/tests/skills/test_launch_prompt_handoff.py
index 950967be2..ef8ac107c 100644
--- a/tests/skills/test_launch_prompt_handoff.py
+++ b/tests/skills/test_launch_prompt_handoff.py
@@ -191,6 +191,69 @@ def test_c9_secrets_line_in_every_prompt_equals_the_contract(level, submit, stag
     assert lines[0] == contract[0]
 
 
+# Issue 980: the marker rule of the `common` block. MARKER_SENTENCE is the one sentence
+# that the worker contract (WC-19) and the launch prompt both carry word for word.
+MARKER_SENTENCE = (
+    "end that message with one line that starts exactly `DECISION NEEDED:` at the "
+    "start of the line, followed by the question and, for a choice, the options."
+)
+MARKER_PARAGRAPH_START = "Marker rule: whenever you need a decision"
+
+
+def _check_marker_rule(text: str) -> None:
+    assert text.count(MARKER_SENTENCE) == 1, (
+        "marker sentence is not present exactly once"
+    )
+    paragraphs = [ln for ln in text.splitlines() if ln.startswith("Marker rule:")]
+    assert len(paragraphs) == 1, "expected exactly one Marker rule paragraph"
+    assert paragraphs[0].startswith(MARKER_PARAGRAPH_START)
+    assert MARKER_SENTENCE in paragraphs[0]
+
+
+@pytest.mark.parametrize("stage", STAGES)
+@pytest.mark.parametrize("submit", [False, True])
+@pytest.mark.parametrize("level", LEVELS)
+def test_marker_rule_in_every_prompt_once(level, submit, stage):
+    _check_marker_rule(_render(level, submit, stage))
+    _check_marker_rule(_render(level, submit, stage, round_no=2, prior_prs=(15,)))
+
+
+def test_marker_sentence_in_the_prompt_equals_the_contract():
+    """The contract (WC-19) carries the same sentence as the template, word for word."""
+    contract = CONTRACT.read_text(encoding="utf-8")
+    assert contract.count(MARKER_SENTENCE) == 1
+    template = TEMPLATE.read_text(encoding="utf-8")
+    assert template.count(MARKER_SENTENCE) == 1
+    rendered = _render("worktree", False)
+    for text in (contract, template, rendered):
+        found = re.findall(r"end that message with one line .*? the options\.", text)
+        assert found == [MARKER_SENTENCE]
+
+
+@pytest.mark.parametrize(
+    "mutate",
+    [
+        lambda t: t.replace("DECISION NEEDED:", "DECISION NEEDED"),
+        lambda t: t.replace("starts exactly", "starts with"),
+        lambda t: t.replace("at the start of the line", "somewhere in the message"),
+        lambda t: t.replace(MARKER_SENTENCE, ""),
+    ],
+    ids=["no-colon", "paraphrased-start", "paraphrased-position", "dropped"],
+)
+def test_marker_check_fails_when_the_rule_is_paraphrased_or_dropped(mutate):
+    text = _render("worktree", False)
+    _check_marker_rule(text)
+    with pytest.raises(AssertionError):
+        _check_marker_rule(mutate(text))
+
+
+def test_worktree_wait_line_is_a_marker_line():
+    """The approval wait ends in a marker line, not the old free-text wait phrase."""
+    text = _render("worktree", False)
+    assert "DECISION NEEDED: approve the plan at <path>?" in text
+    assert "Waiting for approval" not in text
+
+
 def test_c9_result_block_still_three_lines():
     text = _render("full", True)
     fence = text.split("Last step", 1)[1].split("```text\n", 1)[1].split("```", 1)[0]
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index fce931fa9..6866c3b9e 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -247,6 +247,39 @@ RULE_PHRASES = {
             "A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall.",
         ],
     ),
+    # Issue 980: the marker rule (worker side), the S14 terminal-ask state (coordinator side)
+    # and the S3 clause that keeps a terminal ask from being handled as a stall.
+    "ask-marker-worker": (
+        "WC-19",
+        [
+            "**WC-19. A worker that needs the owner or the coordinator ends its message with the marker line.**",
+            "must end that message with one line that starts exactly `DECISION NEEDED:` at the start of the line, followed by the question and, for a choice, the options.",
+            "The launch prompt carries this same sentence word for word, and a test keeps the two equal.",
+            "One id per ask across both channels.",
+            "the worker never types or invents one",
+            "An ask seen on the Dispatch channel and by polling is one question.",
+            "A grey suggestion, the startup placeholder and text typed into the prompt are screen state, not asks",
+        ],
+    ),
+    "ask-marker-coordinator": (
+        "| S14 terminal ask |",
+        [
+            "| S14 terminal ask |",
+            "The transcript tail shows a `DECISION NEEDED:` line in the last assistant text",
+            "within the delivery limit of 10 minutes (15 when degraded)",
+            "**Terminal asks (S14).** A worker terminal whose last turn ends in a `DECISION NEEDED:` line (WC-19)",
+            "**Delivery limit: 10 minutes on both channels**",
+            "The coordinator never answers an S14 ask by assumption and never treats it as covered by an earlier grant",
+            "**One ask, one relay.** The ask id is the dedupe key (WC-19).",
+            "**Never an ask:** a grey suggestion, the startup placeholder, text typed into the prompt",
+        ],
+    ),
+    "ask-s3-terminal-ask": (
+        "| S3 idle at prompt |",
+        [
+            "no pending ask (an open S14 terminal ask is a pending ask, so a terminal that waits on the person is never handled as a stall and never nudged)",
+        ],
+    ),
     "liveness-api-error-cap": (
         "| L2 nudge |",
         ["1 per incident, 2 per lineage; a nudge with no turn start still counts"],
@@ -1519,6 +1552,47 @@ def _check_s13_placement(text: str) -> None:
     assert text.count(lines[i + 1]) == 1, "S13 row must occur once in the file"
 
 
+_MARKER = "`DECISION NEEDED:`"
+
+
+def _lines_without_marker(text: str, picks) -> str:
+    """Drop the literal marker from every line that `picks` selects."""
+    return "\n".join(
+        line.replace(_MARKER, "the marker") if picks(line) else line
+        for line in text.splitlines()
+    )
+
+
+@pytest.mark.parametrize(
+    "rule, picks",
+    [
+        (
+            "ask-marker-worker",
+            lambda ln: ln.startswith("- **WC-19.") or "launch prompt carries" in ln,
+        ),
+        ("ask-marker-coordinator", lambda ln: "S14" in ln and _MARKER in ln),
+    ],
+)
+def test_marker_check_fails_when_the_literal_is_dropped_from_a_contract_rule(
+    rule, picks, tmp_path, monkeypatch
+):
+    """Issue 980: dropping `DECISION NEEDED:` from either contract rule fails its pin."""
+    text = _contract()
+    assert _MARKER in "\n".join(ln for ln in text.splitlines() if picks(ln))
+    _check_rule(text, rule)
+    _patched_copy(tmp_path, monkeypatch, _lines_without_marker(text, picks))
+    with pytest.raises(AssertionError):
+        _check_rule(_contract(), rule)
+
+
+def test_s14_row_keeps_s13_last_and_directly_after_s12():
+    """The S14 row sits before S12, so the S13 placement rule still holds."""
+    lines = _contract().splitlines()
+    s14 = next(i for i, ln in enumerate(lines) if ln.startswith("| S14 terminal ask |"))
+    s12 = next(i for i, ln in enumerate(lines) if ln.startswith(_S12_ROW))
+    assert s14 < s12 and lines[s14].count("|") == 4, "S14 must be a three-cell row"
+
+
 def test_s13_placement_ok():
     _check_s13_placement(_contract())
 
```
Codegraph context: index_state fresh, checked_at 2026-12-02T19:06:16Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-980; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents: no symbol changed; the contract and template are Markdown read by the tests in this task and by tests/skills/test_issue_orca_worktree.py (run, all pass).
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
