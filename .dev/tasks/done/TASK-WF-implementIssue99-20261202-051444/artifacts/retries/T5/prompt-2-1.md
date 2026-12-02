c6ac7868b5285f097c9ece9fda9270c8ac3ccaa0
Review one task for spec compliance.

Task brief: ## Task 5: Re-check every reference in the document against the checkout

Depends on: Task 4

Open `docs/reference/review-panel-callers.md` and, for every cited path, section name and line range, read the target and fix the document text where the target differs. Confirm that each claimed call is a real instruction or registration, not a mention in a test, comment or working note. Confirm that the checkout is still at the commit named in the document with `git rev-parse HEAD origin/integration` and, if `origin/integration` moved, either reread the changed targets or update the commit and date. Check the status of pull requests 951 and 953 (both open when the issue was checked; use `gh pr view <n> --repo IronbellyOrg/IronClaude --json state`) and note a merge in the document only if one happened. Record the checked references and outcomes in `./artifacts/t5-reference-check.md`.

Acceptance criteria:
- `./artifacts/t5-reference-check.md` lists every cited reference with its checked result, and the document has no reference the check marks wrong.
- The commit and date in the document match the commit actually checked.
Global constraints:

- Scope: `docs/reference/review-panel-callers.md` is the only product file created or changed. Do not edit code, skills, prompts, commands, tests, the finding model or default engines, and do not create a second file under `docs/`.
- Facts come from the issue summary at `.dev/issues/998/issue-summary.md` and its analysis at `.dev/issues/998/analysis/analyze-review.md`, but every cited path, symbol and line is re-read from the checkout before it is written. The checkout equals `origin/integration` at `1148b90fab69851192de71e8073d09910b3e5d26`; the document names that commit and a date.
- The historical issue 487 cross-compare is not in the repository, so the exact four ledger meanings it meant are Not known yet. Document concrete formats only and never claim they are the historical four, and never invent a mapping between formats.
- The target length is about 300 lines. Keep section and symbol names beside every line range because line numbers drift.
- Outward actions are not part of this plan: no commit, no push, no pull request. The fork pull request follows the issue's approval rules and `/sc:pr-submit --monitor 3` after the owner approves.
- An unrelated failing G-A gate is recorded and escalated; it is never repaired by editing another file.
Start sha: c6ac7868b5285f097c9ece9fda9270c8ac3ccaa0
Diff against the start snapshot (git diff c6ac7868b5285f097c9ece9fda9270c8ac3ccaa0 <current tree>; read files on disk in /home/coder/workspaces/worktrees/IronClaude/issue-998 for full context):
diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/artifacts/t5-reference-check.md b/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/artifacts/t5-reference-check.md
new file mode 100644
index 000000000..52cd7a1c8
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/artifacts/t5-reference-check.md
@@ -0,0 +1,26 @@
+# T5 reference check for docs/reference/review-panel-callers.md
+
+Checked 2026-12-02 against HEAD = origin/integration = 1148b90fab69851192de71e8073d09910b3e5d26 (the commit named in the document, line 3).
+Method: every cited path tested with `[ -e ]`, every cited line read with `sed -n`, and each claimed call read as an instruction or registration (not a test, comment or working note).
+
+| Reference | Result |
+|---|---|
+| `src/superclaude/cli/review/__init__.py` lines 14, 24, 25, 33 (group, `lint_cmd`, `estimate_cmd`, import loader) | OK |
+| `lint_cmd.py`, `estimate_cmd.py` in `src/superclaude/cli/review/` | ABSENT, as the document says |
+| `panel_cmd.py`, `panel.py`, `merge_cmd.py`, `ledger_cmd.py`, `ledger.py`, `telemetry.py`, `telemetry_cmd.py`, `cluster_cmd.py`, `verify_cmd.py`, `manifest_cmd.py`, `safety_cmd.py`, `fixcheck_cmd.py` | OK, all exist |
+| `ledger.py` line 17 (`SCHEMA = "review-ledger/1"`), 19 (`STATUSES`), 93-96 (`_decision`) | OK |
+| `telemetry.py` line 17 (`SCHEMA_VERSION = "review-telemetry/1"`) | OK |
+| `spec-panel.md` line 266 heading "Review-loop prompts (hard gate)", 268 instruction | OK (instruction in the command) |
+| `document_review_loop_prompts.md` line 68 heading "Review panel", text line 70 (resolve, merge, ledger revise) | OK (instruction text) |
+| `sc-reflect-protocol/SKILL.md` lines 309, 311, 313, 317, 338, 340, 345 | OK (each is protocol instruction text) |
+| `sc-workflow-protocol/SKILL.md` lines 87, 91, 95 | OK (Wave 4 instruction; call with defaults, quick adds `--depth quick`) |
+| `sc-cli-eval-protocol/SKILL.md` lines 81, 83-84, 85, 86 | OK (command call at 83-84) |
+| `sc-implement-protocol/SKILL.md` lines 197 and 204; `refs/managed-workspace.md` lines 46 and 65; `rf-qa.md` line 399; `rf-qa-qualitative.md` line 806 (found by the T5 review; a search of `src/superclaude/**/*.md` for `superclaude review ` lists exactly six files, all now cited) | OK |
+| `sc-spec-panel-stoprule-protocol/SKILL.md` lines 3, 36; `commands/spec-panel-stoprule.md`; `scripts/stoprule.py` | OK, all tracked (`git ls-files`) |
+| `install_retired_data.py` lines 16, 22, 25, 27, 49, 52, 63, 72 | OK |
+| Commits `956f49642` (#629), `af5fb69eb` (#632), `ccd724c6b` (#633), `f0dc30801` (#1048), `5d5040099` (#1035) | OK, subjects match |
+| `p17/ledger.json` lines 4-18; `ledgerv1.py` docstring lines 1-59; `runtime-surface.md` lines 106-108; reflect `SKILL.md` line 539; `refs/ledger.md` | OK (read by the T3 review and again here) |
+
+Pull requests 951 and 953 (checked with `gh pr view <n> --repo IronbellyOrg/IronClaude --json state`): both OPEN. The document does not mention them, so it needs no change.
+
+Result: no reference is marked wrong. One wording fix made during this check: the sentence "This page's issue neither implements nor removes them" became "This page documents them; it neither implements nor removes them."
diff --git a/docs/reference/review-panel-callers.md b/docs/reference/review-panel-callers.md
index 8726fcf83..7d1130955 100644
--- a/docs/reference/review-panel-callers.md
+++ b/docs/reference/review-panel-callers.md
@@ -29,13 +29,14 @@ Every row is an instruction that an agent follows, not a Python import: the kern
 
 ## Other helper routes (not panel-resolution routes)
 
-The four-row table covers the panel-resolution routes only. Three more files call other review helpers, and none of them resolves a panel:
+The four-row table covers the panel-resolution routes only. Four more files call other review helpers, and none of them resolves a panel (a search of `src/superclaude/**/*.md` for `superclaude review ` finds only these four, the prompt file and the reflect skill above):
 
 | File | Helper it calls | Where |
 |---|---|---|
 | `src/superclaude/skills/sc-implement-protocol/SKILL.md` | `superclaude review safety-scan <notes file>` | Section "Done", paragraph "Follow-up print (record and print only)", command at line 204. |
 | `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` | `superclaude review safety-scan <notes file>` | Section "Completion: fresh FINAL, then archive", paragraph "Follow-up print (record and print only)", command at line 65. |
 | `src/superclaude/agents/rf-qa.md` | `superclaude review fixcheck --file <edited file> ...` | Paragraph "Pre-handback step for the fix agent (L2)", line 399. |
+| `src/superclaude/agents/rf-qa-qualitative.md` | `superclaude review fixcheck --file <edited file> ...` | Same paragraph, line 806. |
 
 The execution ledger `progress.md` that `/sc:implement` keeps is a different thing from the review ledger `review-ledger/1`.
 
@@ -79,4 +80,4 @@ Ordinary tasklist documents that `/sc:workflow` produces are not retired and sta
 
 ## Optional review commands that are absent
 
-`src/superclaude/cli/review/__init__.py` names `lint_cmd` and `estimate_cmd` in its module tuple (lines 24-25). No `lint_cmd.py` or `estimate_cmd.py` exists in `src/superclaude/cli/review/` at the checked commit, so neither command is registered. The loader (line 33 onward) skips a module that is absent (`ModuleNotFoundError` for that exact module name, lines 34-37) and re-raises a missing dependency inside a module that does exist. Who owns these placeholders is Not known yet. This page's issue neither implements nor removes them.
+`src/superclaude/cli/review/__init__.py` names `lint_cmd` and `estimate_cmd` in its module tuple (lines 24-25). No `lint_cmd.py` or `estimate_cmd.py` exists in `src/superclaude/cli/review/` at the checked commit, so neither command is registered. The loader (line 33 onward) skips a module that is absent (`ModuleNotFoundError` for that exact module name, lines 34-37) and re-raises a missing dependency inside a module that does exist. Who owns these placeholders is Not known yet. This page documents them; it neither implements nor removes them.
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/artifacts/t5-reference-check.md b/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/artifacts/t5-reference-check.md
index 6874b45d5..52cd7a1c8 100644
--- a/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/artifacts/t5-reference-check.md
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/artifacts/t5-reference-check.md
@@ -15,7 +15,7 @@ Method: every cited path tested with `[ -e ]`, every cited line read with `sed -
 | `sc-reflect-protocol/SKILL.md` lines 309, 311, 313, 317, 338, 340, 345 | OK (each is protocol instruction text) |
 | `sc-workflow-protocol/SKILL.md` lines 87, 91, 95 | OK (Wave 4 instruction; call with defaults, quick adds `--depth quick`) |
 | `sc-cli-eval-protocol/SKILL.md` lines 81, 83-84, 85, 86 | OK (command call at 83-84) |
-| `sc-implement-protocol/SKILL.md` lines 197 and 204; `refs/managed-workspace.md` lines 46 and 65; `rf-qa.md` line 399 | OK |
+| `sc-implement-protocol/SKILL.md` lines 197 and 204; `refs/managed-workspace.md` lines 46 and 65; `rf-qa.md` line 399; `rf-qa-qualitative.md` line 806 (found by the T5 review; a search of `src/superclaude/**/*.md` for `superclaude review ` lists exactly six files, all now cited) | OK |
 | `sc-spec-panel-stoprule-protocol/SKILL.md` lines 3, 36; `commands/spec-panel-stoprule.md`; `scripts/stoprule.py` | OK, all tracked (`git ls-files`) |
 | `install_retired_data.py` lines 16, 22, 25, 27, 49, 52, 63, 72 | OK |
 | Commits `956f49642` (#629), `af5fb69eb` (#632), `ccd724c6b` (#633), `f0dc30801` (#1048), `5d5040099` (#1035) | OK, subjects match |
diff --git a/docs/reference/review-panel-callers.md b/docs/reference/review-panel-callers.md
index 92b4eb24f..7d1130955 100644
--- a/docs/reference/review-panel-callers.md
+++ b/docs/reference/review-panel-callers.md
@@ -29,13 +29,14 @@ Every row is an instruction that an agent follows, not a Python import: the kern
 
 ## Other helper routes (not panel-resolution routes)
 
-The four-row table covers the panel-resolution routes only. Three more files call other review helpers, and none of them resolves a panel:
+The four-row table covers the panel-resolution routes only. Four more files call other review helpers, and none of them resolves a panel (a search of `src/superclaude/**/*.md` for `superclaude review ` finds only these four, the prompt file and the reflect skill above):
 
 | File | Helper it calls | Where |
 |---|---|---|
 | `src/superclaude/skills/sc-implement-protocol/SKILL.md` | `superclaude review safety-scan <notes file>` | Section "Done", paragraph "Follow-up print (record and print only)", command at line 204. |
 | `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` | `superclaude review safety-scan <notes file>` | Section "Completion: fresh FINAL, then archive", paragraph "Follow-up print (record and print only)", command at line 65. |
 | `src/superclaude/agents/rf-qa.md` | `superclaude review fixcheck --file <edited file> ...` | Paragraph "Pre-handback step for the fix agent (L2)", line 399. |
+| `src/superclaude/agents/rf-qa-qualitative.md` | `superclaude review fixcheck --file <edited file> ...` | Same paragraph, line 806. |
 
 The execution ledger `progress.md` that `/sc:implement` keeps is a different thing from the review ledger `review-ledger/1`.
 
Earlier blocking findings of this start (empty on the first review):
F1.1 ac=scope at=docs/reference/review-panel-callers.md:32 anchor=src/superclaude/agents/rf-qa-qualitative.md:806 chk=n,y,n,n family=helper-routes-completeness fix=add rf-qa-qualitative.md as a row and say four files: The document says three more files call other review helpers, but rf-qa-qualitative.md:806 has the same fixcheck instruction.
Saved-probe re-check hit locations (may be empty): docs/reference/review-panel-callers.md:32 (more files)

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
