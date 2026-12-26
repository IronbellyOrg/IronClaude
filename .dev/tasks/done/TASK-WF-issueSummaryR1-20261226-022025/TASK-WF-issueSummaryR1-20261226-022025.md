---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummaryR1-20261226-022025
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Refresh the worktree write boundary design as one document (issue 322, regenerated plan)

Source: ./source.md
Goal: `docs/designs/worktree-write-boundary.md` holds the design of 2026-10-28 brought up to date with today's hooks and worktree rules, so a person can accept or reject it: the retired editing tool is gone from it, every hook it names exists, every registered hook is assessed, it holds a proposed list of folders outside the checkout, it says which protection level to build first without weakening the design's own limited guard, and it ends with the questions a person must answer before any build.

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

## Phase 1: The design exists as a file without the retired tool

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

## Phase 2: The evidence and the worktree rules match today's repository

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

## Phase 3: The design proposes which outside folders agents may write to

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

## Phase 4: A person can decide from the document

## Task 4: Add the first-build recommendation and the closing questions to docs/designs/worktree-write-boundary.md and record the final checks

Depends on: Task 3

Edit `docs/designs/worktree-write-boundary.md`.

Add a second-level section `## Recommended first build` directly before "Suggested Phases". It restates the design's two levels in plain words and keeps them as the design defines them:

- The limited guard (the design's hook-only deployment, slice 2 of "Suggested Phases"): path checks on the file tools the design lists (Write, Edit, MultiEdit and NotebookEdit) against the session's fixed checkout and the allowlist's kind A folders (the memory folder follows the answer to its closing question), and, because a hook cannot see what a process writes, a block on unconfined execution. The section quotes the design: "In a hook-only deployment, arbitrary Bash, interpreters, build tools, generic browser execution and opaque MCP mutators are blocked." It also states the cost the design names: general coding workflows are unavailable until containment exists.
- Full confinement of every process (the operating-system or container boundary of component 4, slice 3 of "Suggested Phases").

The section recommends building the limited guard first, as the design defines it, and gives the reasons from the design itself (it needs no containment backend, it stops the mistake the design's regression reproducer describes for file tools, and "Suggested Phases" orders it before confinement). It states the limit in the same paragraph: it must be labelled a limited guard and never reported as confinement. It says that a guard on the file tools that leaves shell commands running would be a weaker variant that departs from the design, that this document does not recommend it, and that the closing questions let a person choose it knowingly. It says the recommendation is the document's proposal and that the choice belongs to a person.

Replace the subsection "Review questions for this issue" with one sentence that points to the closing section.

Add a final second-level section, after "Alternatives Considered", titled `## Questions a person must answer before any build`. Each question is a third-level heading followed by one line per possible answer that says what that answer would do. Questions to include:

- Is the write boundary to be built at all from this design? (yes: a separate implementation-planning task may start; no: enforcement stays as it is today and the design is kept as a record.)
- Which level is built first: the limited guard, full confinement, or both together?
- Is the proposed allowlist accepted, changed or rejected? (Changed or rejected: a revised list is needed before a build.)
- While only the limited guard exists, are shell and interpreter commands blocked, as the design's hook-only deployment says (general coding work then waits for confinement), or left running as a weaker variant that departs from the design and is named as an open gap?
- May agents keep writing their memory folder under `$HOME/.claude/projects/<key>/memory`, or does it move behind a framework service?
- How are Git writes handled at first: run by a person, or through the narrow broker of component 5 built before release?
- How does strict mode treat `launch-job-identity.sh`, which rewrites Bash arguments today: a named, vetted exception, or no strict mode for governed sessions until a final-input check exists?
- Which operating-system or runtime backend can cover all local tool servers, and which platforms and client versions must be supported before the confinement level may be offered?

Update the `What each answer does:` line of `## In plain words` so it names this section by its title.

Acceptance criteria:
- `## Questions a person must answer before any build` is the last second-level section of the file, it holds the eight questions above, and each question is followed by at least two answer lines that each say what that answer would do.
- The last question names the backend that can cover all local tool servers as well as platforms and client versions.
- `## Recommended first build` names both levels and keeps them distinct; its limited guard lists Write, Edit, MultiEdit and NotebookEdit and says that unconfined execution (shell, interpreters, build tools, browser execution, opaque tool-server changes) is blocked, with the design's sentence quoted; it says general coding workflows are unavailable until containment exists; it recommends that limited guard first; it says the guard must not be reported as confinement; and it names the leave-shell-running variant as weaker and as a departure from the design.
- The file no longer has a subsection that asks review questions without answer lines.
- `./artifacts/t4-final-checks.log` holds the commands or searches and the output of these checks, all run on the final file: `grep -ci serena docs/designs/worktree-write-boundary.md` prints 0; every name ending in `.sh` or `.js` in the file is the file name of a known hook file (Constraints) and each source path exists; `grep -n '^## ' docs/designs/worktree-write-boundary.md` lists `## In plain words`, `## Proposed allowlist of folders outside the checkout`, `## Recommended first build` and, last, `## Questions a person must answer before any build`.
- The file contains no sentence that says the boundary is built, tested, enforced or approved.
- `git status --short` shows no changed or new path outside `docs/designs/worktree-write-boundary.md`, `docs/memory/` and `.dev/`.
