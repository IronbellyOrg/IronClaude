8d0ed6c8264eb8032cbc3bbab7d42a911b9ffdd7
Review one task for spec compliance.

Task brief: ## Task 8: Wire the reference into SKILL.md within the line budget

Depends on: Task 7

Edit `src/superclaude/skills/sc-implement-protocol/SKILL.md`, then copy it to `plugins/superclaude/skills/sc-implement-protocol/SKILL.md`. Requirements UI-02, UI-25 and the line budget. Add exactly these changes: one load line after line 18, in the form of the line that loads `refs/managed-workspace.md` (line 20): when the invocation carries `--unattended`, also load `refs/unattended.md`, which replaces the named clauses of the protocol for that run only; the STOP table row `E-PLAN-NOT-REVIEWED` (trigger: the plan-review gate refused; product writes none; ledger none; contract only); an in-place edit of the "No other `E-*` codes" sentence (line 54) so that it names the new row; an in-place edit of Wave 0 step 1 (line 60) so that it lists `--unattended`, `--report-dir`, `--plan-review` and `--plan-only` as known options, valid only with `--unattended`, adds `--waive-plan-review` to that list (OD-3, confirmed; C-1), and states the refusals for an attended run in the same edit, inside the 230-line cap and the growth of at most 9 lines (MF-2, OD-3): when `--report-dir`, `--plan-review` or `--plan-only` appears without `--unattended` the run stops with exactly the chat text `--report-dir, --plan-review and --plan-only need --unattended`, and when `--waive-plan-review` appears without `--unattended` it stops with exactly the chat text `--waive-plan-review needs --unattended`. None of the added or edited text contains the words `halt`, `halted`, `halting`, `E-HALT-QA`, `E-ARCHIVE-BLOCKED` or `Ruling` outside the lines that already contain them (so no new line needs a classification entry in `tests/skills/test_implement_severity_static.py`), a git or gh write verb phrase, a `src/superclaude/` path or an Orca command name. The Q2 untracked-files line and every other existing line stay byte-identical except the two in-place edits.

Acceptance criteria:
T8.AC1: `SKILL.md` has at most 230 lines (`wc -l` prints 230 or less) and `uv run pytest tests/skills/test_implement_commit_option.py -q` passes, including the line-cap test and the plugin-twin test.
T8.AC2: The STOP table has the `E-PLAN-NOT-REVIEWED` row and the "No other `E-*` codes" sentence names it; Wave 0 step 1 lists the four new options and `--waive-plan-review` and contains the exact refusal text `--report-dir, --plan-review and --plan-only need --unattended` (MF-2) and the exact refusal text `--waive-plan-review needs --unattended` (OD-3); the load line names `refs/unattended.md`.
T8.AC3: The Q2 line starting "Untracked files in the touched set are part of the review package" is byte-identical to its text at the start of this plan, and a `git diff` of the file shows only the four changes above.
T8.AC4: `uv run pytest tests/skills -q -k "implement"` passes (including `tests/skills/test_implement_severity_static.py` and `tests/skills/test_implement_saved_prompt_rule.py`).

