# Claim mode (`/sc:issue --claim <number|url>`)

Loaded at the start of claim mode. `<R>` is the origin repo (`owner/repo`), `<N>` the issue number, `<D>` = `.dev/issues/<N>/`, `<skill base>` the directory that holds this skill's `SKILL.md`.

Spawn workers with `subagent_type: issue-worker-t<N>` and never pass the `model` parameter.

Workers are `~/.claude/agents/issue-worker-t3.md`, `~/.claude/agents/issue-worker-t2.md` and `~/.claude/agents/issue-worker-t1.md` (Claude Code reads the project `.claude/agents/` copy first when one exists). Load `refs/tiers.md` before the first spawn. A worker that needs a codebase pass runs `/sc:analyze` by following `~/.claude/commands/sc/analyze.md` (project `.claude/commands/sc/analyze.md` in a checkout). Every file under `<D>` starts as a copy of its template under `templates/`.

Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or starts with `repos/<R>/`, never a brace placeholder. Only the orchestrator writes to GitHub or ClickUp.

## Wave 0: prerequisites (orchestrator)

1. Resolve `<R>` and `<N>` in one call:
   `uv run --no-project python "<skill base>/scripts/origin_repo.py" --claim "<argument>"`
   It reads only the `origin` remote and prints `{"repo": "<owner/repo>", "number": <N>}`. Exit 1 = STOP `E-NO-ORIGIN` (no `origin`, or not a GitHub URL). Exit 3 = STOP `E-FOREIGN-REPO` (a URL naming any repo other than origin, B10). Exit 4 = STOP `E-NOT-AN-ISSUE` (a `/pull/<N>` URL, or not an issue number or URL). Print the script's stderr line with the STOP.
2. `gh auth status` must succeed; else STOP `E-GH-AUTH`.
3. Orca check: `uv run --no-project python "<skill base>/scripts/orca_worktree.py" preflight`. It prints `{"ok": true}` or `{"ok": false, "detail": "..."}`. `ok: false` is STOP `E-ORCA-REQUIRED`: print "/sc:issue --claim needs Orca running; start Orca and re-run" and then the script's `detail`. This is the only Orca call before Wave 7. It also runs for `--pipeline none`, which makes no later Orca call: Orca stays a dependency of every claim (design rule P1), so a claim never posts anything while Orca is down.
4. Resolve the default branch `<B>` with `gh repo view <R> --json defaultBranchRef -q .defaultBranchRef.name` (the repo is named explicitly).
5. Create `<D>`.

No GitHub or ClickUp write happens before Wave 3, and none happens before the Orca check passes.

## Wave 1: lookup (issue-worker-t3, B13)

Spawn `issue-worker-t3` before doing any lookup yourself, with the job "claim lookup", `<R>`, `<N>`, `<B>` and `<D>`. The worker:

