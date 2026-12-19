---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261217-230952
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Plain-language rule and one ask format: implementation plan

Source: ./source.md
Goal: Documents that a person must decide on open with a plain-language section, and every question put to a person uses one checkable ask block that the sweep always finds, that a hook can check, and that carries the fields the Decide pipeline and the decisions ledger need, all delivered as one pull request of four commit-sized slices (coverage review, rule and format, sweep and relay, hook).

## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.

## Phase 1: Coverage review before any code (slice 0, working files only)

## Task 1: Freeze the 50-log selection and the miss definition

Write a read-only script `.dev/issues/1298/coverage/select.py` (working file, run with `uv run --no-project python -I`) that picks the 50 most recently modified `*.jsonl` files larger than 1,000,000 bytes directly under `~/.claude/projects/*/` (2,385 files qualified on 2026-12-17, so the proof is not blocked) and writes `.dev/issues/1298/coverage/selection.tsv` with one row per log: path, size in bytes at freeze, frozen byte boundary (that size cut back to the last newline), SHA-256 of the bytes up to the boundary only. The same file records the byte rule and the number of eligible files at freeze time. If fewer than 50 qualify the script stops and reports the proof as blocked; it never falls back to a smaller sample. The script opens logs read-only and writes only under `.dev/issues/1298/coverage/`.

Also write `.dev/issues/1298/coverage/miss-definition.md` before any reader starts. It states what counts as an ask: an assistant message or tool call after which the session waits for a person's answer, decision, approval or choice (the next human record answers it, or the session ends without moving on). A miss is any of: an ask the readers labelled that the sweep does not report; a dropped option or required field; an incorrect merge; an invented ask; an incorrectly settled ask; incomplete coverage reported as complete. A multi-question `AskUserQuestion` whose questions and options all reach the relay is recorded as "grouping lost", not as a miss. Every ask is tagged by form (marker, selection, dispatch, announced file ask, unannounced `Write`, unannounced `Edit`, Bash or script, legacy file key, unmarked chat, other) and by the route that captured it. A file-borne ask counts as detected when the sweep relays an ask for that decision by any route. A historic legacy file question is labelled open or answered from human-answer evidence in the log, never from its own `status` line. An observed form left undetected is a failed criterion; there is no exemption list. Design section 3.7 step 1 and section 4 decision 7 give the source of these rules.

Acceptance criteria:
- `selection.tsv` has exactly 50 data rows, every size is above 1,000,000 bytes, every row has a boundary that ends at a newline and a 64-hex SHA-256 of the bytes up to it, and the header records the byte rule and the eligible count.
- `miss-definition.md` exists and its file time is earlier than every batch file written by Task 2 and Task 3.
- Recomputing the SHA-256 of the first boundary bytes of every log from the recorded `selection.tsv` reproduces the same prefix hashes even when a log has grown since, and a check of the script source shows that it opens logs read-only and writes only under `.dev/issues/1298/coverage/`.

## Task 2: Extract candidate asks from the frozen logs

Depends on: Task 1

Write a read-only script `.dev/issues/1298/coverage/extract.py` that, for each log in `selection.tsv`, lists every assistant message or tool call that precedes a human reply or the end of the session and that holds a candidate signal: a line starting `DECISION NEEDED:`, an `AskUserQuestion` tool use, a Bash `orchestration ask` call, a `Write` or `Edit` tool use whose `file_path` ends `.md`, or a question mark together with a decision keyword (`should I`, `do you want`, `which`, `approve`, `confirm`, `your call`, `decision`, `OQ`) in its last lines. Each entry carries a bounded excerpt (at most 1,500 characters), the record uuid, and the three assistant messages before the next human reply so a form the filter missed can still be seen. Output: five files `.dev/issues/1298/coverage/batch-1-candidates.jsonl` to `batch-5-candidates.jsonl`, ten logs per batch in `selection.tsv` order. The extractor is a superset filter and never judges. It opens every log in read mode only, reads only the bytes up to that log's frozen boundary in `selection.tsv`, and treats the boundary as the end of the log. Design section 3.7 step 2.

Acceptance criteria:
- Five batch files exist, each covering exactly ten logs of `selection.tsv`, and every entry has the log path, the record uuid and an excerpt of at most 1,500 characters.
- A second run produces identical files, and the SHA-256 of the frozen prefix of every selected log still equals its value in `selection.tsv` after the run.
- A check of the script source shows that it opens logs read-only and writes only under `.dev/issues/1298/coverage/`, and no entry comes from a byte past a frozen boundary.

## Task 3: Label every ask with two independent readers per batch

Depends on: Task 2

For each of the five batches, start two reader agents (local sub-agents, one per reader, five batches so ten agent runs) that do not see each other's output. Each reader reads one `batch-<n>-candidates.jsonl` and, where an excerpt is not enough, the log itself, only inside its frozen boundary in `selection.tsv`, in pieces of at most 80 lines in read mode, and writes `.dev/issues/1298/coverage/batch-<n>-labels-a.md` or `-b.md`: for every real ask, its form and route using the tags of `miss-definition.md`, whether it is open or answered (from human-answer evidence in the log inside the boundary; an ask with no answer inside it is open as of the boundary), and for a file-borne ask whether the sweep's detectors (marker line, selection, Orca ask, and the new `Write`/`Edit` route of Task 18) would report it. The coordinator of the run then writes `batch-<n>-settled.md`, settling each disagreement from the log text inside the boundary and recording the settlement. Readers copy no secret, token or credential into any file; labels hold form names, counts and short quotes only. Design section 3.7 step 3.

Acceptance criteria:
- For each of the five batches there are two label files and one settled file, and every disagreement between the two readers has a recorded settlement.
- Every settled label cites a record uuid that lies inside the frozen boundary of its log.
- Every labelled ask has a form from the tag list of `miss-definition.md`; asks that fit no tag are tagged "other" with a one-line description.
- A search of the label and settled files for token-like strings (long base64 or hex runs, `sk-`, `ghp_`, `Bearer `) finds nothing.

## Task 4: Report the coverage numbers and the verdict on the bounded file scan

Depends on: Task 3

