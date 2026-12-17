cb8e63bbf4f72c0584d865ffe6188e77893f3e10
Review one task for spec compliance.

Task brief: ## Task 6: Add the Unattended mode section to commands/implement.md and register it in the contract test

Depends on: Task 5

Edit `src/superclaude/commands/implement.md`: the `argument-hint` (line 7) gains the text `[--unattended --report-dir <dir> --plan-review <report> [--plan-only] [--waive-plan-review]]` (N7: the waiver flag sits beside the other new flags) inserted before the final `[--commit-tasks]`, so the hint still ends with `[--commit-tasks]` (`tests/skills/test_implement_commit_rules.py` lines 119 to 120); the Usage block and the Options table (lines 37 to 61) gain rows for `--unattended`, `--report-dir`, `--plan-review`, `--plan-only` and `--waive-plan-review` (N7; each valid only together with `--unattended`); the Behavioral Flow step 4 also prints the contract path under `--unattended`; and a new `## Unattended mode` section is added after `## Codegraph` and before `## Boundaries`, shaped like the sections in `src/superclaude/commands/task.md` (line 165) and `src/superclaude/commands/workflow.md` (line 85). Requirements UI-01 to UI-05, UI-13, UI-14, UI-19, UI-21 to UI-23, UI-28 (no detection of Orca, launch level or guard), UI-31. The first line of the section points to `~/.claude/WORKER-CONTRACT.md`; the section also points to `~/.claude/skills/sc-implement-protocol/refs/unattended.md`, where the detail lives.

