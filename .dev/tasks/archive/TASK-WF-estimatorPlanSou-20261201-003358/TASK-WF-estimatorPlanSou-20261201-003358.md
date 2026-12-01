---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-estimatorPlanSou-20261201-003358
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Build the claim estimator for issue 721 (phase P1 in full, the switch prepared)

Source: ./source.md
Goal: A claim computes, records and reports an evidence-based estimate in shadow mode: a reference table per class (issue type plus complexity) with the working time and the three overhead components kept apart, a lookup script and a filter script, an estimate agent behind a guard hook, the claim wiring and shadow records, and a `superclaude estimate` command group promoted from the evidence tools, all with the headline `Effort estimate:` still today's number. The switch commit (phase 2) and adoption (phase 3) are named as blocked and are not built.

## Constraints

- This plan builds design phase P1 only. The design is the file `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md` (sections 2 to 9, build steps 4 to 7 of its section 8), written on the requirements in `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (FR-1 to FR-71, O-1 to O-21). The evidence it rests on is in `.dev/estimation/evidence/` and in the snapshot `.dev/estimation/dataset/4ee616f7a807/`. Clay's approval to build (his message of 30 Nov 2026, relayed by the supervising session) satisfies requirement FR-66 for the work named in this plan.
- Phase 2 (the switch commit: flip `phase` to 2, move the new definitions into the launch inputs, remove the guess from the accuracy worker, change the 16-hour cutoff text and every restated copy of it, edit `tests/skills/test_issue_protocol.py`) is deferred on purpose, not dropped. Its design precondition is that issue 772 has merged, and issue 772 is open (read-only read of `IronbellyOrg/IronClaude` on 1 Dec 2026); it also needs Clay's approval of a before-and-after route table (FR-48). Phase 3 (adoption) needs prospective shadow records that do not exist yet. Task 15 records both as blocked, with what unblocks each.
- Clay's two requirements hold in every task that touches a figure or a line of output. Projected time varies with complexity: the lookup is per class (issue type plus the structural complexity word) and carries the class step ratios. The projection allows for human reply wait, interruptions and downtime, measured separately: the three components stay apart everywhere, and the standard allowance and its form are owner values stored as `null` in the constants block of `refs/estimate.md` (never chosen by the build, changeable by Clay without a code change).
- No value that Clay owns is chosen: idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound, standard allowance and its form. Each is stored as `null` or as a labelled illustration.
- Everything a claim runs is a stdlib-only script in the skill folder, called as `uv run --no-project python "<skill base>/scripts/<name>.py"`. Installed primitives (files under `src/superclaude/skills`, `agents`, `commands`, `core`, `hooks`) never name a `src/superclaude/...` path; the new files must pass the existing checks `tests/skills/test_issue_protocol.py:972-983` and `tests/skills/test_worker_contract.py:1886-1948` (no write verbs such as `git add`, `git commit`, `git push`, `gh pr` or `gh api` in new text files of the skill or agent folders).
- Python only through `uv run`. Edit under `src/superclaude/` and `tests/`, then `make sync-dev` and `make verify-sync`; never stage `.claude/` contents. New package code under `src/superclaude/cli/estimate/` and new tests must pass `make lint` (ruff rules E, F, I, N, W, TID, line length 88, Python 3.10 target).
- The table and every new document hold public-repository data only; non-public repositories contribute counts only; `.dev/estimation/local/` is never committed.
- Work stays on the feature branch `clayphi/issue-721`. Nothing merges, and `SuperClaude-Org/SuperClaude_Framework` is never touched.

## Phase 1: Promote the evidence tools into the package

## Task 1: Promote the acquisition modules into `superclaude.cli.estimate`

Create the package `src/superclaude/cli/estimate/` with an empty-docstring `__init__.py` and the modules `visibility.py`, `survey.py`, `acquire.py`, `adapters.py` and `transcripts.py`, moved from `.dev/estimation/tools/` with the same behaviour (read-only GitHub access through `gh api ... --method GET` with the repository named, the visibility gate that keeps non-public per-record data under `.dev/estimation/local/`). Rewrite their sibling imports (`from tools import X` with the `sys.path.insert` fallback, for example `acquire.py:31-36`) to package imports, and make the code pass ruff at line length 88. Move their tests (`test_visibility.py`, `test_survey.py`, `test_acquire.py`, `test_gh_calls.py`, `test_transcripts.py`) and `conftest.py` (`check_gh_args`, `GhHarness`, the read-only `gh` allowlist) to `tests/estimate/` (create it with an `__init__.py`), rewriting `from tools import ...` and `from tools.conftest import ...` imports. The evidence scripts that stay under `.dev/estimation/tools/` (`findings_figures.py`, `proposal_figures.py`, `per_claim.py`, `scope_check.py`, and the modules Task 2 moves) must keep working: replace each moved module in `.dev/estimation/tools/` by a stub that makes `tools.<name>` the same module object as `superclaude.cli.estimate.<name>` (assign it in `sys.modules`), so attribute access such as `tb.flag` keeps working.

Acceptance criteria:
- `uv run pytest tests/estimate -q` passes for the five moved test files with no test deleted or loosened, and `uv run ruff check src/superclaude/cli/estimate tests/estimate` passes.
- `uv run pytest .dev/estimation/tools -q` still passes for the tests that stay (the evidence scripts), and `uv run python -I .dev/estimation/tools/findings_figures.py check` and `proposal_figures.py check` still report 0 problems.
- `tests/estimate/test_gh_calls.py` still proves that every `gh` call in the package names its repository, carries `--method GET` for `gh api`, and contains no GraphQL mutation (the same assertions as before the move).
- `git diff --stat` shows no change to any file under `.dev/estimation/evidence/` or `.dev/estimation/dataset/`.

## Task 2: Promote the build, table and back-test modules

Depends on: Task 1

Move `records.py`, `active_time.py`, `classify_paths.py`, `build_dataset.py`, `rebuild.py`, `table.py` and `backtest_baseline.py` (renamed `backtest.py`) from `.dev/estimation/tools/` into `src/superclaude/cli/estimate/`, with the same behaviour and the same deterministic outputs, rewriting imports as in Task 1 and passing ruff at line length 88. Move their tests (`test_records.py`, `test_active_time.py`, `test_classify_paths.py`, `test_build_dataset.py`, `test_table.py`, `test_backtest_baseline.py` renamed `test_backtest.py`) to `tests/estimate/`. Replace each moved module under `.dev/estimation/tools/` by the same `sys.modules` stub as in Task 1 (for `backtest_baseline` the stub points at `superclaude.cli.estimate.backtest`). The tools that stay as the frozen evidence generators are `findings_figures.py`, `proposal_figures.py`, `per_claim.py` and `scope_check.py` with their tests and templates; they are not promoted because they write the P0 documents only.

Acceptance criteria:
- `uv run pytest tests/estimate -q` passes for all moved tests (the tests of Task 1 and Task 2), and `uv run ruff check src/superclaude/cli/estimate tests/estimate` passes.
- Rebuilding `table.json` and `table-report.md` for the snapshot `.dev/estimation/dataset/4ee616f7a807` with the promoted `table.py` into a scratch folder gives bytes identical to the stored files, and the promoted `backtest.py` renders `baseline-arm0.md` byte-identical to the stored one (a test in `tests/estimate/` does both comparisons).
- `uv run pytest .dev/estimation/tools -q` still passes and the `check` modes of `findings_figures.py`, `backtest_baseline` (through its stub) and `proposal_figures.py` report 0 problems; the SHA-256 values listed in `.dev/estimation/evidence/proposal.md` still equal the files.

## Task 3: Register the `superclaude estimate` command group

Depends on: Task 2

Create `src/superclaude/cli/estimate/cli.py` with a Click group `estimate_group` named `estimate`, following `src/superclaude/cli/issue_pipeline/cli.py:57-59`, with one subcommand for each promoted entry point that has a command-line interface today: `survey`, `acquire`, `build-dataset`, `rebuild`, `table` and `backtest` (each calls the module's existing `main` or `run` and prints its one-line result). Register the group in `src/superclaude/cli/main.py` after the `observe` registration (`main.py:594-596`) and before `if __name__ == "__main__":`, with the deferred-import pattern and `# noqa: E402,I001` comment used at `main.py:577-583`. Add `tests/cli/test_estimate_registered.py` modelled on `tests/cli/test_issue_pipeline_registered.py:10-15`.

