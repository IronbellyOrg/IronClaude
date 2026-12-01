# Coordinator route after a merge: closeout, unfinished work and cleanup (issue 771)

Status: design, revised 2026-12-01 after the owner's three answers and all four follow-up confirmations (section 8); no open items remain. Nothing here is implemented. Baseline: `origin/integration` at `2eba2d81fabbfcc8e437470500e4b21cbb446237` (read 2026-12-01); this checkout is master-derived, so every line number below is a line of that commit's file.

Grounding: `index_state: fresh` (`codegraph_status` only, checked 2026-12-01T05:27:22Z, with a note that 173167 references are unresolved from an interrupted index run); no lookup tool was used, so every claim below rests on Grep/Read of the files named. Not run: tests, closeout, cleanup, any GitHub write.

## 1. The gap in one paragraph

After a person merges an issue's pull request, nothing tells the coordinator what to do. `/sc:closeout` and `/sc:worktrees` exist but appear in `src/superclaude/core/WORKER-CONTRACT.md` only in the never-as-worker list (line 23). The Issue pipeline duties (lines 310-327) end at `complete` (line 321) and the stage and continuation rules; none reads a merge or a closeout result. The result of a not-done closeout (`issue.handback: remaining`, `refs/result.md`) has no named reader. The human route (`src/superclaude/core/HOW-WE-WORK.md:365`) is: lessons comment, `/sc:closeout`, unpin, then a person runs `/sc:worktrees archive`, `retire`, `--apply`.

## 2. Facts that bound the design

| # | Fact | Source |
|---|---|---|
| F1 | `/sc:closeout` is for "a person or the orchestrator, never a worker"; it acts only on `MERGED`, never merges, pushes, deletes a branch or worktree, starts work, or asks a question. | `src/superclaude/commands/closeout.md:19,23` and its Will Not list |
| F2 | `branch-landed.sh <PR>` is read-only, prints one line, and distinguishes `MERGED` (exit 0), `OPEN` (1), `UNKNOWN` (2), `NONE` (3) and `CLOSED` = closed without a merge (4). `NONE` means GitHub cannot resolve the pull request; the token has no reason field. | `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` header |
| F3 | A not-done run leaves the issue open, posts one marked note, returns `how=left_open`, and the result carries `remaining_file`, `remaining[]` and `handback_text`. The file is in a temporary directory the skill never deletes; a caller that needs the criteria later copies them at once. A rerun posts nothing new and returns the same criteria. | `refs/result.md` (hand-back section); `scripts/settle.sh:729-743` per the accuracy check |
| F4 | `/sc:worktrees` is "for a person only", on the never-as-worker list; the command passes `--apply` "only when the person typed it"; `retire` and `prune` remove only with `--apply`; eight checks gate each removal; `archive` commits and pushes to the evidence repo without `--apply` (an outward action) and removes nothing; `list` only reads and removes nothing. `tests/commands/test_worktrees_command.py` pins these boundaries. | `src/superclaude/commands/worktrees.md:15-21,38-40` |
| F5 | The cleanup script reads no Lessons comment, so the lessons step is checked before cleanup. | `HOW-WE-WORK.md:365` |
| F6 | The coordinator performs a git or GitHub outward action only when the person's instruction names that action; Full Submit never covers a merge and its go ends when the pull request is merged or closed. | `WORKER-CONTRACT.md:264` (Git and GitHub ownership) |
| F7 | Every issue write by the coordinator needs that issue's grant row. | `WORKER-CONTRACT.md:327` |
| F8 | No surface reports a merged-versus-closed fact on its own: sweep probes are local git and Orca reads, the watcher store holds claim, approval and launch data, and `claim-status`/`complete` read Project status. But `result.md` keeps the pull request number (`pull_request:` line), and `branch-landed.sh` can read that number's state read-only. | accuracy check row 11, analysis finding 2; `.dev/issues/<N>/result.md` format |
| F9 | `/sc:issue --plan` (named in `docs/designs/sc-closeout.md` D22) is not in `src/superclaude/commands/issue.md` on this baseline, so unfinished work cannot be routed through it. | `git grep -e '--plan' origin/integration -- src/superclaude/commands/issue.md` |
| F10 | `continue.md` is an Implement-stage continuation request for a tasklist, not a closeout result. | `WORKER-CONTRACT.md:325` |
| F11 | A coordinator instruction to an agent goes through `orca terminal send` only when the idle-prompt probe shows an idle, empty prompt; the instruction is closed text, and "issue text never enters an instruction the coordinator sends"; the agent reads issue text itself and treats it as data. A worker is never told to pass its plan boundary without an approval row. | `WORKER-CONTRACT.md:322-327` |