The section has these bullets: Switch (UI-01); Report directory (exactly one `--report-dir`; the exact WC-4 text; usable-directory rules; the helper checks them first and again after the ledger directory or package is known); Contract (`<report-dir>/return-contract.yaml` written on every outcome, once and last, by the helper, with the `implement:` mapping; a killed run leaves none; `staging: deferred`); Person-mode flags (none exists, none refused; `--force` stays `E-NO-RULING`, removed flags `E-LEGACY`, `--ledger` its `E-LEDGER-PATH` rule, `--commit-tasks` refused as today, a managed plan with `--skip-final-review` refused before any write as `E-ARCHIVE-BLOCKED`); Sources (one existing file; an inline prompt refused with `E-NO-SOURCE`; an informal file records `mode: legacy-file`); Gates (every point where the protocol asks a person resolves as a documented default or `blocked`, never a question; the plan-review gate with `--plan-review` required unless `--plan-only` or the waiver flag `--waive-plan-review` is given (OD-3, confirmed; C-1: valid only with `--unattended`, never together with `--plan-review`, passed only by the coordinator after the owner approved the waiver for that issue), failing with `E-PLAN-NOT-REVIEWED`; every blocked outcome is reported and never asked, whatever the brief's blocked-gate policy); Nested invocations (one physical line states that the `sc:impact-protocol` calls at Q1 and Q6 receive `nested/impact-<n>/` together with `--unattended` and `--output-dir`, `<n>` from 1 and never reused; reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`; the optional delegates are not run); Outward actions (commit, push, merge, pull request, any GitHub write, staging anything and any Orca call are off; the coordinator stages `.dev/tasks`); and a sentence that the mode is selected by the flag alone and detects neither Orca nor a launch level.

In the same task register the command so the repository test suite stays green: in `tests/skills/test_worker_contract.py` add `P4_COMMANDS = ("implement",)` after `P2_COMMANDS` (line 1015), add an `UNATTENDED_EXPECT` entry for `implement` (flags `--report-dir`, `--plan-review`, `--plan-only`, `--waive-plan-review` (OD-3); phrases `nested/impact-`, `staging`, `E-PLAN-NOT-REVIEWED`; nested `["impact"]`), add `"implement": ["impact"]` to `EXPECTED_NESTING` (line 2480) and to the literal dict in `test_expected_nesting_is_the_spec_nesting` (line 2551), update `_check_p1_set` (line 2302; the superset check includes the P4 names), `_check_p2_set` (line 2500; the expected set is P1, P2 and P4 and the exact count becomes 24) and their negative-test tables (`_P2_SET_DEFECTS`, line 2517) so they still reject a missing, extra or repeated name; then copy `src/superclaude/commands/implement.md` to `plugins/superclaude/commands/implement.md`.

Acceptance criteria:
T6.AC1: `src/superclaude/commands/implement.md` has a line `## Unattended mode` whose section contains `return-contract.yaml`, `~/.claude/WORKER-CONTRACT.md`, `--report-dir`, `--plan-review`, `--plan-only`, `--waive-plan-review` (OD-3), `nested/impact-`, `staging` and `E-PLAN-NOT-REVIEWED`, and none of `src/superclaude/`, an Orca command name, `AskUserQuestion`, `STOP AND WAIT` or `[yes / no]`; one physical line of the section contains both `nested/impact-` and `--unattended`.
T6.AC2: The `argument-hint` line contains `[--unattended --report-dir <dir> --plan-review <report> [--plan-only] [--waive-plan-review]]` and ends with `[--commit-tasks]"`, and the Options table has a `--waive-plan-review` row (N7).
T6.AC3: `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_implement_commit_rules.py tests/skills/test_implement_commit_option.py -q` passes, including `_check_no_unattended_sections`, the nested-text check and the plugin-twin byte-equality test.
T6.AC4: Every line of the command file outside the argument-hint, Usage, Options, Behavioral Flow step 4 and the new section is unchanged (`git diff` shows only those regions).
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
Start sha: cb8e63bbf4f72c0584d865ffe6188e77893f3e10
Diff against the start snapshot: diff --git aa/src/superclaude/commands/implement.md b/src/superclaude/commands/implement.md
index 0305e516d..e15f0eb17 100644
--- aa/src/superclaude/commands/implement.md
+++ b/src/superclaude/commands/implement.md
@@ -4,7 +4,7 @@ description: "Middleweight spec executor — walk a spec/PRD/tasklist, per-task
 category: workflow
 complexity: standard
 mcp-servers: [codegraph]
-argument-hint: "<path-or-prompt> [--resume] [--ledger <path>] [--skip-final-review] [--commit-tasks]"
+argument-hint: "<path-or-prompt> [--resume] [--ledger <path>] [--skip-final-review] [--unattended --report-dir <dir> --plan-review <report> [--plan-only] [--waive-plan-review]] [--commit-tasks]"
 ---
 
 # /sc:implement — Middleweight Spec Executor
@@ -45,6 +45,9 @@ STOP: need a source (file or prompt). Will not invent scope beyond that source.
 /sc:implement <path> --resume
 /sc:implement <path> --ledger <ledger-path>
 /sc:implement <path> --skip-final-review
+/sc:implement --unattended --report-dir <dir> --plan-review <report> <path>
+/sc:implement --unattended --report-dir <dir> --plan-only <path>
+/sc:implement --unattended --report-dir <dir> --waive-plan-review <path>
 ```
 
 `--spec`, `--prd`, `--tasklist` are aliases for one file. A non-path remainder is an inline prompt.
@@ -59,6 +62,11 @@ STOP: need a source (file or prompt). Will not invent scope beyond that source.
 | `--ledger <path>` | `.dev/implement/<slug>/progress.md` | Override; MUST live under `.dev/implement/`. Managed packages always use the sibling `progress.md`; any other value STOPs |
 | `--skip-final-review` | off | Skip the N>1 whole-list pass. On a managed package it also blocks archiving (FINAL is mandatory there) |
 | `--commit-tasks` | off | Commit each finished task or batch on the current branch, one commit per boundary, only when typed by the person in the option prefix of a `/sc:implement` message; rules in the protocol skill's `refs/commit-step.md` |
+| `--unattended` | off | Run with no person present and write one worker contract; see `## Unattended mode`. The other four flags below are valid only with it |
+| `--report-dir <dir>` | none | The one directory that receives `return-contract.yaml`; required with `--unattended` |
+| `--plan-review <report>` | none | The final report of the review panel on this plan; required with `--unattended` unless `--plan-only` or `--waive-plan-review` is given |
+| `--plan-only` | off | Run every start check and build nothing; the contract says whether a real run would start |
+| `--waive-plan-review` | off | Start without a review report; passed in the brief only by the coordinator after the owner approved the waiver for that issue; never together with `--plan-review` |
 
 Banned tokens (STOP `E-LEGACY`, even if a path is also present): the four removed flags named in the protocol skill STOP table. Pass a spec path instead.
 
@@ -73,7 +81,7 @@ The command file performs only:
 1. Parse `$ARGUMENTS` → one source path, or leftover text as prompt, + optional flags
 2. STOP on empty invocation / banned grammar (usage above)
 3. Hand off via Activation
-4. On skill return, print the ledger path
+4. On skill return, print the ledger path (under `--unattended`, also the path of `return-contract.yaml`)
 
 ## Activation
 
@@ -88,6 +96,20 @@ The full behavioral specification is in the protocol skill at
 
 The protocol skill runs exactly one codegraph readiness check per run (Wave 0; rules in `~/.claude/CODEGRAPH.md`). Only when `index_state` is `fresh` does the run use codegraph, for pre-edit context (definitions, callers and impact of the symbols a task touches) and for the per-task check that the change reached every dependent. Otherwise the run continues on Grep/Read and records a `graph:*` note in `codegraph.md` next to the ledger. Codegraph never causes a STOP.
 
+## Unattended mode
+
+The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This section lists only what `/sc:implement` resolves itself. The whole unattended run, step by step, is in `~/.claude/skills/sc-implement-protocol/refs/unattended.md`; the protocol skill's helper script `scripts/unattended_report.py` (subcommands `parse`, `check-dir`, `gate`, `write`) scans the arguments, checks the report directory, checks the plan-review report and writes the contract.
+
+- **Switch.** It applies only when `--unattended` is a standalone argument token outside any quoted argument, and only in the option prefix (before the source starts) or after a single existing file path; otherwise nothing here applies and no worker contract is written. The brief form is flags first: `/sc:implement --unattended --report-dir <dir> --plan-review <report> <plan path>`. The mode is selected by this flag alone; it detects neither Orca nor a launch level nor a guard.
+- **New flags.** `--report-dir`, `--plan-review`, `--plan-only` and `--waive-plan-review` are valid only together with `--unattended`. Without it, the first three are refused before any work, in chat only, with `--report-dir, --plan-review and --plan-only need --unattended`, and `--waive-plan-review` is refused with `--waive-plan-review needs --unattended`.
+- **Report directory.** Exactly one `--report-dir <dir>`. None, the flag twice, or an unusable directory: no work, nothing written, and in chat only the text `unattended mode needs exactly one report directory: --report-dir <dir>, or this command's own directory output flag`. Usable means: not inside `.git/` or `.codegraph/`; not under the skills, agents or commands folders of a `.claude/` folder; inside the checkout's `.dev/` by real path, with no `..` and no symlink component; not inside `.dev/implement/` or `.dev/tasks/`; holding neither the source nor the ledger; creatable and writable; no `return-contract.yaml` in it yet. The helper checks this first and again once Wave 0 knows the ledger directory or package.
+- **Contract.** `<report-dir>/return-contract.yaml` is written once, last and only by the helper, on every outcome that has a report directory, with the implement-specific facts in one `implement:` mapping (`staging: deferred` among them). `worker_status` is computed from the ledger, never from memory; `report_path` is the ledger and `artifacts` lists the product files, the task notes files, `codegraph.md` and the nested contracts, leaving out paths git ignores and paths outside the repository (WC-4), except that a `--plan-only` run and a refusal before any plan is read write `report_path: null` and `artifacts: []`. A killed run leaves no contract; the next Task resumes from the ledger.
+- **Person-mode flags.** None exists, so none is refused. `--force` stays `E-NO-RULING`, removed flags stay `E-LEGACY`, `--ledger` keeps its `E-LEDGER-PATH` rule, `--commit-tasks` is refused as today, and a managed plan with `--skip-final-review` is refused before any write as `E-ARCHIVE-BLOCKED`.
+- **Sources.** One existing file. An inline prompt is refused with `E-NO-SOURCE`, because there is no file for a review panel to read. An informal file is a one-task source and the contract records `mode: legacy-file`. Tasks run in source order; independent-set markers are ignored.
+- **Gates.** The plan-review gate runs before any ledger or product write: `--plan-review <report>` is required unless `--plan-only` or `--waive-plan-review` is given, and must be the final report of the review panel on this plan, with verdict PASS and no blocking finding, bound to the plan's current text. Without a passing report, and with neither exception given, the run stops with `E-PLAN-NOT-REVIEWED` (`failed`, or `blocked` when the panel's last verdict was FAIL), builds nothing and never runs or grades a review itself. `--plan-only` runs the same checks and builds nothing; a `--plan-only` run without a report ends `ready-gate-not-checked`, which is not permission to build, and with a report the gate runs and must pass. `--waive-plan-review` replaces the report only when the coordinator passes it in the brief after the owner approved the waiver for that issue; it is never given together with `--plan-review`, and a run that finishes under it ends `partial`. Every other point where the protocol would ask a person resolves as a documented default or as `blocked`, with the question in `blocked_question`, never as a question to a person; every blocked outcome is reported, whatever the brief's blocked-gate policy says. The run never writes a `Ruling:` line. The N>=20 notice, the optional auggie call and the one codegraph check never stop it.
+- **Nested invocations.** The `sc:impact-protocol` calls at Q1 and Q6 receive `nested/impact-<n>/` together with `--unattended` and `--output-dir <report-dir>/nested/impact-<n>/`, `<n>` counting from 1 and never reused. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`; the optional delegates are not run. Each nested contract is listed in `artifacts`, also when the call failed, and is read by the nested-result rule of `~/.claude/WORKER-CONTRACT.md`.
+- **Outward actions.** Commit, push, merge, pull request, any GitHub write, staging anything (including `.dev/tasks`), a `Ruling:` line, clearing an archive marker and any Orca call are off; stage nothing, the coordinator stages `.dev/tasks`. The private-index snapshot and its refs, the revert, the archive helper's move, the ledger, the retry and notes files, `codegraph.md` and the tasks' own product edits stay allowed. An outward action that a task's acceptance criteria need is not performed; review finds the criterion unmet and the normal path applies.
+
 ## Boundaries
 
 **Will Not:**

diff --git aa/plugins/superclaude/commands/implement.md b/plugins/superclaude/commands/implement.md
index 0305e516d..e15f0eb17 100644
--- aa/plugins/superclaude/commands/implement.md
+++ b/plugins/superclaude/commands/implement.md
@@ -4,7 +4,7 @@ description: "Middleweight spec executor — walk a spec/PRD/tasklist, per-task
 category: workflow
 complexity: standard
 mcp-servers: [codegraph]
-argument-hint: "<path-or-prompt> [--resume] [--ledger <path>] [--skip-final-review] [--commit-tasks]"
+argument-hint: "<path-or-prompt> [--resume] [--ledger <path>] [--skip-final-review] [--unattended --report-dir <dir> --plan-review <report> [--plan-only] [--waive-plan-review]] [--commit-tasks]"
 ---
 
 # /sc:implement — Middleweight Spec Executor
@@ -45,6 +45,9 @@ STOP: need a source (file or prompt). Will not invent scope beyond that source.
 /sc:implement <path> --resume
 /sc:implement <path> --ledger <ledger-path>
 /sc:implement <path> --skip-final-review
+/sc:implement --unattended --report-dir <dir> --plan-review <report> <path>
+/sc:implement --unattended --report-dir <dir> --plan-only <path>
+/sc:implement --unattended --report-dir <dir> --waive-plan-review <path>
 ```
 
 `--spec`, `--prd`, `--tasklist` are aliases for one file. A non-path remainder is an inline prompt.
