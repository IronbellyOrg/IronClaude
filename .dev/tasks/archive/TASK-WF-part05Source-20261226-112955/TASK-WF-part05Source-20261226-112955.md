---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part05Source-20261226-112955
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Honest MCP server setup and keys kept out of commands (issue 1766, part 05)

Source: ./source.md
Goal: `superclaude mcp` reports the gateway as installed only when it is healthy and registered in the user's own settings with the right address and transport; shows a server as installed only when a server of exactly that name is registered; starts every outside program without a shell; and, only when Task 1 proves that Claude Code expands a `${NAME}` reference in the environment values of a server registered in the user's settings, registers a keyed server with the text `NAME=${NAME}` instead of the key, never asks for a key, and changes no registration while the variable is unset.

## Constraints

- Delivery files: `src/superclaude/cli/install_mcp.py`, `tests/cli/test_mcp_honest_results.py` (new), `tests/cli/test_install_mcp_tavily.py`, `tests/cli/test_install_mcp_cli.py`, `docs/user-guide/mcp-installation.md` (only its section "API Key Management", `:127-153`) and `CHANGELOG.md`. `tests/unit/test_cli_install.py` is not edited. `src/superclaude/cli/main.py`, `src/superclaude/cli/recommend/plugin_eval.py`, `tests/cli/test_install_mcp_registry.py` and `tests/cli/test_install_codegraph.py` are read and not edited.
- The follow-up from part 07 (one shared refusal function for the scaffold write and the report write of `init-lite`) does not fit this part and stays a follow-up: its two files, `src/superclaude/cli/init_lite.py` and `tests/cli/test_init_lite.py`, are not in this part's file list, and it shares no code with the MCP setup.
- Line numbers in this plan were read at head b6d0f06aa. The source's own numbers are from commit 62c0bbaaf. The table of places and dependents is in `./artifacts/codegraph-grounding.md`.
- The proof result decides Phase 4. `./artifacts/t1-proof.md` starts with one of three lines: `proof: succeeded`, `proof: failed` or `proof: not run`. Only `proof: succeeded` lets Task 5 and the key part of Tasks 7 and 8 be built. With either other line: today's key handling stays as it is (`prompt_for_api_key` and the key block `:1218-1238` are not touched), the three tests the source names (`tests/cli/test_install_mcp_cli.py:151-164` and `:266-277`, `tests/cli/test_install_mcp_tavily.py:104-132`) stay as they are, the audit statements C-0531 (key on a command line) and C-0438 (registration removed before the key is obtained) stay open, the question goes back to the coordinator, and Tasks 2, 3, 4 and 6 still ship.
- Before Task 1 starts the real Claude Code program, and before the by-hand command of Task 4, the executor asks the coordinator whether the step may be run on this machine and by whom, and waits for the answer. An answer that the coordinator runs it means the executor sends the exact commands and writes the record from the log it gets back. An answer of no, or no answer, means `proof: not run` for Task 1 and a by-hand result of "not run" for Task 4.
- No key or token value appears in any command line, log line, test fixture or record. Tests and the proof use made-up values only (for example `made-up-value-1`); no file written by this work holds a real key. The proof and the by-hand check install nothing.
- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. `superclaude install`, `update`, `install --list` and `doctor` are never run by hand on this machine. The only by-hand product command of this plan is `superclaude mcp --list` in Task 4, with a throwaway home. Each pytest run on this machine is started as `uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest ... -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback`; the criteria below leave this prefix and the `--deselect` out.
- Every test of `tests/cli/test_mcp_honest_results.py` runs with `HOME` and `CLAUDE_CONFIG_DIR` set to folders under pytest's `tmp_path` by an autouse fixture, and with `TAVILY_API_KEY` and `MORPH_API_KEY` removed from the environment unless the test sets a made-up value. No test uses the network, Docker or the real `claude` program: `_run_command` is replaced by a fake that records each command, except in the three tests of Task 4, which start only a small script the test itself writes under `tmp_path`.
- Failing tests first: each of Tasks 2 to 5 adds its tests, runs them once on the code as it was before that task's fix, saves the summary, and only then changes the code. A test of a "fails today" list that passes on the unchanged code is reported in the task's notes with the reason and is not changed to force a failure. A guard test passes before and after.
- While building, run only the test files a task names. The full test run happens once, before the first commit, and belongs to the executor's regression gate, not to a task. The launch guard of this session refuses any command that names `tests/cli/test_install_hooks.py`, and the folder form `tests/cli` is not used to get around that: for that file, and for the source's folder-form acceptance command `uv run pytest tests/cli -k "mcp or gateway or codegraph" -q`, the executor sends the exact command to the coordinator, who runs it and returns the log.
- Evidence a task owns is a Markdown summary under `./artifacts/` in this package, written by `superclaude evidence capture --kind <pytest|command> --out <name>.md --owner TASK-WF-part05Source-20261226-102847 -- <command>`. `.dev/tasks/` is staged with the change, except a generated record of more than 1,000 lines, which is left out of the tracked set and listed with its sha256 in a `raw-records.md` beside it.
- For whoever commits this work: take in `origin/integration` before each commit and never while a task is open. The Task 8 changelog entry is committed on its own, as the last commit, after taking in the newest `origin/integration`.
- For whoever opens the pull request: paste the failing lines of `./artifacts/t2-failing.md`, `./artifacts/t3-failing.md`, `./artifacts/t4-failing.md` and (when built) `./artifacts/t5-failing.md`, the passing run `./artifacts/t6-passing.md`, the by-hand result `./artifacts/t4-byhand.md` and the proof record `./artifacts/t1-proof.md` (the Claude Code version, what the stand-in server received, and what happened with the variable unset); name the earlier parts' safety tests that were run again (Task 4); list the visible changes (a keyed server is no longer registered without its variable, the installer no longer asks for a key, "install all" without the keys ends with exit code 1, an unhealthy or unregistered gateway is a failure) and the three tests changed on purpose; give the release note that an up-to-date registration with an old typed key is never touched; name the audit statements settled (C-0437, C-0530, C-0689, C-1051, and C-0438 and C-0531 only with `proof: succeeded`); link issue 1766 with the one line "Refs IronbellyOrg/IronClaude#1766 (part 05)" and no closing keyword; create no GitHub issue; and say what was not checked.
- Not part of this work: pinning the gateway's downloaded files (part 04), pinning other unpinned packages such as `@playwright/mcp@latest` (`src/superclaude/cli/install_mcp.py:54`), and rewriting an up-to-date registration that still holds an old typed key. `src/superclaude/cli/install_mcp.py` and `docs/user-guide/mcp-installation.md` are shared with part 04, which is not started; a task that finds another open change on the same lines stops and asks the coordinator first.

