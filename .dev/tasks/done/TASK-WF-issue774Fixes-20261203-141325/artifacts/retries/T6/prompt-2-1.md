67d03bc819220badef050f44cb8235c506c335a9
Review one task for spec compliance.

Task brief:
## Task 6: Refresh docs/designs/issue-watcher.md

Edit `docs/designs/issue-watcher.md`: the status header at line 3 (replace "never run live; no schedule is installed" with a statement that a `* * * * *` run-all schedule was read on one host and that successful cycles were not verified here; do not call the watcher live), the five-minute cadence at lines 15 and 43 and wherever else it appears (grep for "five-minute" and "5 minutes"), the approval-label wording at lines 21 and 48 (the approval is the organization issue field `Approved`, represented inside the code by the default pseudo label), the person-opened role at line 138, the unconditional None flow at lines 836 and 879, and the loader-table claim that any approval key is rejected (the loader at `src/superclaude/cli/issue_watch/cycle.py:247-254` accepts the default pseudo label and rejects any other value). Do not change line 980 or the R37 history at line 1015.

Acceptance criteria:
T6.AC1: The header, cadence, approval-field, role, None-flow and loader-table statements are corrected and agree with `cycle.py:247-254` and `launch.py:176-210`.
T6.AC2: The header makes no claim that the watcher runs live or that cycles succeeded.
T6.AC3: Lines 980 and 1015 are unchanged.
T6.AC4: No claim is added that was not read in code or in a merged design.

Global constraints:

