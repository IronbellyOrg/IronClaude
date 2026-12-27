# Part 3 of 8 of issue 1673: the first real collection

## In plain words

Background: this part collected the history of every past claim before any label or score exists.
What each answer does: No answer needed for the results; the commit of these records and the pull request wait for the coordinator's word.
Risks: the saved replies exist only in this worktree and one backup copy of the first run; one assumption about long lists is not confirmed.

## Trial on pull requests closed without a merge

5 of 5 came back with their commits and files (439, 464, 1761, 1850, 1933), before round 1 (`t7-trial-unmerged.md`).

## Round 1

Round 1 ran twice. The first run left 33 claims unreadable through a collector fault; on the coordinator's decision (`msg_bbd2d36dafdc`, "REPAIR") the collector was repaired in its own package (`.dev/tasks/done/TASK-WF-issue1673Part03C-20261227-042706/`) and round 1 was run again (05:08:35Z to 05:30:59Z, exit 0).

| Count | Number |
|---|---|
| claim comments | 389 |
| first claims | 380 |
| unreadable | 0 |
| too young | 131 |
| presumed good | 176 |
| to be read | 73 |

## Failed reads

| Flag | unreadable | too young | presumed good | to be read |
|---|---|---|---|---|
| `issue`, `timeline`, `blockers`, `pr_list` | 0 | 0 | 0 | 0 |

No line carries a flag, so no decision was needed on the last run. The first run's flags and the decision are kept in `t9-counts.md`.

## Check of the presumed-good claims

30 claims picked by `check-sample` after the last run (`t9-counts.md`). The pick of the first run is void. They are not read in this part.

## Hand check

Cases 842, 599 and 1387: 18 of 18 compared facts agree (`t10-hand-check.md`).

## The four assumptions

| Assumption | Mark |
|---|---|
| dated timeline events | confirmed (`unassigned` and `reopened` not tested) |
| last edit time can be read | confirmed |
| unmerged pull requests can still be read | confirmed |
| a long list can be shown complete | not confirmed (2 long lists, 3 needed) |

## Fingerprints and commits

- `plan.md`: `d19121c390a26b3cb2c1f6c9620b6186376542005fa646844f061098b6add18f`
- `collect.py`: `0d7a6678f86193be2a48e5c05dc1ac7cb2b2bf854a1dbcc1fc16b9dbe2d90e56`
- Commit named in `approval-freeze.md` of this package: `61270085f03ecd53b2fa25e345103fb23864603f`. The files changed since, by the approved repair: commit `8c6bf93752ff1f81f996b6b93f315e015e22f47b`.
- sha256 of `raw.sha256`: `2f70cc1046708b6080c7bee630362b6dcd1781d9eb665a94c336337aa6fef258`

## Files kept out of git

| File | sha256 |
|---|---|
| `cases.jsonl` | `11dc21f05d351653ac9179ca99fdd4596de13d661a6f01532e46e1825bc827cd` |
| `prs.jsonl` | `14cf8ea96648538918e0fc2f315a9c41e9125cd06f67a8fb889939829ffd7acd` |
| `raw.sha256` | `2f70cc1046708b6080c7bee630362b6dcd1781d9eb665a94c336337aa6fef258` |
| `reader-cases.sha256` (may enter git by size, not staged) | `b6972d8453bbbe0519f1b99a5b79442a4fc98ab703b6898fc2ceeac3eda6fefa` |
| `raw/` (ignored by git) | every file listed with its sha256 in `raw.sha256` |

## Keep this worktree

The folder `raw/` is `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/raw/`. The last run's data exists only in this worktree and is needed by parts 4 to 8. The worktree must not be removed before the folder is copied. (`/home/coder/.local/state/exp-backups/1673-round1/` holds the first run only.)

## Statements

Nothing was written to GitHub by any collector command (read requests only). The experiment called no model. No label exists and no draw was made.
