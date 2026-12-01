619b24a74a60c6dd32c6e5d4c6924aa5c730152c
Review one task for spec compliance.

Task brief: 
Create `.dev/issues/916/caller-override-inventory-tiers.md` and save the sweep command as `.dev/issues/916/sweep-callers-tiers.sh`. The sweep matches each of the 12 names (`audit-analyzer`, `audit-comparator`, `audit-consolidator`, `audit-scanner`, `audit-validator`, `confidence-calibrator`, `eval-docs-loader`, `eval-run-reporter`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor`, `workflow-reviser`) as plain text in `src/superclaude/skills`, `src/superclaude/commands`, `src/superclaude/cli`, `plugins/superclaude/skills` and `plugins/superclaude/commands`, and keeps the hits that sit within a few lines of a per-call `model` value (a per-call `model` beats the agent's frontmatter). The inventory lists, per agent, each such caller with file and line, or says none was found. It must read and cite `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 7.1 (it starts `reflect-reviewer` with per-call model aliases by design, so tier 1b never applies on that path) and the `workflow-reviser` start in `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`. It states that the list may be incomplete and the residual risk that `CLAUDE_CODE_SUBAGENT_MODEL` and its `_FORCE` form cannot be inventoried from the repository.

Acceptance criteria:
- T1.AC1: `.dev/issues/916/caller-override-inventory-tiers.md` has one entry for each of the 12 agents, each with either a file and line for every caller that passes a per-call model or the words "none found".
- T1.AC2: The file cites `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 7.1 with a line number read from the live file, states that the list may be incomplete, and states the `CLAUDE_CODE_SUBAGENT_MODEL` residual risk.
- T1.AC3: `.dev/issues/916/sweep-callers-tiers.sh` exists and rerunning it prints the hits the inventory cites.
Global constraints: 
- Only these agent files change: the 12 sources named in Tasks 2 to 5 (to `model: claude-gw-tier1b`), their one plugin mirror `plugins/superclaude/agents/workflow-reviser.md` (same line), and the 20 plugin copies named in Task 6 (to `model: inherit`). The 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, the 32 source agents that already say `model: inherit`, and every `effort:`, `tools:` and `permissionMode:` line stay as they are.
- An edited `model:` line keeps its position in the frontmatter, and no undated native model id (for example `claude-sonnet-5-5`) is added to any file.
- Edit `src/superclaude/agents/`, `plugins/superclaude/agents/`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md` and `.dev/issues/916/` only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason unrelated to this change.
Start sha: 619b24a74a60c6dd32c6e5d4c6924aa5c730152c
Diff against the start snapshot: diff --git a/.dev/issues/916/caller-override-inventory-tiers.md b/.dev/issues/916/caller-override-inventory-tiers.md
new file mode 100644
index 000000000..62dea8dbc
--- /dev/null
+++ b/.dev/issues/916/caller-override-inventory-tiers.md
@@ -0,0 +1,34 @@
+# Caller-override inventory for the 12 agents moved to `claude-gw-tier1b` (issue 916, second part)
+
+Date: 2026-12-01. A per-call `model` argument beats an agent's frontmatter `model:` line, so a caller that passes one defeats the new `model: claude-gw-tier1b`. This file says, for each of the 12 agents, which callers do that. It is read before the first edit of the move.
+
+Method: `.dev/issues/916/sweep-callers-tiers.sh` matches each of the 12 names as plain text in `src/superclaude/skills`, `src/superclaude/commands`, `src/superclaude/cli`, `plugins/superclaude/skills` and `plugins/superclaude/commands`, and prints the hits that sit within 3 lines of the word "model". Each printed hit was then read in context (below). The sweep is a name match, so a caller that builds the agent name at run time, or passes a model far from the name, is not found: **this list may be incomplete.**
+
+Sweep result of 2026-12-01 (name hits / hits within 3 lines of "model"): audit-analyzer 6/0, audit-comparator 2/0, audit-consolidator 3/0, audit-scanner 7/0, audit-validator 10/1, confidence-calibrator 45/14, eval-docs-loader 5/0, eval-run-reporter 7/0, evidence-validator 106/14, reflect-reviewer 16/2, reuse-auditor 8/2, workflow-reviser 6/0. The `model` hits that are only prose (a table row, a description, the word "model" in an unrelated phrase) are not callers and are not listed below.
+
+## Per agent
+
+1. **audit-analyzer**: none found. No hit within 3 lines of "model".
+2. **audit-comparator**: none found.
+3. **audit-consolidator**: none found.
+4. **audit-scanner**: none found.
+5. **audit-validator**: none found. The one near-"model" hit, `src/superclaude/skills/sc-reflect-protocol/SKILL.md:622`, is a row of the agent table (role "10% random spot-check") and passes no model.
+6. **confidence-calibrator**: one caller picks a model class per call by a computed rule, so tier 1b never applies on that path.
+   - `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1219-1233` (section 11.3, "Blind calibration"): `LET calibrator_model_class ∈ {opus, sonnet, haiku, qwen, kimi, deepseek} \ reviewer_model_classes` (line 1227) chooses the calibrator's class from the classes the reviewers do not use. The same rule is copied at `src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md:139` (section header at :131). `SKILL.md:619` pairs the agent name with "calibrator-model" in the delegation table. These are one rule in three places, not three callers. The literal Agent-call argument is not written in these files: UNVERIFIED. This run of reflect (2026-12-01) started its calibrators with `model: opus` explicitly.
+   - `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:416` (step 3.5): spawns N calibrators with a kwarg list that has no model; line 414 (`--models` per-tier overrides) concerns the hypothesis agents, not the calibrators. No per-call model found.
+7. **eval-docs-loader**: none found.
+8. **eval-run-reporter**: none found.
+9. **evidence-validator**: none found. The near-"model" hits (`sc-reflect-protocol/SKILL.md:35`, `:1832`, `:1859`; `commands/reflect.md:144`, `:275`, `:285` and the plugin copies; `sc-pr-submit-protocol/refs/conflict-intent.md:10`) are prose about the final gate or about "no second model client"; none passes a model argument.
+10. **reflect-reviewer**: one caller passes a per-call model by design.
+    - `src/superclaude/skills/sc-reflect-protocol/SKILL.md:633` (section 7.1): "All reviewers are spawned as the fixed read-only `reflect-reviewer` agent-type", and the rotation table directly below gives each reviewer a model class: lines 641 (`sonnet, haiku`), 642 (`sonnet, haiku`, then qwen, kimi, deepseek or opus) and 643 (`sonnet, haiku, opus`). The same text is at `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md:88` and the table at `:100-102`. On the reflect Tier 2 path every reviewer therefore gets an alias per call and the frontmatter line is not used.
+    - The `/sc:workflow` re-review (`src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:71-72`) starts `reflect-reviewer` with no model: there the new frontmatter line applies.
+11. **reuse-auditor**: none found. The near-"model" hits (`sc-reflect-protocol/SKILL.md:550`, `:649`) describe the neighbour search and "new-agent discipline"; no model argument.
+12. **workflow-reviser**: none found. The only start is `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:63` ("started with `subagent_type` `workflow-reviser`", tools allowlist, fail closed); that line has no model.
+
+## Re-check of the retry protocol lines the spec names
+
+`src/superclaude/skills/sc-implement-protocol/refs/retry.md:187` and `:189` (read 2026-12-01) describe the launch alias and the header line of `implement-retry-adviser`: the Agent call's `model` is `opus` or the rung's own alias. That agent already says `model: inherit` and is not one of the 12. `retry.md` names none of the 12 agents (a name count of 0 for each).
+
+## Residual risk
+
+The environment variable `CLAUDE_CODE_SUBAGENT_MODEL`, and its forced form (`CLAUDE_CODE_SUBAGENT_MODEL_FORCE`), override the model of every subagent whatever the agent file or the call says. The repository cannot inventory what a person sets in their environment, so for such a person the new lines have no effect. Per-call aliases elsewhere (for example skills that start an agent with `sonnet`) are alias-only and also beat the frontmatter; the sweep above lists only the callers of these 12 agents.
diff --git a/.dev/issues/916/sweep-callers-tiers.sh b/.dev/issues/916/sweep-callers-tiers.sh
new file mode 100644
index 000000000..be533715b
--- /dev/null
+++ b/.dev/issues/916/sweep-callers-tiers.sh
@@ -0,0 +1,25 @@
+#!/usr/bin/env bash
+# Issue 916, second part: which callers pass a per-call `model` for one of the 12 agents moved to claude-gw-tier1b.
+# A per-call model beats the agent's frontmatter, so such a caller defeats the new line.
+# Method: plain-text match of each agent name in the five trees, keep a hit when the word "model" appears
+# within 3 lines of it. Read-only. Run from anywhere: bash .dev/issues/916/sweep-callers-tiers.sh
+set -u -o pipefail
+cd "$(git rev-parse --show-toplevel)" || exit 1
+names="audit-analyzer audit-comparator audit-consolidator audit-scanner audit-validator confidence-calibrator eval-docs-loader eval-run-reporter evidence-validator reflect-reviewer reuse-auditor workflow-reviser"
+trees="src/superclaude/skills src/superclaude/commands src/superclaude/cli plugins/superclaude/skills plugins/superclaude/commands"
+for n in $names; do
+  echo "== $n"
+  total=0
+  near=0
+  # shellcheck disable=SC2086
+  while IFS=: read -r file line _; do
+    [ -n "$file" ] || continue
+    total=$((total + 1))
+    lo=$((line > 3 ? line - 3 : 1))
+    if sed -n "${lo},$((line + 3))p" "$file" | grep -qiE '\bmodel\b|"model"|model:'; then
+      near=$((near + 1))
+      echo "  ${file}:${line}: $(sed -n "${line}p" "$file" | cut -c1-150)"
+    fi
+  done < <(grep -rnF --include='*.md' --include='*.py' --include='*.json' --include='*.yaml' --include='*.yml' --include='*.sh' -- "$n" $trees 2>/dev/null)
+  echo "  -- name hits: $total, within 3 lines of 'model': $near"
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
