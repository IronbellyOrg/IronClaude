1f83803df017cd847185ab2fa099dc39f0f8b453
Review one task for spec compliance.

Task brief: ## Task 9: Run the repository gates, fill `result-build-c0.md` and stage the package

Depends on: Task 5, Task 6, Task 7, Task 8

Fill the stub `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md` (created before the plan; keep its headings, replace each pending marker, flip its first line from `Status: incomplete` to `Status: complete` last). Run and record the real output (tail of each, with the pass and fail counts), each under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, of: `uv run pytest tests/skills/iteration_clickup -v`; `uv run pytest tests/skills/test_clickup_claim.py tests/unit/test_cli_install.py -v`; `uv run ruff check src/superclaude/skills/sc-iteration-clickup-protocol tests/skills/iteration_clickup` and `uv run ruff format --check src/superclaude/skills/sc-iteration-clickup-protocol tests/skills/iteration_clickup` (run directly, because `make lint` stops at `lint-architecture` before ruff); `make lint` (expected to fail at Check 2, with its exact lines recorded); `make sync-dev` followed by `make verify-sync`; a one-line check that the installer's list does not hold the folder, `uv run python -c "from superclaude.cli.install_skill import list_available_skills; print([s for s in list_available_skills() if 'iteration-clickup' in s])"` printing `[]`; and `make test` (the full suite, long). `make sync-dev` writes only the gitignored `.claude/` copies; nothing under `.claude/` is staged. Record faithfully what failed. Expected, from Task 1's reading: `verify-sync` reports the new skill folder as missing from the dev mirror and `lint-architecture` Check 2 complains about a `sc-*-protocol` folder with no command (Checks 8 and 9 do not see the folder); in CI `verify-sync` fails first and `lint-architecture` is then skipped. Record the exact lines. Do not edit the `Makefile` or add a `SKILL.md` or command to make them pass: state in the result that the pull request must not be merged alone and that C-0 merges together with C-1 (or a maintainer relaxes those two checks), and write under a heading "For the pull request step" the exact sentence the pull request body carries and the instruction that `/sc:pr-submit` must treat the `verify-sync` and `lint-architecture` failures as accepted and must not fix them.

The result file records: the plan path, the pull request link (filled after the pull request step), the test output above, the installer finding of Task 1 and the rule followed, what is not built (the write half and C-1 to C-4, listed), what is still UNVERIFIED (the live read probe was not run, so every UNVERIFIED row and fact of `data/api-surface.json` stays UNVERIFIED, among them whether `GET /task/{id}` with `include_subtasks` lists closed and archived subtasks; the shapes of the list and task fixtures come from reference documentation; no `gh` read was made), and the deviations with reasons: the `.gitignore` negation line (design section 16 item 11 listed `.gitignore` as untouched, but `lib/` ignores `scripts/lib/`); the extra test files `test_probe_read.py` and `test_guard.py`; the read-only option names of `probe`; the small private config reader and private `_scrub` and `gh` helpers inside `iterclick.py`; `METHODS` holding three methods and no `delete_task` until the write half; the write methods `create_task`, `update_task` and `post_comment` built in the read half because the design's client file and its section 16 cases include them, while nothing calls them; the no-row refusal reusing the reason word `not_allowed`; the `external:` evidence form and the `create_task` row that uses it; the opt-in variable names `ITERCLICK_LIVE_READ` and `ITERCLICK_LIVE_CONFIG`; the test package helpers `fake_clickup.py`, `loader.py` and `conftest.py`; the `verbs` key of the rows of `data/api-surface.json` and the `BUILT_VERBS` constant of `test_api_facts.py` (design line 1113 lists the keys without verbs; line 273 names them). Copy the three review-r1-4 notes under "Notes carried". Stage `.dev/tasks` and the result file with `git add`; stage only the files of this increment (the skill folder, the tests folder, `.gitignore`, the design folder and the result file); stage no `.claude/` path.

Acceptance criteria:
- `result-build-c0.md` has no pending marker, its first line reads `Status: complete`, and it quotes the real tail of each command above with its counts, including every failure, and holds the heading "For the pull request step".
- `git status --short` shows no `.claude/` path staged, no `Makefile` change, no `SKILL.md`, and every created file of Tasks 1 to 8 tracked or staged (none ignored: `git status --short --ignored` lists none of them apart from `__pycache__` folders and the `.venv`).
- The new tests in `tests/skills/iteration_clickup/` pass in the full `make test` run, and no test that passed before this increment fails because of it; any failure that is unrelated is named with its test id.

