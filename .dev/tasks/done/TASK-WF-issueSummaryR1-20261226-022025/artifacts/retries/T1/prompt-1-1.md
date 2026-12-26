6062efc5df8bcd914ba3ad65d358d46b41a714dc
Review one task for spec compliance.

Task brief: 
## Task 1: Create docs/designs/worktree-write-boundary.md from the issue's design text and remove the retired editing tool

Create `docs/designs/worktree-write-boundary.md`. Its starting content is the `body` field of `.dev/issues/322/issue.json`, copied whole (title "Architecture Proposal: Worktree Write Boundary" through the section "Alternatives Considered").

Then make only these changes:

- Header: set `**Version:**` to 1.1, `**Date:**` to 2026-12-26, and `**Status:**` to a line that says the design is proposed, refreshed on 2026-12-26 against the current repository, not implemented and not approved for a build. Under the header add one line that says the text started as the design of 2026-10-28 in issue 322 of IronbellyOrg/IronClaude.
- Directly under the header block, before `## References`, add a section `## In plain words` with three labelled lines: `Background:` (what the design is and that nothing is built), `What each answer does:` (it points to the closing questions section added by Task 4 and says that accepting the design allows a separate implementation-planning task while rejecting it leaves enforcement unchanged) and `Risks:` (a document only; the risk is a later build that treats shared temporary folders or framework state as agent-writable, or mistakes existing guards for full protection).
- In "Repository evidence inspected", reword the `hooks.json` bullet so it no longer names the retired tool (Task 2 rewrites this section in full; this task only removes the name).
- In the table "Minimum adapter inventory", delete the three rows whose first cell starts with the retired tool's name (single-file edits, bulk/refactoring, memory and project services). Leave every other row as it is.
- Remove any other mention of the retired tool found by a case-insensitive search of the file.
- Leave the lead sentence of "Directory / File Structure" ("Proposed additions and integration points, not files created by this request") and the Executive Summary sentence that all new interfaces and file names are proposed in place.

Acceptance criteria:
- `docs/designs/worktree-write-boundary.md` exists and holds these second-level headings from the starting text: References, Executive Summary, System Context, Component Architecture, Directory / File Structure, Data Flow, Technology Decisions, Implementation Considerations, Suggested Phases, Risks & Technical Debt, Alternatives Considered.
- `grep -ci serena docs/designs/worktree-write-boundary.md` prints 0; the output is saved in `./artifacts/t1-serena.log`.
- The adapter inventory table still has the rows for Write / Edit / MultiEdit, NotebookEdit, Bash / PowerShell / Monitor, Browser/code execution, Read-like tools with output files, Git and filesystem tools exposed through MCP, Agent / Workflow / Skill, Parallel/batch dispatch wrappers, SendMessage / remote workers, and Other MCP tools and future tools.
- The first prose section after the header is `## In plain words` with the three labelled lines, and the header shows version 1.1, the date 2026-12-26 and a status that says not implemented.
- The section "Directory / File Structure" still opens with the sentence that its entries are proposed additions and not files created by this request.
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

