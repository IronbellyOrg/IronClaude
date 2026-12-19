# Reviewer brief 2 of 3 (persona: qa; model class: haiku)

## T1 card excerpt

```yaml
# Tier 1 reflection card (UC-1, mode pre). Inline orchestrator card (hypothesis_source: inline).
mode: pre
subject: the tasklist TASK-WF-issueCloseoutCoo-20261201-114645.md audited against its spec source.md (the design of issue 771)
spec: .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md
tasklist: .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md
coverage:
  parsed_requirements: 0          # the spec carries no R-/REQ-/SPEC-/T- labels (ID_REGEX, fenced code skipped)
  inferred_requirements: 30       # INF-001..INF-030, each quote-pinned to a source.md line (artifacts/coverage-matrix.md)
  coverage_pct: null
  coverage_pct_union: 0.9667
  unmapped_requirements_union: [INF-014]
  S_dev_density: 0.0333
  coverage_degraded: parsed-sparse   # inferred_count (30) > parsed_count (0): Step 1B.2b guard fires, T1 stop forbidden
structural_signals:
  S_scope: 9                      # tasklist items
  S_domains: 2                    # docs (markdown contract, command, guides) and tests
  - id: F-1
    label: MEDIUM
    claim: The planned contract text never says what the coordinator does when the issue has no grant row, yet the walkthrough test of Task 7 lists "a missing grant row stops before closeout" as a case the phrases cover.
    evidence:
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:36 (the Merge check sub-bullet says only "under that issue's grant row")
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:130 (Task 7 walkthrough case)
      - src/superclaude/core/WORKER-CONTRACT.md:359 (the existing Never bullet already forbids an issue write without the grant row)
    recommendation: add the sentence "with no grant row it runs nothing and says so" to the Merge check sub-bullet of Task 1 and pin it in Task 6.
  - id: F-5
    label: NOTE
    claim: Task 4 leaves the guide section at 499 of 500 allowed words, so any later edit of that section trips the cap test.
    evidence:
      - tests/core/test_how_we_work_worktree_policy.py:211 (the cap) and the plan's Task 4 (adds exactly 7 words to 492)
  - id: F-6
    label: NOTE
    claim: The deterministic containment rule leaves INF-014 (the owner-record requirement) unmapped at ratio 0.5, although Task 1 contains the quoted owner ruling; this is a mechanical false negative of the matrix, recorded as it is.
    evidence:
      - .dev/reflect/pre-issueCloseoutCoo-20261201115430/artifacts/coverage-matrix.md
checks_run:
  - all 40 phrases that Task 6 pins occur verbatim in the planned Task 1 text; order of the three cleanup phrases correct; no non-ASCII character, no step marker, no numbered or checkbox line in the planned text (script /tmp/issue-771-phrasecheck.py, run 2026-12-01)
  - every quoted edit anchor of Tasks 2 to 5 and 8 to 9 occurs once in its file (Grep, 2026-12-01)
```

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T11:46:45Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-771 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-771

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

### .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md:1-120

```markdown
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
```

### .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:98-118

```markdown
## Task 6: Pin each Post-merge rule in the contract tests

Depends on: Task 1, Task 2

Append to the end of `tests/skills/test_worker_contract.py` (after the last test, `test_the_adoption_bullet_reads_claim_status_and_keeps_stage_status_for_the_plan_hash`) a section headed `# --- Post-merge finish (issue 771) ---`. Reuse the existing helpers `_duties()`, `_bullet()`, `_without()` and `_contract()` of that file. Add:

