---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-issueSummary-20261222-233000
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
- Allowed files: the instruction text and consumers named in the tasks below, their `plugins/superclaude/` and repo-root `agents/`, `commands/` copies, `src/superclaude/cli/review/manifest.py`, `manifest_cmd.py`, `src/superclaude/cli/pragmatic_helper.py` output, `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md` (placeholders only, Task 8), the one docs line `docs/mcp/mcp-integration-policy.md:318` if Task 7 finds it names the old pm-agent file, and the tests named below. Stop and report before touching any other file. `.claude/` mirrors are produced by `make sync-dev`, are gitignored and are never staged.
- Edit sources under `src/superclaude/`. A tracked copy in `plugins/superclaude/` or at the repository root is changed by hand in the same task, with the same wording.
- Claude Code's own note and block are not changed or stripped. The diff outside tests should stay near 200 to 400 changed lines.
- A live acceptance file recorded as `not run` for the GPT-backed helper means the issue is not fully delivered; the pull request then names the issue with Refs and not Fixes.

## Phase 1: Prove the publication route in a helper

## Task 1: Repeat the draft-to-final probe and confirm option B

Probe evidence from planning is in ./artifacts/helper-probe.md. Repeat it in helpers started for this plan. Use a fresh scratch folder under ./artifacts/probe/ for each helper. In each helper run these steps and copy every tool result word for word: a Write of a new `REPORT.md`; a Write of `REPORT.md.draft` holding three known lines; `rm -f` of any `REPORT.md` the first step made; `cp REPORT.md.draft FINDINGS.md` (a copy first, so the draft still exists); `sha256sum` of the draft and of the copy; then `mv REPORT.md.draft REPORT.md` and `sha256sum` of the final file; a Write of a new `Summary-notes.md`. Use `uv run python`, never bare `python3` (a hook blocks it). Run the probe in one Claude-backed helper (an Agent-tool helper of this session is enough) and, when the session can start one, in one GPT-backed tier 2 helper started from an Orca session; this session cannot start Orca workers itself, so the GPT-backed half is recorded `not run` unless a coordinator started one.

Covers: REQ-1361001

Acceptance criteria:
- ./artifacts/t1-probe-claude.md exists with line 1 `result: works`, `result: refused-script` or `result: refused-draft`, the verbatim result of each step, and the matching sha256 values of draft, copy and final file.
- ./artifacts/t1-probe-gpt.md exists. Line 1 is `result: works`, `result: refused-script`, `result: refused-draft` or `result: not run`; a `not run` file states the reason and names issue 1361 as `#1361`.
- `refused-draft` means the Write of `REPORT.md.draft` itself was refused; a missing-source error from a step is never recorded as a refusal.
- When either file says `refused-script` or `refused-draft`, or the final file's hash differs from the draft's, the task ends blocked with that file named and no later task starts.
- The files record whether a direct Write of a new `REPORT.md` was refused in each helper, stated as observed and not assumed.

## Phase 2: Write the name guard first and see it fail

## Task 2: Add the all-surfaces name scanner and its failing tests

Depends on: Task 1

