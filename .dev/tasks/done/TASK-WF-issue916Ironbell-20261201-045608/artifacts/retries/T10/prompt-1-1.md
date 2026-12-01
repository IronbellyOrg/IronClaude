4139ac1a9cfa1c2fe9a334f69004bf5310439447
Review one task for spec compliance.

Task brief: 
Depends on: Task 9

Create `.dev/issues/916/blocker.md` stating: the 12 agents `audit-analyzer`, `audit-comparator`, `audit-consolidator`, `audit-scanner`, `audit-validator`, `confidence-calibrator`, `eval-docs-loader`, `eval-run-reporter`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor`, `workflow-reviser` (plus the mirror `plugins/superclaude/agents/workflow-reviser.md`) still say `model: sonnet`; the move to `model: claude-gw-tier1b` waits for issue 932, because a Member role gets HTTP 400 for tier 1b and the owner answered on 2026-11-28 that role limits must not apply to models named in agents; issue 932 was open on 2026-12-01 and needs owner policy decisions; when it is done, the move needs the `test_cleanup_audit_docs_match_the_audit_scanner_pin` change in `tests/skills/test_model_alias_policy.py` in the same batch as `audit-scanner`, and the plugin mirror of `workflow-reviser`.

Acceptance criteria:
- T10.AC1: `.dev/issues/916/blocker.md` exists, names issue 932 with its open state and date, and lists all 12 agents.
- T10.AC2: `grep -l '^model: sonnet' src/superclaude/agents/*.md` lists exactly the 12 files named above and no other.
Global constraints: 
- Only the 32 agents named in Tasks 2 to 6 change. The 12 `model: sonnet` agents, the 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, and every `effort:` line stay as they are.
- The line added is exactly `model: inherit`, placed as the last line of the agent's frontmatter, directly before the closing `---`. No undated native model id (for example `claude-sonnet-5-5`) appears in any file.
- Edit `src/superclaude/` and the one plugin copy named in Task 7 only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- The move of the 12 `sonnet` agents waits for issue 932 (role tier limits must not apply to models named in agent files); the owner answered this on 2026-11-28 and it is out of this plan.
Start sha: 4139ac1a9cfa1c2fe9a334f69004bf5310439447
Diff against the start snapshot: diff --git a/.dev/issues/916/blocker.md b/.dev/issues/916/blocker.md
new file mode 100644
index 000000000..080364595
--- /dev/null
+++ b/.dev/issues/916/blocker.md
@@ -0,0 +1,23 @@
+# Issue 916: blocker on the move of the 12 `sonnet` agents to `claude-gw-tier1b`
+
+Date: 2026-12-01. Status: BLOCKED (the move is not done; the rest of issue 916 is done in this change).
+
+## What is blocked
+
+These 12 agents still say `model: sonnet`: `audit-analyzer`, `audit-comparator`, `audit-consolidator`, `audit-scanner`, `audit-validator`, `confidence-calibrator`, `eval-docs-loader`, `eval-run-reporter`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor`, `workflow-reviser` (all in `src/superclaude/agents/`). The plugin mirror `plugins/superclaude/agents/workflow-reviser.md` still says `model: sonnet` too. The move would change each line to `model: claude-gw-tier1b`, the tier that `sonnet` already resolves to (owner decision D13 on issue 915).
+
+## Why it is blocked
+
+- A user with the Coder role Member is not allowed tier 1b: the proxy answers HTTP 400 (`src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, the T1 to T2 fallback; `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` section 1). Today `sonnet` keeps the model the user already has, so the 12 agents work for a Member. With `claude-gw-tier1b` they would stop.
+- The owner answered on 2026-11-28 (issue 916, open question 1): "The model restrictions based on roles should not extend to models being specified in agents." The role limit is enforced in code (`tier_access` in `src/superclaude/skills/ccsession-tag/models.py`, called by the proxy in `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`), so agent files cannot lift it. The change that makes the owner's rule true is issue 932 (https://github.com/IronbellyOrg/IronClaude/issues/932).
+- Issue 932 was OPEN on 2026-12-01 (last updated 2026-11-28T21:34:39Z). It also needs owner policy decisions: whether the proxy can tell an agent request from a user request, and whether the change belongs in this repository or in `IronbellyOrg/Coder`.
+
+## What was done instead
+
+The 32 agents that had no `model:` line now carry `model: inherit`, the completeness test `test_every_agent_has_an_explicit_model_outcome` in `tests/skills/test_model_alias_policy.py` enforces one explicit outcome per agent, and `docs/reference/model-aliases.md` says so. Nothing about the 12 `sonnet` agents, the 2 `opus` owner exceptions, `sc-bare-review`, the 3 `issue-worker` pins or any `effort:` line changed.
+
+## What unblocks it
+
+Issue 932 is done, or the owner decides the 12 agents may break for Members. Then the move runs in the batches of issue 916 (steps 2 to 5): the canary pair (`eval-run-reporter`, `eval-docs-loader`), the audit family of five, the reviewer family of four, then `workflow-reviser` with its plugin mirror.
+
+The audit batch must change `test_cleanup_audit_docs_match_the_audit_scanner_pin` in `tests/skills/test_model_alias_policy.py` (it expects `audit-scanner` to say `sonnet`) in the same batch as `audit-scanner`. The first batch that changes an id also updates `docs/reference/model-aliases.md`, runs `make sync-dev` and `make verify-sync`, and states the before and after `model:` lines and one revert command in its pull request.
diff --git a./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t10-check.log b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t10-check.log
new file mode 100644
index 000000000..a56cc1a9f
--- /dev/null
+++ b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t10-check.log
@@ -0,0 +1,14 @@
+$ grep -l '^model: sonnet' src/superclaude/agents/*.md
+src/superclaude/agents/audit-analyzer.md
+src/superclaude/agents/audit-comparator.md
+src/superclaude/agents/audit-consolidator.md
+src/superclaude/agents/audit-scanner.md
+src/superclaude/agents/audit-validator.md
+src/superclaude/agents/confidence-calibrator.md
+src/superclaude/agents/eval-docs-loader.md
+src/superclaude/agents/eval-run-reporter.md
+src/superclaude/agents/evidence-validator.md
+src/superclaude/agents/reflect-reviewer.md
+src/superclaude/agents/reuse-auditor.md
+src/superclaude/agents/workflow-reviser.md
+count=12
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
