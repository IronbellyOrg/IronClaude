b569293116e6fd7d32406a70a843fb5707fd7ded
Review one task for spec compliance.

Task brief: ## Task 7: Create the on-demand reference refs/unattended.md with the whole unattended run

Depends on: Task 6

Create `src/superclaude/skills/sc-implement-protocol/refs/unattended.md` and its plugin copy. Requirements UI-01 to UI-27, UI-36, UI-37 in protocol form. Follow the style of `refs/managed-workspace.md`. The reference is loaded only when the invocation carries `--unattended`, and it replaces the named clauses of the protocol for that run only. The named clauses include the Wave 0 step 3 bullet that turns leftover non-flag text into an inline prompt (N1): under `--unattended` the reference replaces it with a clause that says leftover text with no existing path stops the run with `E-NO-SOURCE` before anything is persisted and before the gate, so no `.dev/implement/<slug>/source.md` is written (the pre-plan record rules apply); the other step 3 bullets (`E-SOURCE-MISSING` for a missing path or a directory, and the two-path and `.claude/` path `E-NO-SOURCE` cases) are not replaced. They also include the three existing staging sentences (MF-6): the `SKILL.md` Q2 paragraph that starts "Untracked files in the touched set are part of the review package", line 3 of `refs/ledger.md` and the bullet at line 36 of `refs/managed-workspace.md`. The reference says that under `--unattended` only the `.dev/tasks` staging clause in each of the three sentences is not executed (the coordinator stages); the rest of the `SKILL.md` Q2 paragraph (the review-package rule for untracked files), the rest of line 3 of `refs/ledger.md` and the rest of that `refs/managed-workspace.md` bullet still apply; the three files are not edited (F1). Write no line that cites a line number of `SKILL.md`, `qa.md`, `ledger.md`, `retry.md` or `managed-workspace.md` (MF-7), mentions `/sc:git` or `sc:git-protocol`, names a `src/superclaude/` path or an Orca command, or contains a git or gh write verb phrase (write "stage nothing" and "the coordinator stages", naming WC-9 of `~/.claude/WORKER-CONTRACT.md`).

The reference states, in this order: the intake (run `uv run --no-project python "<skill base>/scripts/unattended_report.py" parse -- "<raw arguments>"` at the start of Wave 0 and stop on a refusal: when its `--report-dir` is present exactly once and usable (accepted by `check-dir`; F6), and `parse` finished the line, run one `write` without `--plan` (MF-1: `plan_sha256` null, `plan_path` null, `tasks_total` 0) for each refusal that comes before any plan is read: `E-NO-SOURCE`, `E-SOURCE-MISSING` and `E-LEGACY` (`failed`, `reason` the bare code), `--force` as `E-NO-RULING` (`blocked`, the fixed question of Task 4) and `E-PLAN-NOT-REVIEWED` with `reason=waiver-conflict` (`failed`); `E-SOURCE-MISSING` and the empty-invocation, two-path and `.claude/` path `E-NO-SOURCE` cases come from `SKILL.md` Wave 0 step 3 unchanged, not from `parse`, so a stale managed path still resolves to `done/` for a re-run of finished work, while the `E-NO-SOURCE` of an inline prompt comes from the replacement clause named above, not from step 3 and not from `parse` (F4; N1; OD-4 items 1 and 5); the count of `--report-dir` is taken among the option tokens the issue allows (the option prefix, or after a single existing file path) and the scan goes on past an early refusal (OD-4 item 5); these stay chat-only, with the exact text printed and `worker_done --outcome failed` still sent, and the reference states them as a limit (the sweep still sees a silent worker for them): a missing, duplicate or unusable report directory, `--report-dir`, `--plan-review`, `--plan-only` or `--waive-plan-review` without `--unattended`, and a line the scanner cannot finish (OD-4 items 4 and 7); run `check-dir` before any work and again after Wave 0 step 5 has resolved the ledger directory or package); the gate (after source resolution and managed detection, run `gate --report <plan-review> --plan <plan path>` before any ledger or product write on every invocation, after the existing `E-MANAGED-REVIEW-FAIL` check, and map a refusal to `E-PLAN-NOT-REVIEWED` with its `reason=<r>`; no flag skips it except that `--plan-only` makes `--plan-review` optional and `--waive-plan-review` skips the report checks (OD-3, confirmed; C-1: passed in the brief only by the coordinator, after the owner approved the waiver for that issue in chat or on the dashboard, never from a file; the helper cannot verify that approval; no environment variable, plan field, ledger line, default, earlier run or resume `Command:` line enables it, so each run that waives passes the flag again; a worker never adds it; the run records `plan_review.waived: true` and ends `partial` at best); implement never runs, retries or grades a review); the up-front acceptance-criteria check (after the ledger header is opened and before the first `start` line, AC QUALIFY for every task not yet complete; a task with no criteria stops the run with `E-NO-AC`, `failed`, naming the task); the preflight (`--plan-only` runs the intake, the source and managed checks, the `--skip-final-review` refusal, the gate, the up-front check and the read-only ledger checks of Task 5 without opening a ledger, writes the preflight contract and stops); the exits (every exit path, including each STOP and the pre-run refusals once a usable report directory is known, ends with one `write` call, once and last, after the ledger is flushed, with the inputs of Task 3 written into a private `mktemp -d` directory under `/tmp`, the gate's printed JSON passed through `--plan-review-json` (N2), and, for every blocked result (the gate refusals `fail-review-1/2/3`, `--stop none` with a halt, and the Ruling halts), a question file passed through `--question-file` holding the task id or report path, the unmet criterion or the reason, a proposed next step and the closing `Next: fix | ruling | resume` line or its ineligible-reason variant, built for a `fail-review` result from the gate's printed `hint` and the path of the report's escalation section (N3); no provisional contract at the start; a re-run of finished work writes only its own contract; one reference sentence says that `tasks_total: 0` beside a pre-plan code and `plan_path: null` mean no plan was read, and that an empty plan file is `E-NO-TASKS` with a real path and hash (OD-4 item 2)); the person-asking points of the protocol and their unattended resolution (the Ruling halts: no question, `blocked_question` from the question file, a Ruling is never written and an eligible Ruling already in the ledger is honoured through resume row R; resume rows P and H do not run and the result is `blocked` with `operator-review-not-run`; `E-RESUME-NEEDED` writes no ledger line and asks nothing; the archive outcomes: a managed plan with `--skip-final-review` is refused before any write, a FINAL `issues` ends `E-ARCHIVE-BLOCKED` blocked with the package left in `to-do/`, a helper refusal ends failed with its code verbatim, an existing `.archiving` marker ends `E-ARCHIVE-MARKER` failed and `--clear-marker` is never run, after an archive `plan_path` is the plan's new path in the `done/` folder; the follow-up print is recorded in `followups` and no issue offer is made); the clauses for the parallel rule (independent-set markers are ignored, tasks run in source order, a sequential task keeps the retry ladder), extras (each extra runs in the background, waits in steps of at most 240 seconds, capped at 20 minutes, then is stopped and recorded `skip` with one `unresolved` line, status `partial`) and nested calls (the `sc:impact-protocol` calls at Q1 and Q6 receive `--unattended --output-dir <report-dir>/nested/impact-<n>/`, `<n>` from 1 and never reused, nested contracts listed in `artifacts`, a nested `blocked`, `failed` or missing contract counts as `graph:absent`; the optional managed delegates are not run and a skip is recorded only when a plan asked for one); the forbidden list (commit, push, merge, pull request, any GitHub write, staging, a `Ruling:` line, any Orca call, clearing an archive marker) and the allowed list (the Q0 private-index snapshot and `refs/superclaude/implement/` refs, `sc_retry_revert`, the archive helper's move, the ledger, retry and notes files, `codegraph.md`, the tasks' product edits); an outward action that a task's criteria need is not performed and the normal fix, ladder and stop path applies; the N of 20 or more notice, the optional auggie call and the one codegraph check never stop the run.

