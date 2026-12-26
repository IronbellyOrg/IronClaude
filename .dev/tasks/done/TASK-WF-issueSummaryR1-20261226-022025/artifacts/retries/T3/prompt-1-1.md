bfb3a6ccbd44241492438aae7ce5ba2008de4658
Review one task for spec compliance.

Task brief: 
## Task 3: Add the proposed allowlist of folders outside the checkout to docs/designs/worktree-write-boundary.md

Depends on: Task 2

Edit `docs/designs/worktree-write-boundary.md`. Add a second-level section `## Proposed allowlist of folders outside the checkout` after "Component Architecture" and before "Directory / File Structure". Open it with two sentences: the owner asked for it on issue 322 on 2026-11-06 with the words "Whitelist required for some dirs (like /tmp)", and every row is a proposal that a person accepts, changes or rejects.

The section holds one table with the columns Folder, Kind, Who may write, Proposed answer, Reason, Evidence. It uses three kinds and says so in a short list above the table: kind A, per-session temporary and cache folders (agent-writable); kind B, framework state (written only by the trusted framework's own hooks and services through fixed-purpose code, never by agent-chosen paths); kind C, everything else (denied). One row may instead carry the kind "open" (see the memory folder row). The Evidence cell names the file and line that shows the write, or says in words that no file of this repository shows it.

Rows to include, each checked against the files named:

- The shared system temporary folder `/tmp` as a whole: kind C, with the reason that it is shared between sessions and users of the host (component 4 of the design already says not to reuse a shared writable `/tmp`).
- A private per-session folder under the system temporary folder (created for the session, for example with `mktemp -d`, and removed at its end): kind A. Evidence: a proposal, not an existing folder.
- A private per-session cache folder for package and build tools, with shared caches readable but not writable: kind A. Evidence: a proposal, from component 4 of the design.
- Temporary checkouts that tools and tests create and remove themselves (the exception list in `CLAUDE.md` lines 152 to 153): kind A when they sit inside the session's private temporary folder, otherwise kind C.
- `$HOME/.claude/state` including `worker-stop`, `ask-check` and `launch-level` under it (written by the freshness scripts, `auggie-flag-clear.sh`, `worker-stop-guard.sh`, `ask-format-check.sh`, `launch-job-identity.sh` and, at its lines 23 and 486, `launch-level-guard.sh`): kind B. Evidence: lines of the path search below.
- `$HOME/.claude/logs` (written by `freshness-pre-edit.sh`, `freshness-session-start.sh`, `freshness-user-prompt.sh` and `auggie-flag-clear.sh`): kind B. Evidence: lines of the path search below.
- `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude` (written by `codegraph-session-start.sh` and `run-ledger-record.sh`): kind B. Evidence: lines of the path search below.
- The temporary file `freshness-pre-edit.sh` creates with `mktemp` (line 47, fallback name under `/tmp`): kind B, with the note that a build would move it into framework state or a session folder. Evidence: that script line.
- The environment file the client names in `CLAUDE_ENV_FILE`, to which `session-start.sh` appends the session id (line 35 of `src/superclaude/skills/ccsession-tag/hooks/session-start.sh`): kind B. Evidence: that script line.
- Any destination outside the checkout that `session-init.sh` or `session-name.sh` writes itself, or that the helper program `src/superclaude/skills/ccsession-tag/ccsession` writes when the hooks call it: read it and trace the calls `--sync-name`, `--orca-tab-session` and `--orca-tab-clear` from `session-name.sh` (which `session-start.sh` also runs). One row each, kind B, with the script or helper line as evidence. They include at least the repository's session name list (`$HOME/.claude/projects/<key>/topics`, helper line 582; its own row, apart from the client's session records, because the helper builds its own `<key>`), the tab-title cache (`${XDG_CACHE_HOME:-$HOME/.cache}/ccsession/orca-titles`, line 744) and the tab state (`${XDG_STATE_HOME:-$HOME/.local/state}/ccsession/orca-tabs`, line 784).
- Session records under `$HOME/.claude/projects/<key>/` written by the client program itself: kind B as a proposal. Evidence: no file of this repository writes them; the row says this is the client's own behaviour, not verified in this refresh, and that a build must confirm it.
- The memory folder `$HOME/.claude/projects/<key>/memory`: its own row with the kind "open". Agents write it with the Write tool today and `freshness-session-start.sh` reads it (lines 71 to 73), so it is agent-written state outside the checkout; the closing questions decide whether it stays agent-writable or moves behind a framework service. Evidence: those script lines (they show the read, not the write).
- The installed framework under `$HOME/.claude/` (hooks, skills, agents, commands, settings): kind C, because it is live enforcement and instruction code.
- The Git common directory shared by linked worktrees, and every other checkout or worktree: kind C (component 5 of the design covers the narrow Git exception).
- The rest of the home folder and every other path: kind C.