Acceptance criteria:
- `uv run superclaude estimate --help` exits 0 and lists `survey`, `acquire`, `build-dataset`, `rebuild`, `table` and `backtest`; `tests/cli/test_estimate_registered.py` asserts `"estimate" in main.commands` and that each subcommand's `--help` exits 0.
- `uv run superclaude estimate table <snapshot folder>` run twice on the snapshot copy in a scratch folder prints the same one-line result and writes byte-identical files.
- `uv run pytest tests/cli tests/estimate -q` passes and `uv run ruff check src/superclaude/cli` passes.

## Phase 2: Definitions and the reference table

## Task 4: Write the definitions file with its constants block and register it in the skill

Depends on: Task 3

Create `src/superclaude/skills/sc-issue-protocol/refs/estimate.md` with the definitions of subsystem, complexity and time basis (design section 3.4 and requirements FR-27 and FR-36), the channel rules, a short section "Phases" that says which phase is live and that the switch and adoption are blocked (Task 15 holds the detail), and the one machine-read fenced JSON block of design section 3.4: `{"estimate_constants": {"phase": 1, "floor": null, "registry_path": ".dev/estimation/subsystems.json", "table_path": "data/estimate-table.json", "primary_idle_s": null, "band_simple_medium_h": null, ...}}`, extended with the owner values of Clay's second requirement: `"allowance_form": null` (one of a share of working time per component, fixed hours per day per component, or one total share, once Clay chooses) and `"allowance": null` (the value in that form), and `"owner_values_note"` pointing at `.dev/estimation/evidence/proposal.md` entries A-4, A-5 and A-6. The file must contain the sentence "never pass the `model` parameter" that `tests/skills/test_issue_protocol.py:160-164` requires of every ref, and must not contain the strings `git add`, `git commit`, `git push`, `gh pr` or `gh api`, or any `src/superclaude/` path. Add its row to the "Files of this skill" table of `src/superclaude/skills/sc-issue-protocol/SKILL.md` (table at `SKILL.md:24-50`). Update `tests/skills/test_issue_protocol.py`: `test_all_five_refs_exist` (`:224-231`) becomes the six-refs test with `estimate.md` added, and the `== 5` assertions at `:248` and `:292` become `== 6`; leave `:878-927` untouched.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py tests/skills/test_model_alias_policy.py -q` passes, including `test_every_named_path_exists_and_every_file_is_named` for the new ref (`SKILL.md` names `refs/estimate.md` and the file exists).
- A new test `tests/skills/test_issue_estimate_constants.py` reads the fenced block, asserts it is valid JSON with `phase` equal to 1, `floor` null, `allowance_form` null and `allowance` null, and that no other owner value in the block has a non-null value.
- `make sync-dev` then `make verify-sync` report no difference for the skill folder.

