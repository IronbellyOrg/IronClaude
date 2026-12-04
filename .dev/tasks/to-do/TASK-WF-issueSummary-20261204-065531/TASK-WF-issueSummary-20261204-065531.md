---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261204-065531
version: "1"
priority: Medium
created_date: "2026-12-04"
---

# Keep each worker's return contract before its worktree is removed (superclaude contract keep, issue 954, revised after review)

Source: ./source.md
Goal: A coordinator can run `superclaude contract keep` at admit to copy a worker's `return-contract.yaml` and a receipt into `.dev/run-contracts/<dispatch id>/`, `superclaude contract keep --check` passes before the worktree is removed, and `superclaude sweep run` reads that kept copy by dispatch id, after strict trust checks, when the original is gone with its worktree. Orca's outcome alone never finishes a row. This revision fixes the six Blocking and the Medium findings listed in `./source.md` under "Revision 1".

## Constraints

- Scope is the six items of the source: the `contract keep` command with its receipt, the `--check` gate, the ignore rule, the sweep fallback with its trust checks, the coordinator rule text, and the live check on a new Run. Not in scope: recovering the 194 contracts already lost on the measured Run (those rows stay "could not determine"), and reading removed worktrees' transcripts as a second proof.
- Route: this plan was built through `/sc:workflow` from the issue summary. The summary's own route line names `/sc:design`, and the saved issue names `/sc:workflow`; no design document exists, so every design choice is stated inside a task, and the owner decisions below are listed for confirmation.
- Reading of "the sweep writes no file": the sweep writes no file except the reports it already publishes under `.dev/sweeps/` (the report, its JSON pair, `latest.json` and the history trim), and the new fallback writes nothing. The issue's acceptance wording is literally unmeetable by any sweep run, so this is the plan's reading and is flagged for the owner.
- The sweep stays read-only apart from that publication. New string constants in `src/superclaude/cli/sweep/probes.py` must not equal any verb in `FORBIDDEN_VERBS` of `tests/sweep/test_probes_allowlist.py` (the test `test_probes_source_holds_no_write_verb_even_as_a_string` checks every string constant of the file).
- Only the coordinator writes a kept copy. The key is the dispatch id taken from Orca, never from the contract file; the Run id is also taken from Orca. No kept copy is ever written under `.dev/issues/` or `.dev/tasks/`; files a plan task writes under its own `./artifacts/` folder are plan artifacts and are not kept copies.
- Existing behaviour stays: `probes._read_contracts` keeps its positional signature (tests call it as `_read_contracts(rows, (root,), now, sources[, budget])`); a worktree-gone contract with no kept-copy folder still yields the source row `unscanned: worktree removed: contract gone`; a live original always wins over a copy; the guard-refused rule of `_rule_finished` is unchanged.
- New text in `src/superclaude/core/WORKER-CONTRACT.md` names the installed CLI (`superclaude contract keep`) and no `src/superclaude/...` path, because that file is installed into other projects. The sentence at line 292 and the guard sentence at line 293 stay byte-identical.
- Files under `.claude/` are generated copies and are never edited; edit only under `src/superclaude/`, `tests/`, `docs/memory/` if a skill writes there, and the repository root file `.gitignore`.
- Decisions this plan makes and flags for the owner: the slack between `dispatch_ended` and `kept_at` (Task 6 stops blocked until the owner states it); the reading of "writes no file" above; a kept `partial` copy with an Orca outcome of `partial` is treated as a conflict (the source is silent, Task 7); a child that was never admitted, or a discarded experiment, has no kept copy and is exempt from keep and `--check` (Task 9); and a second Orca Run for the live check, which the executor never creates and only the owner decides in chat (Task 10; src/superclaude/core/WORKER-CONTRACT.md lines 95 to 99 allow one Run per project, B2).

## Phase 1: The keep command and its shared names

## Task 1: Add the shared names, the kept-copy marker and the shared status helper