@@ -59,6 +62,11 @@ STOP: need a source (file or prompt). Will not invent scope beyond that source.
 | `--ledger <path>` | `.dev/implement/<slug>/progress.md` | Override; MUST live under `.dev/implement/`. Managed packages always use the sibling `progress.md`; any other value STOPs |
 | `--skip-final-review` | off | Skip the N>1 whole-list pass. On a managed package it also blocks archiving (FINAL is mandatory there) |
 | `--commit-tasks` | off | Commit each finished task or batch on the current branch, one commit per boundary, only when typed by the person in the option prefix of a `/sc:implement` message; rules in the protocol skill's `refs/commit-step.md` |
+| `--unattended` | off | Run with no person present and write one worker contract; see `## Unattended mode`. The other four flags below are valid only with it |
+| `--report-dir <dir>` | none | The one directory that receives `return-contract.yaml`; required with `--unattended` |
+| `--plan-review <report>` | none | The final report of the review panel on this plan; required with `--unattended` unless `--plan-only` or `--waive-plan-review` is given |
+| `--plan-only` | off | Run every start check and build nothing; the contract says whether a real run would start |
+| `--waive-plan-review` | off | Start without a review report; passed in the brief only by the coordinator after the owner approved the waiver for that issue; never together with `--plan-review` |
 
 Banned tokens (STOP `E-LEGACY`, even if a path is also present): the four removed flags named in the protocol skill STOP table. Pass a spec path instead.
 
