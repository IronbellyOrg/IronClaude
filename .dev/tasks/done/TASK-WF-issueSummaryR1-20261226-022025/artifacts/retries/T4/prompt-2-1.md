b44785527d33c3b271a7d83959c25b75428b532f
Review one task for spec compliance.

Task brief: 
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

Start sha: b44785527d33c3b271a7d83959c25b75428b532f
Diff against the start snapshot: 
diff --git a/docs/designs/worktree-write-boundary.md b/docs/designs/worktree-write-boundary.md
index da1dd7253..89e97743d 100644
--- a/docs/designs/worktree-write-boundary.md
+++ b/docs/designs/worktree-write-boundary.md
@@ -12,7 +12,9 @@ This text started as the design of 2026-10-28 in issue 322 of IronbellyOrg/IronC
 ## In plain words
 
 Background: This is a design for a rule that keeps an agent's file changes inside the one checkout its session was started in. It is a proposal for a person to accept or reject. Nothing in it is built.
-What each answer does: The questions are in the closing questions section at the end of this file. Accepting the design allows a separate implementation-planning task to start; rejecting it leaves enforcement unchanged.
+
+What each answer does: The questions are in the section "Questions a person must answer before any build" at the end of this file, each with a line per possible answer. Accepting the design allows a separate implementation-planning task to start; rejecting it leaves enforcement unchanged.
+
 Risks: This is a document only. The risk is a later build that treats shared temporary folders or framework state as agent-writable, or that mistakes the existing guards for full protection.
 
 ## References
@@ -318,7 +320,7 @@ These are defensive test classes, not claims that any one matcher prevents all o
 
 ### Review questions for this issue
 
-Review the proposed contract, not an implementation: is blocking arbitrary execution without proven confinement the correct default; which OS/runtime backend can cover all local tool servers; and should the first release use human-run Git mutations until the narrow broker is ready? The recommendation is to keep those strict defaults rather than silently weaken the boundary.
+The questions for a reviewer, each with what every answer would do, are in the closing section "Questions a person must answer before any build".
 
 ### Error Handling
 
@@ -350,6 +352,19 @@ Review the proposed contract, not an implementation: is blocking arbitrary execu
 
 **Completion condition:** all tests for a claimed enforcement level pass independently, every discovered tool is classified, and the release documentation states which mechanisms are enforced versus blocked/unavailable. A limited direct-edit guard must never be reported as complete arbitrary-execution confinement.
 
+## Recommended first build
+
+The design has two levels. They are different things and this section keeps them apart.
+
+- **The limited guard.** This is the design's hook-only deployment, slice 2 of "Suggested Phases". A hook checks the path of every change made with the file tools the design lists (Write, Edit, MultiEdit and NotebookEdit) against the session's fixed checkout and the kind A folders of the proposed allowlist; the memory folder follows the answer to its closing question. A hook cannot see what a running process writes, so this level also blocks unconfined execution. The design says: "In a hook-only deployment, arbitrary Bash, interpreters, build tools, generic browser execution and opaque MCP mutators are blocked." That covers shell commands, interpreters, build tools, browser execution and opaque changes made through tool servers. The design names the cost: general coding workflows are unavailable until containment exists.
+- **Full confinement of every process.** This is the operating-system or container boundary of component 4, slice 3 of "Suggested Phases". The agent's processes run where the filesystem itself refuses a write outside the checkout and the allowed folders.
+
+This document recommends building the limited guard first, as the design defines it. The reasons come from the design itself: it needs no containment backend; for the file tools it stops the mistake that the design's regression reproducer describes (an Edit from one checkout on a file of another); and "Suggested Phases" orders it before confinement. Its limit is part of the recommendation: it must be labelled a limited guard and never reported as confinement.
+
+A guard on the file tools that leaves shell commands running would be a weaker variant that departs from the design. This document does not recommend it. The closing questions let a person choose it knowingly.
+
+This recommendation is the document's proposal. The choice belongs to a person.
+
 ## Suggested Phases
 
 These are design delivery slices, not an approved implementation plan or an instruction to invoke task builders.
