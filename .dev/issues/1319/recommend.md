# /sc:recommend output for #1319

- Recorded: 2026-12-13T03:12:00Z (re-claim; the routing guide at src/superclaude/core/HOW-WE-WORK.md was read again, and the commands `/sc:brainstorm`, `/sc:design`, `/sc:workflow` and `/sc:implement` were read again for their flags)
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1319. Type: feature. Complexity: complex. Summary: .dev/issues/1319/issue-summary.md. Suggested route (default row "Feature, complex" of the /sc:issue chains): /model claude-gw-tier1b; 1. /sc:brainstorm "Tasklist that fails its second review after a regeneration gets a surgical fix, not another regeneration @.dev/issues/1319/issue-summary.md" --depth deep --research deep --codebase --blind; 2. /sc:design <brainstorm dir>/merged-requirements.md --type <architecture|api|component|database> --format spec --output <brainstorm dir>/design-spec.md; 3. issue_criteria.py append --criteria .dev/issues/1319/criteria.md --to <brainstorm dir>/design-spec.md; 4. /sc:workflow <brainstorm dir>/design-spec.md --depth deep --handoff none; 5. /sc:implement <plan path>. The issue body's Fix approach is an agent's proposal, not an approved plan.

The block below is the skill's output, copied verbatim.

````text
Goal: Plan and implement GitHub issue 1319 (change how /sc:workflow remediates a failed tasklist review), a feature in an existing system whose requirements the owner has already confirmed.

Level: 3 (follow a checked implementation plan) - guide section 3.2, row `feature-existing`

Changes files: yes. Steps 1 and 2 write brainstorm and design artifacts under .dev/brainstorms/<timestamp>-<name>/; step 4 writes a plan package under .dev/tasks/to-do/<id>/; step 5 changes source, docs and tests in the repository.

Run these in order:

1. /sc:brainstorm "Tasklist that fails its second review after a regeneration gets a surgical fix, not another regeneration @.dev/issues/1319/issue-summary.md" --depth deep --research deep --codebase --blind
   (the owner decisions in the issue are settled; the brainstorm explores how to build them and does not reopen them)
2. /sc:design <brainstorm dir>/merged-requirements.md --type component --format spec --output <brainstorm dir>/design-spec.md
3. uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1319/criteria.md --to <brainstorm dir>/design-spec.md
4. /sc:workflow <brainstorm dir>/design-spec.md --depth deep --handoff none
5. Read the actual printed plan path (.dev/tasks/to-do/<id>/<id>.md) and its advisory check result; stop if the check reports blockers. Then, only when execution is requested: /sc:implement <the actual printed plan path>

Notes:
- The matched row `feature-existing` would plan directly from a clear spec (its step 2 is "write and agree a spec file"). Steps 1 and 2 here produce that spec, because the /sc:issue route floor refuses a complex feature claimed without --stage unless /sc:brainstorm and then /sc:design come before the first /sc:workflow. The suggested default row is used as sent.
- Contract note: the routing guide says /sc:design has no declared destination option, but the installed ~/.claude/commands/sc/design.md declares `--output <file>` in its Usage block (line 23), so `--output` is emitted. `--type component` is one of the four declared values; the work changes components (the remediation script, the reviser agent, the protocol text).
- The issue's own Fix approach is an agent's proposal, not an approved plan. The workflow command's plan and its review are the plan of record.
- Open issue 905 asks for opt-in Medium repair in surgical remediation and overlaps this issue; the brainstorm and the plan should read it.

Sources verified:
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/HOW-WE-WORK.md (routing table, row `feature-existing`; rows `shape-idea` and `focused-design` for steps 1 and 2)
- /home/coder/.claude/commands/sc/brainstorm.md (Read; --depth, --research, --codebase, --blind verified in its option table)
- /home/coder/.claude/commands/sc/design.md (Read; --type, --format, --output verified in its Usage block)
- /home/coder/.claude/commands/sc/workflow.md (Read; --depth quick|standard|deep, --handoff none verified)
- /home/coder/.claude/commands/sc/implement.md (Read; takes a plan path)
- auggie semantic rank: skipped (matched row)
````
