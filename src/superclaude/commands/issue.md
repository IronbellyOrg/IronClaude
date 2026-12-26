---
name: issue
version: "1.2.0"
description: "Claim a GitHub issue on the origin repo (assign it, check its accuracy, write a summary and a next-step prompt, then create an Orca worktree and hand it to the coordinator, which starts an agent in it) or create a templated issue with a GitHub issue type, the Complexity and Priority issue fields and a mode label"
category: workflow
complexity: advanced
mcp-servers: [litellm, auggie, codegraph]
personas: [analyzer]
argument-hint: "--claim <number|url> [--pipeline worktree|full|none] [--submit] [--stage research|spec|plan|implement|debug] [--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]] | --create \"<description>\" [--depth quick|standard|deep] [--mode feature|bug] [--type <type>] [--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]]"
---

# /sc:issue: GitHub Issue Claim and Create

Two modes on the repository that `origin` points at:

- `--claim` takes an existing issue: assigns it to you on GitHub and, when one exists, on its ClickUp task; checks whether the issue text is still accurate against today's code and the pull requests merged since it was opened; writes a summary and a next-step prompt under `.dev/issues/<N>/`; posts two marked comments; then, unless `--pipeline none`, creates (or reuses) the Orca worktree `issue-<N>` and writes one handoff record for the project's primary coordinator, which starts the one Claude Code agent in that worktree at the `--pipeline` level (the claim itself starts no agent). Orca must be running (STOP `E-ORCA-REQUIRED` otherwise, before anything is assigned or posted). The claim first reads the issue's GitHub "blocked by" links and stops with `E-BLOCKED`, naming each open blocker, while any is open (before anything is assigned or posted); a list that cannot be read does not stop the claim, and its final output says the check could not run. The levels: `worktree` stops at a plan until a prompt whose first line is `/sc:implement` or `/task` approves the Skill call (whoever sends it; a commit or a push is never unlocked). `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value. `none` stops after the comments: it creates no worktree and launches no agent. Level `full` with `--submit` is started by the coordinator like the other governed levels (contract amendment A5, approved on 2026-12-03, issue 771). With no `--pipeline` the claim picks `worktree` or `full` from the issue (the rule is in the skill, `refs/claim.md`). Nothing ever merges. When the launch-level guard is missing or not effective the coordinator's `enforce` step refuses the start with `W-ENFORCEMENT-ABSENT` (no agent starts); the coordinator installs the L2 pre-push hook in the clone's shared hooks directory, and when that hook is not in effect it warns with `W-L2-ABSENT` and the start continues (the IR-7 refusal arrives switched off in the separate last #441 commit, `IR7_REFUSE = False`). The ship gate is open: OB-H1 items 1 and 5, OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and a governed claim (`worktree` or `full`) may be used on a real issue. Still NOT observed: OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits, and the guard can over-block (a finding, not a failure). The evidence and the full list are in `sc-issue-launch-level-hook.md`, section 19.8. With `--prepare` and no `--pipeline` the claim runs at level `none`: a manual start at `worktree` or `full` would write a handoff the coordinator never adopts, and that open handoff would block the watcher's later claim of the issue.
- `--create` turns a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity and Priority issue fields, a mode label and, by default, the watcher's `issue-watch:trigger` label (each label only when the repository has it; assignment, Status and Pipeline still need `--prepare`). Before it posts, it checks every existing issue of the repository (every issue is screened and the whole body of every flagged one is read, with no limit on either) and sorts each flagged one into Duplicate, Overlap, Related, Blocked by or Blocks; it never posts a Duplicate. GitHub only: no ClickUp task.

Both modes post directly to GitHub; nothing is shown for approval first. The one exception is `--create`: it stops for exactly one question only when the draft contradicts your own description, instruction or flag, when an existing issue is a Duplicate of the new one, or when one overlaps it (an Overlap), and never for added material.