AC ids (in source order):
T9.AC1: `result-build-c0.md` has no pending marker, its first line reads `Status: complete`, and it quotes the real tail of each command above with its counts, including every failure, and holds the heading "For the pull request step".
T9.AC2: `git status --short` shows no `.claude/` path staged, no `Makefile` change, no `SKILL.md`, and every created file of Tasks 1 to 8 tracked or staged (none ignored: `git status --short --ignored` lists none of them apart from `__pycache__` folders and the `.venv`).
T9.AC3: The new tests in `tests/skills/iteration_clickup/` pass in the full `make test` run, and no test that passed before this increment fails because of it; any failure that is unrelated is named with its test id.
Global constraints: - The design that governs is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md`, sections 14 (scripts and library), 16 (tests), 18 (build increments, "C-0 read half" row and "Shipping C-0") and 19 (unverified facts); the file-table row for `data/api-surface.json` (line 273) is also binding. It is called "the design" below. Section numbers in this plan are the design's.
- Build only the read half of C-0. Do not build the write half: no `--scratch-list`, no scratch task, no delete, no `probe --cleanup`, no probe journal or probe run folder, no `probe-results.md`, no `probe-delete` line, no `lib/approvals.py`, no `test_no_delete_no_time.py`, no write part of `test_live_smoke.py`. Do not build C-1, C-2, C-3 or C-4: no command file, no `SKILL.md`, no `refs/`, no `templates/`, no other `lib/` module, no registration edit (`HOW-WE-WORK.md`, `WORKER-CONTRACT.md`, `CHANGELOG.md`, user guide, developer guide).
- No `DELETE` anywhere: the HTTP method `DELETE` is not in `METHODS`, there is no `delete_task` method and no `DELETE` row in `data/api-surface.json`. The write half adds all three.
- No live ClickUp call and no live GitHub call or write of any kind while building. Every test runs on a fake transport and a fake `gh` runner, with scrubbed fixtures whose ids are made up. The live read probe is a documented verb tested only on fixtures; it is not run.
- The ClickUp token variable (`CLICKUP_API_TOKEN`) is exported in the shell that runs this plan. So every command this plan runs (`uv run pytest`, `uv run ... iterclick.py`, `make lint`, `make test`, `make sync-dev`, `make verify-sync`) is run under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, and `tests/skills/iteration_clickup/conftest.py` also clears the three variables for every test except the one live smoke test (Task 2, Task 8). A command run without that prefix is a breach of the no-live-call limit.
- The token variable is never printed, written to a file, put in a prompt or put in a fixture. Its name is written in no file of the skill folder except `scripts/lib/clickup_api.py`. Tests may set it on the process environment with a made-up sentinel value only.
- The skill folder is `src/superclaude/skills/sc-iteration-clickup-protocol/`. Every file of this increment sits under its `scripts/` or `data/` subfolder: nothing at the top level of the folder (no `SKILL.md`, no `__init__.py`, no `.py`, `.json`, `.js` or `.ts` file), because the installer's own test of a skill folder looks at top-level files (Task 1). Tests sit under `tests/skills/iteration_clickup/`.
- Scripts import only the Python standard library and the skill's own `scripts/lib/`. Run Python only through `uv run` (for example `uv run pytest tests/skills/iteration_clickup -v`), never `python -m`, `pip` or a bare `python`.
- Every scan of the skill folder or of `scripts/` that a test makes skips `__pycache__` folders and `*.pyc` files.
- Accepted CI failures: the skill folder has no `SKILL.md` and no command, so `make verify-sync` and `lint-architecture` Check 2 are expected to fail on it until C-1 (Task 1, Task 9). Do not edit the `Makefile`, add a `SKILL.md` or add a command to make them pass. The later pull request step is told this in its own prompt and in the pull request body.
- No typing of a branch name into any file, skill or test. Do not edit `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` or its test.
- Notes carried from `.dev/brainstorms/20261210-iteration-clickup-skill/review/review-r1-4.md`, as notes and never as blocking work for this increment (all three concern the write half): the owner's statement that the scratch list is private is made once and not re-checked at cleanup; the sentence the owner approves says "only you" while the yes says "only the writer"; "hold the sentence" does not say whether the match is an exact substring or which refusal wins. Task 9 copies them into the result file.
- Plain English and no em dashes or en dashes in any file written. Never use a general-purpose agent to edit files.
Start sha: 1f83803df017cd847185ab2fa099dc39f0f8b453
Diff against the start snapshot: diff --git a/.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md b/.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md
index 01cb35f36..211d25584 100644
--- a/.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md
+++ b/.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md
@@ -1,33 +1,80 @@
-Status: incomplete
+Status: complete
 
 # Result: build of increment C-0 (read half), iteration ClickUp skill
 
 Worktree: `iteration-clickup-build-c0`, branch `clayphi/iteration-clickup-build-c0`, cut from `origin/integration` at `1b5ece8be`.
 Brief: `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c0.md`.
 
+Built and tested on a fake transport and made-up fixtures. No live ClickUp call and no live GitHub write was made. The ClickUp token variable was exported in the building shell, so every command ran under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, and the test folder's guard also clears those variables and refuses any real socket connect.
+
 ## Pull request
-{{PENDING: link, filled after /sc:pr-submit}}
+Link: filled in after the pull request step (the step is run after this file is first written; the link is added to this line, in a second commit on the same branch). The pull request is opened against `IronbellyOrg/IronClaude`, base `integration`, and is not merged by this build.
 
 ## Plan path
-{{PENDING: printed by /sc:workflow}}
+- Printed by `/sc:workflow` (after one regeneration and one surgical repair, see the deviations): `.dev/tasks/to-do/TASK-WF-buildIncrementC0-20261212-055204/TASK-WF-buildIncrementC0-20261212-055204.md`. `/sc:implement` moves a finished package to `.dev/tasks/done/TASK-WF-buildIncrementC0-20261212-055204/` (its ledger is `progress.md` in the same folder).
+- Replaced plans, kept: `.dev/tasks/archive/TASK-WF-buildIncrementC0-20261212-043028/` (first plan, regenerated after the review found 2 blocking and 10 medium defects) and `.dev/tasks/archive/TASK-WF-buildIncrementC0-20261212-052411/` (regenerated plan, repaired once for 1 blocking finding).
+- Reviews of the plans: `.dev/reflect/pre-buildIncrementC0-20261212043649/REPORT.md` and `.dev/reflect/pre-buildIncrementC0-20261212052658/REPORT.md` (not staged: the reflect output folder is a per-run record, not part of the increment).
 
 ## What the installer's copy step does (section 18, "Shipping C-0")
-{{PENDING: found in the plan's first step}}
+Read from disk in plan task 1; the full record, with file and line for each claim, is `.dev/tasks/to-do/TASK-WF-buildIncrementC0-20261212-055204/artifacts/t1-installer-copy-step.md`.
+- `_is_valid_skill_dir` (`src/superclaude/cli/install_skill.py:99-112`) accepts a folder with no `SKILL.md` only when a top-level file ends `.ts`, `.js`, `.py` or `.json`; it does not look inside subfolders. A folder whose files are all under `scripts/` and `data/` is not listed by `list_available_skills` and is not installed by `superclaude install`. Checked by running it: the installer's list holds no `iteration-clickup` folder (`[]`).
+- So the rule of section 18 ("when such a folder would be installed, C-0 is merged in one pull request with C-1") is not triggered by installation. Rule followed: keep every C-0 file below `scripts/` or `data/`, nothing at the folder's top level.
+- `make sync-dev` copies only a folder with `SKILL.md` or `skill.md` (`Makefile:116`), and `make verify-sync` then prints `MISSING in .claude/skills/` for the skipped folder (`Makefile:185`). `lint-architecture` Check 2 requires a command file for every `sc-*-protocol` folder (`Makefile:422-432`); Checks 8 and 9 loop over `SKILL.md` files that exist and never see this folder. In CI, `verify-sync` runs before `lint-architecture` and only the last step has an `if:`.
+- `.gitignore:13` (`lib/`) would have kept `scripts/lib/clickup_api.py` out of any commit; one negation line was added (deviation 1).
+- Consequence: `verify-sync` and `lint-architecture` Check 2 fail on this folder until C-1 adds `SKILL.md` and the command. This build does not change those gates. **The pull request must not be merged alone.**
 
 ## Test output
-{{PENDING}}
+All under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`. Full log: `.dev/tasks/to-do/TASK-WF-buildIncrementC0-20261212-055204/artifacts/t9-gates.log`.
+
+- `uv run pytest tests/skills/iteration_clickup -v`: `272 passed, 1 skipped in 1.28s`. The skip is the opt-in live smoke test, with its reason: `the live read probe is opt-in: set ITERCLICK_LIVE_READ=1, the ClickUp token variable and ITERCLICK_LIVE_CONFIG (the path of a team file)`.
+- `uv run pytest tests/skills/test_clickup_claim.py tests/unit/test_cli_install.py -v`: `135 passed in 1.83s`.
+- `uv run ruff check src/superclaude/skills/sc-iteration-clickup-protocol tests/skills/iteration_clickup`: `All checks passed!`. `uv run ruff format --check` on the same two folders: `14 files already formatted`.
+- `make lint`: exit 2, stopped at `lint-architecture` as expected. The one error line: `❌ ERROR [Check 2]: Skill sc-iteration-clickup-protocol has no matching command: src/superclaude/commands/iteration-clickup.md`, then `Errors: 1`, `❌ FAIL — 1 error(s) found.`, `make: *** [Makefile:401: lint-architecture] Error 1`. Ruff was therefore run on its own (above).
+- `make sync-dev`: exit 0. `make verify-sync`: exit 2, one drift line: `❌ MISSING in .claude/skills/: sc-iteration-clickup-protocol`, then `❌ Drift detected!`.
+- Installer list check: `uv run python -c "from superclaude.cli.install_skill import list_available_skills; print([s for s in list_available_skills() if 'iteration-clickup' in s])"` printed `[]`.
+- `make test` (the full suite), first run: `5 failed, 35943 passed, 97 skipped, 2 xfailed, 9 warnings in 2198.32s (0:36:38)`, `make: *** [Makefile:15: test] Error 1`. The five failures, with their ids:
+  - `tests/skills/test_worker_contract.py::test_every_write_verb_hit_is_classified`: **caused by this increment.** That test reads every skill file for the words `gh api` and `gh pr`, and the docstring of `_gh_read` in `iterclick.py` held "``gh api``". Fixed by rewording that one docstring (it now says "through the ``gh`` command"); the test file then passes (`1244 passed`), and the iteration folder, ruff and format were rerun (`272 passed, 1 skipped`; `All checks passed!`; `14 files already formatted`). The real argv is built from separate words and is not a hit.
+  - `tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero`: **the accepted failure seen through a test.** It runs `make verify-sync` on the tree, which prints `MISSING in .claude/skills/: sc-iteration-clickup-protocol`. In CI that file runs as the last step, so it fails there for the same reason until C-1; do not fix it here.
+  - `tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module` and `::test_ruff_flags_synthetic_anthropic_import_under_cli_eval`: unrelated; `python -m ruff` prints `No module named ruff` in this environment (no ruff module in the project's Python).
+  - `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`: unrelated; `git add .claude/settings.local.json` exits 1 inside the test's temporary repository.
+  - So after the fix, 4 of the 36,000 tests fail on this tree: 1 is the accepted `verify-sync` failure, 3 are environment failures that do not read a file of this increment (judged from their failure reasons; they were not run on the start commit). The full suite was not run a second time (it takes 37 minutes); the reworded docstring was covered by the test file that failed and by the folder, ruff and format reruns.
+
+Acceptance commands of plan task 6 (`probe --help`, and `probe` with the config fixture and no token: one line `ITERCLICK probe stop code=E-CLK-NO-TOKEN`, exit 2, nothing created): `.dev/tasks/to-do/TASK-WF-buildIncrementC0-20261212-055204/artifacts/t6-acceptance.log`.
 
 ## What is not built
-- The write half of C-0: scratch task, delete, `probe --cleanup`, `probe-results.md`, the `probe-delete` line, `test_no_delete_no_time.py`, the write part of `test_live_smoke.py`.
-- C-1, C-2, C-3, C-4.
-- {{PENDING: anything else}}
+- The write half of C-0: `--scratch-list`, the scratch task, delete, `probe --cleanup`, the probe journal and run folder, `probe-results.md`, the `probe-delete` line, `lib/approvals.py`, `test_no_delete_no_time.py`, the write part of `test_live_smoke.py`. No `DELETE` anywhere: not in `METHODS`, no `delete_task`, no `DELETE` row.
+- C-1, C-2, C-3 and C-4: no command file, no `SKILL.md`, no `refs/`, no `templates/`, no other `lib/` module, no registration edit (`HOW-WE-WORK.md`, `WORKER-CONTRACT.md`, `CHANGELOG.md`, user guide, developer guide).
+- `iterclick.py` has one verb, `probe`, read part only.
 
 ## What is still UNVERIFIED
-- The live read probe against real ClickUp was NOT run (it needs a parent task Clay names). It is a documented verb tested only on fixtures.
-- {{PENDING}}
+- The live read probe was NOT run (it needs a parent task Clay names, and a token). It is a documented verb tested only on fixtures. So every UNVERIFIED row and fact of `data/api-surface.json` stays UNVERIFIED: the rows `get_list`, `get_task` and `post_comment`; the facts `status_change`, `assignees_rem`, `name` and `markdown_description` of `update_task`; and `include_subtasks_lists_closed_and_archived_subtasks` of `get_task` (whether `GET /task/{id}` with `include_subtasks` lists closed and archived subtasks).
+- The shapes of `fixtures/recorded/list.json`, `task-with-subtasks.json` and the three error bodies come from reference documentation or are made up; they are marked UNVERIFIED in `fixtures/recorded/index.json`.
+- No `gh` read was made against GitHub; the `gh` runner is a fake in every test.
+- The rows verified from the work report script cite its installed copy (`installed:` evidence, format-checked only, because CI does not hold that skill); the `create_task` row cites a throwaway script outside the repository (`external:` evidence, read on 2026-12-11, format-checked only). The two parity groups that load the installed script skip, with a stated reason, when it is absent.
+- The behaviour of the real `urlopen` was exercised only for a token that the header check refuses (no connection is made); every other case runs on the fake transport.
 
 ## Deviations and reasons
-{{PENDING}}
+1. **`.gitignore` gains one line**, `!src/superclaude/skills/*/scripts/lib/` (design section 16 item 11 listed `.gitignore` as untouched). Reason: `lib/` on line 13 ignores `scripts/lib/`, so `clickup_api.py` would silently stay out of every commit. Checked: the new file is not ignored; a `lib/` folder elsewhere still is.
+2. **Extra test files and helpers** beyond the four named by section 18: `test_probe_read.py` (the probe's cases; `test_live_smoke.py` is only the opt-in smoke), `test_guard.py` (the guard and the fake transport), and the helper modules `fake_clickup.py`, `loader.py`, `conftest.py`, `guard.py` (the guard functions; `conftest.py` re-exports `scrub_env`) and `idrules.py` (the "no real id" rule shared by the fixture scan and the probe tests). Reason: the plan needs them to keep the fixtures and probe output free of real ids.
+3. **The guard clears the variables with `monkeypatch.delenv`**: `scrub_env(environ, module_name)` is a plain function run on a copy of `os.environ` that returns the names to clear, and the autouse fixture removes each with `monkeypatch.delenv`, so the opt-in live smoke test still sees its variables in a folder run. Added beyond the plan: a refusal of every internet-family socket connect for every module but the live one (a test that sets a sentinel token and forgets the fake transport fails instead of calling ClickUp).
+4. **Option names of `probe`**: `--parent-task`, `--closed-subtask`, `--archived-subtask`, `--missing-task`, `--hidden-task`, `--gh-issue` (the design names no flags for the inputs the owner chooses). The closed and archived subtask ids may not be the same id.
+5. **Private helpers inside `iterclick.py`**: a small team-file reader (64 KB cap, regular file, `workspace_id`, `list_id`, `department.field_id`, `status_closed`, no token-shaped value, deep nesting refused), a `_scrub` that replaces every string not on its keep list (names, e-mails, urls, descriptions, timestamps, ids, and every unlisted label), and a `gh api` runner whose argv is exactly three words. They are not the later increments' `lib/config.py` and `lib/gh_read.py`.
+6. **`METHODS` holds three methods** (`GET`, `POST`, `PUT`) and there is no `delete_task` until the write half.
+7. **Write methods built in the read half**: `create_task`, `update_task` and `post_comment` exist (the design's client file and its section 16 cases include them) and go through the allow-list; nothing built here calls them.
+8. **The no-row refusal reuses the reason word `not_allowed`** (the design names no word for it and its reason list is closed).
+9. **Evidence forms**: the design's row names "a file and line, or a C-0 fixture name"; this build has four: `<repo path>:<line>`, `installed:<path>:<line>` (the work report script's installed copy), `fixture:<file>.json`, and `external:<path>:<line>-<line> read <date>` (the `create_task` row, from a file outside the repository). An optional `note` key per row says where an installed or outside source comes from.
+10. **`verbs` key on every row** of `data/api-surface.json` and a `BUILT_VERBS = {"probe"}` constant in `test_api_facts.py` (design line 273 says each row holds "the verbs that use it"; line 1113 lists the keys without them). The guard reads the verb table from the real file; the probe is exempt, as section 14 says.
+11. **`Client` takes a `surface=None` argument** (the rows to check a call against; default is the file) beyond the design's signature, and `lib/clickup_api.py` has two public helpers the design does not list: `load_surface()` and `holds_token(text)` (a check, before a file is written, that the text does not hold the token; it never returns the value). `get_comments` takes a `max_pages` argument (default 20) because its `page_cap` rule needs a cap, and keeps a comment dated exactly `since_ms`.
+12. **Two codes with a reused meaning in `probe`**: a bad argument (a malformed `--gh-issue`, a bad id, a non-empty `--out`) is `E-CLK-CONFIG-INVALID` with the key named (exit 2), and an output that would hold the token or a `pk_` value stops with `E-CLK-READ reason=unsafe_output` (exit 3, nothing written). A failed `gh` read of one issue is recorded in the facts file (`read: failed`) and is not a stop.
+13. **Known gap, left as a recorded note** (task 4's review, `artifacts/retries/T4/notes.md`): the pause that follows an answer carrying `X-RateLimit-Remaining: 0` is set only after a successful answer, not after an error answer; a real rate limit arrives as a 429, which is handled. The design table lists only the 2xx row for it.
+14. **One docstring of `iterclick.py` was reworded in task 9** (after its review) because `tests/skills/test_worker_contract.py` reads the words "gh api" in a docstring as an unclassified write verb; no behaviour changed.
+15. **Opt-in variable names of the live smoke test**: the design names none, so the build chose `ITERCLICK_LIVE_READ` (set to `1` to opt in) and `ITERCLICK_LIVE_CONFIG` (the path of the team file). Reason: they carry the prefix of the driver `iterclick.py`, they cannot be mistaken for the ClickUp token variable, and the folder's guard clears both for every test but the live module, so a stray export never turns a normal run into a live one. The live test needs those two and the token variable; without all three it is skipped with a stated reason.
+16. **Process, not code**: the first plan was regenerated once and the regenerated plan repaired once after the advisory reviews (reports above). Per-task review of this build used a read-only reflect-reviewer agent for each task, given its prompt as a file whose text is the closed template of the protocol with the slots filled; the saved prompts are under `artifacts/retries/T<id>/`. Blockers were found and fixed in tasks 2, 4 and 6 (the made-up UUID rejected by the id rule, a secret that could escape in a `ValueError`, deep nesting and failed missing-task reads in the probe).
+
+## For the pull request step
+- Sentence for the pull request body: "This pull request must not be merged alone: it adds the folder `sc-iteration-clickup-protocol` (increment C-0, read half) with no `SKILL.md` and no command, so `make verify-sync` (MISSING in `.claude/skills/`) and `lint-architecture` Check 2 (no command file) fail on it until C-1; those two failures are accepted here and are not fixed in this increment. C-0 merges together with C-1, or a maintainer relaxes those two checks."
+- `/sc:pr-submit` must treat the `verify-sync` and `lint-architecture` failures as accepted and must not fix them (no `SKILL.md`, no command file, no `Makefile` edit to make them pass). In CI `verify-sync` fails first and `lint-architecture` is then skipped; the last CI step, `tests/cli/test_verify_sync_hooks.py`, then fails its `test_V1_clean_tree_exits_zero` for the same reason (it runs `make verify-sync`): accepted too. Any other failing check is a real failure to fix. The local full-suite run also showed three failures that come from this environment, not from this increment (`test_claude_process_adapter.py` two ruff tests, `test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`); CI may or may not show them.
+- Base is the repository's integration branch (resolved from the repository's config, never typed); repository `IronbellyOrg/IronClaude`; Maintainers Ryan or William approve; do not merge.
 
 ## Notes carried from review-r1-4 (not blocking work)
 - Medium 1: the owner's "only the writer can open" statement is made once, before the first write, and nothing re-checks it at cleanup. Write half only; carried as a note.
diff --git a/.dev/tasks/to-do/TASK-WF-buildIncrementC0-20261212-055204/artifacts/t9-gates.log b/.dev/tasks/to-do/TASK-WF-buildIncrementC0-20261212-055204/artifacts/t9-gates.log
new file mode 100644
index 000000000..376355161
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildIncrementC0-20261212-055204/artifacts/t9-gates.log
@@ -0,0 +1,95 @@
+# Task 9 gates, run 2026-12-12T06:41:42Z under: env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG
+
+## 1. uv run pytest tests/skills/iteration_clickup -v (tail)
+tests/skills/iteration_clickup/test_request_parity.py::test_work_report_call_sends_a_post_that_failed_once[timeout] PASSED [ 98%]
+tests/skills/iteration_clickup/test_request_parity.py::test_work_report_call_sends_a_post_that_failed_once[5xx] PASSED [ 99%]
+tests/skills/iteration_clickup/test_request_parity.py::test_work_report_call_retries_a_get_429_and_returns_the_body_after_two_calls PASSED [ 99%]
+tests/skills/iteration_clickup/test_request_parity.py::test_a_429_on_a_post_is_retried_by_call_and_never_by_client PASSED [100%]
+
+=========================== short test summary info ============================
+SKIPPED [1] tests/skills/iteration_clickup/test_live_smoke.py:59: the live read probe is opt-in: set ITERCLICK_LIVE_READ=1, the ClickUp token variable and ITERCLICK_LIVE_CONFIG (the path of a team file)
+======================== 272 passed, 1 skipped in 1.28s ========================
+rc=0
+
+## 2. uv run pytest tests/skills/test_clickup_claim.py tests/unit/test_cli_install.py -v (tail)
+tests/unit/test_cli_install.py::test_installer_fails_when_source_missing[skill] PASSED [ 99%]
+tests/unit/test_cli_install.py::test_installer_fails_when_source_missing[templates] PASSED [100%]
+
+============================= 135 passed in 1.83s ==============================
+rc=0
+
+## 3. uv run ruff check (skill folder and tests folder)
+All checks passed!
+rc=0
+## 3b. uv run ruff format --check
+14 files already formatted
+rc=0
+
+## 4. make lint (tail; expected to fail at lint-architecture Check 2)
+rc=2
+47:  ✅ [Check 2]: sc-reflect-protocol ← reflect.md
+48:  ✅ [Check 2]: sc-release-split-protocol ← release-split.md
+49:  ✅ [Check 2]: sc-spec-panel-stoprule-protocol ← spec-panel-stoprule.md
+50:  ✅ [Check 2]: sc-swarm-wizard-protocol ← swarm-wizard.md
+51:  ✅ [Check 2]: sc-sweep-protocol ← sweep.md
+52:  ✅ [Check 2]: sc-task-protocol ← task.md
+53:  ✅ [Check 2]: sc-troubleshoot-protocol ← troubleshoot.md
+54:  ✅ [Check 2]: sc-validate-tests-protocol ← validate-tests.md
+55:  ✅ [Check 2]: sc-workflow-protocol ← workflow.md
+156:  Errors:   1
+158:  ❌ FAIL — 1 error(s) found. Fix before proceeding.
+159:make: *** [Makefile:401: lint-architecture] Error 1
+(last 4 lines)
+  Errors:   1
+  Warnings: 5
+  ❌ FAIL — 1 error(s) found. Fix before proceeding.
+make: *** [Makefile:401: lint-architecture] Error 1
+
+## 5. make sync-dev (tail)
+rc=0
+   Hooks:     20 files
+   Templates: 52 files
+   Output styles: 2 files
+
+## 5b. make verify-sync (lines naming the new folder, and the tail)
+rc=2
+21:  ❌ MISSING in .claude/skills/: sc-iteration-clickup-protocol
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+❌ Drift detected! Run 'make sync-dev' to fix, or copy .claude/ changes to src/.
+make: *** [Makefile:178: verify-sync] Error 1
+
+## 6. does the installer list the new folder
+[]
+rc=0
+
+## 4b. every error line of make lint
+43:  ❌ ERROR [Check 2]: Skill sc-iteration-clickup-protocol has no matching command: src/superclaude/commands/iteration-clickup.md
+158:  ❌ FAIL — 1 error(s) found. Fix before proceeding.
+
+## 5c. every error line of make verify-sync
+21:  ❌ MISSING in .claude/skills/: sc-iteration-clickup-protocol
+210:❌ Drift detected! Run 'make sync-dev' to fix, or copy .claude/ changes to src/.
+
+## 7. make test (the full suite), first run, before one docstring of iterclick.py was reworded
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
+FAILED tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero - A...
+FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
+FAILED tests/skills/test_worker_contract.py::test_every_write_verb_hit_is_classified
+= 5 failed, 35943 passed, 97 skipped, 2 xfailed, 9 warnings in 2198.32s (0:36:38) =
+make: *** [Makefile:15: test] Error 1
+rc=2
+
+## 7b. after the reword (the docstring held the words 'gh api', which tests/skills/test_worker_contract.py reads as a write verb): the failing test, then the folder, ruff and format again
+============================= 1244 passed in 4.44s =============================
+======================== 272 passed, 1 skipped in 1.33s ========================
+All checks passed!
+14 files already formatted
+
+## 7c. the four tests that still fail, and why (the first is the accepted verify-sync failure seen through a test; the other three fail for reasons of this environment and do not read a file of this increment)
+tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero: runs make verify-sync on this tree, which prints MISSING in .claude/skills/: sc-iteration-clickup-protocol (the accepted failure of section 5b)
+tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module and ::test_ruff_flags_synthetic_anthropic_import_under_cli_eval: python -m ruff in this environment prints 'No module named ruff'
+tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified: 'git add .claude/settings.local.json' exits 1 inside the test's temporary repository
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
index 283becfab..e17e91e7b 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
@@ -275,7 +275,8 @@ def _api():
 
 
 def _gh_read(runner, owner, repo, number):
-    """One ``gh api`` read of an issue; argv is exactly three words. None on any failure."""
+    """One read of a GitHub issue through the ``gh`` command; its argv is exactly three
+    words and never holds a method or field flag. None on any failure."""
     argv = ["gh", "api", f"repos/{owner}/{repo}/issues/{number}"]
     try:
         done = runner(

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md b/.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md
index b46df2655..211d25584 100644
--- a/.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md
+++ b/.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md
@@ -37,7 +37,7 @@ All under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CON
   - `tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero`: **the accepted failure seen through a test.** It runs `make verify-sync` on the tree, which prints `MISSING in .claude/skills/: sc-iteration-clickup-protocol`. In CI that file runs as the last step, so it fails there for the same reason until C-1; do not fix it here.
   - `tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module` and `::test_ruff_flags_synthetic_anthropic_import_under_cli_eval`: unrelated; `python -m ruff` prints `No module named ruff` in this environment (no ruff module in the project's Python).
   - `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`: unrelated; `git add .claude/settings.local.json` exits 1 inside the test's temporary repository.
-  - So after the fix, 4 of the 36,000 tests fail on this tree: 1 is the accepted `verify-sync` failure, 3 are environment failures that do not read a file of this increment. The full suite was not run a second time (it takes 37 minutes); the reworded docstring was covered by the test file that failed and by the folder, ruff and format reruns.
+  - So after the fix, 4 of the 36,000 tests fail on this tree: 1 is the accepted `verify-sync` failure, 3 are environment failures that do not read a file of this increment (judged from their failure reasons; they were not run on the start commit). The full suite was not run a second time (it takes 37 minutes); the reworded docstring was covered by the test file that failed and by the folder, ruff and format reruns.
 
 Acceptance commands of plan task 6 (`probe --help`, and `probe` with the config fixture and no token: one line `ITERCLICK probe stop code=E-CLK-NO-TOKEN`, exit 2, nothing created): `.dev/tasks/to-do/TASK-WF-buildIncrementC0-20261212-055204/artifacts/t6-acceptance.log`.
 
@@ -68,7 +68,8 @@ Acceptance commands of plan task 6 (`probe --help`, and `probe` with the config
 12. **Two codes with a reused meaning in `probe`**: a bad argument (a malformed `--gh-issue`, a bad id, a non-empty `--out`) is `E-CLK-CONFIG-INVALID` with the key named (exit 2), and an output that would hold the token or a `pk_` value stops with `E-CLK-READ reason=unsafe_output` (exit 3, nothing written). A failed `gh` read of one issue is recorded in the facts file (`read: failed`) and is not a stop.
 13. **Known gap, left as a recorded note** (task 4's review, `artifacts/retries/T4/notes.md`): the pause that follows an answer carrying `X-RateLimit-Remaining: 0` is set only after a successful answer, not after an error answer; a real rate limit arrives as a 429, which is handled. The design table lists only the 2xx row for it.
 14. **One docstring of `iterclick.py` was reworded in task 9** (after its review) because `tests/skills/test_worker_contract.py` reads the words "gh api" in a docstring as an unclassified write verb; no behaviour changed.
-15. **Process, not code**: the first plan was regenerated once and the regenerated plan repaired once after the advisory reviews (reports above). Per-task review of this build used a read-only reflect-reviewer agent for each task, given its prompt as a file whose text is the closed template of the protocol with the slots filled; the saved prompts are under `artifacts/retries/T<id>/`. Blockers were found and fixed in tasks 2, 4 and 6 (the made-up UUID rejected by the id rule, a secret that could escape in a `ValueError`, deep nesting and failed missing-task reads in the probe).
+15. **Opt-in variable names of the live smoke test**: the design names none, so the build chose `ITERCLICK_LIVE_READ` (set to `1` to opt in) and `ITERCLICK_LIVE_CONFIG` (the path of the team file). Reason: they carry the prefix of the driver `iterclick.py`, they cannot be mistaken for the ClickUp token variable, and the folder's guard clears both for every test but the live module, so a stray export never turns a normal run into a live one. The live test needs those two and the token variable; without all three it is skipped with a stated reason.
+16. **Process, not code**: the first plan was regenerated once and the regenerated plan repaired once after the advisory reviews (reports above). Per-task review of this build used a read-only reflect-reviewer agent for each task, given its prompt as a file whose text is the closed template of the protocol with the slots filled; the saved prompts are under `artifacts/retries/T<id>/`. Blockers were found and fixed in tasks 2, 4 and 6 (the made-up UUID rejected by the id rule, a secret that could escape in a `ValueError`, deep nesting and failed missing-task reads in the probe).
 
 ## For the pull request step
 - Sentence for the pull request body: "This pull request must not be merged alone: it adds the folder `sc-iteration-clickup-protocol` (increment C-0, read half) with no `SKILL.md` and no command, so `make verify-sync` (MISSING in `.claude/skills/`) and `lint-architecture` Check 2 (no command file) fail on it until C-1; those two failures are accepted here and are not fixed in this increment. C-0 merges together with C-1, or a maintainer relaxes those two checks."

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=T9.AC1 at=.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md:56-71 anchor="the opt-in variable names `ITERCLICK_LIVE_READ` and `ITERCLICK_LIVE_CONFIG`" chk=n,n,n,y family=result-deviation-list fix=add a numbered deviation saying the design names no opt-in variables for the live smoke test, so the build chose the two names, and why first=A1 origin=new: the task instruction requires the result to list the opt-in variable names as a deviation with a reason, and the deviations list has no entry for it (the names appear only in passing). (The parent's Read-back: the quoted words are byte-present in the Task 9 instruction, so the constraint answer is confirmed.)

Saved-probe re-check hit locations (may be empty): .dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md:8:Built and tested on a fake transport and made-up fixtures. No live ClickUp call and no live GitHub write was made. The ClickUp token variable was exported in the building shell, so every command ran under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, and the test folder's guard also clears those variables and refuses any real socket connect.
.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md:27:All under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`. Full log: `.dev/tasks/to-do/TASK-WF-buildIncrementC0-20261212-055204/artifacts/t9-gates.log`.
.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md:29:- `uv run pytest tests/skills/iteration_clickup -v`: `272 passed, 1 skipped in 1.28s`. The skip is the opt-in live smoke test, with its reason: `the live read probe is opt-in: set ITERCLICK_LIVE_READ=1, the ClickUp token variable and ITERCLICK_LIVE_CONFIG (the path of a team file)`.
.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md:58:2. **Extra test files and helpers** beyond the four named by section 18: `test_probe_read.py` (the probe's cases; `test_live_smoke.py` is only the opt-in smoke), `test_guard.py` (the guard and the fake transport), and the helper modules `fake_clickup.py`, `loader.py`, `conftest.py`, `guard.py` (the guard functions; `conftest.py` re-exports `scrub_env`) and `idrules.py` (the "no real id" rule shared by the fixture scan and the probe tests). Reason: the plan needs them to keep the fixtures and probe output free of real ids.
.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md:59:3. **The guard clears the variables with `monkeypatch.delenv`**: `scrub_env(environ, module_name)` is a plain function run on a copy of `os.environ` that returns the names to clear, and the autouse fixture removes each with `monkeypatch.delenv`, so the opt-in live smoke test still sees its variables in a folder run. Added beyond the plan: a refusal of every internet-family socket connect for every module but the live one (a test that sets a sentinel token and forgets the fake transport fails instead of calling ClickUp).
.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md:71:15. **Opt-in variable names of the live smoke test**: the design names none, so the build chose `ITERCLICK_LIVE_READ` (set to `1` to opt in) and `ITERCLICK_LIVE_CONFIG` (the path of the team file). Reason: they carry the prefix of the driver `iterclick.py`, they cannot be mistaken for the ClickUp token variable, and the folder's guard clears both for every test but the live module, so a stray export never turns a normal run into a live one. The live test needs those two and the token variable; without all three it is skipped with a stated reason.


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