## Phase 1: The proof

## Task 1: Prove that Claude Code expands a `${NAME}` reference for a server in the user's settings, and record the result

This is the source's "First step: the proof". It is a build step made once; no code of the product reads its result at run time. No file of the repository changes in this task.

After the coordinator's answer (Constraints), in a scratch folder from `mktemp -d` that holds a `home` folder and a `config` folder, with `HOME` set to the first and `CLAUDE_CONFIG_DIR` set to the second for every command of this task:

- Write a stand-in server, a small Python script in the scratch folder. At start it writes the value it sees for the variable `SC_PROOF_VALUE`, or the word `unset`, to a file in the scratch folder named after its first argument, and then stays up long enough to count as started.
- With `SC_PROOF_VALUE=made-up-proof-value` exported (the installer also adds with the variable set), register it twice in the user's settings with the real program, passing `${SC_PROOF_VALUE}` in single quotes so that the shell does not fill it in: once as `proof-a` with the environment pair `SC_PROOF_VALUE=${SC_PROOF_VALUE}` given as literal text (the same form as `claude mcp add --scope user <name> -e NAME=${NAME} -- <command>`, which Task 5 would send), and once as `proof-b` with no environment pair.
- Read `config/.claude.json` and note whether the stored value of `proof-a` is the literal text `${SC_PROOF_VALUE}`.
- Start each stand-in with its own name as the first argument. Before each of the two runs, delete the files `proof-a` and `proof-b` in the scratch folder. A file that does not exist after a run means that server was not started in that run.
- With `SC_PROOF_VALUE=made-up-proof-value` exported, run a Claude Code command that starts the servers of the user's settings (first try the server list, which checks each server; if that starts no server, say so in the record and ask the coordinator before any command that needs a signed-in session). Note what `proof-a` wrote.
- With `SC_PROOF_VALUE` not set, run the same command. Note what `proof-a` wrote (the literal text, an empty value, or nothing because it was not started), what Claude Code printed about it, and whether `proof-b` was started.
- Note the output of `claude --version`.

