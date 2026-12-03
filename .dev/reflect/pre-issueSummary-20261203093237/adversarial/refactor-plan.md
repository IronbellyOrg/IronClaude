# Refactoring Plan (merge of reviewer cards)

## Overview
- Base: variant-1-original.md (analyzer card)
- Incorporated: variant-2-original.md, round-1 and round-2 advocate files, invariant-probe.md
- Output: merged-verdict.md and merged-verdict.yaml in this folder, one row per merged finding with the final grade
- Approval: auto-approved

## Grading rule used for the merged verdict
Blocking only when correcting the text would change a named decision, required behaviour or acceptance check, a required deliverable is absent in substance, or following the text would lose or expose data (name the affected action). Everything else is Medium (real weakness) or Note (form only).

## Planned Changes (merged findings, final grade)

| Merged id | Source | Task | Final grade | Fix to carry into the plan |
|---|---|---|---|---|
| M-01 | D1, INV-001, Round 2 advocate 2 | 7, 8 | Blocking (missing) | The reason path must always save the patch and bundle: remove or bypass the `nothing to save` early return (:2304-2305), the `if _has_dev_files` guard in `remove_worktree` step 1 (:2495), the save-state gate in `assess` (:2876-2877), and the early return when an earlier saved folder already holds the files (:2348-2361, whose check never counts a patch or bundle). Add a Task 8 acceptance case with tracked edits and commits and no `.dev` or `.superclaude` file, and one with an earlier saved folder |
| M-02 | D2, QA-01, A-002 | 5, 8 | Blocking (safety) | Capture the patch as raw bytes with `--no-ext-diff --no-textconv`; also save the staged diff (`git diff --binary --cached HEAD`) or refuse when index and working file differ; accept the patch only after `git apply --check` passes against a clean checkout of HEAD and after the pushed copy read back from the evidence repo equals it; the restore guard compares the live bytes with that verified copy, not a second run of the same command |
| M-03 | D3, D4, QA-03 | 5, 6, 7 | Blocking (safety) | Scan before pushing: the content of local-only commits (`git log -p` of `HEAD --not <verified remote refs>` through a new allowlisted shape) before the bundle is built, and the embedded repository's config and history before `.git-embedded` is stored (refuse when it holds a token shape or credentials in a remote URL). Add `first_secret` to Task 6's helper list so the scan never follows a symlink (scan the link text only) |
| M-04 | D6 | 3 | Blocking (missing) | Task 3 must add the step that maps argparse errors to `EXIT_USAGE` (an `ArgumentParser.error` override that exits 64) so the stated exit-code acceptance can pass |
| M-05 | INV-002 | 5, 8 | Blocking (safety) | "Pushed" is judged from stale local remote-tracking refs, and `git branch -d` can then delete the only copy. Add an allowlisted `git fetch --prune origin` in the worktree before counting local-only commits (fail closed: a failed fetch refuses the run), and bundle every commit not on a freshly fetched remote ref |
| M-06 | QA-02, D11, INV-008 | 2 | Blocking (decision) | Ignore an unreadable own-user entry only when positive evidence places it outside: its command name is in a small named set (the issue names `chrome-sandbox`) and its readable command line does not name the worktree. Otherwise it keeps the worktree (fail closed). Task 2's tests must feed a fake proc root for `cmdline` as well, because the check today would read the real `/proc` |
| M-07 | D7 | 4, 5 | Medium | Order defect: move the `rev-list --not --remotes` shape into Task 4, or make Task 5 a dependency of Task 4 |
| M-08 | D8 | 4 | Medium | Task 4 names the wrong mechanism: the pull request lookup for `closed-pr<N>` and `landed-pr<N>` belongs in `assess` and a new `RuleInputs` field (rules are pure), and must check that pull request N belongs to this worktree's branch |
| M-09 | D9, INV-003 | 7 | Medium | Name the `pr=None` source of the folder author part and the commit message (`pr.merged_at`, `pr.number`) and keep the `archive(` subject prefix the later run checks for |
| M-10 | D10 | 3, 4 | Medium | Define the `detached` label (a detached HEAD has no branch words) or drop it |
| M-11 | D12 | 8 | Medium | Renamed and deleted tracked paths: restore the old path as well, or `git worktree remove` without force refuses |
| M-12 | INV-004 | 4 | Medium | Rule-3 keeps under a reason are misread as unread facts (exit 69); classify them as plain keeps |
| M-13 | INV-005 | 5 | Medium | New git commands need cwd rules in `Runner._check_git`: `git bundle verify` runs in the worktree, `git bundle create` needs its output path rule, `git restore` needs the saved-list check and `GIT_LITERAL_PATHSPECS` like `git clean` |
| M-14 | INV-007 | 5, 7 | Medium | Split patch and bundle at `ARCHIVE_PART_BYTES` like the archive, or refuse above it with a clear reason |
| M-15 | INV-011 | 8 | Medium | State what happens when the removal is refused after the restore (the saved patch is then the only copy): either restore after the removal succeeds is impossible, so refuse before restoring when `git worktree remove` would refuse, or say the run ends `failed` with the patch path printed |
| M-16 | D5, X-002 | 6 | Medium | Task 6 is required scope (issue step 4 and acceptance criteria), but its anchor is outside source.md. Add the issue reference to the plan; and resolve rule 6 (`holds another checkout`) versus `retire --as`: say whether a nested checkout still keeps the worktree on `retire` |
| M-17 | QA-04, X-003 | 10 | Medium (decision) | Handover text is a scope choice the owner confirms; keep Task 10, name the follow-up as an owner decision |
| M-18 | QA-05 | 8 | Note | Add a case to `tests/worktree_cleanup/test_pipeline.py` or say why `test_verbs.py` is enough |
| M-19 | QA-06, C-009 | 8, Constraints | Note (wording) | Reword "no `rm`" to "no `rm` program (the `orca worktree rm` removal verb is allowed)", and reuse `forbidden()` from `tests/worktree_cleanup/test_safety.py` |
| M-20 | D13, INV-006, INV-009, INV-012 | 4, 8 | Note | D13 (open own pull request with `abandoned`), restore and `git clean` sharing one path list, `.superclaude` `node_modules` and `.venv` size, rule 4 keeping worktrees whose issue is open (by design per the source) |

## Changes NOT Being Made
- D5 as "no spec anchor" (withdrawn after the issue body was read; kept as M-16).
- QA-06 as Blocking (conceded by its own advocate: the repo reads `rm` as the program name).
- QA-05 and QA-04 as Blocking (conceded to Note and Medium).
- QA-03 as a safety leak (conceded: only the link text is stored, nothing leaks; the defect is functional).

## Risk Summary
Low: merged output is a findings list; nothing in the repository changes.

## Review Status
auto-approved
