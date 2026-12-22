21e5737db8c1dc22f4f0a68fd12e21339fa4a398
Review one task for spec compliance.

Task brief: Task 7 (T7): Add the five-alias live probe record to Appendix D. In the "Update of 2026-12-22" block of Appendix D of `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`, add a subsection `Live probe record (after #488)`. It holds a table with the columns `requested alias | return code | shim log line | answering model | date | status` and one row for each of `claude-gw-tier1b`, `claude-gw-tier2`, `claude-gw-tier2b`, `claude-gw-tier3` and `claude-gw-tier4`. Every row has status `not run: pending coordinator` unless a real result exists; the implementing session runs no model call and invents no result. The `claude-gw-tier2` row quotes the earlier record as history, labelled "before #488": run of 2026-11-09 for issue 392, return code 0, shim line `TIER tier2: T2Model01 -> gpt-6.1-sol`, answering model `gpt-6.1-sol`, with the evidence files `.dev/issues/392/e2e/live-final-tier-summary.json` and `.dev/issues/392/e2e/live-final-proxy.log`. Under the table describe how the coordinator fills the rows, in the style of the issue 392 record: ask the model for a one-word answer through `claude --bare -p ... --model <alias>`, record the process return code, and copy the answering model from the proxy log line `TIER <tier>: <slot> -> <model>`, never from the alias; a failure or a mismatch is recorded as seen. Add two open lines: whether Tier 2b works through the `claude` binary, and whether the swarm `openai_compat` transport is needed for it.
T7.AC1: The table has exactly five rows for the five aliases named in the issue, each with a status, and none claims a result that was not observed. The rows are delivered as not-run records, so the live probe requirement stays open for the coordinator (R2:F5).
T7.AC2: The `claude-gw-tier2` row keeps the issue 392 result labelled as before #488 and cites the two evidence files, and the post-488 status of that row is still `not run: pending coordinator`.
T7.AC3: The subsection says which log line to copy the answering model from and that the alias is never trusted, and it lists the Tier 2b binary-route and swarm-transport questions as open.
T7.AC4: No live model call is made by this task, and the final report of the implementing session says that the probe results are still to be recorded by the coordinator.
Global constraints: - The deleted ab5 harness, its `decision.json`, panel template, `tests/test_ab5.py` and the experiment notes are not restored. Commit e866961d8 (2026-12-17) removed them on purpose; they stay readable at `e866961d8^` under `.dev/research/346-review-loop-experiments/`. The dated notes that the issue wants on those records go into the spec, the only place that survives.
- No framework code is written. The `superclaude lab` package from issue 487 does not exist (no `src/superclaude/cli/lab/`), so the `t4` switch and the policy validator stay specified in the spec; this plan adds only a test that guards the spec examples.
- Old text is not rewritten. A statement that was true before issue 488 keeps its words and gets a dated label (date 2026-12-22); only examples that define today's layout (the arm and slot-map blocks) are edited in place.
- Model names come from `src/superclaude/cli/review/data/review-tiers.default.json` (version 1.4.0), never from the issue text: Tier 3 is `glm-5.4` and `qwen4-max`; Tier 2b is `gpt-6.1-terra, glm-5.4, qwen4-max, muse-wonder-1.0`; Tier 4 is `gpt-6-luna, muse-ember-1.1, claude-haiku-5-5, grok-4.7`.
- The implementing session makes no live model call. The probe rows stay `not run: pending coordinator` until the coordinator records real results.
- Fable stays forbidden and Opus 5.5 stays the ceiling. No path under `.claude/` is staged, and nothing under `src/` gains the text `claude-gw-`.
- Deferred to the issue 487 framework and not built here: the map-only change test, the historical-input usability check and the lane map.
- Every task edits the same spec file or adds one test file, so the tasks run in order.
Start sha: 21e5737db8c1dc22f4f0a68fd12e21339fa4a398
Diff against the start snapshot: diff --git a/.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md b/.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md
@@ -661,0 +662,18 @@
+
+**Live probe record (after #488).** One row per alias. Every row has the status `not run: pending coordinator` until a real result exists; the implementing session runs no model call and invents no result.
+
+| requested alias | return code | shim log line | answering model | date | status |
+|---|---|---|---|---|---|
+| claude-gw-tier1b | none | none | none | none | not run: pending coordinator |
+| claude-gw-tier2 | 0 (before #488) | `TIER tier2: T2Model01 -> gpt-6.1-sol` (before #488) | gpt-6.1-sol (before #488) | 2026-11-09 (before #488, issue 392 run) | not run: pending coordinator (after #488) |
+| claude-gw-tier2b | none | none | none | none | not run: pending coordinator |
+| claude-gw-tier3 | none | none | none | none | not run: pending coordinator |
+| claude-gw-tier4 | none | none | none | none | not run: pending coordinator |
+
+The values in the `claude-gw-tier2` row marked "before #488" are the history of the issue 392 run; their evidence files are `.dev/issues/392/e2e/live-final-tier-summary.json` and `.dev/issues/392/e2e/live-final-proxy.log`. They are not a result after #488.
+
+How the coordinator fills the rows, in the style of the issue 392 record: ask the model for a one-word answer through `claude --bare -p ... --model <alias>`, record the process return code, and copy the answering model from the proxy log line `TIER <tier>: <slot> -> <model>`, never from the alias; a failure or a mismatch is recorded as seen.
+
+Open: whether Tier 2b works through the `claude` binary. Open: whether the swarm `openai_compat` transport is needed for Tier 2b.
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
