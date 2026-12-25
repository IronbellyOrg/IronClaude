# Group 08: Hooks (Pass 3)

**Status**: Complete
**Files in group**: 44 (26 under `src/superclaude/hooks/`, 17 under `plugins/superclaude/hooks/`, plus `src/superclaude/cli/install_hooks.py`)   **Profiled**: 40   **Sampled / directory-assessed**: 1 directory (`tests/hooks/`, 49 files, by file list only)
**Date**: 2026-12-25
**Agent**: audit-comparator
**Tier**: Deep

## Answers to the group questions

**1. Is every hook script registered?** Of the 22 scripts in `src/superclaude/hooks/scripts/`, 17 are registered in `src/superclaude/hooks/hooks.json`, 3 are wired by another route, and 2 are installed but registered nowhere in this repository.

| Script | Where it is wired | Evidence |
|---|---|---|
| `freshness-session-start.sh` | hooks.json, SessionStart | `src/superclaude/hooks/hooks.json:18` |
| `codegraph-session-start.sh` | hooks.json, SessionStart (startup) | `hooks.json:28` |
| `freshness-user-prompt.sh` | hooks.json, UserPromptSubmit | `hooks.json:49` |
| `launch-level-guard.sh` | hooks.json, UserPromptSubmit and PreToolUse | `hooks.json:67`, `hooks.json:150` |
| `freshness-pre-edit.sh` | hooks.json, PreToolUse (Edit, Write) | `hooks.json:90` |
| `block-bare-python.sh` | hooks.json, PreToolUse (Bash) | `hooks.json:100` |
| `require-orca-worktree-agent.sh` | hooks.json, PreToolUse (Bash) | `hooks.json:110` |
| `block-detached-background.sh` | hooks.json, PreToolUse (Bash) | `hooks.json:120` |
| `ask-format-check.sh` | hooks.json, three times (PreToolUse, SubagentStop, Stop) | `hooks.json:130`, `:224`, `:245` |
| `sc-recommend-phase0.sh` | hooks.json, PreToolUse (Skill) | `hooks.json:140` |
| `launch-job-identity.sh` | hooks.json, PreToolUse (Bash) | `hooks.json:160` |
| `freshness-post-read.sh` | hooks.json, PostToolUse (Read) | `hooks.json:172` |
| `auggie-flag-clear.sh` | hooks.json, PostToolUse (Augment tools) | `hooks.json:183` |
| `freshness-subagent-start.sh` | hooks.json, SubagentStart | `hooks.json:194` |
| `pragmatic-subagent.js` | hooks.json, SubagentStart (run with `node`) | `hooks.json:203` |
| `freshness-subagent-stop.sh` | hooks.json, SubagentStop | `hooks.json:214` |
| `worker-stop-guard.sh` | hooks.json, Stop | `hooks.json:236` |
| `estimate-agent-guard.sh` | Agent frontmatter only | `src/superclaude/agents/issue-estimator.md:12` |
| `reject-workspace-writes.sh` | This repository's project settings only | `.claude/settings.json:10` |
| `launch-level-pre-push.sh` | Copied into a worktree as a git pre-push hook by the claim script | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1380` |
| `run-ledger-record.sh` | **Nowhere in this repository.** Its header says an outside change (Coder issue 545) registers it; the user guide tells an operator to add the entry by hand | `run-ledger-record.sh:19-20`, `install_hooks.py:92`, `docs/user-guide/run-ledger.md:54` |
| `freshness-file-changed.sh` | **Nowhere.** Already tracked in Pass 1/2 | `install_hooks.py:35-47` |

`hooks.json` also registers three scripts that live outside the hooks folder, and all three exist: `src/superclaude/scripts/session-init.sh` (`hooks.json:8`), `src/superclaude/skills/ccsession-tag/hooks/session-start.sh` (`hooks.json:38`) and `session-name.sh` (`hooks.json:58`, `:78`).

All 22 scripts are in the installer's copy list (`install_hooks.py:42-103`); `make verify-sync` checks that the list and the folder match (`Makefile:359-377`).

**2. Do the two `hooks.json` files disagree?** Yes. Measured overlap is 75% (154 vs 252 lines, 102 differing lines). The source file holds 24 registrations in 8 events; the plugin file holds 14 in 6 events. The plugin file lacks 10 registrations:

- SessionStart: `ccsession-tag/hooks/session-start.sh` (src `hooks.json:34-41`)
- UserPromptSubmit: `ccsession-tag/hooks/session-name.sh` (src `:54-61`)
- The whole SessionEnd event (src `:73-83`)
- PreToolUse: `block-detached-background.sh` (src `:115-123`), `ask-format-check.sh pre-tool` (src `:125-133`), `sc-recommend-phase0.sh` (src `:135-143`)
- SubagentStart: `pragmatic-subagent.js` (src `:199-206`)
- SubagentStop: `ask-format-check.sh subagent-stop` (src `:220-228`)
- The whole Stop event: `worker-stop-guard.sh`, `ask-format-check.sh stop` (src `:231-250`)

One registration differs in a setting: `freshness-subagent-start.sh` has `"async": true` in the plugin file (`plugins/superclaude/hooks/hooks.json:136`) and runs synchronously in the source file (src `:194-196`). Each matches its own script: the source script now prints text for the subagent and must be synchronous.

**3. Do hook scripts copy each other's helper code?** Yes, in four families; see the Duplication Matrix. The largest is a 250-line shell-command scanner copied whole from `block-bare-python.sh` into `require-orca-worktree-agent.sh`.

## Profiles

### Source folder `src/superclaude/hooks/`

| File | What it does | Nature | References | Similar files | Superseded? | Currently used? | Recommendation |
|---|---|---|---|---|---|---|---|
| `README.md` | auto-KEEP: profiled in Pass 2 (FLAG, stale). | | | | | | No new relation. |
| `__init__.py` | Empty package marker. | Python marker, 0 bytes | `tests/unit/test_cli_install.py:118` (Pass 1) | `plugins/superclaude/hooks/__init__.py`, identical | No | Packaging only | KEEP |
| `auggie-projects.txt.example` | Seed list of projects that the "search with Augment first" reminder applies to. Copied to `~/.claude/auggie-projects.txt` when that file is absent. | Data seed, 2 lines | `install_hooks.py:111`; read at `scripts/freshness-user-prompt.sh:162` | None | No | Yes, by the installer | **FLAG**: its 2 lines are host paths of one machine (`/config/workspace/InfraDocs`, `/config/workspace/IronClaude`). Every user gets them, and they match no project unless the checkout sits at that path. Action: ship an empty or commented seed. Settles it: owner says whether the seed is meant as an example or as real defaults. |
| `hooks.json` | The list of hook registrations the installer merges into `~/.claude/settings.json`. | JSON config, 252 lines | `install_hooks.py:549`; `Makefile:382`; `tests/cli/test_install_hooks.py:696,715,1193` | `plugins/superclaude/hooks/hooks.json`, 75% | No, it is the canonical one | Yes | KEEP |
| `scripts/ask-format-check.sh` | Checks that a question to a person is written as one "ask block"; warns by default. | Bash hook | `hooks.json:130,224,245`; `install_hooks.py:102`; `tests/hooks/test_ask_format_check*.py` | `worker-stop-guard.sh` (same mode-file scaffolding, about 12%, estimated by reading) | No | Yes | KEEP |
| `scripts/auggie-flag-clear.sh` | Removes the "search first" flag after an Augment tool call. | Bash hook, 33 lines | `hooks.json:183`; `install_hooks.py:53`; `Makefile:387` | Plugin copy, identical | No | Yes | KEEP |
| `scripts/block-bare-python.sh` | Blocks a Bash call that runs bare `python` or `pip`. | Bash hook with an awk scanner, 344 lines | `hooks.json:100`; `install_hooks.py:77`; `tests/cli/test_install_hooks.py:820` | `require-orca-worktree-agent.sh` (scanner copied, about 75%, estimated by reading); plugin copy identical | No | Yes | KEEP (canonical home of the scanner) |
| `scripts/block-detached-background.sh` | Blocks a background Bash call that hides its job behind a lone `&`. | Bash hook with its own small awk scanner, 131 lines | `hooks.json:120`; `install_hooks.py:83` | Shares only the 25-line jq/awk wrapper with the two scripts above; scanner is separate code | No | Yes | KEEP |
| `scripts/codegraph-session-start.sh` | Starts one background code-index build on a checkout's first session. | POSIX sh hook, 32 lines | `hooks.json:28`; `install_hooks.py:73`; `tests/cli/test_install_hooks.py:735` | Plugin copy identical | No | Yes | KEEP |
| `scripts/estimate-agent-guard.sh` | Limits what the issue-estimator agent may read and write. | Bash hook | `src/superclaude/agents/issue-estimator.md:12`; `install_hooks.py:97`; `estimate_lookup.py:1846` | None | No | Yes, only while that agent runs | KEEP |
| `scripts/freshness-file-changed.sh` | auto-KEEP: profiled in Pass 2 (FLAG, registered nowhere). | | | | | | New relation: it is the only writer of `changes.jsonl`, which `freshness-user-prompt.sh:82-100` and `freshness-pre-edit.sh:98-105` still read. Retiring it leaves two dead branches there. |
| `scripts/freshness-post-read.sh` | Records each file Read. | Bash hook, 56 lines | `hooks.json:172`; `install_hooks.py:46` | Plugin copy, 87% | No | Yes | KEEP |
| `scripts/freshness-pre-edit.sh` | Blocks an edit of a file not read in the last 30 minutes. | Bash hook, 141 lines | `hooks.json:90`; `install_hooks.py:45` | Plugin copy, 86% | No | Yes | KEEP |
| `scripts/freshness-session-start.sh` | Prints a session context block; trims the read log. | Bash hook, 154 lines | `hooks.json:18`; `install_hooks.py:43` | Plugin copy, 78% | No | Yes | KEEP |
| `scripts/freshness-subagent-start.sh` | Counts running subagents and injects the Bash inspection policy. | Bash hook, 86 lines | `hooks.json:194`; `install_hooks.py:48` | Plugin copy, 40%; `freshness-subagent-stop.sh` (same counter block) | No | Yes | KEEP |
| `scripts/freshness-subagent-stop.sh` | Decrements the subagent counter. | Bash hook, 30 lines | `hooks.json:214`; `install_hooks.py:49` | Plugin copy identical | No | Yes | KEEP |
| `scripts/freshness-user-prompt.sh` | Prints a per-prompt context line and the "search first" reminder. | Bash hook, 266 lines | `hooks.json:49`; `install_hooks.py:44` | Plugin copy, 76% | No | Yes | KEEP |
| `scripts/launch-job-identity.sh` | Tags Bash calls of a governed session so later checks know who ran them. | Bash hook with embedded Python, 590 lines | `hooks.json:160`; `install_hooks.py:85`; `tests/cli/test_install_hooks.py:1035` | Plugin copy identical | No | Yes | KEEP |
| `scripts/launch-level-guard.sh` | Restricts what a session launched by an issue claim may do. | Bash hook, 977 lines | `hooks.json:67,150`; `install_hooks.py:88`; `tests/cli/test_install_hooks.py:1201` | Plugin copy identical; shares one branch-name pattern with the pre-push hook (`:272` vs `launch-level-pre-push.sh:46`) | No | Yes | KEEP |
| `scripts/launch-level-pre-push.sh` | Git pre-push hook that refuses pushes a governed session may not make. | Bash git hook, 903 lines | `orca_worktree.py:1380`; `install_hooks.py:91`; hash pinned at `tests/cli/test_install_hooks.py:1211` | Plugin copy identical; `tests/hooks/fixtures/launch-level-pre-push-v4.sh` and `-v5.sh` are older versions kept as test data (not compared here) | No | Yes | KEEP |
| `scripts/pragmatic-subagent.js` | Injects the Pragmatic output style into every subagent. | Node script, 22 lines | `hooks.json:203`; `install_hooks.py:66`; `tests/hooks/test_pragmatic_subagent.py:21` | None | No | Yes | KEEP. Note: it exits 1 when the style file is missing (`:21`), while the shell hooks state "never exit 1". |
| `scripts/reject-workspace-writes.sh` | Blocks writes into `.claude/skills/*-workspace/` and names the right folder. | Bash hook, 39 lines | `.claude/settings.json:10`; `install_hooks.py:63`; `tests/cli/test_install_hooks.py:754` | None | No | Yes, in this repository only | KEEP |
| `scripts/require-orca-worktree-agent.sh` | Blocks `orca worktree create` without `--agent`. | Bash hook with an awk scanner, 358 lines | `hooks.json:110`; `install_hooks.py:80`; `tests/cli/test_install_hooks.py:916` | `block-bare-python.sh`, about 75% (estimated by reading); plugin copy identical | No | Yes | **FLAG**: the scanner at `:75-339` is a copy of `block-bare-python.sh:77-328` with about 13 added or changed lines; the header says so (`:20-25`). A scanner fix must be made in both. Action: add a test that the shared scanner lines stay equal, or generate both from one source. Settles it: whether such a test already exists (not searched). |
| `scripts/run-ledger-record.sh` | After `orca orchestration run-create` or `worker-start`, records the new Run in the Run ledger. | Bash hook, 70 lines | `install_hooks.py:93`; `tests/run_ledger/test_hook.py`; `docs/user-guide/run-ledger.md:54` | Plugin copy identical | No | Only where an operator registered it by hand | KEEP (documented manual registration) |
| `scripts/sc-recommend-phase0.sh` | Prints a reminder when the recommend skill starts. | Bash hook, 104 lines | `hooks.json:140`; `install_hooks.py:70` | None | No | Yes | KEEP. Note for the owner: `:51-54` names `src/superclaude/core/HOW-WE-WORK.md` after the installed path (allowed), but then says to read the src copy first inside a checkout. Whether that order fits the "installed path first" rule is the owner's call. |
| `scripts/worker-stop-guard.sh` | Logs each stop of an Orca worker; blocks only in enforce mode. | Bash hook | `hooks.json:236`; `install_hooks.py:99`; `tests/hooks/test_worker_stop_guard*.py` | `ask-format-check.sh` (same scaffolding) | No | Yes | KEEP |

### Plugin folder `plugins/superclaude/hooks/`

| File | What it does | Nature | References | Similar files | Superseded? | Currently used? | Recommendation |
|---|---|---|---|---|---|---|---|
| `__init__.py` | auto-KEEP: profiled in Pass 2 (KEEP). | | | | | | No new relation. |
| `hooks.json` | Plugin copy of the registration list. | JSON config, 154 lines | `tests/cli/test_install_hooks.py:715,798,890,996` (4 tests read it); `scripts/build_superclaude_plugin.py:76` (copies the folder); listed as known drift at `docs/testing/release/plugin-drift.md:47` | Source file, 75% | Yes, by the source file | By tests only. No loader found: `.claude-plugin/plugin.json` names no hooks, and the installer reads only the source file (`install_hooks.py:546-550`). | **FLAG**: (a) it lacks 10 registrations (listed above); (b) every command points at `~/.claude/hooks/...` (0 matches for `CLAUDE_PLUGIN_ROOT` in the folder), so the 15 scripts beside it are never run from the plugin folder; (c) it registers `auggie-flag-clear.sh` (`:123`) although the plugin's own prompt and session-start scripts lack the code that sets the flag it clears. Action: decide with Group 03 whether the plugin tree is refreshed or retired; if kept, regenerate this file from the source file. |
| `scripts/auggie-flag-clear.sh` | Copy of the source script. | Bash hook | `plugins/.../hooks.json:123`; no test pins it | Identical | No | No runner found | KEEP (goes with the tree decision) |
| `scripts/block-bare-python.sh` | Copy. | Bash hook | `tests/cli/test_install_hooks.py:820` (byte-equal test) | Identical | No | Test only | KEEP |
| `scripts/codegraph-session-start.sh` | Copy. | sh hook | `tests/cli/test_install_hooks.py:735` | Identical | No | Test only | KEEP |
| `scripts/freshness-file-changed.sh` | auto-KEEP: profiled in Pass 2 (FLAG). | | | | | | No new relation. |
| `scripts/freshness-post-read.sh` | Older copy. | Bash hook, 48 lines | `plugins/.../hooks.json:112`; drift list `plugin-drift.md:49` | Source, 87% | Yes | No runner found | **FLAG**: lacks the "build the line, then write it once" fix (src `:42-53`), so an interrupted write can leave a broken log line. |
| `scripts/freshness-pre-edit.sh` | Older copy. | Bash hook, 121 lines | `plugins/.../hooks.json:60`; `plugin-drift.md:50` | Source, 86% | Yes | No runner found | **FLAG**: lacks two fixes. It blocks a Write that creates a new file (no `create_allowed` branch, src `:78-84`), and one broken log line hides every later record (src `:57-69`). |
| `scripts/freshness-session-start.sh` | Older copy. | Bash hook, 97 lines | `plugins/.../hooks.json:18`; `plugin-drift.md:51` | Source, 78% | Yes | No runner found | **FLAG**: lacks the read-log trimming (src `:24-54`) and the "search first" state handling (src `:120-143`). |
| `scripts/freshness-subagent-start.sh` | Older copy: counter only. | Bash hook, 26 lines | `plugins/.../hooks.json:134`; `plugin-drift.md:52` | Source, 40% | Yes | No runner found | **FLAG**: lacks the policy injection (src `:33-84`) and the session-id character check (src `:16-18`). |
| `scripts/freshness-subagent-stop.sh` | Copy. | Bash hook | `plugins/.../hooks.json:146`; no test pins it | Identical | No | No runner found | KEEP |
| `scripts/freshness-user-prompt.sh` | Older copy. | Bash hook, 189 lines | `plugins/.../hooks.json:39`; `plugin-drift.md:53` | Source, 76% | Yes | No runner found | **FLAG**: lacks the whole "search first" block (src `:127-192`). |
| `scripts/launch-job-identity.sh` | Copy. | Bash hook | `tests/cli/test_install_hooks.py:1035` | Identical | No | Test only | KEEP |
| `scripts/launch-level-guard.sh` | Copy. | Bash hook | `tests/cli/test_install_hooks.py:1201` | Identical | No | Test only | KEEP |
| `scripts/launch-level-pre-push.sh` | Copy. | Bash git hook | `tests/cli/test_install_hooks.py:1219,1233` (byte and hash pins) | Identical | No | Test only. Nothing installs it from the plugin folder; the claim script reads `~/.claude/hooks/` (`orca_worktree.py:1380`). | KEEP |
| `scripts/require-orca-worktree-agent.sh` | Copy. | Bash hook | `tests/cli/test_install_hooks.py:916` | Identical | No | Test only | KEEP |
| `scripts/run-ledger-record.sh` | Copy. | Bash hook | `tests/cli/test_install_hooks.py:927` | Identical | No | Test only; registered in neither `hooks.json` | KEEP |

### Installer

| File | What it does | Nature | References | Similar files | Superseded? | Currently used? | Recommendation |
|---|---|---|---|---|---|---|---|
| `src/superclaude/cli/install_hooks.py` | Copies the hook scripts to `~/.claude/hooks/` and merges the registrations into `~/.claude/settings.json` with a backup. | Python module, 621 lines | `Makefile:361`; `tests/cli/test_install_hooks.py:36` and others; `tests/hooks/*_registration.py` | The other `install_*.py` modules (Group 09 compares them) | No | Yes | **FLAG** (minor, two points): (1) `validate_session_id` (`:611-620`) is called only by tests (`tests/cli/test_install_hooks.py:548-550`); the hooks check ids themselves with two different patterns (`freshness-subagent-start.sh:16-18`, `launch-level-guard.sh:33-35`). `CHANGELOG.md:1149` already admits it is unused. Action: delete it with its test, or have the hooks use one pattern. (2) The list `_FRESHNESS_SCRIPTS` (`:42-103`) holds all 22 scripts, of which 7 are freshness scripts; the name misleads. Renaming touches `Makefile:361-377` and at least 8 test assertions. |

## Directory-level note: `tests/hooks/` (49 files, file list only)

- Contents: 30 `test_*.py` files, 1 helper (`git_mode.py`), 1 `__init__.py`, 17 fixture files (2 older versions of the pre-push hook, 13 under `fixtures/launch_level/`, 2 under `fixtures/worker_stop/`).
- 18 of the test files name `hooks/scripts` or `hooks.json` (42 matches), so they target live scripts.
- Tests for hooks are spread over five folders: `tests/hooks/`, `tests/cli/` (`test_install_hooks.py`, `test_codegraph_session_start_hook.py`, `test_verify_sync_hooks.py`), `tests/run_ledger/test_hook.py`, `tests/skills/test_sc_recommend_routing_contract.py`, `tests/unit/test_cli_install.py`. That is spread, not duplication, as far as file names show.
- No test file in `tests/hooks/` is named after `freshness-session-start`, `freshness-user-prompt`, `freshness-post-read`, `freshness-subagent-stop` or `reject-workspace-writes`. `test_auggie_first.py` may cover the first two; I did not read test bodies.

## Duplication Matrix

| File A | File B | Overlap % | Key Differences | Recommendation |
|--------|--------|-----------|-----------------|----------------|
| `src/.../hooks/hooks.json` | `plugins/.../hooks/hooks.json` | 75% | Plugin lacks 10 registrations and 2 whole events (SessionEnd, Stop); `async` differs on subagent-start | FLAG: regenerate from source or retire with the plugin tree |
| `src/.../freshness-subagent-start.sh` | plugin copy | 40% | Plugin has the counter only; no policy injection, no id check | FLAG: source is canonical |
| `src/.../freshness-user-prompt.sh` | plugin copy | 76% | Plugin lacks the "search first" block; passes arguments to its envelope builder instead of globals | FLAG: source is canonical |
| `src/.../freshness-session-start.sh` | plugin copy | 78% | Plugin lacks log trimming and "search first" state | FLAG: source is canonical |
| `src/.../freshness-pre-edit.sh` | plugin copy | 86% | Plugin blocks new-file writes; not robust to a broken log line; shorter block messages | FLAG: source is canonical |
| `src/.../freshness-post-read.sh` | plugin copy | 87% | Plugin streams jq output straight into the log | FLAG: source is canonical |
| `src/.../freshness-file-changed.sh` | plugin copy | 94% | Already tracked in Pass 1/2 | Already tracked |
| 9 scripts: `auggie-flag-clear`, `block-bare-python`, `codegraph-session-start`, `freshness-subagent-stop`, `launch-job-identity`, `launch-level-guard`, `launch-level-pre-push`, `require-orca-worktree-agent`, `run-ledger-record` | plugin copies | 100% | None. 7 are held equal by tests; `auggie-flag-clear` and `freshness-subagent-stop` are equal with no test | KEEP |
| `src/.../hooks/__init__.py` | plugin copy | 100% | Both empty | KEEP |
| `block-bare-python.sh` | `require-orca-worktree-agent.sh` | about 75% (estimated by reading) | Same awk scanner; the second adds `track`, `fin`, an `isorca` flag and 5 call sites, and a different final check and message | FLAG: guard the copy with a test or one source |
| `block-bare-python.sh` | `block-detached-background.sh` | about 15% (estimated by reading) | Same jq/awk wrapper and exit contract; scanner is different, smaller code | KEEP |
| `ask-format-check.sh` | `worker-stop-guard.sh` | about 12% (estimated by reading the first 160 lines of each and both log writers) | Identical settings block (`:20-26` vs `:13-19`), exit trap, and 17-line mode-file reader (`:53-69` vs `:57-73`); the mode resolvers have the same shape but one adds `warn`, the other records source and reason; log rotation differs (rename vs numbered series) | KEEP: standalone files by design; note that a fix to the mode-file reader must be made twice |
| `freshness-subagent-start.sh` | `freshness-subagent-stop.sh` | about 25% of the longer file (estimated by reading) | Same locked counter block, one adds 1, one subtracts 1; start also injects policy and uses a 0.2 s lock wait | KEEP |
| Freshness family (8 scripts) | each other | small snippets | The line that reads the session id appears in 8 scripts, the locked-counter block in 5, the timestamp fallback in 6 (17 pattern matches over 8 files) | KEEP: 3 to 10 lines each |
| `launch-level-guard.sh:272` | `launch-level-pre-push.sh:46` | one line | The same branch-name pattern, also said to be repeated in `src/superclaude/cli/branch_roles.py:11` (its comment; the Python line itself was not read) | KEEP: three copies of one pattern must change together |

## Files to CONSOLIDATE / MOVE / FLAG / DELETE

- `plugins/superclaude/hooks/hooks.json`: FLAG. 10 registrations missing; all commands point outside the plugin folder; one registration clears a flag the plugin never sets. Evidence in its profile.
- `plugins/superclaude/hooks/scripts/freshness-pre-edit.sh`: FLAG. Missing two bug fixes present in the source copy (new-file writes blocked; one bad log line hides later records).
- `plugins/superclaude/hooks/scripts/freshness-post-read.sh`: FLAG. Missing the safe-append fix.
- `plugins/superclaude/hooks/scripts/freshness-session-start.sh`: FLAG. Missing log trimming and flag handling.
- `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh`: FLAG. 40% overlap; missing policy injection.
- `plugins/superclaude/hooks/scripts/freshness-user-prompt.sh`: FLAG. Missing the "search first" block.
  - For these five the drift is a recorded baseline (`docs/testing/release/plugin-drift.md:49-53`), so the drift itself is already known. What is new is that the gap is behaviour (bug fixes), not wording. If any is refreshed, remove its line from that list or `tests/skills/test_release_testing_baselines.py` fails.
- `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`: FLAG. 250-line scanner copied from `block-bare-python.sh`.
- `src/superclaude/hooks/auggie-projects.txt.example`: FLAG. Ships one machine's paths to every user.
- `src/superclaude/cli/install_hooks.py`: FLAG (minor). Helper used only by tests; misleading list name.
- Already tracked in Pass 1/2, not re-flagged: `src/superclaude/hooks/README.md`, `src/superclaude/hooks/scripts/freshness-file-changed.sh`, `plugins/superclaude/hooks/scripts/freshness-file-changed.sh`, `plugins/superclaude/hooks/__init__.py`.
- No DELETE, CONSOLIDATE or MOVE. The plugin copies cannot be deleted one by one: 7 are pinned by tests and the count `hook_scripts=15` is pinned at `plugin-drift.md:78`.

## Broken References Found

None verified. Every command in `src/superclaude/hooks/hooks.json` resolves to a source file. `docs/designs/sc-issue-launch-level-hook.md` (named at `launch-level-guard.sh:3`) and `docs/user-guide/run-ledger.md` (named at `run-ledger-record.sh:20`) exist.

One reference that points outside its own tree: `plugins/superclaude/hooks/hooks.json:8` runs `~/.claude/hooks/session-init.sh`, while the plugin's copy sits at `plugins/superclaude/scripts/session-init.sh`. It is not a missing file, but the plugin never places it at the named path.

## Remaining / Not Audited

- `estimate-agent-guard.sh`, `launch-job-identity.sh`, `launch-level-guard.sh`, `launch-level-pre-push.sh`: only the first 60 to 75 lines and the function lists were read. Internal duplication between the guard (977 lines) and the pre-push hook (903 lines) beyond the one shared pattern was not measured.
- `ask-format-check.sh` and `worker-stop-guard.sh`: the first 160 lines and the log writers were read, not the rest.
- `tests/hooks/**`: file list and one grep only; no test body was read. The two older pre-push fixtures were not compared with the current hook.
- Whether a test already holds the two awk scanners equal was not searched.
- Whether `~/.claude/output-styles/pragmatic-helper.md` (read by `pragmatic-subagent.js:7`) has a source file was not checked.
- `install_hooks.py:7` cites a path under `.dev/`; hidden paths are out of scope and it was not checked.
- How a plugin user would actually receive `plugins/superclaude/hooks/` was not established: `docs/developer-guide/plugin-mirror.md:13` says the build script is expected to fail, and nothing was run.

## Summary

- DELETE: 0 | CONSOLIDATE: 0 | MOVE: 0 | FLAG: 9 | KEEP: 31 | Broken references: 0
- Carried from Pass 2 without re-audit: 4 files (3 FLAG, 1 KEEP).

## Notes

- The plugin hooks folder is a frozen older snapshot plus 7 test-pinned copies. Its registration file would only work on a machine where `superclaude install` already ran, in which case the source registrations are already in place. No runtime consumer of the plugin copies was found in the repository.
- Two scripts are shipped to every user and registered by nothing in this repository: `freshness-file-changed.sh` (already tracked) and `run-ledger-record.sh` (documented as a manual step).
- The shell hooks are written as standalone files on purpose (`require-orca-worktree-agent.sh:25`), which is why helper code is copied instead of shared. The cost is a double fix for the scanner and for the mode-file reader.
