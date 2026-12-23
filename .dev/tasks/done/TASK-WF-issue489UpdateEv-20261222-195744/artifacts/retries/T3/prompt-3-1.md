083b5356197f4af2fd9f8cf1ee0efa163d54e690
Review one task for spec compliance.

Task brief: Task 3 (T3): Label the old tier mapping in sections A4, A5, B1 and B17. Edit these four places in `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`. In section A4 the bullet "Model tier table" ends with the gateway aliases `claude-gw-tier1a|1b|2|3|4[1m]`: add `2b` to that list. In section A5 the bullet "Panel mock vs live" says `tier3`=GPT-6.1 Terra (likely GLM-5.3) and `tier4`=GPT-6 Luna: keep that sentence but wrap it in an explicit label "before #488 (text of 2026-11-10)", and add after it the mapping as deployed (checked 2026-12-22): `tier1b`=Sonnet 5.5, `tier2`=GPT-6.1 Sol, `tier2b`=GPT-6.1 Terra, `tier3`=GLM 5.4 with Qwen 4 Max second, `tier4` off by default and leading with GPT-6 Luna; keep "Going live must be a one-map change." In section B1 the "Slot" definition lists `t1b`, `t2`, `t3`, `t4`: add `t2b` and say `t4` is optional. In the B17 phase table, the P5 exit criterion reads "a live panel with tier2/3/4 models completes a run": change it to name tier2, tier2b and tier3 models (tier4 when its switch is on). Scope: this task owns exactly those four places; the open question in B19 question 3 and the Appendix D bullets are the subjects of Task 4 and Task 5, which run after this task.
T3.AC1: A search of the spec for `Terra` finds no sentence that puts Terra at `tier3` without the label "before #488" and a date, among the places this task edits (A4, A5, B1, B17).
T3.AC2: The A5 bullet shows both the labelled 2026-11-10 mapping and the mapping as deployed, with `tier2b` leading with GPT-6.1 Terra.
T3.AC3: The A4 alias list, the B1 slot definition and the B17 P5 exit criterion each name the new tiers, and the B17 row still reads as one table row.
Global constraints: - The deleted ab5 harness, its `decision.json`, panel template, `tests/test_ab5.py` and the experiment notes are not restored. Commit e866961d8 (2026-12-17) removed them on purpose; they stay readable at `e866961d8^` under `.dev/research/346-review-loop-experiments/`. The dated notes that the issue wants on those records go into the spec, the only place that survives.
- No framework code is written. The `superclaude lab` package from issue 487 does not exist (no `src/superclaude/cli/lab/`), so the `t4` switch and the policy validator stay specified in the spec; this plan adds only a test that guards the spec examples.
- Old text is not rewritten. A statement that was true before issue 488 keeps its words and gets a dated label (date 2026-12-22); only examples that define today's layout (the arm and slot-map blocks) are edited in place.
- Model names come from `src/superclaude/cli/review/data/review-tiers.default.json` (version 1.4.0), never from the issue text: Tier 3 is `glm-5.4` and `qwen4-max`; Tier 2b is `gpt-6.1-terra, glm-5.4, qwen4-max, muse-wonder-1.0`; Tier 4 is `gpt-6-luna, muse-ember-1.1, claude-haiku-5-5, grok-4.7`.
- The implementing session makes no live model call. The probe rows stay `not run: pending coordinator` until the coordinator records real results.
- Fable stays forbidden and Opus 5.5 stays the ceiling. No path under `.claude/` is staged, and nothing under `src/` gains the text `claude-gw-`.
- Deferred to the issue 487 framework and not built here: the map-only change test, the historical-input usability check and the lane map.
- Every task edits the same spec file or adds one test file, so the tasks run in order.
Start sha: 083b5356197f4af2fd9f8cf1ee0efa163d54e690
Diff against the start snapshot: diff --git a/.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md b/.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md
@@ -81 +81 @@
-- Model tier table `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` and `ccsession-models.json`; gateway aliases `claude-gw-tier1a|1b|2|3|4[1m]`.
+- Model tier table `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` and `ccsession-models.json`; gateway aliases `claude-gw-tier1a|1b|2|2b|3|4[1m]`.
@@ -97 +97 @@
-- **Panel mock vs live:** current runs use Haiku stand-ins for non-primary slots; live maps `claude-gw-tier1b[1m]`=Sonnet 5.5, `tier2`=GPT-6.1 Sol, `tier3`=GPT-6.1 Terra (likely GLM-5.3), `tier4`=GPT-6 Luna. Going live must be a one-map change.
+- **Panel mock vs live:** current runs use Haiku stand-ins for non-primary slots; live maps, before #488 (text of 2026-11-10): `claude-gw-tier1b[1m]`=Sonnet 5.5, `tier2`=GPT-6.1 Sol, `tier3`=GPT-6.1 Terra (likely GLM-5.3), `tier4`=GPT-6 Luna; as deployed (checked 2026-12-22): `tier1b`=Sonnet 5.5, `tier2`=GPT-6.1 Sol, `tier2b`=GPT-6.1 Terra, `tier3`=GLM 5.4 with Qwen 4 Max second, `tier4` off by default and leading with GPT-6 Luna. Going live must be a one-map change.
@@ -111 +111 @@
-- **Slot**: a named model position (`t1b`, `t2`, `t3`, `t4`, `primary`, `judge`, ...) resolved through an alias map to a concrete model; may be a *stand-in* in mock mode.
+- **Slot**: a named model position (`t1b`, `t2`, `t2b`, `t3`, `t4` (optional), `primary`, `judge`, ...) resolved through an alias map to a concrete model; may be a *stand-in* in mock mode.
@@ -405 +405 @@
-| P5 | Gateway backend for non-Claude slots (inline-context mode) via swarm transport; live slot map | `cli/swarm/transports`, `workflow_vs_task_builder` slots | a live panel with tier2/3/4 models completes a run; privacy gates enforced |
+| P5 | Gateway backend for non-Claude slots (inline-context mode) via swarm transport; live slot map | `cli/swarm/transports`, `workflow_vs_task_builder` slots | a live panel with tier2, tier2b and tier3 models (tier4 when its switch is on) completes a run; privacy gates enforced |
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