## Phase 3: Worker contract, routing guide and docs
Global constraints: - Python and tests run through uv only: `uv run pytest ...`, `uv run --no-project python "<skill base>/scripts/unattended_report.py" <subcommand>`. No `python -m`, no bare `pip`.
- Edit `src/superclaude/` (source of truth). The `.claude/` copies come only from `make sync-dev`; nothing under `.claude/` is ever staged, and `git add -f` is never used.
- Mirror rule (the existing tests compare source and plugin copies byte for byte at every task, for example `tests/skills/test_implement_commit_option.py` lines 136 to 138 and `tests/skills/test_implement_saved_prompt_rule.py` lines 91 to 93): every task that creates or edits a file that has a counterpart under `plugins/superclaude/` copies that file to the same relative path under `plugins/superclaude/` in the same task. The files are `commands/implement.md`, `skills/sc-implement-protocol/SKILL.md`, `skills/sc-implement-protocol/refs/unattended.md`, `skills/sc-implement-protocol/scripts/unattended_report.py` and `skills/sc-recommend/refs/HOW-WE-WORK.md`. `WORKER-CONTRACT.md` has no plugin copy.
- The mode never commits, pushes, merges, opens a pull request, writes to GitHub, stages anything, writes a `Ruling:` line, clears an archive marker or calls Orca. The session that builds this plan also commits nothing and pushes nothing; the coordinator does every commit, push and pull request and stages `.dev/tasks`.
- Text added to installed primitives (the `## Unattended mode` section, `SKILL.md`, `refs/unattended.md`, `WORKER-CONTRACT.md`) names other primitives only by installed paths (`~/.claude/...`), never a `src/superclaude/` path, and names no Orca command (`orca worktree`, `orca terminal`, `orca agent`, `orca orchestration`). It contains no `AskUserQuestion`, `STOP AND WAIT` or `[yes / no]`, no line pointer (MF-7: `SKILL.md`, `qa.md`, `ledger.md`, `retry.md` or `managed-workspace.md` followed by `:NN`), and no git or gh write verb phrase (write "stage nothing" and "the coordinator stages").
- Budget and classification rules found in the existing tests: `SKILL.md` stays at or under 230 lines (`SKILL_LINE_CAP`, today 221 lines), so all detail of the unattended run lives in the new on-demand reference `refs/unattended.md` and `SKILL.md` grows by at most 9 lines; no line of `SKILL.md`, `refs/ledger.md`, `refs/managed-workspace.md`, `refs/qa.md` or `refs/retry.md` that this plan adds contains the words `halt`, `halted`, `halting`, `E-HALT-QA`, `E-ARCHIVE-BLOCKED` or `Ruling` (`tests/skills/test_implement_severity_static.py`, `_SITE` at line 296, requires every such line to have a classification entry); `refs/qa.md`, `refs/ledger.md` and `refs/managed-workspace.md` are not edited; `refs/unattended.md` does not mention `/sc:git` or `sc:git-protocol` (`tests/skills/test_implement_commit_rules.py` lines 216 to 253).
- Attended behaviour stays byte-identical: add paragraphs, clauses and one reference file, do not reword existing lines. Three audited lines stay byte-identical: the `SKILL.md` Q2 paragraph line that starts "Untracked files in the touched set are part of the review package", line 3 of `refs/ledger.md`, and line 36 of `refs/managed-workspace.md`; `tests/skills/test_worker_contract.py` keys its write-verb audit (`deferred:P4` entries) on their exact text.
- Out of scope, do not touch: `src/superclaude/commands/spec-panel-stoprule.md` and `stoprule.py` (issue 734 owns the stoprule unattended mode), the launch-level guard, `src/superclaude/cli/issue_watch/` (including `implement_level_none`), the pipeline worker brief, the retry ladder, severity model, ledger grammar, `archive_workspace.py` and `RETRY_BUDGET`, `/sc:workflow --handoff implement` behaviour, and the documents that still say implement has no unattended mode (`docs/designs/*`, `docs/architecture/*`).
- Verified facts that differ from the issue text: the verifier `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` exists in source and in `plugins/superclaude/`; `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is `True` now (the issue says `False`), so no text added by this plan may claim governed launches are blocked; `UNATTENDED_EXPECT` has 23 entries today.
- Plan decisions taken as defaults and listed for the owner's confirmation in the review report, not as questions to the builder: the resume `Command:` line of a relayed or written Ruling carries `--unattended` (Task 9); the `gate` output keys, check order and the mapping of `E-COMMIT-PRECONDITION` and `E-COMMIT-REFUSED` to `failed` stated in Tasks 2 and 4, the `--exclude-json` input (Task 3) and the helper-only stop token `index-locked` (Task 4) (OD-2).
- Confirmed by the owner on 2026-12-14 (OD-1, OD-2): the owner's decision of 2026-11-23 on issue 733 (a review-panel report with verdict PASS and no blocker replaces a person's plan approval; at most 3 reviews, then the owner decides; the owner's approval authorizes `--unattended` on `/sc:implement` briefs) stands (OD-1; Task 9); the gate runs `stoprule.py check --report <report>` without `--spec` and binds the report to the plan by the helper's own hash test (OD-2; Task 2). The owner also confirmed on 2026-12-14 that a waiver of the review-panel gate exists and that the flag `--waive-plan-review` ships as written in this plan (OD-3; C-1); the waiver text is carried by Tasks 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 and 11 (N6).
- Owner-confirmation list for the debate verdict on pre-plan refusals (OD-4, items 1 to 7, ONE package; the owner ordered the winning verdict used as written, so `--force` gives `blocked`, and on 2026-12-14 confirmed it with "keep the debate's narrower YES"; C-1): the plan departs from `source.md`, which is not edited, in four places: the freeze exemption of `E-NO-SOURCE`, `E-SOURCE-MISSING` and `E-LEGACY` (Task 9), `plan_path` and `mode` allowing null before a plan is read, with a null `plan_sha256` and `tasks_total` 0 (UI-07; Tasks 3, 4 and 7), the fixed `--force` question (it departs from UI-10; Task 4), and the refusal of an inline prompt under `--unattended`, which moved from `parse` (the issue acceptance item at `source.md` line 173 said `parse` refuses it) to the clause that `refs/unattended.md` substitutes for the inline-prompt bullet of Wave 0 step 3 (Tasks 1, 4, 7 and 11; N1). Stated limits (OD-4 items 4 and 7): a missing, duplicate or unusable report directory, the flags `--report-dir`, `--plan-review`, `--plan-only` or `--waive-plan-review` without `--unattended`, and a line the scanner cannot finish stay chat-only, so the sweep still sees a silent worker for them and the record does not remove that problem everywhere; the sweep (`src/superclaude/cli/sweep/classify.py`, lines 184 to 190 and 533 to 539) still marks the new `failed` and `blocked` rows as frozen. The coordinator files a follow-up issue for the sweep gap before the pull request merges; the plan builder files nothing, edits no sweep file and writes to GitHub nowhere; there is no Task 9b.
- The issue's live check (a real worker run in a throwaway repository, recorded in the pull request) needs a model run and a coordinator brief. It is not a task of this plan and is run by the coordinator or owner after the build. Until it runs, the model-run acceptance lines (tasks in source order without batches, no review started on a halted plan, `E-NO-AC` before any `start` line) are proved only by text pins and helper fixtures.
Start sha: 8d0ed6c8264eb8032cbc3bbab7d42a911b9ffdd7
Diff against the start snapshot: diff --git aa/src/superclaude/skills/sc-implement-protocol/SKILL.md b/src/superclaude/skills/sc-implement-protocol/SKILL.md
index 254ba5eea..9ad141e17 100644
--- aa/src/superclaude/skills/sc-implement-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-implement-protocol/SKILL.md
@@ -17,6 +17,8 @@ Codegraph usage rules (readiness check, closed `graph:*` token list, call-site p
 Load `refs/qa.md` for Q3–Q5. Load `refs/ledger.md` for ledger I/O and resume. Also load `refs/retry.md` when A2 (the Q5 fix pass) still fails review, or when resume finds a `retry` or `halt` record in the ledger. Do not load reflect-protocol. Do not invoke `/sc:task` or `sc:task-protocol`.
 Also load `refs/commit-step.md` when `--commit-tasks` is present or a `commits.md` exists in the ledger directory (legacy `<run-dir>/`, managed `<pkg-dir>/artifacts/`); otherwise never.
 
+**Unattended runs.** If the invocation carries `--unattended`, also load `refs/unattended.md`: it replaces the clauses it names for that run only. Every other run never loads it.
+
 **Managed packages.** If Wave 0 step 3 finds a `workflow-plan/1.2` plan (a workflow-owned `TASK-WF-*` package), also load `refs/managed-workspace.md`: it replaces the ledger location, resume dispatch, whole-list review and completion rules for that run only. Every other source runs the legacy rules below, unchanged.
 
 ## Required input (STOP if missing)
@@ -50,14 +52,15 @@ STOP: need a source (file or prompt). Will not invent scope beyond that source.
 | `E-ARCHIVE-BLOCKED` | managed FINAL/archive cannot complete (`issues`, `--skip-final-review`, helper refusal) | No | FINAL line only if a review ran |
 | `E-COMMIT-PRECONDITION` | Wave 0 step 5b check failed (`reason=<token>`, `--commit-tasks` only) | No | No |
 | `E-COMMIT-REFUSED` | a boundary refused, is unsettled or invalid (`reason=<token>`, `refs/commit-step.md`) | No next task | Unchanged; `commits.md` gets only the refused, uncertain or run line |
+| `E-PLAN-NOT-REVIEWED` | `--unattended` plan-review gate refused (`reason=<token>`, `refs/unattended.md`) | No | No; contract only |
 
-No other `E-*` codes besides the rows above, `E-RESUME-NEEDED` being the only one the retry ladder and the commit step's transient stops add (`E-COMMIT-PRECONDITION` and `E-COMMIT-REFUSED` apply only with the flag or a `commits.md`; the managed rows apply only to managed plans; helper `E-ARCHIVE-*` codes pass through verbatim). Unreadable/binary with no text → `E-NO-TASKS`. Directory → `E-SOURCE-MISSING`. Informal prose is a valid 1-task source, not `E-NO-TASKS`.
+No other `E-*` codes besides the rows above, `E-RESUME-NEEDED` being the only one the retry ladder and the commit step's transient stops add (`E-COMMIT-PRECONDITION` and `E-COMMIT-REFUSED` apply only with the flag or a `commits.md`; the managed rows apply only to managed plans; `E-PLAN-NOT-REVIEWED` applies only with `--unattended`; helper `E-ARCHIVE-*` codes pass through verbatim). Unreadable/binary with no text → `E-NO-TASKS`. Directory → `E-SOURCE-MISSING`. Informal prose is a valid 1-task source, not `E-NO-TASKS`.
 
 E-LEGACY copy: `Removed flags: --type/--framework/--safe/--with-tests. Pass a spec path.`
 
 ## Wave 0 — parse and intake
 
-1. Tokenize `$ARGUMENTS` (whitespace). Known options: `--spec`, `--prd`, `--tasklist`, `--resume`, `--ledger`, `--skip-final-review`, `--commit-tasks` (a standalone option-prefix token of a message the person typed that starts with `/sc:implement`; grant and revocation: `refs/commit-step.md`). Banned option tokens: `--type`, `--framework`, `--safe`, `--with-tests` (exact token or `--type=` / `--framework=` prefix). `--force` as an option token → STOP `E-NO-RULING`.
+1. Tokenize `$ARGUMENTS` (whitespace). Known options: `--spec`, `--prd`, `--tasklist`, `--resume`, `--ledger`, `--skip-final-review`, `--commit-tasks` (a standalone option-prefix token of a message the person typed that starts with `/sc:implement`; grant and revocation: `refs/commit-step.md`), `--unattended` (`refs/unattended.md`) and, valid only with `--unattended`, `--report-dir`, `--plan-review`, `--plan-only`, `--waive-plan-review`. Banned option tokens: `--type`, `--framework`, `--safe`, `--with-tests` (exact token or `--type=` / `--framework=` prefix). `--force` as an option token → STOP `E-NO-RULING`. Without `--unattended`, `--waive-plan-review` → STOP with exactly the chat text `--waive-plan-review needs --unattended`, else `--report-dir`, `--plan-review` or `--plan-only` → STOP with exactly `--report-dir, --plan-review and --plan-only need --unattended`.
    Walk left to right. While tokens are options (start with `--`) or their values (`--spec PATH`, `--ledger PATH`): if a token is banned → STOP `E-LEGACY`. `--force` → STOP `E-NO-RULING`.
    The first non-option token starts the source (existing file path, or inline prompt). **After that, later `--type` / `--framework` / `--safe` / `--with-tests` are prompt text** (e.g. `document the --type migration`). `--spec file.md --type x` is still E-LEGACY (banned token in the option prefix).
 2. (reserved — `--force` handled in step 1)

diff --git aa/plugins/superclaude/skills/sc-implement-protocol/SKILL.md b/plugins/superclaude/skills/sc-implement-protocol/SKILL.md
index 254ba5eea..9ad141e17 100644
--- aa/plugins/superclaude/skills/sc-implement-protocol/SKILL.md
+++ b/plugins/superclaude/skills/sc-implement-protocol/SKILL.md
@@ -17,6 +17,8 @@ Codegraph usage rules (readiness check, closed `graph:*` token list, call-site p
 Load `refs/qa.md` for Q3–Q5. Load `refs/ledger.md` for ledger I/O and resume. Also load `refs/retry.md` when A2 (the Q5 fix pass) still fails review, or when resume finds a `retry` or `halt` record in the ledger. Do not load reflect-protocol. Do not invoke `/sc:task` or `sc:task-protocol`.
 Also load `refs/commit-step.md` when `--commit-tasks` is present or a `commits.md` exists in the ledger directory (legacy `<run-dir>/`, managed `<pkg-dir>/artifacts/`); otherwise never.
 
+**Unattended runs.** If the invocation carries `--unattended`, also load `refs/unattended.md`: it replaces the clauses it names for that run only. Every other run never loads it.
+
 **Managed packages.** If Wave 0 step 3 finds a `workflow-plan/1.2` plan (a workflow-owned `TASK-WF-*` package), also load `refs/managed-workspace.md`: it replaces the ledger location, resume dispatch, whole-list review and completion rules for that run only. Every other source runs the legacy rules below, unchanged.
 
 ## Required input (STOP if missing)
@@ -50,14 +52,15 @@ STOP: need a source (file or prompt). Will not invent scope beyond that source.
 | `E-ARCHIVE-BLOCKED` | managed FINAL/archive cannot complete (`issues`, `--skip-final-review`, helper refusal) | No | FINAL line only if a review ran |
 | `E-COMMIT-PRECONDITION` | Wave 0 step 5b check failed (`reason=<token>`, `--commit-tasks` only) | No | No |
 | `E-COMMIT-REFUSED` | a boundary refused, is unsettled or invalid (`reason=<token>`, `refs/commit-step.md`) | No next task | Unchanged; `commits.md` gets only the refused, uncertain or run line |
+| `E-PLAN-NOT-REVIEWED` | `--unattended` plan-review gate refused (`reason=<token>`, `refs/unattended.md`) | No | No; contract only |
 
-No other `E-*` codes besides the rows above, `E-RESUME-NEEDED` being the only one the retry ladder and the commit step's transient stops add (`E-COMMIT-PRECONDITION` and `E-COMMIT-REFUSED` apply only with the flag or a `commits.md`; the managed rows apply only to managed plans; helper `E-ARCHIVE-*` codes pass through verbatim). Unreadable/binary with no text → `E-NO-TASKS`. Directory → `E-SOURCE-MISSING`. Informal prose is a valid 1-task source, not `E-NO-TASKS`.
+No other `E-*` codes besides the rows above, `E-RESUME-NEEDED` being the only one the retry ladder and the commit step's transient stops add (`E-COMMIT-PRECONDITION` and `E-COMMIT-REFUSED` apply only with the flag or a `commits.md`; the managed rows apply only to managed plans; `E-PLAN-NOT-REVIEWED` applies only with `--unattended`; helper `E-ARCHIVE-*` codes pass through verbatim). Unreadable/binary with no text → `E-NO-TASKS`. Directory → `E-SOURCE-MISSING`. Informal prose is a valid 1-task source, not `E-NO-TASKS`.
 
 E-LEGACY copy: `Removed flags: --type/--framework/--safe/--with-tests. Pass a spec path.`
 
 ## Wave 0 — parse and intake
 
-1. Tokenize `$ARGUMENTS` (whitespace). Known options: `--spec`, `--prd`, `--tasklist`, `--resume`, `--ledger`, `--skip-final-review`, `--commit-tasks` (a standalone option-prefix token of a message the person typed that starts with `/sc:implement`; grant and revocation: `refs/commit-step.md`). Banned option tokens: `--type`, `--framework`, `--safe`, `--with-tests` (exact token or `--type=` / `--framework=` prefix). `--force` as an option token → STOP `E-NO-RULING`.
+1. Tokenize `$ARGUMENTS` (whitespace). Known options: `--spec`, `--prd`, `--tasklist`, `--resume`, `--ledger`, `--skip-final-review`, `--commit-tasks` (a standalone option-prefix token of a message the person typed that starts with `/sc:implement`; grant and revocation: `refs/commit-step.md`), `--unattended` (`refs/unattended.md`) and, valid only with `--unattended`, `--report-dir`, `--plan-review`, `--plan-only`, `--waive-plan-review`. Banned option tokens: `--type`, `--framework`, `--safe`, `--with-tests` (exact token or `--type=` / `--framework=` prefix). `--force` as an option token → STOP `E-NO-RULING`. Without `--unattended`, `--waive-plan-review` → STOP with exactly the chat text `--waive-plan-review needs --unattended`, else `--report-dir`, `--plan-review` or `--plan-only` → STOP with exactly `--report-dir, --plan-review and --plan-only need --unattended`.
    Walk left to right. While tokens are options (start with `--`) or their values (`--spec PATH`, `--ledger PATH`): if a token is banned → STOP `E-LEGACY`. `--force` → STOP `E-NO-RULING`.
    The first non-option token starts the source (existing file path, or inline prompt). **After that, later `--type` / `--framework` / `--safe` / `--with-tests` are prompt text** (e.g. `document the --type migration`). `--spec file.md --type x` is still E-LEGACY (banned token in the option prefix).
 2. (reserved — `--force` handled in step 1)


Codegraph context
index_state: fresh
checked_at: 2026-12-14T17:35:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-733
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-733
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: tests/skills/test_implement_commit_option.py (line cap 230, plugin twins, Known-options line), test_implement_severity_static.py (SKILL.md is scanned), test_implement_commit_rules.py, test_implement_saved_prompt_rule.py and test_worker_contract.py (write-verb audit) read SKILL.md; the wording of Wave 0 step 1 must match the helper's parse refusal texts in src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py and refs/unattended.md.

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
