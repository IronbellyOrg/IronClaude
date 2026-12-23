fe5104c8f5b484b6430cbc27a18bc25d8df15dc4
Review one task for spec compliance.

Task brief: Task 2 (T2): Update the slot map in section B3.3 and the policy sentence in section B5 of `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`. In section "B3.3 Slot map" edit the `env: mock` YAML block and the paragraph under it. In the block set `tier3` to `live_model: glm-5.4` (was `glm-5.3`) and `tier4` to `live_model: gpt-6-luna` with a comment that Tier 4 holds four models today and the answering model is recorded per run. Keep `tier1b`, `tier2` and `tier2b` and the `policy:` line (`forbidden: [fable, tier0], ceiling: opus-5.5, opus_roles_allowed: []`) as they are, since that policy line covers every alias in the map. In the paragraph below the block, keep the existing sentences, except that the parenthetical "Tier 3 leads with GLM 5.3" is edited in place to "Tier 3 leads with GLM 5.4" (R2:F2: it gets no before-#488 label, because that sentence says post-#488 layout), and append: `live_model` is the model the tier leads with in the deployed data file `src/superclaude/cli/review/data/review-tiers.default.json` (checked 2026-12-22), not proof of what answers; the answering model is recorded per run from the proxy log or transcript (the rule of the open question that quotes the issue 392 record). Also append a dated note to the sentence that begins "Until #488 is deployed the experiments use the earlier layout": issue 488 was deployed (pull request 493, merged 2026-11-11), and as of 2026-12-22 the layout `t1b, t2, t3, t4` is history. In section "B5. Models, slots and policy", add one sentence to R-POL-1: tier ids are data and may carry letters (`tier2b`, slot `t2b`, environment names `T2bModel01` to `T2bModel04` in `src/superclaude/skills/ccsession-tag/ccsession-models.json`), so no validator or parser may assume a tier id is only digits.
T2.AC1: The B3.3 block names `glm-5.4` for `tier3`, no longer contains `glm-5.3`, and its `tier4` `live_model` is a name that appears in Tier 4's model list in `review-tiers.default.json`.
T2.AC2: The paragraph under the block says `live_model` is the expected lead model and that the answering model is recorded per run; the sentence about the earlier layout carries a dated note naming pull request 493 and 2026-12-22.
T2.AC3: The `policy:` line still forbids `fable` and `tier0` and keeps the `opus-5.5` ceiling with `opus_roles_allowed: []`, so the settled panel aliases `tier1b, tier2, tier2b, tier3` and the optional `tier4` all fall under the same rejection of Fable and of anything above the Opus ceiling.
T2.AC4: R-POL-1 in B5 states that tier ids may carry letters and must not be parsed as digits.
T2.AC5: The B3.3 closing paragraph reads "Tier 3 leads with GLM 5.4", carries no before-#488 label on that sentence, and no `GLM 5.3` is left in section B3.3 (R2:F2).
Global constraints: - The deleted ab5 harness, its `decision.json`, panel template, `tests/test_ab5.py` and the experiment notes are not restored. Commit e866961d8 (2026-12-17) removed them on purpose; they stay readable at `e866961d8^` under `.dev/research/346-review-loop-experiments/`. The dated notes that the issue wants on those records go into the spec, the only place that survives.
- No framework code is written. The `superclaude lab` package from issue 487 does not exist (no `src/superclaude/cli/lab/`), so the `t4` switch and the policy validator stay specified in the spec; this plan adds only a test that guards the spec examples.
- Old text is not rewritten. A statement that was true before issue 488 keeps its words and gets a dated label (date 2026-12-22); only examples that define today's layout (the arm and slot-map blocks) are edited in place.
- Model names come from `src/superclaude/cli/review/data/review-tiers.default.json` (version 1.4.0), never from the issue text: Tier 3 is `glm-5.4` and `qwen4-max`; Tier 2b is `gpt-6.1-terra, glm-5.4, qwen4-max, muse-wonder-1.0`; Tier 4 is `gpt-6-luna, muse-ember-1.1, claude-haiku-5-5, grok-4.7`.
- The implementing session makes no live model call. The probe rows stay `not run: pending coordinator` until the coordinator records real results.
- Fable stays forbidden and Opus 5.5 stays the ceiling. No path under `.claude/` is staged, and nothing under `src/` gains the text `claude-gw-`.
- Deferred to the issue 487 framework and not built here: the map-only change test, the historical-input usability check and the lane map.
- Every task edits the same spec file or adds one test file, so the tasks run in order.
Start sha: fe5104c8f5b484b6430cbc27a18bc25d8df15dc4
Diff against the start snapshot: diff --git a/.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md b/.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md
@@ -202,10 +202,10 @@ slots:
-  tier3:   {alias: "claude-gw-tier3[1m]",  model: claude-haiku-5-5,  stand_in: true, live_model: glm-5.3}
-  tier4:   {alias: "claude-gw-tier4[1m]",  model: claude-haiku-5-5,  stand_in: true, live_model: "gpt-6-luna|claude-haiku-5-5"}   # used only when the arm's panel enables t4
+  tier3:   {alias: "claude-gw-tier3[1m]",  model: claude-haiku-5-5,  stand_in: true, live_model: glm-5.4}
+  tier4:   {alias: "claude-gw-tier4[1m]",  model: claude-haiku-5-5,  stand_in: true, live_model: gpt-6-luna}   # used only when the arm's panel enables t4; Tier 4 holds four models today, the answering model is recorded per run
 ```
-A `live.yaml` differs only in `model`/`stand_in`. Every run record stores alias, resolved model and `stand_in`. This is the post-#488 layout (Tier 2b exists; Tier 3 leads with GLM 5.3); owner decisions recorded in #489: the panel is `t1b, t2, t2b, t3` and the `t4` reviewer is off by default but must be switchable through the panel block of the arm file or `--with-t4`, with a test that toggling it changes only panel membership and lane labels. Until #488 is deployed the experiments use the earlier layout (`t1b, t2, t3, t4`, one Sonnet and three Haiku stand-ins).
+A `live.yaml` differs only in `model`/`stand_in`. Every run record stores alias, resolved model and `stand_in`. This is the post-#488 layout (Tier 2b exists; Tier 3 leads with GLM 5.4); owner decisions recorded in #489: the panel is `t1b, t2, t2b, t3` and the `t4` reviewer is off by default but must be switchable through the panel block of the arm file or `--with-t4`, with a test that toggling it changes only panel membership and lane labels. Until #488 is deployed the experiments use the earlier layout (`t1b, t2, t3, t4`, one Sonnet and three Haiku stand-ins). Dated note (2026-12-22): issue 488 was deployed (pull request 493, merged 2026-11-11), and as of 2026-12-22 the layout `t1b, t2, t3, t4` is history. `live_model` is the model the tier leads with in the deployed data file `src/superclaude/cli/review/data/review-tiers.default.json` (checked 2026-12-22), not proof of what answers; the answering model is recorded per run from the proxy log or transcript (the rule of the open question that quotes the issue 392 record).
@@ -252,3 +252,3 @@ (section B5)
-- **R-POL-1** The slot map is validated at config time against a policy file: forbidden models/tiers (Fable, Tier 0), ceiling (Opus 5.5), and `opus_roles_allowed` (empty by default). A violating arm or map fails validation before any run; a test asserts no step can resolve above the ceiling.
+- **R-POL-1** The slot map is validated at config time against a policy file: forbidden models/tiers (Fable, Tier 0), ceiling (Opus 5.5), and `opus_roles_allowed` (empty by default). A violating arm or map fails validation before any run; a test asserts no step can resolve above the ceiling. Tier ids are data and may carry letters (`tier2b`, slot `t2b`, environment names `T2bModel01` to `T2bModel04` in `src/superclaude/skills/ccsession-tag/ccsession-models.json`), so no validator or parser may assume a tier id is only digits.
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