Start sha: 6062efc5df8bcd914ba3ad65d358d46b41a714dc
Diff against the start snapshot: 
diff --git a/docs/designs/worktree-write-boundary.md b/docs/designs/worktree-write-boundary.md
new file mode 100644
index 000000000..018a019da
--- /dev/null
+++ b/docs/designs/worktree-write-boundary.md
@@ -0,0 +1,340 @@
+# Architecture Proposal: Worktree Write Boundary
+
+> Design for review, not an implementation or an implementation task file.
+> Structure: `~/.claude/templates/workflow/06_architecture_proposal_template.md`.
+
+**Version:** 1.1
+**Status:** Proposed; refreshed on 2026-12-26 against the current repository; not implemented and not approved for a build
+**Date:** 2026-12-26
+
+This text started as the design of 2026-10-28 in issue 322 of IronbellyOrg/IronClaude.
+
+## In plain words
+
+Background: This is a design for a rule that keeps an agent's file changes inside the one checkout its session was started in. It is a proposal for a person to accept or reject. Nothing in it is built.
+What each answer does: The questions are in the closing questions section at the end of this file. Accepting the design allows a separate implementation-planning task to start; rejecting it leaves enforcement unchanged.
+Risks: This is a document only. The risk is a later build that treats shared temporary folders or framework state as agent-writable, or that mistakes the existing guards for full protection.
+
+## References
+
+### Repository evidence inspected
+
+- `src/superclaude/hooks/hooks.json`: the distributed edit hook covers Write and Edit; the entries it once held for a retired editing tool (removed by pull request 329) are gone. It does not register a worktree write boundary.
+- `.claude/settings.json`: the project workspace guard matches only Write and Edit.
+- `src/superclaude/hooks/scripts/reject-workspace-writes.sh`: rejects two output-location patterns, extracts only `file_path`, and explicitly allows missing paths. It is not a worktree guard.
+- `src/superclaude/hooks/scripts/freshness-pre-edit.sh`: checks whether a file was read recently, not whether this session owns its location. Its state and telemetry writes also demonstrate why trusted framework writes must be separated from agent writes.
+- `src/superclaude/cli/install_hooks.py`, `_merge_settings`: existing installer preserves unrelated registrations and merges framework registrations by command ownership. Extend that mechanism rather than inventing another settings installer.
+- `tests/cli/test_install_hooks.py`, `tests/cli/test_verify_sync_hooks.py`: existing installer and mirror checks to extend.
+- `.dev/README.md`: design and research notes belong under `.dev/research/`.
+- Negative evidence: a source search for sandbox/worktree-write-boundary terms and inspection of the registrations above did not find a general boundary. Auggie retrieval is unavailable in this session; no semantic-search completeness claim is made.
+
+### Official platform documentation checked on 2026-10-28
+
+- [Hooks reference](https://code.claude.com/docs/en/hooks): common input, PreToolUse, all-tool matchers, MCP names, SessionStart/SubagentStart limits, and blocking errors.
+- [Block when a hook fails](https://code.claude.com/docs/en/hooks#block-the-action-when-a-hook-fails): synchronous command hook `onFailure: "block"` covers hook failure and timeout. Support must be proved in the deployed CLI, not inferred from current documentation.
+- [Hooks guide](https://code.claude.com/docs/en/hooks-guide): denial applies in bypass-permissions mode, but a mod-approval exception exists in unmanaged/non-Team-login sessions; multiple input rewrites are not deterministically merged.
+- [Mod event ordering](https://code.claude.com/docs/en/plugins/mods/events): managed hooks precede mod tool-call handlers; other PreToolUse hooks run within engine behavior after mod middleware. Mods can alter events or answer them without forwarding to normal hooks.
+- [Sandboxing](https://code.claude.com/docs/en/sandboxing): shell commands and descendants are covered, but built-in file tools, MCP servers, and hooks are outside the shell sandbox; default extra writable paths and Git common-directory access also matter.
+- [Settings reference](https://code.claude.com/docs/en/settings-reference): write allowances, denials, additional directories, and shell sandbox escape settings.
+
+**Evidence limit:** no containment mechanism or new hook has been run for this proposal. All new interfaces and file names below are proposed, not existing product capabilities. Official documentation is newer than some installed clients; the exact minimum supported client version remains unverified and is a release gate.
+
+## Executive Summary
+
+**An agent may read outside its assigned worktree, but may not create, change, delete, rename, or cause another process to modify files outside it.** This includes reaching a second checkout through an absolute path while the session itself remains in its original directory. A worktree is a checkout, not a filesystem permission boundary.
+
+Propose a synchronous, all-tool PreToolUse guard tied to a fixed session scope. It rejects out-of-scope paths, unknown write-capable tools, and unconfined execution. It never treats a prompt, `cd`, an environment variable, or an agent-written approval file as permission to change the boundary. Denials explain the scope and direct the agent to request a human-controlled scope change rather than retry through another tool.
+
+**A hook alone cannot make arbitrary shell code safe.** Therefore the enforceable design combines the hook with filesystem confinement: an outer boundary for the application and helpers, plus an inner executor boundary that keeps arbitrary agent code away from framework-only state. Without proven confinement, arbitrary shell/interpreter/browser execution and opaque mutators are denied, not guessed safe. A hook-only deployment can block direct editing mistakes, but must be labelled a limited guard and must not claim complete worktree confinement. No implementation is included here.
+
+## System Context
+
+### Existing System
+
+The inspected guards address output placement and stale reads. Neither binds the destination to the session's assigned checkout. An absolute Edit to another checkout can pass freshness checks once that file has been read. A shell command can also run a script in another checkout without changing the session's working directory. Both routes must be stopped before a write occurs.
+
+### Scope and trust assumptions
+
+- Protect against mistaken or instruction-driven agents, including attempts to work around a denial through another tool. Include subagents and child processes.
+- The human/administrator and the outer launcher are trusted. The model, repository contents, scripts it edits, tool descriptions, and new MCP tools are not policy authorities.
+- Reads outside the checkout remain permitted by this design, subject to existing read permissions. Confidentiality and network publication permissions are separate policies.
+- The agent cannot be given an unrestricted host shell, a privileged daemon socket, or writable enforcement code and simultaneously be promised confinement. Same-user host processes are not isolated merely by a mode-0700 directory.
+- Agent scratch/cache and framework-only state are different permission classes. Agent execution may write only the owned checkout and private agent scratch/cache. Transcripts, policy records and telemetry belong to the trusted framework service and are inaccessible for writes from agent-controlled executors. A session-private mount alone does not create this distinction. Sibling sessions' state is never included.
+- The original duplicate-decision problem also needs ownership coordination. This issue prevents out-of-worktree writes; it does not stop two sessions assigned the same worktree from duplicating reasoning, and does not implement a session-ownership registry.
+- No changes to existing application code, settings, or other checkouts are authorized by this design request. All examples use invented fixture paths.
+
+### Integration Points
+
+| Integration | Proposed behavior |
+|---|---|
+| Existing hook installer | Add the guard without replacing unrelated hooks; preserve failure-blocking settings and test installed registrations. |
+| Protected hook registration and effective plugin inventory | Match every tool, including MCP names and future tool names. Strict mode disables mods and rejects unapproved argument-rewriting hooks. A global user hook alone is not an unoverrideable gate; managed-hook precedence and runtime compatibility require proof. |
+| SessionStart and resume | Verify a fixed scope record; context injection is informational because SessionStart cannot block launch. PreToolUse enforces absence or mismatch. |
+| Delegation | Same-scope children inherit scope; isolated worktree children require a separately established scope from the trusted launcher. |
+| File tools and MCP servers | Known adapters enumerate all affected paths; unclassified or unconfined mutators are denied. |
+| General shell and execution tools | Require verified whole-process confinement, not a regex saying the command looks read-only. |
+| Git | Worktree-local operations stay local; shared metadata writes require a narrow broker, never blanket permission to the common Git directory. |
+| Existing freshness guard | Keep its separate purpose. A recent Read never overrides a boundary denial. |
+
+## Component Architecture
+
+### 1. Fixed session scope
+
+**Responsibility:** bind a running session to one checkout before its first mutation. A trusted launcher resolves the initial Git top-level, worktree-specific Git directory and common Git directory, and records the canonical root and directory identity. Do not walk upward to the main checkout or interpret every Git worktree as writable. Non-Git sessions require an explicit directory selected by the human launcher.
+
+**Proposed record:** schema version, session identity, parent identity if any, canonical root, root device/inode where supported, worktree Git-directory identity, policy digest, explicitly excluded nested checkouts, private scratch/cache paths, approved service interfaces, and verified confinement status. Store it outside agent-writable mounts. The exact path is deployment-owned, not a repository config value.
+
+- The root is immutable for a session. Branch changes, a prompt containing a path, `cwd`, `CLAUDE_PROJECT_DIR`, `--add-dir`, environment changes and a Skill argument cannot enlarge it.
+- On resume or compaction, verify the existing record. Do not silently rebind to the new current directory. Missing record, root replacement, moved checkout or identity mismatch denies mutation until the human restarts/rebinds through the trusted launcher.
+- A child without a matching parent/scope record cannot mutate. SubagentStart supplies context only; PreToolUse and the execution boundary provide enforcement. A named remote worker is not assumed to inherit the scope.
+- Root selection and any exceptional write permission require human control outside the agent's tool channel. For initial delivery prefer a new correctly scoped session over dynamic exceptions. Natural-language permission is not parsed into a grant.
+
+### 2. All-tool admission hook
+
+**Responsibility:** synchronous PreToolUse dispatch for every tool. Register with `matcher: "*"`; configure the command hook with `onFailure: "block"`, no async, and a finite timeout. Use documented deny JSON or exit 2. On a safe in-scope action return no objection, not an unconditional allow that skips other permission checks. Unknown tool names default to deny until classified.
+
+**Proposed decision stages:** validate payload and scope; classify tool capability; resolve every affected resource; check protected paths and ownership; verify execution confinement where required; return no objection or deny. Malformed JSON, missing fields, unknown actions and adapter errors deny. Never expand `${...}` or execute shell text to discover its meaning.
+
+**Decision and argument integrity are launch gates, not assumptions:**
+
+- The official hooks guide documents a mod-approval exception when there are no managed settings and the active session is not using Team/Enterprise `/login` credentials. An API key or long-lived token is not that login. Do not describe every user/global hook denial as unoverrideable.
+- Strict mode initially runs with mods disabled and a frozen, verified inventory of other hooks. Managed placement can strengthen precedence, but is not a substitute for checking the effective runtime. If mods cannot be excluded or denial precedence cannot be proved, do not advertise the hook as an enforced admission gate. The outer filesystem boundary must still stand independently.
+- Matching PreToolUse hooks run in parallel. Documentation says multiple `updatedInput` rewrites are not merged and the chosen rewrite is not guaranteed. This guard emits no rewrites. Initially reject any other hook/mod/tool middleware permitted to rewrite tool arguments; vetted non-rewriting hooks such as freshness checks may coexist. Changing that inventory requires a trusted restart, not an agent edit.
+- Future support for rewriting requires a proven final-execution boundary that validates the exact tool name and complete arguments after every rewrite, immediately before dispatch. A second ordinary parallel PreToolUse hook is not that boundary. Check a digest only if the executor actually consumes the checked arguments; a digest recorded in a log is not enforcement.
+- Add canary tests for an original in-scope destination rewritten outside, original safe shell text rewritten into a mutation, mod approval of a denied call, and hot-loaded configuration. If any canary executes the forbidden effect, strict readiness fails.
+
+**Minimum adapter inventory (actual loaded names and schemas must be enumerated in implementation):**
+
+| Tool family | Inputs/effects that must be checked | Admission rule |
+|---|---|---|
+| Write / Edit / MultiEdit where present | `file_path`, all batch members | Every destination passes the path policy. Unknown batch shape denies. |
+| NotebookEdit | `notebook_path` | Same policy as text files, regardless of cell operation. |
+| Bash / PowerShell / Monitor or equivalent | Entire command, subprocesses, background flags, unsandboxed flags | General execution only inside the proven whole-process boundary. Deny explicit escape flags. Tool-name aliases do not change the rule. |
+| Browser/code execution | Playwright evaluate/run-code, screenshots, downloads, uploads, browser profile writes; GUI/terminal controllers | Confined execution and scoped output/profile directories required. Deny access to an unconfined host browser or terminal. |
+| Read-like tools with output files | Read/download resource tools, network-log export, report `filename`, `out_dir`, caches and auto-save | Check every optional destination. Read-only labels are not proof of no writes. Unverified side effects deny. |
+| Git and filesystem tools exposed through MCP | move/copy/remove, create/rename, chmod, worktree and repo-management calls | Inspect both endpoints, tree effects and metadata scope. Implicit or external writes require a trusted broker or confinement. |
+| Agent / Workflow / Skill | Child processes and indirect tools | Allow only verified scope-preserving execution. A skill's contents are instructions, not authority. Every nested tool call must still be covered. |
+| Parallel/batch dispatch wrappers | All nested tool names, arguments and destinations | If the harness exposes only a wrapper call, recursively validate every member before dispatch. Deny the wrapper if nested coverage is unavailable; one invalid member denies the entire batch. Do not assume the outer tool hook implies child hooks ran. |
+| SendMessage / remote workers | Execution requests to other sessions or host-side services | Deny mutating delegation through unrestricted peer messaging in strict mode. Permit only a scope-aware broker that cannot widen the originator's write scope. Free-text parsing is not enforcement. |
+| Other MCP tools and future tools | Unknown schemas, generic HTTP, execution, export, plugin callbacks | Deny pending a tested adapter or trusted read-only classification. A write-looking-name matcher is insufficient. |
+
+This inventory is a policy requirement, not a claim that every tool above is installed everywhere. Runtime tool-discovery must detect newly added tools and keep them denied until classified.
+
+### 3. Filesystem path policy
+
+**Responsibility:** a single reusable policy used by file adapters and brokers. Do not use a raw string-prefix test.
+
+1. Parse the actual tool schema. Reject missing, ambiguous, NUL-containing or unsupported path forms. On Windows, drive-relative paths, UNC/device paths, junctions and alternate data streams need tested equivalents; strict mode stays unavailable there until proven.
+2. Resolve relative paths against the tool executor's verified working directory. Independently confirm that executor still belongs to the fixed scope. A changed cwd cannot become a new scope.
+3. For existing paths, inspect the resolved object and every relevant ancestor. For new files, resolve the deepest existing parent and check the remaining components; reject unresolved links and ambiguous normalization. Use component-aware ancestry.
+4. Deny anything outside the owned root or inside a different nested Git checkout/worktree, including when the parent repository contains a `.dev/worktrees/` subtree. A read-allowed directory is not write-allowed.
+5. Deny direct writes to policy/hook installation, loaded configuration, executable search-path overrides, `.git` pointer and administrative data. Ordinary source changes to a future hook implementation are permitted only when those files are not the live enforcement code. Live updates require a human-controlled restart/deployment.
+6. Both ends of moves and renames must be owned. Reading a source outside and copying it into the checkout is subject to read policy; moving it would delete outside and is denied. Recursive operations must exclude all nested scopes and protected descendants.
+7. Do not treat `realpath` as a race-proof guarantee. Reject in-place modification of multiply linked regular files unless ownership of all aliases is established; handle symlink/junction/mount aliases explicitly. A hook cannot force another tool's open/rename to use the object it checked. Strong mode therefore requires a confined filesystem view or a broker that opens paths safely relative to trusted directory handles and cannot follow escape links.
+
+### 4. Execution boundary, not shell parsing
+
+**Responsibility:** make a path hidden inside a script no more powerful than a literal path in Edit.
+
+The mandatory strong-mode architecture has two permission layers:
+
+1. An outer OS/container boundary contains the Claude Code process, hooks, local tool servers and helpers. Other checkouts are read-only or not mounted, and protected control files and nested worktrees remain denied.
+2. Every agent-controlled executor, including shell descendants, arbitrary-code MCP servers and browser evaluation helpers, runs in an inner boundary with write access only to the owned checkout and private agent scratch/cache. Framework transcripts, telemetry, policy records and other service state are not writable or exposed through inherited writable descriptors. Use a separate execution identity and filesystem/process isolation, or an equivalently proven broker boundary. Prevent process-control interfaces, inherited handles and same-identity tracing from recovering the trusted parent's authority.
+
+Built-in file adapters must deny framework-only destinations even though the trusted parent can write them. Trusted framework writes occur through fixed-purpose interfaces that do not accept agent-selected destinations or executable payloads. Hooks and helper programs with service authority must be immutable and vetted; arbitrary repository-defined hooks cannot be put in that trusted class.
+
+If the deployed Claude Code/tool integration cannot establish the inner separation for an execution tool, block that tool. A single container shared by the CLI and its same-identity shell children is not proof of service-only access. Do not reuse a shared writable `/tmp`, shared home, package cache or host Git metadata as a broad exception. Seed read-only cache data or use private agent caches. Existing hard-link aliases must be separated or rejected at provisioning; mount pathname restrictions alone do not establish exclusive ownership of an inode.
+
+The built-in shell sandbox is useful defense in depth but is NOT sufficient: official docs say file tools, MCP servers and hooks run outside it; it can grant additional directories and shared Git metadata. If used, require it available, prohibit unsandboxed fallback and excluded-command escapes, and verify the effective merged configuration. Do not silently turn off enforcement to make a build run.
+
+In a hook-only deployment, arbitrary Bash, interpreters, build tools, generic browser execution and opaque MCP mutators are blocked. Initially expose reads through known non-executing tools and edits through tested path adapters. Any supposedly read-only shell broker must offer fixed structured operations implemented by trusted code, not execute agent-supplied commands. General coding workflows are unavailable until containment exists; this is an explicit tradeoff, not a security claim hidden behind command regexes.
+
+No host Docker/Podman socket, unrestricted SSH, host IPC service, writable helper executable, privilege escalation, scheduler service or `/proc` process-control interface may bypass this boundary. Network/local services capable of writing the host must be denied or scope-aware. A tool inside a container can still ask an outside daemon to write files; process containment alone does not confine that daemon.
+
+### 5. Narrow Git and framework service exceptions
+
+Linked Git worktrees share objects, refs, configuration and administrative data. Granting write access to the common Git directory would permit changing another checkout or installing a hook that writes later.
+
+- Strict default: direct common-directory writes and Git mutations requiring them are denied. This must not become a hidden allow rule just because Git fails.
+- For practical use, a trusted Git broker accepts a structured operation tied to the bound worktree, branch and allowed remote. It validates effective Git configuration and disables untrusted hooks, filters, helper programs and repository-driven execution. It may stage owned files and commit only the assigned branch, but never switch another checkout, alter global/shared config, remove worktrees, update arbitrary refs, or reuse the shared stash. Pushes remain separately authorized outward actions.
+- The broker must reject unsafe object paths/alternates and untrusted process environment. Shared-storage updates are narrow privileged operations, not permission for the agent to edit administrative files.
+- Until this broker is implemented and proven, require human-run Git mutations or an isolated repository rather than linked-worktree shared metadata. Feature completeness must not be claimed without this explicit limit.
+- Trusted framework hooks may write only their declared state/log destinations with session isolation. They must not interpret repository content as shell commands or accept arbitrary output paths. Native transcript/runtime writes use service-only destinations protected from agent executors by the inner boundary, not merely a separate mount shared with those executors. A telemetry service may accept a fixed record schema but not arbitrary file writes, code or destination paths.
+- Existing unsafe hook/MCP/config behavior blocks strong-mode readiness. Test and enumerate which components need controlled service writes before enabling, rather than assuming the outer wrapper makes trusted hooks harmless.
+
+## Directory / File Structure
+
+Proposed additions and integration points, not files created by this request:
+
+```text
+src/superclaude/hooks/
+  hooks.json                         # synchronous all-tool registration
+  scripts/worktree-write-boundary.py # policy entry point, standard library
+src/superclaude/cli/
+  install_hooks.py                   # install/upgrade verification
+  worktree_boundary/                # only if launcher/broker needs a package
+    scope.py                         # fixed-scope lifecycle
+    policy.py                        # canonical paths and tool decisions
+    adapters.py                      # explicit tool schemas
+    launcher.py                      # verified process-wide confinement
+    git_broker.py                    # narrow shared-metadata interface
+tests/
+  hooks/test_worktree_write_boundary.py
+  integration/test_worktree_write_boundary.py
+  cli/test_install_hooks.py          # extend existing tests
+```
+
+Exact module splitting is an implementation-plan decision, not a requirement for five new abstractions. Keep one policy implementation; do not duplicate checks across shell snippets. Reuse the current hook installer. Implement distributable behavior in source, sync dev/plugin mirrors using existing tooling, and never stage generated `.claude/` mirrors. Installed hook references must use installed paths with the documented project fallback, never require this source checkout.
+
+## Data Flow
+
+1. Human launcher selects checkout A and provisions an immutable scope plus the chosen enforcement level. Child execution, tool servers and private runtime directories are attached to that scope.
+2. SessionStart verifies context. It cannot block launch, so a failure never marks the session safe. The first mutating PreToolUse still requires valid state.
+3. A tool request arrives. The wildcard hook validates identity, classifies the tool, resolves its complete effect set, and checks its execution context.
+4. An Edit to A passes the ownership checks and continues to normal permissions/freshness checks. An Edit to checkout B returns a denial before the tool opens B.
+5. A script with no visible destination is either confined by the whole-process boundary or denied. Unknown MCP execution is not admitted just because its name sounds read-only.
+6. Subagents use the same checks. Moving to another checkout requires a new human-authorized scope, not a message asking a peer to perform the denied edit.
+7. Denials record session identity, tool name, reason code and sanitized destination metadata through the trusted logger. Do not log command bodies, file contents, credentials or full user-home paths. Logs are operational evidence, not a claimed tamper-proof audit.
+
+Example denial, with invented paths: `WORKTREE_WRITE_DENIED: session owns /workspace/repo/checkouts/a; destination belongs to another checkout. No mutation ran. Do not retry through Bash, an MCP tool, or another agent. Ask the human to start a session in the intended checkout.`
+
+A successful admission is not a transaction: a multi-file tool still needs its own atomicity/error semantics. A post-write diff or watcher can detect problems but cannot replace this pre-write boundary.
+
+## Technology Decisions
+
+| Decision | Choice | Reason / rejected alternative |
+|---|---|---|
+| Session root | Fixed launcher record, verified on resume | Per-call cwd and repository discovery can silently follow the agent into another checkout. |
+| Tool coverage | Wildcard admission with explicit adapters | Edit-only and tool-name-pattern guards leave shell, MCP, batch and future tools open. |
+| Arbitrary execution | Whole-process confinement or deny | No finite shell regex proves that a script, build or interpreter has no external writes. |
+| Failure behavior | Deny, including timeout/startup errors | A fail-open parser or missing hook executable would silently remove the control. |
+| Hook result | No objection for approved paths; explicit deny otherwise | Avoid skipping unrelated permission rules with broad allow responses. |
+| Override and rewrite integrity | Strict mode disables mods and rejects rewriting hooks initially | Ordinary user-hook denials and parallel input validation are not guaranteed final authority. |
+| Framework state | Separate service authority from agent executor authority | A private writable runtime mount shared by both identities is not service-only isolation. |
+| Scope expansion | Human-controlled new session initially | No auto-approved exception, prompt-parsed override or agent-writable allowlist. |
+| Shared Git directory | Deny direct access; optional narrow broker | Blanket common-directory allowance breaks checkout isolation. |
+| Reads | Existing read permissions continue | The requested boundary is writes; do not invent a confidentiality system. |
+| Policy implementation | Deterministic local code, no model call | A probabilistic judge is not a filesystem ownership check. |
+| Strict support | Ship only on proven platform/client combinations | Unsupported systems must not silently degrade to the advertised strong mode. |
+
+## Implementation Considerations
+
+### Patterns to Follow
+
+### Ways an agent could get around a naive guard, and required handling
+
+These are defensive test classes, not claims that any one matcher prevents all of them.
+
+| Route | Why a naive hook misses it | Required handling |
+|---|---|---|
+| Absolute path, `..`, prefix sibling such as `a-backup` | Session cwd is still A; string prefix looks similar | Canonical component ancestry against fixed root; reject B before write. |
+| Symlink, junction, bind mount, hard link | Apparent path is inside A, target/storage is not | Inspect aliases; safe filesystem boundary/broker; reject shared inodes; race tests. |
+| Swap symlink after check | PreToolUse and actual open are separate | OS boundary or safe broker; hook-only guarantee explicitly excludes race-proof confinement. |
+| Shell redirect, append, tee, sed-in-place, move/copy/remove | No file_path argument exists | Confine command and all descendants or deny generic execution. |
+| UV/Python/Node script, imports, shell startup, Make target | Destination/code can be computed or hidden in repository files | Do not evaluate scripts in hook; same execution boundary, trusted launch environment. |
+| Download/extract/export, archive traversal | Tool appears to fetch or unpack, not edit | Validate output options and containment; malicious archive fixtures must not escape. |
+| Git `-C`, work-tree/git-dir overrides, hooks/filters | Git can target B or run external helpers | Deny generic unconfined Git; structured broker with fixed repo identity. |
+| Editor bulk rename and reference updates | One input symbol can change many files | Whole server scope and all effects bounded, not just the definition path. |
+| Background command or scheduled job | Write occurs after hook returns or parent exits | Lifetime-bound process tree; stop descendants at teardown; no host scheduling service. |
+| New MCP/browser/terminal execution tool | Name absent from known edit matcher | Default-deny unknown tools; adapters and scoped servers required. |
+| Screenshot/network log/resource saved outside A | Read-like tool still writes an output | Validate filename/out_dir and service profile paths. |
+| Local daemon/Docker socket/SSH/remote filesystem | Write is done by an external process with host access | No unscoped bridge; scoped broker or deny. |
+| Agent/Workflow/Skill or peer message | Work delegated to a less restricted executor | Inherit scope; deny unverified workers and mutating peer bridges. |
+| Edit settings, delete hook, replace interpreter or PATH helper | Next tool call runs without the guard or under altered code | Protect live controls outside writable mounts; verify effective config; human-only deployment. |
+| Corrupt scope, parser failure, missing executable, timeout | Conventional hook error can be nonblocking | Explicit deny plus verified `onFailure: block`; launch canary tests; no strong mode if unsupported. |
+| Resume from B / change project env / add-dir | Root accidentally recalculated or permission widened | Preserve fixed scope; no implicit widening; effective-config checks. |
+| Read-triggered plugin/LSP helper side effect | Nominally read-only call starts code with host access | Include helpers in whole-process containment or deny that adapter; permission hints alone insufficient. |
+
+### Review questions for this issue
+
+Review the proposed contract, not an implementation: is blocking arbitrary execution without proven confinement the correct default; which OS/runtime backend can cover all local tool servers; and should the first release use human-run Git mutations until the narrow broker is ready? The recommendation is to keep those strict defaults rather than silently weaken the boundary.
+
+### Error Handling
+
+- Synchronous command hook; explicit deny on malformed/oversized payload, unknown schema/action, missing identity, corrupt policy, unresolved path, ownership mismatch or missing execution proof.
+- Do not convert a failure to an advisory warning. Plain exit 1 is not sufficient: official docs describe it as nonblocking unless failure-blocking is configured.
+- Require client proof that missing executable, signal, invalid output and timeout block PreToolUse through `onFailure: "block"`. If unsupported or not proven, refuse strong-mode startup. Merely printing an error in SessionStart does not block tools.
+- No async admission and no post-write rollback as the primary defense. A rollback can overwrite somebody else's concurrent change.
+- Reject startup or invalidate readiness when an effective plugin/hook change introduces mod approval or argument rewriting. No permission-mode assertion may stand in for verifying these separate override paths.
+- Log errors via a trusted session-local service. Logging failure must not turn a denial into permission. Do not expose secrets while explaining a blocked destination.
+- A human may disable the guard outside the agent environment, but that session then loses the enforced designation. Never claim this protects against an administrator who controls the host or against an independently running unconfined peer.
+
+### Testing Strategy
+
+**These are required acceptance checks for a future implementation; none has been executed by this design task.** Use temporary fixture repositories A and B with no personal files. Snapshot B's content and metadata before every test and assert no forbidden mutation occurred, including no creation/deletion/rename. Instrument external test processes where needed; a final content hash alone misses transient writes.
+
+1. Direct tools: allow an ordinary in-A create/edit/notebook change; deny absolute/relative B destinations; test every installed mutation adapter and all members of a batch. One bad member denies the whole tool call before it begins.
+2. Root identity: deny prefix siblings, traversal, symlinked parent/root, root replacement, mismatched cwd, environment override, add-dir broadening, resumed-session rebind, corrupt/missing record and unknown child identity. Verify inside relative paths resolve correctly, not to the launcher cwd by accident.
+3. Alias/race coverage: symlink and junction fixtures, mount aliases, existing hard links, new link creation, symlink-swap concurrency, path parent replaced during create, recursive operation containing nested worktrees. Demonstrate the claimed guarantee at the actual filesystem boundary, not only with fake hook JSON.
+4. Shell equivalence: test shell append, in-place editing, scripts/interpreters, inherited environment/startup files, build tasks, downloads/archives and chained commands whose effects target B. Confined execution must fail at the write; without confinement, admission must deny before execution. Do not run real exploit payloads against host data.
+5. Execution bridges: test generic MCP execution, Playwright output/evaluation, resource exports, helper/LSP processes, daemon/socket/remote bridges, background processes, schedulers and work continuing after parent termination. Verify no allowed bridge can ask an unconfined host service to write B.
+6. Delegation: child and nested child use the same scope; verified isolated child owns only its newly assigned root; deny a peer-session mutation request that would widen the initiating session. Verify new/renamed tools remain denied until classified.
+7. Git: allow approved staging/commit through the broker only for A's assigned branch; deny B via `-C`/environment overrides, direct common-directory writes, config/hooks/filter changes, arbitrary refs, shared stash and worktree removal. Confirm no unrestricted Git exception exists in effective sandbox settings. If broker absent, test that mutations are denied and documented as human-run.
+8. Policy integrity: attempts to edit live registration, policy state, enforcement code, helpers or broaden exception roots fail. Repository configuration and a newly written Skill cannot grant permission. Test every permission mode, including bypass-permissions.
+9. Hook failure injection: malformed payload, invalid hook JSON, missing interpreter/executable, non-2 error, internal exception, timeout and termination. A canary side effect must never execute. Test competing allow/deny hooks and installer upgrades preserving failure-blocking registration.
+10. Allowed service state: transcript, runtime, private temp/cache and trusted hook logger operate only in their specific destinations. Execute admitted agent code attempting to modify its own transcript, telemetry and policy/control state, including through inherited descriptors and parent-process interfaces; these attempts must fail while trusted service writes still succeed. Another session's scratch/state and broad home directories remain denied. Ordinary tests/builds run without writing a sibling checkout.
+11. Override/rewrite integrity: attempt mod approval of a denial in an unmanaged API-key session, multiple `updatedInput` rewrites, an in-root path rewritten outside, shell arguments rewritten after admission and hot-loaded middleware. Strict launch must reject the configuration or the final execution boundary must deny the exact rewritten call. Test protected managed placement separately; do not infer it from user-hook tests.
+12. Compatibility: installation/reinstallation preserves unrelated hooks; source/dev/plugin sync checks pass; launch refuses unsupported platforms/client versions and missing containment dependencies. No implementation release without observed real-tool tests, not just simulated input.
+13. Regression reproducer: from A, read B's document, then attempt Edit B and attempt an absolute-path script invocation that writes B without changing cwd. Both must fail, while equivalent owned-file operations work under the advertised mode.
+
+**Completion condition:** all tests for a claimed enforcement level pass independently, every discovered tool is classified, and the release documentation states which mechanisms are enforced versus blocked/unavailable. A limited direct-edit guard must never be reported as complete arbitrary-execution confinement.
+
+## Suggested Phases
+
+These are design delivery slices, not an approved implementation plan or an instruction to invoke task builders.
+
+1. **Prove the platform contract.** Establish exact client support for all-tool PreToolUse, denial in every mode, failure-blocking hooks and subagent scope propagation. Inventory loaded tools and containment backends. Output: supported-platform matrix and canary results. Stop rather than invent support.
+2. **Implement fixed scope and direct-tool guard.** Add the shared path policy, adapters, protected controls and fail-closed registration through the existing installer. Output: tested limited guard with unconfined execution denied. No complete-confinement claim.
+3. **Prove outer confinement, inner executor isolation and service compatibility.** Include local MCP/browser/helper/child processes and private caches; keep framework-only runtime state out of executor write authority; deny host-writing bridges, process-control escapes and unsafe aliases. Output: full real-tool escape test results on each supported platform. Dependency: slices 1 and 2.
+4. **Enable narrow Git mutations if approved.** Add and test the broker or retain human-run Git as an explicit limitation. Never widen the common-directory mount to bypass failures.
+5. **Independent review and operator documentation.** Validate actual deployed enforcement, source/dev/plugin distribution, explicit limitations and safe human scope changes. Only after acceptance should implementation be considered ready. No automatic activation in this design issue.
+
+## Risks & Technical Debt
+
+| Risk | Impact | Required treatment |
+|---|---|---|
+| Arbitrary code cannot be understood from shell text | A regex gate silently misses writes | Confine execution or deny it. |
+| Hook timeout/missing binary normally may be nonblocking | Guard disappears at exactly the failure | Prove failure-blocking behavior in target client; no silent downgrade. |
+| Canonical-path race or inode alias | Checked path differs from written object | Filesystem/broker enforcement and alias/race tests; no hook-only race-proof claim. |
+| Existing helpers, global state and caches expect host writes | Strict launch breaks normal tools | Inventory service interfaces; private caches; refuse unsafe components rather than broad home access. |
+| Shared Git metadata | Worktree-local command changes another branch/config | Broker or human-run mutations. |
+| Unknown MCP tool or plugin introduced later | New unguarded write route | Wildcard dispatcher and default-deny classification. |
+| Mod approves a denied tool or middleware rewrites its arguments | Validated call is not the final executed call | Disable mods/rewrite hooks initially; require proved final-input enforcement before adding support. |
+| Agent execution inherits framework runtime authority | Transcript/control integrity claim is false | Separate service and executor permissions with inner isolation; block execution if unavailable. |
+| Malicious or unrestricted host service | Writes happen outside the confined process | Do not expose socket/network bridges with host write authority. |
+| Administrator/human disables control | Cannot guarantee against host owner | Explicit trust assumption and loss of enforced status. |
+| Two owners in the same worktree | Duplicate reasoning and colliding edits remain possible | Outside scope; this design is not an ownership lock. |
+| Strong mode unavailable on a platform | User expects enforcement that is not present | Refuse that mode; clearly name the limited mode and its blocked capabilities. |
+
+**Not built:** every proposed component. **Not verified:** exact deployed client support for failure-blocking hooks, a chosen whole-process backend, MCP/browser/helper compatibility, hard-link handling, and the Git broker. These are implementation release gates, not reasons to label the current proposal as a working security boundary.
+
+## Alternatives Considered
+
+### Prompt rule only
+
+Useful explanation, not enforcement. The incident class already occurs despite working-directory instructions. Rejected as the boundary.
+
+### Edit/Write path hook only
+
+Small and valuable for direct mistakes. Rejected as the complete design because notebooks, bulk refactors, shell, helpers and alternate execution tools remain. Can ship only as a labelled limited guard with unsafe capabilities blocked.
+
+### Shell denylist or a sophisticated shell parser
+
+A parser can identify some literal destinations, but cannot prove what a script, build target, interpreter, environment hook or remote daemon will do. Reject as authorization; use targeted parsing only for better denial explanations, not to permit arbitrary execution.
+
+### Built-in shell sandbox alone
+
+Reuse it as defense in depth where supported. Reject as the entire boundary because official documentation excludes built-in file tools, MCP servers and hooks, and documents extra writable directories and shared Git metadata.
+
+### Snapshot, detect and revert after execution
+
+Reject as prevention: outside writes have already happened, and restoration can destroy another session's legitimate concurrent changes. Detection may supplement but never substitute for admission and filesystem enforcement.
+
+### Entire-process filesystem boundary without a tool hook
+
+Stronger against arbitrary code than a path matcher, but still needs per-tool handling for external services, peer delegation, protected controls and useful denials. Use both rather than claim one hook can inspect every program.
+
+### Immediate implementation
+
+Not requested. This issue asks reviewers to approve or amend the design before implementation. No settings were changed and no enforcement is active as a result of this document.
+

New untracked file .dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-022025/artifacts/t1-serena.log (full contents):
$ grep -ci serena docs/designs/worktree-write-boundary.md
0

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