- `_post_merge_block()`: from `_duties()`, the line that starts `- **Post-merge finish.**` and every following line up to the next line that starts `- **` (so its indented sub-bullets are included); it asserts there is exactly one such start line.
- `_PM_PHRASES`: a dict of rule name to the exact phrases that must occur in the block; and `_pm_problems(block)`: returns the list of rule names with a missing phrase plus an ordering problem when the phrase `Archive and then delete worktree` does not come before `After the yes it runs` , which does not come before `It then runs exactly`. The rule names and phrases (each phrase is copied from Task 1):
  - `tokens`: `` branch-landed.sh <PR>` once ``, `` `MERGED` is the only token that leads to a question ``, `` `OPEN` reports nothing and sets no mark ``, `` `CLOSED` and `NONE` tell the person once ``, `` `UNKNOWN` reports nothing, sets no mark and is retried at the next wake ``.
  - `ask_and_mark`: `` Only the person's yes in chat starts `/sc:closeout <PR>` ``, `under that issue's grant row`, `keyed by pull request number, never by issue alone`, `A later completion for the same issue replaces the saved number`.
  - `saved_number`: `` At completion, before `result.md` is renamed to `result.done`, the coordinator saves the number from the `pull_request:` line in the run note ``, `` `result.done` keeps that line and is the fallback when the run note holds no number ``.
  - `not_done`: `` `issue.handback: remaining` ``, `` `<worktree>/.dev/issues/<N>/remaining.md` ``, `` run `/sc:workflow` for the unmet criteria, then run `/sc:implement` on the plan it writes without stopping for a separate plan approval ``, `` still exists in `orca worktree list` ``, `idle-prompt probe`, `never carries issue text`, `so a repeated closeout result sends nothing more`, `` It creates no Task and starts no worker, and it never uses `continue.md` ``.
  - `exception_limits`: `is itself the plan approval for this one instruction`, `once per closeout result`, `it never covers another plan, another issue, a frozen plan, or any push, merge or pull request`.
  - `cleanup`: `not pinned in Orca`, `it never unpins and never works around the check`, `` `/sc:worktrees list` for that worktree, which only reads ``, `Archive and then delete worktree`, `Only the person's yes in chat for that exact worktree allows either command`, `any other answer, or none, keeps the worktree and runs neither`, `Archive publishes to the evidence repository, so it never runs before the yes`, `` goes on only when archive printed a `VERIFIED` line or `nothing to save` ``, `any other archive result (an error, a failed check against GitHub) stops the run and removes nothing`, `` never `prune`, never another flag ``, `` A `left_open` result asks nothing about cleanup ``.
- `test_post_merge_finish_states_every_rule`: `_pm_problems(_post_merge_block())` is empty.
- `test_post_merge_phrase_deletion_is_detected` parametrized over every phrase: removing that phrase from the block makes `_pm_problems` return a non-empty list.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q -k post_merge` passes, and removing any one phrase from the contract text makes the matching parametrized case fail (checked by the deletion test itself).
- The test file stays free of em and en dashes and `uv run ruff check tests/skills/test_worker_contract.py` and `uv run ruff format --check tests/skills/test_worker_contract.py` pass.

```

### .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:119-135

