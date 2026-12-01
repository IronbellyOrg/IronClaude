2edd1996821433c091ece710ffd5961977b50992
Review one task for spec compliance.

Task brief: 
Depends on: Task 6

In `docs/reference/model-aliases.md` replace the sentence at line 33 ("A missing model field is still skipped; issue #916 owns migration, not this documentation change.") so that it says: skills and commands may still omit `model:`; every agent file except `README.md` now states one explicit `model:` value, `inherit` for the 32 that previously had none, and `tests/skills/test_model_alias_policy.py` (`test_every_agent_has_an_explicit_model_outcome`) enforces it; the 12 `sonnet` agents keep `sonnet` until issue 932 is done. Read the surrounding paragraph and line 17 first and change only text that this edit makes false.

Acceptance criteria:
- T9.AC1: `docs/reference/model-aliases.md` no longer says issue 916 "owns migration" and names the completeness test by its function name.
- T9.AC2: The file contains no undated native model id that it did not already contain (`git diff` shows none added).
Global constraints: 
- Only the 32 agents named in Tasks 2 to 6 change. The 12 `model: sonnet` agents, the 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, and every `effort:` line stay as they are.
- The line added is exactly `model: inherit`, placed as the last line of the agent's frontmatter, directly before the closing `---`. No undated native model id (for example `claude-sonnet-5-5`) appears in any file.
- Edit `src/superclaude/` and the one plugin copy named in Task 7 only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- The move of the 12 `sonnet` agents waits for issue 932 (role tier limits must not apply to models named in agent files); the owner answered this on 2026-11-28 and it is out of this plan.
Start sha: 2edd1996821433c091ece710ffd5961977b50992
Diff against the start snapshot: diff --git a/docs/reference/model-aliases.md b/docs/reference/model-aliases.md
index a1aafe89d..8553c76ac 100644
--- a/docs/reference/model-aliases.md
+++ b/docs/reference/model-aliases.md
@@ -1,6 +1,6 @@
 # Model aliases and ccsession tiers
 