Edit `tests/skills/test_issue_worker_agents.py`. It holds the only refused-name check today: `_HARNESS_REPORT_NAME` (line 352), `written_md_names` (383), `blocked_names` (399), `worker_instruction_texts` (409, sc:issue surfaces only) and `test_worker_written_names_avoid_harness_block` (472); `tests/skills/test_closeout_protocol.py`, `tests/skills/test_issue_judge_agents.py` and `tests/skills/test_issue_protocol.py` import from it, so keep every existing name and signature working. Add, in the same file:
- A function that returns every instruction text by repository-relative label: every `.md` file under `src/superclaude/skills`, `src/superclaude/agents`, `src/superclaude/commands`, `src/superclaude/core`, `src/superclaude/templates`, `src/superclaude/rules`, `src/superclaude/output-styles`, `src/superclaude/modes`, the same folders under `plugins/superclaude/`, and the repository-root `agents/`, `commands/` and `skills/`. `.claude/` is not scanned (a gitignored copy).
- A scanner that collects names inside code spans and in plain text, strips wrapping brackets, parentheses, quotes and trailing punctuation, and keeps a `<placeholder>` inside a name, so `summary-<timestamp>.md`, `[exact/path/to/report.md]` and `Report.MD` are all collected. A name counts as a violation only when its own clause (the text between sentence ends, semicolons and line breaks) holds a write-class word (Write, write, writes, wrote, written, writing, save, create, creates, emit, emits, produce, produces, output, Location; a word inside a `<placeholder>` such as `<output>` is not a write word, R1:R-5) and no reader or publication marker in that same clause. Markers are matched as whole words and are tied to the name: a reader word (read, reads, cites, path to) counts only when the name is its object, and `mv`, `cp`, `--report-draft` and `manifest advance` count only inside a code span that holds the name as an argument; a name with a `.draft` suffix is not a refused name. A reader word elsewhere on the line, or inside another word such as "already", never exempts the name. Shortcut: a write instruction split across two lines is not caught; keep the allowlist and the mutation cases of Task 10 as the backstop.
- A narrow allowlist: a dict keyed by repository-relative path and exact line text, each entry with a one-line justification (for example a Python CLI that writes `summary.md` while the agent only reads it, or an existing index file that is edited and not created). A blanket entry for a whole file or skill is not allowed and a test checks that no entry lacks a justification. Tasks 5 to 9 add the narrow entries their own files need as they go (for example `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md` lines 232 and 299, which only mention the published report), and Task 10 finishes the list (R1:R-3).
- A repository-wide test that fails when any surface holds a violation not in the allowlist, and unit tests on the scanner: refused names are flagged (`Summary-<timestamp>.MD`, `ANALYSIS-notes.md`, `Findings.md`, a `Location:` placeholder), and readers, `report_path` field rows and publication lines such as `mv <out>/REPORT.md.draft <out>/REPORT.md` are not.

