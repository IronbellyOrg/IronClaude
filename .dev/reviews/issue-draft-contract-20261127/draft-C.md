# DRAFT C: issue body (stub, filled section by section)

## What was tried

Labels used below: **VERIFIED** (I read it myself on 2026-11-27, source named), **INFERRED** (reasoned from verified facts, reasoning given), **UNVERIFIED** (not checked). Terms are explained where they first appear. Today is 2026-11-27. Repo is `IronbellyOrg/IronClaude` (the fork; never touch `SuperClaude-Org/SuperClaude_Framework`).

### A. For a human: the whole issue in one minute

**What happened.** The issue watcher is a program that runs from cron every minute. When the owner sets the Project field `Approved = Yes` on a GitHub issue, the watcher reads the Project fields `Pipeline` (how far the launched agent may go) and `Status` (which stage to run: Research, Spec, Plan or Debug), builds one claim line, and starts a Claude session in Orca to run it. For issue 534 (a follow-up list from the read-only sweep, https://github.com/IronbellyOrg/IronClaude/issues/534) the watcher started `/sc:issue --claim 534 --pipeline full --submit --stage spec` at 2026-11-27T03:26:15Z. Level `full --submit` means the launched agent owns the work and may push its own branch and open a PR. The owner's go for that is the `Pipeline` value plus the `Approved` field, for that issue only.

**What went wrong.** (1) Orca's reply to the launch could not be read, so the watcher stored 534 as state `unknown` ("I cannot tell whether a session started"). (2) The standing coordinator session (COORD-IronClaude, the session that supervises the project) needed 534's level and stage to decide whether to start a worker. The coordinator contract told it to read them from `next-steps.md`, a file the claim writes late, so for 534 the file did not exist. The coordinator then asked the owner and proposed `none` / `plan`, which was wrong (real values: Full Submit / Spec, and for those the coordinator starts no worker at all). (3) The one tool that should flag a stuck launch, `superclaude issue-watch status`, listed nothing for 534.

**New fact found while writing this draft (not in the earlier notes).** The session for 534 DID start. VERIFIED: Orca lists a connected terminal `term_87d1be5d-8274-47c9-9582-8dfb43d52023` titled `Coordinator-sc-issue-claim-534-1127-032616-06c0 · Claude Code` in the Coordinator worktree, last output 2026-11-27T15:18:03Z. So `unknown` was a false alarm here, and re-launching would have started a second agent. Its screen now shows an unrelated conversation (about issue 409, a "Decide Skill" brainstorm), so INFERRED: a person reused that terminal and the 534 claim is not progressing (only `scout.md` exists).

**What this issue asks for (smallest fix).** Change one bullet of the coordinator contract so the coordinator reads level and stage from the place they really come from (the watcher's kept claim line, else the Project fields) and never guesses; and report an `unknown` watcher entry to the owner instead of re-claiming it. One optional code change: make `status` list `unknown` entries even without an Orca operation id. This issue does NOT decide what happens to 534 itself.

**How a human validates the agent's output** (all read-only):
1. `git diff origin/master -- src/superclaude/core/WORKER-CONTRACT.md` shows only the adoption bullet (and, if the agent chose to, the adjacent "Status to command" bullet; see section D) changed.
2. The new bullet names the `launch-prompts.json` claim line and the Project fields, says "never guess", and says an `unknown` entry is reported to the owner.
3. `uv run pytest tests/skills/test_worker_contract.py -v` passes, and a new test pins the new sentence.
4. `make verify-sync` passes; `git status` shows no `.claude/` path staged.
5. Nothing was written to `dispatch.json`, no `issue-watch reset` or `once` was run, no second session for 534 exists in `orca terminal list`.

### B. Facts the agent can rely on (each re-read on 2026-11-27)

**Incident timeline**
- VERIFIED (`gh issue view 534`): 534 is OPEN, assigned to `ironbelly`, created 2026-11-12, label `issue-watch:trigger`, 6 comments (latest 2026-11-26T05:08Z, a link to a findings file in PR 861).
- VERIFIED (`/home/coder/.local/state/superclaude/issue-watch/IronClaude/dispatch.json`): entry 534 has `approval_event_id` 1795749856, `approved_at` 2026-11-27T03:24:16Z, `approver_id` 7361222 (login `ironbelly`), `consumed_at` 03:26:15Z, `state: unknown`, `last_reason: launch_unknown`, `operation_id: null`, `launch_cwd: /home/coder/workspaces/worktrees/IronClaude/Coordinator`.
- VERIFIED (`launch-prompts.json` in the same folder): `"534":"/sc:issue --claim 534 --pipeline full --submit --stage spec"`. The other kept prompts: 517, 597, 751 are `--pipeline none --stage debug`; 703 and 891 are `--pipeline full --stage plan`.
- VERIFIED (`audit.jsonl`, `jq` over lines since 2026-11-27T03:00Z): for 534 there is 1 `launch_unknown` and 356 `already_dispatched` lines (03:28:14Z to 15:18:09Z) with no gap over 10 minutes between cycles. So the watcher deliberately skips 534 each cycle. INFERRED: it never retries (the code never relaunches `unknown`; see section C).
- VERIFIED (`/home/coder/.config/orca/linux-orca-cli-shim/orca terminal list --json`, read only): the 534 terminal above is connected. VERIFIED: no `accuracy-check.md`, `issue-summary.md`, `next-steps.md`, `launch-prompt.md` or worktree record exists in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/534/`; only `scout.md` (written by agent `issue-worker-t3`, "First guesses: Complexity complex, Type bug").

**Code facts (line numbers are for the Coordinator checkout at HEAD `0dd726d18` unless marked master)**
- VERIFIED `src/superclaude/cli/issue_watch/cycle.py:1192-1204`: `_remember_prompt` runs before the launch; on outcome kind `unknown` the entry goes to `record.mark_unknown(..., outcome.operation_id, ...)` and the cycle records reason `launch_unknown`. `record.py:599-617` stores `state="unknown"`; `operation_id` is whatever Orca gave, here none.
- VERIFIED `cycle.py:1366-1397`: `launch-prompts.json` is kept best effort; its docstring: the dispatch store is a closed schema that keeps neither Status nor Pipeline (rule R23, "the stored shape is fixed"), so the prompt is kept beside it. A write failure only means `status` prints no retry command. So the claim line is NOT guaranteed to exist.
- VERIFIED `launch.py:40-62`: `STAGE_OF_STATUS` (Research, Spec, Plan, Debug map to research, spec, plan, debug) and `PIPELINE_ARGS` (empty or None = `none`, `Worktree`, `Full`, `Full Submit` = `full --submit`).
- VERIFIED `cycle.py:1446`: `status` lists a retry command only when `entry.state == "unknown" and entry.operation_id and entry.launch_cwd`. 534 has no operation id, so `retry: []`, `stale: []`, counts `{"claimed":5,"unknown":1}`. VERIFIED gotcha: `superclaude issue-watch status --json` without `--config ~/.config/superclaude/issue-watch.d/IronClaude.json` fails with `store_missing` because several projects each have a config file there.
- VERIFIED `launch.py:160-173`: `retry_argv` needs an operation id, so no retry command can be built for 534.
- VERIFIED `src/superclaude/core/WORKER-CONTRACT.md:296` (checkout) / line 302 (origin/master and installed `/home/coder/.claude/WORKER-CONTRACT.md`): the bullet "Adopt from sources that exist after a `--pipeline none` claim". It says the claim's stage and level are the `Stage:` and `Level:` lines of `next-steps.md`.
- VERIFIED `src/superclaude/skills/sc-issue-protocol/refs/claim.md:80` (master :81) and `SKILL.md:89`: `next-steps.md` is written in claim "Wave 5" (the fifth group of claim steps, after scout, accuracy check, summary and the recommend step). The template `templates/next-steps.md` line 6 puts the `Stage:`/`Level:` lines only "with --stage". VERIFIED: `.dev/issues/703/`, `891/`, `517/` `next-steps.md` carry `Stage:`/`Level:` at lines 6-7, so a COMPLETED stage claim does write them; a claim that stops earlier writes nothing.
- VERIFIED (grep over `src/superclaude/cli` for `Stage:` and `Level:`): no Python code parses those lines. Only contract text and tests mention them.
- VERIFIED: `audit.jsonl` and `dispatch.json` are written only by the watcher.

**Ship gate (this corrects the earlier notes).** The watcher has a constant `GOVERNED_LEVELS_ALLOWED` (the "ship gate": while False only `Pipeline None` launches; every other level ends `level_gated`).
- VERIFIED: the installed watcher `/opt/uv/tools/superclaude/lib/python3.13/site-packages/superclaude/cli/issue_watch/launch.py:48` is `GOVERNED_LEVELS_ALLOWED = True`; `git show origin/master:src/superclaude/cli/issue_watch/launch.py` line 48 is `True` too.
- VERIFIED: the Coordinator checkout is behind: `launch.py:48` there is `False`, and it differs from origin/master (`e20e8cce6`) in 12 files, among them `core/WORKER-CONTRACT.md`, `refs/claim.md`, `first_run.py`. So line numbers and file text in this checkout can differ from master. Re-grep on a fresh branch.
- VERIFIED: `first-run.txt` ("ship_gate: closed (only Pipeline None launches)") is dated 2026-11-23 21:26 and is stale. Master's `claim.md` says "Ship gate: open ... OB-H1, OB-H2, OB-H3 and OB-CTX ran and passed on 2026-11-25" (the launch-level guard live tests). Flip history: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/release-pr-gate-flip.md` (release PR 856). So 534 launching at `full --submit` was allowed. Issues 772 and 774 still say the gate is closed (written 2026-11-24); that text is out of date.

**Other observations**
- VERIFIED: `dispatch.json` still lists 517, 597, 703, 751 as `claimed` although GitHub shows them CLOSED (703 closed 2026-11-26T19:05Z; 751 closed 2026-11-24). 891 is OPEN and `claimed`. Do not edit the store by hand (the watcher is its only writer). UNVERIFIED: whether `claimed` entries of closed issues count against the in-flight cap (issue 819 says the plan counts store entries for the cap). Related existing item: #821 (W13, size bound for the store).
- VERIFIED `.dev/issues/703/launch-result.json`: warning `W-L2-ABSENT`; the owned L2 pre-push hook (a second, git-level guard against pushes) is "stale"; remedy is to remove `/home/coder/workspaces/IronClaude/.git/hooks/pre-push` and `pre-push.launch-level` and claim again (the claim never deletes them). UNVERIFIED whether 534's launch hit the same warning (no `launch-result.json` exists for 534).
- VERIFIED `superclaude issue-watch reset --help`: "Forfeit the launch guarantee of one issue"; `reset ISSUE --forfeit-guarantee` is allowed only for an abandoned or unknown issue and lets it be launched a second time.

### C. Root causes
- **RC1 (VERIFIED, above):** the contract names `next-steps.md` as the source of Stage and Level, but the claim writes it only in Wave 5. A claim that stops earlier leaves no file. And `next-steps.md` is a copy of what the claim was given, not the source.
- **RC2 (VERIFIED, above):** the true source is the Project fields `Pipeline` and `Status` as the watcher reads them (GraphQL `fieldValueByName(name: "Pipeline")` in `src/superclaude/cli/issue_watch/github.py` near line 109, not re-read in this draft: UNVERIFIED line) and the claim line the watcher built. The contract never names either. The kept claim line is best effort.
- **RC3 (VERIFIED, above):** `status` only helps for `unknown` entries that carry an operation id, and it shows no level or stage per entry. Not read: whether `status` output is pinned by tests in `tests/issue_watch/test_cli.py` (that file calls `status_report`); so whether a change to its JSON is safe is UNVERIFIED.
- **Why the watcher never relaunches `unknown` (INFERRED from code and from #819/#788 text):** a relaunch could start a second agent that owns the same issue (at `full --submit`, a second pusher). #819 (W11) records the plan: one retry through Orca's `--retry-launch <operation id>`, not yet built, "UNVERIFIED that Orca's retry has that property". Issue 751 (closed) is about a failed FIRST RUN of the config (`worktree_invalid`), VERIFIED from its body; it did not decide anything about `unknown` launches (earlier notes linked it as precedent; that link is weak).

### D. Decisions: already made, open, and forbidden

**Already made (respect these)**
- Coordinator contract WC-6 (rule: every retry is a new Task; the coordinator never relaunches a dead worker by itself; silence authorizes only probes and nudges). VERIFIED text in the contract's "Never:" bullet.
- Levels `worktree`, `full`, `full submit` launch their own agent; the coordinator starts a worker only for level `none` (VERIFIED, contract bullet "Status to command").
- Owner 2026-11-17 and 2026-11-26 (memory `approvals-through-chat-never-files.md`): every approval is a chat message or, once shipped, a dashboard response; never a file; never ask the owner to write a file.
- Standing authorization 2026-11-18 (memory `issue-pipeline-duties-accepted.md`): the coordinator takes the issue-pipeline duties unasked; this authorizes no push, merge or issue write.
- Owner 2026-11-21 (R38, memory `zero-setup-watcher-decisions.md`): PR 707 is the watcher design; Clay's issue-655 design is not adopted.
- `issue-watch reset` forfeits the launch guarantee: owner only.
- Repo rules: UV only; edit `src/superclaude/`, then `make sync-dev`; never stage `.claude/` mirrors; PRs only through `/sc:pr-submit --monitor 3` against the fork; `.dev/tasks/` is always staged.

**Rejected (do not redo)**
- A front-matter block on `next-steps.md` (fields such as pipeline, stage, launch_line, launch_state, owner_of_work). Why: written only at Wave 5 so 534 would still have had none; writing it earlier needs a skill change; it copies facts the watcher keeps and can drift; it touches `templates/next-steps.md` and tests `tests/skills/test_issue_protocol.py` (~543-551, ~922-927), `tests/skills/test_issue_orca_worktree.py` (~1147-1184), `tests/skills/test_worker_contract.py` (~3012). The line numbers come from the earlier notes and were not re-read.

**Proposed (smallest, needs the owner's go before any PR)**
1. Edit the adoption bullet in `src/superclaude/core/WORKER-CONTRACT.md` so the coordinator: reads the watcher's kept claim line first (`<state_dir>/launch-prompts.json`, `state_dir` from the repo's watcher config), taking `--pipeline` and `--stage` from it; when it is missing, reads the Project fields `Pipeline` and `Status` read-only; never guesses and never asks the owner for a value a source gives; starts a worker only when level is `none`; and reports an `unknown` entry to the owner, never re-claims or resets it.
2. OPTIONAL: `issue-watch status` lists every `unknown` entry with its kept claim line even without an operation id. It must print NO relaunch command for such an entry.

**Open (the agent must propose, not decide)**
- O1. What happens to 534: leave it, let a person continue its claim in the existing terminal, or something else. Not this issue's call; the owner decides in chat. `reset` is NOT the answer while the session is alive (it would start a second agent).
- O2. Should the coordinator, or `status`, reconcile `unknown` entries by looking for an Orca terminal titled `...sc-issue-claim-<N>-...`? INFERRED feasible from the one title seen; UNVERIFIED as a general rule. This overlaps #819 and #788 (section "Relevant files"), so it likely belongs there, not here.
- O3. Whether to fix, in the same edit, the false last sentence of the adjacent "Status to command" bullet (it says moving the Status back relaunches; #772 Problem 1 shows it is untrue for a `claimed` issue). Touching it risks a merge conflict with whoever builds #772/#774.
- O4. Which branch the PR starts from: repo `CLAUDE.md` says branch from `integration`; owner rule 2026-11-17 says rebase onto `origin/master` before pushing for a PR. UNVERIFIED which applies now; ask.

## Relevant files and links

All paths absolute. Repo root: `/home/coder/workspaces/worktrees/IronClaude/Coordinator` (called ROOT below). Issue links: `https://github.com/IronbellyOrg/IronClaude/issues/<N>`. Coder issues: `https://github.com/IronbellyOrg/Coder/issues/<N>`.

### Files to edit or read
| What | Path | Note |
|---|---|---|
| Contract source (edit here) | ROOT/src/superclaude/core/WORKER-CONTRACT.md | Adoption bullet: line 296 in this checkout, line 302 on origin/master. Never edit `/home/coder/.claude/WORKER-CONTRACT.md` (installed copy). VERIFIED by `find`: no `plugins/` mirror of this file exists (only the repo copy, `.venv` and old `.dev` experiment snapshots). |
| Contract test | ROOT/tests/skills/test_worker_contract.py | `_adoption_bullet` and `_check_adoption_sources` at about lines 3238-3251 (checkout): the bullet must keep `dispatch.json` and `.dev/issues/<N>/issue-summary.md`, and must not contain `worktree.json`. Add a test pinning the new claim-line and Project-field wording. Note: master changed this test file (72 lines); re-read it on the new base. |
| Watcher: store, launch, status | ROOT/src/superclaude/cli/issue_watch/{cycle.py,launch.py,record.py,github.py} | See section B for lines. |
| Watcher tests | ROOT/tests/issue_watch/test_cli.py | Calls `status_report`; read before the optional change. |
| Claim skill | ROOT/src/superclaude/skills/sc-issue-protocol/{SKILL.md,refs/claim.md,templates/next-steps.md} and ROOT/src/superclaude/commands/issue.md | Context only (RC1). No change proposed. |
| Pipeline code | ROOT/src/superclaude/cli/issue_pipeline/ | Verbs `adopt-create`, `stage-status`, `complete`. Context only. |

### Runtime state (outside the repo; read only, never write)
- `/home/coder/.local/state/superclaude/issue-watch/IronClaude/{dispatch.json,launch-prompts.json,audit.jsonl,audit.jsonl.1,first-run.txt}`
- Config `/home/coder/.config/superclaude/issue-watch.d/IronClaude.json` (VERIFIED: `enabled: true`, `project_id` PVT_kwDODPJUp84Bo16j, `worktree` = ROOT). Other projects with their own config there: Coder, IronOrca, orchestrator-sandbox (from the earlier notes; not re-listed).
- Cron (VERIFIED, `crontab -l`): `* * * * * flock -n ~/.aidev/issue-watch.lock superclaude issue-watch run-all ...`, log `/home/coder/.aidev/logs/issue-watch.log`.
- Claimed-issue folders ROOT/.dev/issues/{517,534,597,703,751,891}/; 534 holds only `scout.md`.
- Earlier drafts and notes: `/tmp/issue-draft.7AbRBp2M/body.md` (weak, about 64/100), ROOT/.dev/reviews/issue-draft-contract-20261127/00-preamble.md, ROOT/.dev/reviews/release-pr-gate-flip.md.
- Memory: `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/` files `zero-setup-watcher-decisions.md`, `issue-pipeline-duties-accepted.md`, `approvals-through-chat-never-files.md`, `coordinator-never-stop-polling.md`, `issues-716-718-from-655-gap-list.md`, `dashboard-goal-owner-2026-11-25.md`.

### Overlapping issues, systems and decisions (number, title, one line on the relationship)
| Item | Relationship |
|---|---|
| #819 "Issue watcher W11: One retry of an unknown launch outcome through Orca's operation id" (OPEN) | Closest overlap. Plans one retry via `--retry-launch <id>`, but needs an operation id; 534 has none, so W11 as written does not cover 534's case. Its own note: "UNVERIFIED that Orca's retry has that property" (cannot start a second session). Today's 534 shows `unknown` can mean "it did start". Read before proposing anything about relaunch. |
| #788 "Coordinator C7: Worker start: ... unknown-outcome handling" (OPEN) | Same pattern one level up: when `worker-start` gives an unknown outcome the coordinator asks Orca (`request-show`) once and retries only with the same request id. A consistent rule for both would help (see O2). |
| #772 "Stage flow through the watcher: ... what Pipeline Full means, and a build step" (OPEN) | Problem 1 says the "Status to command" bullet's last sentence (relaunch by moving Status back) is untrue for claimed issues; Problem 2 lists three conflicting descriptions of Pipeline Full. Also says the gate is closed (now out of date). Same contract region as this issue. |
| #774 "Docs refresh for the issue watcher and coordinator: stale statements and one contradiction in the worker contract" (OPEN) | Part B: contract lines on restarting a dead worker (L4 of the liveness ladder) contradict "never relaunch a dead worker by itself" (WC-6). Edits the same file. Also lists stale statements (watcher "never run live", poll every 5 minutes). |
| #761 "Issue watcher and coordinator: potential gaps and issues to check against existing work" (OPEN) | Umbrella that produced #772 and #774. |
| #717 "Issue watcher: the features of issue 655 that our current plan does not cover" (OPEN) and its sub-issues W1 onward (VERIFIED: W1 = #809, W11 = #819, W13 = #821 store size bound; W14 and W15 numbers not checked) | The watcher backlog; the owner decisions that gate it are in the review at the end of #717. |
| #716 "Coordinator: next release ..." (OPEN) and #718 / #409 (TUI dashboard, OPEN) | The coordinator and the dashboard. Owner 2026-11-25: the dashboard replaces direct talk with the coordinator, so any "report to the owner" rule should name chat now and the dashboard later. |
| #891 "Add Implement Status to the trigger and claim pipeline" (OPEN, currently `claimed` at level full, stage plan) | Would add a fifth stage to `STAGE_OF_STATUS`; any wording that lists stages must not hard-code four. |
| #751 "The issue watcher never retries a failed first run" (CLOSED by PR 759) | About first-run setup only; precedent for "the watcher does not retry by itself", nothing on `unknown`. |
| #442 (live guard observations OB-H1..H3, OPEN), #678 (launch-level guard bare `claude <prompt>` gap, OPEN), release PR 856 | The launch-level guard and the ship gate; the gate is open now, so a `full --submit` claim is live behavior, not theory. |
| #722 "The owner and the AI helpers share one GitHub login: decide how to tell who approved" (OPEN) | Approvals by `ironbelly` (id 7361222) cannot be told apart from a helper's. Matters for deciding whether 534's `Approved = Yes` was a deliberate owner act (UNVERIFIED; the owner knows). |
| #534 "Follow-ups from #339 Phase 1 (read-only sweep)" (OPEN) | The issue whose launch started this; its content is unrelated to the fix. |
| #339 (orchestrator, OPEN), #655 (Clay's design, CLOSED, not adopted per R38), #450 (rollout, CLOSED) | Background of the watcher and coordinator model. |
| Coder #515 (cron in the image, OPEN) and #516 (every project always has a Coordinator branch, worktree and session, OPEN) | Where the watcher cron and the standing coordinator come from. (The earlier notes also named Coder #545; its real title is "Run ledger schedule for the coordinator sweep", so it is only loosely related.) |
| #757 "Run the coordinator sweep outside the session and wake it only on change" (OPEN) | If the sweep or a script ever reports `unknown` entries, this is where it would run. |

Future or broader implications: (a) a worker or launched agent that is alive but "unknown" to the watcher is invisible to the dispatch store, the status command and the contract; every future launch level (and #891's new stage) will hit this; (b) the dashboard will need the same level/stage source, so choosing the source now (kept claim line, then Project fields) sets what it reads; (c) every other project's watcher (Coder, IronOrca, orchestrator-sandbox) uses the same contract text.

## Done when

Required (items 1 to 5). Item 6 only if the owner approves the optional change. Each check is something a person or a fresh reviewer can run or read.

1. **Contract text.** The adoption bullet in `src/superclaude/core/WORKER-CONTRACT.md` says, in this order: (a) read the watcher's kept claim line (`--pipeline`, `--stage`) from `<state_dir>/launch-prompts.json`; (b) if it is missing or unreadable, read the Project fields `Pipeline` and `Status` read-only (the same fields the watcher reads); (c) the `Stage:`/`Level:` lines of `next-steps.md` are a third source, used only when present, never required; (d) never guess, and never ask the owner for a value a source gives; (e) start a worker only when the level is `none`; for `worktree`, `full`, `full submit` start none; (f) an `unknown` entry in `dispatch.json` is reported to the owner in chat (dashboard once shipped) with its claim line, and is never re-claimed, reset or relaunched by the coordinator.
2. **No regression of the existing pins.** The bullet still contains `dispatch.json` and `.dev/issues/<N>/issue-summary.md` and still does not contain `worktree.json`; the bullet is still the only line starting `- **Adopt from sources` (the test asserts exactly one).
3. **A new test fails if the wording goes.** `uv run pytest tests/skills/test_worker_contract.py -v` passes, and removing the claim-line sentence from the bullet makes a new test fail (show this once by a temporary edit, then revert it).
4. **Sync and hygiene.** `make sync-dev` then `make verify-sync` pass; `git diff --cached --name-only` lists no `.claude/` path (except `.claude/settings.json` if already tracked); the installed copies under `~/.claude/` were not edited. `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` shows no new hit from this edit.
5. **Scope and safety.** The diff touches no watcher state and no runtime file; no `issue-watch once`, `reset` or `init-state`, no `issue-pipeline` write, no `/sc:issue`, no `gh` write was run for this work; `orca terminal list` shows no second session for 534 created by this work. The PR was opened with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude` and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.
6. **Optional `status` change (owner decides).** For a store with an `unknown` entry that has no `operation_id` but has a kept claim line, `status_report` (via `superclaude issue-watch status --json --config <file>`) lists that issue (number, state, reason, the claim line as `--pipeline`/`--stage` words) and prints NO argv or command that could start it; for an `unknown` entry with an operation id the output is unchanged; the function still reads only `dispatch.json`, the `DISABLED` file time and `launch-prompts.json`, makes no write, no lock, no `gh` call, and returns typed scalars only (never issue text). A test in `tests/issue_watch/test_cli.py` covers both cases. Any existing consumer of the JSON keys (tests there, `tests/unit/test_ccsession_tiers.py`, `tests/swarm/test_e2e_user_guide.py` also mention `status_report`; UNVERIFIED how) is checked before keys change.

Not required by this issue (do not do them here; each needs its own owner decision): deciding 534's fate (O1); reconciling `unknown` by Orca terminal title (O2, belongs with #819/#788); fixing the stale `claimed` entries of 517, 597, 703, 751; the 703 pre-push warning; the stale `first-run.txt`; docs refresh (#774); stage flow (#772).

## Pick-up note

**Start here (in order).**
1. Read sections A to D of "What was tried" once; do not redo the investigation. Re-verify only what you rely on, and re-grep line numbers on a fresh checkout of the base branch, because the Coordinator checkout (HEAD `0dd726d18`) is behind origin/master (`e20e8cce6`) in 12 files including the contract and `claim.md`.
2. Read #819 and #772 (the two closest overlaps) before touching the contract, so the edit does not collide with them.
3. Propose first, in chat, to the owner: the exact new bullet text, and your answers to O1 to O4. Open no PR and post no issue comment until the owner types a go in chat. Approvals come through chat or the dashboard, never through a file; never ask the owner to write a file.

**Do NOT**
- Run `superclaude issue-watch once`, `reset`, `init-state`, any `issue-pipeline` write verb, or `/sc:issue` for 534. `reset` would let the watcher launch a second agent at `full --submit` while the first terminal is alive.
- Edit `dispatch.json`, `launch-prompts.json`, `audit.jsonl` or any watcher state. Do not type into or close the 534 terminal `term_87d1be5d-8274-47c9-9582-8dfb43d52023`; it may currently hold an unrelated conversation.
- Edit installed copies under `~/.claude/`, or stage anything under `.claude/` (repo `CLAUDE.md` rule; `git add -f` on `.claude/` is the violation signal). Edit `src/superclaude/` then `make sync-dev`.
- Interact in any way with `SuperClaude-Org/SuperClaude_Framework`, or open a PR with a bare `gh pr create`. Do not pass Orca `--issue`/`--pr` link flags for this repo.
- Create a worktree for yourself (every Orca worktree gets an agent created by its creator; use `orca worktree create --agent` only if the owner asks).
- Start a worker or relaunch anything for 534; the coordinator starts a worker only for level `none` and 534 is `full --submit`.
- Default any model to Opus (owner rule 2026-11-24). Use no Artifacts (owner rule 2026-11-24).

**Style rules for anything you send the owner.** Plain English, no em dashes, explain every name and number where it first appears, one decision at a time, and under every question one line per possible answer saying what that answer does.

**Gotchas.**
- `superclaude issue-watch status --json` needs `--config /home/coder/.config/superclaude/issue-watch.d/IronClaude.json`; without it you get `store_missing`.
- `status` showing `retry: []` and `stale: []` does NOT mean nothing is stuck (RC3).
- `first-run.txt` is stale about the ship gate; trust the installed and master `launch.py:48` (`True`).
- The `Approved`/`Pipeline`/`Status` Project fields are organization/Project fields, not labels (label `issue-watch:trigger` still exists but is not the approval).
- Contract line numbers differ between the checkout (296) and master/installed (302).

**Unverified items to resolve cheaply if they matter:** why Orca's reply for 534 was unreadable (no operation id was stored; check `/home/coder/.aidev/logs/issue-watch.log` around 03:26Z, not read here); whether the 534 launch hit the stale pre-push hook warning; whether `claimed` entries of closed issues count toward the in-flight cap; the exact GraphQL line in `github.py` (about 109, not re-read); the line numbers of the rejected-proposal tests.

**Corrections to the earlier hand-off notes (00-preamble.md), so nobody repeats them:** (1) the ship gate is open on master and in the installed watcher, `first-run.txt` is stale; (2) the 534 session is alive in Orca, so `unknown` was a false negative this time; (3) #751 concerns first-run setup, not `unknown` launches; (4) Coder #545 is the run-ledger schedule, not the coordinator duty model (only Coder #515 and #516 are); (5) 703 is also closed but still `claimed` in the store; (6) line numbers in the notes are from a checkout that is behind master.
