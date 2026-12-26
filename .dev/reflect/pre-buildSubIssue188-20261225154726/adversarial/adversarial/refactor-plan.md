# Refactoring Plan

## In plain words

Background: this is the list of changes that turn the base reviewer card (`variant-1-original.md`) into the merged review card of the plan for sub-issue 1886 (choosing the past cases of the issue 1670 experiment and saving their file snapshots). Sources of the changes: the debate (`debate-transcript.md`), the fault probe (`invariant-probe.md`) and the other card (`variant-2-original.md`).
What each answer does: No answer needed.
Risks: the merged card is what the plan repair works from. A grade copied wrongly would either block a sound plan or let a fault through, so the merge log must show every change below as applied and must not add a finding that is not listed here.

## Overview

- Base: `variant-1-original.md` (score 0.8896, selected by the debate tiebreaker)
- Incorporated: `variant-2-original.md` (V2), probe items INV-002, INV-004, INV-009, INV-010, INV-011, INV-012
- Planned changes: 9. Risk: Low (a short card; no base finding is removed)
- Review: auto-approved (not interactive)
- Terms: "starting list" = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/worker-spec/snapshot-list.tsv`, the 42 cases with their three snapshot ids. "Plan" = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md`. "Specification" = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md`.

## Planned changes

The merged card has a verdict line, then findings M1 to M8 in this order, then notes, then the base's "checked and found sound" and "not checked" text. Each finding keeps the evidence lines of its source and names its source ids.

1. **Verdict line (S-001).** Add at the top: `Verdict: FAIL (2 blocking findings: M1, M2)`. Source: V2's plain verdict. Risk: Low.
2. **M1, archive completeness proof. Blocking (Safety).** Keep the base's F1 unchanged in claim and evidence (plan lines 74-82 and 131, specification line 232). Add: both advocates agree on the grade; the git behaviour was not run by anyone and stays open until the failing-first test runs. Sharpen the recommended change with the probe: prove completeness by walking the tree inside the new repository or by checking the files out, not by looking up ids from the same listing that built the pack (INV-009); the test tree must hold a submodule link and a symbolic link, one test must use an archive that lacks one file and must fail first, and the final task restores at least one real archive (INV-010). Source: base F1, probe. Risk: Low.
3. **M2, extra eligibility conditions. Blocking (Decision).** Add V2's F2, narrowed as its advocate narrowed it: the plan's selection function (plan line 40) requires a second review file and a criteria block, which the specification's selection rule (lines 175-181) does not have; the completion-record condition adds no restriction because the changed-file record already comes from it (census script lines 58-62). State the dispute: the base's advocate grades this Medium because the starting list was built with the same conditions (census script lines 114-115) and today's count is 26 either way (INV-006); the grade stays blocking because correcting plan line 40 changes the required behaviour of the selection function. Recommended change: the selection function keeps only the specification's conditions; inputs that later parts need are checked where the input reader raises (plan line 103), and a case that fails there is named and replaced by the next reserve with the reason recorded. Source: V2 F2, debate X-002. Risk: Medium (disputed grade).
4. **M3, starting list never compared. Medium.** Merge the base's F2 with V2's F1. Grade Medium: V2's advocate withdrew the blocking grade in Round 2 because the sub-issue (lines 22-26) names the list but does not order a comparison. Add the probe: the list is the only record of each case's three ids that does not come from the new census code, so a port fault that picks a wrong id can pass (INV-011). Recommended change: `prepare` reads the starting list, compares the three ids of every drawn case with it, reports any difference, and names and leaves out an eligible case that is not on the list (such a case has no protecting ref). Source: base F2, V2 F1, INV-011, debate X-001 and A-001. Risk: Low.
5. **M4, census test too weak. Medium.** Keep the base's F3 unchanged. Source: base F3. Risk: Low.
6. **M5, ruling text match. Medium (raised from the base's MINOR).** Keep the base's F4 and widen it with the probe: the match takes any line with the word "Ruling" and the text `T<id>`, so a ruling on T10 also removes T1, and a line that says no ruling was recorded removes its task (INV-004). No effect on today's cases was found. Recommended change: match the task number as a whole word on a ruling line, with a test for T1 against T10. Source: base F4, INV-004. Risk: Low.
7. **M6, record of archive hashes rewritten on each run. Medium (new, from the probe).** `save` writes `snapshots.json` from the current run only, so a later plain run drops a reserve added with `--case`, and a run after the source objects are gone drops entries for archives that are still good (plan lines 74 and 89). Recommended change: `save` keeps existing entries whose archive is on disk and matches the recorded hash. Source: INV-002. Risk: Low.
8. **M7, second copy never compared. Medium (new, from the probe).** The plan asks only for a confirmation that the coordinator's second copy exists (plan lines 127 and 133; specification lines 231-233); no step compares its hashes with `snapshots.json`. Recommended change: the coordinator returns the hashes of the second copy and the final task compares them. Source: INV-012. Risk: Low.
9. **Notes and kept text.** Keep the base's F5 as a Note (M8: no step checks that the specification files are added to the change; source.md line 1, plan lines 114-121). Add as Notes, one line each, the probe's LOW items INV-003, INV-007 and INV-008. Keep the base's rejections of the first-pass points and its "not checked" text. Add V2's remark that two cases sharing one archive file is not a defect (C-002), and the qualified assumptions A-001 and A-002 in one line each. Add one line: the V2 card was served by gpt-6.1-sol although haiku was requested, so no verified independence is claimed for that seat. Risk: Low.

## Changes not being made

- V2's blocking grade for the unread starting list is not kept (its own advocate withdrew it).
- V2's PASS for the snapshot records (INF-004) is not kept where it conflicts with M1 (its advocate conceded it was too broad).
- The base's Medium grade for the extra eligibility conditions is not kept (see change 3).
- The first-pass points the base rejected stay rejected: the pack format, replacements (they belong to part 6), and the three others.