Covers: REQ-1361003

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_worker_agents.py -q` on the unchanged instruction text fails only in the new repository-wide test, and its output lists at least the pm-agent line in `src/superclaude/agents/pm-agent.md` (line 94), the template placeholder (line 994 of `src/superclaude/templates/workflow/99_mdtm_template_generic_task_old.md`), the `Write` list line of `src/superclaude/commands/reflect.md` (line 175) and the `Write` list line of `src/superclaude/commands/troubleshoot.md` (line 106) as violations; the output is saved to ./artifacts/t2-red.log. The `RULES.md` example list (line 218) holds no write word, so the scanner does not flag it and it is not expected in the list; Task 8 checks it by a direct search.
- Every other test of the file, including the existing sc:issue checks and the three importing test files, still passes in that run.
- The scanner unit tests pass and include a mixed-case case, a placeholder case, a line with a reader word and a write instruction for the same refused name (flagged), and a reader line `Reads REPORT.md` (not flagged).

## Phase 3: Build script publication in the review manifest command

## Task 3: Let `advance --stage published` take an allowed draft

Depends on: Task 2

Edit `src/superclaude/cli/review/manifest_cmd.py` and `src/superclaude/cli/review/manifest.py`. Today `advance_cmd` (line 196) has `--publish-from` (line 190), which reads `REPORT.md`, `return-contract.yaml` and `audit.log` from a staging directory and calls `publish_files` (manifest.py line 513); without it, `--stage published` hashes three files already in `--out` (`hash_published_files`, manifest.py line 564), which is the no-staging path the reflect skill uses under both the shadow and the panel engine. In both paths `REPORT.md` has to exist first, which a helper cannot create with Write. Add an option `--report-draft <file>`, valid only with `--stage published`, that supplies the report:
- No-staging path (no `--publish-from`): after confirming the manifest accepts `published` (state `validated`, no earlier publish) and that `return-contract.yaml` and `audit.log` already exist in `--out`, and before any file moves, `os.replace` the draft to `<out>/REPORT.md`, then hash the three files as today. The draft is consumed by the move, so a replay test must write the draft again. If the manifest save fails after the move, a retry with `--report-draft` is refused because the draft is gone; the retry is a plain `advance --stage published`, which works because all three files exist (R1:N-2).
- Staging path (`--publish-from`): the draft's bytes replace the read of `<publish_from>/REPORT.md`; `publish_files` is unchanged apart from receiving those bytes, and the draft stays where it is.
- First publication refuses (no file touched, no `REPORT.md` created) when the draft is missing, empty, a symlink, outside `--out` (no-staging path) or outside the staging directory (staging path), when a sibling file is missing, or when the manifest is not in state `validated` and not yet published.
- Replay on an already published manifest: a draft whose sha256 equals the recorded `REPORT.md` hash does nothing and exits zero; a different draft exits non-zero and leaves the existing `REPORT.md` and the recorded hash unchanged.
- The final name stays the first entry of `PUBLISH_FILES` (manifest.py line 54); no hash or evidence check is skipped.

Covers: REQ-1361001

Acceptance criteria:
- `superclaude review manifest advance --out <dir> --stage published --report-draft <dir>/REPORT.md.draft` leaves `<dir>/REPORT.md` with the draft's bytes, removes the draft, and the manifest records the sha256 of that file under `stages.published.outputs`.
- On a first publication, a draft outside the allowed directory, an empty draft, a missing `return-contract.yaml` or `audit.log`, and a manifest not in state `validated` each exit non-zero and leave no `REPORT.md` created.
- On a replay, an identical draft exits zero and changes nothing; a different draft exits non-zero and leaves the published `REPORT.md` and its recorded hash as they were.
- Dependents keep working: `src/superclaude/cli/review/manifest_cmd.py` is the only caller of `publish_files`; `scripts/reflect_shadow_exit.py`, `tests/cli/reflect/test_panel_engine.py`, `tests/cli/reflect/test_shadow_exit_script.py` and `tests/cli/reflect/test_panel_contract_lint.py` import `manifest.py` and pass unchanged.
- `uv run pytest tests/review/test_review_manifest.py -q` passes before the new tests of Task 4 are added.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/manifest_cmd.py:196

## Task 4: Test draft publication in the manifest tests

Depends on: Task 3

Edit `tests/review/test_review_manifest.py`, next to `test_cli_publish_from_refuses_in_shadow_mode_and_before_validated` (line 723) and `test_cli_publish_from_a_staging_directory_uses_temporaries_and_renames` (line 958); reuse their `cli_run` helper. Add tests for: an allowed draft accepted in the no-staging path and in the staging path; the final `REPORT.md` bytes equal the draft's and the recorded hash equals `sha256sum` of the final file; first-publication rejections (a draft that is empty, missing, a symlink or outside the allowed directory; a missing sibling file; a manifest not in state `validated`), each leaving the draft in place and no `REPORT.md` created; replays on a published manifest, written as separate tests that write the draft again (identical draft is a zero-exit no-op, a different draft exits non-zero and keeps the published file and hash); `--report-draft` with another `--stage` is a usage error; a plain `advance --stage published` retry after a simulated failed manifest save, with the draft already moved, publishes from the three files in place (R1:N-2).

Covers: REQ-1361001

Acceptance criteria:
- `uv run pytest tests/review/test_review_manifest.py -q` passes with the new tests, and each first-publication rejection test asserts that `<out>/REPORT.md` does not exist afterwards (the replay tests assert the opposite: the published file and hash are unchanged).
- A test asserts the manifest's recorded `REPORT.md` hash equals the sha256 of the published file and of the original draft bytes.
- The earlier `--publish-from` tests still pass unchanged.

## Phase 4: Switch reflect and troubleshoot to draft then publish

## Task 5: Make reflect write `REPORT.md.draft` and publish it

Depends on: Task 4

Edit `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (the final-report mentions at lines 349 step 10 Publish, 721, 723 and 732, and any other line that reads as a write of the final name, including line 319), `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md` (lines 1 and 5), `src/superclaude/commands/reflect.md` (line 175 lists `REPORT.md` among `Write` outputs; also the `ships REPORT.md` lines near 206 and 242 and the "produce REPORT.md" line 301) and the copy `plugins/superclaude/commands/reflect.md` (line 165; its line 265 "produce REPORT.md" is reworded to "published" or allowlisted with a justification in this task, R1:R-3). Lines 1832 and 1949 of SKILL.md describe the published file (1949 is the `citation_resolves` grader row for `REPORT.md`) and stay unchanged. Read the Wave 5 steps first and find every place where the final report is written. Name `<output>/REPORT.md.draft` in the SKILL.md step that composes the report as the Write target, and as the path handed to the evidence validator (R1:N-3). Change them so that the report body is written to `<output>/REPORT.md.draft` with Write, the evidence-validator gate runs on that draft (the agent file `src/superclaude/agents/evidence-validator.md` already takes a draft path), and the final name is created only by a script step, run after `return-contract.yaml` and `audit.log` are written to `<output>`: when the manifest at `<output>/panel/manifest.json` is in state `validated`, step 10 becomes `superclaude review manifest advance --out <output> --stage published --report-draft <output>/REPORT.md.draft`; in every other case (no manifest, or a manifest that fell back and is in another state) the step is a shell rename `mv <output>/REPORT.md.draft <output>/REPORT.md`, the manifest state is recorded in `audit.log`, and no manifest advance is attempted. Keep `report_path` as the absolute path of `<output>/REPORT.md`, keep the contract version, and reword mentions such as "the REPORT.md this run wrote" to "published" so no line reads as a Write of the final name.