Acceptance criteria:
T7.AC1: `src/superclaude/skills/sc-implement-protocol/refs/unattended.md` exists, contains each statement above, and matches none of: `src/superclaude/`, an Orca command name, `AskUserQuestion`, `STOP AND WAIT`, `[yes / no]`, `/sc:git`, `sc:git-protocol`, the pattern `\b(?:SKILL|qa|ledger|retry|managed-workspace)\.md:[0-9]` (MF-7), or a git or gh write verb phrase.
T7.AC2: `plugins/superclaude/skills/sc-implement-protocol/refs/unattended.md` is byte-identical to the source file, so the file sets under `src/` and `plugins/` stay equal (`tests/commands/test_workflow_command.py` lines 204 to 220).
T7.AC3: `uv run pytest tests/skills/test_task_workspace_lifecycle.py -q` passes (MF-7: its cross-file line-pointer test scans the new ref).
T7.AC4: `uv run pytest tests/skills tests/commands -q -k "implement or workflow_command or worker_contract"` passes (the new ref is scanned by `tests/skills/test_implement_commit_rules.py` and by the write-verb audit in `tests/skills/test_worker_contract.py` and raises no finding).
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
Start sha: b569293116e6fd7d32406a70a843fb5707fd7ded
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-implement-protocol/refs/unattended.md b/src/superclaude/skills/sc-implement-protocol/refs/unattended.md
new file mode 100644
index 000000000..3e3e9f0ea
--- /dev/null
+++ b/src/superclaude/skills/sc-implement-protocol/refs/unattended.md
@@ -0,0 +1,160 @@
+# Unattended run (`--unattended`)
+
+Loaded **only** when the invocation carries `--unattended` as a standalone argument token (the switch rules are in `~/.claude/commands/sc/implement.md`, section "Unattended mode"). It replaces the clauses named below for that run only. An attended run never loads it, and every other rule of the protocol, `refs/qa.md`, `refs/ledger.md`, `refs/retry.md` and `refs/managed-workspace.md` applies unchanged. The shared worker rules (WC-2 to WC-11) are in `~/.claude/WORKER-CONTRACT.md`.
+
+In this mode nothing asks a person. Each point where the protocol would ask resolves as a documented default or as a `blocked` contract whose `blocked_question` holds the question as data. The run ends with exactly one `write` call that produces `<report-dir>/return-contract.yaml`, once and last.
+
+`<helper>` below means `uv run --no-project python "<skill base>/scripts/unattended_report.py"`, where `<skill base>` is the directory the loaded skill announces. `<root>` is the checkout root. Pass `--root "<root>"` to `check-dir` and `write` unless the working directory is `<root>`.
+
+## 1. Intake (Wave 0, before anything else)
+
+At the start of Wave 0 run `<helper> parse -- "<raw arguments>"` and read the one JSON object it prints. Exit 2 is a refusal: the object then carries `refusal` (the exact text), `stop_code` (an `E-*` code, or null) and `reason` (or null). Stop on a refusal. The keys of a finished scan are `unattended`, `report_dir`, `report_dir_count`, `plan_review`, `plan_only`, `waive_plan_review`, `source` (the raw source tokens, not classified) and `rest` (the pass-through options).
+
+**Report directory.** The report directory is usable when `report_dir_count` is 1 and `check-dir` accepts it. Run `<helper> check-dir --report-dir <dir>` before any work. Run it again after Wave 0 step 5 has resolved the ledger directory or the package, adding `--ledger-dir <dir>` or `--package <dir>` and `--source <file>`. The check refuses a directory that holds the ledger, the package or the source, and one that already holds a `return-contract.yaml`. Each refusal is one line (`unusable report directory: <reason>`, exit 2).
+
+**Refusals that come before any plan is read.** When the report directory is usable and `parse` finished the line, each of these ends the run with one `write` call that has no `--plan`, no `--tasks-total`, no `--mode`, no `--final-review` and no `--archive` and no `--ledger` (the helper then writes `plan_sha256: null`, `plan_path: null`, `mode: null`, `tasks_total: 0`, `tasks_complete: 0`, `report_path: null`, `artifacts: []`, `final_review: n/a`, `archive: n/a`):
+
+- `E-NO-SOURCE`, `E-SOURCE-MISSING` and `E-LEGACY`: `--stop <code>`, status `failed`, `reason` the bare code.
+- `--force`: `parse` reports `stop_code` `E-NO-RULING`. Pass `--stop E-NO-RULING`. The status is `blocked` and the helper writes its own fixed question; no question file is needed.
+- A waiver given together with `--plan-review`: `parse` reports `E-PLAN-NOT-REVIEWED` with `reason` `waiver-conflict`. Pass `--stop E-PLAN-NOT-REVIEWED --reason waiver-conflict`. The status is `failed`.
+
+`parse` itself reports only `E-NO-RULING`, `E-LEGACY` and the waiver conflict. `E-SOURCE-MISSING` and the empty-invocation, two-path and `.claude/` path `E-NO-SOURCE` cases come from Wave 0 step 3 of the skill, unchanged, not from `parse`; so a stale managed path still resolves to its `done/` package, and a re-run of finished work still ends as finished. The `E-NO-SOURCE` of an inline prompt comes from the replacement clause below, not from step 3 and not from `parse`.
+
+Which `--report-dir` counts: the helper counts the option among the tokens the switch rules allow (the option prefix, or after a single existing file path), and it keeps scanning after an early refusal.
+
+**Replacement for the inline-prompt bullet of Wave 0 step 3.** Under `--unattended`, leftover non-flag text with no existing path is not an inline prompt. It stops the run with `E-NO-SOURCE` before anything is persisted and before the gate, so no `.dev/implement/<slug>/source.md` is written (a review panel needs a file to read). Write the pre-plan record above with `--stop E-NO-SOURCE`. The other bullets of step 3 stay as they are: `E-SOURCE-MISSING` for a missing path or a directory, and the two-path and `.claude/` path `E-NO-SOURCE` cases.
+
+**Refusals that stay in chat only.** These write no contract, because there is no usable report directory or no finished scan. Print the exact text `parse` or `check-dir` gave, do nothing else, and still send `worker_done --outcome failed` as WC-5 says:
+
+- a missing report directory, `--report-dir` given twice, or an unusable one (the WC-4 text `unattended mode needs exactly one report directory: --report-dir <dir>, or this command's own directory output flag`, or the `check-dir` line);
+- `--report-dir`, `--plan-review` or `--plan-only` without `--unattended` (`--report-dir, --plan-review and --plan-only need --unattended`), and `--waive-plan-review` without it (`--waive-plan-review needs --unattended`);
+- `--plan-review` given twice (`--plan-review may be given only once`);
+- a line the scanner cannot finish (an unbalanced quote: `cannot read the argument line: unbalanced quote`).
+
+This is a stated limit: for these cases the sweep still sees a silent worker, and the contract does not remove that problem.
+
+An empty plan file is a different case: it is `E-NO-TASKS` with a real `--plan` path and its hash. `tasks_total: 0` beside a pre-plan code and `plan_path: null` means that no plan was read.
+
+Then continue Wave 0 through step 4 (read the source and count its tasks: the number passed later as `--tasks-total` is the protocol's own count from step 4, never a count of ledger lines). Managed detection and `E-MANAGED-*` run as the protocol says. A managed plan with `--skip-final-review` is refused here, before any write: `--stop E-ARCHIVE-BLOCKED --reason skip-final-review --final-review skipped --archive blocked`, status `failed`. On a legacy source the flag keeps its meaning.
+
+## 2. The plan-review gate
+
+After source resolution and managed detection, and after the existing `E-MANAGED-REVIEW-FAIL` check, run on every invocation, before any ledger or product write:
+
+`<helper> gate --report <plan-review> --plan <plan path>`
+
+It prints one JSON object (`ok`, `status`, `reason`, `review`, `spec12`, `confirmed`, `check_exit`, `hint`, `waived`) and exits 0 when `ok` is true, else 2. The object holds counts, codes and the report path, never finding text. `<plan path>` is the managed `<slug>.md`, else the source file.
+
+On a refusal, map it to `E-PLAN-NOT-REVIEWED` with `--reason <r>`, where `r` is the gate's `reason`:
+
+| `status` | `reason` | Meaning |
+|---|---|---|
+| `failed` | `no-report` | the brief gave no `--plan-review` |
+| `failed` | `unreadable` | the report is not a readable file |
+| `failed` | `not-stoprule` | no stoprule sentinel, or no `verdict:` last line |
+| `failed` | `over-cap` | the review number is outside 1 to 3 |
+| `failed` | `plan-changed` | the plan changed after the review |
+| `failed` | `verifier-missing` | the stoprule verifier is not installed (never a pass) |
+| `failed` | `tampered` | the verifier exited non-zero, timed out, or a PASS names a confirmed blocker |
+| `failed` | `plan-unreadable` | the plan cannot be read |
+| `failed` | `waiver-conflict` | the waiver was given together with a report |
+| `blocked` | `fail-review-1`, `fail-review-2`, `fail-review-3` | the panel's last verdict was FAIL at that review |
+
+A `blocked` refusal needs a question file (section 5). For `fail-review-1` and `fail-review-2` the hint says to revise the plan and run the next review. For `fail-review-3` the loop ended with open blocking findings: the question names the report's `## Escalation to the user` section, and the coordinator takes it to the owner. Implement runs no review, never retries one and never grades one. The result writes only the contract: no ledger line, no product write.
+
+**What passes the gate.** All of: a readable report whose last non-empty line is `verdict: PASS`; its last stoprule sentinel has `review=N/3` with N from 1 to 3 and `confirmed=0`; the sentinel's `spec=` equals the first 12 hex of the SHA-256 of the plan read as UTF-8 text; and the stoprule verifier, run without `--spec`, exits 0. The report is bound to the plan by that hash, so a plan edited after the review is `plan-changed`. Without `--spec` the verifier does not re-read files the report cites, so a resume or a re-run of finished work passes the same gate after the build edited them.
+
+**Only two things pass the gate besides a passing report.** `--plan-only` makes `--plan-review` optional (section 4). `--waive-plan-review` skips the report checks (section 3).
+
+## 3. The waiver
+
+`--waive-plan-review` replaces `--plan-review` and nothing else. The owner confirmed it exists. It is passed in the brief only by the coordinator, after the owner approved the waiver for that issue in chat or on the dashboard, never from a file. The helper cannot verify that approval. No environment variable, plan field, ledger line, default, earlier run or resume `Command:` line enables it, so every run that waives passes the flag again. A worker never adds it.
+
+- Run `<helper> gate --plan <plan path> --waive-plan-review` (no `--report`). It prints `ok: true`, `waived: true` and runs no verifier. It refuses an unreadable plan (`plan-unreadable`) and a report given with the waiver (`waiver-conflict`).
+- On the `write` call, leave out `--plan-review-json`: the helper reads the standalone `--waive-plan-review` token from `--command` and records `plan_review: {waived: true, report: null, spec12: null, review: null}`. It refuses a `--plan-review-json` that contradicts the command line.
+- A waived run that finishes every task ends `partial` with the `unresolved` line `plan review waived by the brief (--waive-plan-review)`, never `succeeded`. A waived run that halts or is refused keeps that status.
+
+## 4. Up-front acceptance-criteria check and the preflight
+
+**Up-front check.** After the ledger header is opened (Wave 0 step 6) and before the run's first `start` line, run AC QUALIFY for every task not yet `complete`. It is read-only; the per-task check at Q0 stays. A task with no acceptance criteria stops the run with `E-NO-AC` (`failed`), naming that task, before any product write: `--stop E-NO-AC`. A managed plan is pinned at its first `start` line, so a task 7 without criteria must not be found after six tasks.
+
+**Preflight (`--plan-only`).** `--plan-only` runs the intake, the source and managed checks, the `--skip-final-review` refusal, the gate, the up-front check and the read-only ledger checks, then stops. It opens no ledger (not even the header), writes no `start` line, ref, snapshot, `codegraph.md` or product file, and creates no `.dev/implement/` folder. It writes only its contract:
+
+- Pass `--plan-only` to `write`, with `--final-review n/a` and `--archive n/a` (or `--archive already-archived`).
+- `--plan-review` is optional. Given, the gate runs and must pass. Absent (and no waiver), the gate is not evaluated and the contract says `preflight: ready-gate-not-checked` with a `preflight_note`: that is not permission to build, because a real run still needs a passing `--plan-review` or the coordinator's waiver. With a passing report it says `ready`; with the waiver `ready-gate-waived` (status `partial`).
+- With `--stop none` the helper reads an existing ledger without changing it, and reports what a real run would stop on: resume rows P and H (`blocked`, `operator-review-not-run`), a `blocked` line after a `retry` record at attempt 5 (`blocked`, `ladder-end`), `E-PLAN-CHANGED` after the first `start` line, `E-LEDGER-CORRUPT`, and an already archived plan (succeeded). Each `blocked` preflight result needs a question file.
+- Any refusal keeps the status and reason the real run would give. `report_path` is `null` and `artifacts` is empty. A preflight binds nothing: the real run is a separate Task with its own report directory and repeats every check.
+
+## 5. Exits: the one `write` call
+
+Every exit path ends with one `write` call, once and last, after the ledger is flushed: every STOP, a finished run, a resume that finds the work done, and (once a usable report directory is known) every pre-run refusal. Write no provisional contract at the start: a contract that exists while the run is going would make the coordinator think a live worker had finished. A killed run leaves none, and the next Task resumes from the ledger. A re-run of finished work writes only its own contract, with no ledger or product write.
+
+```
+<helper> write --report-dir <dir> --root "<root>" --stop <code|none> --command "<exact command line>"
+  [--ledger <ledger>] --plan <plan path> --tasks-total <n> --mode <managed|legacy-file>
+  --final-review <pass|issues|skipped|not-run|n/a> --archive <archived|already-archived|blocked|n/a>
+  [--reason <token>] [--halt-reason <token>] [--question-file <f>] [--followups-json <f>]
+  [--unresolved-json <f>] [--plan-review-json <f>] [--exclude-json <f>] [--plan-only]
+```
+
+- `--stop` is the STOP code, or `none`. The helper maps every code of the STOP table to a status and refuses an unknown one. `index-locked` is a helper-only token (not an `E-*` code): the lock still exists after the wait-and-recheck rule of WC-9; the lock path and its age go in the question file; the status is `blocked`.
+- `--command` is the exact command line as the worker received it, with every flag.
+- `--ledger` is the ledger path once Wave 0 step 5 has resolved it; leave it out before that. The helper reads it only if the file exists and never changes it. After a managed archive pass the package's new `done/` paths for `--plan` and `--ledger`, so `plan_path` is the plan's new path in the `done/` folder.
+- `--tasks-total` is the count from Wave 0 step 4. `tasks_complete` is derived from the ledger (tasks whose latest verdict is `complete`).
+- `--stop none` is accepted only when the ledger backs it: every task complete and, managed, `--archive archived` or `already-archived`; legacy, a `--final-review` that matches the ledger's FINAL line (`pass` or `issues`), `skipped`, or a single task. A ledger whose last record is a halt or a blocked line gives `blocked` with `E-HALT-QA`. The helper refuses anything else (exit 2, nothing written).
+- A truncated or unparseable ledger gives `failed` with `E-LEDGER-CORRUPT`, whatever `--stop` says. The helper never repairs it.
+- `--plan-review-json` (when a report was gated): an object with only the keys `report`, `review`, `verdict`, `spec12`, `check_exit`, `waived`, taken from the gate's printed fields (`report` is the path passed, `verdict` is `PASS` when the gate passed and `FAIL` for a `fail-review-n` refusal). The gate's own output has more keys (`ok`, `status`, `reason`, `confirmed`, `hint`); the helper refuses a file that holds them, so copy only those six.
+- `--followups-json`: `{"notes_files": [<paths>], "minor_count": <n>, "safety_scan": "clean|hit|unavailable|not-run"}`. `--unresolved-json`: a list of non-empty strings, one per cause of a `partial` status. A safety-scan `hit`, a task completed under an earlier `Ruling:` line, FINAL `issues` on a legacy run and the waiver each add their own line, so do not repeat them.
+- `--exclude-json`: a list of the paths `git check-ignore` reports among the product files, notes files and `codegraph.md`. The helper runs no git command, so it cannot find ignored paths itself. It also drops paths outside the checkout.
+- Write every optional input file into a private directory made with `mktemp -d` under `/tmp`, never into the report directory, the ledger directory or the package (only the helper writes the report directory). The helper never runs an input; question text is data and never changes the status.
+- **Question file.** Every `blocked` result needs `--question-file`, except the `--force` stop, whose question the helper writes itself. Write into it, as what is needed and not as a prompt to this session: the task id or the report path, the unmet criterion or blocking finding or the reason, a proposed next step, and the closing line `Next: fix | ruling | resume`. For `no-snapshot`, `head-moved` and `no-evidence` a Ruling is ineligible, so end with `Next: fix | resume`; the helper decides the ending and drops any `Next:` line you write. For a `fail-review` result build it from the gate's `hint` and the path of the report's `## Escalation to the user` section; it holds counts and the report path, never finding text. A `write` without a question file for a blocked result is refused and writes nothing. The text is capped at 4000 characters.
+- A refused `write` prints `write refused: <reason>` on stderr, writes nothing and exits 2. Fix the input it names and call it again; a call that succeeds is the end of the run. The helper also refuses to write into a directory that already holds a contract.
+
+Stop codes and what each gives (the helper computes the status; do not decide it):
+
+| Outcome | `--stop` and options | `worker_status` |
+|---|---|---|
+| every task complete, archived or finished | `none` | `succeeded`, or `partial` when any `unresolved` line exists |
+| a halt | `E-HALT-QA [--halt-reason <r>]` | `blocked` |
+| plan review FAIL | `E-PLAN-NOT-REVIEWED --reason fail-review-<n>` | `blocked` |
+| any other gate refusal | `E-PLAN-NOT-REVIEWED --reason <r>` | `failed` |
+| final review `issues` | `E-ARCHIVE-BLOCKED --final-review issues --archive blocked` | `blocked` |
+| archive helper refusal | `E-ARCHIVE-BLOCKED --reason <the helper's code>`, `--final-review` not `issues` | `failed` |
+| archive marker found | `E-ARCHIVE-MARKER --archive blocked` | `failed` |
+| lock still present after the waits | `index-locked` | `blocked` |
+| a stop that needs a re-run | `E-RESUME-NEEDED --reason <reviewer-down, erase-incomplete, ref-failed or adviser-missing>` | `failed` |
+| the `--force` stop | `--stop E-NO-RULING` (the helper writes its fixed question, see section 1) | `blocked` |
+| every other code of the STOP table except `E-NO-RULING` | `--stop <code>` | `failed` |
+
+## 6. Where the protocol asks a person, and what happens instead
+
+- **Ruling halts (`E-HALT-QA`, `E-NO-RULING`).** The `blocked` and `halt` lines are written as today. The step that asks a targeted question does not run: no question is asked. The question goes in `blocked_question` through the question file (task id, unmet criterion or blocking finding, proposed acceptance, reason, cost if wrong; `Next: fix | resume` for the three ineligible halts). A `Ruling:` line is never written for any input, because it records the person's own confirmation, and a brief or a coordinator's reply is another agent's message. An eligible Ruling already in the ledger is honoured: resume row R appends the post-ruling `complete` line as today, and a task completed that way makes the run `partial`.
+- **Resume rows P and H.** Both start an operator review, which a person starts by design. Neither runs. Before any write, report `blocked` with `--stop E-HALT-QA --halt-reason operator-review-not-run`; the helper names the first non-complete task. Append nothing to the ledger. Rows 1, R, S, V, X, O and B run as today.
+- **`E-RESUME-NEEDED`.** Write no ledger line and ask nothing. Pass the reason (`reviewer-down`, `erase-incomplete`, `ref-failed` or `adviser-missing`); the status is `failed`. The coordinator may re-run it as a new Task with a new report directory.
+- **Archive outcomes.** A managed plan with `--skip-final-review` was refused in section 1. A FINAL `issues` ends `E-ARCHIVE-BLOCKED`, `blocked`, with the package left in `to-do/`; the question holds the blocking defect and its `path:line` evidence. A helper refusal ends `failed` with its code verbatim in `reason`. An existing `.archiving` marker ends `E-ARCHIVE-MARKER`, `failed`; the run never runs `--clear-marker`. After an archive, `plan_path` is the plan's new path in the `done/` folder.
+- **Follow-up print.** The print and the safety scan run as the protocol says. Record the result in `--followups-json`. Make no issue offer.
+- **Anything else that would ask.** Take the documented default, or end `blocked`. Every blocked outcome is reported and never asked, whatever the brief's blocked-gate policy says.
+
+## 7. Parallel, extras and nested calls
+
+- **Parallel rule.** Independent-set markers (`independent`, `parallel-ok`, the heading `Independent`) are ignored. Tasks run in source order, one at a time, so a task keeps the retry ladder; a batch task would get none and halt `batch`.
+- **Extras.** Each Q6 extra runs in the background. Wait in steps of at most 240 seconds (WC-10), up to 20 minutes per extra. At the cap stop the command, record the extra as `skip` (the ledger has no timeout value) and add one `unresolved` line; the status is `partial`. Extras never change a verdict.
+- **Nested calls.** The `sc:impact-protocol` calls at Q1 and Q6 receive `--unattended --output-dir <report-dir>/nested/impact-<n>/` in place of the ledger-directory output paths. `<n>` counts from 1 and is never reused. This is the one nested call that is exempt from the nested-result stop: it is advisory and fail-open, so its caller never stops. Read the nested `return-contract.yaml`; a nested `blocked`, `failed` or missing contract counts as `graph:absent`, the contract stays in `artifacts`, and the step goes on. The helper lists the nested contracts that exist in `artifacts`. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`. The optional managed delegates (`sc:adversarial`, `sc:reflect`) are not run; record a skip in `--unresolved-json` only when a plan asked for one.
+
+## 8. Forbidden and allowed
+
+**Forbidden.** Commit, push, merge, open a pull request, any GitHub write, staging anything (including `.dev/tasks`), a `Ruling:` line, any Orca call, and clearing an archive marker. Stage nothing; the coordinator stages `.dev/tasks` (WC-9 of `~/.claude/WORKER-CONTRACT.md`).
+
+**Allowed (WC-9).** The Q0 private-index snapshot and the `refs/superclaude/implement/` refs, `sc_retry_revert`, the archive helper's move, the ledger, retry and notes files, `codegraph.md`, and the tasks' own product edits.
+
+**Outward actions that a task needs.** When a task's acceptance criteria need an outward action (push, merge, pull request, a GitHub post, an install on a shared or real target, a virtual machine, a paid run), the action is not performed and no brief can turn it on. The review finds the criterion unmet and the normal path applies: the fix pass, the ladder, then `E-HALT-QA` and `blocked`.
+
+**Never stops the run.** The notice for N of 20 or more, the optional auggie call and the one codegraph check never stop the run.
+
+## 9. Clauses this reference replaces
+
+For an unattended run only:
+
+- The inline-prompt bullet of Wave 0 step 3: replaced in section 1. The other step 3 bullets stay.
+- The three existing staging sentences: the paragraph of the skill's Q2 step that starts "Untracked files in the touched set are part of the review package", the introduction of `refs/ledger.md`, and the `.dev/tasks/` bullet of `refs/managed-workspace.md`. Only the clause in each that says `.dev/tasks/` is staged is not executed, because the coordinator stages it. The rest of each sentence still applies: the review-package rule for untracked files, the ledger introduction and the managed bullet. None of the three files is edited.
+- Every question, offer and wait that the protocol prints for a person, as sections 5 and 6 say.

diff --git a/plugins/superclaude/skills/sc-implement-protocol/refs/unattended.md b/plugins/superclaude/skills/sc-implement-protocol/refs/unattended.md
new file mode 100644
index 000000000..3e3e9f0ea
--- /dev/null
+++ b/plugins/superclaude/skills/sc-implement-protocol/refs/unattended.md
@@ -0,0 +1,160 @@
+# Unattended run (`--unattended`)
+
+Loaded **only** when the invocation carries `--unattended` as a standalone argument token (the switch rules are in `~/.claude/commands/sc/implement.md`, section "Unattended mode"). It replaces the clauses named below for that run only. An attended run never loads it, and every other rule of the protocol, `refs/qa.md`, `refs/ledger.md`, `refs/retry.md` and `refs/managed-workspace.md` applies unchanged. The shared worker rules (WC-2 to WC-11) are in `~/.claude/WORKER-CONTRACT.md`.
+
+In this mode nothing asks a person. Each point where the protocol would ask resolves as a documented default or as a `blocked` contract whose `blocked_question` holds the question as data. The run ends with exactly one `write` call that produces `<report-dir>/return-contract.yaml`, once and last.
+
+`<helper>` below means `uv run --no-project python "<skill base>/scripts/unattended_report.py"`, where `<skill base>` is the directory the loaded skill announces. `<root>` is the checkout root. Pass `--root "<root>"` to `check-dir` and `write` unless the working directory is `<root>`.
+
+## 1. Intake (Wave 0, before anything else)
+
+At the start of Wave 0 run `<helper> parse -- "<raw arguments>"` and read the one JSON object it prints. Exit 2 is a refusal: the object then carries `refusal` (the exact text), `stop_code` (an `E-*` code, or null) and `reason` (or null). Stop on a refusal. The keys of a finished scan are `unattended`, `report_dir`, `report_dir_count`, `plan_review`, `plan_only`, `waive_plan_review`, `source` (the raw source tokens, not classified) and `rest` (the pass-through options).
+
+**Report directory.** The report directory is usable when `report_dir_count` is 1 and `check-dir` accepts it. Run `<helper> check-dir --report-dir <dir>` before any work. Run it again after Wave 0 step 5 has resolved the ledger directory or the package, adding `--ledger-dir <dir>` or `--package <dir>` and `--source <file>`. The check refuses a directory that holds the ledger, the package or the source, and one that already holds a `return-contract.yaml`. Each refusal is one line (`unusable report directory: <reason>`, exit 2).
+
+**Refusals that come before any plan is read.** When the report directory is usable and `parse` finished the line, each of these ends the run with one `write` call that has no `--plan`, no `--tasks-total`, no `--mode`, no `--final-review` and no `--archive` and no `--ledger` (the helper then writes `plan_sha256: null`, `plan_path: null`, `mode: null`, `tasks_total: 0`, `tasks_complete: 0`, `report_path: null`, `artifacts: []`, `final_review: n/a`, `archive: n/a`):
+
+- `E-NO-SOURCE`, `E-SOURCE-MISSING` and `E-LEGACY`: `--stop <code>`, status `failed`, `reason` the bare code.
+- `--force`: `parse` reports `stop_code` `E-NO-RULING`. Pass `--stop E-NO-RULING`. The status is `blocked` and the helper writes its own fixed question; no question file is needed.
+- A waiver given together with `--plan-review`: `parse` reports `E-PLAN-NOT-REVIEWED` with `reason` `waiver-conflict`. Pass `--stop E-PLAN-NOT-REVIEWED --reason waiver-conflict`. The status is `failed`.
+
+`parse` itself reports only `E-NO-RULING`, `E-LEGACY` and the waiver conflict. `E-SOURCE-MISSING` and the empty-invocation, two-path and `.claude/` path `E-NO-SOURCE` cases come from Wave 0 step 3 of the skill, unchanged, not from `parse`; so a stale managed path still resolves to its `done/` package, and a re-run of finished work still ends as finished. The `E-NO-SOURCE` of an inline prompt comes from the replacement clause below, not from step 3 and not from `parse`.
+
+Which `--report-dir` counts: the helper counts the option among the tokens the switch rules allow (the option prefix, or after a single existing file path), and it keeps scanning after an early refusal.
+
+**Replacement for the inline-prompt bullet of Wave 0 step 3.** Under `--unattended`, leftover non-flag text with no existing path is not an inline prompt. It stops the run with `E-NO-SOURCE` before anything is persisted and before the gate, so no `.dev/implement/<slug>/source.md` is written (a review panel needs a file to read). Write the pre-plan record above with `--stop E-NO-SOURCE`. The other bullets of step 3 stay as they are: `E-SOURCE-MISSING` for a missing path or a directory, and the two-path and `.claude/` path `E-NO-SOURCE` cases.
+
+**Refusals that stay in chat only.** These write no contract, because there is no usable report directory or no finished scan. Print the exact text `parse` or `check-dir` gave, do nothing else, and still send `worker_done --outcome failed` as WC-5 says:
+
+- a missing report directory, `--report-dir` given twice, or an unusable one (the WC-4 text `unattended mode needs exactly one report directory: --report-dir <dir>, or this command's own directory output flag`, or the `check-dir` line);
+- `--report-dir`, `--plan-review` or `--plan-only` without `--unattended` (`--report-dir, --plan-review and --plan-only need --unattended`), and `--waive-plan-review` without it (`--waive-plan-review needs --unattended`);
+- `--plan-review` given twice (`--plan-review may be given only once`);
+- a line the scanner cannot finish (an unbalanced quote: `cannot read the argument line: unbalanced quote`).
+
+This is a stated limit: for these cases the sweep still sees a silent worker, and the contract does not remove that problem.
+
+An empty plan file is a different case: it is `E-NO-TASKS` with a real `--plan` path and its hash. `tasks_total: 0` beside a pre-plan code and `plan_path: null` means that no plan was read.
+
+Then continue Wave 0 through step 4 (read the source and count its tasks: the number passed later as `--tasks-total` is the protocol's own count from step 4, never a count of ledger lines). Managed detection and `E-MANAGED-*` run as the protocol says. A managed plan with `--skip-final-review` is refused here, before any write: `--stop E-ARCHIVE-BLOCKED --reason skip-final-review --final-review skipped --archive blocked`, status `failed`. On a legacy source the flag keeps its meaning.
+
+## 2. The plan-review gate
+
+After source resolution and managed detection, and after the existing `E-MANAGED-REVIEW-FAIL` check, run on every invocation, before any ledger or product write:
+
+`<helper> gate --report <plan-review> --plan <plan path>`
+
+It prints one JSON object (`ok`, `status`, `reason`, `review`, `spec12`, `confirmed`, `check_exit`, `hint`, `waived`) and exits 0 when `ok` is true, else 2. The object holds counts, codes and the report path, never finding text. `<plan path>` is the managed `<slug>.md`, else the source file.
+
+On a refusal, map it to `E-PLAN-NOT-REVIEWED` with `--reason <r>`, where `r` is the gate's `reason`:
+
+| `status` | `reason` | Meaning |
+|---|---|---|
+| `failed` | `no-report` | the brief gave no `--plan-review` |
+| `failed` | `unreadable` | the report is not a readable file |
+| `failed` | `not-stoprule` | no stoprule sentinel, or no `verdict:` last line |
+| `failed` | `over-cap` | the review number is outside 1 to 3 |
+| `failed` | `plan-changed` | the plan changed after the review |
+| `failed` | `verifier-missing` | the stoprule verifier is not installed (never a pass) |
+| `failed` | `tampered` | the verifier exited non-zero, timed out, or a PASS names a confirmed blocker |
+| `failed` | `plan-unreadable` | the plan cannot be read |
+| `failed` | `waiver-conflict` | the waiver was given together with a report |
+| `blocked` | `fail-review-1`, `fail-review-2`, `fail-review-3` | the panel's last verdict was FAIL at that review |
+
+A `blocked` refusal needs a question file (section 5). For `fail-review-1` and `fail-review-2` the hint says to revise the plan and run the next review. For `fail-review-3` the loop ended with open blocking findings: the question names the report's `## Escalation to the user` section, and the coordinator takes it to the owner. Implement runs no review, never retries one and never grades one. The result writes only the contract: no ledger line, no product write.
+
+**What passes the gate.** All of: a readable report whose last non-empty line is `verdict: PASS`; its last stoprule sentinel has `review=N/3` with N from 1 to 3 and `confirmed=0`; the sentinel's `spec=` equals the first 12 hex of the SHA-256 of the plan read as UTF-8 text; and the stoprule verifier, run without `--spec`, exits 0. The report is bound to the plan by that hash, so a plan edited after the review is `plan-changed`. Without `--spec` the verifier does not re-read files the report cites, so a resume or a re-run of finished work passes the same gate after the build edited them.
+
+**Only two things pass the gate besides a passing report.** `--plan-only` makes `--plan-review` optional (section 4). `--waive-plan-review` skips the report checks (section 3).
+
+## 3. The waiver
+
+`--waive-plan-review` replaces `--plan-review` and nothing else. The owner confirmed it exists. It is passed in the brief only by the coordinator, after the owner approved the waiver for that issue in chat or on the dashboard, never from a file. The helper cannot verify that approval. No environment variable, plan field, ledger line, default, earlier run or resume `Command:` line enables it, so every run that waives passes the flag again. A worker never adds it.
+
+- Run `<helper> gate --plan <plan path> --waive-plan-review` (no `--report`). It prints `ok: true`, `waived: true` and runs no verifier. It refuses an unreadable plan (`plan-unreadable`) and a report given with the waiver (`waiver-conflict`).
+- On the `write` call, leave out `--plan-review-json`: the helper reads the standalone `--waive-plan-review` token from `--command` and records `plan_review: {waived: true, report: null, spec12: null, review: null}`. It refuses a `--plan-review-json` that contradicts the command line.
+- A waived run that finishes every task ends `partial` with the `unresolved` line `plan review waived by the brief (--waive-plan-review)`, never `succeeded`. A waived run that halts or is refused keeps that status.
+
+## 4. Up-front acceptance-criteria check and the preflight
+
+**Up-front check.** After the ledger header is opened (Wave 0 step 6) and before the run's first `start` line, run AC QUALIFY for every task not yet `complete`. It is read-only; the per-task check at Q0 stays. A task with no acceptance criteria stops the run with `E-NO-AC` (`failed`), naming that task, before any product write: `--stop E-NO-AC`. A managed plan is pinned at its first `start` line, so a task 7 without criteria must not be found after six tasks.
+
+**Preflight (`--plan-only`).** `--plan-only` runs the intake, the source and managed checks, the `--skip-final-review` refusal, the gate, the up-front check and the read-only ledger checks, then stops. It opens no ledger (not even the header), writes no `start` line, ref, snapshot, `codegraph.md` or product file, and creates no `.dev/implement/` folder. It writes only its contract:
+
+- Pass `--plan-only` to `write`, with `--final-review n/a` and `--archive n/a` (or `--archive already-archived`).
+- `--plan-review` is optional. Given, the gate runs and must pass. Absent (and no waiver), the gate is not evaluated and the contract says `preflight: ready-gate-not-checked` with a `preflight_note`: that is not permission to build, because a real run still needs a passing `--plan-review` or the coordinator's waiver. With a passing report it says `ready`; with the waiver `ready-gate-waived` (status `partial`).
+- With `--stop none` the helper reads an existing ledger without changing it, and reports what a real run would stop on: resume rows P and H (`blocked`, `operator-review-not-run`), a `blocked` line after a `retry` record at attempt 5 (`blocked`, `ladder-end`), `E-PLAN-CHANGED` after the first `start` line, `E-LEDGER-CORRUPT`, and an already archived plan (succeeded). Each `blocked` preflight result needs a question file.
+- Any refusal keeps the status and reason the real run would give. `report_path` is `null` and `artifacts` is empty. A preflight binds nothing: the real run is a separate Task with its own report directory and repeats every check.
+
+## 5. Exits: the one `write` call
+
+Every exit path ends with one `write` call, once and last, after the ledger is flushed: every STOP, a finished run, a resume that finds the work done, and (once a usable report directory is known) every pre-run refusal. Write no provisional contract at the start: a contract that exists while the run is going would make the coordinator think a live worker had finished. A killed run leaves none, and the next Task resumes from the ledger. A re-run of finished work writes only its own contract, with no ledger or product write.
+
+```
+<helper> write --report-dir <dir> --root "<root>" --stop <code|none> --command "<exact command line>"
+  [--ledger <ledger>] --plan <plan path> --tasks-total <n> --mode <managed|legacy-file>
+  --final-review <pass|issues|skipped|not-run|n/a> --archive <archived|already-archived|blocked|n/a>
+  [--reason <token>] [--halt-reason <token>] [--question-file <f>] [--followups-json <f>]
+  [--unresolved-json <f>] [--plan-review-json <f>] [--exclude-json <f>] [--plan-only]
+```
+
+- `--stop` is the STOP code, or `none`. The helper maps every code of the STOP table to a status and refuses an unknown one. `index-locked` is a helper-only token (not an `E-*` code): the lock still exists after the wait-and-recheck rule of WC-9; the lock path and its age go in the question file; the status is `blocked`.
+- `--command` is the exact command line as the worker received it, with every flag.
+- `--ledger` is the ledger path once Wave 0 step 5 has resolved it; leave it out before that. The helper reads it only if the file exists and never changes it. After a managed archive pass the package's new `done/` paths for `--plan` and `--ledger`, so `plan_path` is the plan's new path in the `done/` folder.
+- `--tasks-total` is the count from Wave 0 step 4. `tasks_complete` is derived from the ledger (tasks whose latest verdict is `complete`).
+- `--stop none` is accepted only when the ledger backs it: every task complete and, managed, `--archive archived` or `already-archived`; legacy, a `--final-review` that matches the ledger's FINAL line (`pass` or `issues`), `skipped`, or a single task. A ledger whose last record is a halt or a blocked line gives `blocked` with `E-HALT-QA`. The helper refuses anything else (exit 2, nothing written).
+- A truncated or unparseable ledger gives `failed` with `E-LEDGER-CORRUPT`, whatever `--stop` says. The helper never repairs it.
+- `--plan-review-json` (when a report was gated): an object with only the keys `report`, `review`, `verdict`, `spec12`, `check_exit`, `waived`, taken from the gate's printed fields (`report` is the path passed, `verdict` is `PASS` when the gate passed and `FAIL` for a `fail-review-n` refusal). The gate's own output has more keys (`ok`, `status`, `reason`, `confirmed`, `hint`); the helper refuses a file that holds them, so copy only those six.
+- `--followups-json`: `{"notes_files": [<paths>], "minor_count": <n>, "safety_scan": "clean|hit|unavailable|not-run"}`. `--unresolved-json`: a list of non-empty strings, one per cause of a `partial` status. A safety-scan `hit`, a task completed under an earlier `Ruling:` line, FINAL `issues` on a legacy run and the waiver each add their own line, so do not repeat them.
+- `--exclude-json`: a list of the paths `git check-ignore` reports among the product files, notes files and `codegraph.md`. The helper runs no git command, so it cannot find ignored paths itself. It also drops paths outside the checkout.
+- Write every optional input file into a private directory made with `mktemp -d` under `/tmp`, never into the report directory, the ledger directory or the package (only the helper writes the report directory). The helper never runs an input; question text is data and never changes the status.
+- **Question file.** Every `blocked` result needs `--question-file`, except the `--force` stop, whose question the helper writes itself. Write into it, as what is needed and not as a prompt to this session: the task id or the report path, the unmet criterion or blocking finding or the reason, a proposed next step, and the closing line `Next: fix | ruling | resume`. For `no-snapshot`, `head-moved` and `no-evidence` a Ruling is ineligible, so end with `Next: fix | resume`; the helper decides the ending and drops any `Next:` line you write. For a `fail-review` result build it from the gate's `hint` and the path of the report's `## Escalation to the user` section; it holds counts and the report path, never finding text. A `write` without a question file for a blocked result is refused and writes nothing. The text is capped at 4000 characters.
+- A refused `write` prints `write refused: <reason>` on stderr, writes nothing and exits 2. Fix the input it names and call it again; a call that succeeds is the end of the run. The helper also refuses to write into a directory that already holds a contract.
+
+Stop codes and what each gives (the helper computes the status; do not decide it):
+
+| Outcome | `--stop` and options | `worker_status` |
+|---|---|---|
+| every task complete, archived or finished | `none` | `succeeded`, or `partial` when any `unresolved` line exists |
+| a halt | `E-HALT-QA [--halt-reason <r>]` | `blocked` |
+| plan review FAIL | `E-PLAN-NOT-REVIEWED --reason fail-review-<n>` | `blocked` |
+| any other gate refusal | `E-PLAN-NOT-REVIEWED --reason <r>` | `failed` |
+| final review `issues` | `E-ARCHIVE-BLOCKED --final-review issues --archive blocked` | `blocked` |
+| archive helper refusal | `E-ARCHIVE-BLOCKED --reason <the helper's code>`, `--final-review` not `issues` | `failed` |
+| archive marker found | `E-ARCHIVE-MARKER --archive blocked` | `failed` |
+| lock still present after the waits | `index-locked` | `blocked` |
+| a stop that needs a re-run | `E-RESUME-NEEDED --reason <reviewer-down, erase-incomplete, ref-failed or adviser-missing>` | `failed` |
+| the `--force` stop | `--stop E-NO-RULING` (the helper writes its fixed question, see section 1) | `blocked` |
+| every other code of the STOP table except `E-NO-RULING` | `--stop <code>` | `failed` |
+
+## 6. Where the protocol asks a person, and what happens instead
+
+- **Ruling halts (`E-HALT-QA`, `E-NO-RULING`).** The `blocked` and `halt` lines are written as today. The step that asks a targeted question does not run: no question is asked. The question goes in `blocked_question` through the question file (task id, unmet criterion or blocking finding, proposed acceptance, reason, cost if wrong; `Next: fix | resume` for the three ineligible halts). A `Ruling:` line is never written for any input, because it records the person's own confirmation, and a brief or a coordinator's reply is another agent's message. An eligible Ruling already in the ledger is honoured: resume row R appends the post-ruling `complete` line as today, and a task completed that way makes the run `partial`.
+- **Resume rows P and H.** Both start an operator review, which a person starts by design. Neither runs. Before any write, report `blocked` with `--stop E-HALT-QA --halt-reason operator-review-not-run`; the helper names the first non-complete task. Append nothing to the ledger. Rows 1, R, S, V, X, O and B run as today.
+- **`E-RESUME-NEEDED`.** Write no ledger line and ask nothing. Pass the reason (`reviewer-down`, `erase-incomplete`, `ref-failed` or `adviser-missing`); the status is `failed`. The coordinator may re-run it as a new Task with a new report directory.
+- **Archive outcomes.** A managed plan with `--skip-final-review` was refused in section 1. A FINAL `issues` ends `E-ARCHIVE-BLOCKED`, `blocked`, with the package left in `to-do/`; the question holds the blocking defect and its `path:line` evidence. A helper refusal ends `failed` with its code verbatim in `reason`. An existing `.archiving` marker ends `E-ARCHIVE-MARKER`, `failed`; the run never runs `--clear-marker`. After an archive, `plan_path` is the plan's new path in the `done/` folder.
+- **Follow-up print.** The print and the safety scan run as the protocol says. Record the result in `--followups-json`. Make no issue offer.
+- **Anything else that would ask.** Take the documented default, or end `blocked`. Every blocked outcome is reported and never asked, whatever the brief's blocked-gate policy says.
+
+## 7. Parallel, extras and nested calls
+
+- **Parallel rule.** Independent-set markers (`independent`, `parallel-ok`, the heading `Independent`) are ignored. Tasks run in source order, one at a time, so a task keeps the retry ladder; a batch task would get none and halt `batch`.
+- **Extras.** Each Q6 extra runs in the background. Wait in steps of at most 240 seconds (WC-10), up to 20 minutes per extra. At the cap stop the command, record the extra as `skip` (the ledger has no timeout value) and add one `unresolved` line; the status is `partial`. Extras never change a verdict.
+- **Nested calls.** The `sc:impact-protocol` calls at Q1 and Q6 receive `--unattended --output-dir <report-dir>/nested/impact-<n>/` in place of the ledger-directory output paths. `<n>` counts from 1 and is never reused. This is the one nested call that is exempt from the nested-result stop: it is advisory and fail-open, so its caller never stops. Read the nested `return-contract.yaml`; a nested `blocked`, `failed` or missing contract counts as `graph:absent`, the contract stays in `artifacts`, and the step goes on. The helper lists the nested contracts that exist in `artifacts`. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`. The optional managed delegates (`sc:adversarial`, `sc:reflect`) are not run; record a skip in `--unresolved-json` only when a plan asked for one.
+
+## 8. Forbidden and allowed
+
+**Forbidden.** Commit, push, merge, open a pull request, any GitHub write, staging anything (including `.dev/tasks`), a `Ruling:` line, any Orca call, and clearing an archive marker. Stage nothing; the coordinator stages `.dev/tasks` (WC-9 of `~/.claude/WORKER-CONTRACT.md`).
+
+**Allowed (WC-9).** The Q0 private-index snapshot and the `refs/superclaude/implement/` refs, `sc_retry_revert`, the archive helper's move, the ledger, retry and notes files, `codegraph.md`, and the tasks' own product edits.
+
+**Outward actions that a task needs.** When a task's acceptance criteria need an outward action (push, merge, pull request, a GitHub post, an install on a shared or real target, a virtual machine, a paid run), the action is not performed and no brief can turn it on. The review finds the criterion unmet and the normal path applies: the fix pass, the ladder, then `E-HALT-QA` and `blocked`.
+
+**Never stops the run.** The notice for N of 20 or more, the optional auggie call and the one codegraph check never stop the run.
+
+## 9. Clauses this reference replaces
+
+For an unattended run only:
+
+- The inline-prompt bullet of Wave 0 step 3: replaced in section 1. The other step 3 bullets stay.
+- The three existing staging sentences: the paragraph of the skill's Q2 step that starts "Untracked files in the touched set are part of the review package", the introduction of `refs/ledger.md`, and the `.dev/tasks/` bullet of `refs/managed-workspace.md`. Only the clause in each that says `.dev/tasks/` is staged is not executed, because the coordinator stages it. The rest of each sentence still applies: the review-package rule for untracked files, the ledger introduction and the managed bullet. None of the three files is edited.
+- Every question, offer and wait that the protocol prints for a person, as sections 5 and 6 say.

diff --git aa/src/superclaude/commands/implement.md b/src/superclaude/commands/implement.md
index e15f0eb17..c013253b6 100644
--- aa/src/superclaude/commands/implement.md
+++ b/src/superclaude/commands/implement.md
@@ -107,7 +107,7 @@ The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This sect
 - **Person-mode flags.** None exists, so none is refused. `--force` stays `E-NO-RULING`, removed flags stay `E-LEGACY`, `--ledger` keeps its `E-LEDGER-PATH` rule, `--commit-tasks` is refused as today, and a managed plan with `--skip-final-review` is refused before any write as `E-ARCHIVE-BLOCKED`.
 - **Sources.** One existing file. An inline prompt is refused with `E-NO-SOURCE`, because there is no file for a review panel to read. An informal file is a one-task source and the contract records `mode: legacy-file`. Tasks run in source order; independent-set markers are ignored.
 - **Gates.** The plan-review gate runs before any ledger or product write: `--plan-review <report>` is required unless `--plan-only` or `--waive-plan-review` is given, and must be the final report of the review panel on this plan, with verdict PASS and no blocking finding, bound to the plan's current text. Without a passing report, and with neither exception given, the run stops with `E-PLAN-NOT-REVIEWED` (`failed`, or `blocked` when the panel's last verdict was FAIL), builds nothing and never runs or grades a review itself. `--plan-only` runs the same checks and builds nothing; a `--plan-only` run without a report ends `ready-gate-not-checked`, which is not permission to build, and with a report the gate runs and must pass. `--waive-plan-review` replaces the report only when the coordinator passes it in the brief after the owner approved the waiver for that issue; it is never given together with `--plan-review`, and a run that finishes under it ends `partial`. Every other point where the protocol would ask a person resolves as a documented default or as `blocked`, with the question in `blocked_question`, never as a question to a person; every blocked outcome is reported, whatever the brief's blocked-gate policy says. The run never writes a `Ruling:` line. The N>=20 notice, the optional auggie call and the one codegraph check never stop it.
-- **Nested invocations.** The `sc:impact-protocol` calls at Q1 and Q6 receive `nested/impact-<n>/` together with `--unattended` and `--output-dir <report-dir>/nested/impact-<n>/`, `<n>` counting from 1 and never reused. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`; the optional delegates are not run. Each nested contract is listed in `artifacts`, also when the call failed, and is read by the nested-result rule of `~/.claude/WORKER-CONTRACT.md`.
+- **Nested invocations.** The `sc:impact-protocol` calls at Q1 and Q6 receive `nested/impact-<n>/` together with `--unattended` and `--output-dir <report-dir>/nested/impact-<n>/`, `<n>` counting from 1 and never reused. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`; the optional delegates are not run. The impact call is advisory and fail-open, the one exception to the nested-result rule of `~/.claude/WORKER-CONTRACT.md`: a nested `blocked`, `failed` or missing contract counts as `graph:absent`, each nested contract that exists is listed in `artifacts` also when the call failed, and the step goes on.
 - **Outward actions.** Commit, push, merge, pull request, any GitHub write, staging anything (including `.dev/tasks`), a `Ruling:` line, clearing an archive marker and any Orca call are off; stage nothing, the coordinator stages `.dev/tasks`. The private-index snapshot and its refs, the revert, the archive helper's move, the ledger, the retry and notes files, `codegraph.md` and the tasks' own product edits stay allowed. An outward action that a task's acceptance criteria need is not performed; review finds the criterion unmet and the normal path applies.
 
 ## Boundaries

diff --git aa/plugins/superclaude/commands/implement.md b/plugins/superclaude/commands/implement.md
index e15f0eb17..c013253b6 100644
--- aa/plugins/superclaude/commands/implement.md
+++ b/plugins/superclaude/commands/implement.md
@@ -107,7 +107,7 @@ The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This sect
 - **Person-mode flags.** None exists, so none is refused. `--force` stays `E-NO-RULING`, removed flags stay `E-LEGACY`, `--ledger` keeps its `E-LEDGER-PATH` rule, `--commit-tasks` is refused as today, and a managed plan with `--skip-final-review` is refused before any write as `E-ARCHIVE-BLOCKED`.
 - **Sources.** One existing file. An inline prompt is refused with `E-NO-SOURCE`, because there is no file for a review panel to read. An informal file is a one-task source and the contract records `mode: legacy-file`. Tasks run in source order; independent-set markers are ignored.
 - **Gates.** The plan-review gate runs before any ledger or product write: `--plan-review <report>` is required unless `--plan-only` or `--waive-plan-review` is given, and must be the final report of the review panel on this plan, with verdict PASS and no blocking finding, bound to the plan's current text. Without a passing report, and with neither exception given, the run stops with `E-PLAN-NOT-REVIEWED` (`failed`, or `blocked` when the panel's last verdict was FAIL), builds nothing and never runs or grades a review itself. `--plan-only` runs the same checks and builds nothing; a `--plan-only` run without a report ends `ready-gate-not-checked`, which is not permission to build, and with a report the gate runs and must pass. `--waive-plan-review` replaces the report only when the coordinator passes it in the brief after the owner approved the waiver for that issue; it is never given together with `--plan-review`, and a run that finishes under it ends `partial`. Every other point where the protocol would ask a person resolves as a documented default or as `blocked`, with the question in `blocked_question`, never as a question to a person; every blocked outcome is reported, whatever the brief's blocked-gate policy says. The run never writes a `Ruling:` line. The N>=20 notice, the optional auggie call and the one codegraph check never stop it.
-- **Nested invocations.** The `sc:impact-protocol` calls at Q1 and Q6 receive `nested/impact-<n>/` together with `--unattended` and `--output-dir <report-dir>/nested/impact-<n>/`, `<n>` counting from 1 and never reused. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`; the optional delegates are not run. Each nested contract is listed in `artifacts`, also when the call failed, and is read by the nested-result rule of `~/.claude/WORKER-CONTRACT.md`.
+- **Nested invocations.** The `sc:impact-protocol` calls at Q1 and Q6 receive `nested/impact-<n>/` together with `--unattended` and `--output-dir <report-dir>/nested/impact-<n>/`, `<n>` counting from 1 and never reused. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`; the optional delegates are not run. The impact call is advisory and fail-open, the one exception to the nested-result rule of `~/.claude/WORKER-CONTRACT.md`: a nested `blocked`, `failed` or missing contract counts as `graph:absent`, each nested contract that exists is listed in `artifacts` also when the call failed, and the step goes on.
 - **Outward actions.** Commit, push, merge, pull request, any GitHub write, staging anything (including `.dev/tasks`), a `Ruling:` line, clearing an archive marker and any Orca call are off; stage nothing, the coordinator stages `.dev/tasks`. The private-index snapshot and its refs, the revert, the archive helper's move, the ledger, the retry and notes files, `codegraph.md` and the tasks' own product edits stay allowed. An outward action that a task's acceptance criteria need is not performed; review finds the criterion unmet and the normal path applies.
 
 ## Boundaries


Codegraph context
index_state: fresh
checked_at: 2026-12-14T17:35:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-733
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-733
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: tests/skills/test_worker_contract.py reads the command file (Unattended mode section checks and nested-line check); the plugin copies must equal the sources

Delta diff from the previous reviewed tree (empty on the first review): diff --git aa/src/superclaude/commands/implement.md b/src/superclaude/commands/implement.md
index e15f0eb17..c013253b6 100644
--- aa/src/superclaude/commands/implement.md
+++ b/src/superclaude/commands/implement.md
@@ -107,7 +107,7 @@ The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This sect
 - **Person-mode flags.** None exists, so none is refused. `--force` stays `E-NO-RULING`, removed flags stay `E-LEGACY`, `--ledger` keeps its `E-LEDGER-PATH` rule, `--commit-tasks` is refused as today, and a managed plan with `--skip-final-review` is refused before any write as `E-ARCHIVE-BLOCKED`.
 - **Sources.** One existing file. An inline prompt is refused with `E-NO-SOURCE`, because there is no file for a review panel to read. An informal file is a one-task source and the contract records `mode: legacy-file`. Tasks run in source order; independent-set markers are ignored.
 - **Gates.** The plan-review gate runs before any ledger or product write: `--plan-review <report>` is required unless `--plan-only` or `--waive-plan-review` is given, and must be the final report of the review panel on this plan, with verdict PASS and no blocking finding, bound to the plan's current text. Without a passing report, and with neither exception given, the run stops with `E-PLAN-NOT-REVIEWED` (`failed`, or `blocked` when the panel's last verdict was FAIL), builds nothing and never runs or grades a review itself. `--plan-only` runs the same checks and builds nothing; a `--plan-only` run without a report ends `ready-gate-not-checked`, which is not permission to build, and with a report the gate runs and must pass. `--waive-plan-review` replaces the report only when the coordinator passes it in the brief after the owner approved the waiver for that issue; it is never given together with `--plan-review`, and a run that finishes under it ends `partial`. Every other point where the protocol would ask a person resolves as a documented default or as `blocked`, with the question in `blocked_question`, never as a question to a person; every blocked outcome is reported, whatever the brief's blocked-gate policy says. The run never writes a `Ruling:` line. The N>=20 notice, the optional auggie call and the one codegraph check never stop it.
-- **Nested invocations.** The `sc:impact-protocol` calls at Q1 and Q6 receive `nested/impact-<n>/` together with `--unattended` and `--output-dir <report-dir>/nested/impact-<n>/`, `<n>` counting from 1 and never reused. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`; the optional delegates are not run. Each nested contract is listed in `artifacts`, also when the call failed, and is read by the nested-result rule of `~/.claude/WORKER-CONTRACT.md`.
+- **Nested invocations.** The `sc:impact-protocol` calls at Q1 and Q6 receive `nested/impact-<n>/` together with `--unattended` and `--output-dir <report-dir>/nested/impact-<n>/`, `<n>` counting from 1 and never reused. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`; the optional delegates are not run. The impact call is advisory and fail-open, the one exception to the nested-result rule of `~/.claude/WORKER-CONTRACT.md`: a nested `blocked`, `failed` or missing contract counts as `graph:absent`, each nested contract that exists is listed in `artifacts` also when the call failed, and the step goes on.
 - **Outward actions.** Commit, push, merge, pull request, any GitHub write, staging anything (including `.dev/tasks`), a `Ruling:` line, clearing an archive marker and any Orca call are off; stage nothing, the coordinator stages `.dev/tasks`. The private-index snapshot and its refs, the revert, the archive helper's move, the ledger, the retry and notes files, `codegraph.md` and the tasks' own product edits stay allowed. An outward action that a task's acceptance criteria need is not performed; review finds the criterion unmet and the normal path applies.
 
 ## Boundaries

Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-implement-protocol/refs/unattended.md:142 anchor=src/superclaude/commands/implement.md:110 chk=n,y,n,n family=nested-result fix=Make the two files agree: add the Nested invocations clause of the command's Unattended mode section to the replaced clauses of section 9 of refs/unattended.md, or change implement.md:110 to say a blocked, failed or missing impact contract counts as graph:absent instead of is read by the nested-result rule covers="a nested `blocked`, `failed` or missing contract counts as `graph:absent`" first=start origin=inherited: the reference says the impact call is the one nested call exempt from the nested-result stop, but the command file still says each nested contract is read by the nested-result rule of WORKER-CONTRACT.md, which stops the caller on a nested blocked.

Saved-probe re-check hit locations (may be empty): src/superclaude/commands/implement.md:106:- **Contract.** `<report-dir>/return-contract.yaml` is written once, last and only by the helper, on every outcome that has a report directory, with the implement-specific facts in one `implement:` mapping (`staging: deferred` among them). `worker_status` is computed from the ledger, never from memory; `report_path` is the ledger and `artifacts` lists the product files, the task notes files, `codegraph.md` and the nested contracts, leaving out paths git ignores and paths outside the repository (WC-4), except that a `--plan-only` run and a refusal before any plan is read write `report_path: null` and `artifacts: []`. A killed run leaves no contract; the next Task resumes from the ledger.
src/superclaude/commands/implement.md:110:- **Nested invocations.** The `sc:impact-protocol` calls at Q1 and Q6 receive `nested/impact-<n>/` together with `--unattended` and `--output-dir <report-dir>/nested/impact-<n>/`, `<n>` counting from 1 and never reused. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`; the optional delegates are not run. The impact call is advisory and fail-open, the one exception to the nested-result rule of `~/.claude/WORKER-CONTRACT.md`: a nested `blocked`, `failed` or missing contract counts as `graph:absent`, each nested contract that exists is listed in `artifacts` also when the call failed, and the step goes on.
src/superclaude/skills/sc-implement-protocol/refs/unattended.md:142:- **Nested calls.** The `sc:impact-protocol` calls at Q1 and Q6 receive `--unattended --output-dir <report-dir>/nested/impact-<n>/` in place of the ledger-directory output paths. `<n>` counts from 1 and is never reused. This is the one nested call that is exempt from the nested-result stop: it is advisory and fail-open, so its caller never stops. Read the nested `return-contract.yaml`; a nested `blocked`, `failed` or missing contract counts as `graph:absent`, the contract stays in `artifacts`, and the step goes on. The helper lists the nested contracts that exist in `artifacts`. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`. The optional managed delegates (`sc:adversarial`, `sc:reflect`) are not run; record a skip in `--unresolved-json` only when a plan asked for one.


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