@@ -73,7 +81,7 @@ The command file performs only:
 1. Parse `$ARGUMENTS` → one source path, or leftover text as prompt, + optional flags
 2. STOP on empty invocation / banned grammar (usage above)
 3. Hand off via Activation
-4. On skill return, print the ledger path
+4. On skill return, print the ledger path (under `--unattended`, also the path of `return-contract.yaml`)
 
 ## Activation
 
@@ -88,6 +96,20 @@ The full behavioral specification is in the protocol skill at
 
 The protocol skill runs exactly one codegraph readiness check per run (Wave 0; rules in `~/.claude/CODEGRAPH.md`). Only when `index_state` is `fresh` does the run use codegraph, for pre-edit context (definitions, callers and impact of the symbols a task touches) and for the per-task check that the change reached every dependent. Otherwise the run continues on Grep/Read and records a `graph:*` note in `codegraph.md` next to the ledger. Codegraph never causes a STOP.
 
+## Unattended mode
+
+The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This section lists only what `/sc:implement` resolves itself. The whole unattended run, step by step, is in `~/.claude/skills/sc-implement-protocol/refs/unattended.md`; the protocol skill's helper script `scripts/unattended_report.py` (subcommands `parse`, `check-dir`, `gate`, `write`) scans the arguments, checks the report directory, checks the plan-review report and writes the contract.
+
+- **Switch.** It applies only when `--unattended` is a standalone argument token outside any quoted argument, and only in the option prefix (before the source starts) or after a single existing file path; otherwise nothing here applies and no worker contract is written. The brief form is flags first: `/sc:implement --unattended --report-dir <dir> --plan-review <report> <plan path>`. The mode is selected by this flag alone; it detects neither Orca nor a launch level nor a guard.
+- **New flags.** `--report-dir`, `--plan-review`, `--plan-only` and `--waive-plan-review` are valid only together with `--unattended`. Without it, the first three are refused before any work, in chat only, with `--report-dir, --plan-review and --plan-only need --unattended`, and `--waive-plan-review` is refused with `--waive-plan-review needs --unattended`.
+- **Report directory.** Exactly one `--report-dir <dir>`. None, the flag twice, or an unusable directory: no work, nothing written, and in chat only the text `unattended mode needs exactly one report directory: --report-dir <dir>, or this command's own directory output flag`. Usable means: not inside `.git/` or `.codegraph/`; not under the skills, agents or commands folders of a `.claude/` folder; inside the checkout's `.dev/` by real path, with no `..` and no symlink component; not inside `.dev/implement/` or `.dev/tasks/`; holding neither the source nor the ledger; creatable and writable; no `return-contract.yaml` in it yet. The helper checks this first and again once Wave 0 knows the ledger directory or package.
+- **Contract.** `<report-dir>/return-contract.yaml` is written once, last and only by the helper, on every outcome that has a report directory, with the implement-specific facts in one `implement:` mapping (`staging: deferred` among them). `worker_status` is computed from the ledger, never from memory; `report_path` is the ledger and `artifacts` lists the product files, the task notes files, `codegraph.md` and the nested contracts, leaving out paths git ignores and paths outside the repository (WC-4), except that a `--plan-only` run and a refusal before any plan is read write `report_path: null` and `artifacts: []`. A killed run leaves no contract; the next Task resumes from the ledger.
+- **Person-mode flags.** None exists, so none is refused. `--force` stays `E-NO-RULING`, removed flags stay `E-LEGACY`, `--ledger` keeps its `E-LEDGER-PATH` rule, `--commit-tasks` is refused as today, and a managed plan with `--skip-final-review` is refused before any write as `E-ARCHIVE-BLOCKED`.
+- **Sources.** One existing file. An inline prompt is refused with `E-NO-SOURCE`, because there is no file for a review panel to read. An informal file is a one-task source and the contract records `mode: legacy-file`. Tasks run in source order; independent-set markers are ignored.
+- **Gates.** The plan-review gate runs before any ledger or product write: `--plan-review <report>` is required unless `--plan-only` or `--waive-plan-review` is given, and must be the final report of the review panel on this plan, with verdict PASS and no blocking finding, bound to the plan's current text. Without a passing report, and with neither exception given, the run stops with `E-PLAN-NOT-REVIEWED` (`failed`, or `blocked` when the panel's last verdict was FAIL), builds nothing and never runs or grades a review itself. `--plan-only` runs the same checks and builds nothing; a `--plan-only` run without a report ends `ready-gate-not-checked`, which is not permission to build, and with a report the gate runs and must pass. `--waive-plan-review` replaces the report only when the coordinator passes it in the brief after the owner approved the waiver for that issue; it is never given together with `--plan-review`, and a run that finishes under it ends `partial`. Every other point where the protocol would ask a person resolves as a documented default or as `blocked`, with the question in `blocked_question`, never as a question to a person; every blocked outcome is reported, whatever the brief's blocked-gate policy says. The run never writes a `Ruling:` line. The N>=20 notice, the optional auggie call and the one codegraph check never stop it.
+- **Nested invocations.** The `sc:impact-protocol` calls at Q1 and Q6 receive `nested/impact-<n>/` together with `--unattended` and `--output-dir <report-dir>/nested/impact-<n>/`, `<n>` counting from 1 and never reused. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`; the optional delegates are not run. Each nested contract is listed in `artifacts`, also when the call failed, and is read by the nested-result rule of `~/.claude/WORKER-CONTRACT.md`.
+- **Outward actions.** Commit, push, merge, pull request, any GitHub write, staging anything (including `.dev/tasks`), a `Ruling:` line, clearing an archive marker and any Orca call are off; stage nothing, the coordinator stages `.dev/tasks`. The private-index snapshot and its refs, the revert, the archive helper's move, the ledger, the retry and notes files, `codegraph.md` and the tasks' own product edits stay allowed. An outward action that a task's acceptance criteria need is not performed; review finds the criterion unmet and the normal path applies.
+
 ## Boundaries
 
 **Will Not:**

diff --git aa/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 2c3a75ebd..c37a5576c 100644
--- aa/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -1025,6 +1025,9 @@ P2_COMMANDS = (
     "troubleshoot",
 )
 
+# The commands that get an `## Unattended mode` section in P4, after P1 and P2.
+P4_COMMANDS = ("implement",)
+
 # command -> {"flags": tokens its section must contain (whole tokens),
 #             "phrases": further text it must contain,
 #             "nested": optional list of nested commands that receive --unattended}.
