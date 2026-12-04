---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261204-053637
version: "1"
priority: Medium
created_date: "2026-12-04"
---

# Keep each worker's return contract before its worktree is removed (superclaude contract keep, issue 954)

Source: ./source.md
Goal: A coordinator can run `superclaude contract keep` at admit to copy a worker's `return-contract.yaml` and a receipt into `.dev/run-contracts/<dispatch id>/`, a `--check` gate passes before the worktree is removed, and `superclaude sweep run` reads that kept copy by dispatch id, after strict trust checks, when the original is gone with its worktree. Orca's outcome alone never finishes a row.

## Constraints

- Scope is the six items of the source: the `contract keep` command with its receipt, the `--check` gate, the ignore rule, the sweep fallback with its trust checks, the coordinator rule text, and the live check on a new Run. Not in scope: recovering the 194 contracts already lost on the measured Run (those rows stay "could not determine"), and reading removed worktrees' transcripts as a second proof.
- The sweep stays read-only: it writes no file and starts no process other than the calls it already allows. New string constants in `src/superclaude/cli/sweep/probes.py` must not equal any verb in `FORBIDDEN_VERBS` of `tests/sweep/test_probes_allowlist.py` (that test, `test_probes_source_holds_no_write_verb_even_as_a_string`, checks every string constant of the file).
- Only the coordinator writes a kept copy. The key is the dispatch id taken from Orca, never from the contract file. The Run id is also taken from Orca and is used for grouping and for the receipt check only. Nothing is written under `.dev/issues/` or `.dev/tasks/`.
- Existing behaviour stays: `probes._read_contracts` keeps its positional signature (tests call it as `_read_contracts(rows, (root,), now, sources[, budget])`), a worktree-gone contract with no kept copy still yields the source row `unscanned: worktree removed: contract gone`, and a live original always wins over a copy.
- New text in `src/superclaude/core/WORKER-CONTRACT.md` names the installed CLI (`superclaude contract keep`) and no `src/superclaude/...` path, because that file is installed into other projects.
- Files under `.claude/` are generated copies and are never edited or staged; edit only under `src/superclaude/`, `tests/` and the repository root files named in the tasks.
- Open value, not decided by the source: the slack allowed between Orca's `dispatch_ended` and a copy's `kept_at` (Task 6). The source says no slack value is assumed. Do not invent one silently: derive it from recorded dispatch times as Task 6 says, or stop blocked and ask the owner.

## Phase 1: The keep command and its shared names

## Task 1: Add the shared names and the kept-copy marker to the sweep models

Edit `src/superclaude/cli/sweep/models.py` (the stdlib-only module that holds `CONTRACT_FILE` and `WC4_KEYS`, so the writer and the reader cannot drift). Add three module constants: `RUN_CONTRACTS_DIR = ".dev/run-contracts"`, `RECEIPT_FILE = "receipt.yaml"` and `RECEIPT_KEYS`, the tuple `("dispatch_id", "run_id", "task_id", "source_path", "sha256", "source_mtime_ns", "kept_at", "admitted_status")`. Add one field with a default to the frozen dataclass `ContractRecord`: `kept_dispatch: str | None = None`, the dispatch id a kept copy was read for, None for an original. Keep the field last so every existing positional construction stays valid.

Dependents that must keep working unchanged (they build or read `ContractRecord`): `_contract_from_text` in `src/superclaude/cli/sweep/probes.py`, `_contract_for`, `_rule_finished`, `_blocked_contract`, `_health`, `_result`, `policy_of` and `contract_problems` in `src/superclaude/cli/sweep/classify.py`, the contract read at `src/superclaude/cli/sweep/report.py` line 179, and the `ContractRecord(...)` constructions in `tests/sweep/test_report.py` and the `contract(...)` helper at `tests/sweep/test_classify.py` line 157.

Acceptance criteria:
- `models.RUN_CONTRACTS_DIR`, `models.RECEIPT_FILE` and `models.RECEIPT_KEYS` exist with the values above; `ContractRecord(Path("x"), "succeeded").kept_dispatch is None`.
- `uv run pytest tests/sweep/ -q` passes with no edit to any existing test, which shows every dependent above still constructs and reads `ContractRecord`.
- `models.py` still imports only the standard library and `.scope`.

## Task 2: Add the `contract` group and the `keep` writer

Depends on: Task 1

