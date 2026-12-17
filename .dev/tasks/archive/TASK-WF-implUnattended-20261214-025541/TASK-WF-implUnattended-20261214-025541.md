---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-implUnattended-20261214-025541
version: "1"
priority: High
created_date: "2026-12-14"
---

# Unattended mode for /sc:implement (issue 733)

Source: ./source.md (body of issue 733 plus a plan-stage addendum of repo facts)
Goal: `/sc:implement --unattended --report-dir <dir> --plan-review <stoprule report> <plan>` runs with no person present, refuses to start without a verifiable review-panel PASS bound to the plan, and ends by writing one worker contract `<report-dir>/return-contract.yaml` whose status is computed from the ledger; `--plan-only` runs the same checks and builds nothing; attended runs behave exactly as before.

## Constraints

- Python and tests run through uv only: `uv run pytest ...`, `uv run --no-project python "<skill base>/scripts/unattended_report.py" <subcommand>`. No `python -m`, no bare `pip`.
- Edit `src/superclaude/` (source of truth). The `.claude/` copies come only from `make sync-dev`; never stage anything under `.claude/` and never use `git add -f`. Tracked copies under `plugins/superclaude/` are refreshed only in Task 13.
- The mode never commits, pushes, merges, opens a pull request, writes to GitHub, stages anything, writes a `Ruling:` line, clears an archive marker or calls Orca. The session that builds this plan also commits nothing and pushes nothing; the coordinator does every commit, push and pull request, and stages `.dev/tasks`.
- Text added to installed primitives (the `## Unattended mode` section, `SKILL.md`, the refs, `WORKER-CONTRACT.md`) names other primitives only by installed paths (`~/.claude/...`), never a `src/superclaude/` path, and the command section names no Orca command (`orca worktree`, `orca terminal`, `orca agent`, `orca orchestration`). It contains no `AskUserQuestion`, `STOP AND WAIT` or `[yes / no]`.
- Attended behaviour stays byte-identical: add paragraphs and clauses, do not reword existing lines. Three audited lines stay byte-identical: the `SKILL.md` Q2 paragraph line that starts "Untracked files in the touched set are part of the review package", line 3 of `refs/ledger.md`, and line 36 of `refs/managed-workspace.md` (the "always staged" bullet). `tests/skills/test_worker_contract.py` keys its write-verb audit (`deferred:P4` entries) on their exact text. New lines under `skills/`, `commands/` and `agents/` contain no git or gh write verb phrase; write "stage nothing" and "the coordinator stages".
- Out of scope, do not touch: `src/superclaude/commands/spec-panel-stoprule.md` and `stoprule.py` (issue 734 owns the stoprule unattended mode), the launch-level guard, `src/superclaude/cli/issue_watch/` (including `implement_level_none`), the pipeline worker brief, the retry ladder, severity model, ledger grammar, `archive_workspace.py` and `RETRY_BUDGET`, `/sc:workflow --handoff implement` behaviour, and the documents that still say implement has no unattended mode (`docs/designs/*`, `docs/architecture/*`).
- Verified facts that differ from the issue text: the verifier `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` now exists in source and in `plugins/superclaude/`; `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is `True` now (the issue says `False`), so no text added by this plan may claim governed launches are blocked; `UNATTENDED_EXPECT` has 23 entries today.
- The issue's live check (a real worker run in a throwaway repository, recorded in the pull request) needs a model run and a coordinator brief. It is not a task of this plan and is run by the coordinator or owner after the build.

## Phase 1: Helper script and its tests

## Task 1: Create unattended_report.py with the parse and check-dir subcommands

Create `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` (stdlib only, `argparse` subcommands, a module docstring that lists the subcommands, the exit codes and the run form `uv run --no-project python "<skill base>/scripts/unattended_report.py" <subcommand>`, as `scripts/archive_workspace.py` does) and the new test file `tests/skills/test_implement_unattended_report.py`. Requirements UI-01, UI-02, UI-03, UI-05, UI-29 (first two subcommands) and UI-30.

`parse -- "<raw $ARGUMENTS>"` prints one JSON object with the keys `unattended`, `report_dir`, `plan_review`, `plan_only`, `source`, `rest` and, on refusal, `refusal` (exact text) and `stop_code`, and exits 0 or 2. Tokenize with a scanner that remembers whether a token was quoted: `--unattended` counts only as a standalone unquoted token, and only in the option prefix (before the source starts) or after a single existing file path, as `--resume` is accepted today. Options that keep their current meaning (`--spec`, `--prd`, `--tasklist`, `--resume`, `--ledger`, `--skip-final-review`, `--commit-tasks`) are passed through in `rest`; `--commit-tasks` is not refused here because `SKILL.md` step 5b already refuses it under `--unattended`. Refusals: `--report-dir`, `--plan-review` or `--plan-only` without `--unattended` gives exactly `--report-dir, --plan-review and --plan-only need --unattended`; no `--report-dir`, or the flag twice, gives exactly `unattended mode needs exactly one report directory: --report-dir <dir>, or this command's own directory output flag`; an inline prompt (no existing file) under `--unattended` gives `E-NO-SOURCE`; `--force` gives `E-NO-RULING`; the banned tokens `--type`, `--framework`, `--safe`, `--with-tests` in the option prefix give `E-LEGACY`. Without `--unattended` the output has `unattended: false` and nothing else changes.