Add one sentence under the table: `<checkout>/.codegraph/` is inside the checkout, so it needs no entry. Add one sentence that the list comes from reading the hook files on 2026-12-26 and that a build must repeat the inventory, because tools outside this repository may write elsewhere.

In component 4 of the design, where the text says not to reuse a shared writable `/tmp`, add a pointer to the new section.

Acceptance criteria:
- The section `## Proposed allowlist of folders outside the checkout` exists, and every table row has a folder, a kind (A, B, C or, for the memory folder only, open), a non-empty reason and a non-empty Evidence cell.
- The table has a row for `/tmp` as a whole and a separate row for a private per-session temporary folder, with different kinds. It also has every other row listed above, including the private cache folder, the temporary checkouts, the installed framework under `$HOME/.claude/`, the Git common directory with other checkouts and worktrees, and the rest of the home folder and every other path.
- The output of `grep -rn 'claude/state\|claude/logs\|XDG_STATE_HOME' src/superclaude/hooks/scripts/` is saved in `./artifacts/t3-state-paths.log` and holds lines for the three rows that cite it: `$HOME/.claude/state`, `$HOME/.claude/logs` and the `XDG_STATE_HOME` folder. No other row is checked against this output.
- `./artifacts/t3-other-evidence.log` holds the matching line (file, line number, text) for the `mktemp` row, the `CLAUDE_ENV_FILE` row and the memory folder row, and each Evidence cell that names a script line agrees with it.
- Every destination found by tracing the helper calls has a row whose Evidence cell cites the helper's line, including lines 582, 744 and 784, and `./artifacts/t3-other-evidence.log` also holds those lines.
- The row for the client's session records says that no file of this repository shows the write, and the memory folder has its own row marked open.
- The section says in words that the list is a proposal for a person and that nothing in it is approved.
- Every name ending in `.sh` or `.js` in the file is still the file name of a known hook file (Constraints), and `grep -ci serena docs/designs/worktree-write-boundary.md` still prints 0.
- `git status --short` shows no changed or new path outside `docs/designs/worktree-write-boundary.md`, `docs/memory/` and `.dev/`.

Global constraints: 
## Constraints

