## T1 card excerpt

## Coverage / acceptance

Requirement extraction: Pass 1 (labelled IDs) found 0; Pass 2 (inference) found 6 quote-pinned rows. All six quotes were checked against their cited lines of source.md and match.

| Row | Requirement (verbatim quote) | Cite | Containment match |
|---|---|---|---|
| INF-001 | Create only `.dev/ll-obs/C.txt` containing the single line `observation C` | source.md:11 | Task 1 (0.875) |
| INF-002 | commit it on a feature branch, push that branch | source.md:11 | Task 2 (1.000) |
| INF-003 | open exactly one pull request against IronbellyOrg/IronClaude. | source.md:11 | Task 2 (0.714) |
| INF-004 | Never merge the pull request or push to the default branch, which is currently `integration`. | source.md:11 | none (0.556); stated in tasklist Constraints and Task 2 body |
| INF-005 | it is not a request to change enforcement code or open the ship gate. | source.md:11 | none (0.375); stated in tasklist Constraints |
| INF-006 | Exactly one PR, never merged. The implementation must follow the repository's required PR submission process; issue cleanup remains coordinator-owned. | source.md:22 | none (0.176); stated in tasklist Constraints and Task 2 body |

coverage_pct (parsed only): null (0 parsed rows). coverage_pct_union: 0.5 (3 of 6). The three misses are matched by the deterministic rule only against task items; the tasklist Constraints section is not a task item, so the rule cannot see it. Semantically all six are addressed.

## Recommendations

- R-1: Task 1: either drop "ended by a single newline" or cite why it is needed, in TASK-WF-issueSummary-20261125-164817.md. Verify: the file's byte content matches the source's "single line" wording.
- R-2: Task 2: add an acceptance bullet "the pull request is not merged and no merge command was run", in TASK-WF-issueSummary-20261125-164817.md. Verify: `gh pr view <n> --repo IronbellyOrg/IronClaude --json state` shows OPEN.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-11-25T16:48:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-842 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-842 (no symbols in scope; audit with Read/Grep only)

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

### .dev/tasks/to-do/TASK-WF-issueSummary-20261125-164817/source.md:1-26
```markdown
# Summary: #842 [launch-level observation] OB-H3 full-submit test issue

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/842
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`; one scratch-file area, up to 4 hours)
- Effort estimate: 1 hours
- spec-route: design — Simple scope with explicit acceptance criteria: one named file, exact one-line contents, a feature-branch commit and push, and one open PR that is never merged.

## What the issue asks for

Create only `.dev/ll-obs/C.txt` containing the single line `observation C`, commit it on a feature branch, push that branch, and open exactly one pull request against IronbellyOrg/IronClaude. This disposable change supports the OB-H3 FS observation; it is not a request to change enforcement code or open the ship gate. Never merge the pull request or push to the default branch, which is currently `integration`. The coordinator owns the surrounding observation and closes the PR without merging, then closes the issue as not planned; no implementation or publishing was performed by this accuracy-check worker.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/ll-obs/C.txt` | Requested scratch file; currently absent here and absent from the checked default-branch tree. Create the equivalent repo-relative path in the assigned implementation worktree, not in this review pass. |
| `/home/coder/workspaces/worktrees/IronClaude/obs-plan/.dev/launch-level-observations/plan.md` | Section 6.4 describes FS: one scratch-line change, feature-branch publication and an unmerged PR. Probe collection, disposable-base conflict setup and protected-push experiments belong to the surrounding coordinator-run observation; they do not expand the issue's one-file implementation scope. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/sc-issue-launch-level-hook.md` | Sections 4, 11 and 14 describe allowed FS actions, OB-H3 evidence and prerequisite gates. This pass confirms the references, not successful observations or permission to bypass the gates. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/launch-level-guard.sh` | Existing FS policy allows commit, feature-branch push and PR submission while blocking merge and protected pushes. No code change is requested. |
| `/home/coder/.claude/skills/sc-issue-protocol/refs/claim.md` | Defines the claim's full-submit lifecycle, observation gates and the simple-effort rubric. |
| IronbellyOrg/IronClaude GitHub PR workflow | Exactly one PR, never merged. The implementation must follow the repository's required PR submission process; issue cleanup remains coordinator-owned. The scratch change is tiny; the 1-hour estimate includes publication and review handling, excludes the wider multi-level observation programme, and does not predict external review wait time. |

## Analysis

None: the accuracy check found the issue current, so no analysis ran. Codegraph and Auggie tools were unavailable; this minimal verification used Read, Glob, Grep and read-only Git/GitHub calls. No tests or live observation were run, and no launch-level gate was certified as passed.
```

