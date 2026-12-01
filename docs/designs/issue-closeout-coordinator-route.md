# Coordinator route after a merge: closeout, unfinished work and cleanup (issue 771)

Status: design for owner approval. Nothing here is implemented. Baseline: `origin/integration` at `2eba2d81fabbfcc8e437470500e4b21cbb446237` (read 2026-12-01); this checkout is master-derived, so every line number below is a line of that commit's file.

Grounding: `index_state: fresh` (`codegraph_status` only, checked 2026-12-01T05:27:22Z, with a note that 173167 references are unresolved from an interrupted index run); no lookup tool was used, so every claim below rests on Grep/Read of the files named. Not run: tests, closeout, cleanup, any GitHub write.

## 1. The gap in one paragraph

After a person merges an issue's pull request, nothing tells the coordinator what to do. `/sc:closeout` and `/sc:worktrees` exist but appear in `src/superclaude/core/WORKER-CONTRACT.md` only in the never-as-worker list (line 23). The Issue pipeline duties (lines 310-327) end at `complete` (line 321) and the stage and continuation rules; none reads a merge or a closeout result. The result of a not-done closeout (`issue.handback: remaining`, `refs/result.md`) has no named reader. The human route (`src/superclaude/core/HOW-WE-WORK.md:365`) is: lessons comment, `/sc:closeout`, unpin, then a person runs `/sc:worktrees archive`, `retire`, `--apply`.

## 2. Facts that bound the design

| # | Fact | Source |
|---|---|---|
| F1 | `/sc:closeout` is for "a person or the orchestrator, never a worker"; it acts only on `MERGED`, never merges, pushes, deletes a branch or worktree, starts work, or asks a question. | `src/superclaude/commands/closeout.md:19,23` and its Will Not list |
| F2 | `branch-landed.sh <PR>` is read-only, prints one line, and distinguishes `MERGED` (exit 0), `OPEN` (1), `UNKNOWN` (2), `NONE` (3) and `CLOSED` = closed without a merge (4). | `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` header |
| F3 | A not-done run leaves the issue open, posts one marked note, returns `how=left_open`, and the result carries `remaining_file`, `remaining[]` and `handback_text`. The file is in a temporary directory the skill never deletes; a caller that needs the criteria later copies them at once. A rerun posts nothing new and returns the same criteria. | `refs/result.md` (hand-back section); `scripts/settle.sh:729-743` per the accuracy check |
| F4 | `/sc:worktrees` is for a person only, on the never-as-worker list; `retire` and `prune` remove only with a typed `--apply`; eight checks gate each removal; `archive` writes to the evidence repo without `--apply` and removes nothing; `list` removes nothing. | `src/superclaude/commands/worktrees.md:15-21,38-40` |
| F5 | The cleanup script reads no Lessons comment, so the person checks it first. | `HOW-WE-WORK.md:365` |
| F6 | The coordinator performs a git or GitHub outward action only when the person's instruction names that action; Full Submit never covers a merge and its go ends when the pull request is merged or closed. | `WORKER-CONTRACT.md:264` (Git and GitHub ownership) |
| F7 | Every issue write by the coordinator needs that issue's grant row. | `WORKER-CONTRACT.md:327` |
| F8 | No surface supplies a merged-versus-closed fact: sweep probes are local git and Orca reads, the watcher store holds claim, approval and launch data, and `claim-status`/`complete` read Project status, not pull request state. `result.md` keeps a pull request number only. | accuracy check rows 11, analysis findings 2 |
| F9 | `/sc:issue --plan` (named in `docs/designs/sc-closeout.md` D22) is not in `src/superclaude/commands/issue.md` on this baseline (grep for `--plan` finds nothing), so the design must not route unfinished work through it. | `git grep -e '--plan' origin/integration -- src/superclaude/commands/issue.md` |
| F10 | `continue.md` is an Implement-stage continuation request for a tasklist, not a closeout result. | `WORKER-CONTRACT.md:325` |

## 3. Decisions

### D1. Who runs closeout after a merge

**The coordinator runs `/sc:closeout <PR>`, in its own session, when the person says in chat that the pull request merged, names it and asks for the closeout** (for example "PR 812 merged, run closeout"). That is the initiator and the only trigger. "PR 812 merged" alone is not enough: it does not name the closeout, so the coordinator answers that it needs the person to ask for the closeout, and runs nothing.

