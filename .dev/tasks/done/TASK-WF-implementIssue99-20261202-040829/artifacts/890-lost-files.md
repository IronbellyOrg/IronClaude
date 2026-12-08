# Issue 890 reported-lost files: found or lost

Searched read-only on 2026-12-02 (integration `0a1a8f8de`, volatile). Nothing was copied, restored or deleted. No comment was made on issue 890 and no link or edge to it was added.

Linked records (read with `gh pr view ... --repo IronbellyOrg/IronClaude`):

- PR 1014, merged 2026-12-01T21:10:25Z, "docs(eval): plan the blocking-recall numerator fix and joint-report input notes (issue 890)": https://github.com/IronbellyOrg/IronClaude/pull/1014
- PR 1033, merged 2026-12-01T21:52:01Z, "docs(issue-890): mark the issue 890 reference files as local-only": https://github.com/IronbellyOrg/IronClaude/pull/1033

| Item | Path or pattern | Mark | Where found, or what was searched |
|---|---|---|---|
| File 1 | `.dev/eval-workspaces/tasklist-review-panel/20261116-stronger-panel/EXPERIMENT-REPORT.md` | lost | see "Places searched" |
| File 2 | `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json` | lost | see "Places searched" |
| Folders 1 | `scoring-stronger*` | lost | see "Places searched" |
| Folders 2 | `runs-stronger*` | lost | see "Places searched" |

What does exist: other files that only mention the lost paths (for example `.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/READING.md`, `REPORT.md`, `joint_report.py`, `20261116-severity-test/PREREG-ADDENDUM-1.md`, `20261117-confirm/PREREG.md` on `origin/integration`). `git grep -il 'lenses-wonsol\|20261116-stronger-panel' origin/integration -- .dev` found them. They cite the files; they are not the files.

## Places searched (negative evidence for every `lost` row)

1. Current checkout (`/home/coder/workspaces/worktrees/IronClaude/issue-997`): `ls` of both file paths: "No such file or directory"; `ls -d` of `.dev/eval-workspaces/tasklist-review-panel/*/scoring-stronger*`, `.../runs-stronger*`, `.dev/eval-workspaces/*/scoring-stronger*` and `.../runs-stronger*`: no match; `find .dev -iname 'scoring-stronger*' -o -iname 'runs-stronger*'`: no match.
2. All history, all refs: `git log --all --oneline -- <file 1>` and `-- <file 2>`: no commit. `git log --all --oneline -- '*scoring-stronger*' '*runs-stronger*' '*stronger-panel*' '*lenses-wonsol*'`: no commit. So none of the paths was ever committed on any ref the repo holds.
3. Trees of the three named refs: `git ls-tree -r --name-only <ref> -- .dev/eval-workspaces | grep -ci stronger` returned 0 for `origin/ironbelly/eval-tasklist-review-panel`, `origin/ironbelly/shadow-runs` and `origin/integration`; `git ls-tree -r --name-only <ref> | grep -E 'EXPERIMENT-REPORT|lenses-wonsol'` printed nothing for each of the three. Tags (`git tag`) hold none of the paths (the all-ref log above covers them).
4. Other worktrees on disk: `find <worktree>/.dev/eval-workspaces -maxdepth 8` for the names `lenses-wonsol.json`, `EXPERIMENT-REPORT.md`, `scoring-stronger*`, `runs-stronger*`, `*stronger-panel*` in each of: Coordinator, issue-549-rpanel, issue-695, issue-718, issue-755-runuse, issue-818, issue-890, issue-950, issue-997 (all under `/home/coder/workspaces/worktrees/IronClaude/`) and the main checkout `/home/coder/workspaces/IronClaude/.dev/eval-workspaces`: no match in any.
5. Backup and archive folders: `find` for the same names (max depth 14, no `.git` or `node_modules`) in `/home/coder/workspaces/worktree-archives` (1.4 GB), `/home/coder/workspaces/worktree-backups` and `/home/coder/workspaces/orchestrator-sandbox`: no match.

Limit of the search: it does not read dangling git objects, other machines or other users' folders, and it does not read the contents of file archives (zip or tar) in `worktree-archives`.

Status line for issue 890's own reading: PR 1033 records these reference files as local-only, which agrees with the finding that they are not in git; PR 1014 holds the merged remediation plan.
