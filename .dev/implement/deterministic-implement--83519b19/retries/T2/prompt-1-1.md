6609b7dddefab5814fada5da08930b48875bbb3a
Review one task for spec compliance.

Task brief: ## Task 2: the skill text (design section 1.4 and 2.5)

In the panel block of `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (section 4.3a): replace rule (h) by the short pointer of design section 1.4 (it must name `--reviewer-id`, `--attempt-id 1` and `--completion`, both stages `dispatched` and `collected`, and that advancing `collected` is refused until every resolved reviewer has an attempt, a failed reviewer being recorded as failed; it must no longer say "before you advance `calibrated`"); remove rule (g) "Run to the end" entirely. Update `tests/cli/reflect/test_panel_engine.py`: the (h) test checks the new wording and the three flags on the manifest command; the (g) test becomes a test that the panel block carries no `(g) Run to the end` rule and still carries (h) and (f). Run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- AC1: the panel block contains `**(h) Record every attempt.**` with the pointer wording and does not contain `before you advance` and `calibrated` together in that rule.
- AC2: the panel block does not contain `Run to the end`, and the legacy and shadow part of `SKILL.md` is byte-identical to before (the shadow-confinement test passes).
- AC3: `uv run pytest tests/cli/reflect tests/review tests/skills/test_codegraph_adoption.py tests/unit/test_cli_install.py` passes, `make lint`, `uv run ruff format --check tests/cli/reflect/test_panel_engine.py tests/review/test_review_manifest.py src/superclaude/cli/review/manifest.py` and `make verify-sync` pass.
Global constraints: - Contract 1.9.0 and the stable contract fields are unchanged; the default engine stays `legacy`.
- Shadow and legacy manifests must behave exactly as before.
- `SKILL.md` may change only inside section 4.3a (the shadow-confinement test enforces it).
- Only these files may change: `src/superclaude/cli/review/manifest.py`, `tests/review/test_review_manifest.py`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, `tests/cli/reflect/test_panel_engine.py`, and new files under `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/`.
Start sha: 6609b7dddefab5814fada5da08930b48875bbb3a
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-reflect-protocol/SKILL.md b/src/superclaude/skills/sc-reflect-protocol/SKILL.md
index c42241746..7907ab070 100644
--- a/src/superclaude/skills/sc-reflect-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-reflect-protocol/SKILL.md
@@ -365,8 +365,7 @@ The panel is a Tier 2 mechanism and is called only after the **final** tier is 2
 - **(d) Briefs and calibrator.** The briefs are the legacy briefs plus the findings-block instruction line of `refs/reviewer-spec.md` (added when the effective engine is `shadow` or `panel`). The calibrator brief carries the one line of shadow step 5, which is not repeated here.
 - **(e) Fallback.** A cell the panel cannot serve (gateway, a null `launch`, an unmapped model, a broken check of (a)) runs the legacy rotation, records `t2_engine_effective: legacy` and `panel_fallback_reason`, and the run continues as legacy.
 - **(f) Unchanged tail.** Shadow steps 7 to 10 (debate, evidence validator, identity, publish) apply as written: `<output>/adversarial/merged-verdict.yaml` is still written, no top-level contract key is added, and `contract_version` stays 1.9.0.
-- **(g) Run to the end.** A headless session ends when a turn ends. Under `panel`, never end a turn and never write a status message while a child agent (a reviewer, a calibrator, the debate's advocates or its merge agent) has not reported: wait for it inside the same turn. After the `debated` stage go straight on to Wave 5 and the stages `validated` and `published` in the same turn. The run is finished only when `REPORT.md`, `return-contract.yaml` and the `published` stage exist; the Wave 4 halt rule of EV-1 is unchanged.
-- **(h) Record every attempt.** A bare `--stage` advance records no attempt. For each reviewer kept, take its `reviewer_id` from `panel/resolution.json` and run `superclaude review manifest advance --out <output> --stage dispatched --reviewer-id <reviewer_id> --attempt-id 1 --completion complete` (after it is launched) and the same call with `--stage collected` (after its card is back), and only then advance the stage itself. Before you advance `calibrated`, read `reviewers_complete` in `panel/manifest.json`: it must equal the number of reviewers kept, and a lower value means attempts were skipped and must be recorded first.
+- **(h) Record every attempt.** For each reviewer kept, record its attempt with `--reviewer-id` (the `reviewer_id` of `panel/resolution.json`), `--attempt-id 1` and `--completion`, for the `dispatched` stage and again for the `collected` stage (`--completion failed` for a reviewer that failed); advancing `collected` is refused until every resolved reviewer has a `collected` attempt, and the error names the command to run.
 
 ### 4.5 Wave 5 — Detailed step addition
 
diff --git a/tests/cli/reflect/test_panel_engine.py b/tests/cli/reflect/test_panel_engine.py
index c651aad5c..f7ebead6c 100644
--- a/tests/cli/reflect/test_panel_engine.py
+++ b/tests/cli/reflect/test_panel_engine.py
@@ -235,30 +235,29 @@ def test_a_two_reviewer_wonsol_run_needs_only_the_two_cards_the_call_names(tmp_p
     )
 
 
-def test_the_panel_block_tells_a_headless_run_not_to_end_a_turn_early():
+def test_the_panel_block_has_no_headless_only_workaround():
     block = panel_block()
-    assert "**(g) Run to the end.**" in block
-    assert (
-        "never end a turn and never write a status message while a child agent" in block
-    )
-    assert (
-        "`REPORT.md`, `return-contract.yaml` and the `published` stage exist" in block
-    )
-    assert "the Wave 4 halt rule of EV-1 is unchanged" in block
-    legacy_part = text()[: text().index("**Panel-mode steps")]
-    assert (
-        "Run to the end" not in legacy_part
-    )  # the legacy and shadow text stay as they were
+    # the early stop of a headless run is handled by the harness (wait ceiling and Stop hook), not by prose
+    assert "Run to the end" not in text()
+    assert "never end a turn" not in block
+    assert "**(f) Unchanged tail.**" in block
+    assert "**(h) Record every attempt.**" in block
 
 
-def test_the_panel_block_tells_the_orchestrator_to_record_every_attempt():
+def test_the_panel_block_points_at_the_attempt_gate_of_the_manifest():
     block = panel_block()
     assert "**(h) Record every attempt.**" in block
-    assert "A bare `--stage` advance records no attempt." in block
-    assert "--reviewer-id <reviewer_id> --attempt-id 1 --completion complete" in block
-    assert "--stage dispatched --reviewer-id" in block
-    assert "`--stage collected`" in block
-    assert "`reviewers_complete` in `panel/manifest.json`" in block
+    for word in (
+        "`--reviewer-id`",
+        "`--attempt-id 1`",
+        "`--completion`",
+        "`dispatched` stage",
+        "`collected` stage",
+        "advancing `collected` is refused until every resolved reviewer has a `collected` attempt",
+    ):
+        assert word in block, word
+    # the old rule told the model to check after `calibrated`, which is too late to record an attempt
+    assert "advance `calibrated`" not in block
     # the flags it names exist on the manifest command
     res = CliRunner().invoke(main, ["review", "manifest", "advance", "--help"])
     for flag in ("--reviewer-id", "--attempt-id", "--completion"):


Codegraph context
index_state: fresh
checked_at: 2026-12-02T17:45Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1007
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1007
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed text is skill prose (panel block of section 4.3a) and its wording test; no code symbol changed signature. The synced copy under .claude/skills is generated by make sync-dev and is not part of the diff.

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
