# Architecture Proposal: Worktree Write Boundary

> Design for review, not an implementation or an implementation task file.
> Structure: `~/.claude/templates/workflow/06_architecture_proposal_template.md`.

**Version:** 1.1
**Status:** Proposed; refreshed on 2026-12-26 against the current repository; not implemented and not approved for a build
**Date:** 2026-12-26

This text started as the design of 2026-10-28 in issue 322 of IronbellyOrg/IronClaude.

## In plain words

Background: This is a design for a rule that keeps an agent's file changes inside the one checkout its session was started in. It is a proposal for a person to accept or reject. Nothing in it is built.

What each answer does: The questions are in the section "Questions a person must answer before any build" at the end of this file, each with a line per possible answer. Accepting the design allows a separate implementation-planning task to start; rejecting it leaves enforcement unchanged.

Risks: This is a document only. The risk is a later build that treats shared temporary folders or framework state as agent-writable, or that mistakes the existing guards for full protection.

## References

### Repository evidence inspected

Read again on 2026-12-26 in this checkout. The entries the edit hook once held for a retired editing tool (removed by pull request 329) are gone.

- `src/superclaude/hooks/hooks.json`: the freshness check before editing (`freshness-pre-edit.sh`) is registered on PreToolUse for Edit and Write only. No registration matches every tool, and none is a write boundary. Its commands name installed copies (under `~/.claude/hooks/` and `~/.claude/skills/ccsession-tag/hooks/`); the sources are the 22 files in `src/superclaude/hooks/scripts/` and three hook files in other folders, all listed in the table below.
- `.claude/settings.json`: the project registration of the workspace-output guard matches Write and Edit and runs the installed copy of `reject-workspace-writes.sh`.
- `src/superclaude/hooks/scripts/reject-workspace-writes.sh`: it rejects one pattern (a skill workspace folder beside an installed skill, `.claude/skills/<name>-workspace/`), reads only `file_path`, and allows a missing path. It is not a worktree guard.
- `src/superclaude/hooks/scripts/freshness-pre-edit.sh`: checks whether a file was read recently, not whether this session owns its location. Its state and telemetry writes also show why trusted framework writes must be kept apart from agent writes.
- `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py` and `tests/cli/test_verify_sync_hooks.py`: the existing installer and its checks. They are references for a future build, not work of this document; none of them was run or changed for this refresh.
- Where this file lives: `docs/designs/`, by the coordinator's decision for issue 322.
- Negative evidence: reading the registrations above and searching the hook files found no general boundary. This is a bounded search of this repository, not proof about every installed tool. The statement "no hook limits writes" needs three qualifications, because three hooks do limit some writes: `estimate-agent-guard.sh` (the Write calls of one specialist agent, to one output file), `reject-workspace-writes.sh` (one misplaced-folder pattern) and `launch-level-guard.sh` (governed sessions only, selected control paths only). None of the three keeps writes inside the session's checkout.

### Hooks that exist today and why each is or is not part of a write boundary

A "governed session" below is a session that an issue claim started at a launch level; every other session is ordinary. "Not registered in hooks.json" means `src/superclaude/hooks/hooks.json` has no command entry for the file.