- Documentation and docstring edits, plus the test-file edits that Tasks 15 and 16 name (test-only edits are allowed there). No change to `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/launch.py`, `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, cron schedules, fixtures or any other executable behavior.
- Edit `src/superclaude/`, the repo docs and the named test files only. Run `make sync-dev` afterwards and never stage anything under `.claude/`.
- Line numbers in this plan come from the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6. Before the first edit, run `git fetch origin`, then `git diff --stat HEAD origin/integration -- <each file this plan edits>`; if any of them differ, rebase the branch onto origin/integration first and re-read the changed text. Then re-read each line before editing it; if the text moved, find it by its words.
- Owner answers are settled and are applied, not re-asked: a dead worker may be restarted on positive Orca proof; there is no hourly cap; the limit is five restarts per worker, counted across the worker's lineage (the original Task plus every replacement, WORKER-CONTRACT.md line 188); a sleeping worker is not dead; a stalled live worker waits for a person.
- Preserve: the narrow Full Submit exception (WORKER-CONTRACT.md lines 23-24 and 300-301), the default brief line at WORKER-CONTRACT.md line 463 (byte-identical, because a test and `brief.py` pin it), the ack screen check of PR 1131, WC-21 of PR 1134, the separate Status and relaunch rule at WORKER-CONTRACT.md lines 406 and 416 of PR 1130, the hand-back rounds and stops of PR 1133, the shared Full tests at `tests/skills/test_issue_protocol.py:2499-2536`, and the conditional None rules.
- Never give the coordinator a new permission. It still needs the person's go for its own push and merge and cannot borrow the Full Submit go of a launched agent.
- Do not rewrite the runbook sections of `docs/designs/issue-watcher-setup.md` (that is issue 717, item W15) and do not request an Orca restart.

Start sha: 67d03bc819220badef050f44cb8235c506c335a9
Diff against the start snapshot:
Codegraph context: index_state: fresh; checked_at: 2026-12-03T14:18:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-774; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-774. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (documentation task); the dependents it found are the files of the other tasks of this plan.
diff --git a/docs/designs/issue-watcher.md b/docs/designs/issue-watcher.md
index 501c7338f..7d3b4c272 100644
--- a/docs/designs/issue-watcher.md
+++ b/docs/designs/issue-watcher.md
@@ -1,6 +1,6 @@
 # Design: `superclaude issue-watch` GitHub issue watcher
 
-**Status:** Implemented and merged in PRs #447 and #448; never run live; `enabled` ships as `false`; no schedule is installed. Next: the owner-run live test (FU-1), section 14.1 of [issue-watcher-setup.md](issue-watcher-setup.md) (`docs/designs/issue-watcher-setup.md`).
+**Status:** Implemented and merged in PRs #447 and #448; `enabled` ships as `false`; a `* * * * *` run-all schedule was read on one host on 2026-12-03, and successful cycles were not verified here. See the owner-run live test (FU-1), section 14.1 of [issue-watcher-setup.md](issue-watcher-setup.md) (`docs/designs/issue-watcher-setup.md`).
 **Issue:** IronbellyOrg/IronClaude #331
 **Branch:** `ironbelly/issue-331-github-issue-watcher`
 **Source of truth:** `src/superclaude/` -> `make sync-dev` -> `.claude/` (never stage `.claude/`).
@@ -12,13 +12,13 @@
 
 The binding requirements are `.dev/brainstorms/20261107-064825-github-issue-watcher/spec-final.md` (cited below as "spec", with section numbers and FR/NFR ids). `spec-refactor-log.md` in the same folder is context only. This document turns the spec into modules, interfaces, schemas, call contracts and tests. It contains no implementation code: signatures, dataclass field lists, JSON schemas and short pseudo-flow only.
 
-**What is built.** A poller that runs inside one person's Coder workspace. Every 5 minutes (cadence comes from a cron entry that is a follow-up, FU-2) it runs one cycle with that workspace's own `gh` login. A cycle finds issues on IronbellyOrg/IronClaude that are tagged, assigned exactly to the own login, approved by an allow-listed human, unchanged since approval and in one of the Project's allowed Status columns (Research, Spec, Plan, Implement, Debug or Ready; Backlog, In progress, In review and Done never act, and a status added to the board later is blocked until it is added to the allow-list). Implement acts only when the watcher last saw the issue in Backlog or In review (not Ready: Ready is the source of `/sc:recommend`, issue 1057), and a person's move to Implement from one of those Statuses re-arms an issue whose dispatch entry is `claimed` (the daily cap is unchanged and every approval, assignment, label and edit check still runs); see [section 14 of the status-pipelines design](issue-watcher-status-pipelines.md#14-implement-and-stepwise-status-movement-issue-891). This reverses the original issue 331 rule ("Issues must be in Backlog status"), by owner decision of 2026-11-18. For at most one such issue per cycle it starts one ordinary top-level agent session through `orca agent launch` with the prompt `/sc:issue --claim <N>`, after durably recording the dispatch.
+**What is built.** A poller that runs inside one person's Coder workspace. On the schedule of its cron entry (the design assumed every 5 minutes, FU-2; a `* * * * *` run-all entry, every minute, was read on one host on 2026-12-03) it runs one cycle with that workspace's own `gh` login. A cycle finds issues on IronbellyOrg/IronClaude that are tagged, assigned exactly to the own login, approved by an allow-listed human, unchanged since approval and in one of the Project's allowed Status columns (Research, Spec, Plan, Implement, Debug or Ready; Backlog, In progress, In review and Done never act, and a status added to the board later is blocked until it is added to the allow-list). Implement acts only when the watcher last saw the issue in Backlog or In review (not Ready: Ready is the source of `/sc:recommend`, issue 1057), and a person's move to Implement from one of those Statuses re-arms an issue whose dispatch entry is `claimed` (the daily cap is unchanged and every approval, assignment, label and edit check still runs); see [section 14 of the status-pipelines design](issue-watcher-status-pipelines.md#14-implement-and-stepwise-status-movement-issue-891). This reverses the original issue 331 rule ("Issues must be in Backlog status"), by owner decision of 2026-11-18. For at most one such issue per cycle it starts one ordinary top-level agent session through `orca agent launch` with the prompt `/sc:issue --claim <N>`, after durably recording the dispatch.
 
 **Guarantee (spec section 1).** At most one claim session per issue per intact, single dispatch store per login. A restored older backup (R11) or a second store on the same login (R12) breaks it; both are documented residual risks.
 
 | Root cause (spec RC) | What this design does about it | Where |
 |---|---|---|
-| RC1 No "ready" signal exists | Trigger label plus approval label, approval actor checked against an allow-list, Project Status one of `Research`, `Spec`, `Plan`, `Implement`, `Debug` | sections 6, 8 |
+| RC1 No "ready" signal exists | Trigger label plus the approval (the organization issue field `Approved`, carried inside the code by the default pseudo label), approval actor checked against an allow-list, Project Status one of `Research`, `Spec`, `Plan`, `Implement`, `Debug` | sections 6, 8 |
 | RC2 The claim routes to whoever runs it | `is_intended_owner`: assignee set exactly {own login}; discovery pre-filters with `--assignee` | sections 5, 8 |
 | RC3 Nothing enforces at-most-once | Local dispatch record written durably (`pending`, `launches` + 1) before the spawn, plus the claim marker | section 7 |
 
@@ -40,12 +40,12 @@ The binding requirements are `.dev/brainstorms/20261107-064825-github-issue-watc
 
 **Superseded 2026-11-14: D2 "claim-only" (the owner's Q2 decision, option 3).** The watcher still launches `/sc:issue --claim <N>` with no `--pipeline` value, but the claim command's default level is `worktree`, not "stop at `next-steps.md`". So the claim session assigns the issue, posts two comments, writes its summary files, then creates the Orca worktree `issue-<N>` and starts a second, governed agent that stops at a plan for a person. No code change was made (`--pipeline none` is not added). The owner reversed their own 2026-11-07 decision knowingly; their words: "3 ... Yes, first test session runs with permission checks off ... Amend document re: option 3". The old D2 wording is kept in the table below for history. This change does not alter what the first live test (FU-1) requires.
 
-**Superseded again 2026-11-17 (Plan B, owner decision 6 = B): D2 is `claim-only again, with a coordinator handoff`.** The watcher's claim returns to `--pipeline none`: the prompt is now `/sc:issue --claim <N> --pipeline none` (`launch.build_claim_prompt`; since the zero-setup plan it also carries `--stage <stage>` and the level of the issue's Pipeline, `docs/designs/issue-watcher-status-pipelines.md`), the claim assigns the issue, posts its two comments and writes its summary files, and it creates no worktree and starts no agent. A person-opened coordinator then runs the claim script's worktree step and starts the plan-writing worker with `worker-start --worktree path:<that worktree>`; the poller still never assigns, comments or moves Project items, and it never reads the approval. Guard decision (owner Q34): `no launch-level guard for the one test issue` (G1, written acceptance included); the guard is changed for a bound worker (G2, `docs/designs/issue-pipeline-guard-g2.md`) before any other issue runs through this flow. Two inputs approve the plan, both read by the coordinator through `stage-status`: the approval label (the Status move on the Project item is its visible sign, reported and not required) and an `approved` comment under the comment rules of the issue pipeline (the issue's assignee or a listed approver, never edited, after the latest plan reply). Latency note (owner Q36, accepted): an approval given on GitHub waits until the coordinator's next gate or wake; an approval given in the coordinator session is immediate. Nothing starts while the coordinator is down, so this change merges only with or after the coordinator rules (`WORKER-CONTRACT.md` section 4) and a running coordinator. Separately, the claim command's own text (`src/superclaude/commands/issue.md`) says no governed claim (`worktree` or `full`) is used on a real issue until its hook checks OB-H1 item 1, OB-H2 and OB-H3 have passed, and that OB-H1 item 5 is needed before a claim at any level; those checks are that command's gate, not this design's.
+**Superseded again 2026-11-17 (Plan B, owner decision 6 = B): D2 is `claim-only again, with a coordinator handoff`.** The watcher's claim returns to `--pipeline none`: the prompt is now `/sc:issue --claim <N> --pipeline none` (`launch.build_claim_prompt`; since the zero-setup plan it also carries `--stage <stage>` and the level of the issue's Pipeline, `docs/designs/issue-watcher-status-pipelines.md`), the claim assigns the issue, posts its two comments and writes its summary files, and, at level `none`, it creates no worktree and starts no agent. A coordinator (opened by a person or started by a script) then runs the claim script's worktree step and starts the plan-writing worker with `worker-start --worktree path:<that worktree>`; the poller still never assigns, comments or moves Project items, and it never reads the approval. Guard decision (owner Q34): `no launch-level guard for the one test issue` (G1, written acceptance included); the guard is changed for a bound worker (G2, `docs/designs/issue-pipeline-guard-g2.md`) before any other issue runs through this flow. Two inputs approve the plan, both read by the coordinator through `stage-status`: the approval (the organization issue field `Approved`, carried inside the code by the default pseudo label; the Status move on the Project item is its visible sign, reported and not required) and an `approved` comment under the comment rules of the issue pipeline (the issue's assignee or a listed approver, never edited, after the latest plan reply). Latency note (owner Q36, accepted): an approval given on GitHub waits until the coordinator's next gate or wake; an approval given in the coordinator session is immediate. Nothing starts while the coordinator is down, so this change merges only with or after the coordinator rules (`WORKER-CONTRACT.md` section 4) and a running coordinator. Separately, the claim command's own text (`src/superclaude/commands/issue.md`) says no governed claim (`worktree` or `full`) is used on a real issue until its hook checks OB-H1 item 1, OB-H2 and OB-H3 have passed, and that OB-H1 item 5 is needed before a claim at any level; those checks are that command's gate, not this design's.
 
 | Decision | Consequence in this design | Enforced by |
 |---|---|---|
 | D1 option A | No listener, inbound port or address registry. A pull poller run by cron in each workspace. | Package shape (section 5); NG-1 |
