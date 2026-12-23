---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1332RunTheE-20261222-190558
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Run the paid relay suite once at default caps and record the C1, C2, C4, C5 and C6 outcomes

Source: ./source.md
Goal: One live run of the existing paid relay suite on proven current integration at its default limits, its raw evidence kept outside the package, a one-sentence docstring statement that the suite proves delivery, a free-test result that is not passed off as live proof, and one results record that says for each of C1, C2, C4, C5 and C6 whether it passed, failed, was skipped or errored.

## Constraints

- No product code, harness, sweep or assertion is edited, and the pass rule in `tests/paid/test_terminal_asks_real.py` (the relay message the coordinator received plus a delivered ledger row, checked by `delivered_within_limit`) is left as it is. The only edit this plan allows is one docstring sentence in that file (Task 3), made after the paid run so the run stays on unchanged code.
- The paid suite is started exactly once, and by the coordinator, not by the session that executes this plan: the worker contract (`~/.claude/WORKER-CONTRACT.md`, rule WC-9) reserves every paid external run for the coordinator, and a live run named in an approved plan needs no separate cost go. After a harness error, a failed case, an errored case, a stop rule or a skip, no second paid run is made and nothing is fixed: the result is recorded and the plan goes on with the recording tasks.
- A default-cap run means that none of seven inherited variables reaches it: the five limit overrides (`IRONCLAUDE_PAID_CAP_USD`, `IRONCLAUDE_PAID_CAP_CALLS`, `IRONCLAUDE_PAID_ADMIT_USD`, `IRONCLAUDE_PAID_ADMIT_CALLS`, `IRONCLAUDE_PAID_MAX_FAILED_CASES`, read by `limit()` in `tests/paid/budget.py`) and the two earlier-spend variables (`IRONCLAUDE_PAID_SPENT_USD`, `IRONCLAUDE_PAID_SPENT_CALLS`, read in `Suite.check_budget` in `tests/paid/harness.py`). Then the defaults of 25 USD, 600 calls, admission at 22 USD and 540 calls, and two failed cases apply.
- Raw run evidence (session transcripts, screens, relay bodies) is written to the git-ignored folder `.dev/eval-runs/issue-1332-paid-run/`, outside the always-staged package, and is never staged. Only files that passed the secret scan of Task 5 are copied into the package. Tokens, passwords and keys are never written into a package file.
- A skipped case, including one skipped with `OPEN BLOCKER`, and an errored case are never reported as a pass, and a green free-test run with the paid cases skipped is never reported as live proof.
- Case C5 tests the retired automation path (`tests/paid/test_terminal_asks_real.py`, test `test_c5_real_automation_with_coordinator_busy`), not the production engine's asks module in `src/superclaude/cli/asks/module.py`, and a pass of the mailbox witnesses does not show that a person saw the question; the results record says both.
- The harness's sync step (`make sync-dev`, called from `tests/paid/overlay.py`) writes git-ignored files under `.claude/`, and the harness writes sweep reports under the git-ignored `.dev/sweeps/`; none of those files is staged or committed.

## Phase 1: Prove the starting state

## Task 1: Write the run-input record for current integration

Create the folder `.dev/eval-runs/issue-1332-paid-run/` if it is absent, and write `./artifacts/t1-run-inputs.md`. Run `git fetch origin`, then record the output of `git rev-parse HEAD`, `git rev-parse origin/integration`, `git rev-list --count HEAD..origin/integration` (0 means this checkout holds every commit of `origin/integration`), `git diff --stat origin/integration -- src tests` and `git status --short -- src tests`, and the number of entries in `.dev/eval-runs/issue-1332-paid-run/`. The base ref of the scratch worktree is `BASE_REF = "origin/integration"` in `tests/paid/harness.py`, and `changed_files()` in `tests/paid/overlay.py` copies only the difference from the merge-base on top of it, so a checkout behind `origin/integration`, or one with source or test changes, is not a run on current integration. Record which of the seven variables named in Constraints are set in the environment (the command of Task 2 removes them) and the output of `command -v superclaude uv make`.