For issues filed through `/sc:issue --create`, its four templates replace the template choice of rule 10 in the distributed `CLAUDE.md` (Lite `ISSUE-HANDOFF.md` / `ISSUE-BACKLOG.md`, Standard `ISSUE-STANDARD.md`, Full `ISSUE-FULL.md`); rule 10 still picks the tier by complexity and scope (`ISSUE-TIERS.md`) and governs issues filed without `/sc:issue`.

## Triggers

Explicit only: the user types `/sc:issue --claim ...` or `/sc:issue --create ...`.

## Usage

```text
/sc:issue --claim <number|url> [--pipeline worktree|full|none] [--submit] [--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]]
/sc:issue --create "<description>" [--depth quick|standard|deep] [--mode feature|bug] [--type <type>] [--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]]
```

## Options

| Flag | Mode | Default | Values | Meaning |
|---|---|---|---|---|
| `--claim` | claim | - | issue number (`302`, `#302`) or issue URL on the origin repo | Claim this issue |
| `--create` | create | - | free text, or `@path` to a file holding the description | Description of the feature or bug |
| `--depth` | create | `quick` | `quick`, `standard`, `deep` | How hard the command checks the flags and fills the body |
| `--mode` | create | chosen by a worker when omitted | `feature`, `bug` | Picks the feature or bug template, the Feature or Bug issue type and the `enhancement` / `bug` label |
| `--type` | create | chosen by a worker when omitted | `cicd`, `command`, `skill`, `agent`, `hook`, `cli`, `core`, `docs`, `tests`, `install`, `other` | Area of the change; a feature in `tests` gets the issue type Test, otherwise the area is recorded in `flags.md`; no label is applied for it |
| `--pipeline` | claim | `full` or `worktree`, picked from the issue | `worktree`, `full`, `none` | How far the coordinator-started agent goes. Omitted means the level is picked from the issue: a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree` (the rule is in the skill, `refs/claim.md`). `worktree` and `full` create the worktree and write a handoff, and the coordinator starts the agent in it; `none` creates no worktree and launches no agent |
| `--submit` | claim | off | no value | Only with `--pipeline full` (an explicit `--pipeline full` is still required): the agent also commits, pushes a feature branch to `origin` and runs `/sc:pr-submit --monitor 3`. Never merges |
| `--stage` | claim | none (the recommended chain) | `research`, `spec`, `plan`, `implement`, `debug` | The Project Status the issue is in; the issue watcher sends it. Step 1 of the next steps becomes that stage's command, and the claim skips `/sc:recommend` (`recommend.md` says so; without `--stage` the claim still runs it) (`/sc:research`, `/sc:design` or `/sc:brainstorm`, `/sc:workflow`, `/sc:implement` on the issue's existing tasklist, `/sc:troubleshoot`; `--fix` only with `--pipeline full`). Valid with every `--pipeline` value; the work agent's last step is writing `.dev/issues/<N>/result.md` |
| `--prepare` | both | off | no value | The person's yes to the four setup writes for this issue: assign it, apply the watcher's trigger label, set the Project Status, set the Project Pipeline (on `--create` the trigger label is already requested by default). It never sets `Approved` and records no grant row or approval. With `--claim` and no `--pipeline` the claim runs at level `none` |
| `--prepare-status` | both | not requested | `backlog`, `research`, `spec`, `plan`, `debug`, `ready` | The Project Status to set; only with `--prepare`. It is set only when the current Status is empty or Backlog. `implement`, `in-progress`, `in-review` and `done` are not settable |
| `--prepare-level` | both | not requested | `none`, `worktree`, `full`, `full-submit` | The value of the Project's `Pipeline` field that the watcher reads later (`full-submit` is the option Full Submit); only with `--prepare`. It is not `--pipeline` |

There is no repository option (the repo is always `origin`), no dry-run option and no preview option.

A person who types `--claim` with no `--pipeline` gets the picked level, and an explicit `--pipeline` always wins. The issue watcher never relies on the default: it passes the `--pipeline` value of the issue's Pipeline field (`none`, `worktree`, `full`, or `full` with `--submit` for Full Submit), with the `--stage` of the issue's Status. `--submit` still needs an explicit `--pipeline full`.

## STOP rules (checked before Activation)

- Exactly one of `--claim` / `--create` is required. Both or neither: STOP and print the Usage block.
- `--depth`, `--mode` or `--type` together with `--claim`: STOP `E-CREATE-ONLY-FLAG` ("--depth, --mode and --type apply to --create only").
- An unknown value for `--depth`, `--mode` or `--type`: STOP and list the allowed values from the Options table.
- An empty `--create` description (or an `@path` file that is empty or missing): STOP ("--create needs a description").
- An empty `--claim` argument: STOP and print the Usage block.
- `--pipeline` or `--submit` together with `--create`: STOP `E-CLAIM-ONLY-FLAG` ("--pipeline and --submit apply to --claim only").
- A `--pipeline` value that is not `worktree`, `full` or `none`, or `--pipeline` with no value: STOP and list those three values.
- `--submit` with a value, without `--pipeline full`, or with no `--pipeline`: STOP `E-SUBMIT-NEEDS-FULL` ("--submit needs --pipeline full").
- `--stage` together with `--create`: STOP `E-CLAIM-ONLY-FLAG` ("--stage applies to --claim only").
- A `--stage` value that is not `research`, `spec`, `plan`, `implement` or `debug`, or `--stage` with no value: STOP and list those five values.
- `--prepare-status` or `--prepare-level` without `--prepare`, or `--prepare` with a value: STOP `E-PREPARE-NEEDS-FLAG` ("--prepare-status and --prepare-level need --prepare").
- A `--prepare-status` or `--prepare-level` value outside its list, or either flag with no value: STOP and list the allowed values from the Options table.
- `--prepare-status implement`, `in-progress`, `in-review` or `done`: STOP `E-PREPARE-STATUS-NOT-SETTABLE` ("setup sets only Backlog, Research, Spec, Plan, Debug or Ready; the watcher and the coordinator move the others").
- `--prepare-status ready` with `--prepare-level none`: STOP `E-PREPARE-READY-NEEDS-LEVEL` ("a Ready issue with no Pipeline never starts").
- `--claim --prepare` with an explicit `--pipeline worktree` or `--pipeline full` (so also with `--submit`): STOP `E-PREPARE-PIPELINE-CLASH` ("--prepare leaves the start to the watcher; a manual launch would block its claim (handoff-open)"). `--pipeline none` is accepted.

## Examples

```text
/sc:issue --claim 302
/sc:issue --claim https://github.com/<owner>/<repo>/issues/302
/sc:issue --claim 302 --pipeline worktree
/sc:issue --claim 302 --pipeline none
/sc:issue --claim 302 --pipeline full
/sc:issue --claim 302 --pipeline full --submit
/sc:issue --claim 302 --pipeline worktree --stage plan
/sc:issue --create "The sync check misses deleted skill files" --mode bug --type cli --depth standard
/sc:issue --create @notes/new-command.md --depth deep
/sc:issue --create "<description>" --mode feature --type cli --prepare --prepare-status research --prepare-level worktree
/sc:issue --claim 773 --prepare --prepare-status research --prepare-level full
/sc:issue --claim 773 --prepare
```

## Outputs

Every file starts from a template of the skill and stays under `.dev/issues/`:

| Mode | Directory | Files |
|---|---|---|
| claim | `.dev/issues/<N>/` | `scout.md`, `clickup.json`, `accuracy-check.md` (posted), `issue-summary.md` (effort in hours), `analysis/analyze-<scope>.md` (only when the issue is out of date), `recommend.md`, `next-steps.md`, `launch-prompt.md` (the work agent's instructions; not written for `--pipeline none`), `claim-comment.md` (posted), `handoff/<id>.json` (the handoff record the coordinator reads; never copied into the worktree; not written for `--pipeline none`), `worktree.json` (the worktree path and the launch record of the retired manual `launch` path; never copied into the worktree; not written for `--pipeline none`), `launch-result.json` (the legacy file of the retired manual `launch` path, holding its launched or failed JSON; the claim no longer writes it; never copied into the worktree; not written for `--pipeline none`), `prepare.json` (the setup helper's result; written only with `--prepare`) |
| create | `.dev/issues/draft-<YYYYMMDD-HHMMSS>-<slug>/`, renamed to `.dev/issues/<N>/` once the issue exists | `description.md`, `scout.md`, `related-issues.md` (one ruling for every flagged issue), `related-comment.md` (posted or edited on an existing issue only when you chose to comment there), `flags.md`, `issue-body.md` (posted), `draft-notes.md` (added material and assumptions are kept there, in the body, and printed in the final output), `create-review.md` (posted only when a standard or deep check disagrees with your flags), and `prepare.json` (the setup helper's result; written only with `--prepare`) |

After a claim, the agent the coordinator starts works from `.dev/issues/<N>/launch-prompt.md` and `next-steps.md` in the worktree, in order, after the `/model` line `next-steps.md` starts with. With `--pipeline none` no worktree is created and no agent is launched: open `.dev/issues/<N>/next-steps.md` in this checkout and run its commands in your own session.

Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to resolve. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`. A later claim of the same issue and stage, after the earlier round is `settled`, writes new claim files (level `none`) or a new handoff record (the other levels), and the coordinator's `adopt-create` opens the next round (at most 3 rounds of one issue and stage; beyond that a person decides, and the coordinator passes that person's quoted words, their date and their source to `adopt-create`, which stores them in the adoption row); the claim itself runs no `adopt-create`.

