# Summary: #322 Design review: enforce a fixed worktree write boundary across tools and agents

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/322
- Type: feature
- Complexity: simple
- Effort estimate: 3 hours
- spec-route: design - The document-only refresh is medium and has explicit acceptance criteria in the coordinator's narrowed text.

## In plain words

Background: The scope is the coordinator's narrowed text in [the latest decision note](https://github.com/IronbellyOrg/IronClaude/issues/322#issuecomment-8055422050), not building the original proposal. Refresh the design of a rule that would stop agents writing outside their assigned checkout so a person can accept or reject it using today's evidence.

What each answer does: No answer is needed to start this document refresh. Afterward, accepting the proposed boundary permits a separate implementation-planning task; rejecting it leaves enforcement unchanged. Accepting the proposed outside-folder list keeps those specific exceptions in a later design; rejecting or changing it requires a revised list before a build. The refresh must state what each answer to its remaining questions would do; neither this claim nor the coordinator note supplies the owner's build approval.

Risks: There is no change to running code or settings. A misleading document could later cause a build to treat shared temporary folders or framework control state as agent-writable, or to mistake existing launch and push guards for full filesystem protection. Keep limited direct-edit checks distinct from confinement of every process.

<!-- estimate:begin -->
## Effort breakdown (worker estimate, not measured)

- p1 | review | 1 hours |  | Check current hook registrations, named scripts and Orca worktree rules for the design evidence update; distinguish existing guards from write confinement.
- p2 | docs | 1.5 hours |  | Refresh the issue's design text: remove Serena, update evidence and worktree rules, propose allowed temporary and cache folders separately from trusted framework state, recommend the first enforcement level, and explain the remaining human choices.
- p3 | review | 0.5 hours |  | Check the refreshed design against the stated completion conditions and preserve the distinction between a limited direct-edit guard and full process confinement; no code, settings, implementation plan or live containment tests are included.
- Total: 3 hours

- Estimate basis: no predicted paths; agent copy: project, identical to a vetted copy
<!-- estimate:end -->

## What the issue asks for

Refresh the design text in the issue, using current hook registrations, script behavior and worktree rules. Remove retired-tool references, propose a reasoned list of allowed outside folders, distinguish agent scratch/cache from trusted framework state, and recommend which level of protection should be built first. Finish with questions a person can decide, including the consequences of each answer. Do not write a hook, installer, sandbox, Git broker, settings change, enforcement change or implementation plan.

Acceptance criteria, quoted from the coordinator's narrowed scope. These are requirements for the document, not instructions to implement its proposed mechanisms.

**Task items:**

