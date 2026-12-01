295acf548cfbfc05b7205224b9b70b18bdc8757d
Review one task for spec compliance.

Task brief: 
Depends on: Task 7

In `docs/reference/model-aliases.md` read lines 3, 33, 50 and 194 (they carry the sentences pull request 979 added: the 12 `sonnet` agents wait for issue 932). Rewrite them so they say: the 12 agents now name `claude-gw-tier1b`; issue 932 is done (pull request 983: the proxy serves an agent request for any tier whatever the person's role, while the person's own `/model` choice keeps the role limit); and `test_every_agent_has_an_explicit_model_outcome` and `test_plugin_agent_copies_carry_their_sources_model_line` enforce the model lines. Change only text this edit makes false, and add no undated native model id.

Acceptance criteria:
- T8.AC1: `grep -nE "wait(s|ing)? for \[?issue #?932|until \[?issue #?932|after issue #932|keep that alias" docs/reference/model-aliases.md` prints nothing, and the page names `test_plugin_agent_copies_carry_their_sources_model_line` by its function name.
- T8.AC2: Positive evidence (M1): `grep -c 'claude-gw-tier1b' docs/reference/model-aliases.md` prints more than it printed before Task 8 (record that number before editing), and `grep -nE '#983|pull request 983' docs/reference/model-aliases.md` prints at least one line, in the sentence that says issue 932 is done.
- T8.AC3: `git diff` of the page adds no line containing `claude-sonnet-`, `claude-opus-`, `claude-haiku-` or `claude-fable-` followed by a digit.
Global constraints: 
- Only these agent files change: the 12 sources named in Tasks 2 to 5 (to `model: claude-gw-tier1b`), their one plugin mirror `plugins/superclaude/agents/workflow-reviser.md` (same line), and the 20 plugin copies named in Task 6 (to `model: inherit`). The 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, the 32 source agents that already say `model: inherit`, and every `effort:`, `tools:` and `permissionMode:` line stay as they are.
- An edited `model:` line keeps its position in the frontmatter, and no undated native model id (for example `claude-sonnet-5-5`) is added to any file.
- Edit `src/superclaude/agents/`, `plugins/superclaude/agents/`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md` and `.dev/issues/916/` only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason unrelated to this change.
Start sha: 295acf548cfbfc05b7205224b9b70b18bdc8757d
Diff against the start snapshot: diff --git a/docs/reference/model-aliases.md b/docs/reference/model-aliases.md
index bd88c2289..b416f5e16 100644
--- a/docs/reference/model-aliases.md
+++ b/docs/reference/model-aliases.md
@@ -1,6 +1,6 @@
 # Model aliases and ccsession tiers
 
-This page describes the model environment checked on 2026-11-29. The selection policy and agent-file route shipped in [PR #935](https://github.com/IronbellyOrg/IronClaude/pull/935) for issue #915 are current. [Issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916) gave the 32 agents that had no model line an explicit `model: inherit`; the 12 agents that say `model: sonnet` keep that alias until [issue #932](https://github.com/IronbellyOrg/IronClaude/issues/932) is done, so this page does not claim the move of those 12 to tier IDs is complete.
+This page describes the model environment checked on 2026-11-29. The selection policy and agent-file route shipped in [PR #935](https://github.com/IronbellyOrg/IronClaude/pull/935) for issue #915 are current. [Issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916) gave the 32 agents that had no model line an explicit `model: inherit` and moved the 12 agents that said `model: sonnet` to `claude-gw-tier1b`, the tier the `sonnet` alias resolves to in a tier workspace. [Issue #932](https://github.com/IronbellyOrg/IronClaude/issues/932) is done ([PR #983](https://github.com/IronbellyOrg/IronClaude/pull/983)): the proxy serves a request made for an agent from any tier whatever the person's role, while the person's own `/model` choice keeps the role limit.
 
 ## The mapping
 
@@ -30,13 +30,13 @@ Named picker IDs select a model to try first, not a guaranteed backend. In [mode
 
 The [model-policy test](../../tests/skills/test_model_alias_policy.py) enforces these boundaries:
 
-- Skill and command `model:` frontmatter remains `opus`, `sonnet`, `haiku` or `inherit`. Existing per-call alias exceptions stay. A skill or command with no model field is still skipped. Every agent file except `README.md` states one explicit `model:` value: `inherit` for the 32 agents that had no line before issue #916, enforced by `test_every_agent_has_an_explicit_model_outcome`. The 12 agents that say `model: sonnet` keep that alias until issue #932 (role tier limits must not apply to models named in agent files) is done.
+- Skill and command `model:` frontmatter remains `opus`, `sonnet`, `haiku` or `inherit`. Existing per-call alias exceptions stay. A skill or command with no model field is still skipped. Every agent file except `README.md` states one explicit `model:` value: `inherit` for the 32 agents that had no line before issue #916, enforced by `test_every_agent_has_an_explicit_model_outcome`. The 12 agents that said `model: sonnet` now say `claude-gw-tier1b`, the tier the `sonnet` alias resolves to in a tier workspace; issue #932 (role tier limits must not apply to models named in agent files) is done in PR #983. Each plugin agent copy under `plugins/superclaude/agents/` carries the same `model:` value as its source, enforced by `test_plugin_agent_copies_carry_their_sources_model_line`. Outside a tier workspace `sonnet` follows Claude Code's own default while `claude-gw-tier1b` names a gateway tier; how those 12 agents run there is UNVERIFIED.
 - Ordinary agent frontmatter may also use a known tier picker ID or the picker ID of **any gateway model, whether or not it is in a tier** (owner decision of 2026-11-30, below), optionally ending in one `[1m]`. A picker ID is `claude-gw-` plus a lowercase slug of letters, digits, `.` and `-` (the spelling `gateway_alias` produces). Unknown tier-shaped names (`claude-gw-tier99`, `claude-gw-tier5a`), image-generation entries, malformed names, a doubled suffix and raw native IDs fail. Exact worker and owner pins below take precedence and do not gain this allowance.
 - Known tier names come from packaged [ccsession-models.json](../../src/superclaude/skills/ccsession-tag/ccsession-models.json). The repository cannot list every model the gateway serves, so for a model name the test checks the spelling, not existence: `claude-gw-made-up-1.0` passes the test and is simply not served. The tier models of the packaged review data (through `assign_aliases`) are the curated set the tests use for examples. Review seats and display metadata add nothing. This static allowance establishes neither workspace access nor gateway availability.
 - **A model outside every tier has no tier fallback chain.** `named_fallback` returns nothing for it, so the proxy forwards the request as sent: if the gateway does not serve that model to the user, the request fails with the gateway's own error and no other model answers. A tier ID or a tier model keeps its fallback chain (see "Named requests, failover and evaluation attribution").
 - `MODEL_ID_LOCATIONS` permits tier and named gateway text in `src/superclaude/agents/` and `src/superclaude/cli/review/data/`. Its `src/superclaude/cli/eval/slots/` entry is an **UNVERIFIED conditional reserve**, only if slot data later ships there; the folder need not exist. No shipped eval framework is inferred from that reserve.
 - The text scanner covers the existing `agents`, `commands`, `skills`, `cli`, `hooks` and `core` subtrees and listed text suffixes. Gateway-ID text outside approved folders or retained launcher/protocol exceptions fails; trailing-slash folder boundaries reject neighboring names such as `data.json` and `slots-extra/`.
-- Existing Python native-ID selection, Markdown native-ID model-flag, reflect alias/default, cleanup-audit pin and issue-chain alias guards remain unchanged.
+- Existing Python native-ID selection, Markdown native-ID model-flag, reflect alias/default and issue-chain alias guards remain unchanged. The cleanup-audit pin guard now expects `audit-scanner` to say `claude-gw-tier1b`.
 
 ### Allow-list
 
@@ -47,7 +47,7 @@ The [model-policy test](../../tests/skills/test_model_alias_policy.py) enforces
 
 ### Owner decisions (2026-11-27 and 2026-11-30)
 
-These short quotes record the decisions, not new approvals. PR #935 shipped the selection policy; the move of the 12 `sonnet` agents to tier IDs (issue #916, waiting for issue #932) is separate.
+These short quotes record the decisions, not new approvals. PR #935 shipped the selection policy; the move of the 12 `sonnet` agents to `claude-gw-tier1b` (issue #916) followed once issue #932 was done (PR #983) and is separate.
 
 | Decision | Recorded owner answer and current boundary |
 |---|---|
@@ -191,7 +191,7 @@ The proxy logs `REQUEST alias=... -> real=...` on alias resolution. It separatel
 
 ## Role-eval pilot (issue 915, 2026-11-30)
 
-This is a small pilot of the agent-file route, not a model ranking and not a choice of a final model configuration. The Decide module of the review engine (issue #917) is not built, so the pilot used a stand-in for its first role, the grader. The full model matrix and the Decide module remain for [issue #917](https://github.com/IronbellyOrg/IronClaude/issues/917); moving the 12 `sonnet` production agents to tier IDs remains for [issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916), after issue #932.
+This is a small pilot of the agent-file route, not a model ranking and not a choice of a final model configuration. The Decide module of the review engine (issue #917) is not built, so the pilot used a stand-in for its first role, the grader. The full model matrix and the Decide module remain for [issue #917](https://github.com/IronbellyOrg/IronClaude/issues/917); the move of the 12 `sonnet` production agents to `claude-gw-tier1b` was made under [issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916) once issue #932 was done (PR #983).
 
 - **Models (4).** The `sonnet` alias baseline (a tier request that resolves to `claude-sonnet-5-5`), `claude-gw-gpt-6.1-sol` (native `gpt-6.1-sol`), `claude-gw-gpt-6.1-terra` (native `gpt-6.1-terra`) and `claude-gw-muse-wonder-1.0` (native `muse-wonder-1.0`). They are the baseline plus the three models the earlier, unscored pilot tried (Sol, Terra and Wonder), all served through tiers of this workspace. The other stage-one models the owner listed (Ember, GLM, Qwen and the judge panels) are left to the Decide eval.
 - **Role.** The grader: given a synthetic decision card and nine fixed questions, answer `PASS` or `FAIL` for each. Two synthetic cards (one well formed with one planted defect, one flawed on purpose), 18 gold answers written before any call. Cards, questions, gold answers and the scorer are in the plan package `TASK-WF-issue915Part2-20261130-212020` (`artifacts/pilot/`).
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