## Task 5: Build the reference table `data/estimate-table.json` with a `build-table` command

Depends on: Task 4

Add `build-table` to `src/superclaude/cli/estimate/cli.py` and a module `src/superclaude/cli/estimate/estimate_table.py` that reads a finalized snapshot (`dataset.jsonl`, `table.json`, `manifest.json` of `.dev/estimation/dataset/4ee616f7a807/`), the registry `.dev/estimation/subsystems.json` and `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`, and writes `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` (design section 3.2) in the deterministic JSON style of `build_dataset.dumps`. It holds aggregates only (no record, no issue number, no repository other than the public one): a header with the schema version, the snapshot identifier, the SHA-256 of the registry (`registry_sha256`) and of the definitions file (`definitions_sha256`), the idle thresholds as the illustrations of `.dev/estimation/policy.json`; and for each class key (issue type plus recorded complexity word, and issue type plus `complex` or `not-complex`) and each idle threshold: n, p25, p50, p75, min and max of active hours and of elapsed hours at both clock ends, the same six figures for each overhead component kept apart (human wait, interruption, downtime) and for their share of working time, and the class-to-class p50 step ratios with both n. No class is marked thin in the file (the floor is an owner value); n is stored so the lookup applies the floor. Create the `data/` folder (no skill has one today; `find src/superclaude/skills -type d -name data` finds none).

Acceptance criteria:
- `uv run superclaude estimate build-table --snapshot .dev/estimation/dataset/4ee616f7a807 --out <path>` run twice gives byte-identical files, and a test in `tests/estimate/test_estimate_table.py` compares every figure of the file with the same figure in `.dev/estimation/dataset/4ee616f7a807/table.json` for at least five classes.
- A test greps the written file and finds no `#` followed by a digit, no `record_key`, no `<non-public repository>`, no `<non-public repository>` and no path of `.dev/estimation/local/`.
- `tests/skills/test_issue_protocol.py:941-983` (`test_no_brace_placeholder`, `test_no_source_tree_path_in_skill_files`) still pass with the new `data/` file present, and `make sync-dev` plus `make verify-sync` copy and compare `data/estimate-table.json` without a difference.
- A test fails when `registry_sha256` or `definitions_sha256` in the file differs from the SHA-256 of `.dev/estimation/subsystems.json` or of `refs/estimate.md` (requirement FR-67).

