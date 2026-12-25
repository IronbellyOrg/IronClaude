---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-031141
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Let a repository declare its own checks for /sc:pr-submit (issue 1247)

Source: ./source.md
Goal: Before `/sc:pr-submit` pushes a review fix or a conflict merge, it runs the check commands the repository declares for the changed paths; a Python repository that declares nothing keeps today's gate list unchanged; a change that no command applies to is recorded as exactly that and may still be pushed; a failing command still blocks the push.

## Constraints

- OPEN DECISION A (proposed here, sent to the coordinator as a question before any build; the tasks below assume the proposal): the declaration is the file `.github/pr-submit-checks.conf`. Each rule is one line `<path glob> => <command>`. Blank lines and lines starting with `#` are ignored. A glob is matched against each changed repo-relative path with Python `fnmatch.fnmatchcase`, so `*` also crosses `/` and `*.sh` matches at any depth. A repository with no declaration is treated as a Python repository, and keeps today's gate list, when the base branch holds a root `pyproject.toml` or any `.py` file (F2). A repository with no declaration and neither of these has no applicable command; one with only a stray `.py` helper keeps the gate list until it declares checks (F2).
- OPEN DECISION B (proposed here, sent to the coordinator as a question before any build; the tasks below assume the proposal): the declaration and the Python marker (F2) are read from the pull request's base branch (`git show origin/<base>:<path>`, the same way `SKILL.md` already reads `.github/branch-roles.conf`), never from the checkout, after a fetch of that ref in the same cycle; a failed fetch fails validation and nothing is pushed (F1). A pull request therefore cannot change or weaken its own checks; a new or edited declaration takes effect only after it is merged into the base branch. The commands still run against the checkout's files.
- Plan decision (smaller of the two options in the analysis file, finding 4): the outcome "no command applies" (no rule matches and VG-5 does not apply, F3) keeps the status string `validated`, because both push conditions (`src/superclaude/pr_submit/fsm.py:239`, `src/superclaude/pr_submit/conflicts.py:1178`) accept only that string; the `validation_completed` run-log event and the end report carry `no_applicable_command: true` and the fixed sentence "No check command applies to the changed paths; no tests ran." No report text may say tests passed for such a cycle.
- Plan decision (F7): a declaration with no rule counts as no declaration, so the Python marker decides. A declaration with at least one rule replaces the Python gate list (VG-1 to VG-4) for every path, so a path no rule matches gets no command (VG-5 aside), also in a Python repository.
- `src/superclaude/pr_submit/conflicts.py` is not changed: `tests/pr_submit/test_conflicts_core.py:2526` allows it to import only `run_validation_gates` from `fsm`. In declared mode the conflict ref calls the new `fsm` function directly; the Python path keeps `conflict_validation_status`.
- The Python default path stays byte-for-byte in behaviour: `run_validation_gates`, `VALIDATION_GATES`, `MANDATORY_GATES`, `is_cross_cutting` and `conflict_validation_status` are not edited, and every existing test in `tests/pr_submit/` keeps passing unchanged.
- The core stays free of shell execution: new `fsm.py` functions take text, lists and results, and run nothing. No line added to `fsm.py` or to `refs/state-machine.md` may contain the standalone words `gh` or `git` (`tests/pr_submit/test_static_grep.py:136`).
- The PR-target check (VG-6), the Wave 0 plan gate, the Wave 0 evidence range check, the Wave 6 guards and the Wave 8 CI wait are not weakened or made conditional on the validation mode.
- Edit only under `src/superclaude/`, `tests/` and `docs/`; never edit or stage a `.claude/` mirror. Run `make sync-dev` after skill or command edits.
- The facts about IronbellyOrg/Coder are reported and unverified: every example taken from them is labelled "reported, not verified" and is tested only on made-up fixture paths. That repository is not read or changed.
- Not in scope: a cross-cutting escalation rule for declared mode (a repository can declare a `*` rule), per-repository overrides of VG-5 or VG-6, and any change to `--frozen-head` or monitor levels.

