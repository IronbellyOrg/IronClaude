c78350a699440ab47a1cb64ba15573023ddbdc71
Review one task for spec compliance.

Task brief: Task 1 (T1): Update the arm example in section B3.2 to the settled panel. Edit the `ab5-full` arm block in section "B3.2 Arm" of `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md` (the YAML block that holds `slots:`, `steps:` and the `panel:` block with `tiers: [t1b, t2, t2b, t3]`). Add `t2b: tier2b` to `slots:`, add a review step `R1.t2b` (slot `t2b`, prompt `first-review@5`, after `lint1`) between `R1.t2` and `R1.t3`, and make the `R1.t4` step conditional with a `when:` expression that reads the panel switch (`panel.optional_tiers.t4`), using the same `when:` mechanism as the `V2` and `R3` steps in that block. Keep `t4: tier4` in `slots:` so the switch has a slot to use. Leave `M1`'s `after: [R1.*]` as it is.
T1.AC1: The B3.2 block lists a `slots` entry and an `R1.<tier>` review step for each of `t1b`, `t2`, `t2b` and `t3`, and the `panel.tiers` list is exactly `[t1b, t2, t2b, t3]`.
T1.AC2: The `R1.t4` step carries a `when:` condition on the panel switch and the block still says `optional_tiers: {t4: false}`, so with the default panel no `t4` reviewer runs.
T1.AC3: The block still parses as YAML (checked by the test of Task 8, which reads this block).
T1.AC4: The experiment pre-registration example in "B3.4" that asks about "the 4-tier panel (ab5)" is left as written, because it describes the historical ab5 experiment.
Global constraints: - The deleted ab5 harness, its `decision.json`, panel template, `tests/test_ab5.py` and the experiment notes are not restored. Commit e866961d8 (2026-12-17) removed them on purpose; they stay readable at `e866961d8^` under `.dev/research/346-review-loop-experiments/`. The dated notes that the issue wants on those records go into the spec, the only place that survives.
- No framework code is written. The `superclaude lab` package from issue 487 does not exist (no `src/superclaude/cli/lab/`), so the `t4` switch and the policy validator stay specified in the spec; this plan adds only a test that guards the spec examples.
- Old text is not rewritten. A statement that was true before issue 488 keeps its words and gets a dated label (date 2026-12-22); only examples that define today's layout (the arm and slot-map blocks) are edited in place.
- Model names come from `src/superclaude/cli/review/data/review-tiers.default.json` (version 1.4.0), never from the issue text: Tier 3 is `glm-5.4` and `qwen4-max`; Tier 2b is `gpt-6.1-terra, glm-5.4, qwen4-max, muse-wonder-1.0`; Tier 4 is `gpt-6-luna, muse-ember-1.1, claude-haiku-5-5, grok-4.7`.
- The implementing session makes no live model call. The probe rows stay `not run: pending coordinator` until the coordinator records real results.
- Fable stays forbidden and Opus 5.5 stays the ceiling. No path under `.claude/` is staged, and nothing under `src/` gains the text `claude-gw-`.
- Deferred to the issue 487 framework and not built here: the map-only change test, the historical-input usability check and the lane map.
- Every task edits the same spec file or adds one test file, so the tasks run in order.
Start sha: c78350a699440ab47a1cb64ba15573023ddbdc71
Diff against the start snapshot: diff --git a/.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md b/.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md
@@ -170,14 +170,16 @@ slots:                                  # mock/live mapping lives in the slot map, not here
   primary: sonnet-5.5
   t1b: tier1b
   t2:  tier2
+  t2b: tier2b
   t3:  tier3
-  t4:  tier4
+  t4:  tier4                            # used only when panel.optional_tiers.t4 is true
 steps:
   - {id: lint1,  kind: code,    uses: lint}
   - {id: R1.t1b, kind: review,  slot: t1b, prompt: first-review@5, extra: ac_sweep, after: [lint1]}
   - {id: R1.t2,  kind: review,  slot: t2,  prompt: first-review@5, after: [lint1]}
+  - {id: R1.t2b, kind: review,  slot: t2b, prompt: first-review@5, after: [lint1]}
   - {id: R1.t3,  kind: review,  slot: t3,  prompt: first-review@5, after: [lint1]}
-  - {id: R1.t4,  kind: review,  slot: t4,  prompt: first-review@5, after: [lint1]}
+  - {id: R1.t4,  kind: review,  slot: t4,  prompt: first-review@5, when: "panel.optional_tiers.t4", after: [lint1]}
   - {id: M1,     kind: code,    uses: ledger.merge, after: [R1.*]}
   - {id: ADJ,    kind: judge,   slot: primary, after: [M1]}
   - {id: VF1,    kind: verify,  slot: primary, after: [M1]}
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