## Phase 3: The lookup and filter scripts

## Task 6: Write `estimate_lookup.py` with `validate-breakdown`

Depends on: Task 4

Create `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py` (stdlib only, Python 3.10, header and docstring modelled on `scripts/origin_repo.py:1-30`; no network, no git) with the entry point and the `validate-breakdown --in <run output>` subcommand of design section 4: output JSON `{valid, pieces, total, cause}`; at least one piece, every piece a finite positive decimal (FR-17); `Total` computed with `decimal.Decimal` so that 4.4 + 5.7 + 5.3 + 0.6 is exactly 16 (FR-18); the piece grammar of design section 3.5 (`- <id> | <kind> | <hours> hours | <predicted paths, comma separated> | <text>` then `- Total: <hours> hours`); a non-zero exit only for a bad invocation, every data problem is a result (FR-25). Name the script in the "Files of this skill" table of `src/superclaude/skills/sc-issue-protocol/SKILL.md` (`SKILL.md:24-50`), because `test_every_named_path_exists_and_every_file_is_named` requires every file under `scripts/` to be named there. Tests in `tests/skills/test_issue_estimate_lookup.py` load the script by path as `tests/skills/test_issue_repo_resolution.py:15-21` does.

Acceptance criteria:
- Tests pass for a valid breakdown, the exact sum 4.4 + 5.7 + 5.3 + 0.6 equal to 16, a missing `Total`, a negative or zero or non-numeric hours value, an empty list of pieces, a piece with no predicted paths, and a duplicated id.
- No data problem raises: each gives `valid: false` with a named `cause` and exit code 0, while an unknown subcommand exits non-zero.
- The script contains none of the forbidden write verbs of `tests/skills/test_worker_contract.py:1894-1897` and no `src/superclaude/` path; `tests/skills/test_issue_protocol.py` and `test_worker_contract.py` still pass.

## Task 7: Add the `classify` subcommand to `estimate_lookup.py`

Depends on: Task 6

Add `classify --in <run output> --repo <owner/repo> --root <repo root>` to `scripts/estimate_lookup.py`: load and validate the registry at the constants block's `registry_path` (entries with non-empty name, capability, boundary and prefix list, an `ignore` list, `restates` links; FR-29), classify the predicted paths of the validated pieces with the same rules as `src/superclaude/cli/estimate/classify_paths.py` (ignore list first, longest prefix, `unmapped:<top folder>`, a `restates` path counts 0 only when a listed source is also touched), and return `{entries, count, complex, word, basis_hint}`; zero predicted paths gives `not-complex` and `no predicted paths` while a failed discovery never does (FR-31); no registry gives `no subsystem registry for <repo>` and no structural result (FR-30); the word is `complex` when two or more entries are touched or a security or data-migration flag is set, else `not-complex`. The script is standalone, so the classification code is a small copy of the package rules, and a test in `tests/skills/test_issue_estimate_lookup.py` runs both on every record of `.dev/estimation/dataset/4ee616f7a807/dataset.jsonl` and requires identical entries and word.

Acceptance criteria:
- Tests pass for one folder under one entry (count 1), a source with its test, sync copy and plugin mirror (count 1), two entries in one folder (count 2), an unmapped path, a `restates` path with and without a listed source, a missing registry, an invalid registry (an empty name fails validation), zero predicted paths, and a security-flagged input.
- The cross-check against the package classifier gives zero differences over all 55 public records.
- The script still passes the write-verb and source-path checks named in Task 6.

## Task 8: Add the `apply` subcommand with the three phases and the allowance

Depends on: Task 5, Task 7

