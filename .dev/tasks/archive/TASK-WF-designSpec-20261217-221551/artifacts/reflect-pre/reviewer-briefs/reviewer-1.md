## T1 card excerpt

```yaml
mode: pre
findings:
  - id: F1
    severity: blocking
    claim: "The slice 0 integrity check cannot pass. Task 1 selects the 50 most recently modified logs, so live session logs are in the set; Task 2 and Task 4 require every selected log's SHA-256 to be unchanged after the review and make a changed hash fail the proof. A check on 2026-12-17 found 19 of the 2,386 logs over 1,000,000 bytes modified in the last 60 minutes (6 in the last 5 minutes), and this session's own log is one of them. Tasks 22, 23 and 27 depend on Task 4."
    citation: "plan:34, plan:41, plan:51, plan:69, plan:74; source.md:286, source.md:288"
  - id: F2
    severity: medium
    claim: "Task 20 says 'add a report test' with no file named, and Task 23 says 'add the tests of design section 3.2' with no file named. The natural homes (tests/sweep/test_report.py, a new probes test) are not on the 35-path allowed list that Task 29 enforces, so an executor that picks them fails REQ-1298003."
    citation: "plan:259, plan:293, plan:363-397; source.md:323-335"
  - id: F3
    severity: medium
    claim: "Task 12 gives no placement for the new section in issue-summary.md. tests/skills/test_issue_estimate_claim_wiring.py pins lines 8 to 10 of that template (Complexity, Effort estimate, spec-route) and requires the estimate block to precede '## What the issue asks for'. A section placed at the top breaks that test, and fixing the test is an edit outside the allowed list."
    citation: "plan:161; tests/skills/test_issue_estimate_claim_wiring.py:213-229; src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md:6-18"
  - id: F4
    severity: medium
    claim: "The plan names the slices (A, B, C) only in phase headings. No task or gate cuts commits per slice, so the design's promise that the hook sits last and alone in its own commit and can be reverted with one revert (source.md:343) is not carried by the plan."
    citation: "plan:15, plan:76, plan:299; source.md:343, source.md:349"
  - id: F5
    severity: note
    claim: "Task 8 calls the helper sentence 'the helper sentence of Task 9' and its red-run rule names Tasks 9, 12 and 13; the helper sentence is written in Task 10."
    citation: "plan:114, plan:121, plan:140"
  - id: F6
    severity: note
    claim: "Task 25 verifies with a command that names tests/cli/test_install_hooks.py and the hook files; this run's launch guard refused a shell command that named the hook registration file and the installer file. UNVERIFIED which token the guard matches; the executor may need to run those tests by directory."
    citation: "plan:319; launch guard output of this run"
  - id: F7
    severity: note
    claim: "Task 1 selects logs under every project folder of ~/.claude/projects, not only this repository's. Only counts go into the pull request and labels hold form names and short quotes, but the readers see other projects' sessions."
    citation: "plan:34, plan:24; source.md:286"
domains_touched: [code, tests, docs, config]
S_scope: 35
S_domains: 4
S_dev_density: 0.1154
```

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-17T22:19:38Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1298 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1298

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-221551/TASK-WF-designSpec-20261217-221551.md:30-75

