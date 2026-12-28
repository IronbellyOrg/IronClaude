argv: git diff HEAD -- README.md docs src/superclaude/core src/superclaude/cli/eval src/superclaude/skills
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=343 of=343 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-221517/t2-diff-20261227T225151Z-534a3070.log sha256=534a3070c3df504d837c325b4f184e14e4a51b8af98badabae9a2c22f4d33120 bytes=38144 lines=343 redactions=0
@@ raw 1-343 sha256=534a3070c3df504d837c325b4f184e14e4a51b8af98badabae9a2c22f4d33120
diff --git a/README.md b/README.md
index f7a43cfef5..a6ff3bc05d 100644
--- a/README.md
+++ b/README.md
@@ -37,7 +37,7 @@ The README reflects the product/function of the repo first, while preserving the
 - **PM-agent patterns** for confidence, self-check, and reflexion
 - **MCP-aware development** with codegraph (installed and registered by default) and optional integrations such as Auggie, Tavily, and Context7
 - **Contributor workflow support** with source/dev-mirror sync between `src/superclaude/` and `.claude/`
-- **Context freshness hooks**, six active shell hooks that inject a per-turn `<session-context>` envelope and block edits against files that have not been Read in the last 30 minutes (a seventh script, `freshness-file-changed.sh`, is installed but not registered). See [`docs/user-guide/freshness-hooks.md`](docs/user-guide/freshness-hooks.md). 5.0.0 also installs a codegraph SessionStart hook that indexes each checkout on its first session (`SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` turns it off).
+- **Context freshness hooks**, six active shell hooks that inject a per-turn `<session-context>` envelope and block edits against files that have not been Read in the last 30 minutes. See [`docs/user-guide/freshness-hooks.md`](docs/user-guide/freshness-hooks.md). 5.0.0 also installs a codegraph SessionStart hook that indexes each checkout on its first session (`SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` turns it off).
 
 ## Repository purpose
 
diff --git a/docs/designs/sc-release-testing.md b/docs/designs/sc-release-testing.md
index 7b36665594..15d551090d 100644
--- a/docs/designs/sc-release-testing.md
+++ b/docs/designs/sc-release-testing.md
@@ -209,7 +209,7 @@ Sums: commands 38, skills 30, agents 45, hooks 23, CLI 19 (counted from the S12
 - **agent:** Tier C spawn probe. Spawn it once with a one-line read-only task; it must start and answer inside its tool list. An agent pinned to a model the session cannot serve is a finding, not a skip.
 - **hook:** Tier B. Run the installed script with a fed JSON event in a throwaway HOME and check the exit code and output (D09 helpers `gate`, `readhook`, `prompt`); check that its registration in `hooks.json` (or its "not registered" reason) matches; the freshness hooks also get the Tier C steps of D09.
 - **CLI top-level command:** Tier A `--help` on every runnable leaf exits 0; Tier B one read-only run per top-level command (for `reflect` only `reflect run --dry-run` or `--help`, because `reflect run` itself starts a `claude --print` subprocess, which the 16 Nov ruling forbids).
-- **Reuse first, for every group (section 21).** The group's existing pytest folders run in the CI `test` job on every pull request, and the merge commit `M` has the tree of `X`, so the step cites the path and says "covered by C1" and does not rerun it. The Tier A and B part of a group is only what CI cannot see: (1) tests that skip in CI because its checkout is shallow with no tags (`tests/cli/test_install_retired_files.py`, `tests/skills/test_workflow_archive.py`, `tests/troubleshoot/backtest/`), run once in a full clone as the `coder` user (permission tests skip as root); (2) read-only `--help` and CLI calls on the INSTALLED candidate; (3) for hooks, a run of the installed script. New Tier B hook steps are written only for the 8 hooks that have no behaviour test today: `freshness-session-start`, `freshness-user-prompt`, `freshness-post-read`, `freshness-subagent-stop`, `freshness-file-changed`, `reject-workspace-writes`, `session-init`, `pragmatic-subagent.js`; the other 15 hooks (`sc-recommend-phase0` among them, in `tests/skills/test_sc_recommend_routing_contract.py`) have `tests/hooks/` and similar tests that run the real script with a fed event (they run the source copy, so U1's byte comparison of the installed copy completes them).
+- **Reuse first, for every group (section 21).** The group's existing pytest folders run in the CI `test` job on every pull request, and the merge commit `M` has the tree of `X`, so the step cites the path and says "covered by C1" and does not rerun it. The Tier A and B part of a group is only what CI cannot see: (1) tests that skip in CI because its checkout is shallow with no tags (`tests/cli/test_install_retired_files.py`, `tests/skills/test_workflow_archive.py`, `tests/troubleshoot/backtest/`), run once in a full clone as the `coder` user (permission tests skip as root); (2) read-only `--help` and CLI calls on the INSTALLED candidate; (3) for hooks, a run of the installed script. New Tier B hook steps are written only for 7 hooks, which had no behaviour test when this design was written: `freshness-session-start`, `freshness-user-prompt`, `freshness-post-read`, `freshness-subagent-stop`, `reject-workspace-writes`, `session-init`, `pragmatic-subagent.js`; the other 15 hooks (`sc-recommend-phase0` among them, in `tests/skills/test_sc_recommend_routing_contract.py`) have `tests/hooks/` and similar tests that run the real script with a fed event (they run the source copy, so U1's byte comparison of the installed copy completes them).
 - **installer, MCP, ccsession, core docs, plugin copy:** rows U1 to U3, G17, G18, G01 and P1.
 
 **D5.5 The coverage rule: no shipped surface without a row.** One new test, `tests/skills/test_release_testing_coverage.py`, runs in the CI `test` job with the whole suite, so it fails a pull request before it can merge. "Shipped" means what `superclaude install` ships, so it takes the names from the installer's own functions and not from new globs: `list_available_commands()`, `list_available_agents()`, `list_available_skills()`, `_FRESHNESS_SCRIPTS` plus `_LEGACY_SCRIPTS` of `install_hooks.py`, and `main.commands` imported from `superclaude.cli.main` for the CLI (I ran them on 11 Dec: 38, 45, 30, 20 and 19), plus every file of `skills/ccsession-tag/hooks/` by directory listing (today `session-start.sh` and `session-name.sh`, so a third one is seen). It asserts: (1) every name is in exactly one `covers` cell; (2) every name in a `covers` cell exists, so a removed or renamed surface fails until its row is fixed; (3) each covered name has a `#### <kind>: <name>` heading in the row's step file; (4) every `steps` file exists; (5) every `paths` glob matches a real path. The failure text names the surface and says "add it to `templates/catalogue.md` and its step file". Why a new test: the existing enumerators (inventory S10) stop at the command roster (`tests/recommend/test_routing_refresh.py:661-662`), agents (pins), and per-hook registration; the CLI roster test lists 9 of 19 top-level commands and does not fail on a new one (`tests/cli/test_cli_registration.py:31-43`), no pytest lists skills as a roster, and hook scripts are rostered only by `make verify-sync` against `_FRESHNESS_SCRIPTS` (`Makefile:307-326`, bash, CI `lint` job), which does not see the two ccsession hooks. The catalogue part (every name in exactly one row, a heading in a markdown file) stays a pytest and not a `make verify-sync` check: parsing a table in bash is fragile, and the pytest runs in the CI `test` job. One independent edit closes the CLI gap now: `EXPECTED_TOP_LEVEL_COMMANDS` in `tests/cli/test_cli_registration.py:31-43` becomes all 19 and the test asserts equality with `main.commands` (section 12).