Why this and not an automatic start: F8 shows there is no merge feed, and F6 makes closeout's writes (it closes the issue and posts a note) an outward action that needs the person's naming instruction. The person's sentence, which names the closeout, is both the trigger and that instruction (closeout closes the issue and posts one note, and the sentence asks for exactly that command), so no new permission is invented. The coordinator also needs that issue's grant row (F7); with no grant row it runs nothing and says so.

The person may still type `/sc:closeout <PR>` themselves; this adds the coordinator as a second allowed caller, which F1 already permits. Nothing changes for a worker: closeout stays on the never-as-worker list.

Rejected: a wake-time poll of pull request state by the coordinator. It would be a second loop beside WC-16, needs its own cadence and repeat handling, and F8 shows the existing wake pass cannot supply the fact. It can be a later change if the owner wants it; this design adds none.

### D2. Merged versus closed without a merge

Before running closeout the coordinator runs `branch-landed.sh <PR>` (read-only, F2) and acts on the token:

| Token | Coordinator action |
|---|---|
| `MERGED` | Run `/sc:closeout <PR>` (D1). |
| `CLOSED` (closed unmerged) | Nothing outward. Tell the person the pull request was closed without a merge; no closeout, no cleanup, issue and Status untouched. |
| `OPEN` | Nothing outward. Tell the person it is still open. |
| `NONE` or `UNKNOWN` | Nothing outward. Tell the person the state could not be read and the reason token. |

Only `MERGED` proceeds. The person's words never replace the check: if the person says "merged" and the token is not `MERGED`, the token wins and the coordinator reports the difference. `/sc:closeout` repeats the same check itself, so there are two independent reads and the coordinator's run never merges, pushes or removes anything.

### D3. Who receives a `not_done` result

**The coordinator that ran closeout receives it, and its next step is a note to the person, not a new Task.**

On `closeout.issue.handback: remaining` the coordinator, in the same turn:

1. Copies `issue.remaining[]` and `issue.handback_text` into its run notes for that issue (F3: the verdict file lives in an uncleaned temporary directory, so the criteria are copied at once, not only the path).
2. Tells the person, in one message: the issue stays open, the unmet criteria (each line as returned), and one recommended next step: move the issue's Project Status back to an allowed stage so the existing watcher and continuation rules start the work under their own approval and freeze checks (`WORKER-CONTRACT.md:324-326`), or tell the coordinator a different plan.
3. Does nothing else: no new Task, no worker, no Status move, no plan restart, no cleanup.

Why a note and not a new Task: starting work for a left-open issue needs a plan, an approval and a grant row, and a frozen plan is never restarted (contract line 327 and the frozen-plan rule). A coordinator-created Task would skip the person's decision about whether the remaining criteria are still wanted. The existing Status move is already the person's start signal, so the note reuses it. F9 removes the `/sc:issue --plan` route D22 once named, and F10 forbids reusing `continue.md`.

Repeat safety: a second "PR merged" for the same pull request reruns closeout, which posts no second note (F3); the coordinator sees `PR <N> not_done` already in its run note, restates nothing new beyond "unchanged", and still sends no Task. Other closeout outcomes: `complete` with a closed issue goes to D4; `partial` (an escalated item) is reported to the person with the fixed sentences copied as they are, and nothing else runs; `stopped` is reported with its stop code.

### D4. How person-only cleanup is presented

**The coordinator never runs `/sc:worktrees` and never adds `--apply`.** After a closeout whose issue item is `closed_now` or `already_closed`, it ends its message to the person with the human route of `HOW-WE-WORK.md:365`, filled in with the real names, as text for the person to act on:

1. Post the Lessons comment on the issue, or "no reusable lesson" (the cleanup script reads none, F5).
2. Unpin the worktree.
3. Type `/sc:worktrees list` to see the decision for it (removes nothing), then `/sc:worktrees archive <worktree>` (writes to the evidence repo, removes nothing), then `/sc:worktrees retire <worktree>` and, only when they choose, `--apply`.