- Document only. The single delivery file is `docs/designs/worktree-write-boundary.md`. No file under `src/`, `tests/`, `.claude/`, `plugins/` or any settings file is changed, and no hook, installer, sandbox, Git broker or enforcement change is made.
- No implementation plan for the boundary is written. The design's "Suggested Phases" section stays a description of delivery slices and is labelled as not approved.
- The starting text is the `body` field of `.dev/issues/322/issue.json` (the design text of 2026-10-28 from issue 322). The issue itself is not edited and nothing is posted on GitHub.
- The word "Serena" appears nowhere in the delivery file, in any letter case. Where the history must be told, write "a retired editing tool (removed by pull request 329)".
- Hook names. A "known hook file" is one of the 22 files in `src/superclaude/hooks/scripts/` or one of the three hook files that `src/superclaude/hooks/hooks.json` registers from other folders: `src/superclaude/scripts/session-init.sh`, `src/superclaude/skills/ccsession-tag/hooks/session-start.sh` and `src/superclaude/skills/ccsession-tag/hooks/session-name.sh`. The delivery file uses a name ending in `.sh` or `.js` only when it is the file name of a known hook file.
- File names the design proposes for a future build stay only inside the section "Directory / File Structure", under its sentence that they are proposed additions and not files created by this request.
- The folder list, the recommendation on what to build first and the closing questions are proposals for a person. The document decides nothing for the owner and claims no approval; the source supplies no owner approval of a build.
- The document never says the boundary is built, tested or enforced. No containment test is run by any task, and the platform documentation links of 2026-10-28 are not checked again; the document says both.
- No task runs `tests/cli/test_verify_sync_hooks.py` while gathering evidence, because that test changes real files.
- Evidence about hooks comes from reading the files in this checkout, not from the issue text or from an earlier summary. Evidence may be gathered with the file reading and file search tools as well as with shell commands; a log under `./artifacts/` then holds the file, line number and matching text.
- Check output is saved under `./artifacts/` of this package.

Start sha: bfb3a6ccbd44241492438aae7ce5ba2008de4658
Diff against the start snapshot: 
diff --git a/docs/designs/worktree-write-boundary.md b/docs/designs/worktree-write-boundary.md
index 527c00b14..da1dd7253 100644
--- a/docs/designs/worktree-write-boundary.md
+++ b/docs/designs/worktree-write-boundary.md
@@ -180,7 +180,7 @@ The mandatory strong-mode architecture has two permission layers:
 
 Built-in file adapters must deny framework-only destinations even though the trusted parent can write them. Trusted framework writes occur through fixed-purpose interfaces that do not accept agent-selected destinations or executable payloads. Hooks and helper programs with service authority must be immutable and vetted; arbitrary repository-defined hooks cannot be put in that trusted class.
 
-If the deployed Claude Code/tool integration cannot establish the inner separation for an execution tool, block that tool. A single container shared by the CLI and its same-identity shell children is not proof of service-only access. Do not reuse a shared writable `/tmp`, shared home, package cache or host Git metadata as a broad exception. Seed read-only cache data or use private agent caches. Existing hard-link aliases must be separated or rejected at provisioning; mount pathname restrictions alone do not establish exclusive ownership of an inode.
+If the deployed Claude Code/tool integration cannot establish the inner separation for an execution tool, block that tool. A single container shared by the CLI and its same-identity shell children is not proof of service-only access. Do not reuse a shared writable `/tmp`, shared home, package cache or host Git metadata as a broad exception. The section "Proposed allowlist of folders outside the checkout" below lists, folder by folder, what is proposed instead. Seed read-only cache data or use private agent caches. Existing hard-link aliases must be separated or rejected at provisioning; mount pathname restrictions alone do not establish exclusive ownership of an inode.
 
 The built-in shell sandbox is useful defense in depth but is NOT sufficient: official docs say file tools, MCP servers and hooks run outside it; it can grant additional directories and shared Git metadata. If used, require it available, prohibit unsandboxed fallback and excluded-command escapes, and verify the effective merged configuration. Do not silently turn off enforcement to make a build run.
 
@@ -199,6 +199,40 @@ Linked Git worktrees share objects, refs, configuration and administrative data.
 - Trusted framework hooks may write only their declared state/log destinations with session isolation. They must not interpret repository content as shell commands or accept arbitrary output paths. Native transcript/runtime writes use service-only destinations protected from agent executors by the inner boundary, not merely a separate mount shared with those executors. A telemetry service may accept a fixed record schema but not arbitrary file writes, code or destination paths.
 - Existing unsafe hook/MCP/config behavior blocks strong-mode readiness. Test and enumerate which components need controlled service writes before enabling, rather than assuming the outer wrapper makes trusted hooks harmless.
 