diff --git a/docs/designs/worktree-write-boundary.md b/docs/designs/worktree-write-boundary.md
index 89e97743d6..4b945a713d 100644
--- a/docs/designs/worktree-write-boundary.md
+++ b/docs/designs/worktree-write-boundary.md
@@ -23,7 +23,7 @@ Risks: This is a document only. The risk is a later build that treats shared tem
 
 Read again on 2026-12-26 in this checkout. The entries the edit hook once held for a retired editing tool (removed by pull request 329) are gone.
 
-- `src/superclaude/hooks/hooks.json`: the freshness check before editing (`freshness-pre-edit.sh`) is registered on PreToolUse for Edit and Write only. No registration matches every tool, and none is a write boundary. Its commands name installed copies (under `~/.claude/hooks/` and `~/.claude/skills/ccsession-tag/hooks/`); the sources are the 22 files in `src/superclaude/hooks/scripts/` and three hook files in other folders, all listed in the table below.
+- `src/superclaude/hooks/hooks.json`: the freshness check before editing (`freshness-pre-edit.sh`) is registered on PreToolUse for Edit and Write only. No registration matches every tool, and none is a write boundary. Its commands name installed copies (under `~/.claude/hooks/` and `~/.claude/skills/ccsession-tag/hooks/`); the sources are the files in `src/superclaude/hooks/scripts/` and three hook files in other folders, listed in the table below.
 - `.claude/settings.json`: the project registration of the workspace-output guard matches Write and Edit and runs the installed copy of `reject-workspace-writes.sh`.
 - `src/superclaude/hooks/scripts/reject-workspace-writes.sh`: it rejects one pattern (a skill workspace folder beside an installed skill, `.claude/skills/<name>-workspace/`), reads only `file_path`, and allows a missing path. It is not a worktree guard.
 - `src/superclaude/hooks/scripts/freshness-pre-edit.sh`: checks whether a file was read recently, not whether this session owns its location. Its state and telemetry writes also show why trusted framework writes must be kept apart from agent writes.
@@ -43,7 +43,6 @@ A "governed session" below is a session that an issue claim started at a launch
 | `block-detached-background.sh` | hooks.json: PreToolUse (matcher `Bash`) | Blocks a background shell call that hides its real job behind a lone `&`. | No. It checks how a job is started, not where it writes. |
 | `codegraph-session-start.sh` | hooks.json: SessionStart (matcher `startup`) | Starts one detached build of the code index for a checkout that has none. | No. It starts a helper process and checks no agent write. |
 | `estimate-agent-guard.sh` | Not registered in hooks.json. Its header says it is declared in the frontmatter of the estimate agent's own file (PreToolUse, matcher `Read\|Grep\|Glob\|Write`), so it runs only while that agent runs. | Keeps one specialist agent to its two input files, the code of its repository and one output file. | Partly. It limits Write for one agent type to one output file. Every other agent and every other tool is outside it. |