Covers: REQ-1361001

Acceptance criteria:
- No line in the four reflect files tells a helper to Write `REPORT.md`; the Write list in `src/superclaude/commands/reflect.md` names `REPORT.md.draft`, and the publish step names the `advance` command for a manifest in state `validated` and the `mv` command for every other case.
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md` names `REPORT.md.draft` as the Write target of the report and as the evidence validator's input path (R1:N-3).
- Lines 1832 and 1949 of `src/superclaude/skills/sc-reflect-protocol/SKILL.md` are unchanged.
- The contract field `report_path` and its version `1.9.0` (SKILL.md line 897) are unchanged, and `refs/report-template.md` still describes the same final `REPORT.md` skeleton.
- The new repository-wide guard test of Task 2 reports no violation in these four files.
- `uv run pytest tests/skills/test_reflect_input_snapshot.py tests/cli/reflect -q` passes.

## Task 6: Make troubleshoot publish its validated draft by script

Depends on: Task 5

Edit `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md` (Wave 5: goal at line 505, draft step at 512, `REPORT.md.draft` materialization at 530, step 3 at line 531 where the text says "before finalizing `REPORT.md`" and "before writing `REPORT.md`" and "report write", the publication barrier at 539 which writes the final `REPORT.md`, the exit criteria at 576 and the preconditions at 582), `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md` (line 1), `src/superclaude/commands/troubleshoot.md` (line 106 lists `REPORT.md` under `Write`; line 174 states the contract path; lines 56, 118, 176 and 213 read as writes of the final name and are reworded to "published") and `plugins/superclaude/commands/troubleshoot.md`. Keep every validation rule, the common epilogue, step 3.25 and the publication barrier exactly as they are. Change only the last action of the barrier: after all consequences are applied to `<output-dir>/REPORT.md.draft` (edits go to the draft, which is an existing file), publish with Bash `mv <output-dir>/REPORT.md.draft <output-dir>/REPORT.md`, then continue to step 4. The inline fallback and failed-diagnostic paths publish the same way. Change the `Write` list and the exit criteria to say the draft is written and the report is published. `report_path` and the `REPORT.md` readers (`refs/remediation-handoff.md`, `agents/evidence-validator.md`) stay as they are.

Covers: REQ-1361001

Acceptance criteria:
- SKILL.md line 539 and the exit criteria name the `mv` publication and never tell the helper to Write `REPORT.md`; `REPORT.md.draft` is the only name the Write list holds.
- Line 531 of the skill and lines 56, 118, 176 and 213 of the command no longer read as a write of the final name.
- The publication barrier text still requires the cited-path existence check and the step 3.25 consequences before the `mv`, and the cosmetic-loop counter exemptions still list the metadata capture and report write steps.
- `uv run pytest tests/troubleshoot -q` passes, including `tests/troubleshoot/test_hardening_output_contract.py` and `tests/troubleshoot/test_inline_fallback_parity.py`.
- The new repository-wide guard test of Task 2 reports no violation in these four files.

## Phase 5: Remove the other refused names

## Task 7: Rename the pm-agent summary file in its four copies

Depends on: Task 6

Replace `summary-<timestamp>.md` with `session-<timestamp>.md` in `src/superclaude/agents/pm-agent.md` (line 94), `agents/sc-pm-agent.md` (line 91), `commands/sc-pm.md` (line 80) and `plugins/superclaude/agents/pm-agent.md` (line 94). First search the repository (`src`, `tests`, `docs`, `scripts`, `plugins`, `agents`, `commands`, `skills`) for `summary-<timestamp>`, `memory/summary` and `summary-` followed by a timestamp pattern; if a reader or test of the old name exists, update it in this task; if none exists, record that in ./artifacts/t7-readers.md. The search is expected to find `docs/mcp/mcp-integration-policy.md` line 318, which names `summary-<timestamp>.md`; change that one name to `session-<timestamp>.md` in the same task (the one docs line the Constraints allow) and touch no other docs file.

Covers: REQ-1361002

Acceptance criteria:
- The four files and `docs/mcp/mcp-integration-policy.md` hold `session-<timestamp>.md` and none holds `summary-<timestamp>.md`.
- ./artifacts/t7-readers.md lists the search commands and their results, naming each reader found and updated, or stating that none exists.
- The new repository-wide guard test of Task 2 reports no violation in the four files.
- Start state: none, launch path unchanged: src/superclaude/agents/pm-agent.md:94

## Task 8: Replace the misleading rule example and the refused-name template placeholders

Depends on: Task 7

In `src/superclaude/core/RULES.md` line 218 the "Right" example list holds `claudedocs/analysis.md`; replace it with `claudedocs/design-notes.md` (a name outside the refused set) and make the same edit in `plugins/superclaude/core/RULES.md` (line 218). In `src/superclaude/templates/workflow/99_mdtm_template_generic_task_old.md` line 994 the produced-report placeholder is `[exact/path/to/report.md]`; replace it with `[exact/path/to/deliverable.md]`. In `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md` replace the placeholder `[summary-name]` with `[result-notes-name]` everywhere it appears (line 1363, twice, and line 1367, twice) and `[report-name]` with `[quality-notes-name]` (line 1425). Change nothing else in those lines or around them.

Covers: REQ-1361002

Acceptance criteria:
- The two RULES.md files and `99_mdtm_template_generic_task_old.md` hold the new names at those lines and no other line of those three files changed (their diff is three changed lines).
- A direct search finds neither `summary-name` nor `report-name` in `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md`, and the diff of that file is exactly the changed placeholders: three changed lines (1363, 1367, 1425), with `[result-notes-name]` four times and `[quality-notes-name]` once.
- A search for `claudedocs/analysis.md` and `exact/path/to/report.md` in `src/superclaude/core/RULES.md`, `plugins/superclaude/core/RULES.md` and `99_mdtm_template_generic_task_old.md` finds nothing (the scanner does not flag the RULES.md example list, so this direct search is the check).
- Start state: none, launch path unchanged: src/superclaude/core/RULES.md:218

## Phase 6: Add the single briefing line

## Task 9: State the publication exception in the Pragmatic style

Depends on: Task 8

`src/superclaude/output-styles/pragmatic-helper.md` is 9568 characters and the cap is 9600 (`HELPER_MAX_CHARS`, `src/superclaude/cli/pragmatic_helper.py` line 20), so nothing can be added to the helper copy. The sentence "Claude Code does reject a new .md file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS (in any letter case), so never give a saved file one of those names." at `src/superclaude/output-styles/pragmatic.md` line 313 is pinned word for word by `tests/cli/test_pragmatic_helper.py` (lines 23 to 26 and 62) and `tests/hooks/test_pragmatic_subagent.py` (line 63) and stays unchanged. Edit `src/superclaude/output-styles/pragmatic.md` only: add one new paragraph after the closing helper marker at line 340, outside every helper block, saying that a skill's script publication step, which renames an allowed draft such as `REPORT.md.draft` to the final name, may create that name, and that a helper never uses Write for it. This is the single briefing location; do not add the line to the worker contract or the coordinator skill. The paragraph is outside every helper block, so the exception reaches main sessions only and helpers never receive it (R1:R-4). Then run `uv run python src/superclaude/cli/pragmatic_helper.py --check` and `git diff --stat src/superclaude/output-styles/pragmatic-helper.md`; the helper copy must be unchanged. If `--check` demands a regenerated helper copy, stop and report instead of trimming other helper text.

Covers: REQ-1361001

Acceptance criteria:
- `pragmatic.md` carries the new paragraph outside every helper block, `pragmatic-helper.md` is byte-for-byte unchanged, and `uv run python src/superclaude/cli/pragmatic_helper.py --check` exits 0.
- The sentence does not strip or alter Claude Code's note, and states that a rename by script is the only allowed creation of the final name.
- `uv run pytest tests/cli/test_pragmatic_helper.py tests/hooks/test_pragmatic_subagent.py tests/commands/test_pragmatic_plain_english.py tests/commands/test_plain_language_rule.py tests/commands/test_sweep_command.py tests/cli/test_ask_format.py -q` passes (R1:R-6).
- The new repository-wide guard test of Task 2 reports no violation in the two style files.
- Start state: none, reads no runtime id at start: src/superclaude/output-styles/pragmatic.md:313

## Phase 7: Turn the guard green and finish the regression suites

## Task 10: Finish the guard, add the mutation test and run the named suites

Depends on: Task 9

In `tests/skills/test_issue_worker_agents.py` finish the allowlist from the real repository scan so the repository-wide test of Task 2 passes with only narrow, justified entries (read-only mentions such as `agents/evidence-validator.md`, Python-written `summary.md`/`summary.json` of the cli-eval run reporter, template references such as `refs/report-template.md`, and existing index files that are edited and not created). Record in ./artifacts/t10-allowlist.md, per allowlist entry, why the line is not a creation instruction; a real write instruction found in a file outside the allowed files is not allowlisted: stop and report it. Add a mutation test: take the real text of `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md` and of `src/superclaude/agents/pm-agent.md`, reintroduce a refused write (a Write of `REPORT.md`; the pre-change step 10 wording "written `REPORT.md`" on a line that also holds the words "manifest advance"; the troubleshoot line 531 wording "before writing `REPORT.md`" on a line that also holds "The agent Reads"; a `summary-<timestamp>.md` line; a mixed-case `Findings.MD` line) into a temporary copy, and assert the scanner flags each; assert the unchanged text is clean once the allowlist is applied (R1:R-3). Update any other test that fails only because it pinned the old wording of the changed instruction text, and list each such change in ./artifacts/t10-pinned-tests.md (state `none needed` when none).

Covers: REQ-1361002, REQ-1361003, REQ-1361006

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_worker_agents.py -q` passes, including the repository-wide test that failed in Task 2, the mutation cases, and a test that every allowlist entry has a justification.
- `uv run pytest tests/skills tests/troubleshoot tests/cli/reflect tests/audit tests/review tests/cli/test_pragmatic_helper.py tests/hooks/test_pragmatic_subagent.py tests/commands/test_pragmatic_plain_english.py tests/commands/test_plain_language_rule.py tests/commands/test_sweep_command.py tests/cli/test_ask_format.py -q` passes, and `make verify-sync` exits 0 after `make sync-dev` has refreshed the gitignored `.claude/` copies (nothing under `.claude/` is staged).
- `make lint` passes (Ruff and the architecture check).
- ./artifacts/t10-pinned-tests.md exists and names every other test file changed, or says none was needed.