```markdown
## Phase 1: Coverage review before any code (slice 0, working files only)

## Task 1: Freeze the 50-log selection and the miss definition

Write a read-only script `.dev/issues/1298/coverage/select.py` (working file, run with `uv run --no-project python -I`) that picks the 50 most recently modified `*.jsonl` files larger than 1,000,000 bytes directly under `~/.claude/projects/*/` (2,385 files qualified on 2026-12-17, so the proof is not blocked) and writes `.dev/issues/1298/coverage/selection.tsv` with one row per log: path, size in bytes, SHA-256. The same file records the byte rule and the number of eligible files at freeze time. If fewer than 50 qualify the script stops and reports the proof as blocked; it never falls back to a smaller sample. The script writes nothing under `~/.claude/projects/`.

Also write `.dev/issues/1298/coverage/miss-definition.md` before any reader starts. It states what counts as an ask: an assistant message or tool call after which the session waits for a person's answer, decision, approval or choice (the next human record answers it, or the session ends without moving on). A miss is any of: an ask the readers labelled that the sweep does not report; a dropped option or required field; an incorrect merge; an invented ask; an incorrectly settled ask; incomplete coverage reported as complete. A multi-question `AskUserQuestion` whose questions and options all reach the relay is recorded as "grouping lost", not as a miss. Every ask is tagged by form (marker, selection, dispatch, announced file ask, unannounced `Write`, unannounced `Edit`, Bash or script, legacy file key, unmarked chat, other) and by the route that captured it. A file-borne ask counts as detected when the sweep relays an ask for that decision by any route. A historic legacy file question is labelled open or answered from human-answer evidence in the log, never from its own `status` line. An observed form left undetected is a failed criterion; there is no exemption list. Design section 3.7 step 1 and section 4 decision 7 give the source of these rules.

Acceptance criteria:
- `selection.tsv` has exactly 50 data rows, every size is above 1,000,000 bytes, every row has a 64-hex SHA-256, and the header records the byte rule and the eligible count.
- `miss-definition.md` exists and its file time is earlier than every batch file written by Task 2 and Task 3.
- Running the script twice on an unchanged `~/.claude/projects/` gives an identical `selection.tsv`, and a listing of `~/.claude/projects/` shows no file written by the script.

## Task 2: Extract candidate asks from the frozen logs

Depends on: Task 1

Write a read-only script `.dev/issues/1298/coverage/extract.py` that, for each log in `selection.tsv`, lists every assistant message or tool call that precedes a human reply or the end of the session and that holds a candidate signal: a line starting `DECISION NEEDED:`, an `AskUserQuestion` tool use, a Bash `orchestration ask` call, a `Write` or `Edit` tool use whose `file_path` ends `.md`, or a question mark together with a decision keyword (`should I`, `do you want`, `which`, `approve`, `confirm`, `your call`, `decision`, `OQ`) in its last lines. Each entry carries a bounded excerpt (at most 1,500 characters), the record uuid, and the three assistant messages before the next human reply so a form the filter missed can still be seen. Output: five files `.dev/issues/1298/coverage/batch-1-candidates.jsonl` to `batch-5-candidates.jsonl`, ten logs per batch in `selection.tsv` order. The extractor is a superset filter and never judges. It opens every log in read mode only. Design section 3.7 step 2.

Acceptance criteria:
- Five batch files exist, each covering exactly ten logs of `selection.tsv`, and every entry has the log path, the record uuid and an excerpt of at most 1,500 characters.
- A second run produces identical files, and the SHA-256 of every selected log is unchanged after the run.
- No file is written under `~/.claude/projects/` and no excerpt file is placed outside `.dev/issues/1298/coverage/`.

## Task 3: Label every ask with two independent readers per batch

Depends on: Task 2

For each of the five batches, start two reader agents (local sub-agents, one per reader, five batches so ten agent runs) that do not see each other's output. Each reader reads one `batch-<n>-candidates.jsonl` and, where an excerpt is not enough, the log itself in pieces of at most 80 lines in read mode, and writes `.dev/issues/1298/coverage/batch-<n>-labels-a.md` or `-b.md`: for every real ask, its form and route using the tags of `miss-definition.md`, whether it is open or answered (from human-answer evidence in the log), and for a file-borne ask whether the sweep's detectors (marker line, selection, Orca ask, and the new `Write`/`Edit` route of Task 18) would report it. The coordinator of the run then writes `batch-<n>-settled.md`, settling each disagreement from the log text and recording the settlement. Readers copy no secret, token or credential into any file; labels hold form names, counts and short quotes only. Design section 3.7 step 3.

Acceptance criteria:
- For each of the five batches there are two label files and one settled file, and every disagreement between the two readers has a recorded settlement.
- Every labelled ask has a form from the tag list of `miss-definition.md`; asks that fit no tag are tagged "other" with a one-line description.
- A search of the label and settled files for token-like strings (long base64 or hex runs, `sk-`, `ghp_`, `Bearer `) finds nothing.

## Task 4: Report the coverage numbers and the verdict on the bounded file scan

Depends on: Task 3

Write `.dev/issues/1298/coverage/summary.md` from the settled files: asks per form, misses per form and per route (a miss uses the definition of Task 1; the sweep's own detectors are applied to the records by running `detect_asks` from `src/superclaude/cli/sweep/asks.py` as it stands on the unedited tree, which is the baseline), grouping-lost count, heuristic precision and recall for the unmarked-ask heuristic of the hook (precision is the share of heuristic hits that are real asks, recall the share of unmarked asks that are hits), the share of real asks that the internal-code check (T8 in design section 3.1) would flag, and one verdict line: "FR-040 required" when an observed file-borne ask form is captured by neither an announcement nor a `Write`/`Edit` record, otherwise "FR-040 not required". Recompute the SHA-256 of every selected log and compare with `selection.tsv`; a changed hash fails the proof and the summary says so. Numbers are reported per form and per route; recall and false positives are never merged into one score.

Acceptance criteria:
- `summary.md` holds the per-form and per-route table, the precision and recall figures, the T8 flag share, the hash comparison result and the verdict line.
- Every observed form has a named capture route or an entry in a "failed criteria" list; there is no exemption list.
- The proof is reported as blocked (not passed) if a log hash changed.

```

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-221551/source.md:283-290

```markdown
### 3.7 Slice 0: the 50-log coverage review (working files, no product code)

All output goes to `.dev/issues/1298/coverage/` (working files; the issue folder is never staged). Steps:
1. **Freeze** (before any reading): a read-only script picks the 50 most recently modified `*.jsonl` files larger than 1,000,000 bytes directly under `~/.claude/projects/*/` (2,385 files qualify today: `find` count on 2026-12-17, so the proof is not blocked) and writes `selection.tsv` with size and SHA-256 per file, the byte rule, the eligible count and the miss definition (FR-070, FR-072). It writes nothing under `~/.claude/projects/`.
2. **Extract**: a read-only script lists, for each selected log, every assistant message or tool call that precedes a human reply or the end of the session and that holds a candidate signal (marker line, `AskUserQuestion`, an Orca `ask`, a `Write`/`Edit` of a Markdown path, or a `?` with a decision keyword in its last lines), each with a bounded excerpt. The extractor is a superset filter, not the judge: readers also receive the 3 messages before each human reply so an unmarked form the filter missed can still be seen.
3. **Read**: five batches of 10 logs; two independent reader agents per batch label every ask by form and route (FR-072 list), settle disagreements from the log text, and record the settlement (FR-071). The SHA-256 of every selected log is recomputed after the review; a change fails the proof.
4. **Replay**: for each observed form, one sanitised example (names, paths, secrets replaced; secret-pattern scan before writing) goes into `tests/sweep/fixtures/ask-format-coverage.jsonl`, one JSON object per line: `{"example", "form", "route", "expect", "records": [...]}`, plus the three negative examples of FR-030 and one short-session and one helper-transcript example. `tests/sweep/test_asks.py` replays each through `detect_asks` and asserts one ask of the expected kind with every field intact (FR-074). Synthetic examples are labelled `synthetic` and never counted as replay evidence.
5. **Report**: `summary.md` with asks and misses per form and route, heuristic precision and recall, T8 flag rate, and the verdict on FR-040 (builds only if an observed form is captured by neither the announcement nor a `Write`/`Edit` record).
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-221551/TASK-WF-designSpec-20261217-221551.md:157-178

```markdown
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

