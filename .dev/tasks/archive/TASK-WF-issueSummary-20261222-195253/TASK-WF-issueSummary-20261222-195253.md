---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-issueSummary-20261222-195253
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Stop helper instructions from writing refused report names (issue 1361)

Source: ./source.md
Goal: No skill, agent, command, rule or template in the repository tells a helper to create a new Markdown file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS with the Write tool. Reflect and troubleshoot keep `REPORT.md` as their final name, write an allowed draft, and publish it by script. A guard test over all instruction text fails when a refused write name comes back.

## Constraints

- Route chosen: option B (keep the final name `REPORT.md`, write the draft `REPORT.md.draft`, publish by script or shell rename). The live probe in ./artifacts/helper-probe.md shows a script rename creates the final name with content intact in two Claude-backed helpers; it did not reproduce the Write refusal and did not cover a GPT-backed tier 2 helper. Option A (rename every report and reader) is out of scope: if Task 1 finds a script rename refused or content changed, stop the plan and report it as blocked; do not start a rename.
- The draft name for both skills is `REPORT.md.draft`. It ends in `.draft`, so the refused-name pattern (a basename starting with REPORT, SUMMARY, FINDINGS or ANALYSIS in any letter case and ending in `.md`) does not match it. The final `REPORT.md` is created only by a script step, never by the Write tool.
- No reader, return-contract field, fixture or doc that names `REPORT.md` is renamed. `report_path` keeps its meaning. IronFlow task-builder and installed copies under the home directory are never edited here.
- Allowed files: the instruction text and consumers named in the tasks below, their `plugins/superclaude/` and repo-root `agents/`, `commands/` copies, `src/superclaude/cli/review/manifest.py`, `manifest_cmd.py`, `src/superclaude/cli/pragmatic_helper.py` output, and the tests named below. Stop and report before touching any other file. `.claude/` mirrors are produced by `make sync-dev`, are gitignored and are never staged.
- Edit sources under `src/superclaude/`. A tracked copy in `plugins/superclaude/` or at the repository root is changed by hand in the same task, with the same wording.
- Claude Code's own note and block are not changed or stripped. The diff outside tests should stay near 200 to 400 changed lines.
- A live acceptance file recorded as `not run` for the GPT-backed helper means the issue is not fully delivered; the pull request then names the issue with Refs and not Fixes.

## Phase 1: Prove the publication route in a helper

## Task 1: Repeat the draft-to-final probe and confirm option B

Probe evidence from planning is in ./artifacts/helper-probe.md. Repeat it in helpers started for this plan. Use a fresh scratch folder under ./artifacts/probe/ for each helper. In each helper run these steps and copy every tool result word for word: a Write of a new `REPORT.md`; a Write of `REPORT.md.draft` holding three known lines; `rm -f` of any `REPORT.md` the first step made; `mv REPORT.md.draft REPORT.md`; `sha256sum` of the draft before and of the final file after; a Write of a new `Summary-notes.md`; a `cp` of the draft to `FINDINGS.md`. Use `uv run python`, never bare `python3` (a hook blocks it). Run the probe in one Claude-backed helper (an Agent-tool helper of this session is enough) and, when the session can start one, in one GPT-backed tier 2 helper started from an Orca session; this session cannot start Orca workers itself, so the GPT-backed half is recorded `not run` unless a coordinator started one.

Covers: REQ-1361001

Acceptance criteria:
- ./artifacts/t1-probe-claude.md exists with line 1 `result: works` or `result: refused-script`, the verbatim result of each step, and the matching sha256 values of draft and final file.
- ./artifacts/t1-probe-gpt.md exists. Line 1 is `result: works`, `result: refused-script`, or `result: not run`; a `not run` file states the reason and names issue 1361 as `#1361`.
- When either file says `refused-script`, or the final file's hash differs from the draft's, the task ends blocked with that file named and no later task starts.
- The files record whether a direct Write of a new `REPORT.md` was refused in each helper, stated as observed and not assumed.

## Phase 2: Write the name guard first and see it fail

## Task 2: Add the all-surfaces name scanner and its failing tests

Depends on: Task 1