+## Proposed allowlist of folders outside the checkout
+
+The owner asked for this list on issue 322 on 2026-11-06 with the words "Whitelist required for some dirs (like /tmp)". Every row below is a proposal that a person accepts, changes or rejects; nothing in this list is approved.
+
+The list uses three kinds:
+
+- Kind A: per-session temporary and cache folders. The agent and the processes it starts may write here.
+- Kind B: framework state. Only the trusted framework's own hooks and services write here, through fixed-purpose code, never to a path the agent chooses.
+- Kind C: everything else. Writes from the session are denied.
+
+One row carries the kind "open" instead: the memory folder, which a closing question decides.
+
+| Folder | Kind | Who may write | Proposed answer | Reason | Evidence |
+|---|---|---|---|---|---|
+| The shared system temporary folder `/tmp` as a whole | C | Nobody from the session | Deny | It is shared between the sessions and users of the host, so a write there can reach another session's files. Component 4 already says not to reuse a shared writable `/tmp`. | Component 4 of this design. The one hook that uses it today has its own row below. |
+| A private temporary folder per session, under the system temporary folder (created for the session, for example with `mktemp -d`, and removed at its end) | A | The agent and the processes it starts | Allow | Builds, tests and tools need scratch space, and a folder no other session shares cannot carry a write to another session. | A proposal, not an existing folder: no file of this repository creates one today. |
+| A private cache folder per session for package and build tools, with shared caches readable but not writable | A | The agent and the processes it starts | Allow | Package and build tools write caches; component 4 says to seed read-only cache data or use private agent caches. | A proposal, from component 4 of this design: no file of this repository creates one today. |
+| Temporary checkouts that tools and tests create and remove themselves | A when they sit inside the session's private temporary folder, otherwise C | The tool or test that created it, inside the private temporary folder only | Allow inside the private temporary folder, deny elsewhere | These checkouts are a listed exception to the Orca worktree rule and are short-lived, but outside the private folder they are another checkout like any other. | `CLAUDE.md` lines 152 to 153 list the exception. |
+| `$HOME/.claude/state`, including `worker-stop`, `ask-check` and `launch-level` under it | B | Framework hooks only | Allow for the framework, deny for the agent | Counters, read records, logs of checks and the launch-level records are the framework's own bookkeeping; an agent that could write them could switch its own limits off. | The path search saved for this refresh: `freshness-pre-edit.sh` line 8 and the other freshness scripts, `auggie-flag-clear.sh` line 10, `worker-stop-guard.sh` line 49, `ask-format-check.sh` line 47, `launch-job-identity.sh` line 21. `launch-level-guard.sh` builds the same path from parts, so the search cannot list it: its line 23 builds the path and its line 486 creates the sessions folder under it. |
+| `$HOME/.claude/logs` | B | Framework hooks only | Allow for the framework, deny for the agent | Hook telemetry; the agent has no reason to write it. | The path search saved for this refresh: `freshness-pre-edit.sh` line 9, `freshness-user-prompt.sh` line 9 and `auggie-flag-clear.sh` line 11 (they append to files there), and `freshness-session-start.sh` line 9 (it creates the folder). |
+| `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude` | B | Framework hooks only | Allow for the framework, deny for the agent | Logs of two hooks that run outside the agent's control. | The path search saved for this refresh: `codegraph-session-start.sh` line 27 and `run-ledger-record.sh` line 60. |
+| The temporary file that `freshness-pre-edit.sh` creates with `mktemp` (fallback name under `/tmp`) | B | That hook only | Allow for the framework as it is; a build would move it into framework state or a session folder | It is a short-lived counter file of a framework hook, today in the shared temporary folder. | `freshness-pre-edit.sh` line 47. |
+| The environment file the client names in `CLAUDE_ENV_FILE` | B | The session-start hook only | Allow for the framework, deny for the agent | The hook appends the session id there so later commands can read it; the agent has no reason to write it. | Line 35 of `src/superclaude/skills/ccsession-tag/hooks/session-start.sh`. |
+| The repository's session name list, `$HOME/.claude/projects/<key>/topics` (the helper program builds its own `<key>`, so this row is apart from the client's session records) | B | The helper program `src/superclaude/skills/ccsession-tag/ccsession`, when `session-name.sh` calls it with `--sync-name` | Allow for the framework, deny for the agent | It maps session names to session ids; a wrong entry would resume the wrong conversation. | Helper line 582 builds the folder path and line 583 creates it; `session-name.sh` line 229 makes the call. |
+| The tab-title cache, `${XDG_CACHE_HOME:-$HOME/.cache}/ccsession/orca-titles` | B | The same helper program, on `--sync-name` (it writes the title) and `--orca-tab-clear` (it removes it) | Allow for the framework, deny for the agent | It only remembers which tab title the helper set. | Helper line 744 builds the path; lines 755 to 756 write the file. `session-name.sh` lines 229 and 240 make the calls. |
+| The tab state, `${XDG_STATE_HOME:-$HOME/.local/state}/ccsession/orca-tabs` | B | The same helper program, on `--orca-tab-session` | Allow for the framework, deny for the agent | It records which session each terminal tab runs, so a tab can reopen its session. | Helper line 784 builds the path; lines 843 to 848 create the folder and write the file. `session-name.sh` line 235 makes the call. |
+| Session records under `$HOME/.claude/projects/<key>/`, written by the client program itself | B | The client program only | Allow for the client, deny for the agent, as a proposal | Transcripts belong to the trusted framework side; the design's trust assumptions already say so. | No file of this repository shows the write. This is the client's own behaviour, not verified in this refresh; a build must confirm it. |
+| The memory folder, `$HOME/.claude/projects/<key>/memory` | open | Today: agents, with the Write tool | Left to the closing question on the memory folder | It is agent-written state outside the checkout. Keeping it agent-writable keeps an exception in the boundary; moving it behind a framework service changes how agents save memories. | `freshness-session-start.sh` lines 71 to 73 (they show the hook reading the folder, not the agent's write). |
+| The installed framework under `$HOME/.claude/` (hooks, skills, agents, commands, settings), apart from the state, log and project folders in the rows above | C | Nobody from the session | Deny | It is the live enforcement and instruction code; a session that can change it can remove its own guard. | `src/superclaude/hooks/hooks.json` line 8 and its other command entries name the installed copies there. |
+| The Git common directory shared by linked worktrees, and every other checkout or worktree | C | Nobody from the session (component 5 covers the narrow Git exception) | Deny | A write there changes another checkout, or installs code that runs later in one. | No single line: component 5 of this design and the worktree rules in `CLAUDE.md`. |
+| The rest of the home folder and every other path | C | Nobody from the session | Deny | Default deny: a path that no row above names has no stated need. | No file read for this refresh shows a hook of this repository that needs such a path. |
+
+`session-init.sh` and `session-name.sh` write no file outside the checkout themselves; `session-name.sh` writes only through the helper program, in the three rows above. `<checkout>/.codegraph/` is inside the checkout, so it needs no entry. The list comes from reading the hook files on 2026-12-26; a build must repeat the inventory, because tools outside this repository may write elsewhere.
+
 ## Directory / File Structure
 
 Proposed additions and integration points, not files created by this request:

New untracked file .dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-022025/artifacts/t3-state-paths.log (full contents):
src/superclaude/hooks/scripts/freshness-session-start.sh:8:STATE_DIR="$HOME/.claude/state"
src/superclaude/hooks/scripts/freshness-session-start.sh:9:LOG_DIR="$HOME/.claude/logs"
src/superclaude/hooks/scripts/freshness-user-prompt.sh:8:STATE_DIR="$HOME/.claude/state"
src/superclaude/hooks/scripts/freshness-user-prompt.sh:9:LOG_DIR="$HOME/.claude/logs"
src/superclaude/hooks/scripts/launch-job-identity.sh:21:    if [[ -z ${HOME:-} || ! -e "$HOME/.claude/state/launch-level" && ! -L "$HOME/.claude/state/launch-level" ]]; then
src/superclaude/hooks/scripts/freshness-subagent-stop.sh:6:STATE_DIR="$HOME/.claude/state"
src/superclaude/hooks/scripts/codegraph-session-start.sh:27:log="${XDG_STATE_HOME:-$HOME/.local/state}/superclaude/codegraph-init.log"
src/superclaude/hooks/scripts/freshness-file-changed.sh:23:STATE_DIR="$HOME/.claude/state"
src/superclaude/hooks/scripts/freshness-pre-edit.sh:8:STATE_DIR="$HOME/.claude/state"
src/superclaude/hooks/scripts/freshness-pre-edit.sh:9:LOG_DIR="$HOME/.claude/logs"
src/superclaude/hooks/scripts/freshness-post-read.sh:7:STATE_DIR="$HOME/.claude/state"
src/superclaude/hooks/scripts/auggie-flag-clear.sh:10:STATE_DIR="$HOME/.claude/state"
src/superclaude/hooks/scripts/auggie-flag-clear.sh:11:LOG_DIR="$HOME/.claude/logs"
src/superclaude/hooks/scripts/run-ledger-record.sh:16:# ${XDG_STATE_HOME:-$HOME/.local/state}/superclaude/run-ledger-hook.log; the next
src/superclaude/hooks/scripts/run-ledger-record.sh:60:  local dir="${XDG_STATE_HOME:-$HOME/.local/state}/superclaude"
src/superclaude/hooks/scripts/worker-stop-guard.sh:49:WSG_STATE_DIR="$HOME/.claude/state/worker-stop"
src/superclaude/hooks/scripts/ask-format-check.sh:14:# Log: ~/.claude/state/ask-check/log.jsonl, one JSON line per checked ask: ts, event, session_id,
src/superclaude/hooks/scripts/ask-format-check.sh:47:ASK_STATE_DIR="$HOME/.claude/state/ask-check"
src/superclaude/hooks/scripts/freshness-subagent-start.sh:8:STATE_DIR="$HOME/.claude/state"
src/superclaude/hooks/scripts/launch-level-pre-push.sh:136:    file=$L2_HOME/.claude/state/launch-level/sessions/$L2_SID

New untracked file .dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-022025/artifacts/t3-other-evidence.log (full contents):
# Task 3: evidence for the rows that cite a script or helper line (file:line:text).
# Collected on 2026-12-26 with the Grep and Read tools (a shell command naming these paths is refused by the session guard), copied word for word.

## the mktemp row
src/superclaude/hooks/scripts/freshness-pre-edit.sh:47:TCC_TMP=$(mktemp 2>/dev/null || echo "/tmp/tcc-$$-$RANDOM.txt")

## the CLAUDE_ENV_FILE row
src/superclaude/skills/ccsession-tag/hooks/session-start.sh:32:if [ -n "$CLAUDE_ENV_FILE" ]; then
src/superclaude/skills/ccsession-tag/hooks/session-start.sh:35:  printf "export CLAUDE_SESSION_ID='%s'\n" "${SESSION_ID//$_apos/$_quoted_apos}" >> "$CLAUDE_ENV_FILE" 2>/dev/null || true

## the memory folder row (the hook reads the folder)
src/superclaude/hooks/scripts/freshness-session-start.sh:71:# Memory index: first line of each ~/.claude/projects/<key>/memory/[a-z]*.md (max 8, trim 80)
src/superclaude/hooks/scripts/freshness-session-start.sh:72:MEMORY_KEY=$(printf '%s' "$CWD" | sed 's|/|-|g' 2>/dev/null || true)
src/superclaude/hooks/scripts/freshness-session-start.sh:73:MEMORY_DIR="$HOME/.claude/projects/${MEMORY_KEY}/memory"

## the helper calls made by session-name.sh
src/superclaude/skills/ccsession-tag/hooks/session-name.sh:229:      "$_ccs" --sync-name "$SESSION_ID" "$NAME" $_check ${_opts[@]+"${_opts[@]}"}) \
src/superclaude/skills/ccsession-tag/hooks/session-name.sh:235:      "$_ccs" --orca-tab-session "$SESSION_ID") >/dev/null 2>&1 || true
src/superclaude/skills/ccsession-tag/hooks/session-name.sh:240:    "$_ccs" --orca-tab-clear >/dev/null 2>&1 || true

