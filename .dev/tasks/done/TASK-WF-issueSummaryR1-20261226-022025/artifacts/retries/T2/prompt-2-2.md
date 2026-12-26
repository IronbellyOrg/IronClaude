1b76e56ff9ec5c63d6e7dde71f152de2cf17479a
Review one task for spec compliance.

Task brief: 
## Task 2: Rewrite the repository evidence, the hook-by-hook assessment and the Orca worktree alignment in docs/designs/worktree-write-boundary.md

Depends on: Task 1

Edit `docs/designs/worktree-write-boundary.md`. Read each file named below in this checkout before writing about it.

Replace the content of "Repository evidence inspected" with a refreshed list, dated 2026-12-26, that covers:

- `src/superclaude/hooks/hooks.json`: the freshness check before editing is registered for Edit and Write only; no registration matches every tool and none is a write boundary. Its commands name installed copies (under `~/.claude/hooks/` and `~/.claude/skills/ccsession-tag/hooks/`); the sources are the known hook files of the Constraints.
- `.claude/settings.json`: the project registration of the workspace-output guard matches Write and Edit and runs the installed copy of `reject-workspace-writes.sh`.
- `src/superclaude/hooks/scripts/reject-workspace-writes.sh`: it rejects one pattern (a skill workspace folder beside an installed skill), reads only `file_path` and allows a missing path.
- `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py` and `tests/cli/test_verify_sync_hooks.py`: named as references for a future build, not work of this document; none of them is run or changed.
- Where this file lives: `docs/designs/`, by the coordinator's decision for issue 322 (replaces the old bullet about `.dev/research/`).
- Negative evidence: no general boundary was found by reading the registrations and searching the hook files; this is a bounded search, not proof about every installed tool. The statement "no hook limits writes" is qualified with the three hooks that do limit some writes: `estimate-agent-guard.sh` (one specialist agent's Write calls, one output file), `reject-workspace-writes.sh` (one misplaced-folder pattern) and `launch-level-guard.sh` (governed sessions only, selected control paths only).

Add a subsection `### Hooks that exist today and why each is or is not part of a write boundary` with one table of 25 rows: one row for each of the 22 files in `src/superclaude/hooks/scripts/` (`ask-format-check.sh`, `auggie-flag-clear.sh`, `block-bare-python.sh`, `block-detached-background.sh`, `codegraph-session-start.sh`, `estimate-agent-guard.sh`, `freshness-file-changed.sh`, `freshness-post-read.sh`, `freshness-pre-edit.sh`, `freshness-session-start.sh`, `freshness-subagent-start.sh`, `freshness-subagent-stop.sh`, `freshness-user-prompt.sh`, `launch-job-identity.sh`, `launch-level-guard.sh`, `launch-level-pre-push.sh`, `pragmatic-subagent.js`, `reject-workspace-writes.sh`, `require-orca-worktree-agent.sh`, `run-ledger-record.sh`, `sc-recommend-phase0.sh`, `worker-stop-guard.sh`) and one row for each of the three hook files registered from other folders (`session-init.sh`, `session-start.sh`, `session-name.sh`; the row gives the source path from the Constraints so the short name is not mistaken for `freshness-session-start.sh` or `codegraph-session-start.sh`).

Columns: hook file; where it is registered (every event and matcher that names it in `src/superclaude/hooks/hooks.json`, or the other place its own header names, or "not registered in hooks.json"); what it does in one sentence; "Part of a write boundary?" (no, or partly) with the reason. Reasons that must be right:

- `launch-level-guard.sh`: partly. Read its branch for the Edit, Write and NotebookEdit tools and its protected-path match (around lines 880 to 935) and say what they do: for sessions started at a launch level it reads the target path of those three tools and refuses selected control paths. Say its limits as the script shows them: governed sessions only, a fixed list of control paths, not a rule that keeps writes inside the session's checkout. The row must not say that this hook ignores write destinations.
- `estimate-agent-guard.sh`: partly (one agent type, one output file).
- `reject-workspace-writes.sh`: partly (one misplaced-folder pattern).
- `launch-level-pre-push.sh`, `require-orca-worktree-agent.sh`, `worker-stop-guard.sh`: no, each with what it checks instead (pushes of governed jobs; agent presence in worktree-create commands; stopping of workers).
- `session-init.sh`, `session-start.sh`, `session-name.sh`: no, each with what the file does as read today, including anything it writes outside the checkout (for `session-name.sh` and `session-start.sh` also what the helper program `src/superclaude/skills/ccsession-tag/ccsession` writes when they call it).

Update the rest of the design where today's repository contradicts it:

- "Existing System": the guards today cover output placement, stale reads, launch-level limits for governed sessions (including edits of selected control paths), push checks, agent presence at worktree creation, detached background jobs and worker stopping; none binds a write to the session's checkout.
- "Integration Points" and component 2 (All-tool admission hook): the design's paragraph on argument rewriting says "Initially reject any other hook/mod/tool middleware permitted to rewrite tool arguments; vetted non-rewriting hooks such as freshness checks may coexist." Add under it that `launch-job-identity.sh` rewrites the arguments of Bash calls in governed sessions today, so under that rule strict mode would reject it; the design says strict mode must either treat that hook as a named, vetted exception (a departure from the rule just quoted) or stay unavailable for governed sessions, and leaves the choice to the closing questions.
- Component 1 (Fixed session scope), component 3 (Filesystem path policy) and the "Delegation" row: align with the Orca worktree rules in `CLAUDE.md` (section "Parallel Development with Git Worktrees"): project worktrees are created by Orca at its default location outside the main checkout, each with an agent, and a session does not create a worktree for itself; the location `.dev/worktrees/` is retired but checkouts there may still exist until merged; internal temporary checkouts made by tools and tests are a listed exception. The design names Orca's worktree creation as the natural place where a trusted launcher would record the fixed scope, and keeps the nested-checkout denial for old `.dev/worktrees/` checkouts. A worktree path is still not a permission boundary.
- "Official platform documentation checked on 2026-10-28": add one sentence that these pages were not checked again for this refresh.
- The "Evidence limit" paragraph: add that this refresh read source files only and ran no hook and no containment test.

Acceptance criteria:
- The hook table has exactly 25 rows: the 22 files of `src/superclaude/hooks/scripts/` and the three hook files registered from other folders. Each row has a non-empty reason in the "Part of a write boundary?" column.
- Every hook file named by a `command` entry of `src/superclaude/hooks/hooks.json` has a row. `./artifacts/t2-registered-hooks.log` lists the file name taken from each `command` entry and, beside it, whether the table has its row; no entry is without a row.
- The row for `launch-level-guard.sh` says "partly", names the Edit, Write and NotebookEdit target-path check for governed sessions and the control-path refusal, and agrees with the script lines read.
- Every name ending in `.sh` or `.js` that appears in `docs/designs/worktree-write-boundary.md` is the file name of a known hook file (Constraints); the list of names and the result of the existence check of each source path are saved in `./artifacts/t2-hooks-exist.log`.
- Each registration stated in the table matches `src/superclaude/hooks/hooks.json` (for example `freshness-pre-edit.sh` on PreToolUse with matcher `Edit|Write`, `worker-stop-guard.sh` on Stop, `session-name.sh` on UserPromptSubmit and SessionEnd), or the row says the hook is not registered there and names where its header says it runs.
- The design text mentions Orca's default worktree location outside the main checkout, the rule that every worktree is created with an agent, the retired `.dev/worktrees/` location and the temporary-checkout exception, and each of these statements agrees with `CLAUDE.md` lines 139 to 154.
- The design says that `launch-job-identity.sh` rewrites Bash arguments today, quotes or names the design's own rule on rewriting hooks, and says strict mode has to account for it.
- `grep -ci serena docs/designs/worktree-write-boundary.md` still prints 0.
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

Start sha: 1b76e56ff9ec5c63d6e7dde71f152de2cf17479a
Diff against the start snapshot: 
diff --git a/docs/designs/worktree-write-boundary.md b/docs/designs/worktree-write-boundary.md
index 018a019da..527c00b14 100644
--- a/docs/designs/worktree-write-boundary.md
+++ b/docs/designs/worktree-write-boundary.md
@@ -19,14 +19,47 @@ Risks: This is a document only. The risk is a later build that treats shared tem
 
 ### Repository evidence inspected
 
-- `src/superclaude/hooks/hooks.json`: the distributed edit hook covers Write and Edit; the entries it once held for a retired editing tool (removed by pull request 329) are gone. It does not register a worktree write boundary.
-- `.claude/settings.json`: the project workspace guard matches only Write and Edit.
-- `src/superclaude/hooks/scripts/reject-workspace-writes.sh`: rejects two output-location patterns, extracts only `file_path`, and explicitly allows missing paths. It is not a worktree guard.
-- `src/superclaude/hooks/scripts/freshness-pre-edit.sh`: checks whether a file was read recently, not whether this session owns its location. Its state and telemetry writes also demonstrate why trusted framework writes must be separated from agent writes.
-- `src/superclaude/cli/install_hooks.py`, `_merge_settings`: existing installer preserves unrelated registrations and merges framework registrations by command ownership. Extend that mechanism rather than inventing another settings installer.
-- `tests/cli/test_install_hooks.py`, `tests/cli/test_verify_sync_hooks.py`: existing installer and mirror checks to extend.
-- `.dev/README.md`: design and research notes belong under `.dev/research/`.
-- Negative evidence: a source search for sandbox/worktree-write-boundary terms and inspection of the registrations above did not find a general boundary. Auggie retrieval is unavailable in this session; no semantic-search completeness claim is made.
+Read again on 2026-12-26 in this checkout. The entries the edit hook once held for a retired editing tool (removed by pull request 329) are gone.
+
+- `src/superclaude/hooks/hooks.json`: the freshness check before editing (`freshness-pre-edit.sh`) is registered on PreToolUse for Edit and Write only. No registration matches every tool, and none is a write boundary. Its commands name installed copies (under `~/.claude/hooks/` and `~/.claude/skills/ccsession-tag/hooks/`); the sources are the 22 files in `src/superclaude/hooks/scripts/` and three hook files in other folders, all listed in the table below.
+- `.claude/settings.json`: the project registration of the workspace-output guard matches Write and Edit and runs the installed copy of `reject-workspace-writes.sh`.
+- `src/superclaude/hooks/scripts/reject-workspace-writes.sh`: it rejects one pattern (a skill workspace folder beside an installed skill, `.claude/skills/<name>-workspace/`), reads only `file_path`, and allows a missing path. It is not a worktree guard.
+- `src/superclaude/hooks/scripts/freshness-pre-edit.sh`: checks whether a file was read recently, not whether this session owns its location. Its state and telemetry writes also show why trusted framework writes must be kept apart from agent writes.
+- `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py` and `tests/cli/test_verify_sync_hooks.py`: the existing installer and its checks. They are references for a future build, not work of this document; none of them was run or changed for this refresh.
+- Where this file lives: `docs/designs/`, by the coordinator's decision for issue 322.
+- Negative evidence: reading the registrations above and searching the hook files found no general boundary. This is a bounded search of this repository, not proof about every installed tool. The statement "no hook limits writes" needs three qualifications, because three hooks do limit some writes: `estimate-agent-guard.sh` (the Write calls of one specialist agent, to one output file), `reject-workspace-writes.sh` (one misplaced-folder pattern) and `launch-level-guard.sh` (governed sessions only, selected control paths only). None of the three keeps writes inside the session's checkout.
+
+### Hooks that exist today and why each is or is not part of a write boundary
+
+A "governed session" below is a session that an issue claim started at a launch level; every other session is ordinary. "Not registered in hooks.json" means `src/superclaude/hooks/hooks.json` has no command entry for the file.
+
+| Hook file | Where it is registered | What it does | Part of a write boundary? |
+|---|---|---|---|
+| `ask-format-check.sh` | hooks.json: PreToolUse (matcher `^(Bash\|AskUserQuestion\|Write\|Edit)$`), SubagentStop and Stop | Checks that a question for a person is written as one ask block, and logs the result. | No. It reads the text of a question, not where a file goes; in its default mode it never denies a call. |
+| `auggie-flag-clear.sh` | hooks.json: PostToolUse (matcher for the code-search tools) | Clears a reminder flag after a code-search call. | No. It runs after the tool and looks at no destination. |
+| `block-bare-python.sh` | hooks.json: PreToolUse (matcher `Bash`) | Blocks a shell command that runs Python or pip directly instead of through UV. | No. It checks which program a command starts, not what the command writes. |
+| `block-detached-background.sh` | hooks.json: PreToolUse (matcher `Bash`) | Blocks a background shell call that hides its real job behind a lone `&`. | No. It checks how a job is started, not where it writes. |
+| `codegraph-session-start.sh` | hooks.json: SessionStart (matcher `startup`) | Starts one detached build of the code index for a checkout that has none. | No. It starts a helper process and checks no agent write. |
+| `estimate-agent-guard.sh` | Not registered in hooks.json. Its header says it is declared in the frontmatter of the estimate agent's own file (PreToolUse, matcher `Read\|Grep\|Glob\|Write`), so it runs only while that agent runs. | Keeps one specialist agent to its two input files, the code of its repository and one output file. | Partly. It limits Write for one agent type to one output file. Every other agent and every other tool is outside it. |
+| `freshness-file-changed.sh` | Not registered in hooks.json. Its header says it is not registered in this version. | Would record files changed outside the session, for paths a session has read. | No. It is not active, and it only records changes. |
+| `freshness-post-read.sh` | hooks.json: PostToolUse (matcher `Read`) | Records which file a session read, for the freshness check. | No. It records reads. |
+| `freshness-pre-edit.sh` | hooks.json: PreToolUse (matcher `Edit\|Write`) | Blocks an edit of a file the session has not read recently. | No. It checks how recently the file was read, not whether the session owns the location; an edit in another checkout passes once that file has been read. |
+| `freshness-session-start.sh` | hooks.json: SessionStart (matcher `*`) | Prints the session context block and creates any missing per-session counter file at zero. | No. It gives context and checks no write. |
+| `freshness-subagent-start.sh` | hooks.json: SubagentStart | Counts running helpers and gives the shell inspection policy to each helper that does not already get it through its instructions file. | No. It gives context and checks no write. |
+| `freshness-subagent-stop.sh` | hooks.json: SubagentStop | Lowers the count of running helpers. | No. It only keeps a counter. |
+| `freshness-user-prompt.sh` | hooks.json: UserPromptSubmit | Prints the per-prompt context line and keeps turn counters. | No. It gives context and checks no write. |
+| `launch-job-identity.sh` | hooks.json: PreToolUse (matcher `Bash`) | In a governed session it rewrites each Bash call so the command runs under a job record that later checks can identify. | No. It identifies who runs a command; its own header says it is not a sandbox. It matters to this design for another reason: it rewrites tool arguments (see component 2). |
+| `launch-level-guard.sh` | hooks.json: UserPromptSubmit, and PreToolUse with a matcher that names Bash, Skill, Agent, Task, Edit, Write, NotebookEdit, Monitor, Workflow, RemoteTrigger, SendMessage, the Cron and Schedule tool families, and tool-server tools whose names contain words such as merge, push or commit | Limits what a governed session may do (commits, pushes, merges, remote helpers and similar actions), by launch level. | Partly. For governed sessions it reads the target path of the Edit, Write and NotebookEdit tools (script lines 888 to 896) and refuses the call when the path names a selected control path or holds a `..` segment (lines 919 to 939, refusal at line 968). Its limits, as the script shows them: governed sessions only; a fixed list of control paths (the whole state folder under the client's `.claude` folder, which holds the launch-level state; the client's settings and hooks folders; Git configuration files; the Git hooks folder and the push hook's files; one framework configuration folder); it is not a rule that keeps writes inside the session's checkout. |
+| `launch-level-pre-push.sh` | Not registered in hooks.json. Its header says the claim installs it as the Git push hook in the shared Git directory. | Refuses a push by a governed session to the main, master, integration or staging branch; a session at the submit level may push only its own recorded branch. | No. It checks pushes of governed jobs, not file writes. |
+| `pragmatic-subagent.js` | hooks.json: SubagentStart | Gives each helper the output-style instructions. | No. It gives context and checks no write. |
+| `reject-workspace-writes.sh` | Not registered in hooks.json. Registered in the project file `.claude/settings.json` (PreToolUse, matcher `Write\|Edit`). | Rejects a Write or Edit into a skill workspace folder beside an installed skill and names the right folder. | Partly. It refuses one misplaced-folder pattern. Every other destination passes, and a call with no `file_path` is allowed. |
+| `require-orca-worktree-agent.sh` | hooks.json: PreToolUse (matcher `Bash`) | Blocks a worktree-create command that names no agent. | No. It checks that a worktree is created with an agent, not where anything is written. |
+| `run-ledger-record.sh` | Not registered in hooks.json. Its header says another project registers it on PostToolUse for Bash. | Records a newly created orchestration run in a ledger. | No. It runs after the tool and never blocks. |
+| `sc-recommend-phase0.sh` | hooks.json: PreToolUse (matcher `Skill`) | Prints a reminder when one named skill is invoked. | No. It is advisory and never blocks. |
+| `worker-stop-guard.sh` | hooks.json: Stop | Logs each stop of a dispatched worker, and can block the stop only in its enforce mode. | No. It checks the stopping of workers, not writes. |
+| `session-init.sh` (source: `src/superclaude/scripts/session-init.sh`; not one of the two start hooks named above) | hooks.json: SessionStart (no matcher) | Prints the Git state and a short list of services at session start. | No. It only prints text; as read today it writes no file. |
+| `session-start.sh` (source: `src/superclaude/skills/ccsession-tag/hooks/session-start.sh`) | hooks.json: SessionStart (matcher `startup\|resume`) | Appends the session id to the environment file the client names, then runs `session-name.sh`. | No. It checks no write. It writes outside the checkout itself: the client's environment file (script line 35), and everything `session-name.sh` writes. |
+| `session-name.sh` (source: `src/superclaude/skills/ccsession-tag/hooks/session-name.sh`) | hooks.json: UserPromptSubmit and SessionEnd | Keeps the saved name of the session in step with its name in the client, by calling the helper program `src/superclaude/skills/ccsession-tag/ccsession`. | No. It checks no write. Through the helper it writes outside the checkout: the repository's session name list under `$HOME/.claude/projects/`, a tab-title cache and a tab state folder (the allowlist section gives the lines). |
 
 ### Official platform documentation checked on 2026-10-28
 
@@ -37,7 +70,9 @@ Risks: This is a document only. The risk is a later build that treats shared tem
 - [Sandboxing](https://code.claude.com/docs/en/sandboxing): shell commands and descendants are covered, but built-in file tools, MCP servers, and hooks are outside the shell sandbox; default extra writable paths and Git common-directory access also matter.
 - [Settings reference](https://code.claude.com/docs/en/settings-reference): write allowances, denials, additional directories, and shell sandbox escape settings.
 
-**Evidence limit:** no containment mechanism or new hook has been run for this proposal. All new interfaces and file names below are proposed, not existing product capabilities. Official documentation is newer than some installed clients; the exact minimum supported client version remains unverified and is a release gate.
+These pages were not checked again for the refresh of 2026-12-26.
+
+**Evidence limit:** no containment mechanism or new hook has been run for this proposal. The refresh of 2026-12-26 read source files only and ran no hook and no containment test. All new interfaces and file names below are proposed, not existing product capabilities. Official documentation is newer than some installed clients; the exact minimum supported client version remains unverified and is a release gate.
 
 ## Executive Summary
 
@@ -51,7 +86,7 @@ Propose a synchronous, all-tool PreToolUse guard tied to a fixed session scope.
 
 ### Existing System
 
-The inspected guards address output placement and stale reads. Neither binds the destination to the session's assigned checkout. An absolute Edit to another checkout can pass freshness checks once that file has been read. A shell command can also run a script in another checkout without changing the session's working directory. Both routes must be stopped before a write occurs.
+The guards that exist today cover output placement, stale reads, launch-level limits for governed sessions (including edits of selected control paths), push checks, agent presence at worktree creation, detached background jobs and the stopping of workers. None binds a write to the session's assigned checkout. An absolute Edit to another checkout can pass freshness checks once that file has been read. A shell command can also run a script in another checkout without changing the session's working directory. Both routes must be stopped before a write occurs.
 
 ### Scope and trust assumptions
 
@@ -68,9 +103,9 @@ The inspected guards address output placement and stale reads. Neither binds the
 | Integration | Proposed behavior |
 |---|---|
 | Existing hook installer | Add the guard without replacing unrelated hooks; preserve failure-blocking settings and test installed registrations. |
-| Protected hook registration and effective plugin inventory | Match every tool, including MCP names and future tool names. Strict mode disables mods and rejects unapproved argument-rewriting hooks. A global user hook alone is not an unoverrideable gate; managed-hook precedence and runtime compatibility require proof. |
+| Protected hook registration and effective plugin inventory | Match every tool, including MCP names and future tool names. Strict mode disables mods and rejects unapproved argument-rewriting hooks. Today `launch-job-identity.sh` is such a hook for governed sessions (see component 2 and the closing questions). A global user hook alone is not an unoverrideable gate; managed-hook precedence and runtime compatibility require proof. |
 | SessionStart and resume | Verify a fixed scope record; context injection is informational because SessionStart cannot block launch. PreToolUse enforces absence or mismatch. |
-| Delegation | Same-scope children inherit scope; isolated worktree children require a separately established scope from the trusted launcher. |
+| Delegation | Same-scope children inherit scope; isolated worktree children require a separately established scope from the trusted launcher. Under today's project rules a session does not create a worktree for itself: Orca creates each project worktree, with an agent in it, so that creation step is where the child's scope would be established. |
 | File tools and MCP servers | Known adapters enumerate all affected paths; unclassified or unconfined mutators are denied. |
 | General shell and execution tools | Require verified whole-process confinement, not a regex saying the command looks read-only. |
 | Git | Worktree-local operations stay local; shared metadata writes require a narrow broker, never blanket permission to the common Git directory. |
@@ -87,6 +122,7 @@ The inspected guards address output placement and stale reads. Neither binds the
 - The root is immutable for a session. Branch changes, a prompt containing a path, `cwd`, `CLAUDE_PROJECT_DIR`, `--add-dir`, environment changes and a Skill argument cannot enlarge it.
 - On resume or compaction, verify the existing record. Do not silently rebind to the new current directory. Missing record, root replacement, moved checkout or identity mismatch denies mutation until the human restarts/rebinds through the trusted launcher.
 - A child without a matching parent/scope record cannot mutate. SubagentStart supplies context only; PreToolUse and the execution boundary provide enforcement. A named remote worker is not assumed to inherit the scope.
+- Today's project rules (`CLAUDE.md`, section "Parallel Development with Git Worktrees") fit this component. Every project worktree is created through Orca at Orca's default worktree location, outside the main checkout, and each is created with an agent in it; a session does not create a worktree for its own use. Orca's worktree creation is therefore the natural place where a trusted launcher would record the fixed scope. The location `.dev/worktrees/` is retired, but checkouts there may still exist until their branch is merged. Temporary checkouts that a tool, script or test creates and removes itself are a listed exception to the Orca rule. A worktree path is still not a permission boundary: the rules say where a checkout goes, and nothing stops a write from one checkout into another.
 - Root selection and any exceptional write permission require human control outside the agent's tool channel. For initial delivery prefer a new correctly scoped session over dynamic exceptions. Natural-language permission is not parsed into a grant.
 
 ### 2. All-tool admission hook
@@ -100,6 +136,7 @@ The inspected guards address output placement and stale reads. Neither binds the
 - The official hooks guide documents a mod-approval exception when there are no managed settings and the active session is not using Team/Enterprise `/login` credentials. An API key or long-lived token is not that login. Do not describe every user/global hook denial as unoverrideable.
 - Strict mode initially runs with mods disabled and a frozen, verified inventory of other hooks. Managed placement can strengthen precedence, but is not a substitute for checking the effective runtime. If mods cannot be excluded or denial precedence cannot be proved, do not advertise the hook as an enforced admission gate. The outer filesystem boundary must still stand independently.
 - Matching PreToolUse hooks run in parallel. Documentation says multiple `updatedInput` rewrites are not merged and the chosen rewrite is not guaranteed. This guard emits no rewrites. Initially reject any other hook/mod/tool middleware permitted to rewrite tool arguments; vetted non-rewriting hooks such as freshness checks may coexist. Changing that inventory requires a trusted restart, not an agent edit.
+- One hook in today's repository meets that rule head on: `launch-job-identity.sh` rewrites the arguments of Bash calls in governed sessions today (it replaces the command with a call to itself that runs the original command). Under the rule just stated ("Initially reject any other hook/mod/tool middleware permitted to rewrite tool arguments") strict mode would reject it. Strict mode therefore has to account for it in one of two ways: treat that hook as a named, vetted exception, which is a departure from the rule just quoted, or stay unavailable for governed sessions. This document does not choose; the choice is one of the closing questions.
 - Future support for rewriting requires a proven final-execution boundary that validates the exact tool name and complete arguments after every rewrite, immediately before dispatch. A second ordinary parallel PreToolUse hook is not that boundary. Check a digest only if the executor actually consumes the checked arguments; a digest recorded in a log is not enforcement.
 - Add canary tests for an original in-scope destination rewritten outside, original safe shell text rewritten into a mutation, mod approval of a denied call, and hot-loaded configuration. If any canary executes the forbidden effect, strict readiness fails.
 
@@ -127,7 +164,7 @@ This inventory is a policy requirement, not a claim that every tool above is ins
 1. Parse the actual tool schema. Reject missing, ambiguous, NUL-containing or unsupported path forms. On Windows, drive-relative paths, UNC/device paths, junctions and alternate data streams need tested equivalents; strict mode stays unavailable there until proven.
 2. Resolve relative paths against the tool executor's verified working directory. Independently confirm that executor still belongs to the fixed scope. A changed cwd cannot become a new scope.
 3. For existing paths, inspect the resolved object and every relevant ancestor. For new files, resolve the deepest existing parent and check the remaining components; reject unresolved links and ambiguous normalization. Use component-aware ancestry.
-4. Deny anything outside the owned root or inside a different nested Git checkout/worktree, including when the parent repository contains a `.dev/worktrees/` subtree. A read-allowed directory is not write-allowed.
+4. Deny anything outside the owned root or inside a different nested Git checkout/worktree, including when the parent repository contains a `.dev/worktrees/` subtree. That location is retired and new project worktrees sit at Orca's default location outside the main checkout, but old checkouts under `.dev/worktrees/` may still exist until merged, so this denial stays. A read-allowed directory is not write-allowed.
 5. Deny direct writes to policy/hook installation, loaded configuration, executable search-path overrides, `.git` pointer and administrative data. Ordinary source changes to a future hook implementation are permitted only when those files are not the live enforcement code. Live updates require a human-controlled restart/deployment.
 6. Both ends of moves and renames must be owned. Reading a source outside and copying it into the checkout is subject to read policy; moving it would delete outside and is denied. Recursive operations must exclude all nested scopes and protected descendants.
 7. Do not treat `realpath` as a race-proof guarantee. Reject in-place modification of multiply linked regular files unless ownership of all aliases is established; handle symlink/junction/mount aliases explicitly. A hook cannot force another tool's open/rename to use the object it checked. Strong mode therefore requires a confined filesystem view or a broker that opens paths safely relative to trusted directory handles and cannot follow escape links.

New untracked file .dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-022025/artifacts/t2-registered-hooks.log (full contents):
# file name taken from each command entry of src/superclaude/hooks/hooks.json, and whether the hook table has its row
command=~/.claude/hooks/session-init.sh name=session-init.sh row=yes
command=~/.claude/hooks/freshness-session-start.sh name=freshness-session-start.sh row=yes
command=~/.claude/hooks/codegraph-session-start.sh name=codegraph-session-start.sh row=yes
command=~/.claude/skills/ccsession-tag/hooks/session-start.sh name=session-start.sh row=yes
command=~/.claude/hooks/freshness-user-prompt.sh name=freshness-user-prompt.sh row=yes
command=~/.claude/skills/ccsession-tag/hooks/session-name.sh name=session-name.sh row=yes
command=~/.claude/hooks/launch-level-guard.sh name=launch-level-guard.sh row=yes
command=~/.claude/skills/ccsession-tag/hooks/session-name.sh name=session-name.sh row=yes
command=~/.claude/hooks/freshness-pre-edit.sh name=freshness-pre-edit.sh row=yes
command=~/.claude/hooks/block-bare-python.sh name=block-bare-python.sh row=yes
command=~/.claude/hooks/require-orca-worktree-agent.sh name=require-orca-worktree-agent.sh row=yes
command=~/.claude/hooks/block-detached-background.sh name=block-detached-background.sh row=yes
command=~/.claude/hooks/ask-format-check.sh pre-tool name=ask-format-check.sh row=yes
command=~/.claude/hooks/sc-recommend-phase0.sh name=sc-recommend-phase0.sh row=yes
command=~/.claude/hooks/launch-level-guard.sh name=launch-level-guard.sh row=yes
command=~/.claude/hooks/launch-job-identity.sh name=launch-job-identity.sh row=yes
command=~/.claude/hooks/freshness-post-read.sh name=freshness-post-read.sh row=yes
command=~/.claude/hooks/auggie-flag-clear.sh name=auggie-flag-clear.sh row=yes
command=~/.claude/hooks/freshness-subagent-start.sh name=freshness-subagent-start.sh row=yes
command=node "$HOME/.claude/hooks/pragmatic-subagent.js" name=pragmatic-subagent.js row=yes
command=~/.claude/hooks/freshness-subagent-stop.sh name=freshness-subagent-stop.sh row=yes
command=~/.claude/hooks/ask-format-check.sh subagent-stop name=ask-format-check.sh row=yes
command=~/.claude/hooks/worker-stop-guard.sh name=worker-stop-guard.sh row=yes
command=~/.claude/hooks/ask-format-check.sh stop name=ask-format-check.sh row=yes

New untracked file .dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-022025/artifacts/t2-hooks-exist.log (full contents):
# every name ending in .sh or .js in docs/designs/worktree-write-boundary.md, and the existence check of its source path
ask-format-check.sh known-hook-file=yes source=src/superclaude/hooks/scripts/ask-format-check.sh exists=yes
auggie-flag-clear.sh known-hook-file=yes source=src/superclaude/hooks/scripts/auggie-flag-clear.sh exists=yes
block-bare-python.sh known-hook-file=yes source=src/superclaude/hooks/scripts/block-bare-python.sh exists=yes
block-detached-background.sh known-hook-file=yes source=src/superclaude/hooks/scripts/block-detached-background.sh exists=yes
codegraph-session-start.sh known-hook-file=yes source=src/superclaude/hooks/scripts/codegraph-session-start.sh exists=yes
estimate-agent-guard.sh known-hook-file=yes source=src/superclaude/hooks/scripts/estimate-agent-guard.sh exists=yes
freshness-file-changed.sh known-hook-file=yes source=src/superclaude/hooks/scripts/freshness-file-changed.sh exists=yes
freshness-post-read.sh known-hook-file=yes source=src/superclaude/hooks/scripts/freshness-post-read.sh exists=yes
freshness-pre-edit.sh known-hook-file=yes source=src/superclaude/hooks/scripts/freshness-pre-edit.sh exists=yes
freshness-session-start.sh known-hook-file=yes source=src/superclaude/hooks/scripts/freshness-session-start.sh exists=yes
freshness-subagent-start.sh known-hook-file=yes source=src/superclaude/hooks/scripts/freshness-subagent-start.sh exists=yes
freshness-subagent-stop.sh known-hook-file=yes source=src/superclaude/hooks/scripts/freshness-subagent-stop.sh exists=yes
freshness-user-prompt.sh known-hook-file=yes source=src/superclaude/hooks/scripts/freshness-user-prompt.sh exists=yes
launch-job-identity.sh known-hook-file=yes source=src/superclaude/hooks/scripts/launch-job-identity.sh exists=yes
launch-level-guard.sh known-hook-file=yes source=src/superclaude/hooks/scripts/launch-level-guard.sh exists=yes
launch-level-pre-push.sh known-hook-file=yes source=src/superclaude/hooks/scripts/launch-level-pre-push.sh exists=yes
pragmatic-subagent.js known-hook-file=yes source=src/superclaude/hooks/scripts/pragmatic-subagent.js exists=yes
reject-workspace-writes.sh known-hook-file=yes source=src/superclaude/hooks/scripts/reject-workspace-writes.sh exists=yes
require-orca-worktree-agent.sh known-hook-file=yes source=src/superclaude/hooks/scripts/require-orca-worktree-agent.sh exists=yes
run-ledger-record.sh known-hook-file=yes source=src/superclaude/hooks/scripts/run-ledger-record.sh exists=yes
sc-recommend-phase0.sh known-hook-file=yes source=src/superclaude/hooks/scripts/sc-recommend-phase0.sh exists=yes
session-init.sh known-hook-file=yes source=src/superclaude/scripts/session-init.sh exists=yes
session-name.sh known-hook-file=yes source=src/superclaude/skills/ccsession-tag/hooks/session-name.sh exists=yes
session-start.sh known-hook-file=yes source=src/superclaude/skills/ccsession-tag/hooks/session-start.sh exists=yes
worker-stop-guard.sh known-hook-file=yes source=src/superclaude/hooks/scripts/worker-stop-guard.sh exists=yes
names-that-are-not-known-hook-files=0
hook-table-rows=25
rows-with-empty-last-cell=0
files-in-scripts-folder=22

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/docs/designs/worktree-write-boundary.md b/docs/designs/worktree-write-boundary.md
index d5f5ad65b..527c00b14 100644
--- a/docs/designs/worktree-write-boundary.md
+++ b/docs/designs/worktree-write-boundary.md
@@ -49,7 +49,7 @@ A "governed session" below is a session that an issue claim started at a launch
 | `freshness-subagent-stop.sh` | hooks.json: SubagentStop | Lowers the count of running helpers. | No. It only keeps a counter. |
 | `freshness-user-prompt.sh` | hooks.json: UserPromptSubmit | Prints the per-prompt context line and keeps turn counters. | No. It gives context and checks no write. |
 | `launch-job-identity.sh` | hooks.json: PreToolUse (matcher `Bash`) | In a governed session it rewrites each Bash call so the command runs under a job record that later checks can identify. | No. It identifies who runs a command; its own header says it is not a sandbox. It matters to this design for another reason: it rewrites tool arguments (see component 2). |
-| `launch-level-guard.sh` | hooks.json: UserPromptSubmit, and PreToolUse with a matcher that names Bash, Skill, Agent, Task, Edit, Write, NotebookEdit, Monitor, Workflow, RemoteTrigger, SendMessage, the Cron and Schedule tool families, and tool-server tools whose names contain words such as merge, push or commit | Limits what a governed session may do (commits, pushes, merges, remote helpers and similar actions), by launch level. | Partly. For governed sessions it reads the target path of the Edit, Write and NotebookEdit tools (script lines 888 to 896) and refuses the call when the path names a selected control path or holds a `..` segment (lines 919 to 939, refusal at line 968). Its limits, as the script shows them: governed sessions only; a fixed list of control paths (the launch-level state, the client's settings and hooks folders, Git configuration files, the Git push hook, one framework configuration folder); it is not a rule that keeps writes inside the session's checkout. |
+| `launch-level-guard.sh` | hooks.json: UserPromptSubmit, and PreToolUse with a matcher that names Bash, Skill, Agent, Task, Edit, Write, NotebookEdit, Monitor, Workflow, RemoteTrigger, SendMessage, the Cron and Schedule tool families, and tool-server tools whose names contain words such as merge, push or commit | Limits what a governed session may do (commits, pushes, merges, remote helpers and similar actions), by launch level. | Partly. For governed sessions it reads the target path of the Edit, Write and NotebookEdit tools (script lines 888 to 896) and refuses the call when the path names a selected control path or holds a `..` segment (lines 919 to 939, refusal at line 968). Its limits, as the script shows them: governed sessions only; a fixed list of control paths (the whole state folder under the client's `.claude` folder, which holds the launch-level state; the client's settings and hooks folders; Git configuration files; the Git hooks folder and the push hook's files; one framework configuration folder); it is not a rule that keeps writes inside the session's checkout. |
 | `launch-level-pre-push.sh` | Not registered in hooks.json. Its header says the claim installs it as the Git push hook in the shared Git directory. | Refuses a push by a governed session to the main, master, integration or staging branch; a session at the submit level may push only its own recorded branch. | No. It checks pushes of governed jobs, not file writes. |
 | `pragmatic-subagent.js` | hooks.json: SubagentStart | Gives each helper the output-style instructions. | No. It gives context and checks no write. |
 | `reject-workspace-writes.sh` | Not registered in hooks.json. Registered in the project file `.claude/settings.json` (PreToolUse, matcher `Write\|Edit`). | Rejects a Write or Edit into a skill workspace folder beside an installed skill and names the right folder. | Partly. It refuses one misplaced-folder pattern. Every other destination passes, and a call with no `file_path` is allowed. |

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=docs/designs/worktree-write-boundary.md:47 anchor=src/superclaude/hooks/scripts/freshness-session-start.sh:26 chk=n,y,n,n family=hook-description fix=Replace "resets per-session counters" with "creates any missing per-session counter file at zero" first=A1 origin=new: The row says the session-start hook resets the per-session counters. It does not: it writes "0" only when a counter file does not exist (`[ -f "$fp" ] || echo "0" > "$fp"`), so existing counts survive, for example on resume.
F1.2 sev=blocking trigger=B2 ac=scope at=docs/designs/worktree-write-boundary.md:48 anchor=src/superclaude/hooks/scripts/freshness-subagent-start.sh:3 chk=n,y,n,n family=hook-description fix=Say "gives the shell inspection policy to each helper that does not already get it through CLAUDE.md" first=A1 origin=new: The row says the hook gives each helper the policy. The script skips the copy for helpers that already get it through CLAUDE.md (lines 36-77 and 80).
F2.1 sev=blocking trigger=B2 ac=T2.AC3 at=docs/designs/worktree-write-boundary.md:52 anchor=src/superclaude/hooks/scripts/launch-level-guard.sh:922 chk=n,y,n,n family=hook-description fix=In the list of control paths, replace "the launch-level state" with "the whole state folder under .claude, which holds the launch-level state", and "the Git push hook" with "the Git hooks folder and the push hook's files" first=A1 origin=late: The row understates what the guard refuses. The match at line 922 is built from `.claude` and `state` only (lines 20 and 21), so a governed session's Edit, Write or NotebookEdit is refused anywhere under `.claude/state`, not just under the launch-level folder. Line 931 likewise matches the whole `.git/hooks` folder. A reader would think the other state folders there are writable by a governed session.

Saved-probe re-check hit locations (may be empty): 
probe-1-1 (resets per-session counters; gives each the shell inspection policy): no hit
probe-2-1 (the launch-level state; control path) hits:
docs/designs/worktree-write-boundary.md:30
docs/designs/worktree-write-boundary.md:52
docs/designs/worktree-write-boundary.md:89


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