`check-dir --report-dir <d> [--ledger-dir <d>] [--package <d>] [--source <f>]` prints `OK` or one refusal line and exits 0 or 2. It refuses a directory that is: inside `.git/` or `.codegraph/`; under a `skills/`, `agents/` or `commands/` folder of a `.claude/` folder; outside `<checkout>/.dev/` by realpath; containing `..` or any symlink component; inside `.dev/implement/` or `.dev/tasks/`; the parent of, or equal to, the given ledger directory, package or source file; already holding a `return-contract.yaml`; or neither existing-and-writable nor creatable. It accepts `.dev/stories/1/impl-1/`. The directory is used exactly as passed.

Acceptance criteria:
- `uv run pytest tests/skills/test_implement_unattended_report.py -q` passes with a table-driven `parse` test covering: flags first with a path; the flag after one existing file; `--unattended` inside quotes ignored; each of the three flags without `--unattended`; a duplicate and a missing `--report-dir` (exact WC-4 text); an inline prompt under `--unattended`; `--force`; each banned legacy token.
- The same file has one `check-dir` case per refusal listed above and one accepting case, each in a `tmp_path` git repository, including a symlinked path component and a directory that already holds `return-contract.yaml`.
- The script contains no `git` or `gh` call and no write verb phrase, and imports only the standard library (a test greps the script text for `import` lines against an allowlist).

## Task 2: Add the gate subcommand that verifies the stoprule panel report

Depends on: Task 1

Extend `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` and `tests/skills/test_implement_unattended_report.py`. Requirements UI-24, UI-25, UI-26, UI-30(a). Read `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` first: `sha256_text` (line 49), `read_text` (line 132), the sentinel format string (lines 1538 to 1541, `<!-- stoprule v1 review=N/3 spec=<12 hex> rubric=... ledger=... -->`) and `cmd_check` (line 1600, arguments `--report` and `--spec`).

`gate --report <f> --plan <f> [--stoprule-script <f>]` prints JSON `{ok, status, reason, review, spec12, confirmed, check_exit}` and exits 0 when `ok` is true, else 2; `status` is `failed` or `blocked` on refusal. Accept only when all hold: the report is a readable regular file; its last non-empty line is `verdict: PASS`; its last stoprule sentinel has `review=N/3` with N from 1 to 3 and `confirmed=0`; the sentinel `spec=` equals the first 12 hex of the SHA-256 of the plan read as UTF-8 text and re-encoded, computed the way `stoprule.py` hashes (a plan with CRLF line endings hashes like `stoprule.py`); and the verifier run as a fixed argument list with no shell (`[sys.executable, <script>, "check", "--report", <report>, "--spec", <plan>]`, with a timeout) exits 0. The verifier is `~/.claude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` first, else the project `.claude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`; `--stoprule-script` overrides both and exists for tests.

Refusals and their `status` and `reason`: `failed` with `no-report` (flag missing), `unreadable`, `not-stoprule` (no sentinel, or no last-line verdict), `over-cap` (review outside 1 to 3), `plan-changed` (`spec=` mismatch), `tampered` (verifier exit non-zero, or a PASS with `confirmed` above 0, which contradicts the sealed ledger), `verifier-missing` (fail closed, never a pass); `blocked` with `fail-review-1`, `fail-review-2` or `fail-review-3` when the last line is `verdict: FAIL` at that review (no verifier run is needed, because a FAIL cannot open the gate). The check order is: no-report, unreadable, not-stoprule, over-cap, FAIL verdict, plan-changed, verifier-missing, tampered. There is no waiver flag and no option that makes the gate pass without a report.

Acceptance criteria:
- Tests with hand-built report fixtures and a stub verifier script (exit 0 or 6) show: one accepting case (`verdict: PASS`, `review=2/3`, `confirmed=0`, matching `spec=`, stub exit 0); one refusing case per reason above, each with the exact `status` and `reason`; `fail-review-3` output names the report's `## Escalation to the user` section in a `hint` field.
- A test proves a plan edited after review gives `plan-changed`, and a CRLF plan produces the same `spec12` as `stoprule.py` computes (import `sha256_text` and `read_text` from the verifier by path in the test, skip that comparison when the file is absent).
- A test proves the helper's sentinel pattern matches the format string in `stoprule.py` (skipped when that file is absent).
- A test proves `gate` has no option that skips it (the parser lists exactly `--report`, `--plan`, `--stoprule-script`) and that a missing verifier gives `verifier-missing`, not a pass.
- `blocked_question`-style text produced for a gate refusal holds counts and the report path only, never finding text (a test feeds a report whose findings contain a marker string and asserts it is absent from the output).

## Task 3: Add the write subcommand core: read the ledger, write the contract atomically

Depends on: Task 2