```

### tests/skills/test_issue_estimate_claim_wiring.py:213-229

```python
def test_summary_template_holds_the_marker_block_and_keeps_the_headline_lines():
    text = TEMPLATE.read_text(encoding="utf-8")
    lines = text.splitlines()
    assert text.count(BEGIN) == 1 and text.count(END) == 1
    assert text.index(BEGIN) < text.index(END)
    assert text.index(END) < text.index("## What the issue asks for")
    assert text.index("- spec-route:") < text.index(BEGIN)
    block = text[text.index(BEGIN) : text.index(END) + len(END)].splitlines()
    assert block[1].startswith("## Effort breakdown (worker estimate, not measured")
    assert block[-2].startswith("- Estimate basis: ")
    assert len([ln for ln in lines if ln.startswith("- Effort estimate:")]) == 1
    assert len([ln for ln in lines if ln.startswith("- spec-route:")]) == 1
    assert len([ln for ln in lines if ln.startswith("- Complexity:")]) == 1
    # the three lines keep their place and form
    assert lines[7].startswith("- Complexity: <simple | medium | complex>")
    assert lines[8] == "- Effort estimate: <hours> hours"
    assert lines[9].startswith("- spec-route: <design | brainstorm>")
```

### src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md:1-33

```markdown
# Summary: #<N> <issue title>