Write `.dev/issues/1298/coverage/summary.md` from the settled files: asks per form, misses per form and per route (a miss uses the definition of Task 1; the sweep's own detectors are applied to the records by running `detect_asks` from `src/superclaude/cli/sweep/asks.py` as it stands on the unedited tree, which is the baseline), grouping-lost count, heuristic precision and recall for the unmarked-ask heuristic of the hook (precision is the share of heuristic hits that are real asks, recall the share of unmarked asks that are hits), the share of real asks that the internal-code check (T8 in design section 3.1) would flag, and one verdict line: "FR-040 required" when an observed file-borne ask form is captured by neither an announcement nor a `Write`/`Edit` record, otherwise "FR-040 not required". Recompute the SHA-256 of the first boundary bytes of every selected log and compare with `selection.tsv`; a changed prefix hash fails the proof and the summary says so (a log that only grew past its boundary is not a change). Numbers are reported per form and per route; recall and false positives are never merged into one score.

Acceptance criteria:
- `summary.md` holds the per-form and per-route table, the precision and recall figures, the T8 flag share, the hash comparison result and the verdict line.
- Every observed form has a named capture route or an entry in a "failed criteria" list; there is no exemption list.
- The proof is reported as blocked (not passed) if a prefix hash changed.

## Phase 2: Shared ask definition and the check command (slice A core)

## Task 5: Create the pure ask module

Create `src/superclaude/cli/sweep/ask_format.py`, standard library only (`re`, `shlex`, `dataclasses`, `json`, `typing`, `collections.abc`). Implement exactly the contract of design section 3.1: the constants `MARKER`, `BLOCK_KEYS` (`Category`, `Context`, `Options`, `Recommend`, `Risk`, `Evidence`, `Complexity`, `Prior answer`), `RESERVED_KEYS` (`Decide`, `Deadline`, `Answer`, `Answered`, `Ledger`), `CATEGORIES` (`fact`, `prior-answer`, `open-decision`, `high-stakes`, `owner-only`), `AUTHORITY_LABELS` (read the seven labels from `src/superclaude/core/ISSUE-STANDARD.md` line 13 and copy them in that order), `LIMITS` (`T1_words` 3, `T4_effect_words` 3, `T7_context_chars` 600); the dataclasses `Finding` and `Check`; and the functions `marker_lines` (the body of `_marker_lines` in `src/superclaude/cli/sweep/asks.py:88-108`, moved unchanged, including the even-fence rule), `blocks`, `parse`, `check`, `file_opt_in`, `read_question_arg`, `refusal_text`, with `BLOCK_TEMPLATE` and `QUALITY_TEXT`. Parsing rules, the hard checks T1 to T7, T9, T10, the soft checks T8 and W1 to W6, the flags, the `QUALITY_TEXT` wording and the shape of `parse` (question, options with label and effect, category, context, recommend with label, authority and reason, risk, evidence list, complexity, prior answer, reserved) are in design section 3.1. `refusal_text` always starts with `ask-format:`. `read_question_arg` tokenises with `shlex.split` and never executes; when tokenising fails or the value holds `$(`, a backquote or `$`, it returns the value the old pattern `_QUESTION_ARG` (`asks.py:213`) finds together with the unparsed flag. Do not edit `asks.py` in this task.

Acceptance criteria:
- The module imports only the standard library names listed above, and `python -c` style import of it from a clean interpreter succeeds with no circular import.
- A bare marker line with no field lines checks as valid with the single flag `legacy_marker`; a `fact` block with only `Category`, `Context` and `Evidence` checks as valid; a non-`fact` block missing `Recommend` is invalid with finding T2.
- `parse` returns `category=None`, `evidence=[]` for text with no fields, and returns every field for a full block.
- `read_question_arg` returns the whole text for a `--question "... \"owner words\" ..."` command and for an apostrophe written as `'\''`, and returns the unparsed flag for an unbalanced quote and for a `$(` substitution without executing anything.

## Task 6: Test the ask module

Depends on: Task 5

Create `tests/cli/test_ask_format.py` covering design section 3.1 tests: one passing block per category including a `fact` block with no options and no recommendation; one failing case for each hard check T1, T2, T3, T4, T5, T6, T7, T9, T10; a duplicate key and a duplicate option label; one case for each soft check T8 and W1 to W6 (W5 and W6 are the checks the design added for the `(Recommended)` label and the missing plain-words section); `parse` returns every field including `risk` and `reserved`; the four `read_question_arg` cases of Task 5; a test that parses the module source with `ast` and fails if it imports anything outside the standard library or imports `os`, `subprocess`, `click` or `shutil`. Use the repository's pytest conventions and run with `uv run pytest tests/cli/test_ask_format.py -v`.

Acceptance criteria:
- The file runs green with `uv run pytest tests/cli/test_ask_format.py -v` and contains a failing case for every hard check named above.
- Deleting one hard check from `src/superclaude/cli/sweep/ask_format.py` on a scratch copy makes at least one named test fail (the evidence run is recorded later in Task 28).

## Task 7: Add the `superclaude asks check` subcommand and its import entry

Depends on: Task 5

In `src/superclaude/cli/asks/commands.py` add a `check` subcommand to `asks_group` (`commands.py:72`) as in design section 3.4: `superclaude asks check --stdin --source {stop|subagent-stop|bash|ask-user|write|edit}`. Input is raw text for `stop`, `subagent-stop` and `bash`, the tool input JSON for `ask-user`, `{"file_path","content"}` for `write`, and `{"file_path","old_string","new_string"}` for `edit`; for `edit` it reads the target file read-only (at most 1 MiB, no symlink) and applies the edit only when `old_string` occurs exactly once, otherwise the result is `unavailable`. Output is one JSON line `{"result","findings":[{"id","hard","text"}],"first_line","blocks","refusal"}`; exit 0 whenever the check completed, exit 2 on a usage error; any exception, bad input, unreadable file or timeout prints `{"result":"unavailable",...}` and exits 0. Import `superclaude.cli.sweep.ask_format` in `commands.py` and add the name `superclaude.cli.sweep.ask_format` to `ASKS_MAY_IMPORT` in `tests/engine/test_import_boundaries.py:27-41` with a one-line comment. Build no argv list literal that starts with an Orca verb or `git`, so `tests/engine/test_callsite_static.py` needs no policy entry. Add command tests to `tests/asks/test_asks.py` using `click.testing.CliRunner` (the file already does this for `retire-net`).

Acceptance criteria:
- `uv run pytest tests/asks/test_asks.py tests/engine/ -v` passes, including new tests for a valid block, an invalid block (finding ids and a refusal text starting `ask-format:`), a non-JSON input for `write` (result `unavailable`, exit 0), an `edit` with a unique `old_string` (checked) and an ambiguous one (`unavailable`), and a file over 1 MiB or a symlink (`unavailable`).
- Callers and dependents checked: `src/superclaude/cli/asks/__init__.py` still exports `asks_group` unchanged, and `tests/engine/test_cli.py` and `tests/engine/test_zero_invocation.py` (they import `commands`) pass.

## Phase 3: Plain-language rule, helper sentence and templates (slice A prose; owner switch D1 and D2)

## Task 8: Write the plain-language tests first and record the red run (owner switch D1, D2)

Depends on: Task 5

Create `tests/commands/test_plain_language_rule.py` with test names that contain `plain_language` so a name filter selects them. Cover design section 6: the heading `#### Documents a person decides on` occurs exactly once in `src/superclaude/output-styles/pragmatic.md` and after the heading `#### Decision requests`; the six in-set document names (hold files, review reports, issue summaries, closeout comments, issue bodies, files whose frontmatter holds `ask_format: 1`) and the five out-set names (logs, JSON, ledgers, return contracts, other machine-read files) appear in that subsection; the helper sentence of Task 9 is present in `src/superclaude/output-styles/pragmatic-helper.md`; each of the six template files named in Task 12 and Task 13 contains the heading `## In plain words`. The tests read the rule from the file the owner picks for D2 (the recommended D2-a path is `pragmatic.md`); keep that path in one constant at the top of the test file. Run the tests on the unedited tree and save the output to `./artifacts/red-run.txt` before any edit of Task 9, Task 12 or Task 13.

Covers: REQ-1298002

Acceptance criteria:
- At least four tests are selected by the name filter `plain_language`, and every one fails on the unedited tree; `./artifacts/red-run.txt` shows the failing run and its date.
- A test that fails without the change and passes with it exists for the rule heading, for the document set and for each template section, which is what the criterion on a test that fails without the change and passes with it asks for.
- The file runs after Task 9, Task 12 and Task 13 with all selected tests green (recorded in Task 29).

## Task 9: Edit the output style: ask block prose and the document rule (owner switch D1, D2)

Depends on: Task 8

Edit `src/superclaude/output-styles/pragmatic.md` (read it first; PRs touching it recently were 1313 and 1378). Add, under the existing heading `#### Decision requests` (today lines 113-119) and after its last bullet, the ask block prose between the comment lines `<!-- ask-format:begin -->` and `<!-- ask-format:end -->`: the four bullets of design section 3.6 item 2 (one block as the last part of the message with the DONE / NEXT table above it and its NEXT row reading `Your answer to the question below.`; required keys by category; how to pick the category; the file rule with `ask_format: 1` and the announcement) and the four labelled lines `Keys:`, `Categories:`, `Authority labels:` (the seven labels from `src/superclaude/core/ISSUE-STANDARD.md` line 13, in that order) and `Reserved for issues 917 and 989:` listing exactly the tokens in `ask_format.py` (Task 5). Add a new heading `#### Documents a person decides on` after that section and before `#### Status and wrap-ups`, naming the six in-set and five out-set kinds, the `## In plain words` section (`Background:`, `What each answer does:` with `No answer needed.` as the empty form, `Risks:`; at most 15 lines; technical detail follows unchanged) and the exception that a machine-readable header which a template must keep first stays first, with `## In plain words` as the first prose section after it. Keep every existing rule unchanged.

Covers: REQ-1298001

Acceptance criteria:
- The output style names its document set under the new heading, that is, the rule exists and names its document set, and the Task 8 tests for the heading and the document names pass.
- The four labelled lines between the comment pair equal the constants of `ask_format.py` (checked by Task 11), and no line outside the comment pair is changed except the new heading and its bullets.
- The text of the existing sections `Plain English and writing conventions` and `Decision requests` is unchanged apart from the appended block.

## Task 10: Add the helper sentence and regenerate the helper style (owner switch D2)

Depends on: Task 9

In `src/superclaude/output-styles/pragmatic.md`, after the helper block that ends at the `<!-- helper:end -->` line 92 (the block that starts `Write every named thing`), add a new pair `<!-- helper:begin -->` and `<!-- helper:end -->` holding exactly this bullet (109 characters): `- A file a person decides on opens with background, what each answer does, risks. Return asks to your parent.` Regenerate `src/superclaude/output-styles/pragmatic-helper.md` with `uv run python src/superclaude/cli/pragmatic_helper.py --write` and confirm with `--check`. The generator joins blocks with a blank line and refuses text over `HELPER_MAX_CHARS` = 9600 (`src/superclaude/cli/pragmatic_helper.py:20,63-68`); the helper file is 9,486 characters before this change, so the sentence plus the join leaves 3 characters. If the generator refuses, use the 99-character fallback `- A file a person must decide on opens with a plain part: background, what each answer does, risks.` and record in `./artifacts/helper-fallback.md` that the parent-return rule does not reach helpers; never raise `HELPER_MAX_CHARS`. Also update the assertion in `tests/commands/test_plain_language_rule.py` to the sentence actually shipped.

Acceptance criteria:
- `uv run python src/superclaude/cli/pragmatic_helper.py --check` exits 0 and the shipped sentence is present in `pragmatic-helper.md`.
- The helper file is at most 9,600 characters (`wc -m`), and the generated helper file differs from the old one only by the new sentence.
- The Task 8 test for the helper sentence passes.

## Task 11: Keep the style and the module equal with a test (owner switch D2)

Depends on: Task 9, Task 6

Add to `tests/cli/test_ask_format.py` a test that reads the four labelled lines (`Keys:`, `Categories:`, `Authority labels:`, `Reserved for issues 917 and 989:`) between `<!-- ask-format:begin -->` and `<!-- ask-format:end -->` in the file that holds the ask block prose (the D2-a path is `src/superclaude/output-styles/pragmatic.md`; keep the path in one constant) and asserts they equal `BLOCK_KEYS`, `CATEGORIES`, `AUTHORITY_LABELS` and `RESERVED_KEYS` of `src/superclaude/cli/sweep/ask_format.py`, in order. Do not widen `tests/skills/test_turn_end_marker.py`; its docstring excludes core documents on purpose.

Acceptance criteria:
- The test passes, and changing one token in the module or in the prose on a scratch copy makes it fail.
- Callers and dependents: no other test reads the comment pair; `tests/skills/test_turn_end_marker.py` is unchanged and green.

## Task 12: Add the plain-words section to four templates (owner switch D1)

Depends on: Task 8

Read each template first and add an `## In plain words` section with `Background:`, `What each answer does:` and `Risks:` lines in the template's own placeholder syntax to: `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md`, `src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md`, `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md` (its machine-readable header at lines 9-15 stays first and the section is the first prose section after it), and `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md` (add the section only; its copy of the old marker sentence at line 171 is left unchanged). Find the tests that read each file with a Grep of the file name under `tests/` and run them. The issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md` and `ISSUE-BACKLOG.md` are not changed.

Acceptance criteria:
- Each of the four files holds the heading `## In plain words` exactly once with the three labelled lines, and the Task 8 template assertions for these four pass.
- Every existing test that reads one of the four files passes (names listed in `./artifacts/template-tests.md` with the command run).
- `git diff` of the four files shows only added lines.

## Task 13: Add the section to the two closeout templates and their plugin copies (owner switch D1)

Depends on: Task 8

Edit `src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md` and `src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`, then copy each edited file byte for byte to `plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md` and `plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`. Constraints from the tests that read them: `tests/skills/test_closeout_protocol.py:3695-3719` pins the first line (a `<!-- slots: ... -->` comment that lists every `{{SLOT}}` of the body), the last line (the closeout marker comment), the absence of the words "title" and "release", of em and en dashes, and of home-folder paths and the repository source-tree path text; `tests/commands/test_closeout_command.py:159-176` requires the plugin skill folder to equal the source folder byte for byte. These templates have no title, so the section goes right after the slots comment line, as plain text with no `{{...}}` slot, with `Background:`, `What each answer does:` and `Risks:` lines that avoid the pinned words.

Acceptance criteria:
- `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -v` passes.
- All four files (two source, two plugin) hold the heading `## In plain words` once and the two plugin files are byte-identical to their source files (`cmp` prints nothing).
- The Task 8 template assertions for the closeout templates pass.

## Phase 4: Amend the worker contract (slice A contract)

## Task 14: Amend WC-20 at its five edit sites and update its test pins

Depends on: Task 9

Edit `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` as in design section 3.6 (WC-20 amendment), with these final words; every changed line keeps the literal `DECISION NEEDED:`. In `WORKER-CONTRACT.md` line 73: the heading becomes `**WC-20. A worker that needs the owner or the coordinator ends its message with an ask block.**`; the sentence becomes the following (this is the new marker sentence that the launch prompt carries word for word):

```text
end that message with an ask block whose first line starts exactly `DECISION NEEDED:` at the start of the line, followed by the question and, for a choice, the options.
```

then one added sentence `The lines under the marker follow the ask block of `~/.claude/output-styles/pragmatic.md`, section Decision requests.`, then the existing sentence `The launch prompt carries this same sentence word for word, and a test keeps the two equal.`, and last `This is the line the sweep matches; besides a file whose frontmatter holds `ask_format: 1`, nothing else counts as an ask, so a worker never relies on free text.` Line 75: the id list adds `ask1:<session id>:tu:<tool use id>#<n>` for an ask found in a file write. Line 152 (S14): `whose last turn ends in an ask block that starts with a `DECISION NEEDED:` line (WC-20)`. In `launch-prompt.md` line 24: the same sentence as the contract, word for word. Update the pins: `tests/skills/test_worker_contract.py` lines 334 and 335 (heading and sentence) and 349 (the S14 paragraph) change to the new words while 336 and 347 stay; in `tests/skills/test_launch_prompt_handoff.py` the constant `MARKER_SENTENCE` (lines 240-243) becomes the new sentence and the regular expression at line 273 becomes `end that message with an ask block .*? the options\.`. The four mutation cases at lines 277-291 must still fail on a paraphrase because the sentence keeps `DECISION NEEDED:`, `starts exactly` and `at the start of the line`.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_launch_prompt_handoff.py -v` passes, and the contract and the launch prompt template each hold the new sentence exactly once.
- The 11 other files that copy the old sentence (listed in design section 3.6 and FR-060 of the design's source spec) are not edited: `git diff --name-only` shows none of them.
- Dependents checked: `tests/skills/test_worker_contract.py:2040-2070` (the literal-drop test) passes unchanged.

## Phase 5: Sweep detection of every ask form (slice B core)

## Task 15: Record the golden baseline before any sweep edit

Depends on: Task 5

In `tests/sweep/test_asks.py` add a golden test that runs `detect_asks` (`src/superclaude/cli/sweep/asks.py:338`) over the existing ask fixtures `tests/sweep/fixtures/synthetic-ask-c1-marker.jsonl`, `synthetic-ask-c2-selection.jsonl` and `synthetic-ask-c3-grey.jsonl` and over the inline records that the existing marker, selection and dispatch tests of that file already build, and asserts that the returned ids and the `payload_hash` of each ask (computed with `payload_hash` from `src/superclaude/cli/asks/store.py:63`) equal literal values written into the test. Compute those literals by running the unedited code now, before Task 16 touches `asks.py`. The test also holds a named list, empty at first, of the dispatch fixtures allowed to change because the old reader cut their question (Task 17 fills it).

Acceptance criteria:
- The golden test passes on the unedited tree and lists every fixture it covers by name.
- The literals are present in the test file (not read from a file produced at run time), so a later change of an id or a hash fails the test.

## Task 16: Add the new fields to `AskEvidence` and route the sweep through the shared module

Depends on: Task 15, Task 5

In `src/superclaude/cli/sweep/models.py` (`AskEvidence`, line 213) add the defaulted fields `source_path: str | None = None`, `quality: tuple[str, ...] = ()`, `repairs: str | None = None` and `fields: dict | None = field(default=None, compare=False, hash=False)`, and update the docstring (lines 216-217) to list `marker`, `selection`, `dispatch` and `file`. In `src/superclaude/cli/sweep/asks.py` replace the definition `MARKER = "DECISION NEEDED:"` (line 31) with `from .ask_format import MARKER` so `tests/skills/test_turn_end_marker.py:22` still imports it from `asks`, make `_marker_lines` (line 88) use `ask_format.marker_lines` (keep the name `_marker_lines` as an alias), and update the module docstring (lines 4-10) to list the four shapes. No behaviour changes in this task.

Acceptance criteria:
- The golden test of Task 15 and all of `tests/sweep/` pass unchanged.
- Dependents checked: `tests/sweep/test_classify.py:285` (`marker_ask`) and `tests/sweep/test_report.py:568` (`an_ask`) construct `AskEvidence` without the new fields and still pass; `tests/skills/test_turn_end_marker.py` passes.
- `uv run python -c "import superclaude.cli.sweep.asks"` and `uv run python -c "import superclaude.cli.asks"` both succeed (no circular import).

## Task 17: Use one shared reader for the Orca ask question and tighten the copy rule

Depends on: Task 16

In `src/superclaude/cli/sweep/asks.py` replace both uses of `_QUESTION_ARG` (`_bash_questions` at line 250 and `_dispatch_asks` at line 275) with `ask_format.read_question_arg`; add `_dispatch_all` holding the current body of `_dispatch_asks` without the answered filter, each ask carrying an `answered` flag, and make `_dispatch_asks` return only the unanswered ones so today's output is unchanged. A dispatch ask whose question was read with the unparsed flag carries the quality id `unparsed` and never causes a marker copy to be dropped. Change `is_copy` (line 352): for a marker ask whose block holds field lines it drops the ask only when the whole normalised block (each line stripped, inner whitespace collapsed) equals the dispatch question in the same exchange; a bare legacy marker keeps today's first-line rule. Fill the named list of the golden test (Task 15) with the dispatch fixtures whose stored question the old reader cut, if any exist in the fixtures. Add tests to `tests/sweep/test_asks.py`: a question holding `\"owner words\"` inside double quotes and one with an apostrophe written as `'\''` relay whole; an unbalanced quote keeps the full marker copy; a block with field lines is not dropped by a differing dispatch question.

Acceptance criteria:
- The golden test passes with the named list as the only allowed difference, and `uv run pytest tests/sweep/ -v` passes.
- The pull request text will state the upgrade effect (a pending dispatch row whose stored question the old reader cut gets a new hash and is held back as a conflict once); the golden test names those fixtures.

## Task 18: Detect asks written into files from `Write` and `Edit` records

Depends on: Task 17

In `src/superclaude/cli/sweep/asks.py` add `_file_asks(records, session_id, parse_time)` and call it from `detect_asks`, exactly as design section 3.2 step 6. Inputs are assistant `tool_use` blocks named `Write` (text is `input.content`) or `Edit` (text is `input.new_string`) with a string `input.file_path`. It qualifies when `ask_format.file_opt_in` finds `ask_format: <n>` in the leading frontmatter (any file name; an unknown version still counts and carries `unknown_version`), or the legacy form holds (path ends `.md`, leading frontmatter holds `needs_human_decision: true`, its `status` is not `RESOLVED`, the body has a `## Question` heading whose section is the question, flag `legacy_form`); a leading `ask_status: answered` line mints nothing. A reflect `REPORT.md` header, a `return-contract.yaml` and a tasklist with a `## Reflect Verdict State` section mint nothing. Pair each tool use with its result as the dispatch detector does (`asks.py:283-291`): an error result is not an ask, a result whose text holds the prefix `ask-format:` (a hook denial) is not an ask, no result gives the flag `delivery_unknown`. A later human reply settles it (`asks.py:118-121`). The id is `ask1:<session>:tu:<tool use id>#<n>` with `n` counting blocks in that tool input from 0 (`#0` always written); `kind` is `file`; `question` is the block text from the marker line; `source_path` is `input.file_path`. The detector reads only records already parsed from the transcript tail: no file, folder or Orca call.

Acceptance criteria:
- New tests in `tests/sweep/test_asks.py` pass: a `Write` with the opt-in line (also a non-`.md` name), an `Edit` whose `new_string` itself holds the opt-in, the legacy form, the three negative fixtures (no ask), `ask_status: answered` (no ask), an error result and a hook-denied result (no ask), a missing result (ask with `delivery_unknown`), and one `Write` with two blocks giving two asks `#0` and `#1`.
- A `Write` or `Edit` whose content holds the opt-in line but no live marker block, and is not the legacy form, mints no ask.
- Existing marker, selection and dispatch ids are byte-identical (the golden test of Task 15 passes).

## Task 19: Dedupe announcements, link repairs, and attach quality and fields to every ask

Depends on: Task 18

In `src/superclaude/cli/sweep/asks.py` finish `detect_asks` as design section 3.2 steps 7 to 10 describe. Announcement dedupe: for a file ask, when a marker or dispatch ask in the same exchange (no human reply between) has an `Evidence:` line naming the file's path and its normalised block equals the file's block, remove the announcement and keep the file ask under its id; when that announcement is a dispatch ask that is answered (use `_dispatch_all`), remove the file ask too; unequal texts keep both; a file ask with no announcement gets `unannounced`. Repair link: for two asks in one exchange with the same first-line key, every option label and effect of the earlier block kept, the earlier failing a hard check and the later passing, and an observed refusal record between them (a user-side record starting `Stop hook feedback` that holds `ask-format:`, or an error tool result holding it), the later ask gets `repairs=<earlier ask id>`; no ask is removed because of a repair. Quality: set `quality` on each ask from `ask_format.check` (marker and dispatch: block text; file: block text plus the file flags; selection: option-effect findings, `multi_question` when more than one question, and the missing `(Recommended)` label finding, set in `_selection_asks` where the question list is known). Fields: `fields = ask_format.parse(question)` for marker, dispatch and file asks; for selection asks `category` is `None` and `evidence` is `[]`.

Acceptance criteria:
- New tests in `tests/sweep/test_asks.py` pass: an equal announcement leaves one ask under the `Write` id and a differing one leaves two; an answered announcing dispatch ask removes the file ask; a block split by a tool call and an unbalanced fence are relayed with their quality list; a bare legacy marker gets only `legacy_marker`; a selection ask with two questions gets `multi_question`.
- A repair rescan test: observe a malformed ask and then its linked repair, and the earlier ask stays in the output (nothing is removed because of a repair); a rewrite prompted only by a warning (no refusal record) gives two asks and no link.
- Callers checked: `src/superclaude/cli/sweep/probes.py:951` still receives a tuple of `AskEvidence`, and `uv run pytest tests/sweep/ -v` passes.

## Phase 6: Carry the new fields to the report, the ledger and the relay (slice B flow)

## Task 20: Add the four fields to the report and the contract, and update the schema pins

Depends on: Task 19

In `src/superclaude/cli/sweep/report.py` add to each `asks[]` entry (`report.py:1037-1063`) the keys `source_path` (sanitised string or `None`), `quality` (list of sanitised ids), `repairs` (sanitised string or `None`) and `fields` (the parsed dict with every string sanitised, or `None`; a small helper may sanitise recursively). `report.py` may import only `models` from the sweep package, so it imports nothing new. In `src/superclaude/cli/sweep/contract.py` add `asks[].source_path`, `asks[].quality`, `asks[].repairs` and `asks[].fields` to `CONSUMED_FIELDS` (line 24). Update `tests/sweep/test_cli_contract.py` (the exact key set of `asks[]` at lines 1034-1048, using the file's own type syntax for a free-form object or `None`) and `tests/sweep/test_relay_contract.py` (the consumed-field pins), and add a report test that an ask with a source path, a quality list and a repair link is serialised with those keys.

Acceptance criteria:
- `uv run pytest tests/sweep/test_cli_contract.py tests/sweep/test_relay_contract.py tests/sweep/test_report.py tests/sweep/test_classify.py -v` passes, including the import-boundary test for `report.py` (`tests/sweep/test_classify.py:2432-2436`).
- `tests/observe/test_sweepfile.py` passes unchanged (the observer drops `asks` after parsing).

## Task 21: Store the new fields outside the hash and print them in the relay message

Depends on: Task 20, Task 7

In `src/superclaude/cli/asks/store.py` `observe` (line 104) add `source_path`, `quality` (list) and `repairs` to the new-row dict (lines 142-155) and refresh them from the ask on every later observation (lines 158-169); do not touch `payload_hash` (lines 63-70) and keep `LEDGER_VERSION` 1 (old rows lack the keys and every read uses `.get`). In `src/superclaude/cli/asks/relay.py` `format_body` (line 330) add `File: <path>` after the `Kind:` line when `source_path` is set, then after the option lines `Quality: <plain words, comma separated>` when `quality` is not empty (plain words from `QUALITY_TEXT` in `superclaude.cli.sweep.ask_format`, an import already allowed by Task 7), then `Repair of: <id>; the earlier ask also remains pending` when `repairs` is set, then the existing duplicate line. Keep the first line `[ASK-RELAY] <ask id>` unchanged. Add tests to `tests/asks/test_asks.py`: a malformed ask observed, its linked repair observed, a complete rescan with both present: neither row becomes `reply_observed` until a person's reply record exists, and the second relay body holds the `Repair of:` line; a warning-only rewrite gives two asks and no link; the relay body prints `File:` and `Quality:`; the `payload_hash` of a row stored before the change is unchanged and a refresh of the new fields never sets `conflict`.

Acceptance criteria:
- `uv run pytest tests/asks/ tests/sweep/ tests/engine/ -v` passes, including the new tests and every existing observe, relay and sentinel test.
- Dependents checked: the 20 or more callers of `store.observe` in `tests/asks/test_asks.py` and `tests/paid/test_terminal_asks_real.py` are unchanged and pass or are skipped as before; `relay.send` (`relay.py:478`) is the only caller of `format_body`.
- The relay message for a bare legacy marker prints `Quality: legacy marker, no fields` and no list of missing keys.

## Phase 7: Replay proof and the conditional file scan (slice B proof)

## Task 22: Build the sanitised replay fixture and its test

Depends on: Task 4, Task 19

From the settled labels of Task 3 build `tests/sweep/fixtures/ask-format-coverage.jsonl`: one JSON object per line `{"example","form","route","expect","records":[...]}` with at least one sanitised example for every form observed in slice 0 (names, paths and secrets replaced; scan every example for token-like strings before writing), the three negative examples of the file detector, one short-session example and one helper-transcript example each labelled as such, and the `ask_format: 1` form as examples labelled `synthetic` that are never counted as replay evidence. The replay reads tool-input content from the frozen logs, never today's files. If the 50 logs hold no file-borne ask, the fixture header says file capture rests on synthetic fixtures only. Add a test to `tests/sweep/test_asks.py` that replays each example through `detect_asks` and asserts exactly one ask of the expected kind with every field of its question intact (and no ask for a negative example). No `KNOWN_MISSES` table is kept.

Acceptance criteria:
- The replay test passes for every example and fails if one example is changed so a field is dropped.
- A scan of the fixture finds no token-like strings and no real user or host names; synthetic examples carry the label `synthetic`.
- If slice 0 observed a form with no detector, the test names it as a failed criterion instead of skipping it.

## Task 23: Build the bounded changed-file scan only if the review requires it

Depends on: Task 4, Task 19

Read the verdict line of `.dev/issues/1298/coverage/summary.md`. If it says "FR-040 not required", write `./artifacts/fr040-decision.md` with that verdict and the reason, change nothing else, and finish. If it says "FR-040 required", extend `src/superclaude/cli/sweep/probes.py` (the worktree state is read at `probes.py:1139-1180`, `WorktreeState.changed_paths`) with a scan that reads only uncommitted Markdown paths in each scanned worktree under `.dev/` but not under `.dev/tasks/done/` or `.dev/tasks/archive/`, at most 262,144 bytes per file and 40 files per worktree, follows no symlink, refuses any path outside the worktree, and reads each admitted file whole. A worktree whose status could not be read, or whose candidate files exceed the caps, is not scanned for file asks and the sweep adds `worktree:<path>` to `ask_coverage.excluded_rows` (`report.py:953`). Scan-only rows carry `row_id = worktree:<path>` and a string `project_key`; a row without both is rejected. Their id is `file1:<first 16 hex of sha256(worktree path, a NUL byte, relative path)>#<n>` and never the `ask1:<session>:` form (`store._excluded` at `store.py:96-101` reads that segment as a session). Add the tests of design section 3.2 and decision 4, including that a worktree with an unreadable status holding a pending scan-only row closes it as `coverage_excluded`, never `reply_observed`.

Acceptance criteria:
- When the verdict is "not required", `./artifacts/fr040-decision.md` exists and `src/superclaude/cli/sweep/probes.py` is unchanged.
- When the verdict is "required", the new tests pass, `tests/sweep/test_probes_allowlist.py` passes, and a chat ask in another session still closes normally.

## Phase 8: The hook (slice C, last and separately revertible)

## Task 24: Write the hook script and its tests

Depends on: Task 7

Create `src/superclaude/hooks/scripts/ask-format-check.sh` with file mode 755, following `src/superclaude/hooks/scripts/worker-stop-guard.sh` (read it first; lines 14-38 for the `umask 077`, `set -u -o pipefail`, `exec 2>/dev/null` and exit-0 trap, lines 45-114 for the mode resolver) and design section 3.5. The event is the first argument (`stop`, `subagent-stop`, `pre-tool`). Mode: the file `~/.claude/state/ask-check/mode` holding `off` wins, then the variable `SUPERCLAUDE_ASK_CHECK` (`off`, `log`, `warn`, `enforce`), then the file holding `log`, `warn` or `enforce`, default `warn`; an invalid or unreadable value is `log`; a symlinked mode file is unreadable. Cheap filter before any `jq` or Python: shell `case` tests on the raw input for `DECISION NEEDED:`, `orchestration` together with `ask`, `AskUserQuestion` or `ask_format:` on `pre-tool`, and for `DECISION NEEDED:` on `stop` and `subagent-stop`; otherwise exit 0 (a `stop` with no marker runs only the unmarked-ask heuristic: the last three non-blank lines hold a question mark and one of `should I`, `do you want`, `which`, `approve`, `confirm`, `your call`, `decision`, `OQ`; a hit writes one `heuristic` log line and nothing else; the keyword list is a variable in the script header). After the filter one `jq` call extracts the fields and the script calls `superclaude asks check --stdin --source <stop|subagent-stop|bash|ask-user|write|edit>` under `timeout 4` when `timeout` exists. Output by mode as the table in design section 3.5: `warn` prints `{"hookSpecificOutput":{"hookEventName":"PreToolUse","additionalContext":"<refusal text>"}}` for `pre-tool` findings and only logs at `stop` and `subagent-stop`; `log` only logs; `enforce` (never selected by this work) prints `permissionDecision` `deny` with the reason for hard `pre-tool` findings and `{"decision":"block","reason":"..."}` at `stop` only when `stop_hook_active` is false and a hard finding exists, and `subagent-stop` never blocks. Any missing `jq`, unreadable payload, missing `superclaude`, timeout or non-zero exit is `unavailable`: log it when the log is writable, print nothing, exit 0. Log file `~/.claude/state/ask-check/log.jsonl`, one JSON line per checked ask with `ts`, `event`, `session_id`, `agent_type`, `mode`, `result`, `findings` (ids only) and `first_line` cut to 120 characters, and no other ask text; when the file exceeds 1,048,576 bytes rename it to `log.jsonl.1` first. Create `tests/hooks/test_ask_format_check.py` that runs the script in a temporary `HOME` with a stub `superclaude` executable on `PATH` that returns canned JSON: each mode with a good block, a bad block and `stop_hook_active` true with a bad block; `warn` prints the context and never denies; `enforce` denial reason starts `ask-format:`; `subagent-stop` never blocks; a `stop` with no marker never starts the stub; the unmarked heuristic writes a log line only; `Write` with the opt-in after a byte-order mark, with an unknown version and with the opt-in but no `## In plain words`; `Edit` with a unique and with an ambiguous `old_string`; Bash `orchestration ask` good, bad and with `$(`; `AskUserQuestion` with an option lacking a description and with two questions; fail-open with `superclaude` absent from `PATH` (exit 0, `unavailable` logged); the log line holds only ids and a first line of at most 120 characters; the heuristic keyword list equals the list above.

Acceptance criteria:
- `uv run pytest tests/hooks/test_ask_format_check.py -v` passes and the script is executable (the test checks the execute bit).
- In `warn` mode no tool call is ever denied and no `Stop` is ever blocked in any test; the default mode with no state file and no variable is `warn`.
- The script never writes the mode file and never selects `enforce`.

## Task 25: Register the hook and add it to the installer list

Depends on: Task 24

Add three entries to `src/superclaude/hooks/hooks.json`, appended to the existing lists: on `PreToolUse` a new entry with matcher `^(Bash|AskUserQuestion|Write|Edit)$` running `~/.claude/hooks/ask-format-check.sh pre-tool` with timeout 5; on `SubagentStop` an entry running `~/.claude/hooks/ask-format-check.sh subagent-stop` with timeout 5 and `"async": true` (it only logs, like the existing freshness entry); on `Stop` an entry running `~/.claude/hooks/ask-format-check.sh stop` with timeout 5 (the Stop list today holds only `worker-stop-guard.sh`). Add `ask-format-check.sh` to `_FRESHNESS_SCRIPTS` in `src/superclaude/cli/install_hooks.py` (list at lines 42-105) with a comment line in the style of its neighbours, because `make verify-sync` fails when a script in `src/superclaude/hooks/scripts/` is missing from that list. Do not edit `plugins/superclaude/hooks/hooks.json`. Create `tests/hooks/test_ask_format_check_registration.py` on the pattern of `tests/hooks/test_worker_stop_guard_registration.py`: the three entries exist with the matcher and timeouts above, the script is in `_FRESHNESS_SCRIPTS`, the file mode is 755, and no plugin assertion is made. Run `tests/cli/test_install_hooks.py` and the other registration tests under `tests/hooks/`.

Acceptance criteria:
- `uv run pytest tests/hooks/ tests/cli/test_install_hooks.py -v` passes.
- The `Hooks Cross-Consistency` and `Installer Registration` sections of `make verify-sync` report no drift for the new script (checked in Task 29).
- `git diff --name-only` shows no change under `plugins/superclaude/hooks/`.

## Task 26: Record that the hook routes are unproven

Depends on: Task 25

Write `./artifacts/hook-routes-unproven.md`. It lists every route the hook relies on (`Stop` fields `last_assistant_message` and `stop_hook_active`; `SubagentStop`; `PreToolUse` input for `Write`, `Edit`, `Bash` and `AskUserQuestion`; passing an argument in a hook command string; what a refusal leaves in the transcript; whether any non-blocking channel back to the model exists at `Stop`) as unproven against the installed Claude Code, states that the probe could not run in this session because the launch guard blocks starting another session and touching hooks or settings, gives the probe procedure of design section 4 decision 9 (a disposable local session with a capture-only hook through a throwaway settings file that writes each event's input to a file, plus the Claude Code version) for the owner or a later session, and states that `enforce` must not be switched on before the probe. Do not run the probe and do not edit hooks or settings.

Acceptance criteria:
- The file lists every route above as unproven and names the reason the probe did not run, so no report counts an `unavailable` or absent hook route as a pass.
- No file under `~/.claude/` and no settings file was written by this task.

## Phase 9: Freeze constants, evidence and gates

## Task 27: Freeze the threshold constants from the coverage numbers

Depends on: Task 4, Task 24

Read `.dev/issues/1298/coverage/summary.md`. In `src/superclaude/cli/sweep/ask_format.py` set `LIMITS` (`T1_words`, `T4_effect_words`, `T7_context_chars`) to the values the review supports, or keep 3, 3 and 600 if it supports them, in one change, and record in `./artifacts/limits-freeze.md` the old and new values, the heuristic precision figure (the heuristic may be proposed for blocking only at precision 0.8 or more; this work never blocks on it), the T8 flag share, and the hook cost target of 50 ms for the shell filter (an estimate, not measured here). Update the tests of Task 6 and Task 24 if a value changes.

Acceptance criteria:
- `./artifacts/limits-freeze.md` exists with the three constants, the figures from the summary and a one-line statement that no value was changed after the review without a recorded reason.
- `uv run pytest tests/cli/test_ask_format.py tests/hooks/test_ask_format_check.py -v` passes after the freeze.

## Task 28: Record the red-then-green and mutation evidence

Depends on: Task 9, Task 12, Task 13, Task 6, Task 14

Using `./artifacts/red-run.txt` (Task 8) and a green run of the same tests now, record the red-then-green evidence in `./artifacts/mutation-runs.md`. Then, on a scratch copy of the working tree that is never committed, run three mutations and record the failing test names for each: delete the rule heading `#### Documents a person decides on` from `src/superclaude/output-styles/pragmatic.md`; delete one required field line (`Risks:`) from the section of one template of Task 12; delete one hard check from `src/superclaude/cli/sweep/ask_format.py`. Each mutation must make at least one named test fail; if one does not, add the missing test to `tests/commands/test_plain_language_rule.py` or `tests/cli/test_ask_format.py` and repeat. Use a copy made with the repository's own tooling or a temporary directory; do not mutate the real tree and do not commit the copy.

Covers: REQ-1298002

Acceptance criteria:
- `./artifacts/mutation-runs.md` quotes the red run (tests selected and failing on the unedited tree), the green run, and for each of the three mutations the names of the failing tests, so a test that fails without the change and passes with it is shown for the rule, a template and the ask module.
- The real working tree is unchanged by this task (`git status` shows no new modification caused by the mutations).

## Task 29: Run the gates and check the changed files against the allowed list

Depends on: Task 7, Task 10, Task 11, Task 13, Task 14, Task 21, Task 22, Task 23, Task 25, Task 26, Task 27, Task 28

Run `make sync-dev`, then the repository's own gates: `make test`, `make lint`, `make verify-sync`, and `uv run python src/superclaude/cli/pragmatic_helper.py --check`. Save each command's output under `./artifacts/gates/` (copy no secret). If a check fails, fix the cause in the right earlier task's files and run it again; if a check cannot run, record why. Then list the changed files with `git status --short`, `git diff --name-only` and `git diff --cached --name-only` and compare them with this allowed list of 35 paths (36 if Task 23 built the file scan, which adds `src/superclaude/cli/sweep/probes.py`), plus the task package itself:

- `src/superclaude/output-styles/pragmatic.md`
- `src/superclaude/output-styles/pragmatic-helper.md`
- `src/superclaude/core/WORKER-CONTRACT.md`
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`
- `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md`
- `src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md`
- `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md`
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md`
- `src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md`
- `src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`
- `plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md`
- `plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`
- `src/superclaude/cli/sweep/ask_format.py`
- `src/superclaude/cli/asks/commands.py`
- `src/superclaude/cli/sweep/asks.py`
- `src/superclaude/cli/sweep/models.py`
- `src/superclaude/cli/sweep/report.py`
- `src/superclaude/cli/sweep/contract.py`
- `src/superclaude/cli/asks/store.py`
- `src/superclaude/cli/asks/relay.py`
- `src/superclaude/hooks/scripts/ask-format-check.sh`
- `src/superclaude/hooks/hooks.json`
- `src/superclaude/cli/install_hooks.py`
- `tests/commands/test_plain_language_rule.py`
- `tests/cli/test_ask_format.py`
- `tests/skills/test_worker_contract.py`
- `tests/skills/test_launch_prompt_handoff.py`
- `tests/engine/test_import_boundaries.py`
- `tests/sweep/test_asks.py`
- `tests/sweep/test_relay_contract.py`
- `tests/sweep/test_cli_contract.py`
- `tests/sweep/fixtures/ask-format-coverage.jsonl`
- `tests/asks/test_asks.py`
- `tests/hooks/test_ask_format_check.py`
- `tests/hooks/test_ask_format_check_registration.py`

Covers: REQ-1298003

Acceptance criteria:
- Tests, lint and sync pass: the outputs of the full test run, the lint run and the sync check are saved under `./artifacts/gates/` and each exited 0, and the helper style check exited 0.
- Only the allowed files changed: every changed or untracked path is in the list above, is the task package, or lies under `.dev/issues/` or `.dev/brainstorms/` (working files that are never staged), and no path under `.claude/` (except an unchanged settings file) and none under `.dev/issues/` is staged.
- The submit step reruns that listing after staging and checks it against the list plus `.dev/tasks`.
- The comparison is saved in `./artifacts/gates/changed-files.md` with any difference explained.

## Task 30: Write the pull request body

Depends on: Task 28, Task 29

Write `./artifacts/pr-body.md`, the text the submit step will use for the pull request that `/sc:pr-submit --monitor 3` opens against the fork `IronbellyOrg/IronClaude`. Contents, from design section 7: what changed in plain words; the red-then-green and mutation evidence quoted from `./artifacts/mutation-runs.md`; the golden-test fixtures that changed, by test id, with the one-time upgrade effect of the shared reader; the coverage-review numbers from `.dev/issues/1298/coverage/summary.md` (counts only, no log text; the design's whole-log hash is read as a hash of the frozen prefix recorded in `selection.tsv`, and the body says so); a statement that the build assumed the owner answers D1-a and D2-a and which tasks move under another answer; a statement that the hook ships in `warn`, that the probe did not run and that every hook route is unproven (link `./artifacts/hook-routes-unproven.md` content); the follow-up issues to propose (relay grouping for multi-question `AskUserQuestion`, linked answer evidence for file asks with issue 989, installed-copy checks for helper reach, plugin mirror parity for the hook scripts). The body names issue 1298 on exactly one line, as `Refs IronbellyOrg/IronClaude#1298` because the owner's two decisions and the unrun probe are open; it uses none of the words close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved next to that issue, and none of them in a commit message. Also write `./artifacts/commit-plan.md`. The submit step follows this commit plan. It assigns every path of the allowed list of Task 29 and `.dev/tasks` to exactly one of three code commits: A (the rule and format slice), B (the sweep and relay slice, with `src/superclaude/cli/sweep/probes.py` when Task 23 built it) and C (the hook slice). It states where the constants freeze of Task 27 goes and holds no commit of coverage data. `tests/asks/test_asks.py` is split by hunk between A (the check command tests) and B (the ledger and relay tests). The last commit holds exactly `src/superclaude/hooks/scripts/ask-format-check.sh`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py` and the two hook test files, with Task 27's edit to a hook test; the check `git show --name-only --format= HEAD` run after it must list exactly that set. The revert set of the hook is defined by those paths, and a review fix to a hook file is its own hook-only commit. The file also gives each commit message, free of the words listed above.

Covers: REQ-1298004

Acceptance criteria:
- `./artifacts/pr-body.md` exists, names the issue on exactly one line with `Refs`, and contains the statements listed above.
- `./artifacts/commit-plan.md` exists and partitions all 35 allowed paths (36 with `src/superclaude/cli/sweep/probes.py`) and `.dev/tasks` over commits A, B and C, with no path in two commits except the named hunk split of `tests/asks/test_asks.py`, and its last commit lists exactly the five hook paths.
- The body says the pull request is opened only through the submit step with the monitor level 3 against `IronbellyOrg/IronClaude`, never against the upstream parent, and that its URL must start with `https://github.com/IronbellyOrg/IronClaude/pull/`.
- No secret, token or personal data appears in the body.
