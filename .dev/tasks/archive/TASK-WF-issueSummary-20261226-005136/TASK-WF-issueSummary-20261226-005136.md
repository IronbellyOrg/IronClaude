---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261226-005136
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Refresh the worktree write boundary design as one document (issue 322)

Source: ./source.md
Goal: `docs/designs/worktree-write-boundary.md` holds the design of 2026-10-28 brought up to date with today's hooks and worktree rules, so a person can accept or reject it: the retired editing tool is gone from it, every hook it names exists, it holds a proposed list of folders outside the checkout, it says which protection level to build first, and it ends with the questions a person must answer before any build.

## Constraints

- Document only. The single delivery file is `docs/designs/worktree-write-boundary.md`. No file under `src/`, `tests/`, `.claude/`, `plugins/` or any settings file is changed, and no hook, installer, sandbox, Git broker or enforcement change is made.
- No implementation plan for the boundary is written. The design's "Suggested Phases" section stays a description of delivery slices and is labelled as not approved.
- The starting text is the `body` field of `.dev/issues/322/issue.json` (the design text of 2026-10-28 from issue 322). The issue itself is not edited and nothing is posted on GitHub.
- The word "Serena" appears nowhere in the delivery file, in any letter case. Where the history must be told, write "a retired editing tool (removed by pull request 329)".
- The delivery file names a hook script (a name ending in `.sh` or `.js`) only when that file exists in `src/superclaude/hooks/scripts/`. File names the design proposes for a future build are kept only inside the section "Directory / File Structure" and are labelled there as proposed and not existing.
- The folder list, the recommendation on what to build first and the closing questions are proposals for a person. The document decides nothing for the owner and claims no approval.
- The document never says the boundary is built, tested or enforced. No containment test was run, and the platform documentation links of 2026-10-28 were not checked again; the document says both.
- Evidence about hooks comes from reading the files in this checkout, not from the issue text or from an earlier summary.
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

Acceptance criteria:
- `docs/designs/worktree-write-boundary.md` exists and holds these second-level headings from the starting text: References, Executive Summary, System Context, Component Architecture, Directory / File Structure, Data Flow, Technology Decisions, Implementation Considerations, Suggested Phases, Risks & Technical Debt, Alternatives Considered.
- `grep -ci serena docs/designs/worktree-write-boundary.md` prints 0; the output is saved in `./artifacts/t1-serena.log`.
- The adapter inventory table still has the rows for Write / Edit / MultiEdit, NotebookEdit, Bash / PowerShell / Monitor, Browser/code execution, Read-like tools with output files, Git and filesystem tools exposed through MCP, Agent / Workflow / Skill, Parallel/batch dispatch wrappers, SendMessage / remote workers, and Other MCP tools and future tools.
- The first prose section after the header is `## In plain words` with the three labelled lines, and the header shows version 1.1, the date 2026-12-26 and a status that says not implemented.
- `git status --short` shows no changed or new path outside `docs/designs/worktree-write-boundary.md` and `.dev/`.

## Phase 2: The evidence and the worktree rules match today's repository

## Task 2: Rewrite the repository evidence, the hook-by-hook assessment and the Orca worktree alignment in docs/designs/worktree-write-boundary.md

Depends on: Task 1

Edit `docs/designs/worktree-write-boundary.md`. Read each file named below in this checkout before writing about it.

Replace the content of "Repository evidence inspected" with a refreshed list, dated 2026-12-26, that covers:

- `src/superclaude/hooks/hooks.json`: the freshness check before editing is registered for Edit and Write only; no registration matches every tool and none is a write boundary.
- `.claude/settings.json`: the project registration of the workspace-output guard matches Write and Edit and runs the installed copy of `reject-workspace-writes.sh`.
- `src/superclaude/hooks/scripts/reject-workspace-writes.sh`: it rejects one pattern (a skill workspace folder beside an installed skill), reads only `file_path` and allows a missing path.
- `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py` and `tests/cli/test_verify_sync_hooks.py`: kept as references for a future build, not work of this document.
- Where this file lives: `docs/designs/`, by the coordinator's decision for issue 322 (replaces the old bullet about `.dev/research/`).
- Negative evidence: no general boundary was found by reading the registrations and searching the hook scripts; this is a bounded search, not proof about every installed tool. `estimate-agent-guard.sh` already limits one specialist agent's Write calls to one output file, so the statement "no hook limits writes" is qualified with it.