Add `apply --summary <path> --run <id> --validated <file> --classified <file> --table <path> --constants <refs/estimate.md path> --phase-override <n>` (the override only for tests) to `scripts/estimate_lookup.py`, following design section 4 and the line-ownership table of section 3.5. It reads the table once and pins its bytes (FR-68), validates the schema, the hashes, the repository and the header fields (FR-65), computes the class key (issue type plus the structural word, FR-33) and looks it up at each coarser level until n reaches the floor (the floor is `null`, meaning every class is thin, FR-23), builds the `Estimate basis:` form of design section 3.5 (extended with the class, n and the allowance state: `allowance not set`, or the form and value), and writes between `<!-- estimate:begin -->` and `<!-- estimate:end -->` the `## Effort breakdown (worker estimate, not measured, not used for routing)` section and the `Estimate basis:` line; idempotent; refuses a summary that already holds two `Effort estimate:` lines (FR-16). Clay's requirements: the result JSON carries `working_time` (the class p50 of active hours and of elapsed hours at both ends, with n), `overhead` (human wait, interruption and downtime separately, each with n) and `step_ratio` to the next-lower complexity class with both n (R2-1), and `projected_hours` equal to the class working time plus the allowance when `allowance_form` and `allowance` in the constants block are both non-null, else equal to the working time with `allowance not set` stated (R2-2). Phase handling: with `phase` 1 the script writes only the marker block and the basis line and never touches the `Complexity:` or `Effort estimate:` lines; the phase 2 and phase 3 headline logic of design section 3.5 is built and tested but unused while the constants block says phase 1; any failure gives `no table: <cause>` with the phase's fallback headline and exit code 0.

Acceptance criteria:
- Tests in `tests/skills/test_issue_estimate_apply.py` cover: phase 1 leaves the two headline lines byte-identical; running `apply` twice is idempotent; two `Effort estimate:` lines are refused; each `no table:` cause (missing, invalid, unsupported schema, registry changed since the table, definitions changed since the table, repository not covered); the thin and no-records forms of the basis; and the phase 2 and 3 headline rules with `--phase-override`.
- A test shows R2-1: two classes of the same issue type with different complexity give different `working_time` and a stated `step_ratio` with both n, and a class with n of 2 or less reports `n only` and never a quantile.
- A test shows R2-2: with `allowance_form` and `allowance` null the projection equals the working time and the basis says `allowance not set`; with a test constants block holding a share per component the projection equals working time plus each component's share, with the three components listed separately.
- A test shows the table bytes are read once (a table file changed during the run does not change the result).
- The script still passes the write-verb and source-path checks named in Task 6, and `make sync-dev` plus `make verify-sync` pass.

## Task 9: Write `estimate_filter.py`

Depends on: Task 4

Create `src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py` (stdlib only, deterministic, no model) as in design section 5.2 (FR-39, FR-40): inputs are the issue JSON the orchestrator already fetches (`refs/claim.md:27`), the `Merged pull requests` and `Commits` tables of the scout report (`templates/scout-report.md:21-33`; the `First guesses` block at `:35-38` is cut by heading and never read), the registry's `ignore` list and a run identifier; output is `<D>/estimate/<run-id>/input.md` where `<D>` is the claim folder. Rules: keep title, body requirement lines and non-marked comments; drop whole every comment that carries `<!-- sc:issue:claim -->` or `<!-- sc:issue:accuracy-check -->`; mask, line by line, any line that names complexity, effort, size, hours or a T-shirt size (a closed pattern list kept in the script and pinned by fixtures) and always mask the body's `Effort Estimate (hours)` and `Complexity` lines; never read an issue field, a label, a story file, an analysis report or an earlier run's files; the facts kept from the scout report are PR numbers, titles, merge dates and changed paths with `.dev/` and `.claude/` paths dropped. Fixtures include the body of issue 721 (requirement lines survive) and its own review comment containing `Complexity / size: Complex / L` (masked); the test run prints the precision on the fixture set. Name the script in the "Files of this skill" table of `src/superclaude/skills/sc-issue-protocol/SKILL.md` (`SKILL.md:24-50`).

Acceptance criteria:
- Tests in `tests/skills/test_issue_estimate_filter.py` pass for: a claim marker comment dropped whole, an accuracy-check comment dropped whole, a line naming hours masked, a `Complexity / size: Complex / L` line masked, the `First guesses` block never present in the output, `.dev/` and `.claude/` paths dropped, and the same input giving byte-identical output.
- The fixture run prints a precision figure and fails if any masked-pattern fixture line survives.
- `tests/skills/test_issue_protocol.py:147-157` (`test_every_named_path_exists_and_every_file_is_named`) passes with both script files present and named in `SKILL.md`, and `test_worker_contract.py` and `test_model_alias_policy.py` still pass.

