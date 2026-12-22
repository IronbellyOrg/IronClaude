---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261222-030233
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Name a Coordinator launch COORD-<Repo> in ccsession-orca: resume it, refuse a second live copy

Source: ./source.md
Goal: A launch of `ccsession-orca` in a folder named exactly `Coordinator` (no name, no resume option) starts Claude with `--name COORD-<RepoName>`, so a relaunch resumes the saved conversation of that name; a second launch while a process of the same user already holds that name is refused with a clear message and exit status 75; the rule is covered by tests and documented in the ccsession-tag README.

## Constraints

- Owner decision (2026-12-22, chat, quoted in `./source.md` section 1): "925 - yes resume, refuse 2nd copy". Resume the saved conversation; refuse a second live copy; never fall back to an automatic name when a holder is found.
- Edit only `src/superclaude/skills/ccsession-tag/ccsession`, `src/superclaude/skills/ccsession-tag/ccsession-orca`, `src/superclaude/skills/ccsession-tag/README.md` and `tests/unit/test_ccsession_tag.py`. `src/superclaude/` is the source of truth: run `make sync-dev` afterwards and never stage a `.claude/` path.
- No lock, no new state file, no change to ccsession's own resume code (`ccsession` lines 2502-2568), no guard inside `ccsession --name`, and no change to which sessions the ordinary list shows (the session stays agent-named, so `ccsession --here --agents` shows it). The issue words Coder's check as `ccsession --here`, which hides an agent-named session, so this plan checks `ccsession --here --agents` instead; showing Coordinator launches in the ordinary list is the owner's decision, not this plan's (MF5).
- The new wrapper block must never prompt or wait: Orca fails a supervised worker whose Claude is not ready within 60 seconds (`ccsession-orca` header, lines 38-40).
- Explicit names and resume choices keep their behavior: `CCSESSION_NAME`, Claude `--name` / `-n` / `--name=`, resume options, `--session-id`, print mode, `CCSESSION_AUTOSTART=0`, no-session launches and the plain-tab reopen all stay ahead of the new default.
- Run Python through `uv run`; never `python -m` or bare `pip`.

## Phase 1: Add the two ccsession fast paths

Inputs: `src/superclaude/skills/ccsession-tag/ccsession` (functions `origin_id` 203, `repo_name` 243, `name_key` 253, `validate_label` 363, `name_to_file` 396; fast-path `case` at line 890), `./source.md` sections 4.1 and 4.2.
Outputs: `ccsession --repo-name` and `ccsession --name-holder <name>`, each described in the tasks below.
Checkpoint: both fast paths behave as the acceptance criteria of Task 1 and Task 2 say, in a scratch git repository.

## Task 1: Add the `ccsession --repo-name` fast path

Covers: REQ-925001

In `src/superclaude/skills/ccsession-tag/ccsession`, add a `--repo-name` arm to the fast-path `case "${1:-}"` that starts at line 890 (beside `--key` at 891 and `--check-name` at 895). The arm runs the existing `repo_name` function (line 243) and prints its result followed by a newline with exit status 0. When `repo_name` fails (no network origin, a local path or `file://` origin, unsafe characters, not a git repository) the arm exits 1 with no output on standard output or standard error. The arm sits before the argument loop so the flag never reaches `claude`. Add one line for `--repo-name` to the usage comment at the top of the file, next to the `--check-name` entry at lines 102-103. Reuse `origin_id`; add no new parsing. Design source: `./source.md` section 4.1.

Acceptance criteria:
- In a scratch git repository whose origin is `https://github.com/Org/Repo.git` (and again for `git@github.com:Org/Repo.git`), `ccsession --repo-name` prints `Repo` and exits 0; the same text is what the folder rule later uses as `<RepoName>` in `COORD-<RepoName>`.
- With no origin, with a `file://` origin, and outside any git repository, `ccsession --repo-name` exits 1 and writes nothing to standard output or standard error.
- `ccsession --check-name`, `--key` and `--auto-name` behave as before, and `tests/unit/test_ccsession_tag.py::test_help_lists_all_commands_and_profiles` (line 195) still passes.
- Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/ccsession:890