Edit `src/superclaude/cli/sweep/models.py` (the stdlib-only module that holds `CONTRACT_FILE` and `WC4_KEYS`, so the writer and the reader cannot drift): add the constants `RUN_CONTRACTS_DIR = ".dev/run-contracts"`, `RECEIPT_FILE = "receipt.yaml"` and `RECEIPT_KEYS`, the tuple `("dispatch_id", "run_id", "task_id", "source_path", "sha256", "source_mtime_ns", "kept_at", "admitted_status")`; add one field with a default as the last field of the frozen dataclass `ContractRecord`: `kept_dispatch: str | None = None`, the dispatch id a kept copy was read for, None for an original.

Edit `src/superclaude/cli/sweep/probes.py`: next to `_yaml_top` (line 824) add the public helper `contract_status(text: str) -> str | None`. It returns the stripped `worker_status` only when `_yaml_top(text)` is a mapping and `worker_status` is a non-empty string, and None for invalid YAML, a non-mapping, a missing, empty or non-string status. It never raises. Both the writer (Task 2) and the reader (Task 5) use this one helper, so they cannot disagree about what a usable status is. Leave `_contract_from_text` unchanged.

Dependents that must keep working unchanged: `_contract_from_text` in probes.py; `_contract_for`, `_rule_finished`, `_blocked_contract`, `_health`, `_result`, `policy_of` and `contract_problems` in `src/superclaude/cli/sweep/classify.py`; the contract read at `src/superclaude/cli/sweep/report.py` line 179; the `ContractRecord(...)` constructions in `tests/sweep/test_report.py` and the `contract(...)` helper at `tests/sweep/test_classify.py` line 157.

Add tests for `contract_status` to `tests/sweep/test_probes_allowlist.py`: valid mapping with a padded status returns the stripped string; invalid YAML, a list document, a scalar document, a missing key, an empty string and a non-string status each return None.

Acceptance criteria:
- `models.RUN_CONTRACTS_DIR`, `models.RECEIPT_FILE` and `models.RECEIPT_KEYS` exist with the values above, and `ContractRecord(Path("x"), "succeeded").kept_dispatch is None`.
- `probes.contract_status` returns the stripped status for a usable contract and None in each of the six listed cases.
- `uv run pytest tests/sweep/ -q` passes with no edit to any existing test, which shows every dependent above still constructs and reads `ContractRecord`; `models.py` still imports only the standard library and `.scope`.

## Task 2: Add the `contract` group and the `keep` writer

Depends on: Task 1