> 1. Remove every Serena row and reference. Serena was retired by pull request 329.
> 2. Re-check the "Repository evidence inspected" section against the hooks that exist today in `src/superclaude/hooks/hooks.json` and `src/superclaude/hooks/scripts/` (for example `launch-level-guard.sh`, `launch-level-pre-push.sh`, `require-orca-worktree-agent.sh`, `worker-stop-guard.sh`), and say for each one why it is or is not part of a write boundary.
> 3. Add a proposed allowlist of folders outside the checkout that agents may write to. Start from `/tmp` and separate three kinds: per-session temporary and cache folders, framework state (for example the freshness hook's state and logs), and everything else (denied).
> 4. Align the design with the Orca worktree rules in `CLAUDE.md` (worktrees are created by Orca at its default location).
> 5. Keep the design's own distinction between a limited direct-edit guard and full confinement of every process, and say which of the two the refreshed design recommends building first.

**Done-when items:**

> - The design text in this issue no longer mentions Serena.
> - The design holds an allowlist section with each folder, its kind and the reason.
> - Every hook named in the design exists in the repository today.
> - A closing section lists the questions a person must answer before any build, each with what every answer would do.

These quotations retain the original repository-relative paths because their exact wording is the acceptance criteria. The cheatsheet below resolves the relevant paths in this checkout. The original proposal's future filenames must not be presented as existing hooks.

The 6-hour estimate covers checking the evidence (2 hours), revising the design and folder list (3 hours), and checking the finished text against the quoted criteria (1 hour). This is one document-refresh area, with no security-code or data-migration change; over 4 and up to 16 hours is medium under the claim rubric. Earlier comments that size a cross-system implementation do not size this task.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| [Issue 322's original design](https://github.com/IronbellyOrg/IronClaude/issues/322) and [coordinator's narrowed scope](https://github.com/IronbellyOrg/IronClaude/issues/322#issuecomment-8055422050) | The document to refresh and the governing acceptance criteria. No checked-in destination for the refreshed design is specified by the narrowed task. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/hooks.json` | Distributed hook registrations. Freshness checks cover Edit/Write, not Serena; other guards cover selected tool calls, not every filesystem write. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.claude/settings.json` | Project-only registration of the installed workspace-output guard. Read as evidence, not a settings change target. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/reject-workspace-writes.sh` | One misplaced-workspace pattern, not ownership of a checkout. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/freshness-pre-edit.sh` | Recent-read checks; also shows counter, temporary and log destinations the proposed folder list must address. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/freshness-post-read.sh` | Writes shared read history and per-session counters. Framework state, not general agent scratch. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/freshness-session-start.sh` | Initializes state and trims read history, including adjacent temporary files. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/freshness-user-prompt.sh` | Updates turn counters, timestamps and reminders. Does not confer ownership of a destination. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/launch-level-guard.sh` | Restricts governed sessions' actions and selected control paths. Not full write confinement. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/launch-level-pre-push.sh` | Git push checks for governed jobs, including branch and ignored-file rules. Not a guard against local outside-checkout writes. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/launch-job-identity.sh` | Tracks governed shell jobs and rewrites Bash arguments. The proposed strict-mode design must account for this existing rewriting hook. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` | Checks agent presence in recognized Orca worktree-create commands, not write destinations. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/worker-stop-guard.sh` | Can delay stopping in enforce mode; defaults to logging and has its own state/log writes. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/block-detached-background.sh` | Covers a recognized detached-job pattern, not process confinement. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/estimate-agent-guard.sh` | Specialist restriction to the estimator's exact output file. Qualifies any blanket statement that there are no path-limiting hooks. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/codegraph-session-start.sh` | Creates a checkout-local index and a framework log outside the checkout. Another concrete service-write example for the design inventory. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/CLAUDE.md` | Current Orca location, agent-ownership and supervised-worker rules, plus explicit temporary-checkout exceptions. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/install_hooks.py` | Existing command-owned additive registration merge. Reference only; installer work is excluded. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/cli/test_install_hooks.py` | Existing installer and registration checks, for a future build, not tests to extend now. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/cli/test_verify_sync_hooks.py` | Existing source/mirror checks that modify real files. Do not run during a read-only evidence pass. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/README.md` | Development-output placement conventions; not permission to rewrite unrelated documents. |

## Analysis

- [Current hooks and their limits](/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/322/analysis/analyze-hooks.md): static codebase pass following the installed analysis command, with no depth flag. Covers writes, pushes, worktrees, current state writers and the absence of a general boundary in the inspected source.
- [Accuracy check](/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/322/accuracy-check.md): out_of_date, with source lines and relevant merged changes.

No runtime containment tests, installed-client compatibility checks or outside documentation refresh ran. Codegraph's local status was fresh, but its MCP lookup tools and Augment search were not available to this worker, so the pass used Glob, Grep and Read. These limits do not block a document refresh; they forbid presenting the proposed boundary as proven or implemented.

<!-- sc:issue:criteria v1 issue=322 body_sha256=aa3156bd93338f5d46c2dd318737604abd0fe02a4a7a570f75280c7d8c8355f9 items=0 items_sha256=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 -->
<!-- /sc:issue:criteria -->

## Regeneration 1 (2026-12-26)

The first plan built from the text above (package `TASK-WF-issueSummary-20261226-005136`) failed its review: `.dev/reflect/pre-issueSummary-20261226005527/REPORT.md`, verdict FAIL, 4 blocking findings, 3 medium, 1 note. This plan replaces it. Coordinator decisions for issue 322 that the first plan already used still hold: the refreshed design is delivered as one file, `docs/designs/worktree-write-boundary.md`, starting from the design text in the issue body; "the design text in this issue" reads "the design file"; no new unit test.

### Blocking findings the new plan must fix

- Finding 1. The recommended first build was weaker than the design's own limited guard. The design's limited guard (hook-only deployment) also blocks unconfined execution: "In a hook-only deployment, arbitrary Bash, interpreters, build tools, generic browser execution and opaque MCP mutators are blocked." and its second delivery slice is a "tested limited guard with unconfined execution denied". The new plan must restate the limited guard with that rule and with the file tools the design lists (Write, Edit, MultiEdit, NotebookEdit), must say that leaving shell commands running would be a weaker variant that departs from the design, and its acceptance check must require those statements.
- Finding 2. One acceptance check could not pass: it required the output of one search for state, log and XDG paths to contain every framework-state row, although two such rows (a temporary file made with `mktemp`, and the session transcripts written by the client) cannot appear in that output. The new plan must name, per framework-state row, evidence that exists, and must give the agent-written memory folder its own row marked as an open point.
- Finding 3. The plan told the worker to write that `launch-level-guard.sh` does not check write destinations. For governed sessions it reads the target path of the Edit, Write and NotebookEdit tools and refuses selected control paths (the script's branch for those three tools and its protected-path match). The new plan must have that row say "partly" with this limit (governed sessions only, selected control paths only), and must qualify the sentence "no hook limits writes" with it.
- Finding 7. Three hooks registered in `src/superclaude/hooks/hooks.json` live outside `src/superclaude/hooks/scripts/` and got no assessment: `session-init.sh` (source `src/superclaude/scripts/session-init.sh`), `session-start.sh` and `session-name.sh` (source `src/superclaude/skills/ccsession-tag/hooks/`). The new plan must assess every hook file registered in `hooks.json` as well as every file in the hook script folder, must let the design name those three files, and must have the folder section cover what they write.

### Text the new plan must not repeat (Medium findings)

- Finding 4. The plan named a design sentence that does not exist ("the sentence that other hooks only observe input"). The design's text on this point is the paragraph under component 2 that says "Initially reject any other hook/mod/tool middleware permitted to rewrite tool arguments; vetted non-rewriting hooks such as freshness checks may coexist."
- Finding 5. The plan dropped one open design question: "which OS/runtime backend can cover all local tool servers". The closing questions must keep it.
- Finding 8. A record gap of the review, not of the plan: three limits of this source (no owner build approval is supplied; no live containment tests; `tests/cli/test_verify_sync_hooks.py` is not run during evidence gathering) must stay visible as plan constraints.

## Revision 1

- Replaces package: TASK-WF-issueSummaryR1-20261226-012726 (archived under .dev/tasks/archive/TASK-WF-issueSummaryR1-20261226-012726/)
- Review report: .dev/reflect/pre-issueSummaryR1-20261226013235/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issueSummaryR1-20261226-021328 (archived under .dev/tasks/archive/TASK-WF-issueSummaryR1-20261226-021328/)
- Review report: .dev/reflect/rereview-issueSummaryR1-20261226021328-r3/review-3.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