Create `src/superclaude/cli/contract.py` with a click group `contract_group` (name `contract`) and the command `keep` taking `--dispatch <id>`, `--run <id>`, `--from <absolute path>`, plus `--root <path>` (default found from the current folder) and `--task <id>` (optional, the receipt's `task_id`; the source lists `task_id` in the receipt but gives the command no flag for it, so this option is an assumption to confirm in review, and a missing value is written as null). Reuse, do not rewrite: `_check_root` from `superclaude.cli.sweep.commands` for `--root` so keep and sweep resolve the same root, `RUN_ID_RE`, `DISPATCH_ID_RE` and `CONTRACT_LIMIT` from `superclaude.cli.sweep.probes` for validation, and the constants of Task 1.

Behaviour of `keep` in write mode: refuse (non-zero exit, one plain reason line) when `--dispatch` or `--run` does not fullmatch its regex, when `--from` is not absolute, is a symlink, is not a regular file, is not named `return-contract.yaml`, exceeds `CONTRACT_LIMIT`, or does not parse as a YAML mapping with a `worker_status` string. Otherwise read the bytes once, create `<root>/.dev/run-contracts/<dispatch>/` (mode 0700), write `return-contract.yaml` as an exact byte copy and `receipt.yaml` with the eight keys of `RECEIPT_KEYS` (`dispatch_id`, `run_id` and `task_id` from the options, `source_path` the absolute `--from` path, `sha256` of the bytes, `source_mtime_ns` from the stat of the original, `kept_at` the current UTC time in ISO 8601 form with a trailing Z (for example 2026-12-04T05:40:03Z), `admitted_status` the contract's own `worker_status`). Write each file to a temporary name in the same folder and `os.replace` it. Running it again with the same bytes succeeds and changes nothing; running it with different bytes for an existing dispatch folder fails and leaves the earlier copy untouched. Never read `reportPath` or any identity field claimed inside the contract.

Add `tests/cli/test_contract_keep.py` (new) with CliRunner tests on `contract_group`: exact byte copy and every receipt field, the repeat-with-same-bytes and repeat-with-different-bytes cases, and one refusal test per validation above (bad dispatch id, bad run id, relative path, symlink source, wrong file name, oversize, unparsable YAML, missing `worker_status`).

Acceptance criteria:
- `contract keep --dispatch ctx_000000000001 --run run_000000000001 --from <abs path>` creates `.dev/run-contracts/ctx_000000000001/return-contract.yaml` identical byte for byte to the source and a `receipt.yaml` holding exactly the eight keys.
- Each refusal case exits non-zero with its own message and writes no file; the repeat cases behave as described.
- `uv run pytest tests/cli/test_contract_keep.py -q` passes.

## Task 3: Add the `--check` gate to `contract keep`

Depends on: Task 2

In `src/superclaude/cli/contract.py` add the flag `--check` to `keep`. With `--check` the command takes `--dispatch` (required) and `--root`, treats `--run`, `--from` and `--task` as a usage error when given, and writes nothing. It exits non-zero, with one reason line each, when: the kept folder, `return-contract.yaml` or `receipt.yaml` is missing; the copy or the receipt is not a regular file (a symlink counts as not regular); the receipt lacks a key of `RECEIPT_KEYS`; the copy's sha256 differs from the receipt's `sha256`; the original at the receipt's `source_path` is missing; or the original's sha256 differs from the receipt's `sha256` (the original changed after admit). It prints one `ok` line and exits 0 only when all hold. The reasons are fixed words, never text copied from the files.

Extend `tests/cli/test_contract_keep.py` with `--check` tests: pass after a keep; fail on a missing copy; fail on a missing receipt; fail on a changed copy byte; fail on a changed original byte; fail when the original is gone; fail with a usage error when `--run` is passed with `--check`; and prove `--check` leaves the folder unchanged (same listing and hashes before and after).

Acceptance criteria:
- `superclaude contract keep --check --dispatch <id>` exits 0 right after a successful keep and exits non-zero in each failure case above, each with a distinct reason line.
- The new `--check` tests pass with `uv run pytest tests/cli/test_contract_keep.py -q`.

## Task 4: Register the group on the main CLI and ignore the kept-copy folder

Depends on: Task 3

In `src/superclaude/cli/main.py` register the group after the `sweep` registration (currently lines 585 to 587), with the same deferred-import form and `# noqa: E402,I001` comment the neighbouring registrations use: `from superclaude.cli.contract import contract_group` then `main.add_command(contract_group, name="contract")`. In `.gitignore`, directly after the `.dev/sweeps/` rule (line 256), add a comment saying the kept return contracts are operator-local copies that are never tracked, then the rule `.dev/run-contracts/`. Do not touch any rule about `.dev/tasks/`.

Extend `tests/cli/test_contract_keep.py` with: a registration test in the style of `tests/cli/test_issue_pipeline_registered.py` (`"contract" in main.commands`, `main contract keep --help` exits 0 and names `--check`), and a `.gitignore` test that reads the file and asserts the exact line `.dev/run-contracts/` is present and that no line ignores `.dev/tasks`.

Acceptance criteria:
- `uv run superclaude contract keep --help` lists `--dispatch`, `--run`, `--from`, `--check`.
- `git check-ignore .dev/run-contracts/ctx_000000000001/receipt.yaml` reports the new rule, and `git check-ignore .dev/tasks/x/x.md` reports nothing.
- `uv run pytest tests/cli/ -q` passes, including the existing registration tests.

## Phase 2: The read-only sweep fallback

## Task 5: Read a kept copy in the sweep, with the trust checks

Depends on: Task 1

In `src/superclaude/cli/sweep/probes.py` add the kept-copy reader and call it from `_read_contracts` (line 2015) when the original is gone. Add an optional keyword parameter `root: Path | None = None` to `_read_contracts` after `budget` (keep the positional signature) and pass `root.resolve()` from `collect` at line 1901. When `root` is None the fallback does not run.

For each Orca row: if any candidate path from `_contract_candidates(obs)` produced a record, use it and never look for a copy (an existing original wins). Otherwise, only when a candidate's reason is `WORKTREE_GONE_REASON` and `<root>/.dev/run-contracts/<obs.dispatch>/` exists, run the trust checks below. If the folder does not exist, behave exactly as today (append the `unscanned: worktree removed: contract gone` row once). The id used is `obs.dispatch` and the Run id compared is `obs.run`, both from Orca; nothing from the contract file is used as an id.

A copy is accepted only when every check holds, and each refusal is its own fixed reason constant (prefix `kept copy refused:`) in a source row named `contract <dispatch>` with `coverage` `unscanned`, so `classify._source_flags` turns it into the existing could-not-determine note: the dispatch id matches `DISPATCH_ID_RE`; the folder is a real directory (not a symlink) and resolves inside `root` (`_inside`), else "outside root"; `return-contract.yaml` and `receipt.yaml` are regular files and not symlinks, else "not a regular file" or "symlink"; both are at most `CONTRACT_LIMIT` and the receipt holds every key of `RECEIPT_KEYS`; the sha256 of the copy equals the receipt's `sha256` ("hash mismatch"); the receipt's `dispatch_id` equals `obs.dispatch` ("dispatch id mismatch", which also refuses a prior dispatch's copy placed in this folder) and its `run_id` equals `obs.run` ("run id mismatch"); the receipt's `source_path` is one of `_contract_candidates(obs)` ("source path not named in the brief"); the copy parses as a mapping through the existing `_contract_from_text` and its `worker_status` equals the receipt's `admitted_status` ("status differs from admitted status"). An accepted copy is returned as a `ContractRecord` with `kept_dispatch=obs.dispatch` and its mtime, and a source row `contract <dispatch>` with `coverage` `read (kept copy)` is appended. Reads go through `_stable` and the existing bounded readers; the function writes nothing.

Extend `tests/sweep/test_probes_allowlist.py` (next to the tests at lines 2540 to 2570, using the same `sweep_root` fixture and `_read` helper style) with: a valid copy with the original gone returns a `ContractRecord` with `kept_dispatch` set and the kept-copy source row; one test per refusal (one changed byte, wrong dispatch id, wrong run id, a prior dispatch's copy under this dispatch's folder, `source_path` not named by the brief, a symlinked copy, a symlinked folder or a folder outside the root); a live original beside a copy returns the original and no kept-copy row; two Runs sharing one worktree path with one dispatch each look up only their own dispatch's folder; and the existing no-copy test still passes unchanged.

Acceptance criteria:
- With a valid copy and the original's worktree gone, `_read_contracts(..., root=root)` returns one record with `kept_dispatch == obs.dispatch` and one source row whose coverage is `read (kept copy)`.
- Every refusal above returns no record and a source row with its own distinct `kept copy refused:` reason; none of them raises.
- An existing original returns its record and no kept-copy row, and `test_a_contract_in_a_removed_worktree_says_the_worktree_is_gone` passes unchanged.
- `uv run pytest tests/sweep/test_probes_allowlist.py -q` passes, including `test_probes_source_holds_no_write_verb_even_as_a_string`.

## Task 6: Check that `kept_at` falls in the dispatch window

Depends on: Task 5

In `src/superclaude/cli/sweep/probes.py` add the window check to the kept-copy reader of Task 5. When `obs.dispatch_started` and `obs.dispatch_ended` are both present, parse the receipt's `kept_at` with `parse_time` and require `obs.dispatch_started <= kept_at <= obs.dispatch_ended + KEPT_AT_SLACK`; otherwise refuse with the reason "kept_at outside the dispatch window". `KEPT_AT_SLACK` is one named `timedelta` constant at module level with a one-line comment. Its value is not given by the source and must not be guessed: set it from the recorded dispatch times in `tests/sweep/fixtures/` (the `captured-worker-show-*.json` files) if those hold a worker_done or admit time to measure the gap against `dispatch.completedAt`, write the figures and the choice in `./artifacts/kept-at-slack.md`, and if the fixtures give no such gap, stop this task as blocked and ask the owner for the value. When `dispatch_ended` or `dispatch_started` is absent the check is skipped, the copy is accepted if every other check holds, and its source row coverage reads `read (kept copy; window check skipped: dispatch_ended absent)` (still no `unscanned` text, so the row stays usable).

Extend `tests/sweep/test_probes_allowlist.py` with: a copy inside the window is accepted; a copy before `dispatch_started` is refused; a copy after `dispatch_ended + KEPT_AT_SLACK` is refused; a row with no `dispatch_ended` is accepted with the skipped-window coverage text.

Acceptance criteria:
- The four window cases above pass, and the accepted-without-window case carries the exact skip text in its source row coverage.
- `./artifacts/kept-at-slack.md` names the evidence for the constant's value (or the plan run stops here as blocked with the question to the owner).

## Phase 3: Classification and report

## Task 7: Attach a kept copy to its row and keep failed, blocked and conflicting copies from finishing

Depends on: Task 5

In `src/superclaude/cli/sweep/classify.py` make three changes. In `_contract_for` (line 663) match a contract whose `kept_dispatch` equals `orca.dispatch` first and return it, before the folder and path logic (a kept copy's path is not named in the brief). In `_rule_finished` (line 359) apply a stricter test to a contract with `kept_dispatch` set: the row finishes only when `contract.worker_status` is `succeeded` or `partial` and the Orca outcome equals `_STATUS_OUTCOME[contract.worker_status]`; a kept `failed` copy and a kept `blocked` copy never give `finished`; the evidence string names it as a kept copy (`parsed kept copy <path>`). Originals keep today's rule unchanged. In `classify` (line 457), when a kept copy's `worker_status` and a settled Orca outcome disagree (including `succeeded` against Orca `failed`, with no commit-refused exemption for a kept copy), add a new note constant `NOTE_KEPT_CONFLICT` (text starting `conflict: kept copy`) and force the row to could not determine with `_force_unknown`, the same way `NOTE_INCONSISTENT` is handled.

Extend `tests/sweep/test_classify.py` (the `contract(...)` helper at line 157 accepts `**kw`, so `kept_dispatch=` can be passed) with: a kept `succeeded` copy with Orca `succeeded` is finished with the kept-copy evidence; kept `partial` with Orca `succeeded` is finished with the partial note; kept `failed` with Orca `failed` is not finished; kept `blocked` is not finished; Orca `failed` with a kept `succeeded` copy gives could not determine and the `NOTE_KEPT_CONFLICT` note; an Orca-settled row with no contract is not finished (Orca's outcome alone proves nothing); an original `failed` contract with Orca `failed` is still finished (no change for originals); two rows in one worktree each attach only their own dispatch's kept copy.

Acceptance criteria:
- Each case above passes in `uv run pytest tests/sweep/test_classify.py -q` and no existing test in that file changes.
- `src/superclaude/cli/sweep/classify.py` has no code path that gives `finished` from the Orca outcome without a parsed contract, other than the existing guard-refused branch.

## Task 8: Show the kept-copy label in both report formats and prove the sweep writes nothing

Depends on: Task 7

Check `src/superclaude/cli/sweep/report.py`: the `Source coverage` section prints `s.coverage` and `s.unscanned` in the text report (lines 305 to 315) and as the JSON keys `coverage` and `unscanned` (lines 915 to 917), and the row evidence prints the Task 7 kept-copy text. Edit `report.py` only if a label or reason from Tasks 5 to 7 is dropped or altered there (for example by `sanitize`); otherwise leave it unchanged and say so in the test docstring.

Extend `tests/sweep/test_report.py` with a case built through `classify_all` that shows, in the text report and in the JSON, the `read (kept copy)` source row, the kept-copy evidence on the finished row, the `kept copy refused:` reason on a refused row, the skipped-window coverage text, and the `NOTE_KEPT_CONFLICT` note on a conflict row. Extend `tests/sweep/test_readonly.py` (snapshot-diff tests that run `superclaude sweep run` through `CliRunner` with `patch_orca` and `patch_git`) with one run that takes the accepted-copy path and one that takes a refused-copy path, each asserting the folder tree and file hashes under the sweep root are identical before and after, apart from the report files the sweep already writes under `.dev/sweeps/`.

Acceptance criteria:
- The report test shows each label or reason above in both the text report and the JSON output.
- Both read-only runs leave `.dev/run-contracts/` byte-identical and create no file outside `.dev/sweeps/`.
- `uv run pytest tests/sweep/ -q` passes.

## Phase 4: The coordinator rule

## Task 9: Add keep-at-admit and the pre-removal gate to the worker contract

Depends on: Task 3

Edit `src/superclaude/core/WORKER-CONTRACT.md`, section "Feature worktree and child worktrees" (the removal bullet at line 292 and the guard bullet at line 293). Change the removal bullet so the order is: admit the result, run `superclaude contract keep --dispatch <dispatch id> --run <run id> --from <absolute path of the contract the coordinator read> --task <task id>`, merge, then run `superclaude contract keep --check --dispatch <dispatch id>`, then remove the child with `orca worktree rm`. Add bullets stating: only the coordinator writes a kept copy (workers write only in their report folder, and the sweep is read-only); keep-at-admit runs only for the Run the coordinator is bound to, so after a restart the coordinator runs `run-use` for the right Run first, and for any other Run nothing is kept at admit; the coordinator never runs `orca worktree rm` before `superclaude contract keep --check` has exited 0 for that dispatch; a kept copy is looked up by dispatch id, never by worktree or Run alone, because several Runs can share one worktree; the source path comes from the brief, never from `reportPath`; the copies sit in the Coordinator checkout's `.dev/run-contracts/`, which is the sweep root only when the sweep runs from that checkout. Leave the existing guard sentence (no removal with unmerged commits, an open PR, uncommitted changes, an unfinished `/sc:implement` ledger, or an unread report) and every Task/Dispatch rule untouched.

In `tests/skills/test_worker_contract.py` add a new `RULE_PHRASES` entry (key such as `contract-keep-before-removal`) whose phrases carry the new rules: `superclaude contract keep --check`, `never runs `orca worktree rm` before`, `only the coordinator writes a kept copy`, `bound to`, `looked up by dispatch id`. `test_contract_states_rule` then covers it.

Acceptance criteria:
- The rendered `WORKER-CONTRACT.md` contains each phrase above and the existing line 293 guard sentence unchanged.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_coordinator_startup_contract.py tests/commands/test_worktrees_command.py -q` passes.
- `grep -n 'src/superclaude' src/superclaude/core/WORKER-CONTRACT.md` shows no new hit from this change.

## Phase 5: Live check

## Task 10: Record the live check on a new Run

Depends on: Task 6, Task 7, Task 9

Run the live check the source requires, with authorized coordinator and worktree operations only (the executor must not fake any step; if Orca or a coordinator session is not available, stop this task as blocked and report which step could not run). On a Run created after Tasks 1 to 9, admit a worker through the coordinator (which runs `superclaude contract keep` at admit), confirm `superclaude contract keep --check --dispatch <id>` exits 0, then remove that worker's worktree with the authorized `orca worktree rm`, then run `superclaude sweep run` from the Coordinator checkout. Write `./artifacts/live-check.md` with: the Run id and dispatch id; the exit codes of keep and `--check`; the sweep rows for that worker (showing finished with the kept-copy label); the kept copy's `kept_at` next to Orca's `dispatch_started` and `dispatch_ended` for that dispatch (this is the measurement of the window and slack risk); a statement that the sweep wrote no file under `.dev/run-contracts/`; and that the 194 contracts already lost on the earlier Run stay unrecovered. If the measured gap contradicts the `KEPT_AT_SLACK` value of Task 6, state it and stop for an owner decision instead of silently changing the value.

Acceptance criteria:
- `./artifacts/live-check.md` exists with each field above filled from real command output.
- It shows a removed worker's row as finished, labelled as a kept copy, on the new Run.
- It records the dispatch times and states whether `KEPT_AT_SLACK` held.