@@ -1247,6 +1250,11 @@ UNATTENDED_EXPECT: dict = {
         ],
         "nested": ["adversarial", "workflow", "impact"],
     },
+    "implement": {
+        "flags": ["--report-dir", "--plan-review", "--plan-only", "--waive-plan-review"],
+        "phrases": ["nested/impact-", "staging", "E-PLAN-NOT-REVIEWED"],
+        "nested": ["impact"],
+    },
 }
 
 # Commands with an `## Unattended mode` section after P2 (./source.md section 6
@@ -2303,8 +2311,9 @@ def _check_p1_set(commands, expect) -> None:
     assert len(commands) == 13, f"P1 lists {len(commands)} commands, not 13"
     assert len(set(commands)) == 13, "P1_COMMANDS has a duplicate"
     # The P2 entries arrive one task at a time, so `expect` may also hold any of
-    # P2_COMMANDS; a name outside both sets, or a missing P1 name, fails.
-    assert set(commands) <= set(expect) <= set(commands) | set(P2_COMMANDS), (
+    # P2_COMMANDS or P4_COMMANDS; a name outside those sets, or a missing P1 name, fails.
+    allowed = set(commands) | set(P2_COMMANDS) | set(P4_COMMANDS)
+    assert set(commands) <= set(expect) <= allowed, (
         f"UNATTENDED_EXPECT and P1_COMMANDS differ: {sorted(set(expect) ^ set(commands))}"
     )
 
@@ -2486,6 +2495,7 @@ EXPECTED_NESTING = {
     "task": ["impact", "troubleshoot"],
     "cli-eval": ["spec-panel", "adversarial", "document"],
     "reflect": ["adversarial", "workflow", "impact"],
+    "implement": ["impact"],
 }
 
 
@@ -2501,12 +2511,15 @@ def _check_p2_set(p1, p2, expect) -> None:
     assert len(p2) == 10, f"P2 lists {len(p2)} commands, not 10"
     assert len(set(p2)) == 10, "P2_COMMANDS has a duplicate"
     assert set(p1).isdisjoint(p2), f"P1 and P2 share {sorted(set(p1) & set(p2))}"
-    both = set(p1) | set(p2)
+    assert set(P4_COMMANDS).isdisjoint(p1) and set(P4_COMMANDS).isdisjoint(p2), (
+        "P4_COMMANDS shares a name with P1 or P2"
+    )
+    both = set(p1) | set(p2) | set(P4_COMMANDS)
     assert set(expect) == both, (
-        f"UNATTENDED_EXPECT differs from P1 + P2: {sorted(set(expect) ^ both)}"
+        f"UNATTENDED_EXPECT differs from P1 + P2 + P4: {sorted(set(expect) ^ both)}"
     )
-    assert len(expect) == 23, f"UNATTENDED_EXPECT has {len(expect)} entries, not 23"
-    for name in (*p1, *p2):
+    assert len(expect) == 24, f"UNATTENDED_EXPECT has {len(expect)} entries, not 24"
+    for name in (*p1, *p2, *P4_COMMANDS):
         assert (Path(_THIS.COMMANDS_DIR) / f"{name}.md").exists(), f"{name}: no file"
 
 
@@ -2533,6 +2546,16 @@ _P2_SET_DEFECTS = {
         {k: v for k, v in UNATTENDED_EXPECT.items() if k != P2_COMMANDS[0]},
     ),
     "stray-entry": (P1_COMMANDS, P2_COMMANDS, dict(UNATTENDED_EXPECT, extra={})),
+    "no-p4-entry": (
+        P1_COMMANDS,
+        P2_COMMANDS,
+        {k: v for k, v in UNATTENDED_EXPECT.items() if k != P4_COMMANDS[0]},
+    ),
+    "p4-in-p2": (
+        P1_COMMANDS,
+        P2_COMMANDS[:-1] + (P4_COMMANDS[0],),
+        UNATTENDED_EXPECT,
+    ),
 }
 
 