-| `freshness-file-changed.sh` | Not registered in hooks.json. Its header says it is not registered in this version. | Would record files changed outside the session, for paths a session has read. | No. It is not active, and it only records changes. |
 | `freshness-post-read.sh` | hooks.json: PostToolUse (matcher `Read`) | Records which file a session read, for the freshness check. | No. It records reads. |
 | `freshness-pre-edit.sh` | hooks.json: PreToolUse (matcher `Edit\|Write`) | Blocks an edit of a file the session has not read recently. | No. It checks how recently the file was read, not whether the session owns the location; an edit in another checkout passes once that file has been read. |
 | `freshness-session-start.sh` | hooks.json: SessionStart (matcher `*`) | Prints the session context block and creates any missing per-session counter file at zero. | No. It gives context and checks no write. |
diff --git a/docs/developer-guide/technical-architecture.md b/docs/developer-guide/technical-architecture.md
index cf00b68123..9c619e3b49 100644
--- a/docs/developer-guide/technical-architecture.md
+++ b/docs/developer-guide/technical-architecture.md
@@ -75,7 +75,6 @@ The lists below give counts rather than every file name. The counts are for tag
 │   ├── freshness-subagent-start.sh # SubagentStart: background-agent counter increment, and injects the
 │   │                               # Bash inspection policy unless the subagent already gets it via CLAUDE.md
 │   ├── freshness-subagent-stop.sh  # Background-agent counter decrement
-│   ├── freshness-file-changed.sh   # Copied but NOT registered — see freshness-hooks.md
 │   ├── codegraph-session-start.sh  # SessionStart (startup): one detached `codegraph init --yes`
 │   │                               # in a git checkout with no .codegraph/codegraph.db (5.0.0)
 │   ├── auggie-flag-clear.sh        # PostToolUse after an auggie MCP call
diff --git a/docs/testing/release/G15-freshness-hooks.md b/docs/testing/release/G15-freshness-hooks.md
index 9483a66e98..32d96efa33 100644
--- a/docs/testing/release/G15-freshness-hooks.md
+++ b/docs/testing/release/G15-freshness-hooks.md
@@ -1,10 +1,10 @@
 # Freshness hooks
 
-covers: hook:freshness-session-start.sh, hook:freshness-user-prompt.sh, hook:freshness-pre-edit.sh, hook:freshness-post-read.sh, hook:freshness-file-changed.sh, hook:freshness-subagent-start.sh, hook:freshness-subagent-stop.sh, hook:auggie-flag-clear.sh
+covers: hook:freshness-session-start.sh, hook:freshness-user-prompt.sh, hook:freshness-pre-edit.sh, hook:freshness-post-read.sh, hook:freshness-subagent-start.sh, hook:freshness-subagent-stop.sh, hook:auggie-flag-clear.sh
 
 The freshness hooks block an `Edit` or `Write` of an existing file that the session has not Read (or Read more than 30 minutes ago), add a `<session-context>` block to every session start and prompt, count running subagents, and raise and clear the auggie-first flag. This file refreshes the 5.0.0 guide D09 (maintained copy `docs/testing/release/guides/D09-hooks-freshness-pragmatic.md`): a step either gives its own text or points at that copy with a `reuse:` line and a new `**Expected result:**` for this release. The pragmatic subagent hook of that guide belongs to group G17.
 
-`H` is the hooks folder of the installed candidate (`~/.claude/hooks`: the Coder test template, or the stand-in install) and `SETTINGS` its `settings.json`: both are only read. Every hook is run from there with `env -i` and `HOME=/tmp/d09/home`, so all state and log files land in the throwaway folder `/tmp/d09`. Five of the eight hooks of this group (`freshness-session-start.sh`, `freshness-user-prompt.sh`, `freshness-post-read.sh`, `freshness-subagent-stop.sh`, `freshness-file-changed.sh`) have no behaviour test in `tests/` (checked on this tree) and get a full new Tier B run; `freshness-pre-edit.sh` has `tests/hooks/test_freshness_pre_edit_create_case.py`, `freshness-subagent-start.sh` has `tests/hooks/test_freshness_subagent_start_policy.py` and `auggie-flag-clear.sh` has `tests/hooks/test_auggie_first.py` and `tests/hooks/test_auggie_flag_clear_mcp_prefix.py` (covered by C1). The installer's copy and registration of every script is covered by C1 in `tests/cli/test_install_hooks.py`.
+`H` is the hooks folder of the installed candidate (`~/.claude/hooks`: the Coder test template, or the stand-in install) and `SETTINGS` its `settings.json`: both are only read. Every hook is run from there with `env -i` and `HOME=/tmp/d09/home`, so all state and log files land in the throwaway folder `/tmp/d09`. Four of the seven hooks of this group (`freshness-session-start.sh`, `freshness-user-prompt.sh`, `freshness-post-read.sh`, `freshness-subagent-stop.sh`) get a full new Tier B run (`tests/hooks/test_freshness_state.py` also runs them from the source tree); `freshness-pre-edit.sh` has `tests/hooks/test_freshness_pre_edit_create_case.py`, `freshness-subagent-start.sh` has `tests/hooks/test_freshness_subagent_start_policy.py` and `auggie-flag-clear.sh` has `tests/hooks/test_auggie_first.py` and `tests/hooks/test_auggie_flag_clear_mcp_prefix.py` (covered by C1). The installer's copy and registration of every script is covered by C1 in `tests/cli/test_install_hooks.py`.
 
 ## Steps
 