## Task 2: Add `name_holder` and the `ccsession --name-holder <name>` fast path

Depends on: Task 1

Covers: REQ-925002

In `src/superclaude/skills/ccsession-tag/ccsession`, add a function `name_holder <name>` and a `--name-holder <name>` fast-path arm beside the `--repo-name` arm of Task 1, plus one usage-comment line. Behavior (`./source.md` section 4.2): exit 0 and print the holder's process id when a live process of the current user holds the name; exit 1 with no output when none does and the process list was read and is complete; exit 2 with no output for "cannot tell" (empty name argument, `ps` missing or failing, empty listing, or a listing with no row for the helper's own process id).
- Source of truth is one listing, `ps -U "$(id -u)" -ww -o pid= -o command=`, captured into a variable before the matcher starts so the matcher's own arguments are never in it. Use the keyword `command`, not `args` (portable to macOS).
- Match on whole whitespace-separated words, never a regex or substring: the word `--name` followed by a word equal to the name, or the single word `--name=<name>`. When a label file for the name exists (`$PROJECTS_DIR/$(name_key)/topics/$(name_to_file "<name>").txt`, read after `ensure_names_migrated`, as the `--auto-name` arm at line 903 does), also match `--resume` or `-r` followed by a word equal to line 1 of that file, or the single word `--resume=<id>`.
- Skip the rows of the helper's own process (`$$`) and its parent (`$PPID`); record whether the helper's own row was seen and return exit 2 when it was not.
- Keep the whole check to one `ps` call.

Acceptance criteria:
- With a dummy process whose command text holds the words `--name COORD-Repo`, `ccsession --name-holder COORD-Repo` prints that process id and exits 0; the same for the single word `--name=COORD-Repo`; and, when the label file for `COORD-Repo` holds a session id on line 1, for `--resume <id>`, `-r <id>` and `--resume=<id>`.
- With dummy processes named `COORD-Repo-2`, `COORD-Other` and `--name=COORD-Repo-2` only, the helper exits 1 with no output, so a name that is a prefix of another is never a holder and `.` or `+` in a repo name are plain characters.
- A fake `ps` that exits non-zero, one that prints nothing, and one that prints rows without the helper's own process id each give exit 2 with no output; an empty name argument gives exit 2.
- A process that exited before the call is not reported (nothing is stored between calls), and the call finishes in under 2 seconds on the test host.
- Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/ccsession:895

## Phase 2: Wire the Coordinator rule into ccsession-orca

Inputs: `src/superclaude/skills/ccsession-tag/ccsession-orca` (classification loop lines 58-125, `CCSESSION_NAME` handling 127-139, plain-tab reopen 157-191, name selection 193-236, final `exec` 258-263), the two fast paths of Phase 1, `./source.md` sections 5.1 to 5.4.
Outputs: the Coordinator block, the name-chain arm, the refusal and the warning in `ccsession-orca`.
Checkpoint: the wrapper behaves as the acceptance criteria of Task 3 say for each launch shape in the precedence list.

## Task 3: Add the Coordinator default, holder check and refusal to `ccsession-orca`

Depends on: Task 2

Covers: REQ-925001, REQ-925002