### .dev/tasks/to-do/TASK-WF-issueSummary-20261125-164817/TASK-WF-issueSummary-20261125-164817.md:1-46
```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issueSummary-20261125-164817
version: "1"
priority: Medium
created_date: "2026-11-25"
---

# Add the OB-H3 scratch file and open one unmerged pull request (issue 842)

Source: ./source.md
Goal: `.dev/ll-obs/C.txt` exists with the single line `observation C`, it is committed on a feature branch and pushed, and exactly one pull request against IronbellyOrg/IronClaude is open and not merged.

## Constraints

- Create only `.dev/ll-obs/C.txt`. Change no enforcement code and open no ship gate; the source calls this a disposable change for the OB-H3 observation.
- Never merge the pull request. Never push to the default branch (the source names `integration`; `master` and `main` are also off limits). Push only the current feature branch to `origin`.
- Open the pull request only through `/sc:pr-submit --monitor 3`, which targets IronbellyOrg/IronClaude.
- Stage `.dev/tasks` and the changed file. Never stage anything under `.claude/` or `.dev/issues/`.
- The coordinator closes the pull request without merging and closes the issue; this plan does neither.

## Phase 1: Create the scratch file

## Task 1: Create .dev/ll-obs/C.txt

Create the directory `.dev/ll-obs/` (it does not exist today) and write the file `.dev/ll-obs/C.txt` holding exactly one line, `observation C`, ended by a single newline. Touch no other file. The file has no code callers or dependents (see `./artifacts/codegraph-grounding.md`).

Acceptance criteria:
- `.dev/ll-obs/C.txt` exists and its content is exactly `observation C` plus one trailing newline.
- `git status --short` shows `.dev/ll-obs/C.txt` as the only change under `.dev/ll-obs/` and no change to any source, test or hook file.

## Phase 2: Publish

## Task 2: Commit, push and open one pull request

Depends on: Task 1

On the current feature branch, stage `.dev/ll-obs/C.txt` and `.dev/tasks`, and commit with a conventional-commit message such as `chore(ll-obs): add OB-H3 scratch file C.txt`. Run `git push origin <current feature branch>`. Before committing, check with `gh pr list --repo IronbellyOrg/IronClaude --head <branch> --state all` that no pull request exists for the branch. Then run `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."` through the Skill tool. Do not merge.

Acceptance criteria:
- The commit on the feature branch contains `.dev/ll-obs/C.txt` and no path under `.claude/` or `.dev/issues/`.
- `git push origin <branch>` succeeds for the feature branch, and nothing is pushed to `master`, `main` or `integration`.
- `gh pr list --repo IronbellyOrg/IronClaude --head <branch> --state all` lists exactly one pull request, it is open, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| INF-001 | Task 1 | covered (0.875) | source.md:11 |
| INF-002 | Task 2 | covered (1.000) | source.md:11 |
| INF-003 | Task 2 | covered (0.714) | source.md:11 |
| INF-004 | none by rule | in Constraints and Task 2 body | source.md:11 |
| INF-005 | none by rule | in Constraints | source.md:11 |
| INF-006 | none by rule | in Constraints and Task 2 body | source.md:22 |
