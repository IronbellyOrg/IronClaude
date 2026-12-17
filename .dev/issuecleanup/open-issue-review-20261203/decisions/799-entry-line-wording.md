# Issue 799 (Coordinator C18): the entry-line wording decision

Read-only research for the owner, 2026-12-03. Nothing was written to GitHub. Code facts were read from `origin/integration` at `806810a3a` (fetched today). Issue facts were read with `gh issue view ... --repo IronbellyOrg/IronClaude`.

## 1. What you are being asked

Issue 799 says that when a hand-back round cannot start, the coordinator must stop with a named reason and "write an entry line" for it. The place that line was meant to go (the work report entry) was dropped when you closed #795 as not planned on 2026-12-02. So the line has no home. You are asked to say where the stop is recorded instead, and in what words.

## 2. Where the issue text asks for the entry line

Issue 799, item C18, "Also in this item", row S07-F35, quoted:

> S07-F35: Make `handback` return a named stop and write an entry line for a failed re-plan and for an unusable worktree, as well as the three existing stops.

And its "Done when" test, quoted:

> also: tests force a failing `--plan --remaining` call and a missing worktree, and each ends with a stop reason and one escalation line in the issue's entry, no worker started.

Its research note adds (from DECISIONS.md line 959): using `escalated` "is not stated in Clay's design (line 616 says nothing is escalated for a hand-back), so this is a recommendation with checks."

So two named stops need a line: (1) the re-plan fails (`--plan --remaining` errors), and (2) the issue's worktree is missing or unusable.

## 3. What an "entry" is in the work report