Add a subsection `### Hooks that exist today and why each is or is not part of a write boundary` with one table row for each of the 22 files in `src/superclaude/hooks/scripts/`: `ask-format-check.sh`, `auggie-flag-clear.sh`, `block-bare-python.sh`, `block-detached-background.sh`, `codegraph-session-start.sh`, `estimate-agent-guard.sh`, `freshness-file-changed.sh`, `freshness-post-read.sh`, `freshness-pre-edit.sh`, `freshness-session-start.sh`, `freshness-subagent-start.sh`, `freshness-subagent-stop.sh`, `freshness-user-prompt.sh`, `launch-job-identity.sh`, `launch-level-guard.sh`, `launch-level-pre-push.sh`, `pragmatic-subagent.js`, `reject-workspace-writes.sh`, `require-orca-worktree-agent.sh`, `run-ledger-record.sh`, `sc-recommend-phase0.sh`, `worker-stop-guard.sh`. Columns: hook file; where it is registered (the event and matcher in `src/superclaude/hooks/hooks.json`, or the other place its own header names, or "not registered in hooks.json"); what it does in one sentence; "Part of a write boundary?" (no, or partly) with the reason. The four hooks the source names (`launch-level-guard.sh`, `launch-level-pre-push.sh`, `require-orca-worktree-agent.sh`, `worker-stop-guard.sh`) each get a reason that says what they check instead of write destinations.

Update the rest of the design where today's repository contradicts it:

- "Existing System": the guards today cover output placement, stale reads, launch-level limits for governed sessions, push checks, agent presence at worktree creation, detached background jobs and worker stopping; none binds a write to the session's checkout.
- "Integration Points" and component 2 (All-tool admission hook): `launch-job-identity.sh` rewrites the arguments of Bash calls in governed sessions today, so the sentence that other hooks only observe input no longer holds; the design says strict mode must either treat that hook as a named, vetted exception or stay unavailable for governed sessions, and leaves the choice to the closing questions.
- Component 1 (Fixed session scope), component 3 item 4 (Filesystem path policy) and the "Delegation" row: align with the Orca worktree rules in `CLAUDE.md` (section "Parallel Development with Git Worktrees"): project worktrees are created by Orca at its default location outside the main checkout, each with an agent, and a session does not create a worktree for itself; the location `.dev/worktrees/` is retired but checkouts there may still exist until merged; internal temporary checkouts made by tools and tests are a listed exception. The design names Orca's worktree creation as the natural place where a trusted launcher would record the fixed scope, and keeps the nested-checkout denial for old `.dev/worktrees/` checkouts. A worktree path is still not a permission boundary.
- "Official platform documentation checked on 2026-10-28": add one sentence that these pages were not checked again for this refresh.
- The "Evidence limit" paragraph: add that this refresh read source files only and ran no hook and no containment test.

Acceptance criteria:
- The hook table has exactly 22 rows, one per file listed above, and each row has a non-empty reason in the "Part of a write boundary?" column.
- Every name ending in `.sh` or `.js` that appears in `docs/designs/worktree-write-boundary.md` is a file in `src/superclaude/hooks/scripts/`; the list of names and the result of the existence check are saved in `./artifacts/t2-hooks-exist.log`.
- Each registration stated in the table matches `src/superclaude/hooks/hooks.json` (for example `freshness-pre-edit.sh` on PreToolUse with matcher `Edit|Write`, `worker-stop-guard.sh` on Stop), or the row says the hook is not registered there and names where its header says it runs.
- The design text mentions Orca's default worktree location outside the main checkout, the rule that every worktree is created with an agent, the retired `.dev/worktrees/` location and the temporary-checkout exception, and each of these statements agrees with `CLAUDE.md` lines 139 to 154.
- The design says that `launch-job-identity.sh` rewrites Bash arguments today and that strict mode has to account for it.
- `grep -ci serena docs/designs/worktree-write-boundary.md` still prints 0.
- `git status --short` shows no changed or new path outside `docs/designs/worktree-write-boundary.md` and `.dev/`.