## Boundaries

**Will:**
- Resolve the repository from the `origin` remote only.
- Spawn tier-pinned worker agents for every lookup, accuracy check and draft, and Bash-free judging agents for the related-issue check of `--create`.
- Write every artifact under `.dev/issues/` from a template.
- On claim: assign the issue, assign the ClickUp task when `CLICKUP_API_TOKEN` and `CLICKUP_WORKSPACE_ID` are set, post or update the accuracy-check and claim comments and, unless `--pipeline none`, create or reuse the Orca worktree `issue-<N>` and write one handoff for the coordinator, which starts the one agent in it at the chosen level (`--pipeline none` stops after the comments, with no worktree). Nothing is ever merged.
- On create: set the issue type, the Complexity field and the Priority issue field (taken from the `## Priority` line of the body, which is a copy of the field), apply the mode label and the `issue-watch:trigger` label, each only when it already exists in the repo, and list everything it could not set. It also sets the Project's Priority field and prints a check that the field, the Project field, any priority label and the body agree; labels are compared, never written.
- On create: check the existing issues first, record Blocked by and Blocks relationships through GitHub's issue dependency endpoint (a refused write is listed and never stops the run), and comment on an existing issue only when you choose that.
- With `--prepare`: assign the issue, apply the watcher's trigger label when the repository already has it, set Status and Pipeline on the issue's existing live Project item, read each back, and list everything it could not set.

**Will Not:**
- Run `/sc:implement`, `/task`, a commit, a push or `/sc:pr-submit` itself (the coordinator-started agent may, at the level the user chose).
- Create labels, issue types, issue fields, ClickUp tasks, or interact with any repository other than `origin`.
- Write any issue field other than Complexity and Priority.
- With `--prepare`: write the `Approved` field, record a grant row or any approval; add an issue to a Project; create a Project field or option; move a Status that is neither empty nor Backlog; set Status or Pipeline on an approved issue.
- Stage or commit `.dev/issues/`.
- Pass an Orca link flag.
- Merge anything.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:issue-protocol

Do NOT proceed with protocol execution using only this command file.
The full behavioral specification is in `~/.claude/skills/sc-issue-protocol/SKILL.md`.

## Related Commands

| Command | Difference |
|---|---|
| `/sc:recommend` | Picks the next-step chain that a claim writes into `next-steps.md`; skipped when the claim carries `--stage` |
| `/sc:brainstorm`, `/sc:design`, `/sc:workflow`, `/sc:implement`, `/sc:troubleshoot` | The next-step commands a claim recommends; the coordinator-started agent runs them at the chosen level, or you run them from this checkout's `.dev/issues/<N>/` after `--pipeline none` |
