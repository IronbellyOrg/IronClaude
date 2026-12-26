# Make the MCP server setup report honestly and keep keys out of commands

Parent: issue 1766 (audit follow-up: installer, doctor, gateway install, default user settings). Deliverable 5 of 11. Size: about 4 hours (a share of an estimate, not measured). State: ready (the key change waits for a proof made inside this work).

## In plain words

Background: `superclaude mcp` sets up MCP servers (Model Context Protocol servers, which are helper programs that Claude Code can start and talk to) by adding a registration (the entry in Claude Code's settings that tells it about one server). Today it can say "installed" when the server is not working or not registered, it can remove a working registration before it has the key needed to replace it, and it puts an API key into a command line. It can also show a server as installed because a different server has a similar name.

What each answer does: No answer needed.

Risks: Claude Code may not expand a `${NAME}` reference (replace it with the variable's value), in which case the installer cannot add servers that need a key. Starting programs without a shell may mean that a program found before is not found, though only a search path or alias that the shell's own start-up files add for non-interactive commands is lost. Users will see changes on purpose: a server which needs a key is no longer registered without it, the installer no longer asks for a key, "install all" without the keys ends with exit code 1, and a gateway that is unhealthy or not registered is reported as a failure. (The gateway is one MCP server, run in Docker, a program that runs packaged software in isolation, that starts several other servers behind one address.)

## What it delivers

`superclaude mcp` says "installed" only when it is, does not remove a working registration before it can replace it, keeps keys out of every command, and shows the right servers as installed.

It settles these audit statements (an audit id is the number of one statement from a review of the code, recorded in `.dev/issues/1766/accuracy-check.md`):

- C-0437: the gateway install reports success when the gateway is unhealthy or not registered.
- C-0438: a server's registration is removed before the API key is obtained.
- C-0530: the check for an installed server only searches for the name inside a longer text.
- C-0531: an API key is passed on a command line.
- C-0689: there are two ways of running external commands, and one of them goes through a shell.
- C-1051: a test called "live" search test makes no call.

C-0531 (the key on a command line) is settled only if the proof described below succeeds.

## The rules

### Honest success reports

**Rule:** a step returns success only when the thing it names is in place, and a failure makes the exit code 1.

| Place | Today | Required |
|---|---|---|
| Gateway (`install_mcp.py:446-450`, `:468-477`, `:479-486`) | Warns, then prints "installed successfully" and returns success | Registration is still attempted when the health check fails. Success is printed and returned only when the gateway is healthy **and** registered. Otherwise print what is missing and `Run the same command again once it is fixed`, and return failure. "already exists" (`:470`) counts as registered only under the matching rule below |

**Matching rule for "already exists".** The name alone does not prove a correct registration. It counts only when the exact entry in the user's own settings has the gateway's address and transport (the way Claude Code talks to the server). Read it with the existing `read_user_mcp_entry` (`install_mcp.py:744-757`), which keeps three results apart:

| Result of the lookup | Meaning for the gateway step |
|---|---|
| The entry is present | Registered only if address and transport match; otherwise a failure that says they differ |
| The entry is missing | Not registered; failure |
| The lookup itself failed, so the answer is unknown | Not confirmed; failure that says so |

An entry of the same name that belongs to a project does not count as the user's registration.

The caller already turns a gateway failure into exit code 1 (`install_mcp.py:1448-1457`, `main.py:357-358`), so no new plumbing is needed.

### First step: the proof

Before any key code is written, prove that Claude Code expands a `${NAME}` reference in a server's environment values. Use a throwaway profile, a dummy value and a stand-in server that records its environment. Show that the server receives the value, and that an unset variable does not stop other servers from loading. Record the Claude Code version. This is a build step, not a check on the user's machine.

The proof is made with a server registered in the **user's** settings (the place the installer writes to), not only in a project's `.mcp.json` file.

**What happens when the proof fails** (Decide's condition of 2026-12-25, which replaces the earlier rule here). Only the key change stops: today's key handling stays in place for a keyed server (a server that needs a key), the keyed-server rule below is not built, and the three tests named under it stay as they are. C-0531 (the key on a command line) and C-0438 (registration removed before the key is obtained) stay open, and the question goes back to the coordinator. The rest of this work still ships.

### Keyed-server rule

> **Keyed-server rule.** The "already up to date" exit (`install_mcp.py:1175-1180`) stays first. After it, and before any removal or add, a server that needs a key is **ready** only when both are true: (1) this work has proven that Claude Code expands `${NAME}` in a server's environment values, and (2) the variable is set and not empty for the installer. If it is not ready, the step changes no registration, says why, and returns failure. If it is ready, the step registers the text `NAME=${NAME}`, never the value. A dry run applies the same test and only previews the result.

A dry run is a run that only prints what would be done and changes nothing.

| Case | Changed? | What the step reports |
|---|---|---|
| Entry already up to date, whatever its key form | No | "Already installed", success, as today |
| Fresh install, ready | Reference added | Success, plus "keep `NAME` exported wherever Claude Code starts" |
| Outdated entry with a typed key, ready | Old entry removed, reference added | Success, plus "the stored key was replaced by a reference to `NAME`" |
| Same, but the add fails after the removal | Old entry gone | Failure: "the old registration is gone; run the command again". The variable still holds a key |
| Fresh install, variable unset | No | Failure: "not installed: `NAME` is not set", with the `export` line |
| Outdated entry, variable unset | No | Failure: "kept the existing older registration: `NAME` is not set", with the `export` line |
| Expansion not proven, fresh or outdated | No | Failure: "cannot register this server without exposing its key" |

**Details of the rule.**

- **A dry run returns success (exit code 0)** even when the server is not ready. It prints what is missing. Two existing tests require exit code 0 with the variable unset: `tests/cli/test_install_mcp_cli.py:208-223` and `:231-240`. The second also needs the word "re-register" in the output.
- **One line builds the reference:** the line where the value enters the command today (`install_mcp.py:1238`). That covers both servers that use a key (`MORPH_API_KEY` and `TAVILY_API_KEY`) and the dry-run path.
- **Existing tests that must change on purpose,** because they require today's "register without a key": `tests/cli/test_install_mcp_cli.py:151-164` and `:266-277`, and `tests/cli/test_install_mcp_tavily.py:104-132`. Name them in the implementation plan, so that nobody weakens the rule to keep them passing.
- **Visible change.** Today a person can decline the key and still register the server (`install_mcp.py:703-706`). After this change they cannot, and "install all" without the keys ends with exit code 1. List this in the pull request.
- **Answer on the visible change (2026-12-25).** Decide (the tool that recommends an answer) answered "Accept the change, with one condition", relayed by the coordinator (the agent session that assigns this work). It is not an owner decision; the owner is told and can overrule it. The condition: do the proof first, and do it in user settings, because Claude Code's guide describes such references only for a project's `.mcp.json` file. The pull request names the three changed tests and the new exit code.
- **Release note.** An up-to-date entry is never touched, so an old typed key stays in it until the user exports the variable, runs `claude mcp remove <name>` and installs again.

### Shell removal (C-0689, two ways of running external commands), a separately tested step

`_run_command` (`install_mcp.py:136-148`) stops building a shell string on macOS and Linux and passes the argument list directly. It has 15 call sites, so this is its own step with its own tests. The key change does not depend on it.

- Callers rely on a missing program giving a non-zero result rather than an exception (for example `:554-570`). The function returns exit code 127 when the program is missing, and 126 for any other operating-system error at start.
- The second function that starts programs, `_bounded` (`:769`), stays: it kills the whole process group on a timeout, and the required codegraph step depends on it. That step already starts `claude` without a shell (`:896`, `:938`).
- The comment about shell aliases goes.

### Required behaviour in particular cases

| Case | Required behaviour |
|---|---|
| The gateway is slow on its first start | Reported as a failure, although it may come up later. The message says how to check it, and running the command again is safe |
| The gateway's name is already registered with another address | Not counted as registered; failure |
| A server's key was typed earlier, and the server is now outdated | With the variable set, the old entry is replaced by one with a reference. With it unset, the old entry stays and the step fails |
| A new server needs a key and the variable is unset | Nothing is registered and the step fails. A dry run only reports it and returns success |
| The variable was set only for the install command | In later sessions the variable is unset. According to Claude Code's guide, as reported by Decide (the tool that recommends an answer) on 2026-12-25 and not checked here, Claude Code then only warns and passes the text `${NAME}` on as it is, so the server gets no working key. The proof records what really happens. The message says to keep the variable exported wherever Claude Code starts |

### What changes

- **Gateway result (C-0437, false success report):** as in "Honest success reports" above, with the matching rule for "already exists".
- **Keys (C-0438, registration removed before the key is obtained; C-0531, key on a command line):** the keyed-server rule above. The installer no longer asks for a key.
- **Shell removal (C-0689, two ways of running commands):** its own step, described above.
- **Exact name (C-0530, name search instead of an exact check):** `check_mcp_server_installed` (`install_mcp.py:551-570`) returns `_run_mcp_get(name) is not None`, the exact lookup that already exists (`:573`). The number of `claude` calls stays the same.
- **Test that tests nothing (C-1051, "live" test that makes no call):** `test_live_tavily_search_smoke` (`tests/cli/test_install_mcp_tavily.py:371-376`) makes no call. Its version check is already made at `:27-37`. First move its one unique line, the check of the key name (`:376`), there. Then delete the test and the sentence about a live test in the file header.

## Files

Short file names are in `src/superclaude/cli/` unless a longer path is given. A line number that starts with a colon refers to the file named just before it. Line numbers are from commit 62c0bbaaf.

- `install_mcp.py`
- `docs/user-guide/mcp-installation.md` (the API key section, `:127-153`)
- `tests/cli/test_install_mcp_tavily.py`
- `tests/cli/test_install_mcp_cli.py`
- new `tests/cli/test_mcp_honest_results.py`

## Acceptance checks

By-hand checks use this throwaway home first:

```bash
T=$(mktemp -d); mkdir -p "$T/.claude/skills" "$T/.claude/hooks"
echo '{"keep": 1}' > "$T/.claude/settings.json"; echo mine > "$T/.claude/hooks/mine.sh"
```

1. `uv run pytest tests/cli -k "mcp or gateway or codegraph" -q` passes, and with `TAVILY_API_KEY=dummy` set nothing named "live" is collected.
2. `grep -n "shell=True" src/superclaude/cli/install_mcp.py` prints nothing.
3. `HOME="$T" CLAUDE_CONFIG_DIR="$T" uv run superclaude mcp --list` works with `claude` on the `PATH`. With `claude` missing, it lists every server as not installed and prints no traceback.
4. The pull request holds the record of the proof: the Claude Code version, what the stand-in server received, and what happened with the variable unset.

## Failing-first tests

A failing-first test fails on today's code and passes after the fix; a guard test already passes today.

All are in `tests/cli/test_mcp_honest_results.py`.

| Test | Asserts |
|---|---|
| `test_unhealthy_gateway_is_a_failure` | Health check always fails, sleep replaced: returns `False`, no "installed successfully", and registration was attempted |
| `test_unregistered_gateway_is_a_failure` | `claude mcp add` fails: returns `False` and says it is not registered |
| `test_gateway_already_registered_is_a_success` (guard) | "already exists", a user entry with the right address and transport, and a healthy gateway: returns `True` |
| `test_already_exists_with_another_address_is_a_failure` | "already exists", but the user entry has another address or transport: returns `False` |
| `test_already_exists_without_a_user_entry_is_a_failure` | "already exists", but the lookup says the user entry is missing: returns `False` |
| `test_unknown_lookup_is_not_a_registration` | "already exists", but the lookup itself fails: returns `False` and says the registration is not confirmed |
| `test_project_entry_does_not_hide_a_different_user_entry` | A project entry of the same name matches, the user entry differs: returns `False` |
| `test_unset_variable_registers_nothing` (fresh install) | No `add` command was run, the result is `False`, and the output names the variable and gives the `export` line |
| `test_unset_variable_keeps_the_existing_server` (outdated entry) | No `remove`, no `add`, result `False` |
| `test_missing_key_is_not_asked_for` | The prompt function of the terminal is never called |
| `test_failed_add_after_removal_says_the_old_entry_is_gone` | The add fails after the removal: result `False`, and the message says that the old registration is gone and to run the command again |
| `test_up_to_date_keyed_server_is_left_alone` (guard) | The variable is unset and the entry is up to date: success, no `remove`, no `add` |
| `test_dry_run_names_the_missing_variable` | The variable is unset: exit code 0, the output names the variable, and no command changes a registration |
| `test_key_from_the_environment_never_reaches_a_command` (`TAVILY_API_KEY` and `MORPH_API_KEY`, real run and dry run) | The add command holds, for example, `TAVILY_API_KEY=${TAVILY_API_KEY}`, and the real value is in no command and no output |
| `test_similar_server_name_is_not_installed` | `claude mcp list` output holds only `my-tavily-proxy` and the exact lookup fails: `tavily` shows as not installed |
| `test_commands_run_without_a_shell` | A real small program receives an argument holding `$HOME; echo x` unchanged, and `subprocess.run` is not given `shell` |
| `test_missing_program_is_a_failed_result_not_an_exception` | `_run_command(["no-such-program"])` returns 127, and `check_mcp_server_installed` returns `False` |
| `test_program_that_cannot_start_is_a_failed_result` | A script with no first-line interpreter returns 126 and raises nothing |

## Safety rules for this work

- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. Every run and every test uses a temporary HOME under the test's temporary folder, and sets every other path override the code reads (`CLAUDE_CONFIG_DIR` and the like) before the code under test is imported. No test uses the network, Docker or the real `claude` program. Never run `superclaude install` on the shared development machine at all.
- `superclaude install`, `update` and `doctor` are never run by hand on the shared development machine.
- Run the new tests before the fix (failing first) and paste the failing lines into the pull request. Guard tests pass today and only stop a later mistake.
- New tests go in new files where possible. Nobody edits `tests/unit/test_cli_install.py`, which several other open issues name.
- When a later deliverable edits a shared file writer or the shared function that starts programs, the safety tests of the earlier deliverables are run again and named in the pull request. This work changes the function that starts programs, so this applies.
- Merge `origin/integration` (the development branch) before each commit, because issue 1793 shares `tests/unit/test_cli_install.py` and issue 1170 plans a change to `main.py`.
- Write this work's own entry in `CHANGELOG.md` as its last commit, after taking in the newest development branch.
- Closing evidence: this issue closes with three things: the failing lines from before the fix, the passing run after it, and the result of the by-hand check.

## Needs first

Nothing has to be finished before this work starts. Inside the work, the proof that Claude Code expands `${NAME}` comes before any key code is written.

## May run in parallel with

This may run at the same time as every other deliverable except deliverable 4 (pinned gateway files, where to pin means to name one exact version): deliverable 1 (safe skill reinstall), 2 (safe settings rewrite and hook-script copy), 3 (pinned default plugin and browser install), 6 (`update`, `--list` and `doctor` without crashes), 7 (small guards and missing warnings), 8 (dangerous-mode prompt default), 9 (hand-added `codebase-memory-mcp` entry), 10 (remove unused code) and 11 (one copy loop).

Shared files that force an order:

- `install_mcp.py` and `docs/user-guide/mcp-installation.md`: this deliverable and deliverable 4 may go in either order, but never together.
- `CHANGELOG.md`: every deliverable edits it, each as its last commit after taking in the newest development branch.

## Not part of this

- Pinning the gateway's downloaded files (to pin means to name one exact version). That is deliverable 4, which waits for the owner's answer. This work makes the gateway's report honest in the meantime, but the unpinned download stays until deliverable 4 is done.
- Pinning the other unpinned MCP packages, such as `@playwright/mcp@latest` (`install_mcp.py:54`). No audit statement covers them.
- Rewriting an up-to-date registration that still holds an old typed key. It is never touched; the release note tells the user what to do.
- Not checked: no test, lint or installer was run, and none of the commands above were run.
- Not checked: whether Claude Code expands a `${NAME}` reference in a server's environment values. Nobody has proven it.
- Not checked: whether the gateway setup really fails today at its download step. This is inferred from a "not found" (HTTP 404) answer, not from a run.
- Not checked: what Docker and the gateway files do when run.

## Added by the coordinator on 2026-12-26 (message msg_0d33ffe9d181, 10:25 UTC)

This section is part of the source. Line numbers above are from commit 62c0bbaaf; the plan must read the files at the current head (b6d0f06aa or later) and use the current line numbers.

### Rules that stay (the coordinator's words)

"failing tests first; no key or token value in any command line, log line, test fixture or record (made-up values only, and never a real key in a file you write); nothing is installed on this machine and superclaude install, update, install --list and doctor are never run by hand; tests fake every outside program."

### One more task, if it fits (follow-up from part 07)

The coordinator's words: "Add to this part's plan, as its own small task if it fits the part's files, the follow-up from part 07 that the report write of init-lite checks less than the scaffold write (one shared refusal function); if it does not fit, say so in the plan and it stays a follow-up."

Facts for that task, from the merged part 07 code in `src/superclaude/cli/init_lite.py`:

- `_refuse_protected_scaffold` refuses a scaffold file when any of three checks says so: `_is_protected_context_path` (full resolve), `_leads_into_claude` (one link at a time, refuses on a step that cannot be examined and on a link loop) and `_behind_a_claude_link` (a walk of `.claude/`, refuses on an unreadable folder). A check that cannot finish also refuses.
- `_write_report` calls only `_is_protected_context_path` before it writes the report file.
- The wanted change: one function that answers "may init-lite write this path" with the union of the three checks, used by both the scaffold check and the report write, so that the report write refuses everything the scaffold write refuses. The scaffold check must refuse at least what it refuses today.
- Files of that task: `src/superclaude/cli/init_lite.py` and `tests/cli/test_init_lite.py`. These two files are not in the "Files" list of this part. The plan decides whether the task fits; if it does not, the plan says so in one sentence and the task stays a follow-up.

### Order of the pull request text (for the later submit step, not a plan task)

The pull request names the parent on exactly one line: "Refs IronbellyOrg/IronClaude#1766 (part 05)". No closing word. No new GitHub issue is created.

### The proof step and this machine

The proof ("First step: the proof") starts the real Claude Code program with a throwaway profile folder and a made-up value. It installs nothing and uses no real key. Whether it may be run on the shared development machine, and by whom, is asked of the coordinator before that step is run; the plan must make the proof its own first task and must say what is built and what is left out when the proof fails or cannot be run.

## Revision 1

- Replaces package: TASK-WF-part05Source-20261226-102847 (archived under .dev/tasks/archive/TASK-WF-part05Source-20261226-102847/)
- Review report: .dev/tasks/archive/TASK-WF-part05Source-20261226-102847/artifacts/reflect-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part05Source-20261226-112955 (archived under .dev/tasks/archive/TASK-WF-part05Source-20261226-112955/)
- Review report: .dev/tasks/archive/TASK-WF-part05Source-20261226-112955/artifacts/reflect-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
