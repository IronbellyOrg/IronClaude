# Iteration 4: the work files

Generated Tue 15 Dec 2026 19:58 Central from the iteration plan. The planning run lives in the IronFlow repository at `.dev/research/release-planning-20261127/`; paths such as `plan/...` and `scripts/...` named in these files' header lines are in that folder, not in IronClaude. Iteration 4 runs Monday 7 to Sunday 20 December. Its stories are in several repositories; the files all live here in IronClaude, and each story file names its repository and base branch. Open issues of Iteration 3 were carried into Iteration 4 on 4 Dec; on 4 Dec Leandro left the project and his stories went to William, Ryan and Clay, and on 15 Dec William left the iteration and all his stories went to Clay and Ryan.

## How each owner starts

Start after Clay merges the release from `integration` to the production branch, currently `master`. Update your IronClaude checkout of `master`, open your file below and paste section 1 (the kickoff prompt) into a new Claude session there. Nobody needs to pull `integration` to get these handoffs. That session leads your epic: it reads the file, starts one agent per eligible lane and gives each agent its story file. Story development bases remain separately specified; this delivery change does not authorize pushing to a base branch.

| Owner | Epic | File | Stories | Lanes that start now |
|---|---|---|---|---|
| Ryan | E1 | `epics/E1-ironbelly.md` | 53 | 45 |
| Clay | E2 | `epics/E2-clayphi.md` | 71 | 51 |

## What is in this folder

| Path | For | What it holds |
|---|---|---|
| `epics/<epic>-<owner>.md` | the owner's lead session | kickoff prompt, what the owner approves, epic goal, how to run it, lanes, between people, the story workflow, every story in order |
| `features/<epic>.md` and `features/<feature>.md` | each owner | feature index and one linked file per category, with links to every story |
| `stories/<number>.md` (IronClaude) or `stories/<repo>-<number>.md` (other repositories) | the agent of one story | that story's start check, decisions, route and steps, self-contained |
| `stories.json` | scripts | the same facts as data, one record per story |
| `WORK-MAP.md`, `work-map.json` | people planning | the reviewed map the files are built from |

## Not automatic yet

- **Launching agents from the claim.** The launch gate opened on 25 Nov (pull request 851), but a launched claim cannot carry a story's decisions into its agent, so each story's agent still runs `/sc:issue --claim <issue> --pipeline none` in a worktree the lead made and adds the decisions itself.
- **Worktree cleanup.** Since 26 Nov the story workflow ends with `/sc:worktrees retire issue-<issue>` after closeout (section 7, step 13). A lead that started earlier should re-read section 7 of its epic file from the newly released `origin/master` copy.
- **Carrying decisions into a launched agent.** The claim has no way to take a story's decided answers, so the agent appends them to the claim's `issue-summary.md` itself (story workflow, step 4).
- **GitHub "blocked by" links.** The claim reads them since #848 (merged into `integration` on 25 Nov) and stops with `E-BLOCKED` while a blocker is open, but only in a workspace whose installed IronClaude has that change (it reaches the workspace image through `master`). Every start check also reads the prerequisite issue's state directly (`gh issue view <issue> --json state`), so the order holds either way.
