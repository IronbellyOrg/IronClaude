7baac03fd24b177aebf3e1003c5f8550b5446057
Review one task for spec compliance.

Task brief: Task 4 (T4): Update the open question about the claude-binary route (section B19, question 3). In section "B19. Open questions" of `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`, question 3 ("Which backend carries live non-Anthropic slots first") ends with "Not yet confirmed: tier3 (Terra or GLM-5.3), tier4 (Luna), tier1b." Keep the issue 392 evidence (run of 2026-11-09, shim line `TIER tier2: T2Model01 -> gpt-6.1-sol`, answering model `gpt-6.1-sol`) and the sentence that the alias mapping is environment configuration, as written. Replace only the stale "Not yet confirmed" clause by a dated note (2026-12-22) that says: after issue 488 Terra is at `tier2b` and `tier3` is GLM 5.4 and Qwen 4 Max; no probe of `tier1b`, `tier2b`, `tier3` or `tier4` after issue 488 is recorded yet; the five-alias probe record is in Appendix D. Do not state any of these as confirmed.
T4.AC1: Question 3 still quotes the issue 392 shim line and the answering model `gpt-6.1-sol` unchanged.
T4.AC2: The old clause naming `tier3 (Terra or GLM-5.3)` is gone from question 3 and replaced by a note dated 2026-12-22 that points to the Appendix D probe record, and the note says no post-488 probe result exists yet.
T4.AC3: The sentence about the 404 in environments without the tier gateway is still present.
Global constraints: - The deleted ab5 harness, its `decision.json`, panel template, `tests/test_ab5.py` and the experiment notes are not restored. Commit e866961d8 (2026-12-17) removed them on purpose; they stay readable at `e866961d8^` under `.dev/research/346-review-loop-experiments/`. The dated notes that the issue wants on those records go into the spec, the only place that survives.
- No framework code is written. The `superclaude lab` package from issue 487 does not exist (no `src/superclaude/cli/lab/`), so the `t4` switch and the policy validator stay specified in the spec; this plan adds only a test that guards the spec examples.
- Old text is not rewritten. A statement that was true before issue 488 keeps its words and gets a dated label (date 2026-12-22); only examples that define today's layout (the arm and slot-map blocks) are edited in place.
- Model names come from `src/superclaude/cli/review/data/review-tiers.default.json` (version 1.4.0), never from the issue text: Tier 3 is `glm-5.4` and `qwen4-max`; Tier 2b is `gpt-6.1-terra, glm-5.4, qwen4-max, muse-wonder-1.0`; Tier 4 is `gpt-6-luna, muse-ember-1.1, claude-haiku-5-5, grok-4.7`.
- The implementing session makes no live model call. The probe rows stay `not run: pending coordinator` until the coordinator records real results.
- Fable stays forbidden and Opus 5.5 stays the ceiling. No path under `.claude/` is staged, and nothing under `src/` gains the text `claude-gw-`.
- Deferred to the issue 487 framework and not built here: the map-only change test, the historical-input usability check and the lane map.
- Every task edits the same spec file or adds one test file, so the tasks run in order.
Start sha: 7baac03fd24b177aebf3e1003c5f8550b5446057
Diff against the start snapshot: diff --git a/.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md b/.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md
@@ -429 +429 @@
-3. Which backend carries live non-Anthropic slots first: **partly resolved.** Evidence from the issue #392 live run (2026-11-09, Coder workspace; `.dev/issues/392/e2e/live-final-tier-summary.json` and `live-final-proxy.log`): `claude --bare -p ... --model claude-gw-tier2` returned code 0, the shim logged `TIER tier2: T2Model01 -> gpt-6.1-sol` on `/v1/messages` (Anthropic protocol), and the answering model was `gpt-6.1-sol`. So the `claude`-binary route through the gateway works for tier2 and keeps tools and transcript accounting; the swarm `openai_compat` transport remains the option for steps without tools. Not yet confirmed: tier3 (Terra or GLM-5.3), tier4 (Luna), tier1b. The mapping is Coder-environment configuration (`T2Model01`) and can change, so every run must record the answering model from the transcript or proxy log, never trust the alias. The same command returns 404 in environments without the tier gateway (checked in the sandbox used for these experiments).
+3. Which backend carries live non-Anthropic slots first: **partly resolved.** Evidence from the issue #392 live run (2026-11-09, Coder workspace; `.dev/issues/392/e2e/live-final-tier-summary.json` and `live-final-proxy.log`): `claude --bare -p ... --model claude-gw-tier2` returned code 0, the shim logged `TIER tier2: T2Model01 -> gpt-6.1-sol` on `/v1/messages` (Anthropic protocol), and the answering model was `gpt-6.1-sol`. So the `claude`-binary route through the gateway works for tier2 and keeps tools and transcript accounting; the swarm `openai_compat` transport remains the option for steps without tools. Dated note (2026-12-22): after issue 488 Terra is at `tier2b` and `tier3` is GLM 5.4 and Qwen 4 Max; no probe of `tier1b`, `tier2b`, `tier3` or `tier4` after issue 488 is recorded yet (the five-alias probe record is in Appendix D), so none of these is confirmed. The mapping is Coder-environment configuration (`T2Model01`) and can change, so every run must record the answering model from the transcript or proxy log, never trust the alias. The same command returns 404 in environments without the tier gateway (checked in the sandbox used for these experiments).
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
