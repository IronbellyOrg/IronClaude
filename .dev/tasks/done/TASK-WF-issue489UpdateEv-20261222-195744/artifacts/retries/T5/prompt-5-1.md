cbd74c261a3cdabdf3db8b3c158beaf061c04a6b
Review one task for spec compliance.

Task brief: Task 5 (T5): Add the dated record-status note and the deployed model order to Appendix D. Append to "Appendix D. Tier layout changes tracked outside this spec" of `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md` a dated block (heading text `Update of 2026-12-22`) after the existing bullets, leaving those bullets unchanged. The block holds three items. First, the status of the experiment records: `p18/ab5/harness.py`, `p18/ab5/decision.json`, `p18/ab5/frozen/review-panel.ab5.json`, `p18/ab5/READY.md`, `p18/ab5/tests/test_ab5.py`, `p17/LEDGER-RESULTS.md`, `p18/debate/BRIEF.md` and `p18/seams/DESIGN-AB6.md` (all under `.dev/research/346-review-loop-experiments/`) were deleted from the tree by commit e866961d8 on 2026-12-17, were added by commit ec259f1b7 (pull request 500), and are readable at `e866961d8^`; the results in them keep the labels of their time (panel `t1b, t2, t3, t4`, one reviewer each, where `tier3` meant the Tier 3 of before #488 with Terra first) and are not relabeled; the settled panel is the separately versioned definition in B3.2. Second, a table `| tier | models in order |` with one row for each of `tier1b`, `tier2`, `tier2b`, `tier3` and `tier4`, copied from `src/superclaude/cli/review/data/review-tiers.default.json` (version 1.4.0, checked 2026-12-22), with the sentence that the file is the authority and the table is a dated copy. Third, a note that the model names in the 2026-11-10 bullets (GLM 5.3, Qwen 3.8, Grok 4.7 in Tier 3) were changed by pull request 947 (2026-11-30); the note says in so many words that the four bullets dated 2026-11-10 above are text "before #488" (they name Terra as "today's Tier 3") and are history.
T5.AC1: The block lists all eight old record paths and states that they are recoverable at `e866961d8^`, and says the old results are not relabeled.
T5.AC2: The table has exactly five rows and each row's model list matches the list in `review-tiers.default.json` for that tier, in the same order (the test of Task 8 compares them).
T5.AC3: The four existing Appendix D bullets dated 2026-11-10 are unchanged; the new block comes after them and labels them as text "before #488", so no sentence of the spec puts Terra at `tier3` without that dated label.
Global constraints: - The deleted ab5 harness, its `decision.json`, panel template, `tests/test_ab5.py` and the experiment notes are not restored. Commit e866961d8 (2026-12-17) removed them on purpose; they stay readable at `e866961d8^` under `.dev/research/346-review-loop-experiments/`. The dated notes that the issue wants on those records go into the spec, the only place that survives.
- No framework code is written. The `superclaude lab` package from issue 487 does not exist (no `src/superclaude/cli/lab/`), so the `t4` switch and the policy validator stay specified in the spec; this plan adds only a test that guards the spec examples.
- Old text is not rewritten. A statement that was true before issue 488 keeps its words and gets a dated label (date 2026-12-22); only examples that define today's layout (the arm and slot-map blocks) are edited in place.
- Model names come from `src/superclaude/cli/review/data/review-tiers.default.json` (version 1.4.0), never from the issue text: Tier 3 is `glm-5.4` and `qwen4-max`; Tier 2b is `gpt-6.1-terra, glm-5.4, qwen4-max, muse-wonder-1.0`; Tier 4 is `gpt-6-luna, muse-ember-1.1, claude-haiku-5-5, grok-4.7`.
- The implementing session makes no live model call. The probe rows stay `not run: pending coordinator` until the coordinator records real results.
- Fable stays forbidden and Opus 5.5 stays the ceiling. No path under `.claude/` is staged, and nothing under `src/` gains the text `claude-gw-`.
- Deferred to the issue 487 framework and not built here: the map-only change test, the historical-input usability check and the lane map.
- Every task edits the same spec file or adds one test file, so the tasks run in order.
Start sha: cbd74c261a3cdabdf3db8b3c158beaf061c04a6b
Diff against the start snapshot: diff --git a/.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md b/.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md
@@ -643,0 +644,16 @@
+
+### Update of 2026-12-22
+
+**Status of the experiment records.** The four bullets above dated 2026-11-10 are text "before #488" (they name Terra as "today's Tier 3") and are history. The files `p18/ab5/harness.py`, `p18/ab5/decision.json`, `p18/ab5/frozen/review-panel.ab5.json`, `p18/ab5/READY.md`, `p18/ab5/tests/test_ab5.py`, `p17/LEDGER-RESULTS.md`, `p18/debate/BRIEF.md` and `p18/seams/DESIGN-AB6.md` (all under `.dev/research/346-review-loop-experiments/`) were deleted from the tree by commit e866961d8 on 2026-12-17, were added by commit ec259f1b7 (pull request 500), and are readable at `e866961d8^`. The results in them keep the labels of their time (panel `t1b, t2, t3, t4`, one reviewer each, where `tier3` meant the Tier 3 of before #488 with Terra first) and are not relabeled; the settled panel is the separately versioned definition in B3.2.
+
+**Deployed model order.** Copied from version 1.4.0 of `src/superclaude/cli/review/data/review-tiers.default.json` (checked 2026-12-22). The file is the authority; this table is a dated copy.
+
+| tier | models in order |
+|---|---|
+| tier1b | claude-sonnet-5-5, gpt-6.1-sol, muse-wonder-full-1.0 |
+| tier2 | gpt-6.1-sol, glm-5.4, grok-4.7, qwen4-max, muse-wonder-1.0, muse-spark-1.3 |
+| tier2b | gpt-6.1-terra, glm-5.4, qwen4-max, muse-wonder-1.0 |
+| tier3 | glm-5.4, qwen4-max |
+| tier4 | gpt-6-luna, muse-ember-1.1, claude-haiku-5-5, grok-4.7 |
+
+**Names changed since 2026-11-10.** The model names in the bullets dated 2026-11-10 (GLM 5.3, Qwen 3.8, Grok 4.7 in Tier 3) were changed by pull request 947 (2026-11-30); those four bullets are text "before #488" and are history.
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