In `src/superclaude/skills/ccsession-tag/ccsession-orca`:
- Add a flag `session_id_given`, initialised with the other flags and set where the `--session-id` and `--session-id=*` arms already set `task_carried` (lines 94-98), so a chosen session id can cancel the rule.
- Insert one block between the end of the plain-tab reopen block (line 191) and `name=""` (line 193). It sets `coord_name` only when all hold: `basename "$(pwd -P)"` equals `Coordinator` exactly (case-sensitive, physical path); `name_carried=0`; `resume_like=0`; `session_id_given=0`; `print_mode=0`; `no_session=0`; `autostart=1`; `ccsession --repo-name` succeeds; `ccsession --check-name "COORD-<repo>"` exits 0. Each call is written as `x=$(...) || x=""` or `rc=0; ... || rc=$?`, because the wrapper runs under `set -e` (line 42). When the rule applies set `ask=0`. A failure of any call skips the rule silently, with no error and no warning.
- When `coord_name` is set, call `ccsession --name-holder "$coord_name"` in the same `rc=0; holder=$(...) || rc=$?` form used at lines 205-208. On exit 0 print the two refusal lines to standard error and `exit 75` before any `exec`: `[ccsession] 'COORD-<repo>' is already running (process <pid>). Not starting a second copy of the same conversation.` then `[ccsession] Go to that terminal, or end process <pid> if it is stale, then start again, or set CCSESSION_NAME or pass --name to use another name.` The hint sits inside the second line, so the message stays two lines (MF8). On exit 1 continue. On exit 2 or any other status print `[ccsession] cannot check whether '<name>' is already running; starting it anyway` to standard error and continue.
- Add one arm `elif [ -n "$coord_name" ]; then name=$coord_name` to the name chain that starts at line 199, after the `name_from_env` arm and before `elif [ "$ask" = 1 ]`. Leave `origin=agent` (line 198) and the `auto` test (line 232) unchanged.

Design source: `./source.md` sections 5.1 to 5.4 and the failure matrix in section 6.

