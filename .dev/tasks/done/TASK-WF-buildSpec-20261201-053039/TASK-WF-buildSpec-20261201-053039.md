---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildSpec-20261201-053039
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Carry an issue's acceptance criteria to reflect (issue 899 build)

Source: ./source.md
Goal: A claim writes the issue's acceptance criteria into the claim summary as plain `REQ-<issue><ddd>` bullets through one deterministic script; plans made from the summary or a design document cite those IDs and a gate line enforces it; reflect's parser, rubric and contract stay as they are.

## Constraints

- Source of truth is `src/superclaude/`. Edit only files there (the template copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` included), in `tests/`, in `plugins/superclaude/skills/sc-workflow-protocol/refs/`, in `.dev/eval-workspaces/sc-reflect/` and in `CHANGELOG.md`. The `.claude/` dev copies are made by `make sync-dev` and are never staged.
- Do not edit workflow's reflect call or Waves 0 and 2 in `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (issue 898 owns them). Do not edit reflect's `SKILL.md`, `refs/report-template.md`, `src/superclaude/cli/reflect/panel_lint.py`, its contract (stays 1.9.0), rubric or parser.
- Do not build the three follow-up issues #973, #974 and #975.
- Installed primitives never name `src/superclaude/` paths: a chain step that runs the script names `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` first and the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` second, and fails open with a warning.
- Python runs through `uv run`; the new script uses the standard library only.

## Phase 1: Pin reflect's requirement-ID rule

## Task 1: Add a test that pins reflect's ID regex and parse-density guard

Create `tests/skills/test_reflect_coverage_parsing.py` (new; no test pins these today). It reads `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md` and `src/superclaude/skills/sc-reflect-protocol/SKILL.md` relative to the repository root. It extracts the line `ID_REGEX = r"..."` of the "Requirement-ID parsing rules" section and asserts it equals `\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b`. It compiles the regex it read and asserts that `REQ-899001` and `REQ-899002` each match as one whole token, that `AC-1` and `REQ-899-1` give no `REQ-899001`-style token (the second yields only `REQ-899`), that an incidental `R-6` matches, and that the same text with U+2011 in place of the hyphen does not. It asserts that Step 1B.2b in `SKILL.md` still names `inferred_count > parsed_count`, `coverage_degraded: parsed-sparse` and the forbidden Tier-1 stop. It also asserts that `coverage-mapping.md` carries the issue-criteria note that Task 2 adds (the test-first failing check).

Acceptance criteria:
- `tests/skills/test_reflect_coverage_parsing.py` exists and runs under `uv run pytest tests/skills/test_reflect_coverage_parsing.py -q`; before Task 2 only the issue-criteria-note assertion fails.
- Changing the `ID_REGEX` line or deleting the parse-density sentence makes the test fail.

## Task 2: Add the issue-criteria note to reflect's coverage-mapping reference

Depends on: Task 1

In `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md`, insert one paragraph after the capture-group list of `ID_REGEX` (the bullet list ending with the `T-\d+` entry, before the paragraph that starts "IDs are extracted from headings"). Its text: "Specs made from a GitHub issue can carry one `sc:issue:criteria` block written by `/sc:issue`. Its `REQ-<issue><ddd>` bullets are ordinary parsed IDs under this regex; no rule in this file changes for them, and the block's marker line holds no ID-shaped token." Change nothing else in the file.

Acceptance criteria:
- `git diff` of `coverage-mapping.md` shows only the inserted paragraph and its blank line; `ID_REGEX`, Pass 1 and Pass 2 text are untouched.
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, `refs/report-template.md` and `src/superclaude/cli/reflect/panel_lint.py` are unchanged, and `tests/skills/test_reflect_coverage_parsing.py` now passes.
- The dependents `tests/unit/test_cli_install.py` and `src/superclaude/commands/reflect.md` still match the file.

## Phase 2: Write the criteria script

## Task 3: Create the issue_criteria.py script

Create `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`: standard library only, shebang and module docstring in the style of `scripts/origin_repo.py`, `argparse` with three commands, explicit exit codes, messages to stderr that never print the issue body. It is the one implementation of the criteria grammar.

Block format written by `extract`: a marker line `<!-- sc:issue:criteria v1 issue=<N> body_sha256=<64 hex> items=<n> items_sha256=<64 hex> -->`, the heading line `## Acceptance criteria (from issue #<N>; written by script, do not edit)`, one plain bullet per item `- REQ-<N><ddd>: <item text on one line>` with a 3-digit ordinal from 001, then `<!-- /sc:issue:criteria -->`. `body_sha256` is the SHA-256 of the UTF-8 bytes of the decoded issue body with no trimming; `items_sha256` is the SHA-256 of the rendered bullet lines joined with a newline (the hash of the empty string for zero items). With zero items the block is the two marker lines only. The marker holds no letters-hyphen-digits token.

Commands:
- `extract --repo <R> --number <N> --out <path>` fetches the body once with `gh issue view <N> --repo <R> --json number,body`; `--body-file <path>` replaces the fetch in tests. It applies the extraction rules, writes the block to `--out` atomically (temporary file in the same folder, then `os.replace`), and prints one JSON line with `issue`, `items`, `body_sha256` and `dropped` (each with `text` and `reason` placeholder or duplicate). On any failure it removes an earlier `--out` file so no stale criteria survive.
- `append --criteria <file> --to <file>` verifies the criteria file first, removes every `sc:issue:criteria` block outside fenced code in the target, and writes the single block where the first one stood, or at the end of the file after one blank line; the write is atomic. It prints `{"status": "appended", "items": n, "replaced": k}`.
- `verify --document <file>` checks one block (paired markers, grammar, `items` equal to the bullet count, matching `items_sha256`) and prints `{"status": "verified", "issue": N, "items": n}`.
- Exit codes: 0 success including zero items; 2 bad arguments, unreadable input or a failed `gh` call; 3 integrity failure (count or hash mismatch, grammar error, unclosed block, more than one block in the criteria file, more than 999 items); 4 no block in the file given to `append --criteria` or `verify`. `append` refuses with exit 3 and writes nothing when the criteria file's bullets do not match its own marker.

Extraction rules, applied in order:
- Sections: a heading (`#` to `######`) or a bold line whose text, after removing `#`, `*`, a trailing colon and any parenthetical, starts with `acceptance` or equals `done when`, `definition of done`, `success criteria`, `expected behavior` or `expected behaviour` (case-insensitive). Several sections merge in document order. Only the issue body is read.
- Section end: a heading section ends at the next heading of the same or a higher level, a bold-line section at the next heading or bold line, and either ends at any sub-heading or bold line that starts with `out of scope`, `non-goals`, `follow-up` or `optional`. `<details>` blocks, fenced code (backticks or tildes; an unclosed fence runs to the end) and HTML comments are skipped. Other sub-headings are skipped: their text is neither an item nor a prefix and the items under them stay items.
- Items: each top-level list item (`-`, `*`, `+`, `N.`, `N)`) is one item with its checkbox and its bullet or number mark removed; indented continuation lines, and unindented lines that follow an item before a blank line, join it with a space; nested items fold into their parent joined with `; `; a section with no list gives one item per paragraph; whitespace collapses to one line and text is never truncated.
- Placeholders dropped when the whole text (case-insensitive, outer punctuation trimmed) is `Not known yet`, `N/A`, `TBD`, `TODO`, `_No response_` or `...`, or only an angle-bracket placeholder; a sentence that merely contains such a word is kept. Checked and unchecked boxes are treated alike.
- Duplicates (normalized: whitespace collapsed, case-folded) are dropped, first kept; ordinals stay contiguous.
- Incidental ID tokens: in each item's text, the hyphen of every token that the pattern `\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b` matches (the same pattern as reflect's `ID_REGEX`) becomes U+2011, and `items_sha256` hashes the rendered text.
- More than 999 items: no block and exit 3.