## Phase 1: Core rules for declared checks

## Task 1: Add the declared-check functions to the core, with tests

Covers: REQ-1247001, REQ-1247002, REQ-1247003, REQ-1247004, REQ-1247005

Add four pure functions to `src/superclaude/pr_submit/fsm.py`, directly after `run_validation_gates` (which ends at line 564). They import only the standard library (`fnmatch`). Do not edit `run_validation_gates`, `VALIDATION_GATES`, `MANDATORY_GATES` or `is_cross_cutting`.

- `validation_mode(declaration_present: bool, python_marker_present: bool) -> str` returns `"declared"` when the declaration exists (whatever the marker says), else `"python_default"` when the Python marker exists, else `"none"`.
- `parse_declared_checks(text: str) -> list[tuple[str, str]]` returns the `(glob, command)` pairs of the declaration in file order. It skips blank lines and lines whose first non-space character is `#`, splits each other line on the first ` => `, strips both sides, and raises `ValueError` naming the line number for a line without ` => ` or with an empty glob or an empty command. An empty or comment-only text returns `[]`.
- `select_declared_checks(rules: list[tuple[str, str]], changed_files: list[str]) -> list[str]` returns, in rule order and without duplicates, each command whose glob matches at least one changed path under `fnmatch.fnmatchcase`.
- `declared_validation_status(selected: list[str], results: dict[str, bool]) -> str` returns `"failed"` when any selected command is missing from `results` or its result is not `True`, and `"validated"` otherwise. An empty `selected` returns `"validated"`: that is the "no command applies" outcome, which the caller records (Task 2). Its docstring says that this string alone never means tests ran. The caller puts the VG-5 command in `selected` whenever VG-5 applies (F3).

Add tests to `tests/pr_submit/test_validation_gate.py`, importing the new names from `superclaude.pr_submit.fsm` beside the existing imports at lines 15-20. Use one made-up declaration text in the test file that mirrors the reported examples (a rule for `.github/contract-tests/*`, a rule for `*.sh`, a rule for `*.md`, and a rule naming a script called `test-85`), under a comment that says the examples are reported, not verified.

Acceptance criteria:
- A repository's checked-in list mapping changed paths to commands is parsed and the applicable commands are selected: a changed `scripts/install.sh` selects only the `*.sh` command; a changed `.github/contract-tests/test-01.sh` selects both the contract-test command and the `*.sh` command, each once, in file order.
- A changed path that no rule matches (for example `LICENSE`) selects `[]`, and `declared_validation_status([], {})` is `"validated"`; a test asserts the docstring states that this does not mean tests ran.
- An applicable command failure blocks: `declared_validation_status` is `"failed"` when a selected command's result is `False`, and also when a selected command has no result at all (missing evidence).
- A malformed line (no ` => `, empty glob, empty command) raises `ValueError` that names the line number.
- `validation_mode(True, True)` and `validation_mode(True, False)` are `"declared"`, `validation_mode(False, True)` is `"python_default"`, `validation_mode(False, False)` is `"none"`.
- The existing Python default is unchanged: every test already in `tests/pr_submit/test_validation_gate.py` (the tests named `test_t501` to `test_t522` and `test_ordered_gate_aggregation`) passes without edits, including the separate lint and format gates and the cross-cutting full-suite escalation.
- `uv run pytest tests/pr_submit/test_validation_gate.py tests/pr_submit/test_static_grep.py tests/pr_submit/test_conflicts_core.py -q` passes (the second file proves the core still has no shell tokens; the third that `conflicts.py` and its import pin are untouched).

## Phase 2: Normal review-fix path

## Task 2: Rewrite the VAL section of the skill to choose and run the repository's checks

Depends on: Task 1

Covers: REQ-1247001, REQ-1247002, REQ-1247003, REQ-1247004, REQ-1247006

Edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`.

In the section `## VAL — the §10 validation gate list (owned by the SKILL, not the core)` (lines 371-383), add a first step "Choose the validation mode" before the gate list, and keep the six existing gate lines (VG-1 to VG-6) word for word as the Python default:

- Read the base branch once per cycle: `<base>` is the pull request's `baseRefName`. First refresh it with `git fetch origin +refs/heads/<base>:refs/remotes/origin/<base>` (F1). If that fetch (F1) or `git rev-parse -q --verify origin/<base>` fails, validation is `failed` with reason `declaration_unreadable` and nothing is pushed. Test for the declaration with `git cat-file -e origin/<base>:.github/pr-submit-checks.conf` and for the Python marker with `git ls-tree -r --full-tree --name-only origin/<base>` (present when a listed path is `pyproject.toml` or ends in `.py`; a failed listing also fails validation, F2); call `superclaude.pr_submit.fsm.validation_mode(declaration_present, python_marker_present)`. `declaration_present` is true when that file exists, unless `parse_declared_checks` returns `[]` for its `git show` text (F7).
- Mode `python_default`: run VG-1 to VG-6 exactly as today; `validation_status := run_validation_gates(results)`. When it is `failed`, the report also prints the two sentences that mode `none` adds below (N1).
- Mode `declared`: read the text with `git show origin/<base>:.github/pr-submit-checks.conf`, parse it with `parse_declared_checks` (a `ValueError` makes validation `failed` with reason `declaration_invalid`), take the changed paths of this cycle (the same paths the Wave 6 fix commit stages), select with `select_declared_checks`, add the VG-5 command to `selected` when VG-5 applies to those paths (F3), run each selected command from the repository root in order, record each command with its exit code, and set `validation_status := declared_validation_status(selected, results)`. VG-1 to VG-4 are not run in this mode (F3); VG-6 (the PR-target check) always applies.
- Mode `none`: `selected` holds only the VG-5 command, and only when VG-5 applies; run it and set `validation_status := declared_validation_status(selected, results)` (F3).
- Mode `none` or `declared` with nothing selected, VG-5 included (F3): run no command. Never report this as a pass of tests: the report line is exactly "No check command applies to the changed paths; no tests ran." In mode `none` the report adds: "This repository declares no checks (no rule in `.github/pr-submit-checks.conf` on `<base>`). Until it does, run the repository's own checks and every required GitHub check yourself, and record that you did." (F7; the interim rule the source reports for the Coder repository, kept until a declaration is merged there).
- Recording: append `validation_started`, then `validation_completed` with the fields `mode`, `declaration_ref` (`origin/<base>` or null), `commands` (a list of `{command, exit_code}`; for the Python default the gate id is the command label), `no_applicable_command` (true or false) and `validation_status`. The end report prints the same.
- Any non-zero command blocks the push in every mode (the sentence at line 373-374 stays). State that a recorded "no command applies" outcome changes nothing after the push decision: the Wave 8 CI wait still runs, and required GitHub checks still gate the merge, which this skill never performs.
- State the format of the declaration in this section (one rule per line `<path glob> => <command>`, `#` comments, `fnmatch` matching where `*` crosses `/`), with one short example labelled "reported for the Coder repository, not verified". Say that a list with no rule counts as no list, and that one rule replaces the Python gate list for every path, so a Python repository must declare its own Python checks (F7).

In the section `## Worktree binding (--worktree <path>)`, bullet "Every command runs in `$WT`" (line 283), add one clause without removing any existing token: each declared command runs as `(cd "$WT" && <command>)`, and the base-branch reads above are `git` calls and so run as `git -C "$WT" ...` under the existing rule.