- runs `gh issue view <N> --repo <R> --json number,title,body,state,assignees,labels,comments,createdAt,url,author` and `gh api user -q .login`;
- lists pull requests merged since `createdAt` with `gh pr list --repo <R> --state merged --search "merged:>=<createdAt date>" --limit 200 --json number,title,mergedAt,files,url` (gh's default limit is 30) and records in `scout.md` whether the result reached the 200 limit;
- runs `git fetch origin` (origin only; no other remote is added or fetched), then `git log --since=<createdAt> --name-only origin/<B>` for the recent commits on the default branch;
- finds an earlier claim by this user: a comment authored by the current login whose body contains `<!-- sc:issue:claim -->`, and likewise `<!-- sc:issue:accuracy-check -->`. The comment ID used for editing is the number after `#issuecomment-` in that comment's `url`. When more than one comment carries the same marker, the latest one is used;
- writes `<D>/scout.md` from `templates/scout-report.md` (claim section): state, `url`, `is_pull_request` (true when `url` contains `/pull/`), assignees, current login, earlier comment IDs, the merged pull requests and changed files since creation and whether that list was truncated, a first complexity guess (`simple|medium|complex`) and a type guess (`feature|bug`), each with a one-line reason;
- returns the path.

Worker returns no file or an empty one: retry that worker once, then STOP `E-WORKER-NO-OUTPUT` naming `<D>/scout.md`.

## Wave 2: edge cases (orchestrator reads `<D>/scout.md`)

Checked in this order; every STOP here makes no GitHub, ClickUp or Orca write (B9):

1. `is_pull_request` is true -> STOP `E-NOT-AN-ISSUE`: "#N is a pull request, not an issue; not claimed."
2. `state` is `CLOSED` -> STOP: "Issue #N is closed; not claimed."
3. Assigned to anyone other than the current login -> STOP: "Issue #N is assigned to @<login>; not claimed."
4. Already assigned to the current login -> continue (re-claim is allowed and idempotent).
5. Blocker check (read only; it runs before the first write of Wave 3): run `gh api --paginate repos/<R>/issues/<N>/dependencies/blocked_by --jq '.[] | select(.state == "open") | "#\(.number) \(.html_url)"'`. Apply the outcomes in this order. First, any output line that matches `^#[0-9]+ https://` is an open blocker, whatever the exit status: STOP `E-BLOCKED`: "Issue #N is blocked by open issue(s): <each #number and link>; not claimed." Second, otherwise a non-zero exit (for example no access or an endpoint that is not served) or any output that does not match means the check could not run: continue, and hold the line `Blocker check: could not run (<reason>); the claim went ahead without it.` for the final output; when a later step STOPs the claim, print that line before the STOP message, so the skipped check is never hidden. Third, otherwise there are no open blockers (no output, or only closed ones): continue as today. The check applies to a re-claim and to every `--pipeline` value.
6. Earlier claim or accuracy-check comment IDs present -> remember them; Wave 6 edits those comments instead of posting new ones (B9, D18).

## Wave 3: assign (orchestrator)

1. `gh issue edit <N> --repo <R> --add-assignee @me`. Failure -> STOP `E-ASSIGN-FAILED`; ClickUp is not touched and no comment is posted.
2. Run the ClickUp script and write its stdout to `<D>/clickup.json`:
   `uv run --no-project python "<skill base>/scripts/clickup_claim.py" --issue-url <url> --issue-number <N> --repo <R> > "<D>/clickup.json"`
   Every outcome it prints (`assigned`, `already_assigned`, `skipped`, `not_found`, `ambiguous`, `error`) is non-fatal and is reported in the claim comment. `error` with reason `page_cap` means the search reached `CLICKUP_MAX_PAGES` before the last page, so nothing was assigned; the claim comment says so and names the remedy (raise `CLICKUP_MAX_PAGES` or set `CLICKUP_LIST_IDS`). Exit 2 means the skill passed bad arguments: STOP and print the script's usage message; the GitHub assignment stays. Never print, echo or inline `CLICKUP_API_TOKEN`.

## Wave 4: accuracy check and summary

Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` sizes the issue `complex` (default D8), with the job "accuracy check and summary", `<R>`, `<N>` and `<D>`. If the `issue-worker-t1` spawn fails because `claude-gw-tier1b` is not served to this user, retry the same job once with `issue-worker-t2` (T1 -> T2 fallback, `refs/tiers.md`). This happens in Wave 4, after the Wave 3 assignment, so it must not be a STOP. The retry's spawn prompt tells the T2 worker to begin `accuracy-check.md` and `issue-summary.md` with `Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.`; keep that line when posting the accuracy-check comment. Only when the T2 fallback is not served either is it STOP `E-TIER-UNAVAILABLE`. The worker assumes the issue text is out of date and:

- checks each concrete claim in the issue body and comments (paths, symbols, behaviours, flags) against today's code, and checks each merged pull request and changed file from `scout.md` for relevance;
- writes `<D>/accuracy-check.md` from `templates/accuracy-check-comment.md` with the verdict `current` or `out_of_date` and the evidence for each changed claim;
- when `out_of_date`: runs `/sc:analyze` on the paths the issue touches (`--depth deep` when complex, no `--depth` otherwise) and saves the report as `<D>/analysis/analyze-<scope>.md` (`<scope>` in this file name is the last segment of the main path the issue touches; no file under `<D>/analysis/` has a name that starts with analysis, report, summary or findings);
- always writes `<D>/issue-summary.md` from `templates/issue-summary.md`: what the issue asks for, the relevant files and systems (the cheatsheet), type, complexity, the effort estimate in hours using the rubric below (B3), the one `spec-route: design|brainstorm — <reason>` line (`design` only when the complexity is Simple or Medium and the issue states an acceptance criterion; anything else, and every Complex issue, is `brainstorm`, which hands off to `/sc:design`), and links to anything under `<D>/analysis/` (default D22);
- returns both paths.

Missing or empty file: retry the worker once, then STOP `E-WORKER-NO-OUTPUT` naming the missing path.

### Effort and complexity rubric (default D5)

| Complexity | Rule |
|---|---|
| simple | up to 4 hours of work in one area |
| medium | over 4 and up to 16 hours |
| complex | over 16 hours, or more than one subsystem, or a security or data-migration change |

Effort is always recorded in hours.

## Wave 5: next steps (orchestrator)

Load `refs/chains.md`.

1. Without `--stage`: invoke `Skill sc-recommend` with the goal format of `refs/chains.md`: issue URL, type, complexity, the summary path and the default chain row for that type and complexity as the suggested route. `/sc:recommend` picks the starting chain and depth (B4). Save its output verbatim to `<D>/recommend.md` from `templates/recommend-record.md`. With `--stage <stage>`: do not invoke `Skill sc-recommend` (the watcher sends `--stage` only after the issue's Project Status says where to start, so a recommended chain would be thrown away); write `<D>/recommend.md` from `templates/recommend-record.md` as the title plus the single line `Skipped: --stage <stage> sets step 1 (the Project Status names the starting command).` with `<stage>` filled in, and no goal or output block.
2. Write `<D>/next-steps.md` from `templates/next-steps.md`: the `/model` tier line first (simple -> `claude-gw-tier2`, medium and complex -> `claude-gw-tier1b`, with the note to use `claude-gw-tier2` when `claude-gw-tier1b` is not in the user's `/model` list, default D6), then the commands in order with their flags and the inputs each needs (`@.dev/issues/<N>/issue-summary.md`), the effort estimate, and, when `/sc:recommend` chose differently from the default row (never for a `--stage` claim), one line naming the default row and why it was not used (default D23). When `/sc:recommend` asks a question or finds no route, record that in `recommend.md` and use the default row, saying so (a `--stage` claim never calls it). With `--stage <stage>` (the watcher's per-Status prompt, `docs/designs/issue-watcher-status-pipelines.md`), step 1 is the stage's chain instead of the recommended chain, and the `Default row not used` line is not written. The stage commands are: `research` runs `/sc:research`, `spec` runs `/sc:design` (or `/sc:brainstorm` then `/sc:design`, by the `spec-route:` line the summary carries: `design` when the issue is well defined, else `brainstorm`, with the reason), `plan` runs `/sc:workflow` and stops at the tasklist package, `implement` runs `/sc:implement <tasklist path>` on the tasklist found by the tasklist locator below, and `debug` runs `/sc:troubleshoot` with `--fix` only at `--pipeline full` (at `worktree` without it). The level `<L>` (step 3) picks the chain: at levels `none` and `worktree` every stage runs only its own command and the run ends In review; at levels `full` and `full submit` the chains are: research alone; spec, plan, implement; plan, implement; implement alone; debug alone (the same table is in `refs/chains.md`, section "Stage chains by level"). The file also carries the lines `Stage: <stage>` and `Level: <level>` so a coordinator can read them. Only the implement stage, and the chains that reach it at level `full` or `full submit`, run `/sc:implement`; no other chain runs `/sc:implement` or `/task`.
3. Resolve the level `<L>`. When `--pipeline` was given, `<L>` is its value (an explicit value always wins) and no rule runs. When it was omitted, read `Type`, `Complexity` and `Effort estimate` from `<D>/issue-summary.md`. If any of the three cannot be read (a missing line, a value that is not one of the allowed words, or hours that are not a number), `<L>` is `worktree` and no other check runs; this check comes first, so a bug whose hours cannot be read also gets `worktree`. Otherwise `<L>` is `full` for a bug (every bug, including a complex one), `full` for a feature whose complexity is `simple` or `medium` and whose effort is 16 hours or less, and `worktree` for a feature whose complexity is `complex` or whose effort is over 16 hours. Hold one line and print nothing yet; the Final output prints it once, with the launch result: `Level: <L> (explicit)` for a given flag, or `Level: <L> (default: <reason>)` with the reason one of `bug`, `simple or medium feature of 16 hours or less`, `complex feature`, `feature over 16 hours` or `could not read type, complexity or hours`. `--pipeline none` prints no level line. The `--submit` check of the command has already run: `--submit` needs an explicit `--pipeline full`.
4. Set the plan boundary. `next-steps.md` carries the line `Plan boundary: after step <K>` under its title. `<K>` is the number of the last step before the first step whose command is `/sc:implement` or `/task` (default D7); when the first step is itself the implementation step the line reads `Plan boundary: before step 1` (so it does for the implement stage at level `worktree`). Level `worktree` stops there until a human approves; `--pipeline full` ignores the line.
5. Render the launch prompt, for `--pipeline` `worktree` or `full` (not `none`): `uv run --no-project python "<skill base>/scripts/orca_worktree.py" prompt --template "<skill base>/templates/launch-prompt.md" --level <L> [--submit] [--stage <stage>] --number <N> --repo <R> --source "<D>" --out "<D>/launch-prompt.md"`, where `<L>` is the level from step 3. It is written before Wave 7 so the copy into the worktree carries it. The script keeps an existing `<D>/launch-prompt.md` (it prints `status: kept`) only while `<D>/worktree.json` has a `launch` entry whose worktree still exists, because that agent reads the file; when the worktree was removed and replaced, it renders a fresh prompt for the new launch.
6. Do not run any of the steps of `next-steps.md` (B2): the launched agent runs them, at the level the user chose.

### Tasklist locator (implement stage)

The tasklist of issue `<N>` is the one package in the `to-do` folder of `.dev/tasks` (`.dev/tasks/to-do/<package>/`, holding `source.md`, `return-contract.yaml` and `<package>.md`) whose `source.md` has a line starting `# Summary: #<N> ` (with the space after the number) within its first five lines (the tier fallback summary may start with a "Handled by" line). Ignore a package whose `return-contract.yaml` says `status: failed` or `review_verdict: FAIL`. Exactly one package left: its tasklist is `.dev/tasks/to-do/<package>/<package>.md`. Zero or several: the run ends `blocked` and names the packages; nothing picks a tasklist by name pattern, date or guess. The locator needs no `result.md`, so it works from Backlog, Ready, a second Implement of an unfinished plan and right after the plan step of a Full chain: in a chain at level `full` or `full submit` the implement step runs the locator right after the plan step. A package that `/sc:implement` moved to `done/` is not considered, so a repeat Implement of a finished plan ends `blocked` and the owner plans again.

## Wave 6: post (orchestrator, directly, B1)

1. Accuracy-check comment, body `<D>/accuracy-check.md` (it ends with `<!-- sc:issue:accuracy-check -->`). If Wave 2 remembered an earlier accuracy-check comment ID, edit it:
   `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<D>/accuracy-check.md`
   otherwise post a new one:
   `gh issue comment <N> --repo <R> --body-file <D>/accuracy-check.md`
2. Claim comment: write `<D>/claim-comment.md` from `templates/claim-comment.md`: who claimed it, the ClickUp result from `clickup.json`, the summary overview, effort estimate, complexity, accuracy verdict, the first next step, and repo-relative links to `<D>/issue-summary.md`, `<D>/next-steps.md` and `<D>/analysis/` with the one-line note that they open on GitHub only after someone commits and pushes the files (default D9). It ends with `<!-- sc:issue:claim -->`. Edit the earlier claim comment with `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<D>/claim-comment.md`, or post it with `gh issue comment <N> --repo <R> --body-file <D>/claim-comment.md`.
3. A post or edit that fails -> STOP `E-POST-FAILED`; the files stay in `<D>`, and a re-run edits rather than duplicates because of the markers.
4. After both comments are posted, run Wave 7, then Wave 8, unless `--pipeline` is `none`: then the claim ends here, with no Wave 7 and no Wave 8 (no worktree is created, no agent is launched, no `<D>/worktree.json` is written). A STOP anywhere in Waves 0 to 6, including `E-POST-FAILED`, means no Orca call after the Wave 0 check. Do not stage or commit `.dev/issues/` (default D24).

Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to settle. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.

Coordinator handoff for `worktree` and `full`: from issue 949 the coordinator acts on these levels too, not only on `--pipeline none`. The claim starts no agent for them. It writes one durable handoff record (Wave 8) and ends. The project's primary coordinator then reads the record with `superclaude issue-pipeline handoff-show`, checks the three input files against their stored hashes, reserves the one start with `handoff-mark --to start-reserved`, runs `adopt-create`, `pending` and `brief.build`, and starts the only work agent in the issue worktree with `worker-start`, so every governed claim has exactly one Task and one Dispatch id. It reads the Run id and the Dispatch id from Orca (`worker-list`), never from a file the claim wrote. Level `full` with `--submit` (`full-submit`) is recorded the same way but stays refused until the owner approves contract amendment A5.

## Wave 7: worktree (orchestrator, no worker)

Does not run for `--pipeline none` (the claim ends after the comments). For `worktree` and `full` it runs after both comments are posted:

`uv run --no-project python "<skill base>/scripts/orca_worktree.py" worktree --repo <R> --number <N> --base origin/<B> --source <D>`

Read the one JSON object it prints: `status` (`created`, `reused` or `failed`), `path`, `branch`, `match_key`, `warning`, `detail`, `tracked_files` and `tracked_known`. Every failure is a warning, never a STOP: the assignment and the comments cannot be undone, so the claim `status` stays `success`. The script copies `<D>` into `<wt>/.dev/issues/<N>/` (it never copies `worktree.json` or `launch-result.json`) and writes `<D>/worktree.json`. The skill itself runs no `git worktree` command and no other `orca` command here. The create carries no agent flag (the copy and the pending record must come before the agent starts), so Orca opens one plain first tab: for a newly created worktree the script closes it itself after a successful copy, with `orca terminal list --worktree path:<wt> --json` and then `orca terminal close --terminal <handle> --tab --json`, only when exactly one terminal without an agent is listed and the create reply reports no setup and no default tabs. A reused worktree gets no `terminal` call. When it cannot close the tab it adds `W-FIRST-TAB-LEFT`, which never changes `status`. Remedy lines of the worktree warning codes (printed in the final output below):

| Code | Remedy line |
|---|---|
| `W-ORCA-LIST-FAILED` | check Orca, re-run the claim |
| `W-ORIGIN-BASE-MISSING` | `git fetch origin`, re-run |
| `W-ORIGIN-BASE-STALE` | `git fetch origin`, rebase in `<wt>` |
| `W-WORKTREE-CREATE-FAILED` | re-run; a finished create is reused |
| `W-WORKTREE-AMBIGUOUS` | remove the extra worktrees, re-run |
| `W-WORKTREE-STALE` | `git worktree prune`, then `orca worktree rm` |
| `W-WORKTREE-COPY-FAILED` | copy the named files by hand |
| `W-WORKER-SETTINGS-FAILED` | fix or remove the file named in the detail by hand, then restart that worker |
| `W-FIRST-TAB-LEFT` | close the plain tab in Orca by hand |

The worktree step also writes `<wt>/.claude/settings.local.json` with two keys, `promptSuggestionEnabled` set to `false` and `env.CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` set to `"false"`, so the input box of the worker started there is intended to show no grey suggestion text. An existing file is merged and never overwritten: every other key keeps its value. An invalid or unsafe existing file (not JSON, not an object, a symlink, tracked by git, or the main checkout) is left as it is and reported as `W-WORKER-SETTINGS-FAILED`. The file stays untracked because `.claude/*` is gitignored. A worker that is already running keeps its suggestions until it is restarted.

## Wave 8: handoff (orchestrator, no worker)

Runs only when `--pipeline` is not `none`. It never starts an agent: the claim runs no `launch`, no Orca agent start and no `pending`. It writes the handoff record of the worktree for the coordinator and ends the turn.

`superclaude issue-pipeline handoff-create <D> --issue <N> --repo <R> --stage <stage> --level <L> [--submit] --outcome ready --path <wt> --branch <branch> [--match-key <match_key>] --claim-started-at <UTC time of Wave 0> --first-tab <closed|left|unknown> --worktree-status <created|reused> [--warning <code>]... --launch-prompt <D>/launch-prompt.md --next-steps <D>/next-steps.md --issue-summary <D>/issue-summary.md`

`<L>` is the same level as in Wave 5 (`worktree` or `full`; `--submit` is passed with `full` and makes the stored level `full-submit`). Take the facts from the Wave 7 JSON: `path` is `--path`, `branch` is `--branch`, `match_key` is `--match-key` (omit the flag when Wave 7 returned none, as for a newly created worktree), `status` is `--worktree-status`, each warning of Wave 7 such as `W-FIRST-TAB-LEFT` is one `--warning`, and `--first-tab` is `left` when `W-FIRST-TAB-LEFT` was returned, `closed` for a newly created worktree whose tab the script closed, and `unknown` otherwise. The command reads the three input files and stores their path and sha256 itself.

`--claim-terminal` and `--claim-session` are passed only when the claim obtained its own handle from a source Orca names for that very terminal, never from a filter over a terminal list: the claim and the coordinator share one worktree, so a filter could select the coordinator's own terminal. Otherwise omit both; the coordinator then records the claim terminal closure as `blocked` with reason `claim-handle-unknown` and escalates it.

When Wave 7 `status` is `failed`, write the handoff anyway with `--outcome failed --reason <the Wave 7 warning code in lower case, for example w-worktree-create-failed>` and `--worktree-status none`, and leave out `--path`, `--branch` and `--match-key`. A failed or blocked handoff never starts an agent; a person settles it. The claim `status` stays `success`.

Read the one JSON object it prints: `status` (`written`, `already` or `blocked`; a closed refusal prints `refused:<reason>` and exits 1, and a held lock prints `lock-held, retry` and exits 75, which is run again once), `state`, `revision`, `reason` and `handoff_id`. `already` means an identical handoff exists and was left unchanged. `blocked` with reason `handoff-open` means an earlier handoff of this issue is not yet settled: write nothing else and report it. Every failure is a warning, never a STOP: the assignment and the comments cannot be undone, so the claim `status` stays `success`. A re-run of a claim that died after Wave 7 reuses the worktree through the existing reuse lookup (marker, record, basename, branch) and writes the handoff when none is open.

The `launch` subcommand of `orca_worktree.py` is a retired manual path. The claim does not run it; a person may still run it by hand, and it writes `<D>/launch-result.json` (the legacy file, with the JSON of a `launched` or a `failed` result) and a `launch` entry in `<D>/worktree.json`. A `launched` result of that manual path also carries `release` (a person runs `rm` in their own terminal on `sessions/<session id>` and `sessions/<session id>.ok` under the store `~/.claude/state/launch-level/`) and `layers` (`L1 guard: effective` and `L2 pre-push: owned (...)` or `L2 pre-push: <state> (<reason>; ...)`). Its warning codes stay documented here for that manual path. Remedy lines of those codes:

| Code | Remedy line |
|---|---|
| `W-LAUNCH-FAILED` | re-run the manual launch; the hand command is printed for reference (an agent started by hand is not governed by the hook) |
| `W-LAUNCH-NOT-CCSESSION` | this agent is NOT behind the ccsession shim, or could not be verified; close it. Orca's Claude command must be the ccsession-orca wrapper |
| `W-ENFORCEMENT-ABSENT` | the manual launch was refused and no agent was started; fix each condition the `detail` names (most are fixed by running `superclaude install`; a stale installed guard or registration needs `superclaude install --force`), then launch again |
| `W-L2-ABSENT` | the L2 pre-push hook is not in effect for this worktree, so the limits are enforced by the L1 guard only |

When a handoff for the issue is already open and the stage is `implement` (a re-armed claim), create no new handoff and write the file `continue.md` with the one line `continue: implement` into the worktree copy of the issue folder that Wave 7 made, `<wt>/.dev/issues/<N>/continue.md` (`<wt>` is the `path` Wave 7 printed), never into the claim checkout folder `<D>`. The coordinator reads `continue.md` from the worktree only.

Ship gate: open. OB-H1 item 1 (parent `session_id` in subagent payloads), OB-H1 item 5 (self-started turns wrapped), OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and the watcher's constant `GOVERNED_LEVELS_ALLOWED` is `True`: one boolean for all levels, so a governed claim (`--pipeline worktree` or `full`) may be used on a real issue. Still NOT observed: the `worker-start` path of a governed level (the coordinator start of this handoff); OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`. The observations of the handoff stay open next to the OB-H1 items, by their source ids: AC-12 (the argv shows `worker-start` and the `worker-list` row has a Dispatch id); AC-1 (at most one governed start, live count reported); AC-7 (a failed or blocked handoff starts nothing); AC-10 and the two-coordinator race (one start only); AC-11 (a second attempt writes a new file); a foreign agent in the worktree blocks the start (INV-001, INV-002); a stale session file does not raise the count (INV-009); three disagreeing sources reconcile in the order of authority (INV-010); a settled row in an unbound Run is seen (INV-016); the Run id is read back from Orca (INV-018). Also open: whether the launch-level guard accepts a coordinator-started agent at stage `implement` or level `full-submit`, where a session obtains its own terminal handle, whether a claim can read the watcher's `dispatch.json`, and which worktree holds the claim session that step H4 counts. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits. The guard can over-block (a finding, not a failure); run FS saw `SendMessage` refused inside `/sc:adversarial`, a quoted `.claude/` in a grep pattern refused as tamper, and a piped push of the feature branch refused as a push form. A prompt whose first line is `/sc:implement` or `/task` approves the Skill call, whoever sends it: the guard never reads who sent the turn. A commit or a push is never unlocked, so the risk is bounded. The evidence and the full list are in `sc-issue-launch-level-hook.md`, section 19.8.

## Final output (replaces "print the path and STOP")

Print, in this order:

1. The `next-steps.md` path. For `--pipeline none` print no `Worktree:` line (none was created), skip item 2 and print only the `--pipeline none` line of item 3. Otherwise print `Worktree: <path> (<status>)`, adding `, matched by <match_key>` when `match_key` is not null (a newly created worktree has none). For `match_key` `basename` or `branch` add "reused a worktree not created by /sc:issue". For `record` after `W-ORCA-LIST-FAILED` add "unverified: Orca could not be listed".
2. "`.dev/issues/<N>/` in the worktree is untracked: do not stage it" only when `tracked_known` is true and `tracked_files` is empty. When `tracked_known` is false, print nothing about tracking. Add "run `make sync-dev` there first" when `<wt>/.claude/` is absent and a step of `next-steps.md` needs a primitive that is not synced into the worktree.
3. The handoff result:
   - `written`: "Handoff written for <wt> (level <L>[, submit]); the coordinator starts the agent." Add, for a claim the issue watcher did not make (no watcher `claimed` entry exists, so the coordinator never adopts it): "No coordinator will start this agent; run the `launch` subcommand of `orca_worktree.py` by hand (`launch --number <N> --source <D> --level <L>`, only for level `worktree` or `full`; never pass `--submit` by hand, because the submit level stays refused until the owner approves contract amendment A5). The handoff written above stays open, because the manual launch does not settle it and a ready handoff cannot be settled by hand, so a later claim of this issue is blocked with `handoff-open` until the owner decides what to do with it." Print the `Level:` line of Wave 5 with this result. For `worktree`: "The agent stops at the plan boundary and waits for a person to approve the plan." For `full`: "It runs every step and stops after implementation." For `full` with `--submit`: "The coordinator refuses this level until the owner approves contract amendment A5; once approved it commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges."
   - `already`: "handoff already written" plus its `state`. In place of the Wave 5 `Level:` line print `Level: <stored level> (stored)`, read from `superclaude issue-pipeline handoff-show <D> --issue <N>`; the stored level wins over the level picked in Wave 5.
   - `blocked`: "handoff not written: an earlier handoff of this issue is still open" plus its `reason`; print the stored `Level:` line as for `already`.
   - Failed worktree (Wave 7 `status` `failed`) or a handoff written with `outcome` `failed`: print no `Level:` line; the handoff result and the warnings below name the failure, and no agent is started.
   - `--pipeline none`: "No worktree created and no agent launched. Open .dev/issues/<N>/next-steps.md in this checkout and run its commands in your own session."
4. Every warning, the worktree one first (print the Wave 7 `warning` as `worktree_warning: <code>`, so an unattended run shows it): the code, its `detail`, and its remedy line from the worktree table above, then each warning stored in the handoff (such as `W-FIRST-TAB-LEFT`). The launch codes of the retired manual path are not printed: the claim launches no agent. Only when a person ran that manual launch, print the JSON's `release` line and the two `layers` lines (`L1 guard` first, then `L2 pre-push`) verbatim. When the Wave 2 blocker check could not run, also print the held `Blocker check: could not run (<reason>); the claim went ahead without it.` line, for `--pipeline none` too.
5. The return contract (`SKILL.md`) and STOP.