<!-- Optional: keep this line only when issue-worker-t2 handled a complex claim because tier1b is not available to this user; delete it otherwise. -->
Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.

- Issue: <issue url>
- Type: <feature | bug>
- Complexity: <simple | medium | complex> (rubric: `refs/claim.md`)
- Effort estimate: <hours> hours
- spec-route: <design | brainstorm> — <one-line reason> (design: Simple or Medium with a stated acceptance criterion; brainstorm: anything else, and always for Complex, which then hands off to `/sc:design`)

<!-- estimate:begin -->
## Effort breakdown (worker estimate, not measured)

<One line per piece and the Total line, written by the lookup script after the worker returns; leave this block as it is.>

- Estimate basis: <written by the lookup script>
<!-- estimate:end -->

## What the issue asks for

<Two to five sentences, in plain words. Write "Not known yet" when nothing is known.>

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| <path> | <one line> |

## Analysis

<Links to the reports under `.dev/issues/<N>/analysis/` (named like `analyze-<scope>.md`), or "None: the accuracy check found the issue current, so no analysis ran.">
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-221551/TASK-WF-designSpec-20261217-221551.md:255-263

```markdown
## Task 20: Add the four fields to the report and the contract, and update the schema pins

Depends on: Task 19

In `src/superclaude/cli/sweep/report.py` add to each `asks[]` entry (`report.py:1037-1063`) the keys `source_path` (sanitised string or `None`), `quality` (list of sanitised ids), `repairs` (sanitised string or `None`) and `fields` (the parsed dict with every string sanitised, or `None`; a small helper may sanitise recursively). `report.py` may import only `models` from the sweep package, so it imports nothing new. In `src/superclaude/cli/sweep/contract.py` add `asks[].source_path`, `asks[].quality`, `asks[].repairs` and `asks[].fields` to `CONSUMED_FIELDS` (line 24). Update `tests/sweep/test_cli_contract.py` (the exact key set of `asks[]` at lines 1034-1048, using the file's own type syntax for a free-form object or `None`) and `tests/sweep/test_relay_contract.py` (the consumed-field pins), and add a report test that an ask with a source path, a quality list and a repair link is serialised with those keys.

Acceptance criteria:
- `uv run pytest tests/sweep/test_cli_contract.py tests/sweep/test_relay_contract.py tests/sweep/test_report.py tests/sweep/test_classify.py -v` passes, including the import-boundary test for `report.py` (`tests/sweep/test_classify.py:2432-2436`).
- `tests/observe/test_sweepfile.py` passes unchanged (the observer drops `asks` after parsing).
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-221551/TASK-WF-designSpec-20261217-221551.md:289-297

```markdown
## Task 23: Build the bounded changed-file scan only if the review requires it

Depends on: Task 4, Task 19

Read the verdict line of `.dev/issues/1298/coverage/summary.md`. If it says "FR-040 not required", write `./artifacts/fr040-decision.md` with that verdict and the reason, change nothing else, and finish. If it says "FR-040 required", extend `src/superclaude/cli/sweep/probes.py` (the worktree state is read at `probes.py:1139-1180`, `WorktreeState.changed_paths`) with a scan that reads only uncommitted Markdown paths in each scanned worktree under `.dev/` but not under `.dev/tasks/done/` or `.dev/tasks/archive/`, at most 262,144 bytes per file and 40 files per worktree, follows no symlink, refuses any path outside the worktree, and reads each admitted file whole. A worktree whose status could not be read, or whose candidate files exceed the caps, is not scanned for file asks and the sweep adds `worktree:<path>` to `ask_coverage.excluded_rows` (`report.py:953`). Scan-only rows carry `row_id = worktree:<path>` and a string `project_key`; a row without both is rejected. Their id is `file1:<first 16 hex of sha256(worktree path, a NUL byte, relative path)>#<n>` and never the `ask1:<session>:` form (`store._excluded` at `store.py:96-101` reads that segment as a session). Add the tests of design section 3.2 and decision 4, including that a worktree with an unreadable status holding a pending scan-only row closes it as `coverage_excluded`, never `reply_observed`.