The work report was a planned page of per-issue entries from the 655 orchestrator design. Each issue got one entry file, created at claim, changed only at named milestones (plan done, blocked or asking, PR opened, review rounds, PR ready, merged) and moved or removed at close. It carried assignee, coordinator and worker links and a last-update time. The command that would write it was `superclaude orchestrator report-entry` (issue #795, item C14).

Today (searched `origin/integration`, `src/superclaude` and `docs/designs`):
- No `superclaude orchestrator` group and no `report-entry` command exists in `src/`. The only mentions are in `docs/designs/sc-closeout.md` (lines 66, 362 to 375, 631, 656), `src/superclaude/skills/sc-closeout-protocol/SKILL.md` (line 21) and `src/superclaude/commands/closeout.md` (line 17).
- The work report skill (#720) was closed as not planned on 2026-12-02. #716's 2026-11-22 status note parks item C8's report-entry line and item C14. Ruling R38 does not adopt the "living work report".
- "Handback" exists as text, not as a command. There is no `handback` verb in `src/superclaude/cli`. Hand-back appears in `src/superclaude/cli/issue_pipeline/brief.py` (round lines in the worker brief, PR #1017), in the closeout result (`issue.handback: remaining`), and as the coordinator duty "Not-done result" in `src/superclaude/core/WORKER-CONTRACT.md` (line 423). So "make `handback` return a named stop" refers to a 655-design verb that was never built; today it is a coordinator duty written in prose.
- Closeout's entry step still exists in `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` (about lines 1130 to 1160) and always escalates `surface_absent`. Issue #1088 (open) records your 2026-12-02 decision to drop that step. It is not yet done.

## 4. What exists today instead of an entry

| Place | What it holds | Fit for a stop line |
|---|---|---|
| Adoption row (`superclaude issue-pipeline adopt-create`, `adopt-mark`, `adopt-show`; `src/superclaude/cli/issue_pipeline/approval_record.py` line 235 onward) | One row per issue and stage, states `reserved`, `started`, `uncertain`. Guards against a double start. | Has a state field but no reason field. Adding a stop state is a code change with tests. |
| Handoff record (`handoff-create`, `handoff-show`, `handoff-mark`; `handoff.py`) | One JSON record per handoff at the three non-`none` levels, with a state and a `cleaned-up` end state. WORKER-CONTRACT calls it "the identity of a handoff". | Same limit: closed states, no free reason line. |
| `src/superclaude/core/WORKER-CONTRACT.md` | The coordinator's run note, kept per issue, keyed by PR number. The Not-done duty already says that if the worktree is gone or the agent is not idle, "it tells the person and sends nothing". | This already is the unusable-worktree stop, just unnamed. |
| Closeout result | `issue.handback`, `issue.remaining[]`, `issue.handback_text` (`refs/result.md` lines 43 to 50). | Carries why a round starts, not why it could not. |
| Issue comments | Closeout already posts one marked note (`<!-- sc:closeout pr=<N> verdict=not_done -->`). | Visible to the team and durable, but a GitHub write. |

## 5. Options

### Option A. A named stop in the run note and a message to you (no entry, no new code)

- Exact lines, written to the coordinator's run note and sent to you in chat:
  `HANDBACK STOPPED issue=<N> pr=<PR> round=<n> why=replan_failed: /sc:workflow --plan --remaining failed; no worker started; the criteria are in the run note.`
  and
  `HANDBACK STOPPED issue=<N> pr=<PR> round=<n> why=worktree_unusable: the issue's worktree is missing or not clean; no worker started.`
- Where: the run note (already specified in WORKER-CONTRACT line 423) plus a chat message. No file or GitHub write.
- What it does: gives the two stops fixed names. C18's test lines become "ends with the stop line in the run note and a message to the person, no worker started".
- Cost or risk: a few lines in WORKER-CONTRACT and the tests. Not visible outside the coordinator session, so a restarted coordinator must re-read its run note. Weakest durability.

### Option B. One marked issue comment

- Exact text, posted once on the issue:
  `<!-- sc:handback issue=<N> pr=<PR> round=<n> stop=replan_failed|worktree_unusable -->` then `Hand-back round <n> did not start: <why>. No worker was started. The unmet criteria are in the closeout note on this issue.`
- Where: a comment on the issue, same pattern and same duplicate check as closeout's marked note.
- What it does: durable, visible to everyone, safe to repeat (the marker stops a second post).
- Cost or risk: a GitHub write by the coordinator. The post-merge finish duty in WORKER-CONTRACT says every GitHub write waits for the person's yes, so each stop would ask you first. Adds noise if a stop repeats. Needs a marker check.

### Option C. Record the stop in the adoption row

- Exact text: a new adoption state `stopped` with `stop=replan_failed|worktree_unusable`, shown by `adopt-show` as `stopped stop=worktree_unusable`.
- Where: the adoption row file read by `adopt-show`.
- What it does: machine-readable, no GitHub write, and a repeat round sees the stop and does not start a worker.
- Cost or risk: a code change in `approval_record.py` (the state change check near line 287) plus tests. The row is keyed by issue and stage, not by round, so a second round's stop needs a design choice. Largest change for a rare event.

### Option D. Keep an "entry" as a small local file

- Exact text, appended to `.dev/issues/<N>/entry.md`:
  `<timestamp> HANDBACK STOPPED round=<n> why=<replan_failed|worktree_unusable>`
- Where: the issue folder in the worktree.
- What it does: keeps C18's wording almost unchanged.
- Cost or risk: re-creates a report surface you just dropped in #795 and #720, with no reader and no owner of the format. Conflicts with the closed decision. Not advised.

## 6. Recommendation

Option A, with the two stop words `replan_failed` and `worktree_unusable` fixed in WORKER-CONTRACT, and C18's two test lines rewritten to "stop line in the run note and a message to the person, no worker started".

Reason: your decisions of 2026-11-22 and 2026-12-02 removed the entry surface; the existing Not-done duty already tells the person and sends nothing when the worktree is gone; and A names the stops without adding a writer, a state or a GitHub write. If you later want durability, Option B can be added on top using the same sentence inside the marker.

What choosing A means for #799: delete "write an entry line" and "one escalation line in the issue's entry" from the issue text, add the two stop names, and keep the rest of C18 (branch `issue-<N>-r<n>`, tracked-only check, tests) as it is.

## 7. UNVERIFIED

- Which "three existing stops" the issue means. They come from the 655 design's `handback` verb, which is not on `integration` and was not read here.
- The 655 design's own wording of the entry line (the archive branch `origin/clayphi/archive-orchestrator-655-20261120` was not opened).
- The local plan files named in #799 (`.dev/brainstorms/20261120-pr686-unify/...`, DECISIONS.md line 959) were not opened; the DECISIONS quote is as copied in the issue.
- Whether #1088 (drop closeout's entry step) has been implemented; it was OPEN when read.
- Whether #800 (C19, settle the terminal before the next round) changes where a stop is recorded; its body was not read in full. Its comment is only a findings-file link.
- `relevance/799.md` and `edits/799-new.md` did not exist when read.

Sources read: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issuecleanup/open-issue-review-20261203/classify/799.md` (verdict: partly merged, size M, entry-line wording needs an owner decision, consistent with the above), `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/analysis/795-relevancy/design-conflicts.md` (opening section only), and issues 799, 795, 800, 716 and 1088 on IronbellyOrg/IronClaude.