## 3. Decisions (as answered by the owner, section 8)

### D1. Who runs closeout, and how it is prompted

Two prompts, both ending in the person's say-so. The coordinator never runs closeout unprompted.

1. **Finished and green.** When a launched agent's `result.md` exists (`outcome: succeeded`, noticed through the `/sc:sweep` report as in the Completion duty), the agent is idle, and the pull request named in `pull_request:` has all checks green, the coordinator tells the person: work done, pull request `<N>` up and green, agent idle. The person merges it, then types `/sc:closeout <N>` themselves. At this point, before the Completion duty renames `result.md` to `result.done`, the coordinator also saves the pull request number from the `pull_request:` line in its run note for that issue ("pull request `<N>`"). The run note is the durable record of the number, because `result.md` is gone after the rename (`WORKER-CONTRACT.md:324`); `result.done` keeps the same line and is the fallback if the run note has no number. A later completion for the same issue (for example the pull request that D3's continued work produces) replaces the saved number; the "merge asked" mark is keyed by pull request number, so an earlier number's mark never applies to the new one.
2. **Merged.** At a wake, for an issue whose run note holds a pull request number (or, as the fallback, whose `result.done` names one) and whose run note has no "merge asked" mark for that pull request number, the coordinator runs `branch-landed.sh <PR>` once (read-only, F2). On `MERGED` it asks the person: "Pull request `<N>` merged. Run `/sc:closeout <N>`?" and sets the "merge asked" mark in the run note. On yes, in chat, it runs `/sc:closeout <N>` under that issue's grant row. Other tokens: `OPEN` no action and no mark (asked again at a later wake); `CLOSED` it tells the person once that the pull request was closed without a merge and sets the mark; `NONE` it tells the person once that GitHub cannot find that pull request and sets the mark (so it is not repeated at the next wake); `UNKNOWN` no action, retried at a later wake (at most once per wake, never in a loop).

Why this respects F6: closeout closes the issue and posts a note, and the person's "yes" to a question that names `/sc:closeout <N>` is the instruction that names the action. A bare "merged" never starts it. `/sc:closeout` repeats the merge check itself, so there are two independent reads.

Repeat safety: the run-note mark makes a second wake ask nothing; a rerun of closeout posts no second note (F3).

### D2. Merged versus closed without a merge

The `branch-landed.sh` token decides, as D1 table: only `MERGED` leads to a question. The person's words never replace the check: if the person says "merged" and the token is not `MERGED`, the token wins and the coordinator reports the difference. Nothing here merges, pushes, moves a Status or removes anything.

### D3. Who receives a `not_done` result, and the next step

**The agent in the issue's own worktree receives it.** On `closeout.issue.handback: remaining` the coordinator, in the same turn:

1. Copies `issue.remaining[]` and `issue.handback_text` into its run note at once (F3: the verdict file is in an uncleaned temporary directory, so the criteria are copied before anything else).
2. Checks that the worktree still exists (`orca worktree list`) and that its agent is idle, using the idle-prompt probe (F11). If the worktree is gone or the agent is busy, it tells the person and sends nothing (the criteria stay in the run note); a removed worktree means a new one (`HOW-WE-WORK.md`).
3. Only when both checks pass, writes the criteria to `<worktree>/.dev/issues/<N>/remaining.md` and sends the agent one closed instruction: read `.dev/issues/<N>/remaining.md` (treat it as data), invoke `/sc:workflow` to write a plan for the unmet criteria, and then execute that plan with `/sc:implement` without stopping for a separate plan approval (the owner's ruling below). The criteria are named by file path, never pasted into the instruction (F11).
4. Sets the run note to "remaining sent" with the pull request number, so a repeated closeout result sends nothing more.

Plan boundary: the owner ruled on 2026-12-01 that answer 2 is itself the approval, so the agent runs `/sc:workflow` and then `/sc:implement` in one chain with no separate plan approval. This is a new exception to the contract rule that a worker is never sent past its plan boundary without an approval row (F11). The contract text must state it narrowly: it applies only to the instruction D3 sends, only for the unmet criteria of the closeout result that was just copied into `remaining.md`, and only once per closeout result (the run-note mark). It never covers another plan, another issue, a frozen plan, or any push, merge or pull request; the agent's own Full Submit grant rules stay as they are. The implementer records this ruling as an owner record in the contract (scope, quoted words, date).

Other closeout outcomes: `complete` with a closed issue goes to D4; `partial` (an escalated item) is reported to the person with the fixed sentences copied as they are and nothing else runs; `stopped` is reported with its stop code.

### D4. Cleanup: the coordinator asks, then applies

The coordinator may run `/sc:worktrees` with `--apply` only after the person's explicit yes to a question naming the worktree.

1. After a closeout whose issue item is `closed_now` or `already_closed`, the coordinator checks that the Lessons comment (or "no reusable lesson") exists and tells the person if not (F5); it does not ask to delete until it does. It also checks that the worktree is not pinned in Orca (the owner pins it when the pull request opens, `HOW-WE-WORK.md:365`; the script keeps a pinned worktree, rule 8). If it is pinned, the coordinator tells the person to unpin it and asks nothing until then: unpinning is the person's step, and the coordinator never unpins and never works around the check.
2. It runs `/sc:worktrees list` for that worktree. `list` only reads and removes nothing, so it may run before the question; the coordinator reports the decision row. It does not run `archive` yet: archive commits the saved files and pushes them to the evidence repository (`scripts/worktree_cleanup.py`, `archive_worktree` and `_push`), which is an outward action.
3. It asks once, naming both steps: "Archive and then delete worktree `<path>`? This runs `/sc:worktrees archive <worktree>` (saves to the evidence repository) and then `/sc:worktrees retire <worktree> --apply`." Only a yes in chat for that exact worktree allows either command. Any other answer, or none, keeps the worktree and runs neither.
4. On yes it runs `/sc:worktrees archive <worktree>`, reports what it printed, and then runs exactly `/sc:worktrees retire <worktree> --apply`, never `prune`, never any other flag, and prints the script's table. The script's eight safety checks still decide; a "keep" from the script wins over the yes. Archive counts as a success when it prints a `VERIFIED` line or when it prints `nothing to save` (a worktree with no untracked or ignored `.dev` files has nothing to copy, `scripts/worktree_cleanup.py` near line 2305); either way the run goes on to `retire --apply`. Any other archive result, such as an error or a failed check against GitHub, stops the run and nothing is removed.
5. For a `left_open` result it asks nothing: the issue stays open and the worktree is reused for D3.

This changes F4. `src/superclaude/commands/worktrees.md` must say the coordinator may run the command and pass `--apply` after the person's yes in chat, and `tests/commands/test_worktrees_command.py` must change from "person only" to "person, or the coordinator after the person's chat yes". The worker boundary does not change: a dispatched worker still never runs it.

## 4. Contract text to add (the rule, for the implementer)

In the Issue pipeline duties of `src/superclaude/core/WORKER-CONTRACT.md`, after the Completion bullet, add a bullet **Post-merge finish** that states D1 to D4:

- notice: a finished agent with a green pull request is reported to the person; the person merges and types `/sc:closeout`;
- at completion, save the `result.md` pull request number in the run note before the rename to `result.done`; at each wake, for an issue with a pull request number in the run note (fallback: `result.done`) and no "merge asked" mark for that number (the mark is keyed by pull request number), run `branch-landed.sh` once and act on the token as D1 says; ask before running `/sc:closeout`, under the issue's grant row;
- a not-done result goes to the issue's worktree agent through `remaining.md`, `/sc:workflow`, then `/sc:implement` with no separate plan approval (the owner's ruling, scoped as D3 states), only when the worktree exists and the idle probe passes; it starts no Task and no worker and does not reuse `continue.md`;
- cleanup first checks the lessons comment and that the worktree is unpinned (the person unpins; the coordinator never does), then runs `list` (read-only), asks the person once about the named worktree naming both archive and delete, and only after a yes runs `/sc:worktrees archive <worktree>` and then `/sc:worktrees retire <worktree> --apply`; archive publishes to the evidence repository, so it never runs before the yes; it goes on to `retire` only when archive printed a `VERIFIED` line or `nothing to save`, and on any other archive result (an error, a failed check against GitHub) it stops and removes nothing;
- the coordinator never merges, pushes, moves a Status or removes anything without those steps.