## Phase 3: The design proposes which outside folders agents may write to

## Task 3: Add the proposed allowlist of folders outside the checkout to docs/designs/worktree-write-boundary.md

Depends on: Task 2

Edit `docs/designs/worktree-write-boundary.md`. Add a second-level section `## Proposed allowlist of folders outside the checkout` after "Component Architecture" and before "Directory / File Structure". Open it with two sentences: the owner asked for it on issue 322 on 2026-11-06 with the words "Whitelist required for some dirs (like /tmp)", and every row is a proposal that a person accepts, changes or rejects.

The section holds one table with the columns Folder, Kind, Who may write, Proposed answer, Reason. It uses three kinds and says so in a short list above the table: kind A, per-session temporary and cache folders (agent-writable); kind B, framework state (written only by the trusted framework's own hooks and services through fixed-purpose code, never by agent-chosen paths); kind C, everything else (denied).

Rows to include, each checked against the files named:

- The shared system temporary folder `/tmp` as a whole: kind C, with the reason that it is shared between sessions and users of the host (component 4 of the design already says not to reuse a shared writable `/tmp`).
- A private per-session folder under the system temporary folder (created for the session, for example with `mktemp -d`, and removed at its end): kind A.
- A private per-session cache folder for package and build tools, with shared caches readable but not writable: kind A.
- Temporary checkouts that tools and tests create and remove themselves (the exception list in `CLAUDE.md` lines 152 to 153): kind A when they sit inside the session's private temporary folder, otherwise kind C.
- `$HOME/.claude/state` including `worker-stop`, `ask-check` and `launch-level` under it (written by the freshness scripts, `auggie-flag-clear.sh`, `worker-stop-guard.sh`, `ask-format-check.sh` and `launch-job-identity.sh`): kind B.
- `$HOME/.claude/logs` (written by `freshness-pre-edit.sh`, `freshness-session-start.sh`, `freshness-user-prompt.sh` and `auggie-flag-clear.sh`): kind B.
- `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude` (written by `codegraph-session-start.sh` and `run-ledger-record.sh`): kind B.
- The temporary file `freshness-pre-edit.sh` creates with `mktemp` (line 47, fallback name under `/tmp`): kind B, with the note that a build would move it into framework state or a session folder.
- `$HOME/.claude/projects/<key>/` (session transcripts written by the client, and the memory folder that `freshness-session-start.sh` line 73 reads and that agents write with the Write tool today): transcripts kind B; the memory folder is listed as an open point for the closing questions because it is agent-written state outside the checkout.
- The installed framework under `$HOME/.claude/` (hooks, skills, agents, commands, settings): kind C, because it is live enforcement and instruction code.
- The Git common directory shared by linked worktrees, and every other checkout or worktree: kind C (component 5 of the design covers the narrow Git exception).
- The rest of the home folder and every other path: kind C.

Add one sentence under the table: `<checkout>/.codegraph/` is inside the checkout, so it needs no entry. Add one sentence that the list comes from reading the hook scripts on 2026-12-26 and that a build must repeat the inventory, because tools outside this repository may write elsewhere.

In component 4 of the design, where the text says not to reuse a shared writable `/tmp`, add a pointer to the new section.

Acceptance criteria:
- The section `## Proposed allowlist of folders outside the checkout` exists, and every table row has a folder, one of the three kinds, and a non-empty reason.
- The table has a row for `/tmp` as a whole and a separate row for a private per-session temporary folder, with different kinds.
- Each framework-state folder in the table matches a path written in the hook scripts: `grep -rn 'claude/state\|claude/logs\|XDG_STATE_HOME' src/superclaude/hooks/scripts/` output is saved in `./artifacts/t3-state-paths.log` and contains each kind B folder of the table.
- The section says in words that the list is a proposal for a person and that nothing in it is approved.
- Every name ending in `.sh` or `.js` in the file still exists in `src/superclaude/hooks/scripts/`, and `grep -ci serena docs/designs/worktree-write-boundary.md` still prints 0.
- `git status --short` shows no changed or new path outside `docs/designs/worktree-write-boundary.md` and `.dev/`.

## Phase 4: A person can decide from the document

## Task 4: Add the first-build recommendation and the closing questions to docs/designs/worktree-write-boundary.md and record the final checks

Depends on: Task 3

Edit `docs/designs/worktree-write-boundary.md`.

Add a second-level section `## Recommended first build` directly before "Suggested Phases". It restates the design's two levels in plain words: a limited direct-edit guard (a check on the file tools Write, Edit and NotebookEdit against the session's fixed checkout and the allowlist, which does not see what a shell command or another process writes) and full confinement of every process (the operating-system or container boundary of component 4). It recommends building the limited direct-edit guard first, gives the reasons from the design itself (it needs no containment backend, it stops the mistake the design's regression reproducer describes for file tools, and slices of "Suggested Phases" already order it before confinement), and states its limit in the same paragraph: it must be labelled a limited guard and never reported as confinement. It says the recommendation is the document's proposal and that the choice belongs to a person.

Replace the subsection "Review questions for this issue" with one sentence that points to the closing section.

Add a final second-level section, after "Alternatives Considered", titled `## Questions a person must answer before any build`. Each question is a third-level heading followed by one line per possible answer that says what that answer would do. Questions to include:

- Is the write boundary to be built at all from this design? (yes: a separate implementation-planning task may start; no: enforcement stays as it is today and the design is kept as a record.)
- Which level is built first: the limited direct-edit guard, full confinement, or both together?
- Is the proposed allowlist accepted, changed or rejected? (Changed or rejected: a revised list is needed before a build.)
- While only the limited guard exists, are shell and interpreter commands blocked, as the design's hook-only mode says, or left running and named as an open gap?
- May agents keep writing their memory folder under `$HOME/.claude/projects/<key>/memory`, or does it move behind a framework service?
- How are Git writes handled at first: run by a person, or through the narrow broker of component 5 built before release?
- How does strict mode treat `launch-job-identity.sh`, which rewrites Bash arguments today: a named, vetted exception, or no strict mode for governed sessions until a final-input check exists?
- Which platforms and client versions must be supported before the confinement level may be offered?

Update the `What each answer does:` line of `## In plain words` so it names this section by its title.

Acceptance criteria:
- `## Questions a person must answer before any build` is the last second-level section of the file, it holds the eight questions above, and each question is followed by at least two answer lines that each say what that answer would do.
- `## Recommended first build` names both levels, keeps them distinct, recommends the limited direct-edit guard first and says it must not be reported as confinement.
- The file no longer has a subsection that asks review questions without answer lines.
- `./artifacts/t4-final-checks.log` holds the commands and output of these checks, all run on the final file: `grep -ci serena docs/designs/worktree-write-boundary.md` prints 0; every name ending in `.sh` or `.js` in the file exists in `src/superclaude/hooks/scripts/`; `grep -n '^## ' docs/designs/worktree-write-boundary.md` lists `## In plain words`, `## Proposed allowlist of folders outside the checkout`, `## Recommended first build` and, last, `## Questions a person must answer before any build`.
- The file contains no sentence that says the boundary is built, tested, enforced or approved.
- `git status --short` shows no changed or new path outside `docs/designs/worktree-write-boundary.md` and `.dev/`.
