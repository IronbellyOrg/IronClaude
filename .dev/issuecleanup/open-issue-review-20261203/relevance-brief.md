# Relevance review of ONE open issue (instructions for the reviewing agent)

Project: IronClaude (repo IronbellyOrg/IronClaude, base branch integration, today 2026-12-03). You review ONE issue, whose number you were given.

## Rules
- Read-only. NO write to GitHub of any kind (no comment, edit, close, label, reaction). No change to any repository file. Do not run tests, make or any command that changes files. You may write only your own output file.
- Work from /home/coder/workspaces/worktrees/IronClaude/Coordinator. Run `git fetch origin` first. The checkout is old: verify code with `git show origin/integration:<path>` and `git grep -n <text> origin/integration -- <path>`.
- Every gh call passes `--repo IronbellyOrg/IronClaude`.
- Plain English, no em or en dashes, no model or agent names, no secrets. Tag anything you could not check as UNVERIFIED.

## Steps
1. Read the issue: `gh issue view N --repo IronbellyOrg/IronClaude --json title,body,createdAt,comments,labels`. Also read /tmp/fu/classify/N.md (an earlier classification of its progress; verify it, do not trust it).
2. List every pull request merged since the issue was created: `gh pr list --repo IronbellyOrg/IronClaude --state merged --search "merged:>=<creation date>" --limit 500 --json number,title,mergedAt,files`. Record how many you scanned. Shortlist the PRs whose changed files or titles touch the issue's area (paths, commands, skills, contract rows, designs it names), then read each shortlisted PR (`gh pr view <n> --repo IronbellyOrg/IronClaude --json title,body,files`) and decide what it delivered of the issue.
3. Check the issue against current direction and settled design decisions. Read what applies: the umbrella issues 716, 717, 718, 992 and 772 (bodies and the owner's answers in comments), docs/designs/, src/superclaude/core/WORKER-CONTRACT.md and src/superclaude/core/HOW-WE-WORK.md on origin/integration. Known direction points (verify before you rely on them):
   - Issue 795 (work report entries) is closed NOT PLANNED and will never be built. A requirement that depends on a work-report entry, or on the command `superclaude orchestrator report-entry`, is obsolete.
   - Approvals, go decisions and rulings are given by the owner in chat or on the dashboard, never through a file the owner must write.
   - The dashboard (issues 409, 716, 718) replaces direct talk with the coordinator.
   - No use of Artifacts. Model ids come from the ccsession tiers (issues 915, 916, 927, 932); never default to Opus.
   - PRs 1079 and 1106 recorded that issues 782 and 785 go ahead (owner answer of 2026-12-02).
   - Reflect's default Tier 2 engine is now the panel (PR 1110); shared review panel work is tracked under issues 992 and 1115.
   - Worktrees are created through Orca with an agent.
   - Find any other decision that applies in the comments of the umbrella issues, and say where you found it (issue number and comment date, or doc path and line).
4. Look for overlap with completed work (merged PRs, files already on origin/integration) and with other open issues (search: `gh issue list --repo IronbellyOrg/IronClaude --state open --search "<keywords>" --json number,title`).

## Output
Write /tmp/fu/relevance/N.md (run `mkdir -p /tmp/fu/relevance` first) with exactly these lines:

issue: N
title: <title>
created: <date>
prs_scanned: <number> ; prs_relevant: <comma list of PR numbers, or none>
relevance: <one of still_relevant | relevant_but_needs_edit | partly_obsolete | obsolete | contradicts_direction> then one sentence why
contradictions: one line per contradiction: <issue text, quoted briefly> vs <the decision or design, with issue and comment date or doc path and line>; or none
overlap_with_completed_work: one line per overlap: [full|partial|related] <what> | <PR number, file path on origin/integration, or issue number>; or none
duplicates_open_issues: <issue numbers and why, or none>
recommended_changes: a short bullet list of the edits to the issue text (what to remove, add or reword)
recommended_action: <one of keep | edit | merge_into_#X | close_not_planned | ask_owner> then one line why
unverified: <anything you could not check, or none>

The file is input for the orchestrator's next tool calls, not a report: write it with the Write tool and return only its path.