Edit `tests/skills/test_issue_worker_agents.py`. It holds the only refused-name check today: `_HARNESS_REPORT_NAME` (line 352), `written_md_names` (383), `blocked_names` (399), `worker_instruction_texts` (409, sc:issue surfaces only) and `test_worker_written_names_avoid_harness_block` (472); `tests/skills/test_closeout_protocol.py`, `tests/skills/test_issue_judge_agents.py` and `tests/skills/test_issue_protocol.py` import from it, so keep every existing name and signature working. Add, in the same file:
- A function that returns every instruction text by repository-relative label: every `.md` file under `src/superclaude/skills`, `src/superclaude/agents`, `src/superclaude/commands`, `src/superclaude/core`, `src/superclaude/templates`, `src/superclaude/rules`, `src/superclaude/output-styles`, `src/superclaude/modes`, the same folders under `plugins/superclaude/`, and the repository-root `agents/`, `commands/` and `skills/`. `.claude/` is not scanned (a gitignored copy).
- A scanner that collects names inside code spans and in plain text, strips wrapping brackets, parentheses, quotes and trailing punctuation, and keeps a `<placeholder>` inside a name, so `summary-<timestamp>.md`, `[exact/path/to/report.md]` and `Report.MD` are all collected. A name counts as a violation only when its line also holds a write-class verb (Write, write, written, save, create, emit, produce, output, Location) and holds no reader or publication marker (read, reads, cites, path to, `mv `, `cp `, `--report-draft`, `manifest advance`, a `.draft` suffix on the same name).
- A narrow allowlist: a dict keyed by repository-relative path and exact line text, each entry with a one-line justification (for example a Python CLI that writes `summary.md` while the agent only reads it, or an existing index file that is edited and not created). A blanket entry for a whole file or skill is not allowed and a test checks that no entry lacks a justification.
- A repository-wide test that fails when any surface holds a violation not in the allowlist, and unit tests on the scanner: refused names are flagged (`Summary-<timestamp>.MD`, `ANALYSIS-notes.md`, `Findings.md`, a `Location:` placeholder), and readers, `report_path` field rows and publication lines such as `mv <out>/REPORT.md.draft <out>/REPORT.md` are not.