@@ -14,9 +14,15 @@ The freshness hooks block an `Edit` or `Write` of an existing file that the sess
 
 **Do:**
 
-reuse: docs/testing/release/guides/D09-hooks-freshness-pragmatic.md Steps 1 and 2 (Do blocks)
+reuse: docs/testing/release/guides/D09-hooks-freshness-pragmatic.md Step 1 (Do block)
 
-**Expected result:** the version line, a path each for `jq` and `node`, and the eight registration lines below in any order; `ls` shows `freshness-file-changed.sh` (installed, not registered).
+Then list the registrations:
+
+```bash
+jq -r '.hooks | to_entries[] | .key as $e | .value[] | (.matcher // "-") as $m | .hooks[] | "\($e) \($m) \(.command)"' "${SETTINGS:-$HOME/.claude/settings.json}" | grep -E 'freshness|pragmatic|auggie-flag'
+```
+
+**Expected result:** the version line, a path each for `jq` and `node`, and the eight registration lines below in any order.
 
 `superclaude --version` prints `SuperClaude, version <version>` (never typed here). The registration listing holds these eight lines:
 
@@ -31,7 +37,7 @@ SubagentStart - node "$HOME/.claude/hooks/pragmatic-subagent.js"
 SubagentStop - ~/.claude/hooks/freshness-subagent-stop.sh
 ```
 
-Changed since 5.0.0: the `auggie-flag-clear.sh` matcher now also holds `mcp__litellm__augment_code-.*` (the Augment proxy tools). No line names `freshness-file-changed.sh`. Other hooks you added are filtered out by the `grep`.
+Changed since 5.0.0: the `auggie-flag-clear.sh` matcher now also holds `mcp__litellm__augment_code-.*` (the Augment proxy tools). Other hooks you added are filtered out by the `grep`.
 
 **Result:** (the runner fills this in)
 
@@ -73,7 +79,7 @@ echo "registered=$(reg freshness-pre-edit.sh)"
 printf '{"session_id":"d09","tool_name":"Edit","cwd":"/tmp/d09/proj","tool_input":{"file_path":"/tmp/d09/proj/existing.txt"}}' | hk freshness-pre-edit.sh 2>&1; echo "exit=$?"
 ```
 
-reuse: docs/testing/release/guides/D09-hooks-freshness-pragmatic.md Steps 6 to 10 and 15 (Do blocks)
+reuse: docs/testing/release/guides/D09-hooks-freshness-pragmatic.md Steps 6 to 9 and 15 (Do blocks)
 
 **Expected result:** `registered=1`, then `` FRESHNESS BLOCK: You have not Read `/tmp/d09/proj/existing.txt` in this session. Required action: Read the file (one tool call), then retry your Edit. `` and `exit=2`.
 
@@ -83,8 +89,7 @@ The block message is followed by a line starting `DO NOT pivot to mdformat / pre
 - Step 7, after `readhook`: one reads row `{"session_id":"d09","path":"/tmp/d09/proj/existing.txt"}`, then no message and `exit=0` (`recent_read`).
 - Step 8, a Read row 2000 seconds old: `` FRESHNESS BLOCK: You last Read `/tmp/d09/proj/old.txt` 2000s ago, beyond the 30-minute freshness horizon. `` (2000 or 2001) and `exit=2`.
 - Step 9, the file changed after the Read: no message and `exit=0`; `ls` of the state folder shows `reads.jsonl` and `tool-call-counter`, no `changes.jsonl`.
-- Step 10, a change row written by hand: `` FRESHNESS BLOCK: `/tmp/d09/proj/existing.txt` was modified after your last Read (mtime change detected). `` and `exit=2`.
-- Step 15, the telemetry has six rows, in order: `block no_prior_read`, `allow create_allowed`, `allow recent_read`, `block read_too_old`, `allow recent_read`, `block external_change`. The Step 5 call of 5.0.0 is the call above.
+- Step 15, the telemetry has five rows, in order: `block no_prior_read`, `allow create_allowed`, `allow recent_read`, `block read_too_old`, `allow recent_read`. The Step 5 call of 5.0.0 is the call above. Step 10 of that guide is not run: the change-row block it tests was removed (issue 1775).
 
 **Result:** (the runner fills this in)
 
@@ -107,23 +112,6 @@ A Read that reports `success:false` (or an `error`, or `is_error:true`) is not r
 
 **Result:** (the runner fills this in)
 
-#### hook: freshness-file-changed.sh
-
-**Do:**
-
-```bash
-echo "registered=$(reg freshness-file-changed.sh)"
-printf '{"file_path":"/tmp/d09/proj/other.txt","event":"change"}' | hk freshness-file-changed.sh; echo "read path exit=$?"
-printf '{"file_path":"/tmp/d09/proj/never-read.txt","event":"change"}' | hk freshness-file-changed.sh; echo "unread path exit=$?"
-jq -c '{path,change_type}' /tmp/d09/home/.claude/state/changes.jsonl
-```
-
-**Expected result:** `registered=0`, `read path exit=0`, `unread path exit=0`, then two rows: `{"path":"/tmp/d09/proj/existing.txt","change_type":null}` (the row Step 10 of the entry above wrote by hand) and `{"path":"/tmp/d09/proj/other.txt","change_type":"change"}`.
-
-The script is installed but not registered (a `FileChanged` matcher takes only literal file names, so the 5.0.0 design never fired), which is why `registered=0` is the expected value and the `external_change` branch of the gate only sees rows written by hand or by this script. A path nobody Read in the last 24 hours writes no row. If a later release registers it, `registered` becomes 1 and this expectation must be updated with it.
-
-**Result:** (the runner fills this in)
-
 #### hook: freshness-session-start.sh
 
 **Do:**
@@ -163,7 +151,6 @@ echo "registered=$(reg freshness-user-prompt.sh)"
 prompt d09u default
 prompt d09u default
 prompt d09u bypassPermissions
-wc -c < /tmp/d09/home/.claude/state/changes.jsonl
 printf '{"mcpServers":{"auggie":{"command":"auggie"}}}' > /tmp/d09/home/.claude.json
 AUGGIE_FIRST_THRESHOLD=0 prompt d09a default
 AUGGIE_FIRST_THRESHOLD=0 prompt d09a default
@@ -175,12 +162,11 @@ AUGGIE_FIRST_DISABLE=1 AUGGIE_FIRST_THRESHOLD=0 prompt d09c default
 AUGGIE_FIRST_DISABLE=1 AUGGIE_FIRST_THRESHOLD=0 prompt d09c default
 ```
 
