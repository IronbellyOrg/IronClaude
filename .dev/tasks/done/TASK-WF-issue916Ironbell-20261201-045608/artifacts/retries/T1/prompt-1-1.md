8d8341b929f795c7e592b74072425fb6e87f298a
Review one task for spec compliance.

Task brief: 
Create `.dev/issues/916/caller-override-inventory.md`. It states, from `./artifacts/codegraph-grounding.md` (section `## Dependents`) and a fresh Grep of `src/superclaude/skills` and `src/superclaude/commands`, which callers pass a per-call `model` and whether any of them names one of the 32 agents. It must list `src/superclaude/skills/sc-adversarial-protocol/SKILL.md` (dispatch of `merge-executor` with the text `opus or sonnet (highest available)`, the decision D12 exception, not edited), `src/superclaude/skills/sc-recommend/SKILL.md` (unnamed classifier subagent with `model: haiku`), and `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` with `src/superclaude/commands/auggie-review.md` (`--revagent`, which concerns `auggie-reviewer`, an `opus` exception). It must also list `implement-retry-adviser` (`src/superclaude/skills/sc-implement-protocol/refs/retry.md`, lines 187 and 189: the Agent call always passes a per-call `model`, `opus` on the primary ladder and the rung alias on the fallback ladder) and `troubleshoot-analyst` (`src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, lines 406 and 414, and `src/superclaude/commands/troubleshoot.md`, line 55: a per-tier override applied only when `--models` is passed) (M1). It also states the residual risk that `CLAUDE_CODE_SUBAGENT_MODEL` and its force form cannot be inventoried from the repository.

Acceptance criteria:
- T1.AC1: `.dev/issues/916/caller-override-inventory.md` exists and names each caller above (M1) with its file path and line.
- T1.AC2: The file states that `merge-executor`, `implement-retry-adviser` and `troubleshoot-analyst` among the 32 have a caller that can override the new `inherit` line, that this list comes from a per-agent-name sweep of `src/superclaude/skills` and `src/superclaude/commands` and may be incomplete (M1), and states the residual environment-variable risk.
Global constraints: 
- Only the 32 agents named in Tasks 2 to 6 change. The 12 `model: sonnet` agents, the 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, and every `effort:` line stay as they are.
- The line added is exactly `model: inherit`, placed as the last line of the agent's frontmatter, directly before the closing `---`. No undated native model id (for example `claude-sonnet-5-5`) appears in any file.
- Edit `src/superclaude/` and the one plugin copy named in Task 7 only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- The move of the 12 `sonnet` agents waits for issue 932 (role tier limits must not apply to models named in agent files); the owner answered this on 2026-11-28 and it is out of this plan.
Start sha: 8d8341b929f795c7e592b74072425fb6e87f298a
Diff against the start snapshot: diff --git a/.dev/issues/916/caller-override-inventory.md b/.dev/issues/916/caller-override-inventory.md
new file mode 100644
index 000000000..c1feb0bcc
--- /dev/null
+++ b/.dev/issues/916/caller-override-inventory.md
@@ -0,0 +1,29 @@
+# Issue 916: caller-override inventory for the 32 `model: inherit` agents
+
+Date: 2026-12-01. Scope: `src/superclaude/skills` and `src/superclaude/commands` (Markdown), plus a Grep of `src/superclaude/cli` (Python).
+Question: does any caller pass a per-call `model` that defeats the new `model: inherit` line on one of the 32 agents? A per-call `model` beats the agent's frontmatter.
+
+Method: a sweep by agent name. For each of the 32 agent names the sweep Grepped spawn-style references (`subagent_type`, `agent`, plus the name) in the skills and commands and kept the hits that also mention a model (`.dev/issues/916/sweep-callers.sh`, run 2026-12-01). Hits found by hand outside that pattern are listed too. The list may be incomplete.
+
+## Agents among the 32 that a caller can override
+
+| Agent | Caller (file:line) | How the model reaches the call |
+|---|---|---|
+| `merge-executor` | `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1972` | Dispatch text `model: "opus or sonnet (highest available)"`. Owner decision D12 keeps it as a listed exception; not edited. |
+| `implement-retry-adviser` | `src/superclaude/skills/sc-implement-protocol/refs/retry.md:187` and `:189` | Every adviser call passes a per-call `model`: `opus` on the primary ladder, the rung's own alias on the fallback ladder (`launch` is the Agent `model` value actually passed). `inherit` never applies on this path. |
+| `troubleshoot-analyst` | `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:406` and `:414`; `src/superclaude/commands/troubleshoot.md:55` | Conditional: a user-passed `--models` per-tier override is applied to the agents spawned at line 406. With no `--models`, the agent follows its frontmatter. |
+
+## Callers that name none of the 32
+
+- `src/superclaude/skills/sc-recommend/SKILL.md:73`: an unnamed classifier subagent with `model: haiku`.
+- `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:199` and `src/superclaude/commands/auggie-review.md:57` (`--revagent`): concern `auggie-reviewer`, an `opus` owner exception (D6), not one of the 32.
+- `src/superclaude/skills/sc-reflect-protocol/SKILL.md:3` mentions `self-review` and a model only in prose; no per-call model.
+- Python under `src/superclaude/cli/`: no spawn of a named agent with a per-call model (Grep for `subagent_type`, agent names and `--agent`; the four hits are Orca's `--agent` flag).
+
+## Agents with no model-passing caller found
+
+The other 29 of the 32 (including every `rf-*` agent, `deep-research`, `deep-research-agent`, `debate-orchestrator` and the persona agents) have no caller in the skills, commands or CLI that passes a per-call `model`.
+
+## Residual risk
+
+`CLAUDE_CODE_SUBAGENT_MODEL` and its `_FORCE` form override every agent's model at runtime and cannot be inventoried from the repository. `docs/reference/model-aliases.md:72` records that it was not set in the parent session on 2026-11-30. Installed model-setting spawn hooks on a user's machine are also outside this inventory.
diff --git a/.dev/issues/916/sweep-callers.sh b/.dev/issues/916/sweep-callers.sh
new file mode 100644
index 000000000..134ca54da
--- /dev/null
+++ b/.dev/issues/916/sweep-callers.sh
@@ -0,0 +1,9 @@
+cd /home/coder/workspaces/worktrees/IronClaude/issue-916
+names="backend-architect devops-architect frontend-architect performance-engineer python-expert quality-engineer refactoring-expert security-engineer system-architect business-panel-experts learning-guide requirements-analyst root-cause-analyst self-review socratic-mentor technical-writer debate-orchestrator merge-executor pm-agent repo-index implement-retry-adviser troubleshoot-analyst deep-research deep-research-agent rf-analyst rf-assembler rf-qa-qualitative rf-qa rf-task-builder rf-task-executor rf-task-researcher rf-team-lead"
+for n in $names; do
+  hits=$(grep -rnE "(subagent_type|agent)[^a-z-]{0,12}[\`\"']?$n[\`\"']?([^a-z-]|$)" src/superclaude/skills src/superclaude/commands --include=*.md 2>/dev/null | grep -v "^src/superclaude/skills/ccsession-tag" || true)
+  mh=$(printf '%s\n' "$hits" | grep -iE "model" || true)
+  c=$(printf '%s' "$hits" | grep -c . || true)
+  echo "== $n: spawn-like hits=$c; hits mentioning model:"
+  [ -n "$mh" ] && printf '%s\n' "$mh" | cut -c1-200
+done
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