@@ -409,3 +424,49 @@ Stronger against arbitrary code than a path matcher, but still needs per-tool ha
 
 Not requested. This issue asks reviewers to approve or amend the design before implementation. No settings were changed and no enforcement is active as a result of this document.
 
+## Questions a person must answer before any build
+
+Each question is followed by one line per possible answer, saying what that answer would do. This document answers none of them.
+
+### Is the write boundary to be built at all from this design?
+
+- Yes: a separate implementation-planning task may start, using the answers below.
+- No: enforcement stays as it is today, and this design is kept as a record.
+
+### Which level is built first: the limited guard, full confinement, or both together?
+
+- The limited guard first (this document's recommendation): path checks on the file tools can be planned without a containment backend, and confinement follows as a later step.
+- Full confinement first: nothing is released until a backend is chosen and proven on every supported platform, and sessions stay as they are today until then.
+- Both together: one larger build, released only when both levels pass their tests.
+
+### Is the proposed allowlist accepted, changed or rejected?
+
+- Accepted: a build uses the rows of "Proposed allowlist of folders outside the checkout" as they stand, after repeating the inventory.
+- Changed: a revised list, with the changed rows named, is needed before a build.
+- Rejected: a new list is needed before a build, and no folder outside the checkout is treated as allowed until then.
+
+### While only the limited guard exists, are shell and interpreter commands blocked or left running?
+
+- Blocked, as the design's hook-only deployment says: general coding work in guarded sessions waits for confinement, and the guard's claim stays true for everything it lets through.
+- Left running: a weaker variant that departs from the design. Coding work continues, a shell command can still write outside the checkout, and that must be named as an open gap wherever the guard is described.
+
+### May agents keep writing their memory folder under `$HOME/.claude/projects/<key>/memory`, or does it move behind a framework service?
+
+- Agents keep writing it: the folder becomes a named exception outside the three kinds, a lasting folder outside the checkout that agents may write with the Write tool only (not the processes they start). Its allowlist row changes from "open" to that exception, and the limited guard lets the Write tool write there.
+- It moves behind a framework service: its row becomes kind B, agents save memories through that service, and the service must be built before the guard covers the folder.
+
+### How are Git writes handled at first?
+
+- Run by a person: guarded sessions make no commit or other Git change themselves, and this is documented as a limit of the first release.
+- Through the narrow broker of component 5, built before release: sessions can stage and commit on their own branch, and the first release waits for the broker and its tests.
+
+### How does strict mode treat `launch-job-identity.sh`, which rewrites Bash arguments today?
+
+- A named, vetted exception: strict mode allows this one rewriting hook, and a build must show that what it rewrites cannot move a write outside the checkout.
+- No strict mode for governed sessions until a final-input check exists: sessions that use this hook run without the strict designation until the check on the final, rewritten call is built.
+
+### Which operating-system or runtime backend can cover all local tool servers, and which platforms and client versions must be supported before the confinement level may be offered?
+
+- A backend and a list of platforms and client versions are named: planning for the confinement level may start against that list, and the level is offered only where its tests pass.
+- No backend can be named yet: the confinement level is not offered, only the limited guard can be planned, and slice 1 of "Suggested Phases" (prove the platform contract) comes first.
+

New untracked file .dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-022025/artifacts/t4-final-checks.log (full contents):
# Task 4 final checks, run on the final file on 2026-12-26 (run again after the fix of review finding F1.1)
$ grep -ci serena docs/designs/worktree-write-boundary.md
0
$ bash /tmp/impl322/hookcheck.sh exist   (every name ending in .sh or .js in the file, against the known hook files)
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
$ grep -n '^## ' docs/designs/worktree-write-boundary.md
12:## In plain words
20:## References
79:## Executive Summary
87:## System Context
116:## Component Architecture
204:## Proposed allowlist of folders outside the checkout
238:## Directory / File Structure
262:## Data Flow
276:## Technology Decisions
293:## Implementation Considerations
355:## Recommended first build
368:## Suggested Phases
378:## Risks & Technical Debt
397:## Alternatives Considered
427:## Questions a person must answer before any build
$ grep -n '^### ' docs/designs/worktree-write-boundary.md | tail -n 8   (the questions of the last section)
431:### Is the write boundary to be built at all from this design?
436:### Which level is built first: the limited guard, full confinement, or both together?
442:### Is the proposed allowlist accepted, changed or rejected?
448:### While only the limited guard exists, are shell and interpreter commands blocked or left running?
453:### May agents keep writing their memory folder under `$HOME/.claude/projects/<key>/memory`, or does it move behind a framework service?
458:### How are Git writes handled at first?
463:### How does strict mode treat `launch-job-identity.sh`, which rewrites Bash arguments today?
468:### Which operating-system or runtime backend can cover all local tool servers, and which platforms and client versions must be supported before the confinement level may be offered?
$ grep -n 'Review questions' docs/designs/worktree-write-boundary.md
321:### Review questions for this issue
322-
323-The questions for a reviewer, each with what every answer would do, are in the closing section "Questions a person must answer before any build".
$ grep -n -i -w 'built\|tested\|enforced\|approved' docs/designs/worktree-write-boundary.md   (each hit read: none says the boundary is built, tested, enforced or approved)
7:**Status:** Proposed; refreshed on 2026-12-26 against the current repository; not implemented and not approved for a build
14:Background: This is a design for a rule that keeps an agent's file changes inside the one checkout its session was started in. It is a proposal for a person to accept or reject. Nothing in it is built.
72:- [Sandboxing](https://code.claude.com/docs/en/sandboxing): shell commands and descendants are covered, but built-in file tools, MCP servers, and hooks are outside the shell sandbox; default extra writable paths and Git common-
122:**Proposed record:** schema version, session identity, parent identity if any, canonical root, root device/inode where supported, worktree Git-directory identity, policy digest, explicitly excluded nested checkouts, private sc
139:- Strict mode initially runs with mods disabled and a frozen, verified inventory of other hooks. Managed placement can strengthen precedence, but is not a substitute for checking the effective runtime. If mods cannot be exclud
158:| Other MCP tools and future tools | Unknown schemas, generic HTTP, execution, export, plugin callbacks | Deny pending a tested adapter or trusted read-only classification. A write-looking-name matcher is insufficient. |
166:1. Parse the actual tool schema. Reject missing, ambiguous, NUL-containing or unsupported path forms. On Windows, drive-relative paths, UNC/device paths, junctions and alternate data streams need tested equivalents; strict mod
183:Built-in file adapters must deny framework-only destinations even though the trusted parent can write them. Trusted framework writes occur through fixed-purpose interfaces that do not accept agent-selected destinations or exec
187:The built-in shell sandbox is useful defense in depth but is NOT sufficient: official docs say file tools, MCP servers and hooks run outside it; it can grant additional directories and shared Git metadata. If used, require it 
189:In a hook-only deployment, arbitrary Bash, interpreters, build tools, generic browser execution and opaque MCP mutators are blocked. Initially expose reads through known non-executing tools and edits through tested path adapte
206:The owner asked for this list on issue 322 on 2026-11-06 with the words "Whitelist required for some dirs (like /tmp)". Every row below is a proposal that a person accepts, changes or rejects; nothing in this list is approved.
284:| Hook result | No objection for approved paths; explicit deny otherwise | Avoid skipping unrelated permission rules with broad allow responses. |
287:| Scope expansion | Human-controlled new session initially | No auto-approved exception, prompt-parsed override or agent-writable allowlist. |
333:- A human may disable the guard outside the agent environment, but that session then loses the enforced designation. Never claim this protects against an administrator who controls the host or against an independently running 
345:7. Git: allow approved staging/commit through the broker only for A's assigned branch; deny B via `-C`/environment overrides, direct common-directory writes, config/hooks/filter changes, arbitrary refs, shared stash and worktr
353:**Completion condition:** all tests for a claimed enforcement level pass independently, every discovered tool is classified, and the release documentation states which mechanisms are enforced versus blocked/unavailable. A limi
370:These are design delivery slices, not an approved implementation plan or an instruction to invoke task builders.
373:2. **Implement fixed scope and direct-tool guard.** Add the shared path policy, adapters, protected controls and fail-closed registration through the existing installer. Output: tested limited guard with unconfined execution d
375:4. **Enable narrow Git mutations if approved.** Add and test the broker or retain human-run Git as an explicit limitation. Never widen the common-directory mount to bypass failures.
391:| Administrator/human disables control | Cannot guarantee against host owner | Explicit trust assumption and loss of enforced status. |
395:**Not built:** every proposed component. **Not verified:** exact deployed client support for failure-blocking hooks, a chosen whole-process backend, MCP/browser/helper compatibility, hard-link handling, and the Git broker. The
411:### Built-in shell sandbox alone
413:Reuse it as defense in depth where supported. Reject as the entire boundary because official documentation excludes built-in file tools, MCP servers and hooks, and documents extra writable directories and shared Git metadata.
431:### Is the write boundary to be built at all from this design?
436:### Which level is built first: the limited guard, full confinement, or both together?
456:- It moves behind a framework service: its row becomes kind B, agents save memories through that service, and the service must be built before the guard covers the folder.
461:- Through the narrow broker of component 5, built before release: sessions can stage and commit on their own branch, and the first release waits for the broker and its tests.
466:- No strict mode for governed sessions until a final-input check exists: sessions that use this hook run without the strict designation until the check on the final, rewritten call is built.
$ git status --short
?? .dev/decisions/
?? .dev/issues/322/
?? .dev/reflect/final-issueSummaryR1-20261226022025/
?? .dev/reflect/pre-issueSummary-20261226005527/
?? .dev/reflect/pre-issueSummaryR1-20261226013235/
?? .dev/reflect/rereview-issueSummaryR1-20261226021328-r3/
?? .dev/tasks/archive/TASK-WF-issueSummary-20261226-005136/
?? .dev/tasks/archive/TASK-WF-issueSummaryR1-20261226-012726/
?? .dev/tasks/archive/TASK-WF-issueSummaryR1-20261226-021328/
?? .dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-022025/
?? docs/designs/worktree-write-boundary.md
?? docs/memory/reflect/deviation-patterns-issue-322.md

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/docs/designs/worktree-write-boundary.md b/docs/designs/worktree-write-boundary.md
index 21aad395c..89e97743d 100644
--- a/docs/designs/worktree-write-boundary.md
+++ b/docs/designs/worktree-write-boundary.md
@@ -452,7 +452,7 @@ Each question is followed by one line per possible answer, saying what that answ
 
 ### May agents keep writing their memory folder under `$HOME/.claude/projects/<key>/memory`, or does it move behind a framework service?
 
-- Agents keep writing it: the allowlist gains one agent-writable folder outside the checkout, and its row changes from "open" to kind A with that reason.
+- Agents keep writing it: the folder becomes a named exception outside the three kinds, a lasting folder outside the checkout that agents may write with the Write tool only (not the processes they start). Its allowlist row changes from "open" to that exception, and the limited guard lets the Write tool write there.
 - It moves behind a framework service: its row becomes kind B, agents save memories through that service, and the service must be built before the guard covers the folder.
 
 ### How are Git writes handled at first?

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=T4.AC1 at=docs/designs/worktree-write-boundary.md:455 anchor=docs/designs/worktree-write-boundary.md:210 chk=n,y,n,n family=allowlist-kind-mismatch fix=Say the memory folder row stays a named exception outside the three kinds, persistent and writable by agents with the Write tool only, instead of becoming kind A first=A1 origin=new: The answer line says a "yes" turns the row into kind A, but line 210 defines kind A as per-session temporary and cache folders that the agent and every process it starts may write. The memory folder is not per-session or temporary, and line 231 says agents write it today with the Write tool. A person answering "yes" would also be letting every process the agent starts write a folder that outlives the session, which the question does not ask.

Saved-probe re-check hit locations (may be empty): 
(saved probe re-run: no line assigns kind A to the memory folder; remaining hits of the probe search are docs/designs/worktree-write-boundary.md:208, :359, :455, :456, each read and found to fit the kind definitions)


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