## Phase 4: The estimate agent and its guard

## Task 10: Add the estimate agent and pin its tier

Depends on: Task 9

Create `src/superclaude/agents/issue-estimator.md` (design section 5.1): frontmatter `name: issue-estimator`, a description, `category: analysis`, `tools: Read, Grep, Glob, Write` (no Bash, FR-42), `model: claude-gw-tier2` (the pin of `src/superclaude/agents/issue-worker-t2.md:1-7`, which is what restricted users are served, so no fallback is needed, O-12); the body follows the structure of `issue-worker-t2.md` (heading, spawn paragraph, "Your files are tool inputs, not reports", jobs, rules), says nothing about complexity, tiers or routing and carries none of the strings of FR-37 (read `merged-requirements.md` FR-37 for the list), and its job is: read the facts file and the definitions file, predict the changed paths, write the pieces to exactly one file, `<D>/estimate/<run-id>/output.md`; the spawn prompt carries only the job name, the repository, the issue number, the run identifier and the two absolute input paths (FR-38). Add the agent to `ISSUE_WORKER_PINS` in `tests/skills/test_model_alias_policy.py:29-33` so `test_frontmatter_model_is_an_alias_when_present` (`:83-101`) and `test_tier_ids_appear_only_in_allowed_paths` (`:104-119`) accept it. Add its tier row to `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:11-15` with its no-fallback rule, keeping the exact sentence "no fallback for T3 or T2" at `tiers.md:42`.

Acceptance criteria:
- `tests/skills/test_model_alias_policy.py`, `tests/skills/test_issue_worker_agents.py`, `tests/skills/test_issue_t1_fallback.py` and `tests/skills/test_worker_contract.py` pass with the new agent file present, and a new test in `tests/skills/test_issue_estimate_agent.py` asserts the tools list, the model pin, the absence of every FR-37 string and of the words complexity, tier and routing in the agent body, and that the agent writes only `output.md`.
- `make sync-dev` and `make verify-sync` report no difference for `agents/`, and the check `grep -rn 'src/superclaude' src/superclaude/agents/issue-estimator.md` finds nothing.

## Task 11: Write the guard hook and register it for install

Depends on: Task 10

