# Summary: #881 [FEATURE] /sc:worktrees also handles finished worktrees with no merged pull request, and generated .superclaude files

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/881
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — Complex (script, command file, tests and an outside repo), plus open decision 1 on who may pass `--as`; hands off to `/sc:design`

## What the issue asks for

Make `/sc:worktrees` able to save and remove finished or abandoned worktrees that have no merged pull request, but only when a person states the reason with `--as <label>` on `archive` and `retire` (with `--apply`). It must save uncommitted edits as a patch and unpushed commits as a bundle, and refuse when anything would be lost. It must also save ignored `.superclaude/` files with `.dev/`, stop counting the uv cache and `.superclaude/.gitignore` as local state, and ignore an unreadable process entry outside the worktree. All four gaps still exist on `origin/integration`. Open decision 1: whether a coordinator may pass `--as` (today the coordinator route allows no other flag).

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `scripts/worktree_cleanup.py` | Main change: `archive_worktree` (line 2274, merged check 2290), rule 2 (1688), `_rule5` (1731), `classify_status` and `BUILD_OUTPUT_*` (73-93, 953), `scan_processes` (1177-1189), `_rule6` (1755), removal (2592-2642) |
| `src/superclaude/commands/worktrees.md` | Document `--as`; coordinator wording and "no other flag" boundary (line 79) |
| `tests/commands/test_worktrees_command.py` | Pins the coordinator boundary (line 116); changes only if option (b) is chosen |
| `tests/worktree_cleanup/` | New cases next to `test_archive.py`, `test_rules.py`, `test_removal.py`, `test_pipeline.py` |
| `docs/designs/issue-closeout-coordinator-route.md` (D4, line 69) | Coordinator route from issue 771 (PRs 978, 987, 1012); `src/superclaude/core/WORKER-CONTRACT.md` also changes under option (b) |
| `scripts/worktree_cleanup_PROVENANCE.md` | Only if adapted Apache-2.0 text changes |
| `IronbellyOrg/run-evidence` (outside repo) | Retire `tools/archive-workspace.sh`, update `README.md` |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.

## Revision 1: blocking findings of the first plan review that the new plan must fix

The first plan (package TASK-WF-issueSummary-20261203-092429) was reviewed with `/sc:reflect --mode pre` at tier 2. Its report is `.dev/reflect/pre-issueSummary-20261203093237/REPORT.md` and the merged findings are in `.dev/reflect/pre-issueSummary-20261203093237/adversarial/merged-verdict.md`. The new plan must fix the six blocking findings below, and must not repeat the Medium and HIGH-labelled weaknesses listed after them.

Requirements taken from the issue body (GitHub issue 881, "Proposed Solution" and "Acceptance Criteria"), which the summary above leaves out and which the plan must carry as in scope:

- Odd files: a symlink is saved as a symlink and listed in `saved-paths.txt`; a saved folder that is itself a git repository is stored as `.git-embedded` so git keeps its files.
- Acceptance: "Symlinks, nested git folders and local-only commits are saved and verified, each with a test that fails if its rule is removed."
- Acceptance: `archive` and `retire` refuse whenever something would be lost: a commit on no remote branch without a bundle, a patch that does not match the live edits, an open issue, a running process inside, or a possible secret.
- Acceptance: no `--force`, no `git branch -D`, no `rm`, no push to a source repo and no remote branch delete appears in any command the script runs; no output names an agent or a model.
- The reason is written into the saved folder's name and `MANIFEST.md`, for example `2026-10-28_abandoned_fix-ccsession-typed-input`; labels are `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` and `landed-pr<N>`; the 7-day idle wait, the open-issue rule and the evidence repo layout stay as they are.

Blocking findings to fix (id, tasks of the first plan, defect, required fix):