The proof succeeded only when the stored value of `proof-a` in `config/.claude.json`, read right after that add, is exactly the text `${SC_PROOF_VALUE}`, `proof-a` wrote `made-up-proof-value` in the run with the variable set and `proof-b` was started in the run with the variable unset.

Acceptance criteria:
- `./artifacts/t1-proof.md` exists and its first line is exactly `proof: succeeded`, `proof: failed` or `proof: not run`. With `succeeded` or `failed` it holds the Claude Code version, the stored text of the `proof-a` entry, what `proof-a` wrote in each of the two runs, whether `proof-b` was started with the variable unset, and each command that was run. With `not run` it holds the reason and the coordinator's answer in the coordinator's own words.
- The record holds no value other than the made-up one, and nothing was written outside the scratch folder and `./artifacts/`; `git status` shows no changed file of the repository outside this package.
- With `proof: failed` or `proof: not run`, the record ends with the question that goes back to the coordinator (how keyed servers are to be registered without the key on a command line), and the task's notes say that Task 5 and the key parts of Tasks 7 and 8 are not built.

## Phase 2: Honest results that need no proof

## Task 2: Report the gateway as installed only when it is healthy and registered in the user's settings

Change `install_airis_gateway` in `src/superclaude/cli/install_mcp.py` (`:243-486`); today it warns at `:446-450` and `:468-477` and then prints "installed successfully" and returns `True` at `:479-486` whatever happened.

Tests first, in the new file `tests/cli/test_mcp_honest_results.py`. The file starts with the autouse fixture of the Constraints section. A helper for the gateway tests replaces `check_docker_available` with a function that returns `True`, replaces `time.sleep` with a function that does nothing, and replaces `_run_command` with a fake that records every command and answers by its first words: `curl` downloads succeed, `docker compose` succeeds, the health check `curl -sf http://localhost:9400/health` and `claude mcp add` answer as the test sets them. The user's entry is set by writing `.claude.json` under the test's `CLAUDE_CONFIG_DIR`. Each test calls `install_mcp.install_airis_gateway()`.

- `test_unhealthy_gateway_is_a_failure`: the health check always fails and the add succeeds. Returns `False`; the output does not hold "installed successfully"; a `claude mcp add` command was recorded.
- `test_unregistered_gateway_is_a_failure`: healthy, the add fails with a text other than "already exists". Returns `False` and the output says the gateway is not registered.
- `test_gateway_already_registered_is_a_success` (guard): healthy, the add fails with "already exists", and the user's entry `airis-mcp-gateway` holds `"type": "sse"` and `"url": "http://localhost:9400/sse"`. Returns `True`.
- `test_already_exists_with_another_address_is_a_failure`: as the guard, but parametrized over an entry with another `url` and an entry with another `type`. Returns `False` and the output says the registration differs.
- `test_already_exists_without_a_user_entry_is_a_failure`: "already exists", and `.claude.json` holds no `airis-mcp-gateway` entry at top level. Returns `False`.
- `test_unknown_lookup_is_not_a_registration`: "already exists", and `.claude.json` is not valid JSON. Returns `False` and the output says the registration is not confirmed.
- `test_project_entry_does_not_hide_a_different_user_entry`: "already exists"; `.claude.json` holds a matching entry under `projects.<a path>.mcpServers` and a top-level entry with another `url`. Returns `False`.

