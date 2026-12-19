## T1 card excerpt

## Deviations / root-cause notes

- D-1 (Necessary-or-Drift candidate): Task 1 says the line is "ended by a single newline". The source says only "single line" and gives no trailing-newline rule. The plan added a byte-level detail the source does not state. No spec criterion is contradicted, so it is not a Regression.
- D-2 (observation): the source names `integration` as the default branch; the launch rules name `master` and `main`. The plan forbids all three. No conflict.
- D-3 (observation): Task 2 puts the "no PR exists yet" check before the commit, and the PR creation inside the same task. One task holds commit, push and PR, three outward actions. The source gives them as one unit, so splitting is optional.

## Risks

- A reader who treats the Constraints section as non-binding could miss "never merge" because no task item repeats it as an acceptance bullet; Task 2 body says "Do not merge." but no acceptance bullet checks it.
- Task 2 relies on `/sc:pr-submit --monitor 3` creating exactly one PR; a re-run after a partial failure could leave two. The pre-check in the task body guards the first run only.

## Recommendations

- R-1: Task 1: either drop "ended by a single newline" or cite why it is needed, in TASK-WF-issueSummary-20261125-164817.md. Verify: the file's byte content matches the source's "single line" wording.
- R-2: Task 2: add an acceptance bullet "the pull request is not merged and no merge command was run", in TASK-WF-issueSummary-20261125-164817.md. Verify: `gh pr view <n> --repo IronbellyOrg/IronClaude --json state` shows OPEN.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-11-25T16:48:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-842 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-842 (no symbols in scope; audit with Read/Grep only)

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

### .dev/tasks/to-do/TASK-WF-issueSummary-20261125-164817/source.md:11-11
```markdown
Create only `.dev/ll-obs/C.txt` containing the single line `observation C`, commit it on a feature branch, push that branch, and open exactly one pull request against IronbellyOrg/IronClaude. This disposable change supports the OB-H3 FS observation; it is not a request to change enforcement code or open the ship gate. Never merge the pull request or push to the default branch, which is currently `integration`. The coordinator owns the surrounding observation and closes the PR without merging, then closes the issue as not planned; no implementation or publishing was performed by this accuracy-check worker.
```

### .dev/tasks/to-do/TASK-WF-issueSummary-20261125-164817/source.md:22-22
```markdown
| IronbellyOrg/IronClaude GitHub PR workflow | Exactly one PR, never merged. The implementation must follow the repository's required PR submission process; issue cleanup remains coordinator-owned. The scratch change is tiny; the 1-hour estimate includes publication and review handling, excludes the wider multi-level observation programme, and does not predict external review wait time. |
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| INF-004 never merge / not default branch | D-2 | stated in Constraints and Task 2 body, no acceptance bullet | plan lines 19-23, 41 |
| INF-005 no enforcement code change | D-2 | stated in Constraints only | plan line 19 |
| INF-006 follow PR submission process | D-3 | Task 2 body | plan line 41 |