The first line of the record is `ready` only when the rev-list count is 0, both difference outputs are empty and `.dev/eval-runs/issue-1332-paid-run/` is empty; otherwise it is `blocked: <reason>`, and then Task 2 writes only the `not run` file, Tasks 3 and 4 do not start, and Task 5 writes the not-run record.

Acceptance criteria:
- `./artifacts/t1-run-inputs.md` exists and holds the three commit outputs, the two difference outputs, the evidence-folder entry count, the list of the seven variables found and the `command -v` result.
- The first line is `ready` or `blocked: <reason>` and agrees with those outputs.
- `.dev/eval-runs/issue-1332-paid-run/` exists and is empty when the first line is `ready`.
- No file outside `./artifacts/` and `.dev/eval-runs/issue-1332-paid-run/` changed.

## Phase 2: Run the paid suite

## Task 2: Hand the single paid run to the coordinator and collect its evidence

Depends on: Task 1

Covers: REQ-1332001

The session that executes this plan starts no paid run (Constraints). This task writes `./artifacts/t2-run-command.md` for the coordinator, who runs it once from this checkout's root. The file asks the coordinator to start the log `./artifacts/t2-paid-run.log` with the date, `git rev-parse HEAD`, `git rev-parse origin/integration`, `git rev-list --count HEAD..origin/integration`, `git diff --stat origin/integration -- src tests`, the entry count of `.dev/eval-runs/issue-1332-paid-run/` (it must be 0) and the output of `command -v orca-ide claude` (the launchers the harness calls, `tests/paid/harness.py`), and to stop without running when the count is not 0, the rev-list count is not 0 or a difference is not empty. The command then is one line joined with `;` (bash only: the `echo "exit status: ${PIPESTATUS[0]}"` must follow the pipeline in the same command list), with the two absolute paths filled in. The coordinator starts it detached (in the background, appending to the log), because the cases wait several minutes each and a foreground tool call with a time limit could kill the single run:

`env -u IRONCLAUDE_PAID_CAP_USD -u IRONCLAUDE_PAID_CAP_CALLS -u IRONCLAUDE_PAID_ADMIT_USD -u IRONCLAUDE_PAID_ADMIT_CALLS -u IRONCLAUDE_PAID_MAX_FAILED_CASES -u IRONCLAUDE_PAID_SPENT_USD -u IRONCLAUDE_PAID_SPENT_CALLS IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE=<absolute path of .dev/eval-runs/issue-1332-paid-run> uv run pytest tests/paid --paid-run -v -p no:cacheprovider 2>&1 | tee -a <absolute path of ./artifacts/t2-paid-run.log>; echo "exit status: ${PIPESTATUS[0]}" >> <the same log>`.

`IRONCLAUDE_PAID_EVIDENCE` is read by the `suite` fixture in `tests/paid/test_terminal_asks_real.py`; it is not named in `docs/developer-guide/paid-tests.md`. The run starts the cases C0 to C6 in file order, with the free tests of `tests/paid` in the same invocation. `Suite.save` in `tests/paid/harness.py` writes one `<case>.json` per started case, `relay-messages.txt`, `overlay-hashes.json`, `titles/`, `sweeps/`, `screens/` and `transcripts/` into the evidence folder, and the run ends by itself at the end of the suite or at a stop rule (first harness error, any model id containing `opus`, an unknown cost, the cost or call cap, or the second failed case). No retry, resume or single-case rerun follows a stop.

When `./artifacts/t2-paid-run.log` already ends with pytest's summary line and an `exit status: <n>` line, the task checks the log and records `git status --short -- src tests` in `./artifacts/t2-git-status.txt`. When it does not, the task ends blocked and reports `./artifacts/t2-run-command.md` as the question for the coordinator; Tasks 3 and 4 do not start and Task 5 writes the not-run record. When Task 1 recorded `blocked`, no command is handed over and `./artifacts/t2-run-command.md` holds only `not run: <reason from Task 1>`, which satisfies the first acceptance criterion below.