Acceptance criteria:
- The script runs as `uv run --no-project python src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py extract --body-file <file> --number 899 --out <path>` and prints the JSON line described above.
- The same body always gives the same bytes; every exit code listed is reachable; a zero-item body gives the two-line block; no output line contains the issue body.
- The script contains no `src/superclaude/` path and imports only the standard library.

## Task 4: Add tests for the criteria script

Depends on: Task 3

Create `tests/skills/test_issue_criteria.py` (new). It loads the script from `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` with `importlib` and also runs it as a subprocess to check exit codes. Fixtures are issue bodies copied from the real shapes: a checkbox list under `Acceptance Criteria`; numbered, bulleted and prose `Done when` sections; a bare `Acceptance` heading; a near-miss line `**Done when the build passes**` that must not open a section; `Expected Behavior` prose; an issue-918-shaped section with an `Out of scope` sub-heading and a `<details>` block; `Part A` and `Part B` sub-headings; unindented continuation lines; nested items; fenced code and HTML comments; placeholders; duplicates; a free-form body with no criteria section; zero items; and 1000 items.

Acceptance criteria:
- Each shape yields the expected item list and `REQ-<N><ddd>` IDs; the out-of-scope text and the `<details>` block never become items; a free-form body yields zero items and the two-line block.
- The near-miss line `**Done when the build passes**` opens no section and gives no item.
- The generated IDs all match the `ID_REGEX` read from `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md` at test time, and incidental tokens (`R-6`, `T-1000`, `rows R-1-3`) do not match after the U+2011 replacement.
- The same body twice gives identical bytes; `append` twice leaves one block; a target with two blocks ends with one; a criteria file with a wrong `items_sha256` is refused with exit 3 and the target is unchanged; exit codes 2, 3 and 4 are each reached; 1000 items give exit 3.
- The block contains no checkbox line and no numbered line, using the patterns of `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`.