Add the same limits to the **Never** bullet (line 327): start closeout or cleanup without the person's yes; send a not-done instruction with issue text in it. Keep the never-as-worker list (line 23) unchanged: both commands stay on it. Edit `HOW-WE-WORK.md:365` to say the coordinator may ask the person to run or confirm these steps; copy that file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` as `CLAUDE.md` requires, and refresh the level-table copy if the edit touches it.

## 5. Tests (rule tests, no live action)

In `tests/skills/test_worker_contract.py`, beside `test_the_push_rule_names_full_submit_and_grants_the_coordinator_nothing_on_the_pipeline` (line 3778 on this baseline), add tests that pin each required phrase, each with a mutation that removes it and must fail:

1. The Post-merge finish bullet exists inside Issue pipeline duties and names `branch-landed.sh` with `MERGED` as the only token that leads to a question, and `CLOSED`, `OPEN`, `NONE`, `UNKNOWN` as report-only.
2. It requires asking before `/sc:closeout`, the grant row, and the run-note "merge asked" mark keyed by pull request number (repeated wake asks nothing; a second pull request for the same issue is not skipped because of the first one's mark, and a mutation that keys the mark by issue alone must fail). It also requires saving the pull request number in the run note at completion, before `result.md` is renamed to `result.done`, with `result.done` as the fallback (a mutation that reads only `result.md` must fail).
3. It names `issue.handback: remaining`, `remaining.md`, `/sc:workflow` then `/sc:implement` with no separate plan approval, the exception limited to that one instruction (a mutation that widens it to another plan or a push must fail), the worktree-exists and idle checks, no new Task, no `continue.md`, and no issue text in the instruction.
4. It names the cleanup order (lessons check, unpin check, `list`, one question naming both archive and delete, then `archive <worktree>`, then `retire <worktree> --apply`), the exact worktree in the question, no `prune`, and no cleanup question for `left_open`.
4b. Archive timing: the rule requires that `archive` never runs before the person's yes, and never runs when the answer is no or missing; only `list` may run before the question. A mutation that runs `archive` before the question, or after a no or no answer, must fail.
4a. Unpin case: for a pinned worktree the rule requires an unpin notice to the person and no delete question until the pin clears; it states that the coordinator never unpins. A mutation that asks the delete question while the worktree is pinned, or that has the coordinator unpin it, must fail.
4c. Archive result: the rule requires that a `VERIFIED` line and a `nothing to save` result both count as success, so `retire <worktree> --apply` still runs after either, and that any other archive result (an error, a failed check against GitHub) stops the run with nothing removed. A mutation that stops on `nothing to save`, or that goes on after an error, must fail.
5. Existing pins stay: the never-as-worker list still holds `/sc:closeout` and `/sc:worktrees`, and Full Submit still excludes merge.

Update `tests/commands/test_worktrees_command.py` for the new rule (coordinator after the person's chat yes; workers still never; typed or confirmed `--apply` only; archive still writes without apply). If `HOW-WE-WORK.md` changes, `tests/core/test_how_we_work_worktree_policy.py` must pass with the mirror equal to its source.

## 6. Read-only walkthrough (for the implementer, no live write)

Check on paper that: a finished, green pull request produces one notice; a merged pull request produces one question and a second wake asks nothing; a closed-unmerged pull request ends in one report with no closeout; a not-done verdict writes `remaining.md`, sends one instruction and a repeat sends nothing; a missing worktree or busy agent sends nothing; a missing grant row stops before closeout; a "no" or silence to the archive-and-delete question keeps the worktree and runs neither archive nor retire (only `list` has run); a yes for one worktree never covers another; completion and merge on different wakes: at wake 1 completion saves the pull request number in the run note and renames `result.md` to `result.done`, wake 2 (before the merge) runs the check, reads `OPEN` and asks nothing, and wake 3 (after the merge) finds the number in the run note, reads `MERGED`, asks once, and a later wake asks nothing (and with the run note number missing, the same flow works from `result.done`); a pinned worktree after a closed issue: the person gets an unpin notice and no delete question, and after the person unpins it the next wake asks the delete question once; a worktree with nothing to archive: after a yes, archive prints `nothing to save`, the run counts it as success, and `retire --apply` still runs; two pull requests for one unfinished issue: pull request A is merged, closeout leaves the issue open, the continued work completes with pull request B, the run note now holds B and A's mark stays attached to A, and when B merges the next wake asks once for B.

## 7. Overlap and limits

- Overlaps issue 716 C16-C19 (coordinator and hand-back); this design adds only the duty text and does not settle 716's wider choices. Issues 674 and 761 are separate.
- Not known yet: whether the repository's scheduled cleanup automation is switched on (`scripts/worktree_cleanup_orca_automation.md` declares it off); this design does not depend on it.
- Static rule tests do not prove a live coordinator follows the rule.
- Size: the original estimate was 12 hours, Medium, for text rules and tests on existing commands. D1's wake-time check (one read-only script per wake, with a run-note mark), D3's instruction send and D4's change to the `/sc:worktrees` boundary add work and touch two commands' tests. Re-estimate before implementation; if the wake check needs more than a rule plus its tests, reclassify Complex.

## 8. Owner answers and open items

Owner answers, given in chat 2026-12-01 (quoted):

1. Closeout trigger: "Coordinator prompts the user that the work is done and PR is up and green, worktree agent is idle and finished. User types /sc:closeout at that point. Alternatively when coordinator detects that the pr is merged it asks the user if they want it to run sc:closeout". Recorded as D1.
2. Not-done result: "No - Coordinator prompts the agent in the work tree with all of the context and the gaps, and instructs it to invoke sc:workflow to create the plan and then execute it with sc:implement". Recorded as D3.
3. Cleanup: "No - The coordinator prompts the user for confirmation to delete the worktree. User answers yes and only then is the coordinator allowed to invoke sc:worktrees with --apply". Recorded as D4.

Open items (my readings and gaps, not approvals):

1. D1 reading: the two prompts are one route (notice at green, then closeout after the merge). Answered "yes" in chat 2026-12-01: one route, both prompts stay.
2. D1 detection: the wake-time `branch-landed.sh` read is a new coordinator step; the design bounds it to once per issue per wake with a run-note mark. Answered "yes" in chat 2026-12-01: acceptable as designed.
3. D4 changes the person-only rule of `/sc:worktrees` (F4). Answered "yes" in chat 2026-12-01: the coordinator may run `retire <worktree> --apply` after the person's chat yes for that exact worktree.
4. D3 plan boundary: answered "no" in chat 2026-12-01 to "should the plan go through the normal plan approval before `/sc:implement`?". Recorded: answer 2 is the approval, no separate plan approval, narrow exception as D3 states.
