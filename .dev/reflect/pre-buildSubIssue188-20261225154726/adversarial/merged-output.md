<!--
Provenance
Base: /home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225154726/adversarial/adversarial/variant-1-original.md (analyzer seat, claude-sonnet-5-6)
Merge date: 2026-12-25
Sources incorporated:
  - adversarial/variant-2-original.md (qa seat; requested as haiku, served by gpt-6.1-sol)
  - adversarial/invariant-probe.md (items INV-002, INV-003, INV-004, INV-007, INV-008, INV-009, INV-010, INV-011, INV-012)
  - adversarial/debate-transcript.md (points X-001, X-002, X-003, S-001, C-002, A-001, A-002)
Merge plan: adversarial/refactor-plan.md (9 changes)
The short paths above are relative to /home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225154726/
-->

## In plain words

Background: this is the merged reviewer card on the plan for sub-issue 1886 (choosing the past cases of the issue 1670 experiment and saving their file snapshots).
What each answer does: No answer needed.
Risks: the git behaviour behind M1 was not run by anyone. The two reviewers' advocates still disagree on the grade of M2. No verified independence is claimed for the second reviewer's seat.

Verdict: FAIL (2 blocking findings: M1, M2)

<!-- Source: change 1; debate S-001; variant-2-original.md verdict -->

Words used below. A "snapshot" is a saved copy of a folder's files as git recorded them. A "pack" is the archive file of one snapshot. A "protecting ref" is a git pointer that keeps a snapshot's objects from being cleaned up. The "census" is the reading of past task records that lists candidate cases. The "starting list" is `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/worker-spec/snapshot-list.tsv`, the 42 cases with their snapshot ids (two rows, lines 21 and 26, have no accepted id).

## Findings

### M1. Blocking (Safety): the archive completeness proof cannot catch a missing file

<!-- Source: variant-1-original.md F1; invariant-probe.md INV-009, INV-010; debate X-003 (change 2) -->

**Claim.** The archive proof (read-tree, then write-tree) does not look up file objects, so a pack missing files passes `save`; no test removes an object and no later step catches it.

- **What the plan does:** line 74 proves an archive by loading it, reading the folder snapshot (tree) into git's staging area and writing it back out.
- **Why that fails:** `git read-tree` of one tree pre-fills the cached folder ids. `git write-tree` then returns them after checking only that the folder objects exist, never the file contents. An archive missing files still returns the right id. This comes from the reviewer's knowledge of git's source. It was not run, and git's source was not searchable.
- **What else misses it:** the tests (lines 79-82) only damage bytes, and Task 7 (line 131) compares only hash and size.

**Consequence.** The protecting refs are removed when the experiment ends, so an incomplete archive would be the only copy left.

**Evidence.**
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md` lines 74-82 and 131
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` line 232 ("Each archive is proven complete")

**Status.** Both advocates agree on the grade. The git behaviour was not run by anyone and stays open until the failing-first test runs.

**Recommended change.**
- Prove completeness by walking the tree inside the new repository or by checking the files out, not by looking up ids from the same listing that built the pack (INV-009). An object the listing misses would be missed twice. To the fault-finder's knowledge of git (not run), the batch lookup also reports a missing object in its output without failing.
- The test tree must hold a submodule link and a symbolic link. One test must use an archive that lacks one file and must fail first. The final task restores at least one real archive (INV-010). The measured real tree has 1 submodule link and 12 symbolic links, and the restore function is otherwise never run on a real archive (plan lines 25, 74, 76, 79 and 130-132; `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/artifacts/codegraph-grounding.md` line 29; `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md` line 32).
- To confirm the fault: in a throwaway repository, pack everything except one file object, then run `read-tree` and `write-tree`.

**Source ids.** Base F1; INV-009; INV-010; debate X-003.

### M2. Blocking (Decision): the selection function adds eligibility conditions the specification does not have

<!-- Source: variant-2-original.md F2, narrowed in the debate (X-002) (change 3) -->

**Claim.** The plan's selection function (plan line 40) requires a second review file and a criteria block, which the specification's selection rule (lines 175-181) does not have. The completion-record condition on the same line adds no restriction, because the changed-file record already comes from that record (census script lines 58-62).

