# Source snapshot (inline prompt with its expanded file references)

Origin: inline prompt given to /sc:workflow on 2026-12-25, flags --depth standard --handoff none.

## Prompt

Sub-issue 1813 of issue 1765: swarm run never calls models when the results cannot be kept, and always leaves a final state. Source text: .dev/issues/1765/sub-issues/04-results-folder-early-checks-final-state.md ; full design: .dev/issues/1765/design-spec.md part A.2 rows D4 and part B section D4. Files: src/superclaude/cli/swarm/commands.py, src/superclaude/cli/swarm/preflight.py, tests under tests/swarm, and the docs/swarm lines the sub-issue names. Limits: practice (stub) and mock transports only, no model call, no paid run; one commit; each test fails first. Two lessons from the last pull request that the plan must hold: (1) every path that builds the model pool has a first-run form and a resume form, and a test with the real transport builder on the resume path is a planned task, not an afterthought; (2) a generated record over 1000 lines stays out of the commit and is listed in a raw-records.md with its sha256, checked before the commit.

## Reference 1, in full: .dev/issues/1765/sub-issues/04-results-folder-early-checks-final-state.md

# Swarm run: never call models when the results cannot be kept, and always leave a final state

Parent: issue 1765 (swarm command line faults). Findings: C-0388, C-0462, C-0464. Size: at most 5 hours (a ceiling from the parent's effort table, not measured). Grade: high (C-0388), medium (the others).

## In plain words

Background: `superclaude swarm run` can today call paid models and then lose the answers. Three ways: (1) a job file names its output folder in `output.dir` but the code only looks at the `--output` flag, so nothing is written; (2) a bad recipe name, file-name template or next-command template is only found after the models have answered; (3) when the proxy variables are missing, an accepted run stops with no result file and no final state, so a program waiting for the job waits for ever.

What each answer does: No answer needed. This is a work item.

Risks: a run without any output folder is now refused on every transport, the free practice transport included; it saves nothing today. An empty recipe, the recipe `custom` and some file-name templates that used to start are now refused, each with a message that names the field.

## What it delivers

A run is refused before any model is called when its results could not be kept or finished. A run that is accepted but cannot reach its models ends in a readable failed state.

1. The output folder from the job file is used when `--output` is not given.
2. One check in `run_cmd` (`src/superclaude/cli/swarm/commands.py`), after the option blocks and before the background branch: no folder, or an all-blank one, is refused with exit 2. A valid folder name keeps its spaces.
3. Three early checks in `run_preflight` (`src/superclaude/cli/swarm/preflight.py`), each calling the function that would fail later: the recipe resolves (empty and `custom` are refused); the next-command template renders; the file-name template gives a separate file inside the folder for each worker and can be read back by resume (one shared helper).
4. The recipe and next-command checks also run on resume, before the old completion file is removed.
5. Pure move first: one function `_finish_run` writes the final state and then the completion file (`done.json`), for new and resumed runs.
6. When the transport cannot be built, the normal result file is written with status failed and one failed record per requested worker (zero attempts), then `_finish_run`, then exit 1. The same path serves the empty model list.
7. An accepted new run removes an older `done.json` in a reused folder before it starts; a refused run leaves it.
8. Left alone on purpose, and said so in the pull request: after a crash or Ctrl-C the state stays `dispatching`, because resume works from it.

Full design: `.dev/issues/1765/design-spec.md`, part A.2 rows D4 and part B section D4.

## Acceptance checks

- A job file with `output.dir` and no `--output` writes the full set of result files there.
- No folder or an all-blank folder: exit 2 on every transport, for normal and background runs; nothing launched, nothing dispatched.
- Each bad recipe or template: exit 1, a message naming the field, `dispatch_wave1` never called, no job record written.
- Proxy variables missing: `swarm status` shows `terminal_status=failed`, `done.json` points to a result file that exists, and that file counts one failed worker per requested worker.
- A refused resume leaves every earlier file byte for byte unchanged.
- An accepted new run in a reused folder leaves no older `done.json` while it runs.

## Failing-first tests

Tests live in `tests/swarm/`. Stub transport or patched dispatch only.

| Test file | What it asserts |
|---|---|
| `test_swarm_run_inputs.py` | Job-file and stdin runs with `output.dir` only write the result files. No folder or a blank one exits 2 without dispatch or launch, on both transports and for background parents. A folder name with outer spaces is kept. |
| `test_preflight.py` | Unknown recipe, recipe `custom`, empty recipe, an unbalanced brace in the next-command template, and file-name templates with no index, an unknown field, a `../` prefix, `{index!s:.0}` and a name that also fits the standard pattern under another number: each refused under its own rule name; three faults appear in one error. |
| `test_resume_context.py` | A resume with a bad recipe or next-command template is refused before the old `done.json` is removed, with and without `--force-relens`; earlier files unchanged. |
| `test_done_sentinel.py` | With the transport builder raising: result file, final state and `done.json` exist, status failed, one `proxy_error` record with 0 attempts per requested worker, empty next command, `dispatch_wave1` not called. With the completion file switched off, only the first two exist. |
| implementer's choice of file | Empty model list gives the same result shape; reused folder removes the older `done.json` only for an accepted run. |

Tests that pin the old behaviour and must change, each named in the pull request: `test_commands_run.py:1039` (its `no-output`, `no-recipe` and `transport` cases), `test_custom_prompt_dir.py:76` and `:371` (unregistered recipe `custom-v1`).

## Gate

`uv run pytest tests/swarm` and `make lint` pass before the single commit.

## Document lines to correct

`docs/swarm/command-reference.md:23-26, 45, 68, 273-276`; `docs/swarm/user-guide.md:188, 532, 535`; `docs/swarm/README.md:147-148`; `docs/swarm/operator-runbook.md:71-72`. Check each line before editing; the list comes from reading.

## What it needs first

Deliverable 03 merged (both edit the transport call and `run_preflight`).

## Parallel work

It may run beside deliverable 06 only. It shares `commands.py` with 01, 02, 03, 05, `preflight.py` with 01 and 03, and `test_commands_run.py` with 05.

## Reference 2: .dev/issues/1765/design-spec.md, rules of section 2 and part B section D4 (line numbers in it were read before deliverables 01 to 03 changed the files, so each is a lead to check, not a fact)

- **R1. Failing first.** Each new test is run before the change and must fail for the reason the finding gives, unless its row says that it already passes. The pull request shows that output and the passing output.
- **R2. No paid call.** Tests use the stub transport, `httpx.MockTransport` or a patched dispatch function. No test starts a real swarm run against a proxy.
- **R3. Gate.** `uv run pytest tests/swarm` and `make lint` pass before the single commit. `uv run pytest tests/cli/reflect` also runs when `reduce.py`, `normalize.py`, `merge.py` or the transport factory changed. `make sync-dev` and `make verify-sync` run only when a skill file changed; stage only the `src/` side.
- **R4. Existing tests.** A test that pins the faulty behaviour is changed in the same pull request, and the pull request names it with the reason. No other test is loosened. Each deliverable lists the ones found under "Tests that pin the old behaviour".
- **R5. Old job records.** A manifest that lacks a new field still resumes. New fields are optional and `None` means "not recorded". `contract_version` stays `"1.0"`. Resume never rewrites the manifest.
- **R6. Documents.** This is decided. The coordinator answered Yes on 2026-12-25 (Orca message msg_e3cdd03de8f6): "Each pull request corrects exactly the docs/swarm lines its code change makes wrong, listed in the sub-issue text, and nothing else under docs/swarm." Each deliverable has a "Document lines" entry. The implementer checks each line before editing, because the lists come from reading.
- **R7. Files.** No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded.
- **R8. Moves first.** Where a deliverable starts with a pure move (the branch move in D2, the single build of the resumed job in D3, `_finish_run` in D4), run `uv run pytest tests/swarm` after the move and before the behaviour change. Both land in the one commit.

### D4. A place for results, early checks and a final state (C-0388, C-0462, C-0464)

**Delivers.** The command refuses a run whose results it could not keep or finish, before any model is called. A run that is accepted but cannot reach its models ends in a readable failed state.

**Design decision.**

1. **Output folder (C-0388).** Pass the folder already worked out in `claim_output` (`commands.py:1870-1872`) to `run_preflight`, instead of the command-line flag alone.
2. **Nowhere to write.** Refuse every run, stub included, with exit 2 when neither `--output` nor a non-blank `output.dir` is given. The message names both. There is one check. It sits after the last option block and before the background branch, so normal and background runs share it. Trim the value only to detect that it is all blank. A valid folder name keeps its spaces, and every writer uses the name unchanged. For that, change the strip at `preflight.py:1062` to a blank test.
3. **Early checks (C-0462).** Add three rules to Phase 3 of `run_preflight`, next to the existing guards, so that all failures are listed together, no manifest is written, and the exit code is 1:
   - **Recipe.** The recipe is found by the existing `_resolve_recipe` (`normalize.py:236`). An empty recipe is refused. The registered recipe `custom` is refused too, because it always raises (`recipes/custom.py:281-307`).
   - **Next-command template.** It renders through the existing `_render_recommended_next_command` (`reduce.py:448`) with the job's substitutions. Render it twice: once with "no files" values and once with long sample values for `suspect_files` and `compare_files`. Any error from rendering is a refusal.
   - **File-name template.** It gives a separate file inside the output folder for each worker, using only `lens`, `index` and `model_slug`. Move the template half of `discover_succeeded_slots` (`commands.py:2389-2442`) into a helper in `preflight.py` that both call. A template is then accepted only if resume can read it. The helper renders the name for every worker with the job's lens name. It requires the rendered names to differ and to stay inside the folder. It refuses a template whose files can also match the standard template under another worker number.
4. **The same checks on resume.** Run the recipe check and the next-command check on resume too, on the rebuilt job and before the old marker file is removed. This also holds with `--force-relens`. A refused resume leaves every earlier file byte for byte unchanged.
5. **One ending.** Add `_finish_run(contract, output_dir, job_id, on_completion)`: write the `terminal` state, then the marker file if the job allows it. Fresh runs (`commands.py:2266-2285`) and resume (`:3023-3031`) use it. This is a pure move (rule R8).
6. **Final state (C-0464).** When the transport cannot be built (`commands.py:1964-1970`), call `reduce_wave3` with one worker record per requested worker. Each record has `status="proxy_error"` and `attempts=0`. That gives a normal contract with status `failed` and the right counts. The suggested next command of that contract is an empty string. Then call `_finish_run` and exit 1.
7. **Empty model list.** The contract that the first checks write for an empty model list (`preflight.py:1087-1115`) goes through the same reducer call and `_finish_run` as item 6: one record per requested worker, final state, marker file.
8. **Older marker file.** An accepted fresh run removes an older `done.json` before it writes the `dispatching` state, as resume does. A refused run leaves it alone.
9. **Background parent.** The parent's check of a staged background job (D2, item 5) now includes the checks of items 2 and 3.
10. **Left alone on purpose.** A resume that is refused before it starts keeps the earlier attempt's files. A crash during dispatch keeps the `dispatching` state, which resume needs. A failure while writing the contract still produces no marker file. The pull request states that the crash and Ctrl-C half of C-0464 is left on purpose: the `dispatching` state is the sign of a crash that resume works from.

**Why.** Every check calls the function that would fail later, so the early and late rules cannot differ.

**Acceptance checks.**

- A job file with `output.dir` and no `--output` writes the full set of result files there.
- A run with no folder, or with an all-blank one, exits 2 on every transport, for normal and background runs. Nothing is launched and nothing is dispatched.
- A folder name with spaces at its start or end is used unchanged by every writer.
- For each bad recipe, next-command template or file-name template, `dispatch_wave1` is never called and no manifest is written.
- With proxy variables missing, `swarm status` shows `terminal_status=failed`, and `done.json` points to a contract that exists. The contract counts one failed worker per requested worker.
- A resume refused by the recipe check or the next-command check leaves every earlier file byte for byte unchanged.
- An accepted fresh run in a folder that was used before leaves no older `done.json` while it runs. A refused run leaves the older file as it was.

**Failing-first tests.**

| Test file | Asserts |
|---|---|
| `test_swarm_run_inputs.py` | Job-file and stdin runs with `output.dir` only write the contract and per-worker files. A run with no folder, or with an all-blank one, exits 2 and does not dispatch or launch; this is tested for both transports and for normal and background parents. A folder name with spaces at its start or end is kept. |
| `test_preflight.py` | An unknown recipe, the recipe `custom`, an empty recipe, an unbalanced brace in the next-command template, and file-name templates with no index, an unknown field, a `../` prefix, `{index!s:.0}` and the double-match case are each refused under their own rule name. Three faults in one job appear in one error. |
| `test_resume_context.py` | A resume with a bad recipe or a bad next-command template is refused before the old marker file is removed, with and without `--force-relens`. Every earlier file is byte for byte unchanged. |
| `test_done_sentinel.py` | With the transport factory raising `TransportEnvError`, the contract, the `terminal` state and `done.json` are written and the contract says `failed`. It holds one `proxy_error` record with `attempts` 0 for each requested worker, the counts match, and the suggested next command is an empty string. `dispatch_wave1` was not called. With the marker switched off, only the contract and the state exist. |
| Not named by the plan; the implementer chooses the file | An empty model list gives the same contract shape, a final state and a marker file (item 7). |
| Not named by the plan; the implementer chooses the file | Reused folder: an accepted fresh run removes the older `done.json` before the `dispatching` state is written; a refused run leaves it (item 8). |
| `test_resume_crash_recovery.py` | A resume refused for missing variables leaves every earlier file unchanged (this passes today and must keep passing). |

**Tests that pin the old behaviour.**

- `test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction` (`test_commands_run.py:1039`) pins these faults. Its `no-output` case names a folder in the job file; to test a missing folder it must also empty `output.dir`, and it then expects exit 2. Its `no-recipe` case expects exit 0 and now gets 1. Its `transport` case must now expect a failed marker backed by a real contract. The rule behind the test still holds: a marker appears only after a contract and a final state.
- `test_custom_prompt_dir.py:76` and `:371` send an unregistered recipe (`custom-v1`) through `run_preflight`; give those fixtures a registered recipe.

**Document lines.** `docs/swarm/command-reference.md:23-26, 45, 68, 273-276`; `docs/swarm/user-guide.md:188, 532, 535`; `docs/swarm/README.md:147-148`; `docs/swarm/operator-runbook.md:71-72`.

**Needs first.** D3, because both edit the transport call and `run_preflight`.

**Parallel.** With D6 only. It shares `commands.py` with D1, D2, D3 and D5, `preflight.py` with D1 and D3, and `test_commands_run.py` with D5.

**Upper size.** 5 h. This is a ceiling from the issue's effort table, not measured.