Then the fix. After the health loop the registration is still attempted. The step is registered when the add returns 0, or when its error text holds "already exists" and `read_user_mcp_entry(AIRIS_GATEWAY["name"])` (`:744-757`) returns a known entry whose `type` equals `AIRIS_GATEWAY["transport"]` and whose `url` equals `AIRIS_GATEWAY["endpoint"]`. A known entry that differs prints that the existing registration has another address or transport; a missing entry prints that the gateway is not registered in the user's settings; an unknown lookup prints that the registration could not be confirmed; any other add failure, or an exception from the add, prints that the gateway is not registered. "installed successfully" and the "Next steps" lines are printed, and `True` returned, only when the gateway is healthy and registered. Otherwise the step prints what is missing (not healthy, with the check `curl http://localhost:9400/health`; not registered; or both), then `Run the same command again once it is fixed`, and returns `False`. The dry-run path (`:261-265`) is not changed.

Acceptance criteria:
- `./artifacts/t2-failing.md` is the summary of one `uv run pytest tests/cli/test_mcp_honest_results.py -q` run restricted to the seven tests above, on the code before the fix. It shows `test_gateway_already_registered_is_a_success` passing and the other six (seven cases, since one has two) failing.
- After the fix the same run passes, and `uv run pytest tests/cli/test_install_mcp_cli.py -q` still passes; its gateway tests (`:243-252`, `:297-340`) are not edited.
- A gateway that is slow on its first start is reported as a failure whose text names the health check command and says that the same command may be run again; the text never says "installed successfully".
- The caller is unchanged: `install_mcp_servers` (`:1436-1457`) already turns a `False` into a failed run and `src/superclaude/cli/main.py:356-358` into exit code 1.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:331

## Task 3: Show a server as installed only when a server of exactly that name is registered

Change `check_mcp_server_installed` in `src/superclaude/cli/install_mcp.py` (`:551-570`); today it looks for the name inside the text of `claude mcp list` (`:567`), so `tavily` counts as installed when only `my-tavily-proxy` is.

Test first, in `tests/cli/test_mcp_honest_results.py`:

- `test_similar_server_name_is_not_installed`: the fake `_run_command` answers `claude mcp list` with exit code 0 and a text that holds only `my-tavily-proxy`, and answers `claude mcp get tavily` with exit code 1. `install_mcp.check_mcp_server_installed("tavily")` is `False`.

Then the fix: the body becomes `return _run_mcp_get(server_name) is not None`, the exact lookup that already exists (`:573-593`). The docstring of `_run_mcp_get` (`:576-577`) and the comment in `install_mcp_server` (`:1145-1149`), which both describe the old name search, are rewritten to say what the code now does. The call sites keep their shape: `:1150` (followed by the existing second lookup at `:1151`, so the number of `claude` calls of an install is unchanged), `:1324`, `:1342`, and `src/superclaude/cli/recommend/plugin_eval.py:49`, which is read and not edited.

Acceptance criteria:
- `./artifacts/t3-failing.md` is the summary of one run of `test_similar_server_name_is_not_installed` on the code before the fix, and shows it failing.
- After the fix it passes, and `uv run pytest tests/cli/test_install_mcp_cli.py tests/cli/test_install_mcp_tavily.py tests/cli/test_install_mcp_registry.py -q` passes with none of those files edited by this task (they replace `check_mcp_server_installed` by a fake, `./artifacts/codegraph-grounding.md` lists the places).
- No code of `src/superclaude/cli/install_mcp.py` runs `claude mcp list` any more, and no comment or docstring in it still describes the installed check as a search inside a longer text.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:331

## Phase 3: Programs start without a shell

## Task 4: Start outside programs from `_run_command` without a shell

Depends on: Task 3

