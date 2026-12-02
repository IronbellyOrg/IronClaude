ae45778d5ae2cfff79e95e0aea68ac08b86bc407
Review one task for spec compliance.

Task brief: ## Task 2: Add the other helper routes and the stoprule sibling

Depends on: Task 1

Extend `docs/reference/review-panel-callers.md` with a short section titled so a reader sees the four-row table covers the panel-resolution routes, not every helper reference. List the other review-helper references found in `src/superclaude/skills/sc-implement-protocol/SKILL.md`, `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` and `src/superclaude/agents/rf-qa.md` (re-grep each file for the exact review-helper wording and line before listing it; state in one line that execution `progress.md` is a different thing from the review ledger). Add the stoprule sibling route: `src/superclaude/commands/spec-panel-stoprule.md` and `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` (committed by issue 1035) keep a sealed claim ledger and a script-computed verdict, and are not an adapter to the shared `review-ledger/1` format. Mention in one line that the review-loop wording of spec-panel changed in issue 1048, so readers use integration and not an older copy.

Acceptance criteria:
- The new section names the three implement-related files and the two stoprule files with a verified location in each, and says which routes are not panel-resolution routes.
- The text says the stoprule ledger is separate from `review-ledger/1` and is already tracked in the repository.
Global constraints:

- Scope: `docs/reference/review-panel-callers.md` is the only product file created or changed. Do not edit code, skills, prompts, commands, tests, the finding model or default engines, and do not create a second file under `docs/`.
- Facts come from the issue summary at `.dev/issues/998/issue-summary.md` and its analysis at `.dev/issues/998/analysis/analyze-review.md`, but every cited path, symbol and line is re-read from the checkout before it is written. The checkout equals `origin/integration` at `1148b90fab69851192de71e8073d09910b3e5d26`; the document names that commit and a date.
- The historical issue 487 cross-compare is not in the repository, so the exact four ledger meanings it meant are Not known yet. Document concrete formats only and never claim they are the historical four, and never invent a mapping between formats.
- The target length is about 300 lines. Keep section and symbol names beside every line range because line numbers drift.
- Outward actions are not part of this plan: no commit, no push, no pull request. The fork pull request follows the issue's approval rules and `/sc:pr-submit --monitor 3` after the owner approves.
- An unrelated failing G-A gate is recorded and escalated; it is never repaired by editing another file.
Start sha: ae45778d5ae2cfff79e95e0aea68ac08b86bc407
Diff against the start snapshot (git diff ae45778d5ae2cfff79e95e0aea68ac08b86bc407 <current tree>; read files on disk in /home/coder/workspaces/worktrees/IronClaude/issue-998 for full context):
diff --git a/docs/reference/review-panel-callers.md b/docs/reference/review-panel-callers.md
index 0c26655b9..09ada5d56 100644
--- a/docs/reference/review-panel-callers.md
+++ b/docs/reference/review-panel-callers.md
@@ -27,6 +27,20 @@ Every row is an instruction that an agent follows, not a Python import: the kern
 | workflow | `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, section "Wave 4 — Reflect" (line 87), invocation at line 91: `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` with defaults for every other flag and no `--remediate`. | Workflow has no direct arrow to the kernel. The call reaches reflect's default engine, which is `legacy`, so it does not call the panel. When the workflow depth is `quick` the call adds `--depth quick`, so the review stays in Tier 1 and never reaches the panel (line 91). The call is advisory (line 95). | Reflect's legacy engine and its stable contract. Workflow's own `status` is never changed by findings (line 95). |
 | cli-eval | `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, section "W2 — Critique with the multi-expert panel (REUSE)" (line 81). The call is at lines 83-84: the `/sc:spec-panel` command with `@<stem>-spec.md --mode critique --focus requirements,architecture`. Line 85 only tells the agent to fold findings back, and line 86 adds the `--unattended` flags. | CREATE path only. spec-panel is command-only: there is no `sc:spec-panel` skill (lines 83-84), and under `--unattended` it runs as a command, never through the `Skill` tool (line 86). The route reaches the kernel indirectly, through the spec-panel row above. | Whatever the spec-panel route decides; cli-eval only folds the findings back into the design spec (line 85). |
 
-## What this table is not
+## Other helper routes (not panel-resolution routes)
 
-It covers the panel-resolution routes of the issue's four callers, not every file that mentions a review helper. The next section lists the others.
+The four-row table covers the panel-resolution routes only. Three more files call other review helpers, and none of them resolves a panel:
+
+| File | Helper it calls | Where |
+|---|---|---|
+| `src/superclaude/skills/sc-implement-protocol/SKILL.md` | `superclaude review safety-scan <notes file>` | Section "Done", paragraph "Follow-up print (record and print only)", command at line 204. |
+| `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` | `superclaude review safety-scan <notes file>` | Section "Completion: fresh FINAL, then archive", paragraph "Follow-up print (record and print only)", command at line 65. |
+| `src/superclaude/agents/rf-qa.md` | `superclaude review fixcheck --file <edited file> ...` | Paragraph "Pre-handback step for the fix agent (L2)", line 399. |
+
+The execution ledger `progress.md` that `/sc:implement` keeps is a different thing from the review ledger `review-ledger/1`.
+
+## Sibling route: spec-panel-stoprule
+
+`src/superclaude/commands/spec-panel-stoprule.md` and `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` are tracked in the repository (committed by issue 1035). They keep their own sealed claim ledger, a fenced `stoprule-ledger` block of JSON lines in the report (skill section "The ledger", line 36), and a verdict that `scripts/stoprule.py` computes from it (skill description, line 3). This route is not an adapter to the shared `review-ledger/1` format and does not call `review merge` or `review ledger`.
+
+The review-loop wording of `spec-panel.md` changed in issue 1048 (merged as `f0dc30801`), so read the integration copy, not an older checkout.
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/docs/reference/review-panel-callers.md b/docs/reference/review-panel-callers.md
index 66020e062..09ada5d56 100644
--- a/docs/reference/review-panel-callers.md
+++ b/docs/reference/review-panel-callers.md
@@ -37,7 +37,7 @@ The four-row table covers the panel-resolution routes only. Three more files cal
 | `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` | `superclaude review safety-scan <notes file>` | Section "Completion: fresh FINAL, then archive", paragraph "Follow-up print (record and print only)", command at line 65. |
 | `src/superclaude/agents/rf-qa.md` | `superclaude review fixcheck --file <edited file> ...` | Paragraph "Pre-handback step for the fix agent (L2)", line 399. |
 
-The execution ledger `progress.md` that `/sc:implement` keeps is a different thing from the review ledger `review-ledger/1`; see the glossary below.
+The execution ledger `progress.md` that `/sc:implement` keeps is a different thing from the review ledger `review-ledger/1`.
 
 ## Sibling route: spec-panel-stoprule
 
Earlier blocking findings of this start (empty on the first review):
F1.1 ac=scope at=docs/reference/review-panel-callers.md:40 anchor=docs/reference/review-panel-callers.md:40 chk=n,y,n,n family=dangling-xref fix=drop or repoint "see the glossary below": The sentence sends the reader to a glossary that does not exist in the delivered file.
Saved-probe re-check hit locations (may be empty): docs/reference/review-panel-callers.md:3 (glossary|below match, line 3 is unrelated wording)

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