**Consequence.** A case that meets the specification's rule but lacks its second review file would be removed before the draw, changing the eligible count and the selected cases.

**Evidence.**
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md` lines 40 and 55, and line 103 (where the input reader raises)
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` lines 175-181
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md` lines 22-24
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py` lines 58-62
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/snapshot-list.py` line 11 (the filter that built the starting list; corrected by the citation check from census script lines 114-115, which only define the filter for printed counts)

**The dispute.** The base card's advocate grades this Medium, because the starting list was built with the same conditions (`/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/snapshot-list.py` line 11) and today's count is 26 either way (INV-006; `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.json` lines 3-3016; no live recount was done). The grade stays blocking because correcting plan line 40 changes the required behaviour of the selection function. The base card itself had rejected this point (first-pass finding T1-F4); this finding replaces that rejection.

**Recommended change.** The selection function keeps only the specification's conditions. Corrected after the citation check: the input reader of plan line 103 does not raise for a missing second review (it returns nothing), so it cannot be the place that checks. Instead `prepare` compares every eligible case with the starting list (see M3) and names and leaves out, with the reason recorded, any eligible case that is not on it. Such a case has no protecting ref, and the list was built requiring the second review and the criteria block, so the exclusion becomes visible instead of silent.

**Source ids.** V2 F2; debate X-002.

### M3. Medium: the starting list is never compared with the drawn cases

<!-- Source: variant-1-original.md F2 merged with variant-2-original.md F1; invariant-probe.md INV-011; debate X-001, A-001 (change 4) -->

**Claim.** No task reads the starting list the sub-issue names or compares the drawn snapshot ids with it.

**Consequence.** A case found only by the live census would have no protecting ref. The list also records each case's ids as the old census script found them, so comparing with it catches a port fault that picks a wrong id (INV-011, narrowed by the citation check: the saved census holds the same ids, so the list is not the only such record): the census test uses one built example, and the final check compares two outputs of the same census.

**Evidence.**
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md` lines 22-26
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` line 116
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md` lines 38-42, 45, 55-63 and 130
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/worker-spec/snapshot-list.tsv` lines 1-43

**Grade.** Medium. The second reviewer's advocate withdrew the blocking grade in Round 2, because the sub-issue (lines 22-26) names the list but does not order a comparison.

**Recommended change.** `prepare` reads the starting list, compares the three ids of every drawn case with it, reports any difference, and names and leaves out an eligible case that is not on the list (such a case has no protecting ref).

**Source ids.** Base F2; V2 F1; INV-011; debate X-001 and A-001.

### M4. Medium: the census test is too weak

<!-- Source: variant-1-original.md F3, unchanged (change 5) -->

**Claim.** The census test asks only for one third-attempt row and one non-row. A reader that never sets halts or ruling, or picks the wrong accepted id, can pass, since the eligible tests use hand-made rows.

**Consequence.** A census reader with one of those faults would pass the tests.

**Evidence.**
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md` lines 45-46
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` lines 175-179

**Recommended change.** The base card states no separate change. The gap it names is that no test covers halts, ruling or the choice of the accepted id.

**Source ids.** Base F3.

### M5. Medium: the ruling text match also catches other tasks and "no ruling" lines

<!-- Source: variant-1-original.md F4, raised from MINOR; invariant-probe.md INV-004 (change 6) -->

**Claim.** The ported ruling test matches the text `T<id>` (the task number) on any line that holds the word "Ruling". So a ruling on T10 also excludes T1, and a line that says no ruling was recorded removes its task (INV-004). The specification excludes only a person's ruling.

**Consequence.** Cases can be removed from selection that the specification would keep. No effect on today's cases was found.

**Evidence.**
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md` line 38
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py` line 63
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` line 178
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-remediationSourc-20261126-143726/progress.md` line 9

**Recommended change.** Match the task number as a whole word on a ruling line, with a test for T1 against T10.

**Source ids.** Base F4; INV-004.

### M6. Medium: the record of archive hashes is rewritten on each run

<!-- Source: invariant-probe.md INV-002 (change 7) -->

**Claim.** `save` writes `snapshots.json` from the current run only. A later plain run drops a reserve added with `--case`, and a run after the source objects are gone drops entries for archives that are still good (the type check raises before the existing file is looked at, and a missing case gets no entry).

**Consequence.** The committed record of archive hashes no longer lists every good archive.

**Evidence.**
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md` lines 74 and 89