## Phase 3: Wire the claim and the design chain

## Task 5: Add the criteria steps to claim Wave 4 and name the script in SKILL.md

Depends on: Task 3

In `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, after the Wave 4 paragraph "Missing or empty file: retry the worker once...", add a paragraph for the orchestrator: after the worker returns (and after its one retry) run `"<skill base>/scripts/issue_criteria.py" extract --repo <R> --number <N> --out <D>/criteria.md` and then `append --criteria <D>/criteria.md --to <D>/issue-summary.md`, each through `uv run --no-project python`. A failure of either is one warning line in the final output ("criteria handoff unchecked: <reason>") and never a STOP, because the Wave 3 assignment has already happened. State that a re-claim rewrites the summary from its template and appends again, so the block is replaced in place, and that existing plans keep their byte-exact snapshot. Add the matching warning line to the Final output section's warning list. In `src/superclaude/skills/sc-issue-protocol/SKILL.md`, add the files-inventory row for `scripts/issue_criteria.py` (claim Wave 4: writes the issue's acceptance criteria into the summary) and one clause in claim step 5 naming the two commands. Leave the summary template, the worker's job, the `spec-route` rule, the hours rubric and the create depth mapping unchanged.

Acceptance criteria:
- `SKILL.md` names `scripts/issue_criteria.py` so the two-way inventory check of `tests/skills/test_issue_protocol.py` passes, and stays under 500 lines.
- `refs/claim.md` Wave 4 names `extract` and `append` after the worker and states the warning-only failure rule.
- `tests/commands/test_issue_command.py`, `tests/issue_pipeline/test_brief.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_issue_worker_agents.py`, `tests/skills/test_issue_t1_fallback.py` and `tests/skills/test_issue_orca_worktree.py` still pass.

## Task 6: Carry the block through the design chain in chains.md and claim Wave 5

Depends on: Task 5

In `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, change the rows "Feature, medium" and "Feature, complex": the `/sc:design` step gains `--output <brainstorm dir>/design-spec.md`, a new step after it runs `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/<N>/criteria.md --to <brainstorm dir>/design-spec.md` (project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` when the installed one is missing; on failure print "criteria handoff unchecked" and continue), and the `/sc:workflow` step plans from `<brainstorm dir>/design-spec.md`; the later step numbers shift by one. After the table add a carry rule: the rows are only a suggestion and `/sc:recommend` makes the final pick, so claim Wave 5 step 2 applies `--output` and the append to every `/sc:design` step of the final `next-steps.md` chain, stage chains included, and the planning step after it reads `<design file>` (when the chain has no brainstorm step the design file is `.dev/issues/<N>/design-spec.md`); the append replaces any block already in the design file; no carry is needed for the simple feature row or the watcher's plan stage because those plan from the summary. In `src/superclaude/skills/sc-issue-protocol/refs/claim.md` Wave 5 step 2, add the same rule in one or two sentences, including that the planning step after it reads `<design file>`. The row count stays six and no `/sc:` flag is invented.

Acceptance criteria:
- The two rows carry `--output` on `/sc:design` and the append step; the carry rule paragraph exists, names the installed-first lookup and says the planning step after every `/sc:design` step reads `<design file>`.
- `tests/skills/test_issue_protocol.py` still passes its chain-flag check (every `/sc:` flag exists in its command; `--output` exists in `src/superclaude/commands/design.md`) and its six-row count.
- `tests/skills/test_model_alias_policy.py` and `tests/skills/test_issue_worker_agents.py`, which read `chains.md`, still pass, and the new text contains no `src/superclaude/` path.

## Task 7: Extend the issue-protocol tests for the criteria steps

Depends on: Task 5, Task 6

Extend `tests/skills/test_issue_protocol.py` with assertions that: `SKILL.md` names `scripts/issue_criteria.py`; `refs/claim.md` Wave 4 names `extract` and `append` after the worker; claim Wave 5 step 2 names `--output` and the append for every `/sc:design` step of the final chain, and that the planning step after it reads `<design file>`; the default medium and complex rows of `refs/chains.md` carry `--output` and the append line; the append line names `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` before `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py`; and none of these new texts contains `src/superclaude/`.

Acceptance criteria:
- The new assertions pass, and each fails when the corresponding sentence is removed from the ref.
- The existing assertions in the file still pass unchanged.

## Phase 4: Plan citation rule and gate line

## Task 8: Add the citation rule to the plan template and the gate line, with plugin mirrors

In `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` and, identically, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`, in the HTML comment after the line "Every source requirement maps to at least one task; no requirement is silently dropped.", add: "When the Source holds an `sc:issue:criteria` block, put the IDs a task delivers on one `Covers:` line in that task's body, for example `Covers: REQ-899001, REQ-899003`: one full ID per token, no ranges or shortened forms. Name every block ID on at least one task's `Covers:` line. Write a block ID nowhere else (not in Goal, Constraints or a deferral note; a deferral names the item's text). Restate the criterion's key words in the task's `Acceptance criteria:` bullets." In `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`, add to the schema-min list after the no-checkbox line: "when `source.md` holds an `sc:issue:criteria` block with `items` above 0, every `REQ-` ID that block defines appears on a `Covers:` line inside a `## Task N:` body, and no block ID appears on any other plan line". Then copy the edited skill ref template and `quality-gates.md` to `plugins/superclaude/skills/sc-workflow-protocol/refs/` so those mirrors stay byte-identical. Do not edit `src/superclaude/skills/sc-workflow-protocol/SKILL.md`.

Acceptance criteria:
- The template rule is in the skill ref and in `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`, and the schema-min line is in `quality-gates.md`; `cmp` shows no difference between the three template copies or between `quality-gates.md` and its plugin mirror.
- A `Covers:` line is neither a checkbox nor a numbered line, so the existing no-checkbox rule still accepts it.
- `tests/commands/test_workflow_command.py`, `tests/cli/reflect/test_remediation_source_template.py`, `tests/skills/test_task_workspace_lifecycle.py` and `tests/unit/test_cli_install.py` still pass.

## Task 9: Add tests for the citation rule, the gate line and the mirrors

Depends on: Task 8

Create `tests/skills/test_workflow_criteria_citation.py` (new). It asserts that the template rule and the schema-min line from Task 8 are present in `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` and `refs/quality-gates.md`, and that the two files under `plugins/superclaude/skills/sc-workflow-protocol/refs/` equal their `src/` copies byte for byte, and that `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` equals the skill ref. It also holds a small helper that applies the gate line to sample plan texts (block IDs read from a sample `source.md` block, `Covers:` lines read inside `## Task N:` bodies) and tests four plans: every ID cited on a `Covers:` line (accepted), an ID missing (rejected), an ID only in Constraints (rejected), and a range such as `REQ-899001-899003` (rejected).

Acceptance criteria:
- The presence and mirror assertions pass, and fail when either mirror file is edited without its source.
- The helper accepts the cited plan and rejects the other three.

## Phase 5: Evals, changelog and sync

## Task 10: Add the six reflect eval cases

Depends on: Task 3, Task 8

Under `.dev/eval-workspaces/sc-reflect/cases/` add six case folders, each with `input/spec.md`, `input/tasklist.md` and `expected.yaml`, modeled on `cases/pre-trivial-coverage-gap/`, and register six entries in `.dev/eval-workspaces/sc-reflect/evals/evals.json` (the file holds 44 entries with numeric ids; follow the shape of the existing `pre-trivial-coverage-gap` entry and continue the numbering). The spec of each case is a summary-shaped document with a block produced by `issue_criteria.py`. The cases: `pre-issue-criteria-cited` (a plan that cites every ID; every `REQ-` row matches exactly and `coverage_pct` is 1.0; it also holds one inferred row at containment 0.6 and one below), `pre-issue-criteria-uncited` (the same spec with no `Covers:` lines; `coverage_pct` 0.0 and every `REQ-` row unmapped), `pre-issue-criteria-id-only` (every ID cited but one task leaves out a criterion's behavior; the review must report it), `pre-issue-criteria-id-in-constraints` (an ID only under Constraints; reflect still counts it, a known limit), `pre-issue-criteria-escalation` (valid, cited criteria with three domains or confidence below 0.85; still Tier 2) and `pre-no-block-invariance` (the existing `pre-trivial-coverage-gap` input rerun; every field unchanged).

Acceptance criteria:
- `evals.json` is valid JSON, the six new entries have unique ids and each points to an existing case folder that holds the three files.
- The two spec blocks named in the cases pass `issue_criteria.py verify`.
- No existing case or entry is changed.

## Task 11: Add the changelog entry and sync the dev copies

Depends on: Task 3, Task 5, Task 6, Task 8

Add an entry under the Unreleased section of `CHANGELOG.md`, in the style of the existing entries (heading with the issue number, then bullets): `/sc:issue --claim` now writes the issue's acceptance criteria into the claim summary as `REQ-<issue><ddd>` bullets through `issue_criteria.py`; plans from issues cite them on `Covers:` lines and the workflow gate checks it; `/sc:design` steps in the chains write a file and receive the block; reflect is unchanged (contract stays 1.9.0); issue 898 and follow-ups #973, #974 and #975 are separate. Then run `make sync-dev` so the `.claude/` dev copies carry the new script and edited refs; those copies are never staged.

Acceptance criteria:
- `CHANGELOG.md` has the entry and no other section changed.
- `make verify-sync` reports `src/` and `.claude/` in sync, `make lint` passes, and `git status` shows no staged `.claude/` path.