Change `_run_command` in `src/superclaude/cli/install_mcp.py` (`:119-148`); today, on macOS and Linux, it joins the arguments into one string and runs it through the user's shell (`:140-148`). It has 15 call sites (listed in `./artifacts/codegraph-grounding.md`); none of them is edited.

Tests first, in `tests/cli/test_mcp_honest_results.py`. These three tests call the real `_run_command`; the only program they start is a script the test writes under `tmp_path`.

- `test_commands_run_without_a_shell`: a small Python script under `tmp_path` writes its first argument to a file. `_run_command([sys.executable, <script>, "$HOME; echo x"], capture_output=True, text=True)` returns 0, the file holds exactly `$HOME; echo x`, and a spy on `subprocess.run` shows that no `shell` argument was passed.
- `test_missing_program_is_a_failed_result_not_an_exception`: `_run_command(["no-such-program"], capture_output=True, text=True)` returns a result with exit code 127 and raises nothing, and with `PATH` set to an empty folder `check_mcp_server_installed("tavily")` is `False`.
- `test_program_that_cannot_start_is_a_failed_result`: a file under `tmp_path` that is marked as a program and has no first-line interpreter. `_run_command([<that file>], capture_output=True, text=True)` returns a result with exit code 126 and raises nothing.

Then the fix. The defaults for `encoding` and `errors` (`:130-134`) stay. On Windows the list still gets `cmd /c` in front (`:136-139`). On every other system the list is passed as it is, each element as text, with no `shell`, no `executable` and no joined string. A `FileNotFoundError` at start returns a `subprocess.CompletedProcess` with exit code 127, and any other `OSError` at start returns one with exit code 126; both carry an empty output and a short error text that holds no argument of the command. `subprocess.TimeoutExpired` still reaches the caller. The docstring and the two comments about a shell and aliases (`:121`, `:141`, `:144`) are rewritten or removed, and an import that is no longer used is removed. `_bounded` (`:769-796`), the second function that starts programs, is not changed.

By hand, after the fix and after the coordinator's answer (Constraints), with the throwaway home of the source's section "Acceptance checks" (`T=$(mktemp -d)`, then the two folders and two files that section creates): run `HOME="$T" CLAUDE_CONFIG_DIR="$T" uv run superclaude mcp --list` once with `claude` on the `PATH`, and once with a `PATH` that holds `uv` and no `claude`.

Acceptance criteria:
- `./artifacts/t4-failing.md` is the summary of one run of the three tests on the code before the fix. It shows `test_commands_run_without_a_shell` and `test_program_that_cannot_start_is_a_failed_result` failing. `test_missing_program_is_a_failed_result_not_an_exception` is expected to pass already, because today's shell also answers 127; the summary and the task's notes say which it did.
- After the fix the three tests pass, and `grep -n "shell=True" src/superclaude/cli/install_mcp.py` prints nothing.
- `uv run pytest tests/cli/test_mcp_honest_results.py tests/cli/test_install_mcp_cli.py tests/cli/test_install_mcp_tavily.py tests/cli/test_install_mcp_registry.py tests/cli/test_install_codegraph.py tests/cli/test_install_retired_mcp.py -q` passes.
- Because this task changes a function that starts programs, the safety tests of the earlier parts are run again and their result is saved in `./artifacts/t4-earlier-parts.md`: `tests/cli/test_install_skill_safety.py`, `tests/cli/test_install_user_setup.py`, `tests/cli/test_install_retired_files.py`, `tests/cli/test_install_failures.py`, `tests/cli/test_update_command.py`, `tests/cli/test_install_keep.py` and `tests/cli/test_init_lite.py` by the executor, and `tests/cli/test_install_hooks.py` by the coordinator (Constraints), whose log is quoted in that file. All pass; if the coordinator's log has not arrived, the file says so and names the command that was sent.
- `./artifacts/t4-byhand.md` holds the two by-hand runs: with `claude` on the `PATH` the command exits with code 0 and lists every server of the registry and the gateway; with `claude` missing it exits with code 0, lists every server as not installed and prints no traceback. When the coordinator's answer was no, the file's first line is `by-hand check: not run` and it holds the answer in the coordinator's own words.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:331