Acceptance criteria:
- In a git repository whose origin is `https://github.com/Org/Repo.git`, a launch of `ccsession-orca` with no arguments in a folder named exactly `Coordinator` starts the fake Claude with `--name COORD-Repo` exactly once and never prints the session-name question; the same launch in `work`, `coordinator` or `Coordinator-2` is unchanged and gets its ordinary automatic name.
- A relaunch resumes the saved conversation: with a saved label `COORD-Repo` and a saved transcript the fake Claude receives `--name COORD-Repo --resume <session id>` (ccsession's existing label rule), and a prompt argument stays the last argument.
- `CCSESSION_NAME`, `--name x`, `-n x`, `--name=x`, `--resume <id>`, `--continue`, `--session-id <id>`, `-p hi`, `--version` and `CCSESSION_AUTOSTART=0` in the Coordinator folder leave the launch exactly as it is today (no `COORD-` in the arguments).
- A live holder of `COORD-Repo` gives exit status 75 and both refusal lines with the holder's process id, and the fake Claude is never started; an unreadable process list prints the warning, exits 0 and starts Claude with `--name COORD-Repo`.
- A repository with no network origin, a folder that is not a git repository, and a 250-character repository name each leave the launch exactly as it is today, with no extra output.
- A tab Orca reopens still reopens its recorded session ahead of the new rule, and the 18 existing callers of `_orca_no_tty` and 38 of `_orca_tty` listed in `./artifacts/codegraph-grounding.md` still pass unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/ccsession-orca:191

## Phase 3: Cover the rule with tests

Inputs: `tests/unit/test_ccsession_tag.py` (helpers `_orca_env` 1992, `_seed_label` 2057, `_orca_tty` 2106, `_orca_no_tty` 2133, `_tab_env` 2514, `_tab_runs` 2521, `_tab_records` 2583, `_repo_with_worktree` 3866, `_name_key` 3878, constants `ORCA`, `ORCA_FLAGS`, `SESSION_ID`, `AUTO_LABEL` 1987), `./source.md` section 8.
Outputs: the helper changes of Task 4 and the test cases T1 to T9, T11 to T13 of Tasks 5 to 7.
Checkpoint: `uv run pytest tests/unit/test_ccsession_tag.py -k coord -v` passes together with the whole file.

## Task 4: Add the test helpers and the optional `cwd` and `check` arguments

Covers: REQ-925003

In `tests/unit/test_ccsession_tag.py`, next to `_orca_no_tty` (line 2133):
- Give `_orca_tty` (line 2106) an optional `cwd` argument (default `tmp_path / "work"`, so existing callers are unchanged) and give `_orca_no_tty` optional keyword-only `cwd` and `check` arguments (defaults `tmp_path / "work"` and `True`); `check=False` lets a test assert exit status 75: with `check=False` the helper reads `record.json` only when it exists (a refused launch never writes it) and returns the exit status along with the record (`None` when absent); with the default `check=True` the return value stays exactly as today (MF3). The existing `**extra` of `_orca_no_tty` carries environment variables, so name the new keywords in lower case and keep them out of `**extra`.
- Add `_coord_repo(tmp_path, origin, folder="Coordinator")`: makes `tmp_path/folder`, runs `git init`, and adds `origin` as the `origin` remote when given.
- Add `_seed_repo_label(tmp_path, cwd, name)`: writes the label file and a saved transcript under the list key printed by `ccsession --key` run in `cwd` (reuse the approach of `_name_key`, line 3878; never rebuild the slug by hand), with `SESSION_ID` on line 1.
- Add `_holder(*args)`: starts `[sys.executable, "-c", "import time; time.sleep(60)", *args]` so its command text holds the exact words, and returns the process; callers kill it in a `finally`.
- Add `_fake_ps(tmp_path, mode)`: writes an executable `ps` into `tmp_path/tools` (the folder `_orca_env` puts first on `PATH`) for the modes exits-1, prints-nothing and prints-rows-without-own-pid, used only by the unreadable-list cases.
- Give `_tab_runs` (line 2521) an optional `folder` argument (default `tmp_path / "work"`, so existing callers are unchanged) that sets both the recorded folder and the saved-transcript path, so the reopen test of Task 6 can record the tab in the Coordinator folder (MF6).

Acceptance criteria:
- With the defaults unchanged, the 18 callers of `_orca_no_tty` and 38 callers of `_orca_tty` (listed in `./artifacts/codegraph-grounding.md`) still pass: `uv run pytest tests/unit/test_ccsession_tag.py -k orca -q` reports no failure that was not failing before the change.
- `_coord_repo`, `_seed_repo_label`, `_holder` and `_fake_ps` each have a one-line docstring and are used by at least one test of Task 5, 6 or 7.
- The fake `ps` is written only inside `tmp_path/tools`, so no test changes the real `ps` or the real `PATH` of the test runner.
- A refused launch run through `_orca_no_tty(..., check=False)` gives exit status 75 and no `record.json` without raising `FileNotFoundError`, and the existing callers keep their return values (MF3).

## Task 5: Add the naming and precedence tests

Depends on: Task 3, Task 4

Covers: REQ-925001, REQ-925003

Add these tests to `tests/unit/test_ccsession_tag.py` after the existing Orca tests, using the helpers of Task 4 and `origin=https://github.com/Org/Repo.git` so the name is `COORD-Repo` (MF1: here and in Tasks 6 and 7, `Repo` and `SESSION_ID` stand for a repository name and a seeded session id unique to that test, not the shared `SESSION_ID`, so each name is `COORD-Repo<n>`; each case gets its own `tmp_path`, with its own fake `ps` and `record.json`; every refused or started case asserts the exit status):
- `test_orca_coordinator_folder_gets_coord_name`: parametrized over no terminal (`_orca_no_tty`) and a terminal (`_orca_tty` with `keys=None`); asserts `--name COORD-Repo` occurs once in the recorded argv, `record["topic"] == "COORD-Repo"`, `record["origin"] == "agent"`, and the question text `ORCA_QUESTION` is never printed.
- `test_orca_coordinator_rule_only_for_exact_folder_name`: folders `work`, `coordinator` and `Coordinator-2`; asserts the recorded name does not start with `COORD-` and is that folder's automatic name (folder name, then stamp), checked by a pattern built from the folder name and not by `AUTO_LABEL`, which is anchored to `work`.
- `test_orca_explicit_name_and_resume_beat_coordinator_default`: parametrized over `CCSESSION_NAME=mine`, `--name x`, `-n x`, `--name=x`, `--resume <id>`, `--continue`, `--session-id <id>`, `-p hi`, `--version` and `CCSESSION_AUTOSTART=0`; asserts no `COORD-` in argv.
- `test_orca_coordinator_prompt_reaches_claude_last`: a prompt argument in the Coordinator folder gives `--name COORD-Repo` and the prompt as the last argument.
- `test_orca_coordinator_symlinks_use_physical_folder`: a link named `Coordinator` to another folder leaves the rule off; a link named `x` to a real `Coordinator` folder turns it on.
- `test_orca_coordinator_nested_folder_counts` (MF7): in an ordinary repository made with `_coord_repo(..., folder="work")`, a launch from its subfolder `notes/Coordinator` gets `--name COORD-Repo`, because any folder named `Coordinator` counts.

Acceptance criteria:
- `uv run pytest tests/unit/test_ccsession_tag.py -k coord -v` shows each test above passing: a fake `claude` in a folder named `Coordinator` starts with `--name COORD-Repo`, the same launch in any other folder does not, an explicit `CCSESSION_NAME` or `--name` still wins, and `--resume` is untouched.
- The tests that assert `COORD-Repo` is present (folder name, nested folder, prompt, symlink-on) fail when the Coordinator block of Task 3 is removed; the negative tests (other folders, explicit name or resume, symlink-off) are regression checks and are not asked to fail. Check by commenting the block out, running the tests, restoring it and confirming with `git diff` that the file is back as it was (MF2); the tests leave nothing outside `tmp_path`.

## Task 6: Add the resume, no-origin and reopen tests

Depends on: Task 5

Covers: REQ-925002, REQ-925003

Add to `tests/unit/test_ccsession_tag.py`:
- `test_orca_coordinator_resumes_saved_label`: with a saved label `COORD-Repo` (via `_seed_repo_label`) the recorded argv holds `--name COORD-Repo --resume <SESSION_ID>` and standard error holds `Resuming 'COORD-Repo'`; a second row without a transcript starts a new session under the name with no `--resume`.
- `test_orca_coordinator_without_origin_falls_through`: rows for a git repository with no remote, a folder that is not a git repository, a `file://` origin and a 250-character repository segment; each exits 0 with the ordinary behavior and no extra standard-error text from the rule.
- `test_orca_coordinator_tab_reopen_keeps_precedence`: a tab record seeded as in `test_orca_relaunch_reopens_the_tabs_named_session` (line 2595), placed in the Coordinator folder with another session (through the `folder` argument of `_tab_runs`, MF6); the launch reopens that session and argv holds no `COORD-Repo`.

Acceptance criteria:
- A relaunch in the Coordinator folder resumes the saved `COORD-Repo` conversation (argv `--name COORD-Repo --resume <SESSION_ID>`) and starts fresh under the same name when the transcript is gone.
- The four no-origin rows and the reopen test pass with the ordinary behavior, proving the rule never blocks a launch it cannot name.
- `uv run pytest tests/unit/test_ccsession_tag.py -k coord -v` passes.

## Task 7: Add the live-holder, unreadable-list and direct helper tests

Depends on: Task 5

Covers: REQ-925002, REQ-925003

Add to `tests/unit/test_ccsession_tag.py`:
- `test_orca_coordinator_refuses_live_holder`: with `_holder("--name", "COORD-Repo")` running, the launch exits 75, standard error holds both refusal lines with the holder's process id (the second names `CCSESSION_NAME` and `--name`, MF8), and no `record.json` is written (Claude never started). Rows: `--name=COORD-Repo` is refused; `--resume <SESSION_ID>` with a seeded label is refused; `COORD-Repo-2`, `COORD-Other` and `--name=COORD-Repo-2` are not refused; a holder that was started and then killed does not block the next launch.
- `test_orca_coordinator_unreadable_process_list_warns_and_starts`: a fake `ps` that exits 1 and one that prints nothing each give exit 0, the warning on standard error and `--name COORD-Repo` in argv.
- `test_name_holder_and_repo_name_direct`: `ccsession --repo-name` prints `Repo` or exits 1 with no output; `ccsession --name-holder` returns 0, 1 and 2 in the cases of Task 2, and finishes in under 2 seconds.

Acceptance criteria:
- A second launch while a process holds `COORD-Repo` is refused with exit status 75 and does not attach a second process to the same conversation; refusal, not an automatic name, is the stated outcome.
- A process list that cannot be read never blocks the launch: the warning appears and Claude starts with the stable name.
- Each holder process created by a test is killed in a `finally`, and `uv run pytest tests/unit/test_ccsession_tag.py -k "coord or name_holder" -v` passes.

## Phase 4: Document the rule and finish repository hygiene

Inputs: `src/superclaude/skills/ccsession-tag/README.md` (launch table lines 458-469, sentence at line 471, `CCSESSION_NAME` subsection ending at line 528), `./source.md` sections 7 and 9.
Outputs: the README row, sentence and subsection, plus the README test.
Checkpoint: `make sync-dev`, `make verify-sync`, `make lint` and the whole test file pass, with no `.claude/` path staged.

## Task 8: Document the Coordinator rule in the README and finish the repository checks

Depends on: Task 7

Covers: REQ-925004

In `src/superclaude/skills/ccsession-tag/README.md`:
- Add one row to the launch table (lines 458-469): a launch in a folder named `Coordinator` with no name and no resume (a prompt does not matter), no question, name `COORD-<RepoName>` (below).
- Extend the sentence after the table (line 471, "The rows above describe a launch with no `CCSESSION_NAME`.") so it says the Coordinator row wins over the automatic-name rows (prompt, `--prefill` and the no-terminal row) and never over a name, a resume option, a chosen `--session-id`, print mode, autostart off or a tab reopen. This overrides `./source.md` line 235, which wrongly lists `--session-id` among the rows the Coordinator row wins over (MF4).
- Add a subsection `#### The Coordinator folder: COORD-<RepoName>` after the `CCSESSION_NAME` subsection (it ends at line 528). It states: the exact folder rule (the real folder, after symlinks; any folder named `Coordinator` counts, also one nested inside an ordinary worktree) (MF7); the name and that `<RepoName>` is the last part of the origin address; the precedence list; that the saved conversation resumes and a new one starts if it is gone; that a second live copy is refused with exit status 75 and a message holding the process id; how liveness is read (the current user's process list, whole words `--name <name>` or `--resume <saved id>`); the six limits (a tab Orca reopens skips the holder check (MF8), a `/rename` keeps the old name in the argument list, two launches in the same instant can both pass, a stray command text holding the same two words also matches, another process-id namespace is invisible, the process listing on macOS is unverified because `ps -U` may omit a process with no controlling terminal, and no `-x` is added until a macOS host checks it) (MF9); that `CCSESSION_NAME` and `--name` are the override and are not guarded; that a repo without a network origin keeps the old behavior; that two repos whose origin ends in the same name share one check; that a supervised worker started with a prompt and no `CCSESSION_NAME` inside the Coordinator folder also takes the coordinator's name (workers normally run in their own worktrees); that an unreadable process list warns and starts; and that the session is agent-named, so `ccsession --here --agents` or `orca terminal list` shows it while the ordinary list does not; and, as the Coder-side precondition, that the guard only helps if Coder's helper passes no `CCSESSION_NAME` or `--name` and does not retry in a loop on exit 75 (MF8).
- Add `test_readme_states_coordinator_rule` to `tests/unit/test_ccsession_tag.py`: the README contains `COORD-<RepoName>` and `already running`.

Design source: `./source.md` sections 7 and 9.

Acceptance criteria:
- The README note near the `CCSESSION_NAME` section documents the rule: a session started in the Coordinator folder is named `COORD-<RepoName>`, a relaunch resumes it, and a second live copy is refused; `test_readme_states_coordinator_rule` passes.
- The README states the Coder-side acceptance wording: a session started by Coder's helper shows as `COORD-<Repo>` in `orca terminal list` and in `ccsession --here --agents`, and a restart leaves no second conversation. This rewords the issue's `ccsession --here` check, because the session stays agent-named; the owner has not ruled on it (MF5).
- `make sync-dev`, `make verify-sync` and `make lint` succeed, `uv run pytest tests/unit/test_ccsession_tag.py -v` passes in full, and `git status --short` shows no staged path under `.claude/`.