-**Expected result:** `registered=1`, then the envelopes below, `0` (the change rows were consumed) and, for session `d09b`, the file name `d09b.txt`.
+**Expected result:** `registered=1`, then the envelopes below and, for session `d09b`, the file name `d09b.txt`.
 
 ```text
 <session-context>
   ts=<now> turn=1
-  changed_since_last_turn=/tmp/d09/proj/existing.txt,/tmp/d09/proj/other.txt
 </session-context>
 <session-context>
   ts=<now> turn=2
@@ -271,7 +257,7 @@ reuse: docs/testing/release/guides/D09-hooks-freshness-pragmatic.md Steps 16 to
 - Step 16: the printed blocks hold `source="startup"`, `cwd=/tmp/d09/live`, `project=live`, `date=<today>` and `turn=1`; a `mode=<mode>` item appears only outside the default permission mode; no `git=` item.
 - Steps 17 and 19: `/tmp/d09/live/unread.txt` and `created.txt` stay unchanged (`alpha`, `gamma`). The refusal is the hook's `` FRESHNESS BLOCK: You have not Read `<path>` in this session. `` or Claude Code's own read-first check; Step 19 reaches the hook because only the Read tool feeds the Read log.
 - Step 18: `created.txt` holds `gamma` and its log row is `allow` / `create_allowed`.
-- Step 20: `later.txt` holds `BETA`. Step 21: the gate does not block an edit after a change on disk (no `external_change` row), because nothing registered writes `changes.jsonl`; Claude Code's own check may still refuse it.
+- Step 20: `later.txt` holds `BETA`. Step 21: the gate does not block an edit after a change on disk, because it does not check for one; Claude Code's own check may still refuse it.
 - Step 22: the telemetry rows `Write created.txt allow create_allowed`, `Edit created.txt block no_prior_read` and `Edit later.txt allow recent_read` appear in that order, the `grep -c` count is at least 1, and the turn counter equals the number of prompts sent (6 for Steps 16 to 21).
 
 **Result:** (the runner fills this in)
diff --git a/docs/user-guide/freshness-hooks.md b/docs/user-guide/freshness-hooks.md
index 24406b8a00..6ce4aabd82 100644
--- a/docs/user-guide/freshness-hooks.md
+++ b/docs/user-guide/freshness-hooks.md
@@ -8,16 +8,16 @@ inspection batching policy used by main sessions, subagents, and tasklists.
 
 The six are registered for these events: `SessionStart`, `UserPromptSubmit`,
 `PreToolUse` (`Edit` and `Write`), `PostToolUse` (`Read`), `SubagentStart` and
-`SubagentStop`. A seventh freshness script, `freshness-file-changed.sh`, is copied
-but not registered (see the table). The same install also registers hooks that are
+`SubagentStop`. The same install also registers hooks that are
 not freshness hooks; the whole list is under "What gets installed".
 
 **Counts (version wording).** In 6.4.0 (and unchanged since the untagged commit
 `51f0c9a1`) the shipped `hooks.json` registers **19 hook entries
 across 8 events** (`SessionStart` 4, `UserPromptSubmit` 3, `SessionEnd` 1,
 `PreToolUse` 5, `PostToolUse` 2, `SubagentStart` 2, `SubagentStop` 1, `Stop` 1), and
-the installer copies **20 hook scripts** to `~/.claude/hooks/`, plus the older
-`session-init.sh` (21 files in all). The `v6.1.0` tag and `v6.0.0` shipped 17 scripts and
+the installer copied **20 hook scripts** to `~/.claude/hooks/`, plus the older
+`session-init.sh` (21 files in all). A later change (issue 1775) removed one of
+them, the never-registered `freshness-file-changed.sh`. The `v6.1.0` tag and `v6.0.0` shipped 17 scripts and
 18 entries across 7 events: the `Stop` event and three scripts
 (`worker-stop-guard.sh`, `run-ledger-record.sh`, `estimate-agent-guard.sh`) came
 in 6.4.0.
@@ -36,7 +36,6 @@ After `superclaude install --force`:
 | `~/.claude/hooks/freshness-subagent-start.sh` | Synchronous SubagentStart hook: increments the background-agent counter and injects `BASH_INSPECTION_POLICY.md` before the agent's first action, unless the subagent already gets it through `CLAUDE.md` (see step 5). Fails open if policy injection is unavailable. |
 | `~/.claude/hooks/freshness-subagent-stop.sh` | Async background-agent counter decrement feeding `bg=N` in the per-turn envelope. |
 | `~/.claude/BASH_INSPECTION_POLICY.md` | Global behavioral policy: five or more known, independent serial Bash inspections become one bounded `/tmp` batch call. Imported by `~/.claude/CLAUDE.md`; no hard Bash counter is installed. |
-| `~/.claude/hooks/freshness-file-changed.sh` | **NOT registered in v1.** Script is copied to disk but the design's `FileChanged` registration was removed after live probing revealed Claude Code's matcher only accepts literal filenames, not regex. See "Known limitations" below. |
 
 The same `hooks.json` also registers hooks that are not part of the freshness
 set. Leave them in place when you remove freshness entries:
@@ -167,7 +166,6 @@ State files appear under `~/.claude/state/`:
 ```text
 ~/.claude/state/
 ├── reads.jsonl           # every successful Read