| Hook file | Where it is registered | What it does | Part of a write boundary? |
|---|---|---|---|
| `ask-format-check.sh` | hooks.json: PreToolUse (matcher `^(Bash\|AskUserQuestion\|Write\|Edit)$`), SubagentStop and Stop | Checks that a question for a person is written as one ask block, and logs the result. | No. It reads the text of a question, not where a file goes; in its default mode it never denies a call. |
| `auggie-flag-clear.sh` | hooks.json: PostToolUse (matcher for the code-search tools) | Clears a reminder flag after a code-search call. | No. It runs after the tool and looks at no destination. |
| `block-bare-python.sh` | hooks.json: PreToolUse (matcher `Bash`) | Blocks a shell command that runs Python or pip directly instead of through UV. | No. It checks which program a command starts, not what the command writes. |
| `block-detached-background.sh` | hooks.json: PreToolUse (matcher `Bash`) | Blocks a background shell call that hides its real job behind a lone `&`. | No. It checks how a job is started, not where it writes. |
| `codegraph-session-start.sh` | hooks.json: SessionStart (matcher `startup`) | Starts one detached build of the code index for a checkout that has none. | No. It starts a helper process and checks no agent write. |
| `estimate-agent-guard.sh` | Not registered in hooks.json. Its header says it is declared in the frontmatter of the estimate agent's own file (PreToolUse, matcher `Read\|Grep\|Glob\|Write`), so it runs only while that agent runs. | Keeps one specialist agent to its two input files, the code of its repository and one output file. | Partly. It limits Write for one agent type to one output file. Every other agent and every other tool is outside it. |
| `freshness-file-changed.sh` | Not registered in hooks.json. Its header says it is not registered in this version. | Would record files changed outside the session, for paths a session has read. | No. It is not active, and it only records changes. |
| `freshness-post-read.sh` | hooks.json: PostToolUse (matcher `Read`) | Records which file a session read, for the freshness check. | No. It records reads. |
| `freshness-pre-edit.sh` | hooks.json: PreToolUse (matcher `Edit\|Write`) | Blocks an edit of a file the session has not read recently. | No. It checks how recently the file was read, not whether the session owns the location; an edit in another checkout passes once that file has been read. |
| `freshness-session-start.sh` | hooks.json: SessionStart (matcher `*`) | Prints the session context block and creates any missing per-session counter file at zero. | No. It gives context and checks no write. |
| `freshness-subagent-start.sh` | hooks.json: SubagentStart | Counts running helpers and gives the shell inspection policy to each helper that does not already get it through its instructions file. | No. It gives context and checks no write. |
| `freshness-subagent-stop.sh` | hooks.json: SubagentStop | Lowers the count of running helpers. | No. It only keeps a counter. |
| `freshness-user-prompt.sh` | hooks.json: UserPromptSubmit | Prints the per-prompt context line and keeps turn counters. | No. It gives context and checks no write. |
| `launch-job-identity.sh` | hooks.json: PreToolUse (matcher `Bash`) | In a governed session it rewrites each Bash call so the command runs under a job record that later checks can identify. | No. It identifies who runs a command; its own header says it is not a sandbox. It matters to this design for another reason: it rewrites tool arguments (see component 2). |
| `launch-level-guard.sh` | hooks.json: UserPromptSubmit, and PreToolUse with a matcher that names Bash, Skill, Agent, Task, Edit, Write, NotebookEdit, Monitor, Workflow, RemoteTrigger, SendMessage, the Cron and Schedule tool families, and tool-server tools whose names contain words such as merge, push or commit | Limits what a governed session may do (commits, pushes, merges, remote helpers and similar actions), by launch level. | Partly. For governed sessions it reads the target path of the Edit, Write and NotebookEdit tools (script lines 888 to 896) and refuses the call when the path names a selected control path or holds a `..` segment (lines 919 to 939, refusal at line 968). Its limits, as the script shows them: governed sessions only; a fixed list of control paths (the whole state folder under the client's `.claude` folder, which holds the launch-level state; the client's settings and hooks folders; Git configuration files; the Git hooks folder and the push hook's files; one framework configuration folder); it is not a rule that keeps writes inside the session's checkout. |
| `launch-level-pre-push.sh` | Not registered in hooks.json. Its header says the claim installs it as the Git push hook in the shared Git directory. | Refuses a push by a governed session to the main, master, integration or staging branch; a session at the submit level may push only its own recorded branch. | No. It checks pushes of governed jobs, not file writes. |
| `pragmatic-subagent.js` | hooks.json: SubagentStart | Gives each helper the output-style instructions. | No. It gives context and checks no write. |
| `reject-workspace-writes.sh` | Not registered in hooks.json. Registered in the project file `.claude/settings.json` (PreToolUse, matcher `Write\|Edit`). | Rejects a Write or Edit into a skill workspace folder beside an installed skill and names the right folder. | Partly. It refuses one misplaced-folder pattern. Every other destination passes, and a call with no `file_path` is allowed. |
| `require-orca-worktree-agent.sh` | hooks.json: PreToolUse (matcher `Bash`) | Blocks a worktree-create command that names no agent. | No. It checks that a worktree is created with an agent, not where anything is written. |
| `run-ledger-record.sh` | Not registered in hooks.json. Its header says another project registers it on PostToolUse for Bash. | Records a newly created orchestration run in a ledger. | No. It runs after the tool and never blocks. |
| `sc-recommend-phase0.sh` | hooks.json: PreToolUse (matcher `Skill`) | Prints a reminder when one named skill is invoked. | No. It is advisory and never blocks. |
| `worker-stop-guard.sh` | hooks.json: Stop | Logs each stop of a dispatched worker, and can block the stop only in its enforce mode. | No. It checks the stopping of workers, not writes. |
| `session-init.sh` (source: `src/superclaude/scripts/session-init.sh`; not one of the two start hooks named above) | hooks.json: SessionStart (no matcher) | Prints the Git state and a short list of services at session start. | No. It only prints text; as read today it writes no file. |
| `session-start.sh` (source: `src/superclaude/skills/ccsession-tag/hooks/session-start.sh`) | hooks.json: SessionStart (matcher `startup\|resume`) | Appends the session id to the environment file the client names, then runs `session-name.sh`. | No. It checks no write. It writes outside the checkout itself: the client's environment file (script line 35), and everything `session-name.sh` writes. |
| `session-name.sh` (source: `src/superclaude/skills/ccsession-tag/hooks/session-name.sh`) | hooks.json: UserPromptSubmit and SessionEnd | Keeps the saved name of the session in step with its name in the client, by calling the helper program `src/superclaude/skills/ccsession-tag/ccsession`. | No. It checks no write. Through the helper it writes outside the checkout: the repository's session name list under `$HOME/.claude/projects/`, a tab-title cache and a tab state folder (the allowlist section gives the lines). |

### Official platform documentation checked on 2026-10-28

- [Hooks reference](https://code.claude.com/docs/en/hooks): common input, PreToolUse, all-tool matchers, MCP names, SessionStart/SubagentStart limits, and blocking errors.
- [Block when a hook fails](https://code.claude.com/docs/en/hooks#block-the-action-when-a-hook-fails): synchronous command hook `onFailure: "block"` covers hook failure and timeout. Support must be proved in the deployed CLI, not inferred from current documentation.
- [Hooks guide](https://code.claude.com/docs/en/hooks-guide): denial applies in bypass-permissions mode, but a mod-approval exception exists in unmanaged/non-Team-login sessions; multiple input rewrites are not deterministically merged.
- [Mod event ordering](https://code.claude.com/docs/en/plugins/mods/events): managed hooks precede mod tool-call handlers; other PreToolUse hooks run within engine behavior after mod middleware. Mods can alter events or answer them without forwarding to normal hooks.
- [Sandboxing](https://code.claude.com/docs/en/sandboxing): shell commands and descendants are covered, but built-in file tools, MCP servers, and hooks are outside the shell sandbox; default extra writable paths and Git common-directory access also matter.
- [Settings reference](https://code.claude.com/docs/en/settings-reference): write allowances, denials, additional directories, and shell sandbox escape settings.

These pages were not checked again for the refresh of 2026-12-26.

**Evidence limit:** no containment mechanism or new hook has been run for this proposal. The refresh of 2026-12-26 read source files only and ran no hook and no containment test. All new interfaces and file names below are proposed, not existing product capabilities. Official documentation is newer than some installed clients; the exact minimum supported client version remains unverified and is a release gate.

## Executive Summary

**An agent may read outside its assigned worktree, but may not create, change, delete, rename, or cause another process to modify files outside it.** This includes reaching a second checkout through an absolute path while the session itself remains in its original directory. A worktree is a checkout, not a filesystem permission boundary.

Propose a synchronous, all-tool PreToolUse guard tied to a fixed session scope. It rejects out-of-scope paths, unknown write-capable tools, and unconfined execution. It never treats a prompt, `cd`, an environment variable, or an agent-written approval file as permission to change the boundary. Denials explain the scope and direct the agent to request a human-controlled scope change rather than retry through another tool.

**A hook alone cannot make arbitrary shell code safe.** Therefore the enforceable design combines the hook with filesystem confinement: an outer boundary for the application and helpers, plus an inner executor boundary that keeps arbitrary agent code away from framework-only state. Without proven confinement, arbitrary shell/interpreter/browser execution and opaque mutators are denied, not guessed safe. A hook-only deployment can block direct editing mistakes, but must be labelled a limited guard and must not claim complete worktree confinement. No implementation is included here.

## System Context

### Existing System

The guards that exist today cover output placement, stale reads, launch-level limits for governed sessions (including edits of selected control paths), push checks, agent presence at worktree creation, detached background jobs and the stopping of workers. None binds a write to the session's assigned checkout. An absolute Edit to another checkout can pass freshness checks once that file has been read. A shell command can also run a script in another checkout without changing the session's working directory. Both routes must be stopped before a write occurs.

### Scope and trust assumptions

- Protect against mistaken or instruction-driven agents, including attempts to work around a denial through another tool. Include subagents and child processes.
- The human/administrator and the outer launcher are trusted. The model, repository contents, scripts it edits, tool descriptions, and new MCP tools are not policy authorities.
- Reads outside the checkout remain permitted by this design, subject to existing read permissions. Confidentiality and network publication permissions are separate policies.
- The agent cannot be given an unrestricted host shell, a privileged daemon socket, or writable enforcement code and simultaneously be promised confinement. Same-user host processes are not isolated merely by a mode-0700 directory.
- Agent scratch/cache and framework-only state are different permission classes. Agent execution may write only the owned checkout and private agent scratch/cache. Transcripts, policy records and telemetry belong to the trusted framework service and are inaccessible for writes from agent-controlled executors. A session-private mount alone does not create this distinction. Sibling sessions' state is never included.
- The original duplicate-decision problem also needs ownership coordination. This issue prevents out-of-worktree writes; it does not stop two sessions assigned the same worktree from duplicating reasoning, and does not implement a session-ownership registry.
- No changes to existing application code, settings, or other checkouts are authorized by this design request. All examples use invented fixture paths.

### Integration Points

| Integration | Proposed behavior |
|---|---|
| Existing hook installer | Add the guard without replacing unrelated hooks; preserve failure-blocking settings and test installed registrations. |
| Protected hook registration and effective plugin inventory | Match every tool, including MCP names and future tool names. Strict mode disables mods and rejects unapproved argument-rewriting hooks. Today `launch-job-identity.sh` is such a hook for governed sessions (see component 2 and the closing questions). A global user hook alone is not an unoverrideable gate; managed-hook precedence and runtime compatibility require proof. |
| SessionStart and resume | Verify a fixed scope record; context injection is informational because SessionStart cannot block launch. PreToolUse enforces absence or mismatch. |
| Delegation | Same-scope children inherit scope; isolated worktree children require a separately established scope from the trusted launcher. Under today's project rules a session does not create a worktree for itself: Orca creates each project worktree, with an agent in it, so that creation step is where the child's scope would be established. |
| File tools and MCP servers | Known adapters enumerate all affected paths; unclassified or unconfined mutators are denied. |
| General shell and execution tools | Require verified whole-process confinement, not a regex saying the command looks read-only. |
| Git | Worktree-local operations stay local; shared metadata writes require a narrow broker, never blanket permission to the common Git directory. |
| Existing freshness guard | Keep its separate purpose. A recent Read never overrides a boundary denial. |

## Component Architecture

### 1. Fixed session scope

**Responsibility:** bind a running session to one checkout before its first mutation. A trusted launcher resolves the initial Git top-level, worktree-specific Git directory and common Git directory, and records the canonical root and directory identity. Do not walk upward to the main checkout or interpret every Git worktree as writable. Non-Git sessions require an explicit directory selected by the human launcher.

**Proposed record:** schema version, session identity, parent identity if any, canonical root, root device/inode where supported, worktree Git-directory identity, policy digest, explicitly excluded nested checkouts, private scratch/cache paths, approved service interfaces, and verified confinement status. Store it outside agent-writable mounts. The exact path is deployment-owned, not a repository config value.

- The root is immutable for a session. Branch changes, a prompt containing a path, `cwd`, `CLAUDE_PROJECT_DIR`, `--add-dir`, environment changes and a Skill argument cannot enlarge it.
- On resume or compaction, verify the existing record. Do not silently rebind to the new current directory. Missing record, root replacement, moved checkout or identity mismatch denies mutation until the human restarts/rebinds through the trusted launcher.
- A child without a matching parent/scope record cannot mutate. SubagentStart supplies context only; PreToolUse and the execution boundary provide enforcement. A named remote worker is not assumed to inherit the scope.
- Today's project rules (`CLAUDE.md`, section "Parallel Development with Git Worktrees") fit this component. Every project worktree is created through Orca at Orca's default worktree location, outside the main checkout, and each is created with an agent in it; a session does not create a worktree for its own use. Orca's worktree creation is therefore the natural place where a trusted launcher would record the fixed scope. The location `.dev/worktrees/` is retired, but checkouts there may still exist until their branch is merged. Temporary checkouts that a tool, script or test creates and removes itself are a listed exception to the Orca rule. A worktree path is still not a permission boundary: the rules say where a checkout goes, and nothing stops a write from one checkout into another.
- Root selection and any exceptional write permission require human control outside the agent's tool channel. For initial delivery prefer a new correctly scoped session over dynamic exceptions. Natural-language permission is not parsed into a grant.

### 2. All-tool admission hook

**Responsibility:** synchronous PreToolUse dispatch for every tool. Register with `matcher: "*"`; configure the command hook with `onFailure: "block"`, no async, and a finite timeout. Use documented deny JSON or exit 2. On a safe in-scope action return no objection, not an unconditional allow that skips other permission checks. Unknown tool names default to deny until classified.

**Proposed decision stages:** validate payload and scope; classify tool capability; resolve every affected resource; check protected paths and ownership; verify execution confinement where required; return no objection or deny. Malformed JSON, missing fields, unknown actions and adapter errors deny. Never expand `${...}` or execute shell text to discover its meaning.

**Decision and argument integrity are launch gates, not assumptions:**

- The official hooks guide documents a mod-approval exception when there are no managed settings and the active session is not using Team/Enterprise `/login` credentials. An API key or long-lived token is not that login. Do not describe every user/global hook denial as unoverrideable.
- Strict mode initially runs with mods disabled and a frozen, verified inventory of other hooks. Managed placement can strengthen precedence, but is not a substitute for checking the effective runtime. If mods cannot be excluded or denial precedence cannot be proved, do not advertise the hook as an enforced admission gate. The outer filesystem boundary must still stand independently.
- Matching PreToolUse hooks run in parallel. Documentation says multiple `updatedInput` rewrites are not merged and the chosen rewrite is not guaranteed. This guard emits no rewrites. Initially reject any other hook/mod/tool middleware permitted to rewrite tool arguments; vetted non-rewriting hooks such as freshness checks may coexist. Changing that inventory requires a trusted restart, not an agent edit.
- One hook in today's repository meets that rule head on: `launch-job-identity.sh` rewrites the arguments of Bash calls in governed sessions today (it replaces the command with a call to itself that runs the original command). Under the rule just stated ("Initially reject any other hook/mod/tool middleware permitted to rewrite tool arguments") strict mode would reject it. Strict mode therefore has to account for it in one of two ways: treat that hook as a named, vetted exception, which is a departure from the rule just quoted, or stay unavailable for governed sessions. This document does not choose; the choice is one of the closing questions.
- Future support for rewriting requires a proven final-execution boundary that validates the exact tool name and complete arguments after every rewrite, immediately before dispatch. A second ordinary parallel PreToolUse hook is not that boundary. Check a digest only if the executor actually consumes the checked arguments; a digest recorded in a log is not enforcement.
- Add canary tests for an original in-scope destination rewritten outside, original safe shell text rewritten into a mutation, mod approval of a denied call, and hot-loaded configuration. If any canary executes the forbidden effect, strict readiness fails.

**Minimum adapter inventory (actual loaded names and schemas must be enumerated in implementation):**

| Tool family | Inputs/effects that must be checked | Admission rule |
|---|---|---|
| Write / Edit / MultiEdit where present | `file_path`, all batch members | Every destination passes the path policy. Unknown batch shape denies. |
| NotebookEdit | `notebook_path` | Same policy as text files, regardless of cell operation. |
| Bash / PowerShell / Monitor or equivalent | Entire command, subprocesses, background flags, unsandboxed flags | General execution only inside the proven whole-process boundary. Deny explicit escape flags. Tool-name aliases do not change the rule. |
| Browser/code execution | Playwright evaluate/run-code, screenshots, downloads, uploads, browser profile writes; GUI/terminal controllers | Confined execution and scoped output/profile directories required. Deny access to an unconfined host browser or terminal. |
| Read-like tools with output files | Read/download resource tools, network-log export, report `filename`, `out_dir`, caches and auto-save | Check every optional destination. Read-only labels are not proof of no writes. Unverified side effects deny. |
| Git and filesystem tools exposed through MCP | move/copy/remove, create/rename, chmod, worktree and repo-management calls | Inspect both endpoints, tree effects and metadata scope. Implicit or external writes require a trusted broker or confinement. |
| Agent / Workflow / Skill | Child processes and indirect tools | Allow only verified scope-preserving execution. A skill's contents are instructions, not authority. Every nested tool call must still be covered. |
| Parallel/batch dispatch wrappers | All nested tool names, arguments and destinations | If the harness exposes only a wrapper call, recursively validate every member before dispatch. Deny the wrapper if nested coverage is unavailable; one invalid member denies the entire batch. Do not assume the outer tool hook implies child hooks ran. |
| SendMessage / remote workers | Execution requests to other sessions or host-side services | Deny mutating delegation through unrestricted peer messaging in strict mode. Permit only a scope-aware broker that cannot widen the originator's write scope. Free-text parsing is not enforcement. |
| Other MCP tools and future tools | Unknown schemas, generic HTTP, execution, export, plugin callbacks | Deny pending a tested adapter or trusted read-only classification. A write-looking-name matcher is insufficient. |

This inventory is a policy requirement, not a claim that every tool above is installed everywhere. Runtime tool-discovery must detect newly added tools and keep them denied until classified.

### 3. Filesystem path policy

**Responsibility:** a single reusable policy used by file adapters and brokers. Do not use a raw string-prefix test.

1. Parse the actual tool schema. Reject missing, ambiguous, NUL-containing or unsupported path forms. On Windows, drive-relative paths, UNC/device paths, junctions and alternate data streams need tested equivalents; strict mode stays unavailable there until proven.
2. Resolve relative paths against the tool executor's verified working directory. Independently confirm that executor still belongs to the fixed scope. A changed cwd cannot become a new scope.
3. For existing paths, inspect the resolved object and every relevant ancestor. For new files, resolve the deepest existing parent and check the remaining components; reject unresolved links and ambiguous normalization. Use component-aware ancestry.
4. Deny anything outside the owned root or inside a different nested Git checkout/worktree, including when the parent repository contains a `.dev/worktrees/` subtree. That location is retired and new project worktrees sit at Orca's default location outside the main checkout, but old checkouts under `.dev/worktrees/` may still exist until merged, so this denial stays. A read-allowed directory is not write-allowed.
5. Deny direct writes to policy/hook installation, loaded configuration, executable search-path overrides, `.git` pointer and administrative data. Ordinary source changes to a future hook implementation are permitted only when those files are not the live enforcement code. Live updates require a human-controlled restart/deployment.
6. Both ends of moves and renames must be owned. Reading a source outside and copying it into the checkout is subject to read policy; moving it would delete outside and is denied. Recursive operations must exclude all nested scopes and protected descendants.
7. Do not treat `realpath` as a race-proof guarantee. Reject in-place modification of multiply linked regular files unless ownership of all aliases is established; handle symlink/junction/mount aliases explicitly. A hook cannot force another tool's open/rename to use the object it checked. Strong mode therefore requires a confined filesystem view or a broker that opens paths safely relative to trusted directory handles and cannot follow escape links.

### 4. Execution boundary, not shell parsing

**Responsibility:** make a path hidden inside a script no more powerful than a literal path in Edit.

The mandatory strong-mode architecture has two permission layers:

1. An outer OS/container boundary contains the Claude Code process, hooks, local tool servers and helpers. Other checkouts are read-only or not mounted, and protected control files and nested worktrees remain denied.
2. Every agent-controlled executor, including shell descendants, arbitrary-code MCP servers and browser evaluation helpers, runs in an inner boundary with write access only to the owned checkout and private agent scratch/cache. Framework transcripts, telemetry, policy records and other service state are not writable or exposed through inherited writable descriptors. Use a separate execution identity and filesystem/process isolation, or an equivalently proven broker boundary. Prevent process-control interfaces, inherited handles and same-identity tracing from recovering the trusted parent's authority.

Built-in file adapters must deny framework-only destinations even though the trusted parent can write them. Trusted framework writes occur through fixed-purpose interfaces that do not accept agent-selected destinations or executable payloads. Hooks and helper programs with service authority must be immutable and vetted; arbitrary repository-defined hooks cannot be put in that trusted class.

If the deployed Claude Code/tool integration cannot establish the inner separation for an execution tool, block that tool. A single container shared by the CLI and its same-identity shell children is not proof of service-only access. Do not reuse a shared writable `/tmp`, shared home, package cache or host Git metadata as a broad exception. The section "Proposed allowlist of folders outside the checkout" below lists, folder by folder, what is proposed instead. Seed read-only cache data or use private agent caches. Existing hard-link aliases must be separated or rejected at provisioning; mount pathname restrictions alone do not establish exclusive ownership of an inode.

The built-in shell sandbox is useful defense in depth but is NOT sufficient: official docs say file tools, MCP servers and hooks run outside it; it can grant additional directories and shared Git metadata. If used, require it available, prohibit unsandboxed fallback and excluded-command escapes, and verify the effective merged configuration. Do not silently turn off enforcement to make a build run.

In a hook-only deployment, arbitrary Bash, interpreters, build tools, generic browser execution and opaque MCP mutators are blocked. Initially expose reads through known non-executing tools and edits through tested path adapters. Any supposedly read-only shell broker must offer fixed structured operations implemented by trusted code, not execute agent-supplied commands. General coding workflows are unavailable until containment exists; this is an explicit tradeoff, not a security claim hidden behind command regexes.

No host Docker/Podman socket, unrestricted SSH, host IPC service, writable helper executable, privilege escalation, scheduler service or `/proc` process-control interface may bypass this boundary. Network/local services capable of writing the host must be denied or scope-aware. A tool inside a container can still ask an outside daemon to write files; process containment alone does not confine that daemon.

### 5. Narrow Git and framework service exceptions

Linked Git worktrees share objects, refs, configuration and administrative data. Granting write access to the common Git directory would permit changing another checkout or installing a hook that writes later.

- Strict default: direct common-directory writes and Git mutations requiring them are denied. This must not become a hidden allow rule just because Git fails.
- For practical use, a trusted Git broker accepts a structured operation tied to the bound worktree, branch and allowed remote. It validates effective Git configuration and disables untrusted hooks, filters, helper programs and repository-driven execution. It may stage owned files and commit only the assigned branch, but never switch another checkout, alter global/shared config, remove worktrees, update arbitrary refs, or reuse the shared stash. Pushes remain separately authorized outward actions.
- The broker must reject unsafe object paths/alternates and untrusted process environment. Shared-storage updates are narrow privileged operations, not permission for the agent to edit administrative files.
- Until this broker is implemented and proven, require human-run Git mutations or an isolated repository rather than linked-worktree shared metadata. Feature completeness must not be claimed without this explicit limit.
- Trusted framework hooks may write only their declared state/log destinations with session isolation. They must not interpret repository content as shell commands or accept arbitrary output paths. Native transcript/runtime writes use service-only destinations protected from agent executors by the inner boundary, not merely a separate mount shared with those executors. A telemetry service may accept a fixed record schema but not arbitrary file writes, code or destination paths.
- Existing unsafe hook/MCP/config behavior blocks strong-mode readiness. Test and enumerate which components need controlled service writes before enabling, rather than assuming the outer wrapper makes trusted hooks harmless.

## Proposed allowlist of folders outside the checkout

The owner asked for this list on issue 322 on 2026-11-06 with the words "Whitelist required for some dirs (like /tmp)". Every row below is a proposal that a person accepts, changes or rejects; nothing in this list is approved.

The list uses three kinds:

- Kind A: per-session temporary and cache folders. The agent and the processes it starts may write here.
- Kind B: framework state. Only the trusted framework's own hooks and services write here, through fixed-purpose code, never to a path the agent chooses.
- Kind C: everything else. Writes from the session are denied.

One row carries the kind "open" instead: the memory folder, which a closing question decides.

| Folder | Kind | Who may write | Proposed answer | Reason | Evidence |
|---|---|---|---|---|---|
| The shared system temporary folder `/tmp` as a whole | C | Nobody from the session | Deny | It is shared between the sessions and users of the host, so a write there can reach another session's files. Component 4 already says not to reuse a shared writable `/tmp`. | Component 4 of this design. The one hook that uses it today has its own row below. |
| A private temporary folder per session, under the system temporary folder (created for the session, for example with `mktemp -d`, and removed at its end) | A | The agent and the processes it starts | Allow | Builds, tests and tools need scratch space, and a folder no other session shares cannot carry a write to another session. | A proposal, not an existing folder: no file of this repository creates one today. |
| A private cache folder per session for package and build tools, with shared caches readable but not writable | A | The agent and the processes it starts | Allow | Package and build tools write caches; component 4 says to seed read-only cache data or use private agent caches. | A proposal, from component 4 of this design: no file of this repository creates one today. |
| Temporary checkouts that tools and tests create and remove themselves | A when they sit inside the session's private temporary folder, otherwise C | The tool or test that created it, inside the private temporary folder only | Allow inside the private temporary folder, deny elsewhere | These checkouts are a listed exception to the Orca worktree rule and are short-lived, but outside the private folder they are another checkout like any other. | `CLAUDE.md` lines 152 to 153 list the exception. |
| `$HOME/.claude/state`, including `worker-stop`, `ask-check` and `launch-level` under it | B | Framework hooks only | Allow for the framework, deny for the agent | Counters, read records, logs of checks and the launch-level records are the framework's own bookkeeping; an agent that could write them could switch its own limits off. | The path search saved for this refresh: `freshness-pre-edit.sh` line 8 and the other freshness scripts, `auggie-flag-clear.sh` line 10, `worker-stop-guard.sh` line 49, `ask-format-check.sh` line 47, `launch-job-identity.sh` line 21. `launch-level-guard.sh` builds the same path from parts, so the search cannot list it: its line 23 builds the path and its line 486 creates the sessions folder under it. |
| `$HOME/.claude/logs` | B | Framework hooks only | Allow for the framework, deny for the agent | Hook telemetry; the agent has no reason to write it. | The path search saved for this refresh: `freshness-pre-edit.sh` line 9, `freshness-user-prompt.sh` line 9 and `auggie-flag-clear.sh` line 11 (they append to files there), and `freshness-session-start.sh` line 9 (it creates the folder). |
| `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude` | B | Framework hooks only | Allow for the framework, deny for the agent | Logs of two hooks that run outside the agent's control. | The path search saved for this refresh: `codegraph-session-start.sh` line 27 and `run-ledger-record.sh` line 60. |
| The temporary file that `freshness-pre-edit.sh` creates with `mktemp` (fallback name under `/tmp`) | B | That hook only | Allow for the framework as it is; a build would move it into framework state or a session folder | It is a short-lived counter file of a framework hook, today in the shared temporary folder. | `freshness-pre-edit.sh` line 47. |
| The environment file the client names in `CLAUDE_ENV_FILE` | B | The session-start hook only | Allow for the framework, deny for the agent | The hook appends the session id there so later commands can read it; the agent has no reason to write it. | Line 35 of `src/superclaude/skills/ccsession-tag/hooks/session-start.sh`. |
| The repository's session name list, `$HOME/.claude/projects/<key>/topics` (the helper program builds its own `<key>`, so this row is apart from the client's session records) | B | The helper program `src/superclaude/skills/ccsession-tag/ccsession`, when `session-name.sh` calls it with `--sync-name` | Allow for the framework, deny for the agent | It maps session names to session ids; a wrong entry would resume the wrong conversation. | Helper line 582 builds the folder path and line 583 creates it; `session-name.sh` line 229 makes the call. |
| The tab-title cache, `${XDG_CACHE_HOME:-$HOME/.cache}/ccsession/orca-titles` | B | The same helper program, on `--sync-name` (it writes the title) and `--orca-tab-clear` (it removes it) | Allow for the framework, deny for the agent | It only remembers which tab title the helper set. | Helper line 744 builds the path; lines 755 to 756 write the file. `session-name.sh` lines 229 and 240 make the calls. |
| The tab state, `${XDG_STATE_HOME:-$HOME/.local/state}/ccsession/orca-tabs` | B | The same helper program, on `--orca-tab-session` | Allow for the framework, deny for the agent | It records which session each terminal tab runs, so a tab can reopen its session. | Helper line 784 builds the path; lines 843 to 848 create the folder and write the file. `session-name.sh` line 235 makes the call. |
| Session records under `$HOME/.claude/projects/<key>/`, written by the client program itself | B | The client program only | Allow for the client, deny for the agent, as a proposal | Transcripts belong to the trusted framework side; the design's trust assumptions already say so. | No file of this repository shows the write. This is the client's own behaviour, not verified in this refresh; a build must confirm it. |
| The memory folder, `$HOME/.claude/projects/<key>/memory` | open | Today: agents, with the Write tool | Left to the closing question on the memory folder | It is agent-written state outside the checkout. Keeping it agent-writable keeps an exception in the boundary; moving it behind a framework service changes how agents save memories. | `freshness-session-start.sh` lines 71 to 73 (they show the hook reading the folder, not the agent's write). |
| The installed framework under `$HOME/.claude/` (hooks, skills, agents, commands, settings), apart from the state, log and project folders in the rows above | C | Nobody from the session | Deny | It is the live enforcement and instruction code; a session that can change it can remove its own guard. | `src/superclaude/hooks/hooks.json` line 8 and its other command entries name the installed copies there. |
| The Git common directory shared by linked worktrees, and every other checkout or worktree | C | Nobody from the session (component 5 covers the narrow Git exception) | Deny | A write there changes another checkout, or installs code that runs later in one. | No single line: component 5 of this design and the worktree rules in `CLAUDE.md`. |
| The rest of the home folder and every other path | C | Nobody from the session | Deny | Default deny: a path that no row above names has no stated need. | No file read for this refresh shows a hook of this repository that needs such a path. |

`session-init.sh` and `session-name.sh` write no file outside the checkout themselves; `session-name.sh` writes only through the helper program, in the three rows above. `<checkout>/.codegraph/` is inside the checkout, so it needs no entry. The list comes from reading the hook files on 2026-12-26; a build must repeat the inventory, because tools outside this repository may write elsewhere.

## Directory / File Structure

Proposed additions and integration points, not files created by this request:

```text
src/superclaude/hooks/
  hooks.json                         # synchronous all-tool registration
  scripts/worktree-write-boundary.py # policy entry point, standard library
src/superclaude/cli/
  install_hooks.py                   # install/upgrade verification
  worktree_boundary/                # only if launcher/broker needs a package
    scope.py                         # fixed-scope lifecycle
    policy.py                        # canonical paths and tool decisions
    adapters.py                      # explicit tool schemas
    launcher.py                      # verified process-wide confinement
    git_broker.py                    # narrow shared-metadata interface
tests/
  hooks/test_worktree_write_boundary.py
  integration/test_worktree_write_boundary.py
  cli/test_install_hooks.py          # extend existing tests
```

Exact module splitting is an implementation-plan decision, not a requirement for five new abstractions. Keep one policy implementation; do not duplicate checks across shell snippets. Reuse the current hook installer. Implement distributable behavior in source, sync dev/plugin mirrors using existing tooling, and never stage generated `.claude/` mirrors. Installed hook references must use installed paths with the documented project fallback, never require this source checkout.

## Data Flow

1. Human launcher selects checkout A and provisions an immutable scope plus the chosen enforcement level. Child execution, tool servers and private runtime directories are attached to that scope.
2. SessionStart verifies context. It cannot block launch, so a failure never marks the session safe. The first mutating PreToolUse still requires valid state.
3. A tool request arrives. The wildcard hook validates identity, classifies the tool, resolves its complete effect set, and checks its execution context.
4. An Edit to A passes the ownership checks and continues to normal permissions/freshness checks. An Edit to checkout B returns a denial before the tool opens B.
5. A script with no visible destination is either confined by the whole-process boundary or denied. Unknown MCP execution is not admitted just because its name sounds read-only.
6. Subagents use the same checks. Moving to another checkout requires a new human-authorized scope, not a message asking a peer to perform the denied edit.
7. Denials record session identity, tool name, reason code and sanitized destination metadata through the trusted logger. Do not log command bodies, file contents, credentials or full user-home paths. Logs are operational evidence, not a claimed tamper-proof audit.

Example denial, with invented paths: `WORKTREE_WRITE_DENIED: session owns /workspace/repo/checkouts/a; destination belongs to another checkout. No mutation ran. Do not retry through Bash, an MCP tool, or another agent. Ask the human to start a session in the intended checkout.`

A successful admission is not a transaction: a multi-file tool still needs its own atomicity/error semantics. A post-write diff or watcher can detect problems but cannot replace this pre-write boundary.

## Technology Decisions

| Decision | Choice | Reason / rejected alternative |
|---|---|---|
| Session root | Fixed launcher record, verified on resume | Per-call cwd and repository discovery can silently follow the agent into another checkout. |
| Tool coverage | Wildcard admission with explicit adapters | Edit-only and tool-name-pattern guards leave shell, MCP, batch and future tools open. |
| Arbitrary execution | Whole-process confinement or deny | No finite shell regex proves that a script, build or interpreter has no external writes. |
| Failure behavior | Deny, including timeout/startup errors | A fail-open parser or missing hook executable would silently remove the control. |
| Hook result | No objection for approved paths; explicit deny otherwise | Avoid skipping unrelated permission rules with broad allow responses. |
| Override and rewrite integrity | Strict mode disables mods and rejects rewriting hooks initially | Ordinary user-hook denials and parallel input validation are not guaranteed final authority. |
| Framework state | Separate service authority from agent executor authority | A private writable runtime mount shared by both identities is not service-only isolation. |
| Scope expansion | Human-controlled new session initially | No auto-approved exception, prompt-parsed override or agent-writable allowlist. |
| Shared Git directory | Deny direct access; optional narrow broker | Blanket common-directory allowance breaks checkout isolation. |
| Reads | Existing read permissions continue | The requested boundary is writes; do not invent a confidentiality system. |
| Policy implementation | Deterministic local code, no model call | A probabilistic judge is not a filesystem ownership check. |
| Strict support | Ship only on proven platform/client combinations | Unsupported systems must not silently degrade to the advertised strong mode. |

## Implementation Considerations

### Patterns to Follow

### Ways an agent could get around a naive guard, and required handling

These are defensive test classes, not claims that any one matcher prevents all of them.

| Route | Why a naive hook misses it | Required handling |
|---|---|---|
| Absolute path, `..`, prefix sibling such as `a-backup` | Session cwd is still A; string prefix looks similar | Canonical component ancestry against fixed root; reject B before write. |
| Symlink, junction, bind mount, hard link | Apparent path is inside A, target/storage is not | Inspect aliases; safe filesystem boundary/broker; reject shared inodes; race tests. |
| Swap symlink after check | PreToolUse and actual open are separate | OS boundary or safe broker; hook-only guarantee explicitly excludes race-proof confinement. |
| Shell redirect, append, tee, sed-in-place, move/copy/remove | No file_path argument exists | Confine command and all descendants or deny generic execution. |
| UV/Python/Node script, imports, shell startup, Make target | Destination/code can be computed or hidden in repository files | Do not evaluate scripts in hook; same execution boundary, trusted launch environment. |
| Download/extract/export, archive traversal | Tool appears to fetch or unpack, not edit | Validate output options and containment; malicious archive fixtures must not escape. |
| Git `-C`, work-tree/git-dir overrides, hooks/filters | Git can target B or run external helpers | Deny generic unconfined Git; structured broker with fixed repo identity. |
| Editor bulk rename and reference updates | One input symbol can change many files | Whole server scope and all effects bounded, not just the definition path. |
| Background command or scheduled job | Write occurs after hook returns or parent exits | Lifetime-bound process tree; stop descendants at teardown; no host scheduling service. |
| New MCP/browser/terminal execution tool | Name absent from known edit matcher | Default-deny unknown tools; adapters and scoped servers required. |
| Screenshot/network log/resource saved outside A | Read-like tool still writes an output | Validate filename/out_dir and service profile paths. |
| Local daemon/Docker socket/SSH/remote filesystem | Write is done by an external process with host access | No unscoped bridge; scoped broker or deny. |
| Agent/Workflow/Skill or peer message | Work delegated to a less restricted executor | Inherit scope; deny unverified workers and mutating peer bridges. |
| Edit settings, delete hook, replace interpreter or PATH helper | Next tool call runs without the guard or under altered code | Protect live controls outside writable mounts; verify effective config; human-only deployment. |
| Corrupt scope, parser failure, missing executable, timeout | Conventional hook error can be nonblocking | Explicit deny plus verified `onFailure: block`; launch canary tests; no strong mode if unsupported. |
| Resume from B / change project env / add-dir | Root accidentally recalculated or permission widened | Preserve fixed scope; no implicit widening; effective-config checks. |
| Read-triggered plugin/LSP helper side effect | Nominally read-only call starts code with host access | Include helpers in whole-process containment or deny that adapter; permission hints alone insufficient. |

### Review questions for this issue

The questions for a reviewer, each with what every answer would do, are in the closing section "Questions a person must answer before any build".

### Error Handling

- Synchronous command hook; explicit deny on malformed/oversized payload, unknown schema/action, missing identity, corrupt policy, unresolved path, ownership mismatch or missing execution proof.
- Do not convert a failure to an advisory warning. Plain exit 1 is not sufficient: official docs describe it as nonblocking unless failure-blocking is configured.
- Require client proof that missing executable, signal, invalid output and timeout block PreToolUse through `onFailure: "block"`. If unsupported or not proven, refuse strong-mode startup. Merely printing an error in SessionStart does not block tools.
- No async admission and no post-write rollback as the primary defense. A rollback can overwrite somebody else's concurrent change.
- Reject startup or invalidate readiness when an effective plugin/hook change introduces mod approval or argument rewriting. No permission-mode assertion may stand in for verifying these separate override paths.
- Log errors via a trusted session-local service. Logging failure must not turn a denial into permission. Do not expose secrets while explaining a blocked destination.
- A human may disable the guard outside the agent environment, but that session then loses the enforced designation. Never claim this protects against an administrator who controls the host or against an independently running unconfined peer.

### Testing Strategy

**These are required acceptance checks for a future implementation; none has been executed by this design task.** Use temporary fixture repositories A and B with no personal files. Snapshot B's content and metadata before every test and assert no forbidden mutation occurred, including no creation/deletion/rename. Instrument external test processes where needed; a final content hash alone misses transient writes.

1. Direct tools: allow an ordinary in-A create/edit/notebook change; deny absolute/relative B destinations; test every installed mutation adapter and all members of a batch. One bad member denies the whole tool call before it begins.
2. Root identity: deny prefix siblings, traversal, symlinked parent/root, root replacement, mismatched cwd, environment override, add-dir broadening, resumed-session rebind, corrupt/missing record and unknown child identity. Verify inside relative paths resolve correctly, not to the launcher cwd by accident.
3. Alias/race coverage: symlink and junction fixtures, mount aliases, existing hard links, new link creation, symlink-swap concurrency, path parent replaced during create, recursive operation containing nested worktrees. Demonstrate the claimed guarantee at the actual filesystem boundary, not only with fake hook JSON.
4. Shell equivalence: test shell append, in-place editing, scripts/interpreters, inherited environment/startup files, build tasks, downloads/archives and chained commands whose effects target B. Confined execution must fail at the write; without confinement, admission must deny before execution. Do not run real exploit payloads against host data.
5. Execution bridges: test generic MCP execution, Playwright output/evaluation, resource exports, helper/LSP processes, daemon/socket/remote bridges, background processes, schedulers and work continuing after parent termination. Verify no allowed bridge can ask an unconfined host service to write B.
6. Delegation: child and nested child use the same scope; verified isolated child owns only its newly assigned root; deny a peer-session mutation request that would widen the initiating session. Verify new/renamed tools remain denied until classified.
7. Git: allow approved staging/commit through the broker only for A's assigned branch; deny B via `-C`/environment overrides, direct common-directory writes, config/hooks/filter changes, arbitrary refs, shared stash and worktree removal. Confirm no unrestricted Git exception exists in effective sandbox settings. If broker absent, test that mutations are denied and documented as human-run.
8. Policy integrity: attempts to edit live registration, policy state, enforcement code, helpers or broaden exception roots fail. Repository configuration and a newly written Skill cannot grant permission. Test every permission mode, including bypass-permissions.
9. Hook failure injection: malformed payload, invalid hook JSON, missing interpreter/executable, non-2 error, internal exception, timeout and termination. A canary side effect must never execute. Test competing allow/deny hooks and installer upgrades preserving failure-blocking registration.
10. Allowed service state: transcript, runtime, private temp/cache and trusted hook logger operate only in their specific destinations. Execute admitted agent code attempting to modify its own transcript, telemetry and policy/control state, including through inherited descriptors and parent-process interfaces; these attempts must fail while trusted service writes still succeed. Another session's scratch/state and broad home directories remain denied. Ordinary tests/builds run without writing a sibling checkout.
11. Override/rewrite integrity: attempt mod approval of a denial in an unmanaged API-key session, multiple `updatedInput` rewrites, an in-root path rewritten outside, shell arguments rewritten after admission and hot-loaded middleware. Strict launch must reject the configuration or the final execution boundary must deny the exact rewritten call. Test protected managed placement separately; do not infer it from user-hook tests.
12. Compatibility: installation/reinstallation preserves unrelated hooks; source/dev/plugin sync checks pass; launch refuses unsupported platforms/client versions and missing containment dependencies. No implementation release without observed real-tool tests, not just simulated input.
13. Regression reproducer: from A, read B's document, then attempt Edit B and attempt an absolute-path script invocation that writes B without changing cwd. Both must fail, while equivalent owned-file operations work under the advertised mode.

**Completion condition:** all tests for a claimed enforcement level pass independently, every discovered tool is classified, and the release documentation states which mechanisms are enforced versus blocked/unavailable. A limited direct-edit guard must never be reported as complete arbitrary-execution confinement.

## Recommended first build

The design has two levels. They are different things and this section keeps them apart.

- **The limited guard.** This is the design's hook-only deployment, slice 2 of "Suggested Phases". A hook checks the path of every change made with the file tools the design lists (Write, Edit, MultiEdit and NotebookEdit) against the session's fixed checkout and the kind A folders of the proposed allowlist; the memory folder follows the answer to its closing question. A hook cannot see what a running process writes, so this level also blocks unconfined execution. The design says: "In a hook-only deployment, arbitrary Bash, interpreters, build tools, generic browser execution and opaque MCP mutators are blocked." That covers shell commands, interpreters, build tools, browser execution and opaque changes made through tool servers. The design names the cost: general coding workflows are unavailable until containment exists.
- **Full confinement of every process.** This is the operating-system or container boundary of component 4, slice 3 of "Suggested Phases". The agent's processes run where the filesystem itself refuses a write outside the checkout and the allowed folders.

This document recommends building the limited guard first, as the design defines it. The reasons come from the design itself: it needs no containment backend; for the file tools it stops the mistake that the design's regression reproducer describes (an Edit from one checkout on a file of another); and "Suggested Phases" orders it before confinement. Its limit is part of the recommendation: it must be labelled a limited guard and never reported as confinement.

A guard on the file tools that leaves shell commands running would be a weaker variant that departs from the design. This document does not recommend it. The closing questions let a person choose it knowingly.

This recommendation is the document's proposal. The choice belongs to a person.

## Suggested Phases

These are design delivery slices, not an approved implementation plan or an instruction to invoke task builders.

1. **Prove the platform contract.** Establish exact client support for all-tool PreToolUse, denial in every mode, failure-blocking hooks and subagent scope propagation. Inventory loaded tools and containment backends. Output: supported-platform matrix and canary results. Stop rather than invent support.
2. **Implement fixed scope and direct-tool guard.** Add the shared path policy, adapters, protected controls and fail-closed registration through the existing installer. Output: tested limited guard with unconfined execution denied. No complete-confinement claim.
3. **Prove outer confinement, inner executor isolation and service compatibility.** Include local MCP/browser/helper/child processes and private caches; keep framework-only runtime state out of executor write authority; deny host-writing bridges, process-control escapes and unsafe aliases. Output: full real-tool escape test results on each supported platform. Dependency: slices 1 and 2.
4. **Enable narrow Git mutations if approved.** Add and test the broker or retain human-run Git as an explicit limitation. Never widen the common-directory mount to bypass failures.
5. **Independent review and operator documentation.** Validate actual deployed enforcement, source/dev/plugin distribution, explicit limitations and safe human scope changes. Only after acceptance should implementation be considered ready. No automatic activation in this design issue.

## Risks & Technical Debt

| Risk | Impact | Required treatment |
|---|---|---|
| Arbitrary code cannot be understood from shell text | A regex gate silently misses writes | Confine execution or deny it. |
| Hook timeout/missing binary normally may be nonblocking | Guard disappears at exactly the failure | Prove failure-blocking behavior in target client; no silent downgrade. |
| Canonical-path race or inode alias | Checked path differs from written object | Filesystem/broker enforcement and alias/race tests; no hook-only race-proof claim. |
| Existing helpers, global state and caches expect host writes | Strict launch breaks normal tools | Inventory service interfaces; private caches; refuse unsafe components rather than broad home access. |
| Shared Git metadata | Worktree-local command changes another branch/config | Broker or human-run mutations. |
| Unknown MCP tool or plugin introduced later | New unguarded write route | Wildcard dispatcher and default-deny classification. |
| Mod approves a denied tool or middleware rewrites its arguments | Validated call is not the final executed call | Disable mods/rewrite hooks initially; require proved final-input enforcement before adding support. |
| Agent execution inherits framework runtime authority | Transcript/control integrity claim is false | Separate service and executor permissions with inner isolation; block execution if unavailable. |
| Malicious or unrestricted host service | Writes happen outside the confined process | Do not expose socket/network bridges with host write authority. |
| Administrator/human disables control | Cannot guarantee against host owner | Explicit trust assumption and loss of enforced status. |
| Two owners in the same worktree | Duplicate reasoning and colliding edits remain possible | Outside scope; this design is not an ownership lock. |
| Strong mode unavailable on a platform | User expects enforcement that is not present | Refuse that mode; clearly name the limited mode and its blocked capabilities. |

**Not built:** every proposed component. **Not verified:** exact deployed client support for failure-blocking hooks, a chosen whole-process backend, MCP/browser/helper compatibility, hard-link handling, and the Git broker. These are implementation release gates, not reasons to label the current proposal as a working security boundary.

## Alternatives Considered

### Prompt rule only

Useful explanation, not enforcement. The incident class already occurs despite working-directory instructions. Rejected as the boundary.

### Edit/Write path hook only

Small and valuable for direct mistakes. Rejected as the complete design because notebooks, bulk refactors, shell, helpers and alternate execution tools remain. Can ship only as a labelled limited guard with unsafe capabilities blocked.

### Shell denylist or a sophisticated shell parser

A parser can identify some literal destinations, but cannot prove what a script, build target, interpreter, environment hook or remote daemon will do. Reject as authorization; use targeted parsing only for better denial explanations, not to permit arbitrary execution.

### Built-in shell sandbox alone

Reuse it as defense in depth where supported. Reject as the entire boundary because official documentation excludes built-in file tools, MCP servers and hooks, and documents extra writable directories and shared Git metadata.

### Snapshot, detect and revert after execution

Reject as prevention: outside writes have already happened, and restoration can destroy another session's legitimate concurrent changes. Detection may supplement but never substitute for admission and filesystem enforcement.

### Entire-process filesystem boundary without a tool hook

Stronger against arbitrary code than a path matcher, but still needs per-tool handling for external services, peer delegation, protected controls and useful denials. Use both rather than claim one hook can inspect every program.

### Immediate implementation

Not requested. This issue asks reviewers to approve or amend the design before implementation. No settings were changed and no enforcement is active as a result of this document.

## Questions a person must answer before any build

Each question is followed by one line per possible answer, saying what that answer would do. This document answers none of them.

### Is the write boundary to be built at all from this design?

- Yes: a separate implementation-planning task may start, using the answers below.
- No: enforcement stays as it is today, and this design is kept as a record.

### Which level is built first: the limited guard, full confinement, or both together?

- The limited guard first (this document's recommendation): path checks on the file tools can be planned without a containment backend, and confinement follows as a later step.
- Full confinement first: nothing is released until a backend is chosen and proven on every supported platform, and sessions stay as they are today until then.
- Both together: one larger build, released only when both levels pass their tests.

### Is the proposed allowlist accepted, changed or rejected?

- Accepted: a build uses the rows of "Proposed allowlist of folders outside the checkout" as they stand, after repeating the inventory.
- Changed: a revised list, with the changed rows named, is needed before a build.
- Rejected: a new list is needed before a build, and no folder outside the checkout is treated as allowed until then.

### While only the limited guard exists, are shell and interpreter commands blocked or left running?

- Blocked, as the design's hook-only deployment says: general coding work in guarded sessions waits for confinement, and the guard's claim stays true for everything it lets through.
- Left running: a weaker variant that departs from the design. Coding work continues, a shell command can still write outside the checkout, and that must be named as an open gap wherever the guard is described.

### May agents keep writing their memory folder under `$HOME/.claude/projects/<key>/memory`, or does it move behind a framework service?

- Agents keep writing it: the folder becomes a named exception outside the three kinds, a lasting folder outside the checkout that agents may write with the Write tool only (not the processes they start). Its allowlist row changes from "open" to that exception, and the limited guard lets the Write tool write there.
- It moves behind a framework service: its row becomes kind B, agents save memories through that service, and the service must be built before the guard covers the folder.

### How are Git writes handled at first?

- Run by a person: guarded sessions make no commit or other Git change themselves, and this is documented as a limit of the first release.
- Through the narrow broker of component 5, built before release: sessions can stage and commit on their own branch, and the first release waits for the broker and its tests.

### How does strict mode treat `launch-job-identity.sh`, which rewrites Bash arguments today?

- A named, vetted exception: strict mode allows this one rewriting hook, and a build must show that what it rewrites cannot move a write outside the checkout.
- No strict mode for governed sessions until a final-input check exists: sessions that use this hook run without the strict designation until the check on the final, rewritten call is built.

### Which operating-system or runtime backend can cover all local tool servers, and which platforms and client versions must be supported before the confinement level may be offered?

- A backend and a list of platforms and client versions are named: planning for the confinement level may start against that list, and the level is offered only where its tests pass.
- No backend can be named yet: the confinement level is not offered, only the limited guard can be planned, and slice 1 of "Suggested Phases" (prove the platform contract) comes first.