```markdown
## Task 7: Add placement, wording and walkthrough tests for the Post-merge rules

Depends on: Task 6

Append more tests in the same section of `tests/skills/test_worker_contract.py` (source section 5 items 1 to 5 and section 6 of ./source.md), using `_post_merge_block()`, `_pm_problems()`, `_duties()` and `_bullet()` from Task 6:

- `test_post_merge_finish_follows_the_completion_bullet`: in `_duties().splitlines()` the line right after the one that starts `- **Completion.**` starts `- **Post-merge finish.**`.
- `test_post_merge_finish_types_nothing_and_adds_no_task`: `terminal send` is not in the block; `continue.md` occurs only in the clause `it never uses` ; the block names the run-note mark and the grant row.
- `test_never_bullet_carries_the_post_merge_limits`: `_bullet("- **Never:**")` holds `start closeout or cleanup without the person's yes`, `send a not-done instruction with issue text in it` and `except the one instruction of the Post-merge finish duty`.
- `test_both_commands_stay_on_the_never_as_worker_list`: the contract line that starts `- **Never-as-worker list**` holds `/sc:closeout` and `/sc:worktrees`, and the block says `stay on the never-as-worker list`; the ownership section still says the Full Submit go never covers a merge (existing text `it never covers a merge`).
- `test_post_merge_mutations_fail` parametrized over replacement pairs, each applied to the block with `str.replace` and expected to make `_pm_problems` non-empty (the design's required mutations): the mark keyed by issue alone (`keyed by pull request number, never by issue alone` to `keyed by issue`); reads only `result.md` (the `result.done` fallback sentence to an empty string); the exception widened (`it never covers another plan, another issue, a frozen plan, or any push, merge or pull request` to `it also covers any other plan`); archive before the question (`After the yes it runs` to `Before it asks, it runs`); archive after a no (`any other answer, or none, keeps the worktree and runs neither` to `any other answer runs archive`); stops on `nothing to save` (`or `nothing to save`` removed); goes on after an error (`stops the run and removes nothing` to `goes on to retire`); the coordinator unpins (`it never unpins` to `it unpins`); asks while pinned (`asks nothing until it is fixed` to `asks anyway`).
- `test_walkthrough_cases_are_covered_by_phrases`: one assertion group per case of section 6 of ./source.md, each naming the phrase that covers it: completion and merge on different wakes (saved number, fallback, `OPEN` reports nothing, `MERGED` asks once, the mark); two pull requests for one unfinished issue (mark keyed by number, later completion replaces the number); a missing worktree or busy agent sends nothing; a missing grant row stops before closeout; no or silence keeps the worktree and runs neither; a pinned worktree gives a notice and no question; nothing to archive still reaches `retire`; a yes for one worktree never covers another (`for that exact worktree`).

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes in full, including every existing test, and each replacement pair in `test_post_merge_mutations_fail` really changes the block (the test asserts `old in block` before replacing).
- `uv run ruff check` and `uv run ruff format --check` pass for `tests/skills/test_worker_contract.py`.

```

### .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:136-145

```markdown
## Task 8: Update the worktrees command tests for the coordinator rule

Depends on: Task 3

In `tests/commands/test_worktrees_command.py`, add `test_the_coordinator_may_run_it_only_after_the_persons_yes` after `test_boundaries_and_the_worker_rule` (source section 5, last paragraph, of ./source.md). It reads `_text()` and `_section("Boundaries")` and asserts: the text holds `or for the coordinator after the person's yes in chat for that exact worktree`; the Triggers section holds `or the coordinator runs it after the person's yes in chat for that exact worktree`; the Options row for `--apply` holds `when the coordinator runs `retire`, only after the person's yes in chat for that exact worktree`; the Boundaries `**Will:**` part holds `Pass `--apply` only when the person typed it, or, for the coordinator, only after the person's yes in chat for that exact worktree and only with `retire``; the Boundaries `**Will Not:**` part holds `Let the coordinator run `archive` or `retire --apply` before the person's yes in chat for that exact worktree, or run `prune` for it`; and the worker rule still holds (`Run as a dispatched worker` in Boundaries and the never-as-worker pointer in the text). Keep every existing test unchanged; they still pass because the pinned phrases stay.

Acceptance criteria:
- `uv run pytest tests/commands/test_worktrees_command.py -q` passes, including `test_no_em_or_en_dash` (the test file holds no em or en dash) and `test_the_command_is_thin`.
- Deleting any one of the five asserted phrases from `src/superclaude/commands/worktrees.md` makes the new test fail (checked once by hand with a temporary copy, not left in the repo).

```

### .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:146-154

```markdown
## Task 9: Pin the guide change in the worktree policy test

Depends on: Task 4

In `tests/core/test_how_we_work_worktree_policy.py`, add the phrase `the coordinator may, after the person's yes` as a new item at the end of the list `_KEY_PHRASES` (the file has parametrized tests `test_section_states_each_rule` and `test_deletion_is_detected` that then check it occurs exactly once in the section and that deleting it is detected).

Acceptance criteria:
- `uv run pytest tests/core/test_how_we_work_worktree_policy.py -q` passes, with the new phrase present once in the section and the word count at or below 500.
- `uv run pytest tests/core tests/commands/test_worktrees_command.py tests/skills/test_worker_contract.py -q` passes, and `uv run ruff check` and `uv run ruff format --check` pass for the three changed test files.
```

### tests/skills/test_worker_contract.py:3802-3812

```python
def test_issue_pipeline_duties_allow_no_typing_into_a_worker_prompt():
    section = _contract().split("### Issue pipeline duties", 1)[1].split("\n### ", 1)[0]
    # the only typing is the two closed continuation bullets, never the plan flow
    # or the wake order
    for bullet in section.splitlines():
        if bullet.startswith(("- **Route B", "- **Plan approval", "- **Wake order")):
            assert "terminal send" not in bullet
        if "terminal send" in bullet:
            assert bullet.startswith("- **Continuation of a person's move")
    assert "terminal send" in section
    assert "types nothing into a worker's terminal" in section
```

### tests/skills/test_worker_contract.py:3828-3837

```python
def _duties() -> str:
    text = _contract()
    start = text.index("### Issue pipeline duties")
    return text[start : text.index("### Worked example", start)]


def _ownership() -> str:
    text = _contract()
    start = text.index("### Git and GitHub ownership")
    return text[start : text.index("### Reading a result", start)]
```

### tests/skills/test_worker_contract.py:4004-4012

```python
def _bullet(start: str) -> str:
    found = [ln for ln in _duties().splitlines() if ln.startswith(start)]
    assert len(found) == 1, start
    return found[0]


def _without(text: str, sentence: str) -> str:
    assert sentence in text, sentence
    return text.replace(sentence, "")
```

### tests/skills/test_worker_contract.py:4264-4272

```python
def test_never_bullet_keeps_the_status_move_rule_and_adds_no_backward_move():
    b = _bullet("- **Never:**")
    assert "act on a Status move alone" in b and "move a Status backward" in b


def test_the_adoption_bullet_reads_claim_status_and_keeps_stage_status_for_the_plan_hash():
    b = _bullet("- **Adopt from sources")
    assert "claim-status --repo <the issue's repo> <N>" in b
    assert "`stage-status` stays for the plan-hash approval only" in b
```

### tests/commands/test_worktrees_command.py:113-121

```python
def test_apply_is_passed_only_when_typed():
    text = _text()
    assert "Pass `--apply` only when the person typed it" in text
    assert "Add `--apply`, a force flag or any other flag of its own" in _section(
        "Boundaries"
    )
    assert "`list`, `retire` and `prune` are dry runs unless you type `--apply`" in text
    # archive is the one verb that writes without --apply (to the evidence repo only)
    assert "`archive` is the one verb that writes without it" in text
```

### tests/commands/test_worktrees_command.py:144-151

```python
def test_boundaries_and_the_worker_rule():
    text = _text()
    boundaries = _section("Boundaries")
    assert "**Will:**" in boundaries and "**Will Not:**" in boundaries
    assert "Merge anything, push to a source repo" in boundaries
    assert "Run as a dispatched worker" in boundaries
    assert "never-as-worker list in `~/.claude/WORKER-CONTRACT.md`" in text
    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
```

### tests/commands/test_worktrees_command.py:164-165

```python
def test_the_command_is_thin():
    assert len(_text().splitlines()) <= 110
```

### tests/core/test_how_we_work_worktree_policy.py:141-182

```python
_SECTION_HEADING = "## Worktrees and branches"
_ORCA_HEADING = "## Orca coordination"
_BANNED_PHRASES = [
    "Every verb is a dry run",
    "every verb is a dry run",
    "Verbs (a dry run unless --apply is given)",
]
# One exact phrase per rule of the section; each occurs once in it.
_KEY_PHRASES = [
    "new worktree and branch",
    "One writer per worktree",
    "original worktree while it still exists",
    "--ff-only",
    "stop and ask",
    "/sc:issue --claim",
    "at most 24 characters",
    "no spaces",
    "no run of 2 to 4 digits",
    "Lessons comment",
    "pins the worktree",
    "checks that comment first",
    "is exempt",
    "handoff of unfinished work",
    "at its default location",
    "Supervised workers follow",
    "same repository, issue and branch",
    "no other live agent",
    "no uncommitted changes",
    "the PR that counts",
    "the watcher claims by itself",
    "after the first session has stopped",
    "Neither refuses an issue that already has a worktree",
    "iteration start check asks the owner first",
    "skips only the already-claimed check",
    "match on repository, issue and branch",
    "drop them and keep",
    "never stop on it",
    "is left out: use",
    "keeps the launcher's",
    "own `.dev/` notes",
    "issue 881",
]
```

### tests/core/test_how_we_work_worktree_policy.py:211-212

```python
def test_section_is_within_the_word_cap():
    assert len(_section().split()) <= 500
```

## Coverage slice

| Row | Source | Spec line | Best task | Ratio | Match | Verbatim quote |
| INF-001 | inferred | source.md:31 | Task 1 | 0.8 | containment -> Task 1 | The coordinator never runs closeout unprompted. |
| INF-002 | inferred | source.md:33 | Task 1 | 0.909 | containment -> Task 1 | the coordinator tells the person: work done, pull request `<N>` up and green, agent idle. |
| INF-003 | inferred | source.md:33 | Task 1 | 1.0 | containment -> Task 1 | the coordinator also saves the pull request number from the `pull_request:` line in its run note for that issue |
| INF-004 | inferred | source.md:33 | Task 1 | 0.917 | containment -> Task 1 | the "merge asked" mark is keyed by pull request number, so an earlier number's mark never applies to the new one. |
| INF-005 | inferred | source.md:34 | Task 1 | 0.909 | containment -> Task 1 | the coordinator runs `branch-landed.sh <PR>` once (read-only, F2). On `MERGED` it asks the person |
| INF-006 | inferred | source.md:34 | Task 1 | 1.0 | containment -> Task 1 | `CLOSED` it tells the person once that the pull request was closed without a merge and sets the mark; `NONE` it tells the person once that GitHub cannot find that pull request and sets the mark |
| INF-007 | inferred | source.md:34 | Task 1 | 1.0 | containment -> Task 1 | On yes, in chat, it runs `/sc:closeout <N>` under that issue's grant row. |
| INF-008 | inferred | source.md:42 | Task 1 | 0.875 | containment -> Task 1 | if the person says "merged" and the token is not `MERGED`, the token wins and the coordinator reports the difference |
| INF-009 | inferred | source.md:48 | Task 1 | 1.0 | containment -> Task 1 | Copies `issue.remaining[]` and `issue.handback_text` into its run note at once |
| INF-010 | inferred | source.md:49 | Task 1 | 1.0 | containment -> Task 1 | Checks that the worktree still exists (`orca worktree list`) and that its agent is idle |
| INF-011 | inferred | source.md:50 | Task 1 | 1.0 | containment -> Task 1 | writes the criteria to `<worktree>/.dev/issues/<N>/remaining.md` and sends the agent one closed instruction |
| INF-012 | inferred | source.md:51 | Task 1 | 1.0 | containment -> Task 1 | Sets the run note to "remaining sent" with the pull request number, so a repeated closeout result sends nothing more. |
| INF-013 | inferred | source.md:53 | Task 1 | 1.0 | containment -> Task 1 | It never covers another plan, another issue, a frozen plan, or any push, merge or pull request |
| INF-014 | inferred | source.md:53 | Task 1 | 0.5 | none | The implementer records this ruling as an owner record in the contract (scope, quoted words, date). |
| INF-015 | inferred | source.md:55 | Task 1 | 0.929 | containment -> Task 1 | `partial` (an escalated item) is reported to the person with the fixed sentences copied as they are and nothing else runs; `stopped` is reported with its stop code. |
| INF-016 | inferred | source.md:61 | Task 1 | 1.0 | containment -> Task 1 | If it is pinned, the coordinator tells the person to unpin it and asks nothing until then |
| INF-017 | inferred | source.md:62 | Task 1 | 1.0 | containment -> Task 1 | It runs `/sc:worktrees list` for that worktree. |
| INF-018 | inferred | source.md:63 | Task 1 | 1.0 | containment -> Task 1 | It asks once, naming both steps |
| INF-019 | inferred | source.md:64 | Task 1 | 0.625 | containment -> Task 1 | Archive counts as a success when it prints a `VERIFIED` line or when it prints `nothing to save` |
| INF-020 | inferred | source.md:65 | Task 6 | 0.8 | containment -> Task 6 | For a `left_open` result it asks nothing: the issue stays open and the worktree is reused for D3. |
| INF-021 | inferred | source.md:67 | Task 3 | 0.929 | containment -> Task 3 | `src/superclaude/commands/worktrees.md` must say the coordinator may run the command and pass `--apply` after the person's yes in chat |
| INF-022 | inferred | source.md:71 | Task 1 | 1.0 | containment -> Task 1 | add a bullet **Post-merge finish** that states D1 to D4 |
| INF-023 | inferred | source.md:79 | Task 1 | 0.667 | containment -> Task 1 | Add the same limits to the **Never** bullet (line 327) |
| INF-024 | inferred | source.md:79 | Task 4 | 0.667 | containment -> Task 4 | Edit `HOW-WE-WORK.md:365` to say the coordinator may ask the person to run or confirm these steps |
| INF-025 | inferred | source.md:79 | Task 4 | 0.833 | containment -> Task 4 | copy that file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` |
| INF-026 | inferred | source.md:79 | Task 1 | 0.857 | containment -> Task 1 | Keep the never-as-worker list (line 23) unchanged |
| INF-027 | inferred | source.md:83 | Task 6 | 0.75 | containment -> Task 6 | add tests that pin each required phrase, each with a mutation that removes it and must fail |
| INF-028 | inferred | source.md:94 | Task 8 | 1.0 | containment -> Task 8 | Update `tests/commands/test_worktrees_command.py` for the new rule |
| INF-029 | inferred | source.md:94 | Task 4 | 0.875 | containment -> Task 4 | `tests/core/test_how_we_work_worktree_policy.py` must pass with the mirror equal to its source |
| INF-030 | inferred | source.md:98 | Task 1 | 0.667 | containment -> Task 1 | Check on paper that: a finished, green pull request produces one notice |