@@ -2558,6 +2581,7 @@ def test_expected_nesting_is_the_spec_nesting():
         "troubleshoot": ["adversarial", "workflow"],
         "auggie-review": ["impact"],
         "cli-eval": ["spec-panel", "adversarial", "document"],
+        "implement": ["impact"],
     }
 
 


Codegraph context
index_state: fresh
checked_at: 2026-12-14T17:35:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-733
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-733
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: tests/skills/test_worker_contract.py reads the command files of all P1, P2 and P4 commands; tests/skills/test_implement_commit_rules.py and test_implement_commit_option.py read implement.md; the plugin copy must equal the source.

Delta diff from the previous reviewed tree (empty on the first review): diff --git aa/src/superclaude/commands/implement.md b/src/superclaude/commands/implement.md
index 99387177e..e15f0eb17 100644
--- aa/src/superclaude/commands/implement.md
+++ b/src/superclaude/commands/implement.md
@@ -103,10 +103,10 @@ The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This sect
 - **Switch.** It applies only when `--unattended` is a standalone argument token outside any quoted argument, and only in the option prefix (before the source starts) or after a single existing file path; otherwise nothing here applies and no worker contract is written. The brief form is flags first: `/sc:implement --unattended --report-dir <dir> --plan-review <report> <plan path>`. The mode is selected by this flag alone; it detects neither Orca nor a launch level nor a guard.
 - **New flags.** `--report-dir`, `--plan-review`, `--plan-only` and `--waive-plan-review` are valid only together with `--unattended`. Without it, the first three are refused before any work, in chat only, with `--report-dir, --plan-review and --plan-only need --unattended`, and `--waive-plan-review` is refused with `--waive-plan-review needs --unattended`.
 - **Report directory.** Exactly one `--report-dir <dir>`. None, the flag twice, or an unusable directory: no work, nothing written, and in chat only the text `unattended mode needs exactly one report directory: --report-dir <dir>, or this command's own directory output flag`. Usable means: not inside `.git/` or `.codegraph/`; not under the skills, agents or commands folders of a `.claude/` folder; inside the checkout's `.dev/` by real path, with no `..` and no symlink component; not inside `.dev/implement/` or `.dev/tasks/`; holding neither the source nor the ledger; creatable and writable; no `return-contract.yaml` in it yet. The helper checks this first and again once Wave 0 knows the ledger directory or package.