-| D2 claim-only (SUPERSEDED 2026-11-14 by option 3, then 2026-11-17 by `claim-only again, with a coordinator handoff`; see above) | Original wording: the job ends once the session has been asked to run `/sc:issue --claim <N>`. The claim stops at `next-steps.md`. **Still true:** the poller itself never assigns, comments or moves Project items; it only launches the claim session, and the claim session (not the poller) does the assigning and commenting. **History (2026-11-14, superseded):** the claim at its default `worktree` level also created worktree `issue-<N>` and started a governed agent that stopped at a plan for a person. **Now (2026-11-17):** the claim runs `--pipeline none` and ends after its comments; a coordinator starts the worker. The poller still makes one launch per approved issue, and it starts no agent beyond that claim session. | NG-2 test over every argv and GraphQL constant (section 12); unchanged, it covers the poller only |
+| D2 claim-only (SUPERSEDED 2026-11-14 by option 3, then 2026-11-17 by `claim-only again, with a coordinator handoff`; see above) | Original wording: the job ends once the session has been asked to run `/sc:issue --claim <N>`. The claim stops at `next-steps.md`. **Still true:** the poller itself never assigns, comments or moves Project items; it only launches the claim session, and the claim session (not the poller) does the assigning and commenting. **History (2026-11-14, superseded):** the claim at its default `worktree` level also created worktree `issue-<N>` and started a governed agent that stopped at a plan for a person. **Now (2026-11-17, dated; the watcher has since selected the Pipeline level per issue, `launch.py:176-210`):** the claim at level `none` ends after its comments; a coordinator starts the worker. The poller still makes one launch per approved issue, and it starts no agent beyond that claim session. | NG-2 test over every argv and GraphQL constant (section 12); unchanged, it covers the poller only |
 | D3 integer only | The prompt is built only by `launch.build_claim_prompt(n, status, pipeline)`, which accepts an `int` (not `bool`) in 1..999999999, one of the six allowed Statuses (Research, Spec, Plan, Implement, Debug, Ready) and a Pipeline value, and returns `/sc:issue --claim <n> --pipeline <level> --stage <stage>`, or, for Ready (Pipeline Worktree, Full or Full Submit only), `/sc:issue --claim <n> --pipeline <level>` with no stage (`docs/designs/issue-watcher-status-pipelines.md`, section 3). No other text reaches the prompt. | FR-012, NFR-001 property test (section 9) |
 
 **Owner's review-and-approval flow (direction only; to be designed; not part of this change).** The owner intends that after the plan is ready it is posted as a reply on the issue, the issue moves to a review state, the assignee is mentioned and asked to approve, and the move to the next state counts as approval; the same approval could also be given inside Orca through the coordinator session or the TUI dashboard, with the risk of a double start between the two places reduced. Its mechanism is being explored separately and is not decided here.
