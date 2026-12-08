b80b2d63eaa0c415f0f7f17fd92518c884dddb6d
Review one task for spec compliance.

Task brief: ## Task 4: Add the retired surfaces and the absent optional modules

Depends on: Task 3

Add two short sections to `docs/reference/review-panel-callers.md`. First, retired surfaces: the cli-portify package, command, skill and main registration removed by PR 629, the roadmap, tasklist and sprint family removed by PR 632, and installed-file retirement introduced by PR 633, with `src/superclaude/cli/install_retired_data.py` as the on-disk evidence (re-read it and list the tasklist and cli-portify command and skill entries it names). State that ordinary tasklist documents produced by workflow remain valid. Second, optional review commands: `lint_cmd` and `estimate_cmd` are named at `src/superclaude/cli/review/__init__.py` lines 24-25, no matching module files exist in `src/superclaude/cli/review/`, and the loader at line 33 skips an absent optional module while re-raising a missing dependency inside an existing one. Say who owns the placeholders is Not known yet, and that RP-2 neither implements nor removes them.

Acceptance criteria:
- The retired-surfaces section names the cli-portify and tasklist surfaces and cites `src/superclaude/cli/install_retired_data.py` after reading it.
- The optional-modules section names `lint_cmd` and `estimate_cmd`, confirms by listing `src/superclaude/cli/review/` that both module files are absent, and explains the skip rule.
Global constraints:

- Scope: `docs/reference/review-panel-callers.md` is the only product file created or changed. Do not edit code, skills, prompts, commands, tests, the finding model or default engines, and do not create a second file under `docs/`.
- Facts come from the issue summary at `.dev/issues/998/issue-summary.md` and its analysis at `.dev/issues/998/analysis/analyze-review.md`, but every cited path, symbol and line is re-read from the checkout before it is written. The checkout equals `origin/integration` at `1148b90fab69851192de71e8073d09910b3e5d26`; the document names that commit and a date.
- The historical issue 487 cross-compare is not in the repository, so the exact four ledger meanings it meant are Not known yet. Document concrete formats only and never claim they are the historical four, and never invent a mapping between formats.
- The target length is about 300 lines. Keep section and symbol names beside every line range because line numbers drift.
- Outward actions are not part of this plan: no commit, no push, no pull request. The fork pull request follows the issue's approval rules and `/sc:pr-submit --monitor 3` after the owner approves.
- An unrelated failing G-A gate is recorded and escalated; it is never repaired by editing another file.
Start sha: b80b2d63eaa0c415f0f7f17fd92518c884dddb6d
Diff against the start snapshot (git diff b80b2d63eaa0c415f0f7f17fd92518c884dddb6d <current tree>; read files on disk in /home/coder/workspaces/worktrees/IronClaude/issue-998 for full context):
diff --git a/docs/reference/review-panel-callers.md b/docs/reference/review-panel-callers.md
index e5fa13a30..8726fcf83 100644
--- a/docs/reference/review-panel-callers.md
+++ b/docs/reference/review-panel-callers.md
@@ -61,3 +61,22 @@ Scope of this glossary. These are four verified examples, not the four meanings
 - the managed execution ledger `progress.md` of `/sc:implement` (`src/superclaude/skills/sc-implement-protocol/refs/ledger.md`);
 - the reflect reachability ledger (`src/superclaude/skills/sc-reflect-protocol/SKILL.md`, line 539, "schema §9.1");
 - the runtime-surface edge ledger rows described in `src/superclaude/skills/sc-reflect-protocol/refs/runtime-surface.md`, lines 106-108, which also names reflect's deviation ledger.
+
+## Retired command surfaces
+
+These command and skill surfaces no longer ship, so do not look for them as review callers:
+
+- cli-portify: the `cli_portify` package, its command, skill and registration were removed by PR 629 (commit `956f49642`).
+- The roadmap, tasklist and sprint family was removed by PR 632 (commit `af5fb69eb`).
+- PR 633 (commit `ccd724c6b`) added retirement of the installed copies of such files.
+
+The on-disk evidence is `src/superclaude/cli/install_retired_data.py` (generated, source tags v5.0.0 and v6.0.0). It lists, among others:
+
+- commands: `cli-portify` (line 16), `roadmap` (line 22), `tasklist` (line 25) and `validate-roadmap` (line 27) in `RETIRED_COMMANDS`;
+- skills: `sc-cli-portify-protocol` (line 52), `sc-roadmap-protocol` (line 63), `sc-tasklist-protocol` (line 72) and `roadmap` (line 49) in `RETIRED_SKILLS`.
+
+Ordinary tasklist documents that `/sc:workflow` produces are not retired and stay valid; only the old command and skill surfaces are.
+
+## Optional review commands that are absent
+
+`src/superclaude/cli/review/__init__.py` names `lint_cmd` and `estimate_cmd` in its module tuple (lines 24-25). No `lint_cmd.py` or `estimate_cmd.py` exists in `src/superclaude/cli/review/` at the checked commit, so neither command is registered. The loader (line 33 onward) skips a module that is absent (`ModuleNotFoundError` for that exact module name, lines 34-37) and re-raises a missing dependency inside a module that does exist. Who owns these placeholders is Not known yet. This page's issue neither implements nor removes them.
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