Extend `unattended_report.py` and its test file. Requirements UI-06, UI-07, UI-09, UI-10, UI-30(b), (c), (d), (e) and UI-27 (re-run of finished work). Read `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py` first (ledger regexes `_HEADER`, `_PLAN`, `_START`, `_VERDICT`, `_RULING`, `_RETRY`, `_HALT`, `_FINAL`, `_ARCH`, `_TASK_HEADING` at lines 42 to 68, and `_parse_ledger` at line 181) and the `ledger-grammar-block` examples in `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`. Reuse the helper's compiled patterns by loading `archive_workspace.py` by file path with `importlib.util.spec_from_file_location` from the script's own folder (the precedent is `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, `HELPER_PATH` defined at lines 40 to 44 and the load at line 178); do not copy the patterns. Where `_parse_ledger` accepts only managed ledgers, parse legacy ledgers line by line with the same patterns.

`write --report-dir <d> --ledger <f> --stop <code|none> [--reason ..] [--halt-reason ..] --command <line> --mode <managed|legacy-file> --final-review <v> --archive <v> --followups-json <f> --unresolved-json <f> [--plan-review-json <f>] [--exclude-json <f>]` writes `<report-dir>/return-contract.yaml` once, atomically (a temporary file in the same directory, then rename), and refuses to overwrite an existing contract. It runs no git command and reads only the ledger and the named files. The top-level keys are `worker_contract_version: "1"`, `worker_status`, `command`, `report_path`, `artifacts`, `blocked_question` (when blocked) and `reason` (when failed, and when blocked, carrying the STOP code); every implement-specific fact sits in one `implement:` mapping with exactly the keys of the issue's UI-07 block (`mode`, `ledger_path`, `plan_path`, `plan_sha256`, `plan_review`, `tasks_total`, `tasks_complete`, `halted_task`, `halt_reason`, `stop_code`, `final_review`, `archive`, `followups`, `unresolved`, `staging: deferred`). `tasks_total`, `tasks_complete` and `halted_task` come from a fresh parse of the ledger at exit, never from arguments. `report_path` is the ledger path. `artifacts` lists the product files in the ledger `files=` fields, each task notes file, `codegraph.md` and every `<report-dir>/nested/*/return-contract.yaml`, minus paths outside the checkout and minus the paths in `--exclude-json` (the executor lists there the paths `git check-ignore` reports, because the helper runs no git command; this optional flag is the one addition to the issue's signature, needed to honour WC-4 and UI-29 together). The contract holds paths, counts, codes and the command line only, no environment value.

Acceptance criteria:
- Tests on managed and legacy ledger fixtures show correct `tasks_total`, `tasks_complete` and `halted_task`, and that the compiled patterns used are the same objects as those in `archive_workspace.py` (identity or equal `.pattern` strings).
- A test checks the written file parses as YAML and has the `implement:` keys exactly, `staging: deferred`, and that no environment variable value appears in it.
- Tests prove atomicity (a failed rename leaves no partial `return-contract.yaml` and no temporary file) and that a second `write` into the same directory is refused with a non-zero exit and leaves the first file byte-identical.
- A test proves `write` leaves the ledger bytes unchanged and creates no file other than the contract (and its temporary name during the write).
- A test proves a truncated last ledger line is reported as `E-LEDGER-CORRUPT` input and never repaired.

## Task 4: Derive worker_status from the ledger and the closed STOP mapping

Depends on: Task 3

Extend `unattended_report.py` and its test file. Requirement UI-08 (the whole table), UI-11 and UI-12 (the `blocked_question` content and the `operator-review-not-run` halt reason), UI-13, UI-16 (archive and follow-up outcomes), UI-18 (extras cap) and UI-27. The helper derives `worker_status` from the fresh ledger parse plus `--stop`, `--reason`, `--halt-reason`, `--final-review`, `--archive` and the unresolved list; never from session memory.

Mapping to implement, closed over the STOP table of `src/superclaude/skills/sc-implement-protocol/SKILL.md` (lines 31 to 54) plus `E-PLAN-NOT-REVIEWED`: succeeded for every task `complete` and compliant with managed `archived` or `already-archived`, or legacy FINAL `pass`, N equal to 1, or `final_review: skipped`, and for a repeat run of finished work; partial for legacy FINAL `issues`, a task completed under an earlier `Ruling:` line, a safety-scan `hit`, an extras run cut by the cap and a skipped optional delegate, with one `unresolved` line per cause; blocked for `E-HALT-QA` (every halt reason), `E-NO-RULING`, `E-ARCHIVE-BLOCKED` after a FINAL `issues`, an `E-PLAN-NOT-REVIEWED` whose reason is `fail-review-1`, `fail-review-2` or `fail-review-3`, and an `index.lock` found in the worktree; failed for `E-ARCHIVE-BLOCKED` from `--skip-final-review` or a helper refusal, `E-ARCHIVE-MARKER`, `E-RESUME-NEEDED` (with its `reason=<reviewer-down|erase-incomplete|ref-failed|adviser-missing>`), every other code of the table (`E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-NO-TASKS`, `E-NO-AC`, `E-LEGACY`, `E-LEDGER-CORRUPT`, `E-LEDGER-PATH`, `E-MANAGED-INVALID`, `E-MANAGED-CONFLICT`, `E-MANAGED-REVIEW-FAIL` with its `open_blockers` ids in `reason`, `E-PLAN-CHANGED`, `E-COMMIT-PRECONDITION`, `E-COMMIT-REFUSED`) and `E-PLAN-NOT-REVIEWED` for any gate failure other than a panel FAIL. `--stop none` with a ledger whose last record is `halt` or `blocked` gives blocked, and with every task complete gives succeeded or partial by the rules above. For the operator-review case the caller passes `--stop E-HALT-QA --halt-reason operator-review-not-run`; the contract names the first non-complete task in `halted_task`.

Acceptance criteria:
- A parametrized test has one ledger fixture plus stop code per row of the mapping above and asserts the exact `worker_status`, `reason`, `implement.stop_code`, `implement.halt_reason` and `unresolved` count; it also covers each halt line in the `halt-examples` block of `src/superclaude/skills/sc-implement-protocol/refs/retry.md` (line 465).
- A completeness test reads the STOP table from `src/superclaude/skills/sc-implement-protocol/SKILL.md` and fails when any `E-*` code in it has no mapping in the helper (the helper map may hold more codes than the table).
- A test with `--stop none` and a last record `halt` gives blocked; a test with a repeat run of a finished plan gives succeeded, the ledger bytes are unchanged, and a second run into the same report directory is refused by `check-dir`.
- A fixture run in a `tmp_path` git repository with a hand-written 2-task plan and ledger runs `parse`, `check-dir`, `gate` (stub verifier) and then `write` for succeeded (`tasks_total: 2`, `tasks_complete: 2`, `staging: deferred`), partial, blocked (a halt, with and without an eligible `Ruling:`) and failed (`E-RESUME-NEEDED`, `E-NO-AC`), and asserts after each run that `git rev-parse HEAD` is unchanged, `git diff --cached` is empty and the only new file is the contract.
- `blocked_question` for an `E-HALT-QA` or `E-NO-RULING` fixture contains the task id, the unmet criterion or blocking finding, the proposed acceptance, the reason, the cost if wrong, and a `Next: fix | ruling | resume` line, phrased as what is needed, and no `Ruling:` line is ever written to the ledger (asserted by ledger bytes).
- A test proves the contract holds no key outside the UI-07 set (the freeze rule is applied by the coordinator from `worker_status` and `reason`, as Task 11 states, and the helper adds no freeze field).

## Task 5: Add the plan-only preflight to parse and write

Depends on: Task 4

Extend `unattended_report.py` and its test file. Requirements UI-36 and UI-37 (helper side). `parse` already reports `plan_only`; here `parse` makes `--plan-review` optional when `--plan-only` is present (still refusing `--plan-only` without `--unattended`), and `write --plan-only` produces the preflight contract.

`write --plan-only` writes only the contract: no ledger (not even the header), no `start` line, no ref, no `codegraph.md`, no product file and no `.dev/implement/` folder; the helper creates nothing but `<report-dir>/return-contract.yaml`. Every refusal keeps the status and reason the real run would give (the Task 2 and Task 4 mappings). When every check passed it writes `worker_status: succeeded`, `implement.plan_only: true`, `implement.preflight: ready` (gate evaluated and passed) or `ready-gate-not-checked` (no `--plan-review` given), `plan_sha256`, `tasks_total` and `report_path: null`. `ready-gate-not-checked` is documented in the contract as not permission to build.

Acceptance criteria:
- A test on a fixture repository runs `write --plan-only` for a good plan with and without a report and asserts the exact fields above, `report_path: null`, and that the directory tree afterwards differs from before only by `return-contract.yaml` (no `.dev/implement/`, no ledger, no ref).
- Tests show a plan whose task lacks acceptance criteria, an unusable report directory and a failing panel report each return the same `worker_status` and `reason` as the real run, and `--plan-only` without `--unattended` is refused by `parse`.
- A test proves `ready-gate-not-checked` output is accompanied by a field or note stating a real run still needs a passing `--plan-review`.

## Phase 2: Command section and protocol text

## Task 6: Add the Unattended mode section to commands/implement.md and register it in the contract test

Depends on: Task 5

Edit `src/superclaude/commands/implement.md`: the `argument-hint` (line 7) gains `[--unattended --report-dir <dir> --plan-review <report> [--plan-only]]`; the Usage block and the Options table (lines 37 to 61) gain rows for `--unattended`, `--report-dir`, `--plan-review` and `--plan-only` (valid only together with `--unattended`); the Behavioral Flow step 4 also prints the contract path under `--unattended`; and a new `## Unattended mode` section is added after `## Codegraph` and before `## Boundaries`, shaped like the sections in `src/superclaude/commands/task.md` (line 165) and `src/superclaude/commands/workflow.md` (line 85). Requirements UI-01 to UI-05, UI-13, UI-14, UI-19, UI-21 to UI-23, UI-28 (no detection of Orca, launch level or guard), UI-31. The first line of the section points to `~/.claude/WORKER-CONTRACT.md`.

The section has these bullets: Switch (UI-01); Report directory (exactly one `--report-dir`; the exact WC-4 text; usable-directory rules and that the helper checks them first and again after the ledger directory or package is known); Contract (`<report-dir>/return-contract.yaml` written on every outcome, once and last, by the helper, with the `implement:` mapping; a killed run leaves none; `staging: deferred`); Person-mode flags (none exists, none refused; `--force` stays `E-NO-RULING`, removed flags `E-LEGACY`, `--ledger` its `E-LEDGER-PATH` rule, `--commit-tasks` refused as today, a managed plan with `--skip-final-review` refused before any write as `E-ARCHIVE-BLOCKED`); Sources (one existing file; an inline prompt refused with `E-NO-SOURCE`; an informal file records `mode: legacy-file`); Gates (every point where the protocol asks a person resolves as a documented default or `blocked`, never a question: Ruling halts, resume rows P and H, the archive marker, the follow-up offer, extras waits; the plan-review gate with the flag `--plan-review` required unless `--plan-only` and no waiver flag, failing with `E-PLAN-NOT-REVIEWED`); Nested invocations (the `sc:impact-protocol` calls at Q1 and Q6 receive `--unattended --output-dir <report-dir>/nested/impact-<n>/`, `<n>` from 1 and never reused; reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`; the optional delegates are not run); Outward actions (commit, push, merge, pull request, any GitHub write, staging anything and any Orca call are off; the coordinator stages `.dev/tasks`); and a sentence that the mode is selected by the flag alone and detects neither Orca nor a launch level.

In the same task register the command so the repository test suite stays green: in `tests/skills/test_worker_contract.py` add `P4_COMMANDS = ("implement",)` after `P2_COMMANDS` (line 1015), add an `UNATTENDED_EXPECT` entry for `implement` (flags `--report-dir`, `--plan-review`, `--plan-only`; phrases `nested/impact-`, `staging`, `E-PLAN-NOT-REVIEWED`; nested `["impact"]`), and update `_check_p1_set` (superset check includes the P4 names), `_check_p2_set` (the expected set is P1, P2 and P4 and the exact count becomes 24) and their negative-test tables so they still reject a missing, extra or repeated name.

Acceptance criteria:
- `src/superclaude/commands/implement.md` has a line `## Unattended mode` whose section contains `return-contract.yaml`, `~/.claude/WORKER-CONTRACT.md`, `--report-dir`, `--plan-review`, `--plan-only`, `nested/impact-`, `staging` and `E-PLAN-NOT-REVIEWED`, and none of `src/superclaude/`, an Orca command name, `AskUserQuestion`, `STOP AND WAIT` or `[yes / no]`.
- `uv run pytest tests/skills/test_worker_contract.py -q` passes with `implement` in `UNATTENDED_EXPECT` and the count 24, including `_check_no_unattended_sections` and the nested-text check.
- Every line of the command file outside the argument-hint, Usage, Options, Behavioral Flow step 4 and the new section is unchanged (`git diff` shows only those regions).
- The `argument-hint` line contains the text `[--unattended --report-dir <dir> --plan-review <report> [--plan-only]]`.

## Task 7: Add the unattended intake, gate, preflight and exit rules to the implement skill

Depends on: Task 6

Edit `src/superclaude/skills/sc-implement-protocol/SKILL.md`. Requirements UI-01 to UI-05, UI-06, UI-15, UI-20, UI-21, UI-24 to UI-27, UI-36, UI-37. Add one new section `## Unattended run` directly before the heading `## Loop (Q0–Q8)` (that is, after the `### Reviewer mode (no flag)` subsection), and keep every existing line (Wave 0 steps 1 to 9, the STOP table rows) as it is except the two edits named below.

The new section states, in order: (1) at the start of Wave 0, when the invocation line carries `--unattended` run `uv run --no-project python "<skill base>/scripts/unattended_report.py" parse -- "<raw arguments>"` and stop on a refusal, printing the refusal in chat only when no usable report directory is known; (2) run `check-dir` before any work and again after Wave 0 step 5 has resolved the ledger directory or package; (3) after source resolution and managed detection, run `gate --report <plan-review> --plan <plan path>` before any ledger or product write on every invocation, honouring the existing `E-MANAGED-REVIEW-FAIL` check as well, and map a refusal to `E-PLAN-NOT-REVIEWED` with its `reason=<r>`; no flag skips this gate except that `--plan-only` makes `--plan-review` optional, and implement never runs, retries or grades a review; (4) after the ledger header is opened (step 6) and before the first `start` line, run AC QUALIFY for every task not yet `complete`; a task with no acceptance criteria stops the run with `E-NO-AC` and `failed`, naming the task, before any product write; (5) `--plan-only` runs the checks of items 1 to 4 (report directory, source and managed detection, the `--skip-final-review` refusal, the gate, the up-front check) without opening a ledger, then writes the preflight contract and stops; (6) every exit path, including each STOP and the pre-run refusals once a usable report directory is known, ends with one `write` call, once and last, after the ledger is flushed, passing the STOP code, the halt reason, the command line and the follow-up and unresolved files; no provisional contract is written at the start; (7) a re-run of a finished plan writes only its own contract; (8) a paragraph that the three existing `.dev/tasks` staging sentences are not executed under `--unattended` and the coordinator stages, naming `~/.claude/WORKER-CONTRACT.md` rule WC-9 and using the words "stage nothing" without any git or gh write verb phrase; (9) the allowed list (Q0 private-index snapshot and `refs/superclaude/implement/` refs, `sc_retry_revert`, the archive helper's move, the ledger, retry and notes files, `codegraph.md`, the tasks' product edits) and the forbidden list (commit, push, merge, pull request, any GitHub write, staging, a `Ruling:` line, any Orca call, clearing an archive marker); (10) an outward action that a task's acceptance criteria need is not performed and the normal fix, ladder and `E-HALT-QA` path applies.

Two edits to existing text: add the row `E-PLAN-NOT-REVIEWED` to the STOP table (trigger: the plan-review gate refused; product writes none; ledger none) and update the sentence "No other `E-*` codes besides the rows above..." so it names the new row; and add `--plan-review`, `--report-dir`, `--unattended` and `--plan-only` to the known options in Wave 0 step 1 as valid only with `--unattended`.

Acceptance criteria:
- `SKILL.md` contains the new section with the ten statements above, the new STOP row `E-PLAN-NOT-REVIEWED`, the updated "No other `E-*` codes" sentence, and a Wave 0 step 1 that lists the new options; the exact `parse`, `check-dir`, `gate` and `write` command forms appear and match the subcommand names of the helper script.
- The Q2 "Untracked files in the touched set..." line is byte-identical to its text at the start of this plan (a `git diff` shows no change on it); the new staging paragraph contains none of the phrases `git add`, `git commit`, `git push`, `gh pr`.
- No text in the new section offers a way to skip `--plan-review` outside `--plan-only`, and none names a `src/superclaude/` path or an Orca command.
- Existing implement tests still pass: `uv run pytest tests/skills -q -k "implement"` passes.

## Task 8: Add the unattended clauses to the executor loop, extras, parallel rule and Done section

Depends on: Task 7

Edit `src/superclaude/skills/sc-implement-protocol/SKILL.md` at four existing places by adding clauses, not rewording. Requirements UI-14, UI-16, UI-17, UI-18, UI-19, UI-23 and the nested-invocation rule. Read the Parallel paragraph (line 113), Q1 rename and delete invocation of `sc:impact-protocol` (line 139 to 141), Q6 (lines 152 to 153), Extras (lines 175 to 189), Whole-list review (lines 191 to 195) and Done with the Follow-up print (lines 197 to 207) before editing.

Clauses to add: in Parallel, under `--unattended` independent-set markers are ignored and tasks run in source order, so a batch task never occurs and a sequential task keeps the retry ladder; in Q1 and Q6, under `--unattended` the `sc:impact-protocol` call receives `--unattended --output-dir <report-dir>/nested/impact-<n>/` in place of `<ledger dir>/impact/<task-id>` and `<ledger dir>/impact/<task-id>-tests`, with `<n>` starting at 1 and never reused, the nested contract is listed in `artifacts`, and a nested `blocked`, `failed` or missing contract counts as `graph:absent` as today; in Extras, under `--unattended` each extra runs in the background and the session waits in steps of at most 240 seconds, capped at 20 minutes per extra, after which the command is stopped, the extra is recorded `skip` and one `unresolved` line is added so the status is `partial`; in the Whole-list review and Done, the managed FINAL and archive run as today, FINAL `issues` ends `E-ARCHIVE-BLOCKED` and `blocked`, a helper refusal ends `failed` with its code verbatim, an existing `.archiving` marker is `E-ARCHIVE-MARKER` and `failed` (the mode never runs `--clear-marker`), the legacy whole-list review stays advisory and `issues` gives `partial`, the Follow-up print is recorded in `followups` (`safety_scan` is `clean`, `hit` which makes `partial`, or `unavailable` when `superclaude` is missing or exits non-zero) and no issue offer is made; the optional managed delegates (`sc:adversarial`, `sc:reflect --no-promote`) are not run, and a skip is recorded in `unresolved` only when a plan asked for one; the N of 20 or more notice, the optional auggie call and the one codegraph check never stop the run; `E-RESUME-NEEDED` writes no ledger line and asks no question, and its contract is `failed` with the reason token.

Acceptance criteria:
- Each of the clauses above is present in `SKILL.md` next to the line it modifies, introduced by the words "Under `--unattended`", and the original sentences of Parallel, Q1, Q6, Extras, Whole-list review and Done are still present unchanged (a test in Task 13 pins this; `git diff` shows only added lines at these places).
- The clauses name `nested/impact-<n>`, the 240-second step, the 20-minute cap, `E-ARCHIVE-MARKER`, `--clear-marker` as never run, and `unavailable` for the safety scan; none uses `AskUserQuestion`, `STOP AND WAIT` or a `src/superclaude/` path.
- `uv run pytest tests/skills -q -k "implement"` still passes.

## Task 9: Replace the person-asking points in qa.md and ledger.md with unattended resolutions

Depends on: Task 8

Edit `src/superclaude/skills/sc-implement-protocol/refs/qa.md` and `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` by adding paragraphs directly under the existing text. Requirements UI-11, UI-12, UI-20. Read the Halt table in `qa.md` (line 240; the row for a person's confirmation is near line 248, the Ruling line form at line 259 and the Closed list of interrupts at line 276) and the resume table in `ledger.md` (rows R, P and H at lines 158 to 160) first.

In `qa.md`, add a paragraph after the Halt table: under `--unattended` the step "ask one targeted question" becomes no question; the halt and `blocked` lines are written as today; the contract's `blocked_question` states the task id, the unmet acceptance criterion or blocking finding, the proposed scoped acceptance, the reason and the cost if wrong, and for the halt reasons `no-snapshot`, `head-moved` and `no-evidence` it says fix or resume because a Ruling is ineligible there; the mode never writes a `Ruling:` line for any input, a brief or a coordinator's reply being another agent's message; an eligible `Ruling:` already in the ledger is honoured through row R. In `ledger.md`, add a paragraph after the resume table: under `--unattended` rows P and H do not run, because each starts an operator review that is user-initiated by design; before any write the run reports `blocked`, `reason: E-HALT-QA`, `halt_reason: operator-review-not-run`, names the first non-complete task and appends nothing; rows 1, R, S, V, X, O and B run as today; a crash between a `blocked` line and its `halt` line is row P and needs the person's own attended run (a known risk).

Acceptance criteria:
- `qa.md` and `ledger.md` each contain the added paragraph with the phrases above; every pre-existing line of both files is still present and unchanged, including line 3 of `ledger.md` (the staging sentence, byte-identical).
- The added text contains no git or gh write verb phrase, no `src/superclaude/` path and no `AskUserQuestion`.
- `uv run pytest tests/skills -q -k "implement or ledger or retry"` passes.

## Task 10: Add the unattended archive outcomes to managed-workspace.md

Depends on: Task 9

Edit `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` by adding one paragraph near its archive and recovery rules (read lines 30 to 96 first; the "always staged" bullet is line 36 and must not change; the archive state command is at line 54 and the duplicate-approval sentence at line 76). Requirements UI-04, UI-16, UI-20.

The paragraph states, under `--unattended`: a managed plan with `--skip-final-review` is refused before any write as `E-ARCHIVE-BLOCKED` with status `failed`; a fresh FINAL of `issues` ends `E-ARCHIVE-BLOCKED` with status `blocked` and the package stays in `to-do/`; an archive helper refusal ends `failed` with its `E-ARCHIVE-*` code passed through verbatim; an existing `.archiving` marker ends `E-ARCHIVE-MARKER` with status `failed` and the mode never runs `--clear-marker`, which needs the operator; after a successful archive the contract's `plan_path` is the plan's new path in the `done/` folder and `archive` is `archived` or `already-archived`; the coordinator stages `.dev/tasks`, including the new `done/` path.

Acceptance criteria:
- The paragraph is present with each of the five outcomes and the words `E-ARCHIVE-MARKER` and `--clear-marker`; line 36 of the file and every other pre-existing line are unchanged.
- The added text has no git or gh write verb phrase and no `src/superclaude/` path.
- `uv run pytest tests/skills -q -k "implement or archive"` passes.

## Phase 3: Worker contract, routing guide and docs

## Task 11: Update WORKER-CONTRACT.md and its pins for the implement worker

Depends on: Task 10

Edit `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`. Requirement UI-32. Read first: the Brief layout and slot rules in section 5 (from line 484, slot rules around lines 507 to 516, the flags table from line 520), the freeze definition in "After an `/sc:implement` stop (decision D2)" (lines 341 to 365, line 343 for the freeze and line 351 for "Ruling relayed"), WC-9 (lines 42 to 47) and the existing test `test_p2_brief_table_rows_and_bullet` (line 1511 of the test file).

Contract edits: add a phase sentence next to the P2 sentence in the slot rules (from P4, `/sc:implement` accepts `--unattended` under the same two-copy test; the owner's approval of 2026-11-23 authorizes the flag on implement briefs, and no live check gates it); add the flags-table row `/sc:implement` with the text "`--unattended --report-dir <dir> --plan-review <stoprule report>`, plus `--plan-only` for a preflight Task, placed before the plan path (flags first); never `--ledger`, `--force`, or `--skip-final-review` on a managed plan"; state that implement briefs carry no `Plan approval:` line because the panel verdict replaces it, and that the coordinator owns the review loop (at most 3 reviews, then the owner); update the row and command counts in the paragraph above the table and the flag-effect bullet (for `/sc:implement`: no commit, push or staging, and a halt is never asked); in the freeze definition make `E-PLAN-NOT-REVIEWED` exempt from the freeze (like `E-RESUME-NEEDED`) and state that the contract is a claim and the ledger is the proof, so the coordinator checks that the ledger's last line parses and the counts match before it admits `succeeded`; and reconcile the two statements that implement has no unattended section: line 351 keeps the resume Task's `Command:` line as `/sc:implement` without `--unattended`, but the stated reason becomes that the resume Task records a `Ruling:` line, which an `--unattended` run never writes. `/sc:implement` is not added to the never-as-worker list.

Pin edits in `tests/skills/test_worker_contract.py`: extend the brief-table row test so the `/sc:implement` row is required (flags first; names `--plan-review`, `--plan-only`, `--ledger`, `--force`, `--skip-final-review`; no `Plan approval:` line in the row), pin `/sc:implement` as absent from `NEVER_AS_WORKER` and from the never-as-worker term line, pin the `E-PLAN-NOT-REVIEWED` freeze exemption and the "contract is a claim, ledger is proof" sentence, update any row or command count the tests assert, and add negative tests that removing each new phrase from a `tmp_path` copy fails (the `_removals` pattern).

Acceptance criteria:
- `WORKER-CONTRACT.md` contains the phase sentence, the `/sc:implement` row with flags first, the `Plan approval:` statement, the updated counts, the `E-PLAN-NOT-REVIEWED` exemption and the claim-versus-proof sentence; `/sc:implement` is not in the never-as-worker list.
- The sentence at line 351 no longer says that `commands/implement.md` has no unattended section, and states the new reason for the resume Task's flag-free `Command:` line.
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, including the new negative tests.
- The three audited lines named in the Constraints are untouched and the write-verb audit in the same file passes with no new classification entry.

## Task 12: Describe the implement worker in HOW-WE-WORK.md, its plugin copy and the orchestrator user guide

Depends on: Task 11

Edit `src/superclaude/core/HOW-WE-WORK.md` (section `## Orca coordination`, starting at line 368; the bullets about commands as workers are at lines 373 to 376), copy it byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, and edit `docs/user-guide/orchestrator-mode.md` (lines 12 and 26 mention `/sc:implement` as a worker that edits project files). Requirement UI-33. Search `docs/user-guide/` for other pages that call implement person-run first; if any exist, name them in the task's ledger notes and edit only `orchestrator-mode.md`.

Add to the Orca coordination section one bullet: `/sc:implement` may run as a worker with `--unattended`; it needs a passing review-panel report (`--plan-review`, a `/sc:spec-panel-stoprule` result with verdict PASS, at most 3 reviews, then the owner) bound to the plan, `--plan-only` runs only the preflight, and the four statuses mean: succeeded (all tasks complete), partial (done with one listed caveat), blocked (halted or the review failed, the coordinator reads the contract and does not guess an approval) and failed (a refused or crashed run, a new Task with a new report directory); the coordinator stages `.dev/tasks`. Add one sentence to `orchestrator-mode.md` saying the same in short. Do not edit the level table that is copied into `src/superclaude/core/CLAUDE.md`.

Acceptance criteria:
- `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` are byte-equal (`cmp` exits 0) and both mention implement as a worker and the panel gate.
- `docs/user-guide/orchestrator-mode.md` gains one sentence and no other line changes.
- `uv run pytest tests/core tests/commands/test_routing_plugin_parity.py tests/recommend tests/cli/test_how_we_work_install.py -q` passes.

## Phase 4: Static pins for the new text

## Task 13: Add the static pins in tests/skills/test_implement_unattended.py

Depends on: Task 12

Create `tests/skills/test_implement_unattended.py` using the same helpers and style as `tests/skills/test_worker_contract.py` (section extraction by heading, removal negative tests). Requirement UI-35 and the issue's static-pin list. The test reads `src/superclaude/commands/implement.md`, `src/superclaude/skills/sc-implement-protocol/SKILL.md`, `refs/qa.md`, `refs/ledger.md`, `refs/managed-workspace.md` and `scripts/unattended_report.py`.

Pins: the `## Unattended mode` section carries the phrases of the switch, report-directory, plan-review, `--plan-only`, up-front acceptance-criteria check, source-order, extras cap and nested-impact rules and contains no `AskUserQuestion`, `STOP AND WAIT`, `[yes / no]`, `src/superclaude/` or Orca command name; `qa.md`, `ledger.md` and `managed-workspace.md` carry their unattended paragraphs; the three audited staging lines equal a stored literal copy of their text at the start of this plan; the new staging paragraph in `SKILL.md` has no git or gh write verb phrase; `E-PLAN-NOT-REVIEWED` is in the STOP table and in the helper map and no other new `E-*` code was added to the table; no text outside `--plan-only` offers a way to skip `--plan-review`; every pre-change line outside the changed regions is still present (compare with `git show origin/master:<path>` and skip the pin when that ref is absent); and negative tests that removing each pinned phrase from a `tmp_path` copy fails the check.

Acceptance criteria:
- `uv run pytest tests/skills/test_implement_unattended.py -q` passes.
- Each negative test fails the check when its phrase is removed.
- The stored copy of the three audited lines is compared to the live files, so any later edit of those lines fails this test.

## Phase 5: Mirror and sync

## Task 14: Refresh the plugin mirror and the development copies, and pin the mirror

Depends on: Task 13

First add one mirror-parity pin to `tests/skills/test_implement_unattended.py`: each file under `plugins/superclaude/skills/sc-implement-protocol/` and `plugins/superclaude/commands/implement.md` equals its `src/superclaude/` counterpart byte for byte, and the pin fails when a plugin copy differs by one byte (a `tmp_path` negative test), with a second pin that `src/superclaude/core/HOW-WE-WORK.md` equals `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. Then copy the changed and new files from `src/superclaude/` to the tracked mirror by plain file copy: `plugins/superclaude/commands/implement.md`, and every file under `plugins/superclaude/skills/sc-implement-protocol/` (`SKILL.md`, `refs/qa.md`, `refs/ledger.md`, `refs/managed-workspace.md`, and the new `scripts/unattended_report.py`). `scripts/build_superclaude_plugin.py` only copies from `plugins/superclaude/` into `dist/`, so it does not refresh this mirror. `plugins/superclaude/` has no copy of `WORKER-CONTRACT.md`. Then run `make sync-dev` to regenerate the untracked `.claude/` development copies. Requirement UI-34.

Acceptance criteria:
- `diff -r src/superclaude/skills/sc-implement-protocol plugins/superclaude/skills/sc-implement-protocol` and `cmp src/superclaude/commands/implement.md plugins/superclaude/commands/implement.md` print nothing.
- `make verify-sync` exits 0, `make lint` exits 0 and `uv run pytest tests/skills tests/commands tests/core tests/cli -q` passes, including `tests/skills/test_implement_unattended.py`, `tests/skills/test_implement_unattended_report.py` and `tests/skills/test_worker_contract.py`.
- `git status --porcelain` shows no path under `.claude/` staged, and no file outside `src/`, `plugins/`, `tests/`, `docs/user-guide/orchestrator-mode.md` and `.dev/tasks` is modified.