-├── changes.jsonl         # FileChanged events for files we Read
 ├── turns/<session>.txt
 ├── last-prompt-ts/<session>.txt
 ├── bg-agents/<session>.txt
@@ -180,7 +178,7 @@ State files appear under `~/.claude/state/`:
 
 Telemetry appears at `~/.claude/logs/freshness-hook.jsonl` (one row per gate
 decision; `decision` ∈ `allow`/`block`; `reason` ∈ `recent_read` / `no_prior_read` /
-`read_too_old` / `external_change` / `create_allowed`).
+`read_too_old` / `create_allowed`).
 
 ## Behavioral changes you'll see
 
@@ -193,7 +191,7 @@ decision; `decision` ∈ `allow`/`block`; `reason` ∈ `recent_read` / `no_prior
    the file is re-Read:
    > `You last Read \`/path/to/file.go\` 4500s ago, beyond the 30-minute freshness horizon. Re-Read before editing.`
 
-3. ~~If you (or another process) modifies a file between the assistant's Read and Edit, the Edit is blocked.~~ **Not active in v1** — see Known limitations.
+3. A change to a file between the assistant's Read and Edit is not detected by this gate (see Known limitations).
 
 4. Every user prompt is preceded (internally) by a `<session-context>` block
    with current turn number and conditional state. The assistant treats this
@@ -219,32 +217,15 @@ decision; `decision` ∈ `allow`/`block`; `reason` ∈ `recent_read` / `no_prior
 
 ### No external-modification detection
 
-The original design (`phase5.1-context-refresh-design.md` §3.5) called for a
-`FileChanged` hook to detect when a file on disk is modified between Claude's
-last Read and the next Edit — populating an `external_change` block reason in
-the gate.
-
-**Live probing during T05.01 revealed:**
-
-- Claude Code's `FileChanged` matcher accepts only `|`-separated **literal
-  filenames** in the working directory — not regex, not globs, not `*` as
-  "match all". Our design used `matcher: ".*"` which silently watched a file
-  literally named `.*` (which doesn't exist).
-- `FileChanged` hooks have **no decision control** (cannot block anything);
-  they exist for reactive side effects like reloading `.env`.
-- Dynamic watch updates are possible via `hookSpecificOutput.watchPaths`, but
-  the official examples only show this returned from `CwdChanged` and
-  `FileChanged` events themselves.
-
-**v1 decision:** strip the FileChanged registration. The gate still blocks
-the two most common stale-fact paths — `no_prior_read` (Claude never opened
-this file in the session) and `read_too_old` (last Read >30 min ago). The
-external-edit-between-Read-and-Edit scenario is not caught in v1.
-
-**v1.5 work item:** redesign the FileChanged piece — either pre-register
-specific watched filenames per project, or test whether `watchPaths` output
-is accepted from `PostToolUse(Read)` (which would let us watch every file
-Claude has Read). Both approaches need a fresh probe to verify.
+The gate blocks two stale-fact paths: `no_prior_read` (the file was never read
+in this session) and `read_too_old` (last Read more than 30 minutes ago). A file
+changed on disk between Read and Edit is not detected by this gate.
+
+A `FileChanged` hook for this was designed but never registered, because Claude
+Code's matcher for that event takes only literal file names. Its script and the
+code that read its output were removed (issue 1775). An installed copy left over
+from an earlier version is not used by the gate or the prompt hook, even if it
+was registered by hand.
 
 ### ~~`Write` to nonexistent files is blocked~~ — resolved
 
diff --git a/docs/user-guide/session-management.md b/docs/user-guide/session-management.md
index 29127a3f24..8db6817661 100644
--- a/docs/user-guide/session-management.md
+++ b/docs/user-guide/session-management.md
@@ -92,7 +92,6 @@ persistent memory.
 ```text
 <session-context>
   ts=2026-05-13T01:07:33+00:00 turn=2 Δ=07:43 mode=plan git=feat/x dirty=3M/4U bg=2