Covers: REQ-1361003

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_worker_agents.py -q` on the unchanged instruction text fails only in the new repository-wide test, and its output lists at least the pm-agent line in `src/superclaude/agents/pm-agent.md` (line 94), the `RULES.md` example (line 218) and the template placeholder (line 994 of `src/superclaude/templates/workflow/99_mdtm_template_generic_task_old.md`) as violations; the output is saved to ./artifacts/t2-red.log.
- Every other test of the file, including the existing sc:issue checks and the three importing test files, still passes in that run.
- The scanner unit tests pass and include a mixed-case case and a placeholder case.

## Phase 3: Build script publication in the review manifest command

## Task 3: Let `advance --stage published` take an allowed draft

Depends on: Task 2

Edit `src/superclaude/cli/review/manifest_cmd.py` and `src/superclaude/cli/review/manifest.py`. Today `advance_cmd` (line 196) has `--publish-from` (line 190), which reads `REPORT.md`, `return-contract.yaml` and `audit.log` from a staging directory and calls `publish_files` (manifest.py line 513); without it, `--stage published` hashes three files already in `--out` (`hash_published_files`, manifest.py line 564), which is the shadow path the reflect skill uses. In both paths `REPORT.md` has to exist first, which a helper cannot create with Write. Add an option `--report-draft <file>`, valid only with `--stage published`, that supplies the report:
- Shadow path (no `--publish-from`): after confirming the manifest accepts `published` (state `validated`, no earlier publish) and before any file moves, `os.replace` the draft to `<out>/REPORT.md`, then hash the three files as today.
- Staging path (`--publish-from`): the draft's bytes replace the read of `<publish_from>/REPORT.md`; `publish_files` is unchanged apart from receiving those bytes.
- Refuse (no file touched) when the draft is missing, empty, a symlink, outside `--out` (shadow path) or outside the staging directory (staging path), or when the manifest is out of order; an already published manifest accepts a draft only when its sha256 equals the recorded `REPORT.md` hash and then does nothing.
- The final name stays the first entry of `PUBLISH_FILES` (manifest.py line 54); no hash or evidence check is skipped.

Covers: REQ-1361001

Acceptance criteria:
- `superclaude review manifest advance --out <dir> --stage published --report-draft <dir>/REPORT.md.draft` leaves `<dir>/REPORT.md` with the draft's bytes, removes the draft, and the manifest records the sha256 of that file under `stages.published.outputs`.
- A draft outside the allowed directory, an empty draft, and a manifest not in state `validated` each exit non-zero and leave no `REPORT.md` created.
- Dependents keep working: `src/superclaude/cli/review/manifest_cmd.py` is the only caller of `publish_files`; `scripts/reflect_shadow_exit.py`, `tests/cli/reflect/test_panel_engine.py`, `tests/cli/reflect/test_shadow_exit_script.py` and `tests/cli/reflect/test_panel_contract_lint.py` import `manifest.py` and pass unchanged.
- `uv run pytest tests/review/test_review_manifest.py -q` passes before the new tests of Task 4 are added.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/manifest_cmd.py:196

## Task 4: Test draft publication in the manifest tests

Depends on: Task 3

Edit `tests/review/test_review_manifest.py`, next to `test_cli_publish_from_refuses_in_shadow_mode_and_before_validated` (line 723) and `test_cli_publish_from_a_staging_directory_uses_temporaries_and_renames` (line 958); reuse their `cli_run` helper. Add tests for: an allowed draft accepted in the shadow path and in the staging path; the final `REPORT.md` bytes equal the draft's and the recorded hash equals `sha256sum` of the final file; a draft that is empty, missing, a symlink or outside the allowed directory is rejected with no `REPORT.md` created; a manifest not in state `validated` rejects the draft and leaves the draft in place; a replay with the same draft after publication is a no-op and a different draft conflicts; `--report-draft` with another `--stage` is a usage error.

Covers: REQ-1361001

Acceptance criteria:
- `uv run pytest tests/review/test_review_manifest.py -q` passes with the new tests, and each rejection test asserts that `<out>/REPORT.md` does not exist afterwards.
- A test asserts the manifest's recorded `REPORT.md` hash equals the sha256 of the published file and of the original draft bytes.
- The earlier `--publish-from` tests still pass unchanged.

## Phase 4: Switch reflect and troubleshoot to draft then publish

## Task 5: Make reflect write `REPORT.md.draft` and publish it

Depends on: Task 4

Edit `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (the final-report mentions at lines 349 step 10 Publish, 721, 723, 732, 1832 and 1949), `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md` (lines 1 and 5), `src/superclaude/commands/reflect.md` (line 175 lists `REPORT.md` among `Write` outputs; also the `ships REPORT.md` lines near 206 and 242) and the copy `plugins/superclaude/commands/reflect.md` (line 165). Read the Wave 5 steps first and find every place where the final report is written. Change them so that the report body is written to `<output>/REPORT.md.draft` with Write, the evidence-validator gate runs on that draft (the agent file `src/superclaude/agents/evidence-validator.md` already takes a draft path), and the final name is created only by a script step: for a run that has a panel manifest, step 10 becomes `superclaude review manifest advance --out <output> --stage published --report-draft <output>/REPORT.md.draft`; for a run with no manifest the step is a shell rename `mv <output>/REPORT.md.draft <output>/REPORT.md` run after `return-contract.yaml` and `audit.log` are written. Keep `report_path` as the absolute path of `<output>/REPORT.md`, keep the contract version, and reword mentions such as "the REPORT.md this run wrote" to "published" so no line reads as a Write of the final name.

Covers: REQ-1361001

Acceptance criteria:
- No line in the four reflect files tells a helper to Write `REPORT.md`; the Write list in `src/superclaude/commands/reflect.md` names `REPORT.md.draft`, and the publish step names the command above for both manifest and no-manifest runs.
- The contract field `report_path` and its version `1.9.0` (SKILL.md line 897) are unchanged, and `refs/report-template.md` still describes the same final `REPORT.md` skeleton.
- The new repository-wide guard test of Task 2 reports no violation in these four files.
- `uv run pytest tests/skills/test_reflect_input_snapshot.py tests/cli/reflect -q` passes.

## Task 6: Make troubleshoot publish its validated draft by script

Depends on: Task 5

Edit `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md` (Wave 5: goal at line 505, draft step at 512, `REPORT.md.draft` materialization at 530, the publication barrier at 539 which writes the final `REPORT.md`, the exit criteria at 576 and the preconditions at 582), `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md` (line 1), `src/superclaude/commands/troubleshoot.md` (line 106 lists `REPORT.md` under `Write`; line 174 states the contract path) and `plugins/superclaude/commands/troubleshoot.md`. Keep every validation rule, the common epilogue, step 3.25 and the publication barrier exactly as they are. Change only the last action of the barrier: after all consequences are applied to `<output-dir>/REPORT.md.draft` (edits go to the draft, which is an existing file), publish with Bash `mv <output-dir>/REPORT.md.draft <output-dir>/REPORT.md`, then continue to step 4. The inline fallback and failed-diagnostic paths publish the same way. Change the `Write` list and the exit criteria to say the draft is written and the report is published. `report_path` and the `REPORT.md` readers (`refs/remediation-handoff.md`, `agents/evidence-validator.md`) stay as they are.

