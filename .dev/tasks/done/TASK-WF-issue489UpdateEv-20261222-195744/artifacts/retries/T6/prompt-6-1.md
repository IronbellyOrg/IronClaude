f359ae19f1a8dc952edaee1a4a8f22140c4713e2
Review one task for spec compliance.

Task brief: Task 6 (T6): Record whether the t4 slot stays in the panel. In the same "Update of 2026-12-22" block of Appendix D of `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`, add a short note headed `t4 slot`. It records that `t4` stays out of the default panel and stays available as a switch (`panel.optional_tiers.t4` in the arm file, or `--with-t4`), as the owner decided in issue 489 on 2026-11-10, and that no new owner decision is claimed. It gives the facts the question asked about: Tier 4 now holds `gpt-6-luna`, `muse-ember-1.1`, `claude-haiku-5-5` and `grok-4.7`; Claude Haiku 5.5, the model that stands in for non-primary slots in mock runs, is now also a real Tier 4 model, so a mock `t4` answer and a live `t4` answer can come from the same model. It states the consequence already required by rule R-POL-3: every run keeps `stand_in` and the resolved model as separate fields, so a Haiku answer at `t4` is never counted as a Luna answer.
T6.AC1: The note says in plain words that `t4` is not in the default panel and is an optional switch, and names both ways to turn it on.
T6.AC2: The note lists the four Tier 4 models and says Haiku 5.5 is both the mock stand-in and a live Tier 4 model.
T6.AC3: The note cites rule R-POL-3 for the separate `stand_in` and resolved-model fields and does not describe a new owner decision.
Global constraints: - The deleted ab5 harness, its `decision.json`, panel template, `tests/test_ab5.py` and the experiment notes are not restored. Commit e866961d8 (2026-12-17) removed them on purpose; they stay readable at `e866961d8^` under `.dev/research/346-review-loop-experiments/`. The dated notes that the issue wants on those records go into the spec, the only place that survives.
- No framework code is written. The `superclaude lab` package from issue 487 does not exist (no `src/superclaude/cli/lab/`), so the `t4` switch and the policy validator stay specified in the spec; this plan adds only a test that guards the spec examples.
- Old text is not rewritten. A statement that was true before issue 488 keeps its words and gets a dated label (date 2026-12-22); only examples that define today's layout (the arm and slot-map blocks) are edited in place.
- Model names come from `src/superclaude/cli/review/data/review-tiers.default.json` (version 1.4.0), never from the issue text: Tier 3 is `glm-5.4` and `qwen4-max`; Tier 2b is `gpt-6.1-terra, glm-5.4, qwen4-max, muse-wonder-1.0`; Tier 4 is `gpt-6-luna, muse-ember-1.1, claude-haiku-5-5, grok-4.7`.
- The implementing session makes no live model call. The probe rows stay `not run: pending coordinator` until the coordinator records real results.
- Fable stays forbidden and Opus 5.5 stays the ceiling. No path under `.claude/` is staged, and nothing under `src/` gains the text `claude-gw-`.
- Deferred to the issue 487 framework and not built here: the map-only change test, the historical-input usability check and the lane map.
- Every task edits the same spec file or adds one test file, so the tasks run in order.
Start sha: f359ae19f1a8dc952edaee1a4a8f22140c4713e2
Diff against the start snapshot: diff --git a/.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md b/.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md
@@ -659,0 +660,2 @@
+
+**t4 slot.** `t4` is not in the default panel and stays available as an optional switch: set `panel.optional_tiers.t4` to true in the arm file, or pass `--with-t4`. This is the owner decision recorded in issue 489 on 2026-11-10; no new owner decision is claimed here. Tier 4 now holds `gpt-6-luna`, `muse-ember-1.1`, `claude-haiku-5-5` and `grok-4.7`. Claude Haiku 5.5, the model that stands in for non-primary slots in mock runs, is now also a real Tier 4 model, so a mock `t4` answer and a live `t4` answer can come from the same model. Rule R-POL-3 already requires every run to keep `stand_in` and the resolved model as separate fields, so a Haiku answer at `t4` is never counted as a Luna answer.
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