For a `left_open` result the coordinator prints no cleanup line at all, because removal needs every related issue closed (F4's eight checks) and the person may reuse the worktree for the remaining work (`HOW-WE-WORK.md` reuse rule). The coordinator writes "archive writes to the evidence repo without `--apply`" where it names archive, so the person is not told it is a preview.

Rejected: the coordinator running `list` for the person. `list` is a dry run, but it is a person-only command (F4), so even a read by the coordinator would widen who may run it.

## 4. Contract text to add (the rule, for the implementer)

In the Issue pipeline duties of `src/superclaude/core/WORKER-CONTRACT.md`, after the Completion bullet, add one bullet **Post-merge finish** that states exactly D1 to D4:

- applies only to an issue under the duties' own conditions and only when the person names the merged pull request in chat and asks for the closeout (a bare "merged" runs nothing); no observation of merge state starts it;
- runs `branch-landed.sh <PR>` first and proceeds only on `MERGED`; every other token ends in a report to the person with no outward action;
- runs `/sc:closeout <PR>` only under that issue's grant row, and never merges, pushes, closes a pull request, moves a Status or removes anything itself;
- on `handback: remaining` copies the criteria and hand-back sentence into its run note and tells the person, starts no Task and no worker, and does not reuse `continue.md`;
- on a closed issue ends its message with the person-typed cleanup route, never types `/sc:worktrees`, never adds `--apply`, and prints no cleanup line for a left-open issue.

Add `Post-merge finish` coverage to the **Never** bullet (line 327): start work for a not-done issue, or run a cleanup verb, from a merge. Keep the never-as-worker list (line 23) unchanged: both commands stay on it. Where `HOW-WE-WORK.md:365` says "runs `/sc:closeout`", add "(or asks the coordinator to)"; copy that file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` as `CLAUDE.md` requires, and refresh the level-table copy if the edit touches it.

## 5. Tests (rule tests, no live action)

In `tests/skills/test_worker_contract.py`, beside `test_the_push_rule_names_full_submit_and_grants_the_coordinator_nothing_on_the_pipeline` (line 3778 on this baseline), add tests that pin each required phrase, each with a mutation that removes it and must fail:

1. The Post-merge finish bullet exists inside Issue pipeline duties and names `branch-landed.sh` with `MERGED` as the only proceeding token, and names `CLOSED`, `OPEN`, `NONE`, `UNKNOWN` as report-only.
2. It names the person's chat sentence as the trigger and names no polling or wake-time observer.
3. It requires the grant row and states that it never merges, pushes, moves a Status or removes.
4. It names `issue.handback: remaining`, copying criteria into the run note, no new Task, no `continue.md`.
5. It states the cleanup lines are for the person to type, never `/sc:worktrees` by the coordinator, never `--apply`, none for `left_open`.
6. Existing pins stay: the never-as-worker list still holds `/sc:closeout` and `/sc:worktrees`, and Full Submit still excludes merge.

Keep `tests/commands/test_worktrees_command.py` unchanged (typed apply, person-only, archive writes without apply). If `HOW-WE-WORK.md` changes, `tests/core/test_how_we_work_worktree_policy.py` must pass with the mirror equal to its source.

## 6. Read-only walkthrough (for the implementer, no live write)

Check on paper that: a merged PR with a done verdict ends in a cleanup message and nothing typed; a closed-unmerged PR ends in a report with no closeout; a not-done verdict leaves one run-note entry and no Task; a repeated "merged" sentence posts nothing new and creates no Task; a missing grant row stops before closeout; an unreadable state stops before closeout.

## 7. Overlap and limits

- Overlaps issue 716 C16-C19 (coordinator and hand-back); this design adds only the duty text and does not settle 716's wider choices. Issues 674 and 761 are separate.
- Not known yet: whether the repository's scheduled cleanup automation is switched on (`scripts/worktree_cleanup_orca_automation.md` declares it off); this design does not depend on it and changes nothing about it.
- Static rule tests do not prove a live coordinator follows the rule.
- If the owner later wants automatic merge detection, that is a new design with its own cadence and tests; the estimate of 12 hours (Medium) does not cover it.

## 8. Owner approval needed

These are my recommendations, not approvals. Implementation does not start until the owner answers, in chat:

1. Trigger is the person's sentence naming the merged pull request and asking for the closeout (D1), with no automatic detection.
2. A not-done result becomes a note to the person with the Status move as the start signal, not a new Task (D3).
3. Cleanup is shown to the person as text to type, with no coordinator run of `/sc:worktrees` (D4).