Covers: REQ-1361001

Acceptance criteria:
- SKILL.md line 539 and the exit criteria name the `mv` publication and never tell the helper to Write `REPORT.md`; `REPORT.md.draft` is the only name the Write list holds.
- The publication barrier text still requires the cited-path existence check and the step 3.25 consequences before the `mv`, and the cosmetic-loop counter exemptions still list the metadata capture and report write steps.
- `uv run pytest tests/troubleshoot -q` passes, including `tests/troubleshoot/test_hardening_output_contract.py` and `tests/troubleshoot/test_inline_fallback_parity.py`.
- The new repository-wide guard test of Task 2 reports no violation in these four files.

## Phase 5: Remove the other refused names

## Task 7: Rename the pm-agent summary file in its four copies

Depends on: Task 6

Replace `summary-<timestamp>.md` with `session-<timestamp>.md` in `src/superclaude/agents/pm-agent.md` (line 94), `agents/sc-pm-agent.md` (line 91), `commands/sc-pm.md` (line 80) and `plugins/superclaude/agents/pm-agent.md` (line 94). First search the repository (`src`, `tests`, `docs`, `scripts`, `plugins`, `agents`, `commands`, `skills`) for `summary-<timestamp>`, `memory/summary` and `summary-` followed by a timestamp pattern; if a reader or test of the old name exists, update it in this task; if none exists, record that in ./artifacts/t7-readers.md.

Covers: REQ-1361002

Acceptance criteria:
- The four files hold `session-<timestamp>.md` and none holds `summary-<timestamp>.md`.
- ./artifacts/t7-readers.md lists the search commands and their results, naming each reader found and updated, or stating that none exists.
- The new repository-wide guard test of Task 2 reports no violation in the four files.
- Start state: none, launch path unchanged: src/superclaude/agents/pm-agent.md:94

## Task 8: Replace the misleading rule example and template placeholder

Depends on: Task 7

In `src/superclaude/core/RULES.md` line 218 the "Right" example list holds `claudedocs/analysis.md`; replace it with `claudedocs/design-notes.md` (a name outside the refused set) and make the same edit in `plugins/superclaude/core/RULES.md` (line 218). In `src/superclaude/templates/workflow/99_mdtm_template_generic_task_old.md` line 994 the produced-report placeholder is `[exact/path/to/report.md]`; replace it with `[exact/path/to/deliverable.md]`. Change nothing else in those lines or around them.

Covers: REQ-1361002

Acceptance criteria:
- The two RULES.md files and the template hold the new names at those lines and no other line of the three files changed (the diff is three changed lines).
- The new repository-wide guard test of Task 2 reports no violation in the three files.
- Start state: none, launch path unchanged: src/superclaude/core/RULES.md:218

## Phase 6: Add the single briefing line

## Task 9: State the publication exception in the Pragmatic style

Depends on: Task 8

Edit `src/superclaude/output-styles/pragmatic.md` line 313, the sentence "Claude Code does reject a new .md file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS (in any letter case), so never give a saved file one of those names." Keep it and add one short clause: a skill's script publication step, which renames an allowed draft such as `REPORT.md.draft` to the final name, may create that name, and a helper never uses Write for it. This is the single briefing location; do not add the line to the worker contract or the coordinator skill. Then regenerate the derived file with `uv run python src/superclaude/cli/pragmatic_helper.py --write` (the helper copy `src/superclaude/output-styles/pragmatic-helper.md` holds the same sentence at line 70) and confirm with `uv run python src/superclaude/cli/pragmatic_helper.py --check`.

Covers: REQ-1361001

Acceptance criteria:
- `pragmatic.md` and `pragmatic-helper.md` carry the same new sentence, and `uv run python src/superclaude/cli/pragmatic_helper.py --check` exits 0.
- The sentence does not strip or alter Claude Code's note, and states that a rename by script is the only allowed creation of the final name.
- The new repository-wide guard test of Task 2 reports no violation in the two style files.
- Start state: none, reads no runtime id at start: src/superclaude/output-styles/pragmatic.md:313

## Phase 7: Turn the guard green and finish the regression suites