First read the Claude Code hooks reference (the documentation tool available in the session, for example the `claude-code-guide` agent or the context7 docs) and settle the three UNVERIFIED points of design sections 5.3 and 10 before any code: the tool input field names of Read, Grep and Glob (`file_path` is used for Read and Write in `src/superclaude/hooks/scripts/freshness-post-read.sh:13`; Grep and Glob are expected to use `path`), whether a frontmatter `hooks:` entry runs under `bypassPermissions`, and whether frontmatter hooks apply to plugin subagents; write what was found, with the document read, as comments at the top of the script. Then create `src/superclaude/hooks/scripts/estimate-agent-guard.sh` (model: `reject-workspace-writes.sh`, `set -u`, `jq`, block with a stderr reason and `exit 2`, allow with `exit 0`, fail open when `jq` is missing as `block-bare-python.sh:9-14` states) with the rules of design section 5.3: the allowlist is built from the run identifier and the repository root (the run's own `input.md`, the definitions file `refs/estimate.md`, and the code roots outside `.dev/` and `.claude/`), no wildcard (FR-43); a Read, Grep or Glob with no path, a path that resolves outside the allowlist after `realpath`, a pattern containing `..` or a symlink out is refused; Write is refused for any path but the run's own `output.md`. Declare the hook in the frontmatter of `src/superclaude/agents/issue-estimator.md` (`hooks: PreToolUse: matcher "Read|Grep|Glob|Write"`, with the installed path form `~/.claude/hooks/estimate-agent-guard.sh`). Add `estimate-agent-guard.sh` to `_FRESHNESS_SCRIPTS` in `src/superclaude/cli/install_hooks.py:42-99` (without it `make verify-sync` fails, `Makefile:307-326`). Record design decision DD-3: the claim notes `isolation: instruction-only` on the shadow record when the guard cannot run (an install where frontmatter hooks are ignored).

Acceptance criteria:
- Tests in `tests/hooks/test_estimate_agent_guard.py` (modelled on `tests/hooks/test_block_bare_python.py:21-47`: the real script run with `subprocess.run` and a JSON payload on stdin) cover: an allowed Read of the run's `input.md`, a Read outside the allowlist, a Read with no path, a pattern with `..`, a symlink out, a Write to `output.md`, a Write to any other path, an input that is not JSON (fail open), and a missing `jq` (fail open).
- `tests/cli/test_install_hooks.py` still passes and gains one test that the script is listed in `_FRESHNESS_SCRIPTS`, executable, and installed into a temporary HOME; `make sync-dev` and `make verify-sync` report no difference for `hooks/` and the installer registration.
- The top-of-file comments of the script state the three findings with the documentation read, or mark a finding UNVERIFIED with the command or page tried; the shadow record rule `isolation: instruction-only` is stated in `refs/estimate.md`.

## Phase 5: Claim wiring and shadow records

## Task 12: Wire the estimate job into Wave 4 of the claim and the summary template

Depends on: Task 8, Task 9, Task 11

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` Wave 4 (`claim.md:54-64`; Wave 4 is one paragraph plus unnumbered bullets, so add a lettered sub-step headed "Step 4b: estimate job (shadow)" between `claim.md:62` and `claim.md:64`): run `estimate_filter.py`, spawn `issue-estimator` with the prompt of design section 5.1 and never pass the `model` parameter, then run `estimate_lookup.py validate-breakdown`, `classify` and `apply`; any failure records `estimate job: <failure cause>` and never stops the claim (FR-25); name the run folder `<D>/estimate/<run-id>/` (UTC timestamp plus 6 hex characters) and state that nothing deletes another run's files and that a re-claim makes a new run folder (design section 5.4). Add the matching sentence to the claim-mode list in `src/superclaude/skills/sc-issue-protocol/SKILL.md:88` (item 5, Wave 4). Edit `templates/issue-summary.md` (25 lines; `Complexity:` at `:8`, `Effort estimate:` at `:9`) to add the marker block `<!-- estimate:begin -->` / `<!-- estimate:end -->` with the `Estimate basis:` line and the `## Effort breakdown` section, leaving `:8-10` as they are (phase 1: the accuracy worker still writes `Complexity:`, `Effort estimate:` and `spec-route:`). Keep the strings pinned by `tests/issue_pipeline/test_brief.py:104-111` and `tests/skills/test_issue_protocol.py:895-927`. Do not change the rubric lines `claim.md:66-74` in this phase.

Acceptance criteria:
- `tests/skills/test_issue_protocol.py`, `tests/issue_pipeline/test_brief.py`, `tests/skills/test_issue_worker_agents.py`, `tests/skills/test_issue_t1_fallback.py`, `tests/issue_watch/test_marker_contract.py` and `tests/skills/test_worker_contract.py` all pass, with the assertions at `test_issue_protocol.py:895-927` unedited.
- A new test in `tests/skills/test_issue_estimate_claim_wiring.py` asserts that Wave 4 names the filter, the agent, the three lookup subcommands and the failure rule, that the new text contains the sentence "never pass the `model` parameter", and that the summary template holds the marker block and the `Estimate basis:` line while `Complexity:` and `Effort estimate:` remain.
- A fixture test runs the filter, a fake agent output, `validate-breakdown`, `classify` and `apply` end to end against a copy of the summary template and checks the written block and that the `Effort estimate:` and `Complexity:` lines are byte-identical to the input (requirement FR-26).
- `make sync-dev` and `make verify-sync` report no difference, and `grep -rn 'src/superclaude' src/superclaude/skills/sc-issue-protocol` finds nothing new.

## Task 13: Add the label "Launch level rule" to Wave 5 step 3

Depends on: Task 12

In `src/superclaude/skills/sc-issue-protocol/refs/claim.md:82` (Wave 5 step 3) add the label "Launch level rule:" before the words "Resolve the level `<L>`" so that the rule has one named place that issue 773 can cite (design decision DD-5, FR-45); change no other word of step 3, keep every pinned sentence and their order, and do not touch the rubric lines. The phrase "Launch level" appears nowhere in the skill today, so the label is new text.

Acceptance criteria:
- `tests/skills/test_issue_protocol.py::test_default_level_rule_is_bug_full_complex_feature_worktree` (`:895-927`) and `test_default_level_is_full_and_only_worktree_waits_for_a_person` (`:878-892`) pass with no edit to the test file.
- A test in `tests/skills/test_issue_estimate_claim_wiring.py` asserts the label occurs exactly once in `refs/claim.md`, at the start of step 3, and that the text of step 3 after the label equals the text before this change (the sentences of design section 2.3 of the grounding digest, read from the file at its previous commit through `git show HEAD:` in the test, skipped when git is unavailable).

## Task 14: Write shadow records and the `estimate collect` command

Depends on: Task 12

Extend `apply` in `scripts/estimate_lookup.py` (or add `record` as a fourth subcommand if `apply` would exceed one purpose) so each claim writes `<D>/estimate/<run-id>/result.json` with the fields of design section 7: phase, headline, `Total`, entries, basis, predicted paths, estimate agent run id, session mode names (FR-44), the class working time, the overhead components kept apart, the allowance state and `projected_hours`, and `isolation: instruction-only` when the guard did not run (DD-3). Add `collect` to `src/superclaude/cli/estimate/cli.py` with a module `src/superclaude/cli/estimate/collect.py`: it copies every `result.json` from the checkout it runs in and from each worktree path listed by `orca worktree list` (read-only; an unavailable `orca` is reported and skipped) into `.dev/estimation/shadow/<owner>-<repo>-<n>-<run-id>.json`, never overwriting a file, and adds the actual merged paths when the issue has closed (read-only `gh api ... --method GET` with the repository named). Records are plain JSON, one per run, never edited. Add `.dev/estimation/shadow/` to `.dev/estimation/.gitignore` until Clay decides whether shadow records are tracked (design section 10 names that as Clay's call), and say so in `refs/estimate.md`.

Acceptance criteria:
- Tests in `tests/estimate/test_collect.py` pass for: copying from two fake worktrees, skipping a missing `orca`, refusing to overwrite an existing record, adding the merged paths for a closed issue with a fake `gh`, and the file name pattern.
- A test shows `result.json` carries the three overhead components separately, `projected_hours` and the allowance state, and `isolation: instruction-only` when the guard flag is set.
- `uv run superclaude estimate collect --help` exits 0, `tests/cli/test_estimate_registered.py` lists `collect` and `build-table`, and the `gh` call test of Task 1 (`tests/estimate/test_gh_calls.py`) covers the new calls (repository named, `--method GET`, no mutation).

## Phase 6: The deferred phases on record

## Task 15: Record what is built, what is blocked and what unblocks it

Depends on: Task 14

Create `.dev/estimation/evidence/estimator-status.md` (prose only; no figure that is not copied from a named evidence file; it is read by Clay and by the next planning run) with sections: what phase 1 delivers and where each piece lives (the files of Tasks 1 to 14); the two requirements of Clay and where each is met (R2-1 in the table, the lookup `working_time` and `step_ratio`, R2-2 in the three components, `projected_hours` and the constants block); the blocked work, each item with its reason and what unblocks it: the switch commit (issue 772 open on 1 Dec 2026, Clay's approval of the before-and-after route table of FR-48, the inputs for that table already being `registry-per-claim.md` and the recorded-versus-structural flags) and adoption (prospective shadow records and the pre-registration of `preregistration.draft.json` with the acceptance fields Clay owns); and the owner values still `null` (floor, allowance form and value, idle threshold, band, quantiles, margin, confusion cap, minimum coverage, interruption bound) with the file where each is stored. Update `.dev/estimation/evidence/README.md` to index this file. Update `src/superclaude/skills/sc-issue-protocol/refs/estimate.md` section "Phases" to point at it by name only (no path of `.dev/`, because installed primitives are used in other projects; say "the evidence folder of the repository").

Acceptance criteria:
- `estimator-status.md` names issue 772 and Clay's route-table approval as the single blocker of the switch, names the missing prospective records as the blocker of adoption, and lists every owner value of the constants block with its current value `null`; a test in `tests/estimate/test_estimator_status.py` reads the constants block of `refs/estimate.md` and fails when an owner value in it is missing from the status file or is non-null.
- `proposal.md`'s listed SHA-256 values are not affected (the test of `.dev/estimation/tools/test_proposal_figures.py` still passes) and `uv run pytest tests -q -x` is run for the files touched by this plan (`tests/estimate`, `tests/cli/test_estimate_registered.py`, `tests/skills/test_issue_*.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_model_alias_policy.py`, `tests/hooks/test_estimate_agent_guard.py`, `tests/cli/test_install_hooks.py`, `tests/issue_pipeline/test_brief.py`) with every test passing.
- `make lint`, `make sync-dev` and `make verify-sync` pass, and `git status` shows no staged or changed file under `.claude/` other than `settings.json`.