- M-01 (first-plan tasks 7 and 8, missing): the reason path never saves a patch or bundle when no `.dev` or `.superclaude` file exists or when an earlier saved folder already holds the files. Code facts: `archive_worktree` returns "nothing to save" when there is no untracked or ignored `.dev` file; `remove_worktree` step 1 saves only `if _has_dev_files`; `assess` sets the save state only for `.dev` files; `archive_worktree` returns an earlier saved folder early when it already covers the files, and that check never counts a patch or bundle. Fix: under a reason the save always runs for patch and bundle, and an earlier folder counts only when it also holds the current patch and bundle digests. Tests: a worktree with only tracked edits and local commits, and a worktree with an earlier saved folder.
- M-02 (tasks 5 and 8, safety): the patch is captured through `Runner` stdout decoded as UTF-8 with replacement characters, user diff filters (`diff.external`, textconv) stay on because only the `GIT_EXTERNAL_DIFF` environment variable is removed, the staged version of a file is not saved, and the restore guard re-runs the same command so it cannot detect any of this. Fix: capture raw bytes with `--no-ext-diff --no-textconv`; save the working-tree patch and the staged patch (`git diff --binary --cached HEAD`); verify each saved patch with `git apply --check --reverse` (and `--cached`) before it counts; restore only when the live bytes equal the verified saved copy that was read back from the evidence repo.
- M-03 (tasks 5, 6, 7, safety): the bundle and a nested repository stored as `.git-embedded` are pushed without a secret scan, because `first_secret` reads only plain saved files; and Task 6 says links are never followed while `first_secret` and `_sha256` open the link target. Fix: scan the content of local-only commits and the embedded repository's config and history before they are pushed, refuse on a token shape or a credential in a remote URL, and make the scan and the digest helper read a symlink's link text, never its target.
- M-04 (task 3, missing): argparse exits with status 2 inside `parse_args`, which `main` calls before any handler, so the stated exit-64 acceptance cannot pass. Fix: an `ArgumentParser.error` override that exits with `EXIT_USAGE` (64).
- M-05 (tasks 5 and 8, safety): "pushed" is judged from stale local remote-tracking refs, the script never fetches the source repo, and `git branch -d` can then delete the only copy. Fix: add an allowlisted `git fetch --prune origin` run in the worktree before counting local-only commits, fail closed when it fails, and bundle every commit that is not on a freshly fetched remote ref.
- M-06 (task 2, decision): an unreadable own-user process is ignored when its command line does not name the worktree, which is a guess and weakens a fail-closed rule. Fix: ignore such an entry only when its command name is in a small named set (the issue names `chrome-sandbox`) and its readable command line does not name the worktree; otherwise it keeps the worktree. The command line must be read at scan time from the proc root passed to `scan_processes`, so a test with a fake proc root works.

Medium and Note findings the new plan must also not repeat (design points to resolve in the plan text, none is a separate requirement):

- M-07: a task that needs the `git rev-list --count HEAD --not --remotes` allowlist shape must come after the task that adds it.
- M-08: the pull request lookup for `closed-pr<N>` and `landed-pr<N>` belongs in `assess` and a new `RuleInputs` field (rules are pure), and must check that pull request N belongs to this worktree's branch.
- M-09: with no pull request, the folder name, the manifest and the evidence commit message must not read `pr.author`, `pr.merged_at` or `pr.number`, and the commit subject must keep the `archive(` prefix that a later run checks for.
- M-10: define `detached`: under that label only, the "detached HEAD" keep of rule 1 is lifted and the folder name uses the worktree folder name.
- M-11: restore both old and new paths of renamed or deleted tracked files (list them with `git diff --name-only -z --no-renames HEAD`).
- M-12: a rule-3 keep under a reason is a plain keep, never an unread fact (exit 69).
- M-13: new git commands need working-folder rules in `Runner._check_git` (bundle verify runs in the worktree, bundle create needs an output path rule, restore needs the saved-list check and literal pathspecs like `git clean`).
- M-14: patch and bundle are split at `ARCHIVE_PART_BYTES` like the archive, or refused above it with a clear reason.
- M-15: if the removal is refused after the restore, the saved patch is the only copy: re-apply the saved patches (allowlisted `git apply`) and end `failed` with the patch path printed.
- M-16: Task 6 scope comes from the issue body (quoted above); rule 6 ("holds another checkout") stays unchanged, so `retire --as` still keeps a worktree that holds a nested checkout and only `archive --as` reaches `.git-embedded`; say so in the plan and the command file.
- M-17: the change in `IronbellyOrg/run-evidence` cannot be made in this pull request; the plan prepares the handover text and records the follow-up as an owner decision.
- M-18: add one new case to `tests/worktree_cleanup/test_pipeline.py` or say why `test_verbs.py` is enough.
- M-19: the constraint "no `rm`" means no `rm` program; the `orca worktree rm` removal verb is allowed, and the check reuses `forbidden()` from `tests/worktree_cleanup/test_safety.py`.
- M-20: notes: an open own pull request with `abandoned` (nothing is lost); restore and `git clean` share one path list; ignored `.superclaude` `node_modules` and `.venv` make the copy large.

## Revision 2

- Replaces package: TASK-WF-regenerateSource-20261203-095536 (archived under .dev/tasks/archive/TASK-WF-regenerateSource-20261203-095536/)
- Review report: .dev/tasks/archive/TASK-WF-regenerateSource-20261203-095536/artifacts/rereview-report.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-regenerateSource-20261203-120118 (archived under .dev/tasks/archive/TASK-WF-regenerateSource-20261203-120118/)
- Review report: .dev/tasks/archive/TASK-WF-regenerateSource-20261203-120118/artifacts/rereview-cycle1.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