-- **Contract.** `<report-dir>/return-contract.yaml` is written once, last and only by the helper, on every outcome that has a report directory, with the implement-specific facts in one `implement:` mapping (`staging: deferred` among them). `worker_status` is computed from the ledger, never from memory; `report_path` is the ledger; `artifacts` lists the product files, the task notes files, `codegraph.md` and the nested contracts, and leaves out paths git ignores and paths outside the repository (WC-4). A killed run leaves no contract; the next Task resumes from the ledger.
+- **Contract.** `<report-dir>/return-contract.yaml` is written once, last and only by the helper, on every outcome that has a report directory, with the implement-specific facts in one `implement:` mapping (`staging: deferred` among them). `worker_status` is computed from the ledger, never from memory; `report_path` is the ledger and `artifacts` lists the product files, the task notes files, `codegraph.md` and the nested contracts, leaving out paths git ignores and paths outside the repository (WC-4), except that a `--plan-only` run and a refusal before any plan is read write `report_path: null` and `artifacts: []`. A killed run leaves no contract; the next Task resumes from the ledger.
 - **Person-mode flags.** None exists, so none is refused. `--force` stays `E-NO-RULING`, removed flags stay `E-LEGACY`, `--ledger` keeps its `E-LEDGER-PATH` rule, `--commit-tasks` is refused as today, and a managed plan with `--skip-final-review` is refused before any write as `E-ARCHIVE-BLOCKED`.
 - **Sources.** One existing file. An inline prompt is refused with `E-NO-SOURCE`, because there is no file for a review panel to read. An informal file is a one-task source and the contract records `mode: legacy-file`. Tasks run in source order; independent-set markers are ignored.