@@ -135,7 +135,7 @@ JSON, because Python 3.10 has no `tomllib` (`pyproject.toml:16` `requires-python
 | `schema_version` | int | yes | none | Equals `1` |
 | `enabled` | bool | no | `false` | A JSON boolean; `false` makes `once` exit 0 `not_enabled` before any external call |
 | `labels.trigger` | string | no | `issue-watch:trigger` | Non-empty, at most 50 characters, no control characters; matched exact and case-sensitive |
-| `labels.approval` | string | no | none | Do not set it: the approval is the issue field `Approved` set to `Yes` (R35). A config that sets it is rejected with `config_invalid` |
+| `labels.approval` | string | no | none | Do not set it: the approval is the organization issue field `Approved` set to `Yes` (R35). A config that sets it to anything other than the default pseudo label is rejected with `config_invalid` (the loader at `src/superclaude/cli/issue_watch/cycle.py:247-254` accepts only the default value, which stands for the field) |
 | `project_id` | string | yes | none | Matches `^PVT_[A-Za-z0-9_-]{1,64}$` [PROPOSAL; Projects v2 node-id prefix is UNVERIFIED, FU-3] |
 | `owner_account_id` | int | no | absent | If present, an `int` (not `bool`) in 1..10^20−1; a mismatch with `gh api user` `.id` is exit 2 `account_id_mismatch` at cycle time |
 | `worktree` | string | yes | none | Absolute path, existing directory (`worktree_invalid`) |
@@ -833,7 +833,7 @@ The Python floor is 3.10 (`pyproject.toml:16`, CI `test.yml:22`): no `tomllib`,
 
 | Value | Default | Reason |
 |---|---|---|
-| `max_launches` per issue | 1 | one poller launch per approval (the claim session it starts ends after its comments under `--pipeline none` and a coordinator starts the worker; D2 superseded 2026-11-14 and 2026-11-17) |
+| `max_launches` per issue | 1 | one poller launch per approval (at level `none` the claim session it starts ends after its comments and a coordinator starts the worker; D2 superseded 2026-11-14 and 2026-11-17) |
 | `max_launches_per_cycle` | 1 | caps blast radius of a bad cycle |
 | `max_candidates` | 10 | OD-11 (alternatives 5, 8); at r = 4 the call cap already limits k to 8 (section 6.3), so 10 is a ceiling |
 | call cap | 35, 3 reserved | worst cycle 37 calls, 8.88% of 5,000 an hour |
@@ -876,7 +876,7 @@ The implementer records each UNVERIFIED answer in the matching `_assumed_shape`
 | Id | Item | Trigger |
 |---|---|---|
 | FU-1 | Live test; replace every `_assumed_shape` fixture; trace Orca's default agent arguments | before any cron entry |
-| FU-2 | Cron `"0 */5 * * * *"` (six fields, seconds first) | after FU-1 and the shadow run |
+| FU-2 | Cron `"0 */5 * * * *"` (six fields, seconds first) as designed; the entry read on one host on 2026-12-03 is `* * * * *` (five fields, every minute) | after FU-1 and the shadow run |
 | FU-3 | Fine-grained token scope | when the owner moves off the CLI login |
 | FU-4 | Alerting after three bad cycles | built: exit-code sink; transport left to the operator |
 | FU-5 | ETag conditional reads | call budget pressure |
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/docs/designs/issue-watcher.md b/docs/designs/issue-watcher.md
index db8a10c8f..7d3b4c272 100644
--- a/docs/designs/issue-watcher.md
+++ b/docs/designs/issue-watcher.md
@@ -1,6 +1,6 @@
 # Design: `superclaude issue-watch` GitHub issue watcher
 
-**Status:** Implemented and merged in PRs #447 and #448; `enabled` ships as `false`; a `* * * * *` run-all schedule was read on one host on 2026-12-03, and successful cycles were not verified here (live-test records exist through PRs #1092, #1097 and #1116; the retry test is still partial). See the owner-run live test (FU-1), section 14.1 of [issue-watcher-setup.md](issue-watcher-setup.md) (`docs/designs/issue-watcher-setup.md`).
+**Status:** Implemented and merged in PRs #447 and #448; `enabled` ships as `false`; a `* * * * *` run-all schedule was read on one host on 2026-12-03, and successful cycles were not verified here. See the owner-run live test (FU-1), section 14.1 of [issue-watcher-setup.md](issue-watcher-setup.md) (`docs/designs/issue-watcher-setup.md`).
 **Issue:** IronbellyOrg/IronClaude #331
 **Branch:** `ironbelly/issue-331-github-issue-watcher`
 **Source of truth:** `src/superclaude/` -> `make sync-dev` -> `.claude/` (never stage `.claude/`).
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B4 ac=T6.AC4 at=docs/designs/issue-watcher.md:3 anchor="No claim is added that was not read in code or in a merged design" chk=n,n,n,y family=unsourced-claim fix=delete "live-test records exist through PRs #1092, #1097 and #1116; the retry test is still partial", or cite a merged design that says it covers="No claim is added that was not read in code or in a merged design" first=A1 origin=new: The added parenthetical names PRs #1092 and #1097 and says the retry test is partial. No merged doc or code in the repo says either. The only sources found are untracked working notes, .dev/issues/774/issue-summary.md:35 and .dev/issues/774/accuracy-check.md:36. #1116 does appear in docs/designs/orchestrator-mode.md:493.
Saved-probe re-check hit locations (may be empty):

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