Acceptance criteria:
- When the verdict is "not required", `./artifacts/fr040-decision.md` exists and `src/superclaude/cli/sweep/probes.py` is unchanged.
- When the verdict is "required", the new tests pass, `tests/sweep/test_probes_allowlist.py` passes, and a chat ask in another session still closes normally.
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-221551/TASK-WF-designSpec-20261217-221551.md:357-404

```markdown
## Task 29: Run the gates and check the changed files against the allowed list

Depends on: Task 7, Task 10, Task 11, Task 13, Task 14, Task 21, Task 22, Task 23, Task 25, Task 26, Task 27, Task 28

Run `make sync-dev`, then the repository's own gates: `make test`, `make lint`, `make verify-sync`, and `uv run python src/superclaude/cli/pragmatic_helper.py --check`. Save each command's output under `./artifacts/gates/` (copy no secret). If a check fails, fix the cause in the right earlier task's files and run it again; if a check cannot run, record why. Then list the changed files with `git status --short` and `git diff --name-only` and compare them with this allowed list of 35 paths (36 if Task 23 built the file scan, which adds `src/superclaude/cli/sweep/probes.py`), plus the task package itself:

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
- Only the allowed files changed: every changed path is in the list above or is the task package, and no path under `.claude/` (except an unchanged settings file) and none under `.dev/issues/` is staged.
- The comparison is saved in `./artifacts/gates/changed-files.md` with any difference explained.
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261217-221551/source.md:341-349

```markdown
## 7. Order of work, staging and revert

Commit order (spec section 2.4): slice 0 (working files only, nothing committed), then A (rule, format, definition: `ask_format.py`, `asks check`, prose, templates, WC-20 and pins, import entry), then B (sweep, models, report, contract, store, relay, schema pin, fixture, FR-040 only if slice 0 requires it), then C (the hook, last and alone so it can be reverted with one `git revert`).

Dependencies: A before B (the sweep imports `ask_format`); A before C (the hook calls `asks check`); slice 0 before the final constants (decision 7) and before B's fixture; B and C are independent of each other.

Staging: source and test files only, plus `.dev/tasks` (always staged by the plan tooling); never `.claude/` and never `.dev/issues/`. Run `make sync-dev` after editing `src/superclaude/`, then `make verify-sync`; the synced copies are not staged.

Pull request body (spec AC-4): the red/green and mutation evidence; the FR-039 golden fixtures named by test id with the K17 upgrade effect (a pending dispatch row the old reader cut becomes `conflict` once); the statement that the build assumed D1-a and D2-a; the statement that FR-029a did not run and every hook route is unproven; the list of follow-up issues of decision 10. The issue line is `Refs`, not `Fixes`, until the owner's two decisions and the unrun probe are settled.
```

## Coverage slice

| Requirement | Source | Status | Grounding |
|---|---|---|---|
| REQ-1298001 | parsed | covered | Task 9 |
| REQ-1298002 | parsed | covered | Task 8, Task 28 |
| REQ-1298003 | parsed | covered | Task 29 |
| REQ-1298004 | parsed | covered | Task 30 |
| INF-001 | inferred | covered | Task 5 |
| INF-002 | inferred | covered | Constraints |
| INF-003 | inferred | covered | Task 17 |
| INF-004 | inferred | covered | Constraints |
| INF-005 | inferred | covered | Task 8 |
| INF-006 | inferred | UNMAPPED | best Task 6 0.556 |
| INF-007 | inferred | covered | Task 24 |
| INF-008 | inferred | covered | Task 5 |
| INF-009 | inferred | covered | Constraints |
| INF-010 | inferred | covered | Constraints |
| INF-011 | inferred | covered | Constraints |
| INF-012 | inferred | covered | Task 24 |
| INF-013 | inferred | UNMAPPED | best Task 3 0.333 |
| INF-014 | inferred | covered | Task 14 |
| INF-015 | inferred | covered | Task 23 |
| INF-016 | inferred | covered | Task 26 |
| INF-017 | inferred | covered | Constraints |
| INF-018 | inferred | covered | Task 28 |
| INF-019 | inferred | UNMAPPED | best Task 14 0.333 |
| INF-020 | inferred | covered | Constraints |
| INF-021 | inferred | covered | Constraints |
| INF-022 | inferred | covered | Task 30 |