Add a test function to `tests/pr_submit/test_static_grep.py` that reads `SKILL.md`, isolates the VAL section, and asserts it contains: `.github/pr-submit-checks.conf`, `git show origin/<base>:.github/pr-submit-checks.conf`, `validation_mode`, `parse_declared_checks`, `select_declared_checks`, `declared_validation_status`, `run_validation_gates`, `no_applicable_command`, `declaration_invalid`, `declaration_unreadable`, the exact sentence "No check command applies to the changed paths; no tests ran.", the six `**VG-N**` labels, and that the Worktree binding section contains `(cd "$WT" && <command>)`.

Acceptance criteria:
- The VAL section tells the agent to read the repository's checked-in list from the freshly fetched base branch (a failed fetch fails validation and nothing is pushed, F1), run the applicable commands for the changed paths and record each command and exit code.
- A repository with `.py` files, no root `pyproject.toml` and no declaration runs the Python gate list, never no checks (F2).
- A list with no rule (empty or comments only) on the base branch leaves a Python repository on the gate list, and the section states that a list with rules replaces it for every path (F7).
- The six Python gate lines are unchanged in text (a `git diff` of the section shows them only as context), so the existing default for Python repositories, with separate lint and format gates and the cross-cutting escalation, remains.
- The section says that when no command applies the outcome is recorded explicitly, is not a failure caused by missing Python tooling, is not silently skipped, and is never described as tests passing. Its status is `validated` in modes `none` and `declared` alike, so the push is allowed (F6).
- The section says a failing applicable command still blocks publication and that required GitHub checks still gate the merge regardless of the local selection or a no-applicable-command outcome. VG-5, when it applies, is judged in every mode, and a cycle in which it ran never reports the no-check sentence (F3).
- The section holds the interim rule sentence for a repository that declares nothing (run the repository's own checks plus every required GitHub check and record it), and has the report print it also when the Python gate list fails (N1).
- `uv run pytest tests/pr_submit/test_static_grep.py tests/pr_submit/test_worktree_protocol.py tests/pr_submit/test_skill_parse.py -q` passes, including the new test.
- After `make sync-dev`, `make verify-sync` exits 0.
- Start state: none, launch path unchanged: src/superclaude/commands/pr-submit.md:102

## Phase 3: Merge-conflict path

## Task 3: Give the conflict cycle's VAL the same mode choice

Depends on: Task 2

Covers: REQ-1247001, REQ-1247004

Edit `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`, section `## 6. VAL for a conflict cycle` (lines 132-152). Keep every existing line (Trust limit, Tier 1, Tier 2, the fenced command block, the retry and red-after-retry rules) as the Python default, and add:

- The mode is chosen as in the VAL section of `SKILL.md` (same base-branch reads, same `validation_mode` call), once per conflict cycle.
- Mode `python_default`: unchanged, `validation_status := conflict_validation_status(tier, results)`. A `failed` status also prints the interim-rule sentences of the VAL section (N1).
- Every mode, both tiers (F3): VG-5, when it applies to the merged paths, runs and is judged. In `declared` and `none` modes its command joins `selected` for `declared_validation_status`; in `python_default` a failed or missing VG-5 result makes the status `failed`.
- Mode `declared`, Tier 1: the selected commands are those matching the resolved paths, plus the regeneration rule's own check command when the cycle has one; `validation_status := superclaude.pr_submit.fsm.declared_validation_status(selected, results)`.
- Mode `declared`, Tier 2: every command of the declaration is selected, whatever its glob (a merge is a wide change; this stands where the mandatory full test run stands in the Python default), plus the regeneration rule's check when a `regen:*` path is in the cycle; the status comes from the same function.
- Nothing selected in mode `none` or `declared`, VG-5 included (F3): no command runs, the status is `validated`, `no_applicable_command: true` is recorded on `validation_completed`, and the report line is "No check command applies to the changed paths; no tests ran. CI on the merge head is the test signal."
- The Trust limit bullet gains the words "or the repository's declared commands" in its list of what runs on the merged tree.

Add a test function to `tests/pr_submit/test_conflict_sync_protocol.py` that isolates section 6 of the ref and asserts it contains `validation_mode`, `declared_validation_status`, `conflict_validation_status`, `no_applicable_command`, "Every mode, both tiers" (N2), "every command of the declaration", and still contains `uv lock --check` and `make test`.

Acceptance criteria:
- Section 6 runs the repository's declared commands for a conflict cycle in declared mode and keeps the Python checks, including the mandatory full run for Tier 2, in the Python default.
- A failing or missing result for a selected command gives `failed` (through `declared_validation_status`), so the conflict push gate at `src/superclaude/pr_submit/conflicts.py:1178` still blocks publication. In every mode an applicable VG-5 that fails or has no result also gives `failed`, and a cycle in which VG-5 ran never reports the no-check sentence (F3).
- `src/superclaude/pr_submit/conflicts.py` has no diff.
- `uv run pytest tests/pr_submit/test_conflict_sync_protocol.py tests/pr_submit/test_conflicts_core.py tests/pr_submit/test_conflict_e2e.py tests/pr_submit/test_worktree_protocol.py -q` passes, including the new test.
- After `make sync-dev`, `make verify-sync` exits 0.

## Phase 4: Command text and manual test page

## Task 4: Align the command file, the state text and the manual test page

Depends on: Task 3

Covers: REQ-1247005

- `src/superclaude/commands/pr-submit.md`: in `## Behavioral Flow` (line 102) add one sentence: validation before a push runs the checks the repository declares in `.github/pr-submit-checks.conf` on the base branch, or the Python gate list when a Python repository declares none; the protocol skill holds the rules.
- `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` line 30: change "runs the §10 validation gates (VG-1..VG-6)" to "runs the §10 validation gates (VG-1..VG-6, or the repository's declared checks)". Add no standalone `gh` or `git` word to this file.
- F5: in `src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md` (line 19 and the fallback summary at line 100), when `no_applicable_command` is true the comment says "No check command applies to the changed paths; no tests ran." instead of listing passing validation. In `refs/state-machine.md`, below the quoted INV-016 block (line 204 defines `validated`; the quote stays), add that "tests + lint + format" describes the Python default; otherwise `validated` means no selected command failed or lacks a result, and can mean that no command ran.
- `docs/testing/v5.0.0/user/D07-pr-submit.md` line 291: replace the stale command list with the current one for this repository (targeted `uv run pytest`, `make lint`, then the format check that follows `.ruff-version`: `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/`), and add one sentence that a repository with a `.github/pr-submit-checks.conf` on its base branch runs its declared commands instead and that a "no check command applies" line is an expected, non-failing record. Line 142: replace the citation `SKILL.md:284-288` with a reference to the section by name ("the VAL section of the protocol skill") so it cannot go stale again; leave the rest of the line.
- In the D07 page, add a short example declaration (four rules: contract tests under `.github/contract-tests/`, shellcheck for shell scripts, markdownlint for Markdown, and the early-exit guard script `test-85`) labelled "reported for the Coder repository, not verified against it".

Acceptance criteria:
- The command file names the declaration file and still hands validation to the protocol skill.
- A cycle with no applicable command is disclosed as running no tests in the pull request comment, and `refs/state-machine.md` no longer lets `validated` be read as "tests passed" outside the Python default (F5).
- The D07 page shows the format command that follows `.ruff-version`, no longer cites `SKILL.md:284-288`, and holds the example of the reported Coder checks with the "not verified" label.
- `uv run pytest tests/pr_submit/test_static_grep.py tests/pr_submit/test_skill_parse.py tests/pr_submit/test_worktree_protocol.py -q` passes.
- After `make sync-dev`, `make verify-sync` exits 0.
- On the finished change (F4), `make test` (the full suite), `make lint`, `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` and `make verify-sync` exit 0, and the `uv run pytest tests/pr_submit/test_validation_gate.py -v` output is read to confirm that the made-up declared cases and the existing Python cases passed.
- Start state: none, launch path unchanged: src/superclaude/commands/pr-submit.md:102