**Recommended change.** `save` keeps existing entries whose archive is on disk and matches the recorded hash.

**Source ids.** INV-002.

### M7. Medium: the second copy of the archives is never compared

<!-- Source: invariant-probe.md INV-012 (change 8) -->

**Claim.** The plan asks only for a confirmation that the coordinator's second copy exists. No step compares its hashes with `snapshots.json`.

**Consequence.** A confirmation is not enough to keep the archives safe: the first copy sits in an ignored folder of this worktree and goes when the worktree is removed, and the protecting refs go when the experiment ends.

**Evidence.**
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md` lines 127 and 133
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` lines 231-233
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md` line 35

**Recommended change.** The coordinator returns the hashes of the second copy and the final task compares them.

**Source ids.** INV-012.

### M8. Note: no step checks that the specification files are added to the change

<!-- Source: variant-1-original.md F5 (change 9) -->

**Claim.** The request asks for the specification files to be in the same change. Plan line 116 says the folder is committed with this change, but no step or acceptance check adds the files or confirms they were added.

**Consequence.** The specification files could be left out of the change without any step noticing.

**Evidence.**
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/source.md` line 1
- `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md` lines 114-121

**Recommended change.** The base card states no separate change. The gap it names is the missing step or check.

**Source ids.** Base F5.

## Notes

<!-- Source: invariant-probe.md INV-003, INV-007, INV-008; variant-2-original.md and debate C-002; debate A-001, A-002 and metadata (change 9) -->

In these notes, "plan" is `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md` and "grounding file" is `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/artifacts/codegraph-grounding.md`.

- INV-003: `prepare` reads live task records and overwrites `cases.json` with no check against the existing file or `snapshots.json`, so the case list stays fixed only while no record changes (plan lines 38, 55 and 61).
- INV-007: the census reads `.dev/implement/` records, but the input reader looks only under `.dev/tasks/done/` and `to-do/`, in `artifacts/retries/`, and needs a plan file; eligibility does not exclude such a case, and none is eligible today (plan lines 38, 40 and 103; grounding file line 28).
- INV-008: proving completeness by checking files out writes about 75,460 files (about 1.1 GiB unpacked) per real tree for up to 42 proofs, and the plan removes a new pack when its proof fails, including for lack of space; the pack can be written again while the source objects exist (grounding file line 29; plan line 74).
- C-002: two cases sharing one archive file is not a defect (plan line 89).
- A-001, qualified: the starting list and the protecting refs described the same ids when they were made; that is not proof for the day of the real save.
- A-002, qualified: a contradiction between two texts can be graded without a run; a claim about tool behaviour stays open until tested.
- The second reviewer's card was served by gpt-6.1-sol although haiku was requested, so no verified independence is claimed for that seat.

## Checked and found sound

<!-- Source: variant-1-original.md "What I checked", "Coverage slice", "The first-pass (T1) card", "Checked and found sound" (change 9) -->

**What the base card checked.** The plan, `source.md`, the sub-issue, specification sections 4, 5.1 to 5.9, FR-1 to FR-4 and 11, and the design's tables and interfaces. Also the census script, the start of its saved output, the snapshot list and its generator, the reused functions, `.gitignore`, line counts in the specification folder, sample third-attempt briefs and retry folders, and ruling and halt lines in the task records.

- Only `case-census.json` and `scoring-record.json` exceed 1,000 lines.
- `private/` is ignored at `.gitignore:171`.
- The four reused functions are at the cited lines.
- One package with rulings also has listed cases (tasks 4 and 22). No ruling line in its record names either.