Create `src/superclaude/cli/contract.py` with a click group `contract_group` (name `contract`) and the command `keep` taking `--dispatch <id>`, `--run <id>`, `--from <absolute path>`, `--root <path>` and `--task <id>` (optional, the receipt's `task_id`; the issue lists `task_id` in the receipt but gives the command no flag for it, so this option is an assumption to confirm in review, and a missing value is written as null). Reuse, do not rewrite: `_check_root` from `superclaude.cli.sweep.commands` for `--root`; `RUN_ID_RE`, `DISPATCH_ID_RE`, `CONTRACT_LIMIT` and `contract_status` from `superclaude.cli.sweep.probes`; the constants of Task 1. `--root` defaults to the checkout found by walking up from the current folder, which stops at the first `.git` and so stops inside a child worktree (its `.git` is a file): the documented coordinator command always passes `--root`, and every run prints one first output line `root: <resolved root>` so a wrong root is visible.

Write mode refuses (non-zero exit, one plain reason line, nothing written) when `--dispatch` or `--run` does not fullmatch its regex, `--from` is not absolute, is a symlink (checked with `lstat`, not resolved), is not a regular file, is not named `return-contract.yaml`, exceeds `CONTRACT_LIMIT`, or `contract_status(text)` is None (invalid YAML, a non-mapping, or no usable `worker_status`). Otherwise read the bytes once and create `<root>/.dev/run-contracts/<dispatch>/` (mode 0700). Write `return-contract.yaml` as an exact byte copy through a temporary name and `os.replace`; then write `receipt.yaml` last, the same way, with `yaml.safe_dump` of one mapping whose keys are exactly `RECEIPT_KEYS`: `dispatch_id`, `run_id` and `task_id` from the options (task_id null when absent), `source_path` the `--from` value normalized with `os.path.normpath` and not resolved (so it keeps the spelling of the absolute path the coordinator passed, which Task 9 builds from the brief), `sha256` of the bytes, `source_mtime_ns` an integer from the stat of the original, `kept_at` the current UTC time as a quoted ISO 8601 string ending in Z (for example 2026-12-04T05:40:03Z), `admitted_status` the helper's status. A rerun with identical bytes succeeds and changes nothing when the receipt is present and complete, and writes the missing or incomplete receipt when only the copy exists (a stop between the two writes is repaired by running keep again). A rerun with different bytes for an existing dispatch folder fails and leaves the earlier copy untouched. Never read `reportPath` or any identity field claimed inside the contract.

Add `tests/cli/test_contract_keep.py` (new) with CliRunner tests on `contract_group`: exact byte copy and every receipt field; the receipt loads with `yaml.safe_load` with `kept_at` a string and `source_mtime_ns` an int; the first output line names the root; default root found from a sub-folder; repeat with the same bytes; repeat with different bytes; repair of a copy that has no receipt; one refusal per validation above (bad dispatch id, bad run id, relative path, symlink source, wrong file name, oversize, invalid YAML, a list document, missing `worker_status`).

Acceptance criteria:
- `contract keep --root <root> --dispatch ctx_000000000001 --run run_000000000001 --from <abs path>` creates `.dev/run-contracts/ctx_000000000001/return-contract.yaml` identical byte for byte to the source and a `receipt.yaml` holding exactly the eight keys, and prints `root: <root>` first.
- Each refusal case exits non-zero with its own message and writes no file; the repeat and repair cases behave as described.
- `uv run pytest tests/cli/test_contract_keep.py -q` passes.

## Task 3: Add the `--check` gate to `contract keep`

Depends on: Task 2

In `src/superclaude/cli/contract.py` add the flag `--check` to `keep`. With `--check` the command takes `--dispatch` (required) and `--root`, prints `root: <resolved root>` first, treats `--run`, `--from` and `--task` as a usage error when given, and writes nothing. `--dispatch` must fullmatch `DISPATCH_ID_RE` before any path is built, else a usage error (so a value such as `..` never reaches the file system). It exits non-zero, with one fixed-word reason line each, when: the kept folder is missing or is a symlink or not a folder; `return-contract.yaml` or `receipt.yaml` is missing, a symlink or not a regular file; the receipt is not a mapping or lacks a key of `RECEIPT_KEYS`; the receipt's `dispatch_id` differs from `--dispatch`; the copy's sha256 differs from the receipt's `sha256`; the original at the receipt's `source_path` is missing; or the original's sha256 differs from the receipt's `sha256` (the original changed after admit). It prints one `ok` line and exits 0 only when all hold. The reasons are fixed words, never text copied from the files. `--check` cannot test the Orca-side checks (the run id match, that `source_path` is named in the brief, the window), so a pass is necessary and not sufficient for the sweep to accept the copy; Task 9 says so in the rule text.

Extend `tests/cli/test_contract_keep.py` with `--check` tests: pass after a keep; fail on a missing folder, a missing copy, a missing receipt, a symlinked copy, a symlinked kept folder, a regular file at the kept-folder path, a symlinked `receipt.yaml`, a receipt with a missing key, a receipt naming another dispatch, a changed copy byte, a changed original byte, a missing original; usage errors for `--run` with `--check` and for a bad dispatch id such as `..`; and proof that `--check` leaves the folder unchanged (same listing and hashes before and after).

Acceptance criteria:
- `superclaude contract keep --check --root <root> --dispatch <id>` exits 0 right after a successful keep and exits non-zero in each failure case above, each with a distinct reason line.
- The new `--check` tests pass with `uv run pytest tests/cli/test_contract_keep.py -q`.

## Task 4: Register the group on the main CLI and ignore the kept-copy folder

Depends on: Task 3

In `src/superclaude/cli/main.py` register the group after the `sweep` registration (lines 585 to 587), with the same deferred-import form and `# noqa: E402,I001` comment the neighbouring registrations use: `from superclaude.cli.contract import contract_group` then `main.add_command(contract_group, name="contract")`. In `.gitignore`, directly after the `.dev/sweeps/` rule (line 256), add a comment saying the kept return contracts are operator-local copies that are never tracked, then the rule `.dev/run-contracts/`. Do not touch any rule about `.dev/tasks/`.

Extend `tests/cli/test_contract_keep.py` with a registration test in the style of `tests/cli/test_issue_pipeline_registered.py` (`"contract" in main.commands`; `main contract keep --help` exits 0 and names `--check` and `--root`), and a `.gitignore` test that reads the file, skips comment lines and lines that start with `!` (lines 83 to 85 mention `.dev/tasks` as a comment and negations), asserts the exact line `.dev/run-contracts/` is present, and asserts that no remaining line ignores `.dev/tasks`.

Acceptance criteria:
- `uv run superclaude contract keep --help` lists `--dispatch`, `--run`, `--from`, `--root`, `--task` and `--check`.
- `git check-ignore .dev/run-contracts/ctx_000000000001/receipt.yaml` reports the new rule, and `git check-ignore .dev/tasks/x/x.md` reports nothing.
- `uv run pytest tests/cli/ -q` passes, including the existing registration tests.

## Phase 2: The read-only sweep fallback

## Task 5: Read a kept copy in the sweep, with the trust checks

Depends on: Task 2

In `src/superclaude/cli/sweep/probes.py` add the kept-copy reader and call it from `_read_contracts` (line 2015) when the original is gone. Add an optional keyword parameter `root: Path | None = None` after `budget` (keep the positional signature) and pass `root.resolve()` from `collect` at line 1901. When `root` is None the fallback does not run.

Per Orca row: if any candidate path from `_contract_candidates(obs)` produced a record, use it, append its rows exactly as today, and never look for a copy (an existing original wins). Otherwise, only when a candidate's reason is `WORKTREE_GONE_REASON`, `root` is given and `<root>/.dev/run-contracts/<obs.dispatch>/` exists, run the kept-copy reader; if the folder does not exist, behave exactly as today (the `unscanned: worktree removed: contract gone` row is appended once). The ids used are `obs.dispatch` and `obs.run`, both from Orca; nothing from the contract file is an id. For such a row, collect the row's candidate source rows in a local list first and decide at the end: when a copy is accepted, the dispatch's source rows are exactly one `contract <dispatch>` row with coverage `read (kept copy)` and no `unscanned` text, and every other unscanned candidate row of that dispatch (the worktree-gone row, an outside-root row, a not-readable row) is dropped, because `_source_flags` in `src/superclaude/cli/sweep/classify.py` (lines 930 to 934) would otherwise force could not determine; when a copy is refused, the dispatch's rows are exactly one `contract <dispatch>` row, coverage `unscanned`, with the refusal reason, and the worktree-gone row is not appended.

A copy is accepted only when every check holds; each refusal is its own fixed constant with the prefix `kept copy refused:` and none contains text copied from a file: the dispatch id fullmatches `DISPATCH_ID_RE`; the folder is a real directory (`lstat`, not a symlink) that resolves inside `root` (`_inside`), else "outside root"; `return-contract.yaml` and `receipt.yaml` are regular files and not symlinks, else "not a regular file" or "symlink"; both are at most `CONTRACT_LIMIT`; the receipt loads as a mapping holding every key of `RECEIPT_KEYS` with the right types (strings for the ids, hash, path and status, an int for `source_mtime_ns`, a string or None for `task_id`), else "receipt not readable"; `kept_at` is a string that `parse_time` accepts, else "kept_at is not a time"; the sha256 of the copy equals the receipt's `sha256` ("hash mismatch"); the receipt's `dispatch_id` equals `obs.dispatch` ("dispatch id mismatch", which also refuses a prior dispatch's copy placed in this folder) and its `run_id` equals `obs.run` ("run id mismatch"); `os.path.normpath` of the receipt's `source_path` equals `os.path.normpath` of one of `_contract_candidates(obs)` ("source path not named in the brief"); `contract_status(text)` of the copy is not None ("copy has no usable worker_status") and equals the receipt's `admitted_status` ("status differs from admitted status"). An accepted copy is returned as the `ContractRecord` built by `_contract_from_text` with `kept_dispatch=obs.dispatch` and with `mtime` set from the receipt's `source_mtime_ns` as an aware UTC time (the original file's time, not the keep time, so the wait age of a blocked contract in `report.py` lines 177 to 187 is not wrong). Reads go through `_stable` and the existing bounded readers. The reader catches `ReadFailed`, `OSError`, `ValueError`, `OverflowError` and `TypeError` and turns each into the refusal "kept copy refused: not readable"; it never raises and writes nothing.

Extend `tests/sweep/test_probes_allowlist.py` (next to the tests at lines 2540 to 2570, using the `sweep_root` fixture and `_read` helper style): a valid copy with the original gone returns a record with `kept_dispatch` set, the one `read (kept copy)` row, and `mtime` equal to the receipt's `source_mtime_ns`; one test per refusal (one changed byte, wrong dispatch id, wrong run id, a prior dispatch's copy under this dispatch's folder, `source_path` not named by the brief, a symlinked copy, a symlinked folder, a folder outside the root, invalid YAML, a list document, a missing status, a status that differs from `admitted_status`, a non-string `kept_at`, an oversize copy); a change between two reads that makes `_stable` raise `ReadFailed` gives the refusal and no exception; an accepted copy leaves no other unscanned row for its dispatch even when a second candidate path is outside the root; a live original beside a copy returns the original and no kept-copy row; two Runs sharing one worktree path each look up only their own dispatch's folder; a keep-then-read round trip using the writer of Task 2 is accepted; and the existing no-copy test `test_a_contract_in_a_removed_worktree_says_the_worktree_is_gone` passes unchanged.

Acceptance criteria:
- With a valid copy and the original's worktree gone, `_read_contracts(..., root=root)` returns one record with `kept_dispatch == obs.dispatch` and exactly one source row for that dispatch, with coverage `read (kept copy)` (except for a row with no `dispatch_ended` or no `dispatch_started`, which carries the Task 6 text instead; B1), and no `unscanned` row for that dispatch.
- Every refusal above returns no record and exactly one source row with its own distinct `kept copy refused:` reason; none of them raises.
- An existing original returns its record and no kept-copy row, and the existing no-copy test passes unchanged.
- `uv run pytest tests/sweep/test_probes_allowlist.py -q` passes, including `test_probes_source_holds_no_write_verb_even_as_a_string`.

## Task 6: Check that `kept_at` falls in the dispatch window

Depends on: Task 5

This task needs a value that neither the source nor the repository gives: the slack between Orca's `dispatch_ended` and a copy's `kept_at`. `keep` runs at admit, after the worker's own report, so `kept_at` is later than `dispatch_ended` by however long the coordinator took to admit. The only times in `tests/sweep/fixtures` are a worker report time within 1 ms of `dispatch.completedAt` (`captured-task-list.json` lines 38 and 40, `captured-worker-show-3.json` line 27); that is not an admit time, and a slack taken from it would refuse every real copy. So the slack is measured only from a recorded coordinator admit time, or stated by the owner. If `./artifacts/kept-at-slack.md` does not exist and hold the duration with its evidence, stop this task as blocked and ask the owner one question: "how long after `dispatch_ended` may a coordinator admit and keep a contract?" Do not derive the value from fixtures.

With that value as the module constant `KEPT_AT_SLACK` (a `timedelta`, with a one-line comment naming the evidence file), add the window check to the kept-copy reader of Task 5, after the receipt checks. Rules: when `obs.dispatch_ended` is absent, skip the check, accept the copy if every other check holds, and set the row's coverage text to `read (kept copy; window check skipped: dispatch_ended absent)` (still no `unscanned` text); when both `obs.dispatch_started` and `obs.dispatch_ended` are present, require `obs.dispatch_started <= kept_at <= obs.dispatch_ended + KEPT_AT_SLACK`; when `obs.dispatch_ended` is present and `obs.dispatch_started` is absent, require `kept_at <= obs.dispatch_ended + KEPT_AT_SLACK` and use the coverage text `read (kept copy; window start unknown)`. A copy outside the window is refused with the reason "kept_at outside the dispatch window". This task also updates the Task 5 and Task 8 tests that build an Orca row with no `dispatch_ended`, so that each either gives the row dispatch times inside the window or expects the Task 6 skip text (B1).

Extend `tests/sweep/test_probes_allowlist.py` with: a copy inside the window is accepted; a copy before `dispatch_started` is refused; a copy after `dispatch_ended + KEPT_AT_SLACK` is refused; a row with no `dispatch_ended` is accepted with the exact skip text; a row with `dispatch_ended` and no `dispatch_started` is accepted when `kept_at <= dispatch_ended + KEPT_AT_SLACK`, refused after it, and never carries the text "dispatch_ended absent".

Acceptance criteria:
- `./artifacts/kept-at-slack.md` names the slack value and its evidence (an admit time or the owner's statement); without it the task stops blocked with the question above.
- The five window cases pass, and each skip or unknown-start case carries its exact coverage text.
- `uv run pytest tests/sweep/test_probes_allowlist.py -q` passes.

## Phase 3: Classification and report

## Task 7: Attach a kept copy to its own row only, and keep failed, blocked and conflicting copies from finishing

Depends on: Task 5

In `src/superclaude/cli/sweep/classify.py` make four changes. In `_contract_for` (line 663) first return the contract whose `kept_dispatch` equals `orca.dispatch`, if any; in the rest of the function (the `named` match by folder, path or text, and the final `under` fallback) ignore every contract that has `kept_dispatch` set, so a kept copy of another dispatch can never be attached through a worktree or a path, and a kept copy cannot add to `len(under)` of a row that has its own original. In `_rule_finished` (line 359), for a contract with `kept_dispatch` set require `contract.kept_dispatch == orca.dispatch`, a `worker_status` of `succeeded` or `partial`, and an Orca outcome equal to `_STATUS_OUTCOME[contract.worker_status]` (so Orca `failed` with a `succeeded` copy, and Orca `partial` with any kept copy, are not finished); a kept `failed` or `blocked` copy never gives `finished`; the evidence string says `parsed kept copy <path>`. The first branch of `_rule_finished` (a guard-refused Orca body, lines 361 to 365) is unchanged: it finishes a row before the contract is read and its evidence names the guard rule. A guard-refused row has no contract, so no kept copy is read for it (src/superclaude/core/WORKER-CONTRACT.md line 327; B3). In `classify` (line 457), when a kept copy disagrees with a settled Orca outcome add the new note constant `NOTE_KEPT_CONFLICT` (text starting `conflict: kept copy`) and force the row to could not determine with `_force_unknown`, as `NOTE_INCONSISTENT` is handled; no commit-refused exemption applies to a kept copy (stricter than `contract_problems` for originals, flagged for the owner), and a kept `partial` copy with Orca `partial` is treated as such a conflict because the source is silent on it. Originals keep today's rules unchanged.

Extend `tests/sweep/test_classify.py` (its `contract(...)` helper at line 157 passes `**kw`, so `kept_dispatch=` can be passed): a kept `succeeded` copy with Orca `succeeded` is finished with the kept-copy evidence; kept `partial` with Orca `succeeded` is finished with the partial note; kept `partial` with Orca `partial` is a conflict row; kept `failed` with Orca `failed` is not finished; kept `blocked` is not finished; Orca `failed` with a kept `succeeded` copy is could not determine with `NOTE_KEPT_CONFLICT`; an Orca-settled row with no contract is not finished; an original `failed` contract with Orca `failed` is still finished; two rows in one worktree each attach only their own dispatch's kept copy; a row whose worktree is the sweep root and that has no copy of its own attaches none of the other dispatches' copies and keeps its own original; a guard-refused row with no contract is finished by the guard rule and no kept copy is read for it; a kept `blocked` copy with Orca outcome `failed` is classified `blocked_contract` (waiting) by rule 1 and is not finished (B3, NB-1); a kept `blocked` copy with Orca outcome `succeeded` is could not determine with `NOTE_KEPT_CONFLICT` (NB-1).

Acceptance criteria:
- Each case above passes in `uv run pytest tests/sweep/test_classify.py -q` and no existing test in that file changes.
- No kept copy can be attached to a row of another dispatch through `_contract_for`, and `_rule_finished` has no path that gives `finished` from a kept copy whose dispatch differs from the row's.
- `src/superclaude/cli/sweep/classify.py` has no code path that gives `finished` from the Orca outcome without a parsed contract, other than the existing guard-refused branch.

## Task 8: Show the kept-copy label in both report formats and prove the sweep adds no write

Depends on: Task 6, Task 7

Check `src/superclaude/cli/sweep/report.py`: the `Source coverage` section prints `s.coverage` and `s.unscanned` in the text report (lines 305 to 319) and as the JSON keys `coverage` and `unscanned` (lines 915 to 917), and the row evidence prints the Task 7 kept-copy text. Edit `report.py` only if a label or reason from Tasks 5 to 7 is dropped or altered there (for example by `sanitize`); otherwise leave it unchanged and say so in the test docstring.

Extend `tests/sweep/test_report.py` with a case built through `classify_all` that shows, in the text report and in the JSON, the `read (kept copy)` source row, the kept-copy evidence on the finished row, a `kept copy refused:` reason on a refused row, both window coverage texts of Task 6, and the `NOTE_KEPT_CONFLICT` note on a conflict row. Extend `tests/sweep/test_readonly.py` (snapshot-diff tests that run `superclaude sweep run` through `CliRunner` with `patch_orca` and `patch_git`, fixtures in `tests/sweep/conftest.py`) with one run that takes the accepted-copy path, built with the Task 2 writer, and one that takes a refused-copy path, each asserting that `.dev/run-contracts/` is byte-identical before and after and that no file is created outside `.dev/sweeps/` (the reports the sweep already publishes there are the only writes, which is the reading of "writes no file" stated in the Constraints).

Acceptance criteria:
- The report test shows each label or reason above in both the text report and the JSON output.
- Both read-only runs leave every file under `.dev/run-contracts/` byte-identical and create no file outside `.dev/sweeps/`.
- `uv run pytest tests/sweep/ -q` passes.

## Phase 4: The coordinator rule

## Task 9: Add keep-at-admit and the pre-removal gate to the worker contract

Depends on: Task 4

Edit `src/superclaude/core/WORKER-CONTRACT.md`, section "Feature worktree and child worktrees". Leave the removal sentence at line 292 and the guard sentence at line 293 byte-identical (the test `tests/skills/test_worker_contract.py` pins words of both: the rule entry `worktrees` at lines 488 to 497 requires "the coordinator merges the child branch into the feature branch, then removes the child" and "It never removes a worktree or branch that holds unmerged commits"). Insert new bullets directly after line 293 stating: only the coordinator writes a kept copy (workers write only in their report folder, and the sweep is read-only); at admit, for the Run the coordinator is bound to, it runs `superclaude contract keep --root <Coordinator checkout> --dispatch <dispatch id> --run <run id> --from <absolute contract path: the contract file path the brief names, or the brief's report folder joined with `return-contract.yaml`, a relative path or folder being resolved against the worker's worktree path> --task <task id>`, and after a restart it runs `run-use` for the right Run first, because for any other Run nothing is kept at admit; before the removal named at line 292 it never runs `orca worktree rm` until `superclaude contract keep --check --root <Coordinator checkout> --dispatch <dispatch id>` has exited 0 for that dispatch, and it confirms that the printed `root:` line is the checkout the sweep runs from; a passing `--check` is necessary and not sufficient, because it cannot test the run id, the brief-named source path or the dispatch window, which only the sweep tests; a child that was never admitted, or a discarded experiment, has no kept copy and is exempt from keep and `--check`; a kept copy is looked up by dispatch id, never by worktree or Run alone, because several Runs can share one worktree, and its source path comes from the brief, never from `reportPath`; the copies sit in the Coordinator checkout's `.dev/run-contracts/`, are untracked, and count only when the sweep runs from that checkout, and they go with that checkout if it is retired.

In `tests/skills/test_worker_contract.py` add a new `RULE_PHRASES` entry, key `contract-keep`, shape `(None, [phrases])`, whose phrases carry the new rules and occur nowhere else in the file: `superclaude contract keep --check`, `necessary and not sufficient`, `only the coordinator writes a kept copy`, `is exempt from keep and `--check``, `looked up by dispatch id`, `absolute contract path`. Add one test that asserts each of those phrases occurs exactly once in `WORKER-CONTRACT.md` (so a phrase that already exists elsewhere, such as "bound to", which is in the file at lines 93, 367 and 438, can never stand in for the new rule), and that the existing `worktrees` entry still passes.

Dependents that read the file: `tests/skills/test_coordinator_startup_contract.py` and `tests/commands/test_worktrees_command.py`.

Acceptance criteria:
- Lines 292 and 293 of `WORKER-CONTRACT.md` are unchanged and the new bullets follow them; `grep -n 'src/superclaude' src/superclaude/core/WORKER-CONTRACT.md` shows no new hit from this change.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_coordinator_startup_contract.py tests/commands/test_worktrees_command.py -q` passes, including the new `contract-keep` entry and the exactly-once test.

## Phase 5: Live check

## Task 10: Record the live check on a new Run

Depends on: Task 4, Task 6, Task 7, Task 8, Task 9

Run the live check the source requires, with authorized coordinator and worktree operations only (the executor must not fake any step; if Orca or a coordinator session is not available, stop this task as blocked and report which step could not run). The executor never creates a new Run; if the owner wants one, stop this task as blocked until the owner decides in chat (B2). On the Run the coordinator is bound to (B2), admit a worker through the coordinator in a dispatch made after Tasks 1 to 9 (which runs `superclaude contract keep` at admit with `--root` set), confirm `superclaude contract keep --check` exits 0, record the coordinator's admit time, remove that worker's worktree with the authorized `orca worktree rm`, then run `superclaude sweep run` from the Coordinator checkout. Write `./artifacts/live-check.md` with: the Run id and dispatch id; the exit codes of keep and `--check` and the printed root; the sweep rows for that worker; the kept copy's `kept_at` next to Orca's `dispatch_started`, `dispatch_ended` and the recorded admit time (the measurement behind the Task 6 slack); a statement that the sweep wrote no file under `.dev/run-contracts/` and none outside `.dev/sweeps/`; and that the 194 contracts already lost on the earlier Run stay unrecovered. If the removed worker's row is not finished (for example because Orca no longer reports a settled outcome after removal), record exactly what the sweep printed, mark this task blocked and do not report a pass. If the measured admit delay contradicts the `KEPT_AT_SLACK` of Task 6, state it and stop for an owner decision instead of changing the value.

Acceptance criteria:
- `./artifacts/live-check.md` exists with each field above filled from real command output.
- It shows a removed worker's row as finished, labelled as a kept copy, on the bound Run for a dispatch admitted after Tasks 1 to 9 (B2), or it records the blocked outcome with the sweep's own output.
- It records the dispatch times and the admit time and states whether `KEPT_AT_SLACK` held.