## Phase 4: Keys stay out of commands

## Task 5: Register a keyed server by reference, never ask for the key, and change nothing while the variable is unset

Depends on: Task 1, Task 3

This task is built only when the first line of `./artifacts/t1-proof.md` is `proof: succeeded`. With `proof: failed` or `proof: not run` it changes no file of the repository and writes `./artifacts/t5-not-built.md`, which quotes that first line and says that today's key handling stays, that the three tests named below stay as they are, and that C-0531 and C-0438 stay open.

The change is in `install_mcp_server` in `src/superclaude/cli/install_mcp.py` (`:1110-1314`) and removes `prompt_for_api_key` (`:685-706`). The two keyed servers are `tavily` (`TAVILY_API_KEY`) and `morphllm-fast-apply` (`MORPH_API_KEY`).

Tests first, in `tests/cli/test_mcp_honest_results.py`, with `_run_command` replaced by a recording fake whose `claude mcp get`, `remove` and `add` answers the test sets, and with `click.prompt` and `click.confirm` replaced by functions that fail the test:

- `test_unset_variable_registers_nothing` (fresh install, both servers): the variable is not set and no entry exists. The result is `False`; no `claude mcp add` was recorded; the output names the variable, holds "not installed" and holds a line that starts with `export <NAME>=`.
- `test_unset_variable_keeps_the_existing_server` (both servers): the variable is not set and `claude mcp get` shows an older command. The result is `False`; no `remove` and no `add` was recorded; the output holds "kept the existing older registration" and the `export` line.
- `test_missing_key_is_not_asked_for`: with the variable unset and with it set, neither `click.prompt` nor `click.confirm` is called, and the module has no attribute `prompt_for_api_key`.
- `test_failed_add_after_removal_says_the_old_entry_is_gone`: the variable is set, the entry is older, the removal succeeds and the add fails. The result is `False` and the output holds "the old registration is gone" and "run the command again".
- `test_up_to_date_keyed_server_is_left_alone` (guard): the variable is not set and `claude mcp get` shows the expected command. The result is `True`; no `remove` and no `add`.
- `test_dry_run_names_the_missing_variable`: through the command line (`superclaude mcp -s tavily --dry-run` with click's test runner), the variable not set, once with no entry and once with an older entry: exit code 0, the output names the variable, and no `add` and no `remove` was recorded.
- `test_key_from_the_environment_never_reaches_a_command` (both servers, real run and dry run): the variable holds a made-up value. In the real run the recorded add command holds the element `<NAME>=${<NAME>}` right after an `-e`; in both runs the made-up value is in no recorded command and not in the output.
- `test_expansion_not_proven_registers_nothing`: with the module constant `ENV_REFERENCE_PROVEN` set to `False` by the test and the variable set, a fresh install and an older entry both give `False`, no `remove` and no `add`, and the output holds "cannot register this server without exposing its key".

Then the fix, in this order inside `install_mcp_server`:

- A module constant `ENV_REFERENCE_PROVEN = True`, with a one-line comment that names the Claude Code version of `./artifacts/t1-proof.md`.
- The "already up to date" exit (`:1175-1180`) stays first and is not changed: an up-to-date entry is never touched, whatever its key form.
- Right after it, and before the dry-run return of an older entry (`:1188-1193`), the removal (`:1199-1215`) and the add: for a server with `api_key_env`, the server is ready only when `ENV_REFERENCE_PROVEN` is true and the variable is set and not empty in the installer's environment.
- Not ready, real run: no command that changes a registration is run and the result is `False`. The text is "cannot register this server without exposing its key" when the constant is false; otherwise "not installed: `NAME` is not set" for a fresh install or "kept the existing older registration: `NAME` is not set" for an older entry, each followed by the line `export NAME="<your key>"`.
- Not ready, dry run: the same text is printed as what a real run would report, the existing preview lines are kept (the word "re-register" for an older entry), nothing is changed and the result is `True`.
- Ready: the one line that builds the environment pair (`:1238`) builds `f"{api_key_env}=${{{api_key_env}}}"`, so the command holds the text `NAME=${NAME}`; the variable's value is never read into the command. The call of `prompt_for_api_key` (`:1231-1235`) and the dry-run sentence about requesting a key (`:1226-1229`) go, and the function `prompt_for_api_key` is deleted.
- After a successful add of a keyed server the step also prints "keep `NAME` exported wherever Claude Code starts". When an older entry was replaced it also prints "the stored key was replaced by a reference to `NAME`", except when `read_user_mcp_entry` shows that the user's own old entry already held the reference text.
- When the add fails after a removal, the failure text also says "the old registration is gone; run the command again".
- `_mask_secret` (`:1282-1287`) is not changed.

Existing tests changed by this task, named so that nobody weakens the rule to keep them passing:

- `tests/cli/test_install_mcp_tavily.py:104-132` (`test_default_parameters_without_api_key`), changed on purpose: it is renamed `test_no_registration_without_the_key_variable` and now requires the result `False` and no recorded command when the variable is unset.
- `tests/cli/test_install_mcp_cli.py:151-164` (`test_mcp_menu_install_all_installs_the_individual_servers`), changed on purpose: "install all" without the two variables now ends with exit code 1; the servers that need no key are still added, the codegraph step still runs, no add names `tavily` or `morphllm-fast-apply`, and the output names both variables.
- `tests/cli/test_install_mcp_cli.py:266-277` (`test_mcp_other_servers_retain_requested_scope`), changed on purpose: it sets `TAVILY_API_KEY` to a made-up value and keeps its assertions about the scope.
- The helpers `_patch_install_path` (`tests/cli/test_install_mcp_tavily.py:60-74`) and `_patch_already_installed` (`:193`) stop replacing `prompt_for_api_key` and set `TAVILY_API_KEY` to the made-up value they are given, or remove it when they are given `None`; the fakes of `prompt_for_api_key` at `tests/cli/test_install_mcp_cli.py:153` and `:268` go. The tests that use the two helpers keep their assertions.

Acceptance criteria:
- With `proof: succeeded`: `./artifacts/t5-failing.md` is the summary of one run of the eight tests above on the code before the fix, and shows `test_up_to_date_keyed_server_is_left_alone` passing and the others failing.
- With `proof: succeeded`: after the fix `uv run pytest tests/cli/test_mcp_honest_results.py tests/cli/test_install_mcp_cli.py tests/cli/test_install_mcp_tavily.py tests/cli/test_install_mcp_registry.py -q` passes. The two dry-run tests `tests/cli/test_install_mcp_cli.py:208-228` and `:231-240` pass without being edited (exit code 0 with the variable unset, and the word "re-register").
- With `proof: succeeded`: `grep -rn --include='*.py' "prompt_for_api_key" src/` prints nothing (the tests may name the removed function), and no line of `src/superclaude/cli/install_mcp.py` puts the value of a key variable into a command or an echoed line.
- With `proof: succeeded`: a keyed server whose variable was set only for the install command is registered with the reference, and the printed text tells the user to keep the variable exported wherever Claude Code starts.
- With `proof: failed` or `proof: not run`: `./artifacts/t5-not-built.md` exists with the content named above, and `git diff` shows no change of this task in `src/` or `tests/`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:331

## Phase 5: Test clean-up, guide and changelog

## Task 6: Remove the "live" test that makes no call

Change `tests/cli/test_install_mcp_tavily.py`. `test_live_tavily_search_smoke` (`:371-376`) makes no call; its version check is already made by `test_tavily_registry_pins_0_2_22` (`:27-37`).

First move its one line that no other test has, `assert entry.get("api_key_env") == "TAVILY_API_KEY"` (`:376`), to the end of `test_tavily_registry_pins_0_2_22`. Then delete `test_live_tavily_search_smoke` with its `skipif` line (`:371`), delete the sentence about a live smoke test in the file header (`:7-8`, keeping the sentence before it), and remove the import of `os` (`:11`) when nothing else in the file uses it.

Acceptance criteria:
- `uv run pytest tests/cli/test_install_mcp_tavily.py -q` passes, and `test_tavily_registry_pins_0_2_22` fails when the registry's `api_key_env` of `tavily` is changed by hand and passes again when it is put back.
- With `TAVILY_API_KEY=made-up-value-1` set for the run, `uv run pytest tests/cli/test_install_mcp_tavily.py tests/cli/test_mcp_honest_results.py tests/cli/test_install_mcp_cli.py tests/cli/test_install_mcp_registry.py --collect-only -q` lists no test whose name holds `live`.
- `./artifacts/t6-passing.md` is the summary of one `uv run pytest tests/cli/test_mcp_honest_results.py tests/cli/test_install_mcp_cli.py tests/cli/test_install_mcp_tavily.py tests/cli/test_install_mcp_registry.py tests/cli/test_install_codegraph.py tests/cli/test_install_retired_mcp.py -q` run after Tasks 2 to 6, with every test passing.

## Task 7: Rewrite the API key section of the installation guide

Depends on: Task 5

Change `docs/user-guide/mcp-installation.md`, only the section "API Key Management" (`:127-153`).

With `proof: succeeded`: the sentence that SuperClaude asks for keys during installation (`:129`) and the whole prompt example (`:139-146`) go. The section says: export the variable before installing (the two `export` lines stay, `:150-153`); the installer never asks for a key and stores the text `${NAME}`, not the key; keep the variable exported wherever Claude Code starts, because Claude Code reads it when it starts the server; with the variable unset nothing is registered, an older registration is kept, and the command ends with exit code 1 (a dry run only reports it); and an up-to-date registration that still holds a typed key is left alone until the user exports the variable, runs `claude mcp remove <name>` and installs again. The subsection "Getting API Keys" (`:131-135`) stays.

With `proof: failed` or `proof: not run`: the file is not changed.

Acceptance criteria:
- With `proof: succeeded`: the section no longer says that the installer asks for a key, holds the five statements above in plain sentences, and every statement matches the behaviour Task 5 built (the variable names, the exit code, the `claude mcp remove <name>` step).
- With `proof: succeeded`: no line outside `:127-153` of the old file is changed, and the section holds no key value, only the placeholder text `your-api-key-here`.
- With `proof: failed` or `proof: not run`: `git diff docs/user-guide/mcp-installation.md` is empty and the task's notes quote the first line of `./artifacts/t1-proof.md`.

## Task 8: Write the changelog entry

Depends on: Task 2, Task 3, Task 4, Task 5, Task 6, Task 7

Add one entry at the top of the "Unreleased" section of `CHANGELOG.md` (above the part 07 entry at `:7`), headed with "(issue 1766, part 05)".

It says, in plain sentences: the gateway step now fails, with exit code 1, when the gateway is not healthy or not registered in the user's settings with the gateway's address and transport, and says what is missing; a server shows as installed only when a server of exactly that name is registered; the installer starts outside programs without a shell, so a search path or alias that only the shell's start-up files add is no longer seen. With `proof: succeeded` it also says: a server that needs a key is registered with a reference to its variable and never with the key; the installer no longer asks for a key; with the variable unset nothing is registered and an older registration is kept; "install all" without the keys ends with exit code 1; keep the variable exported wherever Claude Code starts; and an up-to-date registration with an old typed key is left alone until the user exports the variable, runs `claude mcp remove <name>` and installs again. With `proof: failed` or `proof: not run` it says nothing about keys.

Acceptance criteria:
- `CHANGELOG.md` holds the entry at the top of "Unreleased", every sentence of it matches what Tasks 2 to 7 built, and it claims nothing about keys unless the first line of `./artifacts/t1-proof.md` is `proof: succeeded`.
- The entry names no key value and no internal task number other than "issue 1766, part 05".
- No other entry of `CHANGELOG.md` is changed.