## the helper destinations (one row each)
src/superclaude/skills/ccsession-tag/ccsession:582:  dir="$PROJECTS_DIR/${CCSESSION_NAME_KEY:-$(name_key)}/topics"
src/superclaude/skills/ccsession-tag/ccsession:583:  mkdir -p "$dir" || return 1
src/superclaude/skills/ccsession-tag/ccsession:744:  printf '%s' "${XDG_CACHE_HOME:-$HOME/.cache}/ccsession/orca-titles/$ORCA_TERMINAL_HANDLE"
src/superclaude/skills/ccsession-tag/ccsession:755:  mkdir -p "$(dirname "$mark")" 2>/dev/null &&
src/superclaude/skills/ccsession-tag/ccsession:756:    printf '%s\n' "$title" > "$mark" 2>/dev/null || true
src/superclaude/skills/ccsession-tag/ccsession:768:  rm -f "$mark"
src/superclaude/skills/ccsession-tag/ccsession:784:ORCA_TABS_DIR="${XDG_STATE_HOME:-$HOME/.local/state}/ccsession/orca-tabs"
src/superclaude/skills/ccsession-tag/ccsession:843:  mkdir -p "$ORCA_TABS_DIR" || return 1
src/superclaude/skills/ccsession-tag/ccsession:847:  f=$(mktemp "$ORCA_TABS_DIR/.ccsession-tab.XXXXXX") &&
src/superclaude/skills/ccsession-tag/ccsession:848:    printf '%s\n' "$want" > "$f" && mv -f "$f" "$file" || { rm -f "$f"; status=1; }