## Task 10: Finish the guard, add the mutation test and run the named suites

Depends on: Task 9

In `tests/skills/test_issue_worker_agents.py` finish the allowlist from the real repository scan so the repository-wide test of Task 2 passes with only narrow, justified entries (read-only mentions such as `agents/evidence-validator.md`, Python-written `summary.md`/`summary.json` of the cli-eval run reporter, template references such as `refs/report-template.md`, and existing index files that are edited and not created). Add a mutation test: take the real text of `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md` and of `src/superclaude/agents/pm-agent.md`, reintroduce a refused write (a Write of `REPORT.md`; a `summary-<timestamp>.md` line; a mixed-case `Findings.MD` line) into a temporary copy, and assert the scanner flags each; assert the unchanged text is clean. Update any other test that fails only because it pinned the old wording of the changed instruction text, and list each such change in ./artifacts/t10-pinned-tests.md (state `none needed` when none).

Covers: REQ-1361002, REQ-1361003, REQ-1361006

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_worker_agents.py -q` passes, including the repository-wide test that failed in Task 2, the mutation cases, and a test that every allowlist entry has a justification.
- `uv run pytest tests/skills tests/troubleshoot tests/cli/reflect tests/audit -q` passes, and `make verify-sync` exits 0 after `make sync-dev` has refreshed the gitignored `.claude/` copies (nothing under `.claude/` is staged).
- `make lint` passes (Ruff and the architecture check).
- ./artifacts/t10-pinned-tests.md exists and names every other test file changed, or says none was needed.

## Phase 8: Live acceptance in both helper types

## Task 11: Run reflect and troubleshoot in a Claude-backed helper

Depends on: Task 10

Create a small valid plan and its spec under ./artifacts/t11-fixture/ (three short files: a spec of two requirements, a tasklist of two tasks that cover them) and a tiny failing case under ./artifacts/t11-fail/ (a four-line script with an assertion that fails, and its command). In one Claude-backed helper run `/sc:reflect --mode pre --spec <spec> --tasklist <tasklist> --output ./artifacts/t11-reflect/` using the Tier 2 panel engine so a manifest is written (confirm the flag choice in the reflect skill's engine section before the run), and in one Claude-backed helper run `/sc:troubleshoot` on the failing case with `--output-dir ./artifacts/t11-troubleshoot/`. After each run, check the saved transcript of that helper with the issue's scan (the `rg` and `jq` command from the issue's Steps to Reproduce, limited to that helper's transcript file) and write the counts only to ./artifacts/t11-scan.txt.

Covers: REQ-1361004, REQ-1361005

Acceptance criteria:
- `./artifacts/t11-reflect/REPORT.md` and `./artifacts/t11-troubleshoot/REPORT.md` exist and are non-empty; `sha256sum` of the reflect report equals the hash the manifest `./artifacts/t11-reflect/panel/manifest.json` records for `REPORT.md`.
- ./artifacts/t11-scan.txt shows `refused_writes: 0` for each helper transcript, and each helper's final answer is a saved report path, not the report returned as text.
- A run that fails for a reason other than the file name is recorded in ./artifacts/t11-notes.md with its transcript path; the task then ends blocked and is not reported as passed.

## Task 12: Run reflect and troubleshoot in a GPT-backed tier 2 helper

Depends on: Task 11

Repeat Task 11 with fixtures and outputs under ./artifacts/t12-fixture/, ./artifacts/t12-reflect/, ./artifacts/t12-troubleshoot/, in a GPT-backed tier 2 helper started from an Orca session. This session cannot start Orca workers; when no GPT-backed tier 2 helper is available, write ./artifacts/t12-not-run.md with line 1 `result: not run`, the reason, the coordinator action needed (start a GPT-backed tier 2 helper and run the two commands of Task 11) and `#1361`, and end the task with that file. Write the scan counts of any run that did happen to ./artifacts/t12-scan.txt.

Covers: REQ-1361004, REQ-1361005

Acceptance criteria:
- Either ./artifacts/t12-reflect/REPORT.md and ./artifacts/t12-troubleshoot/REPORT.md exist with the reflect manifest hash matching `sha256sum` and ./artifacts/t12-scan.txt showing `refused_writes: 0`, or ./artifacts/t12-not-run.md exists with the three items above.
- The file ./artifacts/t12-not-run.md, when present, never states a pass; the final summary of the run says the GPT-backed live check was not run.
- No helper transcript of this task is copied into the package; only counts and report paths are recorded.
