3ffcb3698b69141c7cd2720ab142647a54cc9272
Review one task for spec compliance.

Task brief: ## Task 3: Write the "ledger" glossary

Depends on: Task 2

Add a glossary section to `docs/reference/review-panel-callers.md` with one row per concrete format: the runtime finding ledger (JSON schema `review-ledger/1`, in `src/superclaude/cli/review/ledger.py`, `ledger_cmd.py` and `merge_cmd.py`, states open, resolved_check, resolved, regressed and deferred, plus reviser state and the loop decision), the experiment ground-truth defect catalogue (`.dev/research/346-review-loop-experiments/p17/ledger.json`, known defects scored against final specs), the Recipe Ledger evidence format (`.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/scaffold/ledgerv1.py`, per-item OK, PROBLEM or UNSURE with quote checks, experimental code), and the stoprule sealed claim ledger (`src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, fenced `stoprule-ledger` JSON lines with seals). Each row has a "not interchangeable with" cell. Add a scope note: these are four verified examples, not the historical issue 487 four (Not known yet, the cross-compare is absent from the repository), and other ledgers exist (managed-execution `progress.md`, reflect's deviation ledger, the runtime-surface edge ledger and the reachability ledger), so "four meanings" is not a repository-wide count. Re-read each source file before writing its row; open each reflect diagnostic ledger's source first and cite its path, or leave it out of the note.

Acceptance criteria:
- The glossary has four concrete rows with source paths that exist, plus the scope note naming the unknown historical set and the other ledger kinds.
- The glossary asserts no format mapping, no migration and no claim about the finding-model unification planned later.
Global constraints:

- Scope: `docs/reference/review-panel-callers.md` is the only product file created or changed. Do not edit code, skills, prompts, commands, tests, the finding model or default engines, and do not create a second file under `docs/`.
- Facts come from the issue summary at `.dev/issues/998/issue-summary.md` and its analysis at `.dev/issues/998/analysis/analyze-review.md`, but every cited path, symbol and line is re-read from the checkout before it is written. The checkout equals `origin/integration` at `1148b90fab69851192de71e8073d09910b3e5d26`; the document names that commit and a date.
- The historical issue 487 cross-compare is not in the repository, so the exact four ledger meanings it meant are Not known yet. Document concrete formats only and never claim they are the historical four, and never invent a mapping between formats.
- The target length is about 300 lines. Keep section and symbol names beside every line range because line numbers drift.
- Outward actions are not part of this plan: no commit, no push, no pull request. The fork pull request follows the issue's approval rules and `/sc:pr-submit --monitor 3` after the owner approves.
- An unrelated failing G-A gate is recorded and escalated; it is never repaired by editing another file.
Start sha: 3ffcb3698b69141c7cd2720ab142647a54cc9272
Diff against the start snapshot (git diff 3ffcb3698b69141c7cd2720ab142647a54cc9272 <current tree>; read files on disk in /home/coder/workspaces/worktrees/IronClaude/issue-998 for full context):
diff --git a/docs/reference/review-panel-callers.md b/docs/reference/review-panel-callers.md
index 09ada5d56..e5fa13a30 100644
--- a/docs/reference/review-panel-callers.md
+++ b/docs/reference/review-panel-callers.md
@@ -44,3 +44,20 @@ The execution ledger `progress.md` that `/sc:implement` keeps is a different thi
 `src/superclaude/commands/spec-panel-stoprule.md` and `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` are tracked in the repository (committed by issue 1035). They keep their own sealed claim ledger, a fenced `stoprule-ledger` block of JSON lines in the report (skill section "The ledger", line 36), and a verdict that `scripts/stoprule.py` computes from it (skill description, line 3). This route is not an adapter to the shared `review-ledger/1` format and does not call `review merge` or `review ledger`.
 
 The review-loop wording of `spec-panel.md` changed in issue 1048 (merged as `f0dc30801`), so read the integration copy, not an older checkout.
+
+## Glossary: what "ledger" means here
+
+Four concrete formats, each checked in its own source. They are not interchangeable, and this page asserts no mapping or migration between them.
+
+| Format | Source | What it holds | Not interchangeable with |
+|---|---|---|---|
+| Runtime finding ledger, schema `review-ledger/1` | `src/superclaude/cli/review/ledger.py` (`SCHEMA`, line 17; `STATUSES`, line 19), `ledger_cmd.py`, `merge_cmd.py` | Review rounds and one row per finding. Row states: `open`, `resolved_check`, `resolved`, `regressed`, `deferred`. Reviser state and the loop decision PASS, REVISE or ESCALATE (`_decision`, lines 93-96). | The experiment answer key below: it holds findings reviewers emitted, not known defects. |
+| Experiment ground-truth defect catalogue | `.dev/research/346-review-loop-experiments/p17/ledger.json` | A `defects` list of known defects, each with `title`, `severity`, `spec_lines`, `quote`, `what_goes_wrong` and `is_fixed_when` (first entry, lines 4-18). It scores whether final specs fix known defects. | A reviewer's findings or any progress record. |
+| Recipe Ledger evidence format, `ledger-v1` (experimental code) | `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/scaffold/ledgerv1.py` (module docstring, lines 1-59) | One row per assigned item with a verdict OK, PROBLEM or UNSURE. `read` parses the ledger, `check` checks the quotes, `link_demote` links rows to findings. | The typed status store of `review-ledger/1`; it is experiment scaffolding. |
+| Stoprule sealed claim ledger | `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, section "The ledger" (lines 36-46) | A fenced `stoprule-ledger` block in the report, one JSON object per line: reviewer `claim`, `prior` and `checked` records, plus script records and seals. `scripts/stoprule.py` computes the verdict from it. | `review-ledger/1`, and any hand-written verdict line. |
+
+Scope of this glossary. These are four verified examples, not the four meanings that the historical issue 487 cross-compare used. That cross-compare is not in the repository, so its exact set is Not known yet. Other ledgers exist, so "four meanings" is not a repository-wide count:
+
+- the managed execution ledger `progress.md` of `/sc:implement` (`src/superclaude/skills/sc-implement-protocol/refs/ledger.md`);
+- the reflect reachability ledger (`src/superclaude/skills/sc-reflect-protocol/SKILL.md`, line 539, "schema §9.1");
+- the runtime-surface edge ledger rows described in `src/superclaude/skills/sc-reflect-protocol/refs/runtime-surface.md`, lines 106-108, which also names reflect's deviation ledger.
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/docs/reference/review-panel-callers.md b/docs/reference/review-panel-callers.md
index c4a1dd822..e5fa13a30 100644
--- a/docs/reference/review-panel-callers.md
+++ b/docs/reference/review-panel-callers.md
@@ -53,7 +53,7 @@ Four concrete formats, each checked in its own source. They are not interchangea
 |---|---|---|---|
 | Runtime finding ledger, schema `review-ledger/1` | `src/superclaude/cli/review/ledger.py` (`SCHEMA`, line 17; `STATUSES`, line 19), `ledger_cmd.py`, `merge_cmd.py` | Review rounds and one row per finding. Row states: `open`, `resolved_check`, `resolved`, `regressed`, `deferred`. Reviser state and the loop decision PASS, REVISE or ESCALATE (`_decision`, lines 93-96). | The experiment answer key below: it holds findings reviewers emitted, not known defects. |
 | Experiment ground-truth defect catalogue | `.dev/research/346-review-loop-experiments/p17/ledger.json` | A `defects` list of known defects, each with `title`, `severity`, `spec_lines`, `quote`, `what_goes_wrong` and `is_fixed_when` (first entry, lines 4-18). It scores whether final specs fix known defects. | A reviewer's findings or any progress record. |
-| Recipe Ledger evidence format, `ledger-v1` (experimental code) | `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/scaffold/ledgerv1.py` (module docstring, lines 1-40) | One row per assigned item with a verdict OK, PROBLEM or UNSURE, plus quote checks (`read`, `check`, `link_demote`). | The typed status store of `review-ledger/1`; it is experiment scaffolding. |
+| Recipe Ledger evidence format, `ledger-v1` (experimental code) | `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/scaffold/ledgerv1.py` (module docstring, lines 1-59) | One row per assigned item with a verdict OK, PROBLEM or UNSURE. `read` parses the ledger, `check` checks the quotes, `link_demote` links rows to findings. | The typed status store of `review-ledger/1`; it is experiment scaffolding. |
 | Stoprule sealed claim ledger | `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, section "The ledger" (lines 36-46) | A fenced `stoprule-ledger` block in the report, one JSON object per line: reviewer `claim`, `prior` and `checked` records, plus script records and seals. `scripts/stoprule.py` computes the verdict from it. | `review-ledger/1`, and any hand-written verdict line. |
 
 Scope of this glossary. These are four verified examples, not the four meanings that the historical issue 487 cross-compare used. That cross-compare is not in the repository, so its exact set is Not known yet. Other ledgers exist, so "four meanings" is not a repository-wide count:
Earlier blocking findings of this start (empty on the first review):
F1.1 ac=T3.AC1 at=.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/scaffold/ledgerv1.py:59 anchor=ledgerv1.py:59 chk=n,y,n,n family=cite-range fix=Change "lines 1-40" to "lines 1-59" and do not call read a quote check: The docstring runs to line 59, so the cited range cuts off link_demote and promote.
Saved-probe re-check hit locations (may be empty): docs/reference/review-panel-callers.md lines-N-M cites; only the ledgerv1.py range was wrong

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