**Coverage as the base card reported it, before M2 was added** (the INF ids are the review's coverage rows):
- INF-001 (`cases.py`): covered by Tasks 1, 3 and 5. The completeness check in Task 3 is flawed (M1).
- INF-002 (`run.py` with `prepare` and `save`): covered by Tasks 2 and 4.
- INF-007 (follows the specification and design): covered except for M1. See also M3.
- INF-008 (no model call): covered. No task calls a model.
- INF-009 (nothing changes under `src/`): covered.

**First-pass review points the base card rejected.**
- Pack file as the archive (T1-F2): rejected as a defect. The wording allows it, plan line 25 gives the reason, and the Task 7 request tells the coordinator the size.
- Nothing writes replacements (T1-F3): rejected. Replacements come from the validity check in part 6 of the experiment (specification lines 166 and 462).
- Depends on the coordinator (T1-F5): rejected. Specification section 5.9 and the sub-issue allow it, and a worker may not hide the command in a script.
- Two-per-package cap applied in draw order (T1-F6): rejected. It is repeatable, and the specification leaves it open.
- Three extra eligibility conditions (T1-F4): the base card rejected it because later parts need those inputs. That rejection is not kept; see M2.

## Not checked

<!-- Source: variant-1-original.md (change 9) -->

- The base card ran nothing.
- The base card did not recount the "counts unchanged" figure for the extra eligibility conditions.
- The git behaviour behind M1 was not run, and git's source was not searchable.

## Findings block

```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"The archive proof (read-tree, then write-tree) does not look up file objects, so a pack missing files passes save; no test removes an object and no later step catches it.","refs":["INF-001","INF-007","FR-1"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":74,"line_end":82,"quote":"the tree is read into the index and written back"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":131,"line_end":131},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":232,"line_end":232,"quote":"Each archive is proven complete"}]}
{"id":"M2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"The selection function (plan line 40) requires a second review file and a criteria block, which the specification's selection rule does not have. A case meeting that rule but lacking its second review is removed before the draw, changing the eligible count and selected cases.","refs":["FR-2","INF-003","INF-006"],"citations":[{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":175,"line_end":181},{"role":"spec","path":".dev/issues/1670/sub-issues/01-cases-pin-draw-save.md","line_start":22,"line_end":24},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":40,"line_end":40},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":55,"line_end":55},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":103,"line_end":103},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py","line_start":58,"line_end":62},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/snapshot-list.py","line_start":11,"line_end":11}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No task compares the drawn snapshot ids with the starting list the sub-issue names; a case found only by the live census would have no protecting ref, and a port fault that picks a wrong id can pass.","refs":["INF-003","INF-006","INF-007","FR-1","FR-2"],"citations":[{"role":"spec","path":".dev/issues/1670/sub-issues/01-cases-pin-draw-save.md","line_start":22,"line_end":26},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":116,"line_end":116},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":38,"line_end":42},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":45,"line_end":45},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":55,"line_end":63},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":130,"line_end":130},{"role":"spec","path":".dev/issues/1670/worker-spec/snapshot-list.tsv","line_start":1,"line_end":43}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The census test asks only for one third-attempt row and one non-row; a reader that never sets halts or ruling, or picks the wrong accepted id, can pass, since the eligible tests use hand-made rows.","refs":["INF-001","FR-2"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":45,"line_end":46},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":175,"line_end":179}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The ported ruling test matches the text T<id> anywhere on a line with the word Ruling, so a ruling on T10 also excludes T1, and a line saying no ruling was recorded removes its task. No effect on today's cases was found.","refs":["INF-007"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":38,"line_end":38},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py","line_start":63,"line_end":63},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":178,"line_end":178},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261126-143726/progress.md","line_start":9,"line_end":9}]}
{"id":"M6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"save writes snapshots.json from the current run only, so a later plain run drops a reserve added with --case, and a run after the source objects are gone drops entries for archives that are still good.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":74,"line_end":74},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":89,"line_end":89}]}
{"id":"M7","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The plan asks only for a confirmation that the coordinator's second copy exists; no step compares its hashes with snapshots.json.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":127,"line_end":127},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":133,"line_end":133},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":231,"line_end":233},{"role":"spec","path":".dev/issues/1670/sub-issues/01-cases-pin-draw-save.md","line_start":35,"line_end":35}]}
{"id":"M8","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The request asks for the specification files to be in the same change; the plan says the folder is committed with this change but has no step or check that adds the files or confirms it.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/source.md","line_start":1,"line_end":1},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":114,"line_end":121}]}
```
