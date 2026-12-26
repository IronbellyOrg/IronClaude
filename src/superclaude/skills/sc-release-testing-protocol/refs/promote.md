# Promotion: refusals, run reactions, dropping a candidate, flow-back

Loaded in wave 1 of `SKILL.md`; `ROLES` is the three role values of the `PREFLIGHT` line. To see which refusal applies to a commit, run `scripts/promote.sh check --commit <C> ROLES`: check changes no remote and no ref.

## The six refusals of `check`

In this order. Say the advice of the refusal line in plain words.

| Token | Meaning |
|---|---|
| `no_staging` | the staging branch is not on `origin`: it is a prerequisite of this skill |
| `not_on_development` | `X` is not a commit of the development branch of `origin` |
| `already_on_staging` | `X` is already on the staging branch: there is nothing to promote |
| `version_not_ready` | release prep is not ready on `X`: the line names the `/sc:release-prep` command to run |
| `staging_differs` | putting `X` on staging would not give exactly the tree of `X` (staging holds changes development lacks): flow-back first |
| `release_not_contained` | the release branch holds changes `X` lacks: merge it into development, then pick a newer commit |

## Reactions of `run` and `merge`

Run `scripts/promote.sh run --parent <P> --commit <X> ROLES` and `scripts/promote.sh merge --pr <n> ROLES` in the background: they wait for the checks of the pull request for up to 1800 seconds, then refuse `checks_pending`. After a tool timeout run the same command again: a rerun is safe (read first, write once).

| On the line | Do |
|---|---|
| `WAITING needs_approval pr=<n>` | Wait for pull request `<n>` (the next section), then run the same command again |
| `REFUSE checks_pending` | The checks had not finished: run the same command again |
| `REFUSE checks_not_green` | Stop; tell the owner a check of the pull request is red; run the same command again when the cause is fixed |
| `REFUSE pr_head_moved` | Stop; tell the owner a push moved a head; remove the cause the line names, then run the same command again |
| `REFUSE tree_differs` | Do not release; the owner decides |

## Waiting for a pull request

One wait serves the promotion pull request and every fix pull request. Run it in the background and go on when it prints its one ending line. It reads the pull request with `branch-landed.sh` of the closeout skill (`~/.claude/skills/sc-closeout-protocol/scripts/branch-landed.sh`, the project `.claude/skills/sc-closeout-protocol/scripts/branch-landed.sh` second): there is no wait script of this skill. `<n>` is the pull request and `<R>` the repository of `origin`.

```bash
n=<n>
while :; do
    out=$(bash <branch-landed.sh> "$n"); rc=$?
    case $rc in
        0) echo "WAIT pr=$n ended: MERGED"; break ;;
        1) gh pr view "$n" --repo <R> --json reviewDecision </dev/null | grep -q APPROVED && { echo "WAIT pr=$n ended: APPROVED"; break; } ;;
        2) case "$out" in *reason=gh_failed* | *reason=bad_json*) ;; *) echo "WAIT pr=$n stopped: $out"; break ;; esac ;;
        *) echo "WAIT pr=$n stopped: $out"; break ;;
    esac
    sleep 60
done
```

- `MERGED` or `APPROVED`: run the same `promote.sh run` or `promote.sh merge` command again. After `MERGED` it prints `already_final`; after `APPROVED` it makes its own merge, pinned to the head it checked. The wait merges and approves nothing and writes no file, so closing the session leaves nothing half-written.
- `stopped`: `CLOSED` (closed without a merge), `NONE` (no such pull request) and `UNKNOWN` with the reason `usage`, `no_origin`, `foreign_repo` or `no_jq` end the stage with one line naming the pull request. The reasons `gh_failed` and `bad_json` are read again after the pause. For a fix pull request a stop is a failed fix round (`refs/run.md`).

The review of the frozen promotion pull request is row `R1` of `refs/run.md`: its findings go there, and fixes go as separate pull requests into the staging branch.

## Dropping a candidate

Only when the owner says so in chat; there is no flag. If fixes were merged into staging, do the flow-back below first. Four commands, in order:

1. If the promotion pull request is open: `gh pr close <n> --repo <R> --comment "<why>"`.
2. Delete the bookmark: `git push origin --delete promote-<sha7>`; if a temporary checkout of it is left (the `--worktree` value of the `NEXT open_pr` line names it), `git worktree remove <tmp-folder>`.
3. Close the open sub-issues: list them with `gh api repos/<R>/issues/<P>/sub_issues --paginate --jq '.[] | select(.state == "open") | .number'`, then `gh issue close <n> --repo <R> --reason "not planned"` for each.
4. Close the parent: `gh issue close <P> --repo <R> --reason "not planned"`.

The bookmark `promote-<sha7>` is a temporary name and an exception to the work-branch form, listed under "Also allowed as named" in `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches".

The next `check` decides what can run. After `tree_differs` the promotion pull request is already merged and these commands do not undo it: stop and tell the owner; the way out is a revert pull request into staging, which a person decides. After a release merge that was decided not to be tagged, command 1 is a no-op and the flow-back is the merge-back `release` already made.

## Flow-back

- Go: `release` merges staging into the release branch and its merge-back brings every staging fix into development.
- No-go with merged fixes: `check` refuses `staging_differs` until a person has merged a pull request from staging into development. Development's rules need an approving review the skill's login cannot give, so the owner's bypass by hand is the working path.

## The Coder test template build

Step (e) of Wave 1 in `SKILL.md` starts the Coder test template build for the promoted commit, only on the `PROMOTED` line and from its `commit=` value. The build never delays or changes the promotion: it starts after the promotion is done, runs in the background, and nothing it prints can undo or hold the promotion. The progress line `TEMPLATE_BUILD dispatched` is printed only once the script has identified the run that its own dispatch started; it is not an ending line. Apart from a usage error, which prints nothing but its usage text to the error stream, a call ends with one ending line: `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain`. An ending line can come with or without the progress line before it: `TEMPLATE_BUILD uncertain` in particular can come before the run is identified or after the progress line. The reactions table of `SKILL.md` says what to tell the owner for each; only `TEMPLATE_BUILD done` and `TEMPLATE_BUILD resumed` carry a version. A new version is inactive: release testing moves the test workspace to that version itself (`scripts/live-session.sh ready`), and the template's active version is never changed.
