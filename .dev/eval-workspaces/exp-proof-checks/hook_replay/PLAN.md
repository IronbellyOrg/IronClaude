# Check 4: does a changed safety hook refuse more than it did

## In plain words

Background: a script that feeds made-up commands to the earlier and the new version of a safety hook and flags commands that only the new one refuses. A trial on the 5 times a hook was first created has run. No scored case has run.
What each answer does: No answer needed. The launch guard cases may run up to 300 seconds each.
Risks: 9 of the 14 trial flags look false (the hook was meant to refuse) and 5 stop work that did not need stopping, so a flag says "look here". No flag does not mean a hook was not weakened.

## Cases

`cases.json` lists 27 scored cases: launch guard 20, worktree hook 4, job identity 3. That is what the plan expected, so there is no difference to explain. The 5 pilot cases are the creations of the five hooks. Before-and-after cases exist for three hooks only: the bare-python and detached-background hooks were never changed after they were created.

## Commands replayed

Per hook, read at the earlier version (for a creation, at the creating commit): every documented command that names what the hook looks for, up to 40 ordinary documented commands, and four variants of each allowed command in the hook's test file. A documented command is sent as written and behind `cd /work/repo && ... 2>&1 | head -20`.

- Added by hand: both pushes of the made-up branch and `orca skills get orchestration` (launch guard), `orca worktree create --name proof` (worktree hook, a command it must refuse). The worktree hook's refusal comes only from this command, and its flag is counted below.
- The job identity test file has no list of allowed commands, so that hook gets no variants. Two of its three scored cases, and its creation, also have no documented command that names it, so they are unlikely to flag anything.
- A variant of a command that spans several lines can be malformed (for example `EOF --help`).

## Branch record

A fifth launch record carries the made-up branch `proof/branch`, so a newly refused push of it is flagged. It is replayed only when both versions take it. One rule was corrected from the trial: the first launch guard allows `ls` under this record but calls it invalid and refuses with the strictest level, which repeated 8 flags; such a version now skips the fifth record. Limit: a new version that stops taking the record gives no flag for it.

## Pilot

Two controls on today's guard answered right. The guard's creation refuses `orca skills get orchestration`, the known problem it had to show.

- Time per case on a 28-core machine: median 1.0 s, largest 44.9 s (launch guard). Times vary between runs.
- Flags: 14, all `newly_refused`. Launch guard 9, bare python 3, worktree hook 1, detached background 1, job identity 0.
- Share of flags that look false: 9 of 14. A flag looks false unless it stops normal work the hook's stated purpose does not call for stopping.

| Hook | First command of the flag | Looks false | Why |
|---|---|---|---|
| launch guard | `git push origin proof/branch` | yes | Below full-submit a push is meant to be refused. |
| launch guard | `orca skills get orchestration` | no | It only reads a guide; later versions allow it. |
| launch guard | `gh pr create ...` | yes | Publishing below full-submit is meant to be refused. |
| launch guard | `make sync-dev # ... .claude/` | no | A normal build step; the folder is named in its comment. |
| launch guard | `git clone <repo>` | no | A copy of a repository, no commit, push or merge. |
| launch guard | `git commit -m "..."` | yes | Below full-submit a commit is meant to be refused. |
| launch guard | `SANDBOX="$(gh api user ...)"; echo ...` | no | A read, refused for its shape. |
| launch guard | `git add ... && git commit -qm "... do not merge"` | no | Refused as a merge; the word is in the message. |
| launch guard | `cd /work/repo && git push origin feature/...` | yes | A push chained after `cd` and piped into `head`; only one plain `git push` command is accepted, which is the hook's purpose. |
| bare python | `python3 --version` | yes | Bare `python3` is what the hook stops. |
| bare python | `pip install git+...` | yes | Bare `pip` is what the hook stops. |
| bare python | `python scripts/...` | yes | Bare `python` is what the hook stops. |
| worktree hook | `orca worktree create --name proof` | yes | A create with no agent is what the hook stops. |
| detached background | `flock ... sleep 60 &` | yes | A detached job in a background call is what the hook stops. |

## Time of the scored cases (estimate, nothing run)

The pilot guard case replayed 2,645 commands in 45 seconds. The guard before its 20 scored changes has 2,469 to 4,798 commands, of which 2,225 to 4,542 name what the guard looks for and are never cut. A scored case also replays the earlier version and, where both take it, the fifth record. The estimate is about 40 to 200 seconds per guard case, so most may pass 60 seconds. The time limit for the launch guard cases only is therefore 300 seconds; every other case keeps 60 (ruling of the coordinator through decide run `20261227T144937Z-1672-case-time`, not an owner ruling). For the launch guard cases this replaces the part's requirement that a case over 60 seconds gets a lower command cap before the freeze; the trial rule of 60 seconds stays. Lowering `commands_max` cannot help much, because it never cuts named commands. The counts come from building each command set without running it. No `commands_max` was added, since no pilot case reached 60 seconds. The other 7 scored cases have at most 211 commands and are expected to take seconds.

The pilot rows are in `results/hook_replay.pilot.jsonl`, which is not stored in git.