-This page describes the model environment checked on 2026-11-29. The selection policy and agent-file route shipped in [PR #935](https://github.com/IronbellyOrg/IronClaude/pull/935) for issue #915 are current. [Issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916) still owns the agent-file migration; this page does not claim that migration is complete.
+This page describes the model environment checked on 2026-11-29. The selection policy and agent-file route shipped in [PR #935](https://github.com/IronbellyOrg/IronClaude/pull/935) for issue #915 are current. [Issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916) gave the 32 agents that had no model line an explicit `model: inherit`; the 12 agents that say `model: sonnet` keep that alias until [issue #932](https://github.com/IronbellyOrg/IronClaude/issues/932) is done, so this page does not claim the move of those 12 to tier IDs is complete.
 
 ## The mapping
 
@@ -30,7 +30,7 @@ Named picker IDs select a model to try first, not a guaranteed backend. In [mode
 
 The [model-policy test](../../tests/skills/test_model_alias_policy.py) enforces these boundaries:
 
-- Skill and command `model:` frontmatter remains `opus`, `sonnet`, `haiku` or `inherit`. Existing per-call alias exceptions stay. A missing model field is still skipped; issue #916 owns migration, not this documentation change.
+- Skill and command `model:` frontmatter remains `opus`, `sonnet`, `haiku` or `inherit`. Existing per-call alias exceptions stay. A skill or command with no model field is still skipped. Every agent file except `README.md` states one explicit `model:` value: `inherit` for the 32 agents that had no line before issue #916, enforced by `test_every_agent_has_an_explicit_model_outcome`. The 12 agents that say `model: sonnet` keep that alias until issue #932 (role tier limits must not apply to models named in agent files) is done.
 - Ordinary agent frontmatter may also use a known tier picker ID or the picker ID of **any gateway model, whether or not it is in a tier** (owner decision of 2026-11-30, below), optionally ending in one `[1m]`. A picker ID is `claude-gw-` plus a lowercase slug of letters, digits, `.` and `-` (the spelling `gateway_alias` produces). Unknown tier-shaped names (`claude-gw-tier99`, `claude-gw-tier5a`), image-generation entries, malformed names, a doubled suffix and raw native IDs fail. Exact worker and owner pins below take precedence and do not gain this allowance.
 - Known tier names come from packaged [ccsession-models.json](../../src/superclaude/skills/ccsession-tag/ccsession-models.json). The repository cannot list every model the gateway serves, so for a model name the test checks the spelling, not existence: `claude-gw-made-up-1.0` passes the test and is simply not served. The tier models of the packaged review data (through `assign_aliases`) are the curated set the tests use for examples. Review seats and display metadata add nothing. This static allowance establishes neither workspace access nor gateway availability.
 - **A model outside every tier has no tier fallback chain.** `named_fallback` returns nothing for it, so the proxy forwards the request as sent: if the gateway does not serve that model to the user, the request fails with the gateway's own error and no other model answers. A tier ID or a tier model keeps its fallback chain (see "Named requests, failover and evaluation attribution").
@@ -47,7 +47,7 @@ The [model-policy test](../../tests/skills/test_model_alias_policy.py) enforces
 
 ### Owner decisions (2026-11-27 and 2026-11-30)
 
-These short quotes record the decisions, not new approvals. PR #935 shipped the selection policy; issue #916's remaining migration is separate.
+These short quotes record the decisions, not new approvals. PR #935 shipped the selection policy; the move of the 12 `sonnet` agents to tier IDs (issue #916, waiting for issue #932) is separate.
 
 | Decision | Recorded owner answer and current boundary |
 |---|---|
@@ -147,7 +147,7 @@ The proxy logs `REQUEST alias=... -> real=...` on alias resolution. It separatel
 
 ## Role-eval pilot (issue 915, 2026-11-30)
 
-This is a small pilot of the agent-file route, not a model ranking and not a choice of a final model configuration. The Decide module of the review engine (issue #917) is not built, so the pilot used a stand-in for its first role, the grader. The full model matrix and the Decide module remain for [issue #917](https://github.com/IronbellyOrg/IronClaude/issues/917); migrating the production agents remains for [issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916).
+This is a small pilot of the agent-file route, not a model ranking and not a choice of a final model configuration. The Decide module of the review engine (issue #917) is not built, so the pilot used a stand-in for its first role, the grader. The full model matrix and the Decide module remain for [issue #917](https://github.com/IronbellyOrg/IronClaude/issues/917); moving the 12 `sonnet` production agents to tier IDs remains for [issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916), after issue #932.
 
 - **Models (4).** The `sonnet` alias baseline (a tier request that resolves to `claude-sonnet-5-5`), `claude-gw-gpt-6.1-sol` (native `gpt-6.1-sol`), `claude-gw-gpt-6.1-terra` (native `gpt-6.1-terra`) and `claude-gw-muse-wonder-1.0` (native `muse-wonder-1.0`). They are the baseline plus the three models the earlier, unscored pilot tried (Sol, Terra and Wonder), all served through tiers of this workspace. The other stage-one models the owner listed (Ember, GLM, Qwen and the judge panels) are left to the Decide eval.
 - **Role.** The grader: given a synthetic decision card and nine fixed questions, answer `PASS` or `FAIL` for each. Two synthetic cards (one well formed with one planted defect, one flawed on purpose), 18 gold answers written before any call. Cards, questions, gold answers and the scorer are in the plan package `TASK-WF-issue915Part2-20261130-212020` (`artifacts/pilot/`).
diff --git a./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t9-check.log b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t9-check.log
new file mode 100644
index 000000000..445d854b8
--- /dev/null
+++ b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t9-check.log
@@ -0,0 +1,6 @@
+$ grep -n -E "owns (the agent-file )?migration|remaining migration|migrating the production agents" docs/reference/model-aliases.md
+rc=1
+$ grep -n "test_every_agent_has_an_explicit_model_outcome" docs/reference/model-aliases.md
+33:- Skill and command `model:` frontmatter remains `opus`, `sonnet`, `haiku` or
+$ added lines with an undated native model id (claude-(opus|sonnet|haiku|fable)-N)
+matches rc=1
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/reference/model-aliases.md b/docs/reference/model-aliases.md
index e9caa4436..8553c76ac 100644
--- a/docs/reference/model-aliases.md
+++ b/docs/reference/model-aliases.md
@@ -1,6 +1,6 @@
 # Model aliases and ccsession tiers
 
-This page describes the model environment checked on 2026-11-29. The selection policy and agent-file route shipped in [PR #935](https://github.com/IronbellyOrg/IronClaude/pull/935) for issue #915 are current. [Issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916) still owns the agent-file migration; this page does not claim that migration is complete.
+This page describes the model environment checked on 2026-11-29. The selection policy and agent-file route shipped in [PR #935](https://github.com/IronbellyOrg/IronClaude/pull/935) for issue #915 are current. [Issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916) gave the 32 agents that had no model line an explicit `model: inherit`; the 12 agents that say `model: sonnet` keep that alias until [issue #932](https://github.com/IronbellyOrg/IronClaude/issues/932) is done, so this page does not claim the move of those 12 to tier IDs is complete.
 
 ## The mapping
 
@@ -47,7 +47,7 @@ The [model-policy test](../../tests/skills/test_model_alias_policy.py) enforces
 
 ### Owner decisions (2026-11-27 and 2026-11-30)
 
-These short quotes record the decisions, not new approvals. PR #935 shipped the selection policy; issue #916's remaining migration is separate.
+These short quotes record the decisions, not new approvals. PR #935 shipped the selection policy; the move of the 12 `sonnet` agents to tier IDs (issue #916, waiting for issue #932) is separate.
 
 | Decision | Recorded owner answer and current boundary |
 |---|---|
@@ -147,7 +147,7 @@ The proxy logs `REQUEST alias=... -> real=...` on alias resolution. It separatel
 
 ## Role-eval pilot (issue 915, 2026-11-30)
 
-This is a small pilot of the agent-file route, not a model ranking and not a choice of a final model configuration. The Decide module of the review engine (issue #917) is not built, so the pilot used a stand-in for its first role, the grader. The full model matrix and the Decide module remain for [issue #917](https://github.com/IronbellyOrg/IronClaude/issues/917); migrating the production agents remains for [issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916).
+This is a small pilot of the agent-file route, not a model ranking and not a choice of a final model configuration. The Decide module of the review engine (issue #917) is not built, so the pilot used a stand-in for its first role, the grader. The full model matrix and the Decide module remain for [issue #917](https://github.com/IronbellyOrg/IronClaude/issues/917); moving the 12 `sonnet` production agents to tier IDs remains for [issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916), after issue #932.
 
 - **Models (4).** The `sonnet` alias baseline (a tier request that resolves to `claude-sonnet-5-5`), `claude-gw-gpt-6.1-sol` (native `gpt-6.1-sol`), `claude-gw-gpt-6.1-terra` (native `gpt-6.1-terra`) and `claude-gw-muse-wonder-1.0` (native `muse-wonder-1.0`). They are the baseline plus the three models the earlier, unscored pilot tried (Sol, Terra and Wonder), all served through tiers of this workspace. The other stage-one models the owner listed (Ember, GLM, Qwen and the judge panels) are left to the Decide eval.
 - **Role.** The grader: given a synthetic decision card and nine fixed questions, answer `PASS` or `FAIL` for each. Two synthetic cards (one well formed with one planted defect, one flawed on purpose), 18 gold answers written before any call. Cards, questions, gold answers and the scorer are in the plan package `TASK-WF-issue915Part2-20261130-212020` (`artifacts/pilot/`).
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T9.AC1 at=docs/reference/model-aliases.md:3 anchor=docs/reference/model-aliases.md:3 chk=amiss:n,false:y,harm:n,constraint:n family=stale-916-ownership fix=reword line 3 and line 50 to say the 32 agents were given model: inherit and the 12 sonnet agents wait for issue 932 covers="no longer says issue 916 \"owns migration\"" first=start origin=inherited: line 3 still says issue 916 owns the agent-file migration
F1.2 sev=blocking trigger=B2 ac=scope at=docs/reference/model-aliases.md:150 anchor=docs/reference/model-aliases.md:150 chk=amiss:n,false:y,harm:n,constraint:n family=stale-916-ownership fix=reword the clause to the 12 sonnet agents tied to issue 932 covers="no longer says issue 916 \"owns migration\"" first=start origin=inherited: line 150 says migrating the production agents remains for issue 916
Saved-probe re-check hit locations (may be empty): docs/reference/model-aliases.md lines 3, 33, 50 and 150 (probe: #916 / issues/916)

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