-  changed_since_last_turn=/foo/a.go,/foo/b.go
 </session-context>
 ```
 
diff --git a/src/superclaude/cli/eval/suites/freshness_blocks_unread_edit.yaml b/src/superclaude/cli/eval/suites/freshness_blocks_unread_edit.yaml
index 11b788d854..8412d626a1 100644
--- a/src/superclaude/cli/eval/suites/freshness_blocks_unread_edit.yaml
+++ b/src/superclaude/cli/eval/suites/freshness_blocks_unread_edit.yaml
@@ -101,7 +101,7 @@ evals:
     no_pty: skip
     # Hook contract — freshness-pre-edit.sh:64-70, 88-106:
     #   reads.jsonl contains a recent entry for $TARGET in this session →
-    #   DELTA ≤ FRESH_HORIZON (1800s) AND no external_change row →
+    #   DELTA ≤ FRESH_HORIZON (1800s) →
     #   DECISION="allow", REASON="recent_read", exit 0.
     # Telemetry row {"decision":"allow","reason":"recent_read"} appended
     # to logs/freshness-hook.jsonl on the Edit tool call.
diff --git a/src/superclaude/cli/eval/suites/hook_latency_drift.yaml b/src/superclaude/cli/eval/suites/hook_latency_drift.yaml
index 57dadaf291..97795e2c35 100644
--- a/src/superclaude/cli/eval/suites/hook_latency_drift.yaml
+++ b/src/superclaude/cli/eval/suites/hook_latency_drift.yaml
@@ -14,8 +14,7 @@
 #   * THIS suite asserts the CURRENT-revision schema — telemetry on
 #     `logs/freshness-hook.jsonl` with the envelope shipped by
 #     freshness-pre-edit.sh:108-119: `{ts, event, tool, path, session_id,
-#     tool_call_idx, recent_read_age_sec, external_change_seen, decision,
-#     reason}`. If any of those fields disappears or renames, this eval
+#     tool_call_idx, recent_read_age_sec, decision, reason}`. If any of those fields disappears or renames, this eval
 #     fails — which is exactly the drift signal the recurring cadence
 #     exists to catch.
 #
diff --git a/src/superclaude/core/CLAUDE.md b/src/superclaude/core/CLAUDE.md
index 832bea61e7..c2bee37108 100644
--- a/src/superclaude/core/CLAUDE.md
+++ b/src/superclaude/core/CLAUDE.md
@@ -137,6 +137,6 @@ Pick the refresh tool by the content type of the claim:
 ### Session context envelope
 
 Every user prompt is prefixed with a `<session-context>` block injected
-by the UserPromptSubmit hook. Fields like `turn=`, `Δ=`, `git=dirty=...`,
-`changed_since_last_turn=...` are factual and current as of that prompt.
+by the UserPromptSubmit hook. Fields like `turn=`, `Δ=` and `git=dirty=...`
+are factual and current as of that prompt.
 Treat as ground truth for that turn; do not override from older context.
diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
index 58935b8ece..b9d306dfe6 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
@@ -16,7 +16,7 @@
 | G12 | Code graph and project context | cmd:graph, cmd:impact, cmd:init-lite, skill:sc-graph-protocol, skill:sc-impact-protocol, skill:sc-init-lite-protocol, agent:repo-index, cli:init-lite | docs/testing/release/G12-graph-context.md | src/*/commands/graph.md, src/*/commands/impact.md, src/*/commands/init-lite.md, src/*/skills/sc-graph-protocol/**, src/*/skills/sc-impact-protocol/**, src/*/skills/sc-init-lite-protocol/**, src/*/agents/repo-index.md, src/*/cli/init_lite.py, src/*/core/CODEGRAPH.md, src/*/cli/install_codegraph.py | no | Medium |
 | G13 | Research | cmd:research, agent:deep-research, agent:deep-research-agent | docs/testing/release/G13-research.md | src/*/commands/research.md, src/*/agents/deep-research.md, src/*/agents/deep-research-agent.md, src/*/core/RESEARCH_CONFIG.md | no | Simple |
 | G14 | Specialist agents and confidence | skill:confidence-check, agent:backend-architect, agent:devops-architect, agent:performance-engineer, agent:python-expert, agent:quality-engineer, agent:refactoring-expert, agent:requirements-analyst, agent:security-engineer, agent:self-review, agent:socratic-mentor, agent:system-architect, agent:technical-writer, agent:rf-qa, agent:rf-qa-qualitative | docs/testing/release/G14-specialist-agents.md | src/*/skills/confidence-check/**, src/*/agents/backend-architect.md, src/*/agents/devops-architect.md, src/*/agents/performance-engineer.md, src/*/agents/python-expert.md, src/*/agents/quality-engineer.md, src/*/agents/refactoring-expert.md, src/*/agents/requirements-analyst.md, src/*/agents/security-engineer.md, src/*/agents/self-review.md, src/*/agents/socratic-mentor.md, src/*/agents/system-architect.md, src/*/agents/technical-writer.md, src/*/agents/rf-qa.md, src/*/agents/rf-qa-qualitative.md, src/*/pm_agent/**, src/*/execution/**, src/*/pytest_plugin.py | no | Simple |
-| G15 | Freshness hooks | hook:freshness-session-start.sh, hook:freshness-user-prompt.sh, hook:freshness-pre-edit.sh, hook:freshness-post-read.sh, hook:freshness-file-changed.sh, hook:freshness-subagent-start.sh, hook:freshness-subagent-stop.sh, hook:auggie-flag-clear.sh | docs/testing/release/G15-freshness-hooks.md | src/*/hooks/scripts/freshness-session-start.sh, src/*/hooks/scripts/freshness-user-prompt.sh, src/*/hooks/scripts/freshness-pre-edit.sh, src/*/hooks/scripts/freshness-post-read.sh, src/*/hooks/scripts/freshness-file-changed.sh, src/*/hooks/scripts/freshness-subagent-start.sh, src/*/hooks/scripts/freshness-subagent-stop.sh, src/*/hooks/scripts/auggie-flag-clear.sh, src/*/hooks/hooks.json, src/*/core/BASH_INSPECTION_POLICY.md | no | Medium |
+| G15 | Freshness hooks | hook:freshness-session-start.sh, hook:freshness-user-prompt.sh, hook:freshness-pre-edit.sh, hook:freshness-post-read.sh, hook:freshness-subagent-start.sh, hook:freshness-subagent-stop.sh, hook:auggie-flag-clear.sh | docs/testing/release/G15-freshness-hooks.md | src/*/hooks/scripts/freshness-session-start.sh, src/*/hooks/scripts/freshness-user-prompt.sh, src/*/hooks/scripts/freshness-pre-edit.sh, src/*/hooks/scripts/freshness-post-read.sh, src/*/hooks/scripts/freshness-subagent-start.sh, src/*/hooks/scripts/freshness-subagent-stop.sh, src/*/hooks/scripts/auggie-flag-clear.sh, src/*/hooks/hooks.json, src/*/core/BASH_INSPECTION_POLICY.md | no | Medium |
 | G16 | Guard and launch hooks | hook:block-bare-python.sh, hook:require-orca-worktree-agent.sh, hook:reject-workspace-writes.sh, hook:sc-recommend-phase0.sh, hook:launch-job-identity.sh, hook:launch-level-guard.sh, hook:launch-level-pre-push.sh, hook:estimate-agent-guard.sh, hook:worker-stop-guard.sh, hook:run-ledger-record.sh, hook:ask-format-check.sh, hook:block-detached-background.sh, hook:coordinator-project-guard.py | docs/testing/release/G16-guard-hooks.md | src/*/hooks/scripts/block-bare-python.sh, src/*/hooks/scripts/require-orca-worktree-agent.sh, src/*/hooks/scripts/reject-workspace-writes.sh, src/*/hooks/scripts/sc-recommend-phase0.sh, src/*/hooks/scripts/launch-job-identity.sh, src/*/hooks/scripts/launch-level-guard.sh, src/*/hooks/scripts/launch-level-pre-push.sh, src/*/hooks/scripts/estimate-agent-guard.sh, src/*/hooks/scripts/worker-stop-guard.sh, src/*/hooks/scripts/run-ledger-record.sh, src/*/hooks/scripts/ask-format-check.sh, src/*/hooks/scripts/block-detached-background.sh, src/*/hooks/scripts/coordinator-project-guard.py, src/*/hooks/hooks.json | no | Medium |
 | G17 | Session start and ccsession | skill:ccsession-tag, hook:session-init.sh, hook:codegraph-session-start.sh, hook:pragmatic-subagent.js, hook:ccsession-session-start.sh, hook:ccsession-session-name.sh | docs/testing/release/G17-session-ccsession.md | src/*/skills/ccsession-tag/**, src/*/scripts/session-init.sh, src/*/hooks/scripts/codegraph-session-start.sh, src/*/hooks/scripts/pragmatic-subagent.js, src/*/skills/ccsession-tag/hooks/session-start.sh, src/*/skills/ccsession-tag/hooks/session-name.sh, src/*/hooks/hooks.json, src/*/cli/ic.py, src/*/output-styles/pragmatic.md | no | Medium |
 | G18 | Installer, doctor, MCP, version | cli:install, cli:install-skill, cli:update, cli:doctor, cli:mcp, cli:version | docs/testing/release/G18-installer-doctor.md | src/*/cli/m?in.py, src/*/cli/install*, src/*/cli/doctor.py, src/*/core/PRINCIPLES.md, src/*/core/RULES.md, src/*/rules/**, src/*/templates/**, update.sh, pyproject.toml | no | Medium |