-- **Gates.** The plan-review gate runs before any ledger or product write, on every invocation: `--plan-review <report>` must be the final report of the review panel on this plan, with verdict PASS and no blocking finding, bound to the plan's current text. Without a passing report the run stops with `E-PLAN-NOT-REVIEWED` (`failed`, or `blocked` when the panel's last verdict was FAIL), builds nothing and never runs or grades a review itself. `--plan-only` runs the same checks and builds nothing. `--waive-plan-review` replaces the report only when the coordinator passes it in the brief after the owner approved the waiver for that issue; it is never given together with `--plan-review`, and a run that finishes under it ends `partial`. Every other point where the protocol would ask a person resolves as a documented default or as `blocked`, with the question in `blocked_question`, never as a question to a person; every blocked outcome is reported, whatever the brief's blocked-gate policy says. The run never writes a `Ruling:` line. The N>=20 notice, the optional auggie call and the one codegraph check never stop it.
+- **Gates.** The plan-review gate runs before any ledger or product write: `--plan-review <report>` is required unless `--plan-only` or `--waive-plan-review` is given, and must be the final report of the review panel on this plan, with verdict PASS and no blocking finding, bound to the plan's current text. Without a passing report, and with neither exception given, the run stops with `E-PLAN-NOT-REVIEWED` (`failed`, or `blocked` when the panel's last verdict was FAIL), builds nothing and never runs or grades a review itself. `--plan-only` runs the same checks and builds nothing; a `--plan-only` run without a report ends `ready-gate-not-checked`, which is not permission to build, and with a report the gate runs and must pass. `--waive-plan-review` replaces the report only when the coordinator passes it in the brief after the owner approved the waiver for that issue; it is never given together with `--plan-review`, and a run that finishes under it ends `partial`. Every other point where the protocol would ask a person resolves as a documented default or as `blocked`, with the question in `blocked_question`, never as a question to a person; every blocked outcome is reported, whatever the brief's blocked-gate policy says. The run never writes a `Ruling:` line. The N>=20 notice, the optional auggie call and the one codegraph check never stop it.
 - **Nested invocations.** The `sc:impact-protocol` calls at Q1 and Q6 receive `nested/impact-<n>/` together with `--unattended` and `--output-dir <report-dir>/nested/impact-<n>/`, `<n>` counting from 1 and never reused. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`; the optional delegates are not run. Each nested contract is listed in `artifacts`, also when the call failed, and is read by the nested-result rule of `~/.claude/WORKER-CONTRACT.md`.
 - **Outward actions.** Commit, push, merge, pull request, any GitHub write, staging anything (including `.dev/tasks`), a `Ruling:` line, clearing an archive marker and any Orca call are off; stage nothing, the coordinator stages `.dev/tasks`. The private-index snapshot and its refs, the revert, the archive helper's move, the ledger, the retry and notes files, `codegraph.md` and the tasks' own product edits stay allowed. An outward action that a task's acceptance criteria need is not performed; review finds the criterion unmet and the normal path applies.
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/commands/implement.md:109 anchor=src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:1012-1017 chk=n,y,n,y family=gate-plan-only-exemption fix=In the Gates bullet say that --plan-review is required unless --plan-only or --waive-plan-review is given, and that a --plan-only run without a report ends ready-gate-not-checked, not E-PLAN-NOT-REVIEWED covers="the plan-review gate with `--plan-review` required unless `--plan-only` or the waiver flag" first=start origin=new: the Gates bullet says the gate runs on every invocation and that without a passing report the run stops with E-PLAN-NOT-REVIEWED, covering only the waiver exception; the helper lets a --plan-only run with no report finish as ready-gate-not-checked, and the Options row states the exception, so the file contradicts itself.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/commands/implement.md:106 anchor=src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:986-989 chk=n,y,n,n family=contract-report-path fix=Add except a --plan-only run or a refusal before the plan is read, where report_path is null and artifacts is empty first=start origin=new: the Contract bullet says without exception that report_path is the ledger and that artifacts lists the product files; the helper writes report_path null and artifacts [] for --plan-only runs and for refusals before the plan is read.

Saved-probe re-check hit locations (may be empty): 106:- **Contract.** `<report-dir>/return-contract.yaml` is written once, last and only by the helper, on every outcome that has a report directory, with the implement-specific facts in one `implement:` mapping (`staging: deferred` among them). `worker_status` is computed from the ledger, never from memory; `report_path` is the ledger and `artifacts` lists the product files, the task notes files, `codegraph.md` and the nested contracts, leaving out paths git ignores and paths outside the repository (WC-4), except that a `--plan-only` run and a refusal before any plan is read write `report_path: null` and `artifacts: []`. A killed run leaves no contract; the next Task resumes from the ledger.
109:- **Gates.** The plan-review gate runs before any ledger or product write: `--plan-review <report>` is required unless `--plan-only` or `--waive-plan-review` is given, and must be the final report of the review panel on this plan, with verdict PASS and no blocking finding, bound to the plan's current text. Without a passing report, and with neither exception given, the run stops with `E-PLAN-NOT-REVIEWED` (`failed`, or `blocked` when the panel's last verdict was FAIL), builds nothing and never runs or grades a review itself. `--plan-only` runs the same checks and builds nothing; a `--plan-only` run without a report ends `ready-gate-not-checked`, which is not permission to build, and with a report the gate runs and must pass. `--waive-plan-review` replaces the report only when the coordinator passes it in the brief after the owner approved the waiver for that issue; it is never given together with `--plan-review`, and a run that finishes under it ends `partial`. Every other point where the protocol would ask a person resolves as a documented default or as `blocked`, with the question in `blocked_question`, never as a question to a person; every blocked outcome is reported, whatever the brief's blocked-gate policy says. The run never writes a `Ruling:` line. The N>=20 notice, the optional auggie call and the one codegraph check never stop it.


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
