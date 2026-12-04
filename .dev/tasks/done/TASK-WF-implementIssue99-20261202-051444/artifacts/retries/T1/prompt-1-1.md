ca3e78d44cbe937e938b1240a479ff41cc47fc14
Review one task for spec compliance.

Task brief: ## Task 1: Create the document with the entry layer and the four caller routes

Create `docs/reference/review-panel-callers.md`. Open with the checked commit (`1148b90fab69851192de71e8073d09910b3e5d26`), the check date and a one-paragraph purpose. Add a section on the shared CLI layer: `src/superclaude/cli/review/__init__.py` (creates the review Click group and loads optional command modules), `panel_cmd.py` and `panel.py` (panel resolution), `merge_cmd.py` and `ledger_cmd.py` with `ledger.py` (rounds, finding status and the PASS, REVISE or ESCALATE decision), and `telemetry.py` (the separate `review-telemetry/1` record). Add a caller table with these four routes, each with its checked chain, its activation condition and who decides the verdict:

- spec-panel: `src/superclaude/commands/spec-panel.md` has a hard gate on `src/superclaude/rules/prompts/document_review_loop_prompts.md`, whose Review panel section tells the agent to run `review panel resolve`, `review merge` and `review ledger revise`. This is agent-run CLI orchestration, not a Python import.
- reflect shadow: `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 4.3a, only for UC-1, only on a final Tier 2 and only with `--t2-engine shadow`; the default `legacy` never calls the panel, UC-2 accepts and ignores the flag, and legacy debate with the stable contract remains the verdict authority.
- workflow: `src/superclaude/skills/sc-workflow-protocol/SKILL.md` Wave 4 calls `/sc:reflect --mode pre` with default flags, so it reaches the legacy engine; quick-depth workflow stays Tier 1 and never calls the panel. State that workflow has no direct arrow to the kernel.
- cli-eval: `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md` CREATE W2 runs the `/sc:spec-panel` command (command-only, no skill), so it reaches the helpers through spec-panel. The call sits at lines 83-86; line 85 alone is explanatory text.

Acceptance criteria:
- `docs/reference/review-panel-callers.md` exists with the commit, the date, the entry-layer section and a four-row caller table that has columns for chain, condition and verdict authority.
- Each of the four rows states its condition exactly as above (shadow only on UC-1 final Tier 2, workflow default is legacy reflect, quick stays Tier 1, cli-eval is indirect through the command).
- Every `file:line` or section reference in the new text was read from the file on disk while writing it.
Global constraints:

- Scope: `docs/reference/review-panel-callers.md` is the only product file created or changed. Do not edit code, skills, prompts, commands, tests, the finding model or default engines, and do not create a second file under `docs/`.
- Facts come from the issue summary at `.dev/issues/998/issue-summary.md` and its analysis at `.dev/issues/998/analysis/analyze-review.md`, but every cited path, symbol and line is re-read from the checkout before it is written. The checkout equals `origin/integration` at `1148b90fab69851192de71e8073d09910b3e5d26`; the document names that commit and a date.
- The historical issue 487 cross-compare is not in the repository, so the exact four ledger meanings it meant are Not known yet. Document concrete formats only and never claim they are the historical four, and never invent a mapping between formats.
- The target length is about 300 lines. Keep section and symbol names beside every line range because line numbers drift.
- Outward actions are not part of this plan: no commit, no push, no pull request. The fork pull request follows the issue's approval rules and `/sc:pr-submit --monitor 3` after the owner approves.
- An unrelated failing G-A gate is recorded and escalated; it is never repaired by editing another file.
Start sha: ca3e78d44cbe937e938b1240a479ff41cc47fc14
Diff against the start snapshot (git diff ca3e78d44cbe937e938b1240a479ff41cc47fc14 <current tree>; read files on disk in /home/coder/workspaces/worktrees/IronClaude/issue-998 for full context):
diff --git a/docs/reference/review-panel-callers.md b/docs/reference/review-panel-callers.md
new file mode 100644
index 000000000..0c26655b9
--- /dev/null
+++ b/docs/reference/review-panel-callers.md
@@ -0,0 +1,32 @@
+# Review panel: caller map and entry points
+
+Checked against `origin/integration` at commit `1148b90fab69851192de71e8073d09910b3e5d26` on 2026-12-02. Line numbers drift, so every line range below sits beside a section or symbol name; reread the target when they disagree.
+
+This page shows how four callers (spec-panel, reflect shadow, workflow, cli-eval) reach the shared review helpers in `src/superclaude/cli/review/`, under which conditions, and who decides the verdict. It also explains the different meanings of "ledger" in this repository, the retired command surfaces and two optional review command modules that are named but absent. It documents; it changes no code, skill, prompt, test, finding model or default engine.
+
+## Shared CLI layer (`src/superclaude/cli/review/`)
+
+| File | Role |
+|---|---|
+| `__init__.py` | Creates the `review` Click group (`review_group`, lines 14-16), then imports each name in the tuple at lines 19-31 and registers its `command` (lines 32-38). Modules are optional: an absent one is skipped. |
+| `panel_cmd.py`, `panel.py` | `review panel resolve` and `review panel validate` (`resolve_cmd`, `validate_cmd`). `panel.py` loads the panel template and tier file and resolves them into the reviewer list (`resolve`, schema `review-panel-resolution/1`). |
+| `merge_cmd.py` | `review merge`: merges the reviewer reports of one round into the ledger and prints verdict, decision and Reviser brief ids as JSON (`command`, calls `merge_round`, then saves the ledger). |
+| `ledger_cmd.py`, `ledger.py` | `review ledger revise`, `defer`, `verdict` and `capture` (`ledger_cmd.py`). `ledger.py` owns the typed finding rows and statuses (`STATUSES`) and the loop decision PASS, REVISE or ESCALATE (`_decision`, lines 93-96, `merge_round`, `apply_revision`). Only these commands change a finding's status. |
+| `telemetry.py` | A separate `review-telemetry/1` record (`SCHEMA_VERSION`, line 17). It is not another name for the finding ledger. |
+
+Other modules in the same package (`cluster_cmd.py`, `verify_cmd.py`, `manifest_cmd.py`, `safety_cmd.py`, `fixcheck_cmd.py`, `telemetry_cmd.py`) are registered the same way. The reflect shadow route calls `manifest`, `cluster` and `verify-citations` from this list.
+
+## Caller table (panel-resolution routes)
+
+Every row is an instruction that an agent follows, not a Python import: the kernel is reached by an agent running `superclaude review ...` commands.
+
+| Caller | Checked chain | Condition | Who decides the verdict |
+|---|---|---|---|
+| spec-panel | `src/superclaude/commands/spec-panel.md`, section "Review-loop prompts (hard gate)" (lines 266-268) requires reading `src/superclaude/rules/prompts/document_review_loop_prompts.md`. Its section "Review panel" (line 68, text at line 70) tells the agent to run `superclaude review panel resolve`, `superclaude review merge` and `superclaude review ledger revise`. | Before any re-review and before writing or accepting a review or revise brief. If the `superclaude` command is not installed, one reviewer runs and the loop summary says so (same section). | The merged report and the ledger the scripts keep give the verdict and the Reviser brief ids (prompt, section "Review panel"). |
+| reflect shadow | `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, section 4.3a "T2 engine selection" (line 309). Shadow-mode steps (line 338 onward) run `review panel resolve` (step 1, line 340), `review manifest init` and `advance`, `review cluster` and `review verify-citations` (step 6, line 345). | UC-1 only, only after the final tier is 2 (line 313), and only with `--t2-engine shadow`. The default `legacy` never calls the panel (line 311). UC-2 accepts and ignores the flag (line 311). `--depth quick`, `--tier 1`, `--no-escalate` and a T1 run stopped by the rubric never read the flag (rule D1, line 317). | The legacy Tier 2 rotation and the Wave 4 debate stay authoritative; contract 1.9.0 is unchanged (line 311, line 338). Shadow only adds measurement under `<output>/panel/` and telemetry. |
+| workflow | `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, section "Wave 4 — Reflect" (line 87), invocation at line 91: `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` with defaults for every other flag and no `--remediate`. | Workflow has no direct arrow to the kernel. The call reaches reflect's default engine, which is `legacy`, so it does not call the panel. When the workflow depth is `quick` the call adds `--depth quick`, so the review stays in Tier 1 and never reaches the panel (line 91). The call is advisory (line 95). | Reflect's legacy engine and its stable contract. Workflow's own `status` is never changed by findings (line 95). |
+| cli-eval | `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, section "W2 — Critique with the multi-expert panel (REUSE)" (line 81). The call is at lines 83-84: the `/sc:spec-panel` command with `@<stem>-spec.md --mode critique --focus requirements,architecture`. Line 85 only tells the agent to fold findings back, and line 86 adds the `--unattended` flags. | CREATE path only. spec-panel is command-only: there is no `sc:spec-panel` skill (lines 83-84), and under `--unattended` it runs as a command, never through the `Skill` tool (line 86). The route reaches the kernel indirectly, through the spec-panel row above. | Whatever the spec-panel route decides; cli-eval only folds the findings back into the design spec (line 85). |
+
+## What this table is not
+
+It covers the panel-resolution routes of the issue's four callers, not every file that mentions a review helper. The next section lists the others.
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

Codegraph context: index_state: fresh, checked_at: 2026-12-02T05:30:49Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-998, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-998. call codegraph only when index_state: fresh, never to widen scope. Q2b: docs-only change, no symbol dependents (Grep/Read floor).