Acceptance criteria:
- `./artifacts/t2-run-command.md` exists, holds the pre-run checks and the command above with both absolute paths filled in, and the command removes all seven variables of Constraints.
- A finished run is present before the plan goes on: the log ends with pytest's own summary line and the line `exit status: <n>`, and its first lines hold the starting-state checks, all of which passed.
- A run whose suite fixture errored (for example the launcher is missing) counts as finished when the log shows every case as `error`: no `<case>.json` and no `overlay-hashes.json` is then required, and the failure text stays in the log for Task 5.
- The paid suite was started once, by the coordinator, and not by the executing session; the evidence folder was empty when it started.
- `./artifacts/t2-git-status.txt` shows no changed or new file under `src/` or `tests/`.
- When the evidence is missing the task is reported as blocked and never as passed.

## Phase 3: State the delivery guarantee and run the free tests

## Task 3: Add the delivery-not-model-behaviour sentence to the suite docstring

Depends on: Task 2

Covers: REQ-1332001

Read the module docstring of `tests/paid/test_terminal_asks_real.py` (lines 1 to 19). It says in lines 3 to 8 that the suite proves delivery of the exact ask body to the coordinator's mailbox and not that a person saw it, but it does not say that the suite proves delivery rather than the model's own behaviour or wording (that sentence exists only as the comment at `tests/paid/harness.py` line 115, "not that a model repeats it"). Add one sentence to that docstring, as new text after line 8 (the end of the paragraph that starts "What a pass proves"; not inside an existing sentence), saying that a pass is evidence of delivery by the relay path and not of what the model wrote or would write on its own. The phrases "coordinator's mailbox" and "not that a person saw it" stay in the docstring, because the free test `test_the_module_docstring_states_what_a_pass_proves_and_the_tail_is_gone` (`tests/paid/test_harness.py` lines 2067 to 2074) asserts them. Change no other line: no assertion, helper, constant or test of the file, and nothing in `tests/paid/harness.py`. When the docstring already holds such a statement, make no edit and say so in `./artifacts/t3-docstring.md`, which also lists the changed lines.

Acceptance criteria:
- `./artifacts/t3-docstring.md` quotes the added sentence (or states that none was needed) and lists the changed line numbers.
- `git diff -- tests/paid/test_terminal_asks_real.py` shows only added lines that are inside the module docstring, and `git diff --stat` for the whole checkout shows that file only (plus untracked package files).
- The sentence says that the suite proves delivery and not the model's own behaviour, and the pass rule (`delivered_within_limit` and its assertions) is unchanged.

## Task 4: Run the free tests of tests/paid without the paid switches

Depends on: Task 3

Covers: REQ-1332001

From the repository root run `env -u IRONCLAUDE_PAID_RUN uv run pytest tests/paid -q -p no:cacheprovider` (no `--paid-run` option, so `pytest_collection_modifyitems` in `tests/conftest.py` skips every `paid_real` case) and save its output to `./artifacts/t4-free-tests.log`, ending with the line `exit status: <n>`. The files with tests are `tests/paid/test_harness.py`, `tests/paid/test_budget.py` and `tests/paid/test_gate_canary.py`; the canary and the seven real cases are skipped, not exercised (`docs/developer-guide/paid-tests.md`, "What you can run for free"). Do not edit any test to make it pass: when a free test fails, the log keeps the failure and Task 5 reports it.

Acceptance criteria:
- `./artifacts/t4-free-tests.log` exists, ends with pytest's summary line (the number passed and the number skipped) and the line `exit status: <n>`.
- The log is not described anywhere as live proof of C1, C2, C4, C5 or C6: the skipped paid cases are counted as skipped.
- `tests/paid/test_harness.py`, `tests/paid/test_budget.py`, `tests/paid/test_gate_canary.py` and `tests/conftest.py` are unchanged.

## Phase 4: Record the outcome

## Task 5: Write the results record for the five target cases and scan the package files

Depends on: Task 4

Covers: REQ-1332001

