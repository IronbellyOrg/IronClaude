persona: analyzer
model_class: opus
model: claude-gw-tier1a
reviewer: 1

## Deviations

| id | task | claim | evidence | grade |
|---|---|---|---|---|
| D1 | 7, 8 | The plan never removes the two "nothing to save" exits, so a worktree whose only changes are tracked edits or local-only commits (no `.dev` or `.superclaude` files) never gets a patch or a bundle. The Task 8 acceptance case hides this because its fixture also holds a `.superclaude` note. | scripts/worktree_cleanup.py:2304-2305 (`archive_worktree` returns "nothing to save" when there are no `.dev` files); :2495-2503 (`remove_worktree` step 1 runs only `if _has_dev_files`); :2876-2877 (save state is set only for `.dev` files) | Blocking (missing): the required behaviour "save uncommitted edits as a patch and unpushed commits as a bundle" is absent in exactly that case. Affected action: `archive`/`retire --as --apply` on a worktree with no `.dev` files |
| D2 | 5, 8 | The patch is captured through `Runner` stdout, decoded as UTF-8 with replacement characters, and `git diff --binary HEAD` leaves user diff.external and textconv filters on (the runner only drops the `GIT_EXTERNAL_DIFF` env var). The saved patch can differ from the real edits, yet the Task 8 restore check runs the same lossy command and its digest matches, so the restore throws away edits whose saved copy cannot be applied. | :582-586 (`decode("utf-8","replace")`); :562 (only the env var removed); plan Task 5, Task 8 | Blocking (safety): affected action is the Task 8 `git restore --staged --worktree` step. Fix: capture raw bytes and use `--no-ext-diff --no-textconv`, or a plumbing diff |
| D3 | 5, 7 | The local-only commits bundle is pushed to the evidence repo without any secret check. The existing check reads only the saved files, and a bundle is a compressed pack that content matching cannot see inside. | :1971-1976 (`first_secret` covers only the given paths); :2310; :2198-2214 (`_push`) | Blocking (safety): affected action is the evidence push of `local-commits.bundle`. Fix: scan `git log -p` of `HEAD --not --remotes` (a new allowlisted shape) before bundling |
| D4 | 6 | Storing a nested repo's `.git` as `.git-embedded` pushes its compressed objects and `config` (remote URLs can carry credentials) to the evidence repo; the content-only secret check cannot read packed objects. | :1958-1976; :2198-2214; plan Task 6 | Blocking (safety): affected action is the archive push of `.git-embedded` |
| D5 | 6 | Task 6 has no anchor in the spec: the source never mentions symlinks or nested repos. Rule 6 also keeps any worktree that holds a nested checkout and the plan leaves rule 6 unchanged, so `retire` can never reach the nested-git save. | source.md:11; :1767-1768; :1047-1052; plan Task 4 | Medium: drift with cost and risk; consumer-unknown (the GitHub issue body, which lists symlinks and nested git as proposed step 4, was not in the brief) |
| D6 | 3 | `prune --as abandoned`, `list --as abandoned`, `--as nonsense` and `--as closed-pr` cannot exit 64 as required: argparse ends usage errors with `SystemExit(2)` inside `parse_args`, called before any handling by `main`. | :2728-2775; :3185; tests/worktree_cleanup/test_verbs.py:114-120 | Blocking (missing): the step that maps argparse errors to `EXIT_USAGE` (for example an `ArgumentParser.error` override) is missing, so the stated acceptance check fails as written |
| D7 | 4, 5 | Task 4 reads the local-only commit count with `git rev-list --count HEAD --not --remotes`, but the current `rev-list` shape refuses `--not` and `--remotes`; `Runner.run` raises before anything runs. The shape is added only in Task 5, which depends on Task 4. | :238; :189-190; :534 | Medium: ordering defect. Move the `rev-list` shape into Task 4 or reorder the tasks |
| D8 | 4 | Task 4 has `_rule2` look up pull request N, but the rules and `decide` are pure and read only `RuleInputs`; `find_pull_request` looks up only the branch's own pull request. The lookup must move into `assess` and a new `RuleInputs` field, which the plan does not name. | :1594-1611; :1801; :1321-1342; :1386-1389 | Medium: wrong mechanism named; nothing checks that pull request N belongs to this branch |
| D9 | 7 | `folder_name` builds the name entirely from the pull request (author, merged_at, number, branch), so "the author part follows the existing convention" has no source when there is no pull request. The commit message also reads `pr.merged_at` and `pr.number`; `pr=None` raises `AttributeError` that nothing catches. | :2100-2113; :2415-2417; :3149-3156 | Medium: name and commit message rules under-specified for `pr=None` |
| D10 | 3, 4 | The label `detached` cannot work for a detached-HEAD worktree: rule 1 keeps "detached HEAD", `find_pull_request` returns nothing without a branch, and the folder name needs branch words. | :1673-1674; :1323-1324 | Medium: consumer-unknown |
| D11 | 2 | Ignoring an unreadable own-user process unless its command line names the worktree ignores entries it cannot prove are outside; the module rule is "fails closed". | :14-15; :1177-1189 | Medium: weakens a fail-closed guard on a guess |
| D12 | 8 | For a rename, `classify_status` keeps only the new path, so a restore limited to `changed_tracked` leaves the old path deleted; `git worktree remove` without `--force` then refuses and the run ends "failed". | :963-965, :982; :2609-2614 | Medium: nothing lost, but a stated success path fails for renamed or deleted files |
| D13 | 4 | With `abandoned` or `oneoff`, rule 2 passes even when the branch's own pull request is open. | :1684-1687 | Note: consumer-unknown; nothing is lost |

## Confirmed or refuted leads

- C1: Confirmed (D7).
- C2: Partly confirmed; the real problem is the weak "outside" judgement (D11).
- C3: Not provable from repo code; today `check_save_paths` refuses the entry (:1993-1994) and rule 6 keeps the worktree anyway (:1767-1768).
- C4: Confirmed (D9).

## Reviewer confidence

0.8. Three points are about git and Linux behaviour not checkable in the repo: textconv and `diff.external` handling, and whether `/proc` cmdline is readable.

reviewer_model_self_report: claude-gw-tier1a