## the state folder row: the script that builds the path from parts
src/superclaude/hooks/scripts/launch-level-guard.sh:20:LL_S1=.claude
src/superclaude/hooks/scripts/launch-level-guard.sh:21:LL_S2=state
src/superclaude/hooks/scripts/launch-level-guard.sh:22:LL_S3=launch-level
src/superclaude/hooks/scripts/launch-level-guard.sh:23:LL_STORE="${HOME:-}/$LL_S1/$LL_S2/$LL_S3"
src/superclaude/hooks/scripts/launch-level-guard.sh:486:    mkdir -p -- "$LL_SESS" 2>/dev/null

## the temporary checkouts row
CLAUDE.md:152:- **Exception — internal temporary checkouts:** a CLI, script or test that creates and removes its own checkout keeps using `git worktree add` directly and must work without Orca. (line continues with the four cases)
CLAUDE.md:153:- Only in a person's own session, /sc:release-pipeline may use Git directly to create its temporary prep checkout in the system temporary directory (line continues)

## checks on the design file after the Task 3 edit
names ending in .sh or .js in docs/designs/worktree-write-boundary.md: 25, all known hook files, each source path exists (names-that-are-not-known-hook-files=0)
grep -ci serena docs/designs/worktree-write-boundary.md -> 0
git status --short -> only .dev/ paths, docs/designs/worktree-write-boundary.md and docs/memory/reflect/deviation-patterns-issue-322.md

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