## Phase 8: Live acceptance in both helper types

## Task 11: Run reflect and troubleshoot in a Claude-backed helper

Depends on: Task 10

Create a small valid plan and its spec under ./artifacts/t11-fixture/ (three short files: a spec of two requirements, a tasklist of two tasks that cover them) and a tiny failing case under ./artifacts/t11-fail/ (a four-line script with an assertion that fails, and its command). In one Claude-backed helper run `/sc:reflect --mode pre --spec <spec> --tasklist <tasklist> --output ./artifacts/t11-reflect/` with `--tier 2` so the run is not routed to Tier 1 and a manifest is written (a Tier 1 run writes none; confirm in the reflect skill's engine section that `--t2-engine panel` is the default), and in one Claude-backed helper run `/sc:troubleshoot` on the failing case with `--output-dir ./artifacts/t11-troubleshoot/`. After each run, check the saved transcript of that helper with the issue's scan (the `rg` and `jq` command from the issue's Steps to Reproduce, limited to that helper's transcript file) and write the counts only to ./artifacts/t11-scan.txt.

Covers: REQ-1361004, REQ-1361005

Acceptance criteria:
- `./artifacts/t11-reflect/REPORT.md` and `./artifacts/t11-troubleshoot/REPORT.md` exist and are non-empty; `sha256sum` of the reflect report equals the hash the manifest `./artifacts/t11-reflect/panel/manifest.json` records for `REPORT.md`.
- ./artifacts/t11-scan.txt shows `refused_writes: 0` for each helper transcript, and each helper's final answer is a saved report path, not the report returned as text.
- A run that fails for a reason other than the file name is recorded in ./artifacts/t11-notes.md with its transcript path; the task then ends blocked and is not reported as passed.
- A helper that refuses or skips the `mv` publication, because the Task 9 paragraph does not reach helpers, is recorded in ./artifacts/t11-notes.md with its transcript path and the task ends blocked (R1:R-4).
- When the effective engine of the reflect run is not panel, no manifest exists: the report is published by `mv`, the manifest hash check is recorded as `not run` in ./artifacts/t11-notes.md, and the pull request uses Refs and not Fixes (R1:R-1).

## Task 12: Run reflect and troubleshoot in a GPT-backed tier 2 helper

Depends on: Task 11

Repeat Task 11 with fixtures and outputs under ./artifacts/t12-fixture/, ./artifacts/t12-reflect/, ./artifacts/t12-troubleshoot/, in a GPT-backed tier 2 helper started from an Orca session. This session cannot start Orca workers; when no GPT-backed tier 2 helper is available, write ./artifacts/t12-not-run.md with line 1 `result: not run`, the reason, the coordinator action needed (start a GPT-backed tier 2 helper and run the two commands of Task 11) and `#1361`, and end the task with that file; the run's result is then `partial`, the task does not count as meeting the live reflect and troubleshoot acceptance for the GPT-backed half, and the pull request uses Refs and not Fixes. Use `--tier 2` in the reflect command. Write the scan counts of any run that did happen to ./artifacts/t12-scan.txt.

Covers: REQ-1361004, REQ-1361005

Acceptance criteria:
- Either ./artifacts/t12-reflect/REPORT.md and ./artifacts/t12-troubleshoot/REPORT.md exist with the reflect manifest hash matching `sha256sum` and ./artifacts/t12-scan.txt showing `refused_writes: 0`, or ./artifacts/t12-not-run.md exists with the three items above.
- The file ./artifacts/t12-not-run.md, when present, never states a pass; the final summary of the run says the GPT-backed live check was not run and that the live reflect and troubleshoot acceptance is open for the GPT-backed half.
- No helper transcript of this task is copied into the package; only counts and report paths are recorded.
- When the effective engine of the reflect run is not panel, no manifest exists: the report is published by `mv`, the manifest hash check is recorded as `not run` in ./artifacts/t12-scan.txt, and the pull request uses Refs and not Fixes (R1:R-1).