Write `./artifacts/results.md` from `./artifacts/t1-run-inputs.md`, `./artifacts/t2-paid-run.log`, the raw evidence folder `.dev/eval-runs/issue-1332-paid-run/`, `./artifacts/t3-docstring.md` and `./artifacts/t4-free-tests.log`. It holds, in this order: one table row per case C0 to C6 with its pytest outcome (passed, failed, skipped or error, plus the `OPEN BLOCKER` text of a skipped case or the failure text of an error); for each case that wrote a file, the file `.dev/eval-runs/issue-1332-paid-run/<case>.json` it was read from (a skipped or errored case wrote none: say `no file`). For the five target cases the row states the witnesses of the pass rule from what the files hold: a `passed` outcome in the log means the case's own assertions held, including the delivered ledger row (`tests/paid/test_terminal_asks_real.py` lines 165 to 169, never saved to a case file), and the saved keys `relay_message_ids`, `mailbox_seconds`, `delivery_seconds` and `limit_seconds` (against the 600 second limit, `DELIVERY_LIMIT_S` in `tests/paid/harness.py`) are quoted where present and marked absent where not; C6 nests them per ask id and is quoted per ask id. The record then gives the stop reason of the suite when it stopped early; total cost and calls against the default caps, as far as the files show them; the free-test result of Task 4 with its skipped cases named as skipped; the two caveats of Constraints on C5 and on mailbox delivery; the starting-state checks of Task 1 and of the log; and the docstring result of Task 3. The last line is the verdict: `C1, C2, C4, C5 and C6 all passed; free tests <passed and skipped counts>` only when each of the five shows passed in the table and Task 4 exited 0; `five target cases passed; free tests failed: <text>` when the five show passed and Task 4 did not exit 0; otherwise the list of the target cases that failed, errored or were skipped with the failure text for each.

When Task 1 recorded `blocked` or Task 2 ended blocked, Tasks 3 and 4 did not run and `./artifacts/results.md` is a short record instead: its five target rows say `not run: <reason>` and its verdict line says that the five target cases were not run and why. The secret scan then covers the package files that exist.

Then run a secret scan over every package file this plan writes (`./artifacts/t1-run-inputs.md`, `./artifacts/t2-run-command.md`, `./artifacts/t2-git-status.txt`, `./artifacts/t3-docstring.md`, `./artifacts/results.md`, `./artifacts/t2-paid-run.log`, `./artifacts/t4-free-tests.log`) and each `.dev/eval-runs/issue-1332-paid-run/C<n>.json` it copies: `grep -HEni '(sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{16,}|ghs_[A-Za-z0-9]{16,}|gho_[A-Za-z0-9]{16,}|github_pat_[A-Za-z0-9_]{16,}|Bearer [A-Za-z0-9._~+/=-]{8,}|AKIA[0-9A-Z]{12,}|BEGIN [A-Z ]*PRIVATE KEY|(api[_-]?key|token|password|secret)["'"'"' ]*[:=])' <those files> | cut -d: -f1,2`, save its output (only `file:line` pairs, never a matching line) to `./artifacts/t5-secret-scan.txt`, and read the matching lines in the raw files by hand without copying them: a match that is a credential is removed from the package file, or its file is not copied. Only the case files that passed are copied to `./artifacts/paid-run-cases/`; transcripts, screens, `relay-messages.txt` and every other raw file stay in `.dev/eval-runs/issue-1332-paid-run/`. No source, harness or limit is changed in this task, and a failed, errored or incomplete run is reported as it is.

Acceptance criteria:
- `./artifacts/results.md` exists and has a separate row for each of C1, C2, C4, C5 and C6 with the word passed, failed, skipped or error, and no case that was skipped or errored is called a pass.
- Every row for a passed target case names its witnesses as described above, with C6 per ask id, and every skipped or errored row says `no file`.
- The verdict line agrees with the table, includes the free-test counts, and the file states that a green free-test run is not live proof.
- `./artifacts/t5-secret-scan.txt` exists, every match in it is explained in one line in the same file without quoting the matching line, it holds only `file:line` pairs and those explanations, and no token, password or key appears in `./artifacts/t5-secret-scan.txt`, `./artifacts/results.md` or `./artifacts/paid-run-cases/`.
- `git status --short -- src tests` lists only `tests/paid/test_terminal_asks_real.py`, and only when Task 3 added the sentence; no file under `.dev/eval-runs/issue-1332-paid-run/` is staged.
