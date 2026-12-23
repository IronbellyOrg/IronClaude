review: 2 of 4

<!-- Saved by the orchestrator from the reply of the reflect-reviewer agent (re-reviewer, opus slot). Brief: brief.md in this folder. Diff: diff-w.txt in this folder. The reply's Step 1 evidence block copied the 41 AFTER and 29 BEFORE changed lines verbatim from diff-w.txt; they are left out here to avoid a second copy of the same 135 diff lines, everything else is as returned. -->

# Re-review of the regenerated plan for issue 1582 (the developer guide rewrite)

**Reviewer persona**: re-reviewer, reading only. I checked the changed lines and the four earlier blocking findings.
**Grounding root**: /home/coder/workspaces/worktrees/IronClaude/issue-1582
**Diff scope**: BASELINE /home/coder/workspaces/worktrees/IronClaude/issue-1582/.dev/tasks/archive/TASK-WF-designSpec-20261222-211729/TASK-WF-designSpec-20261222-211729.md against CANDIDATE /home/coder/workspaces/worktrees/IronClaude/issue-1582/.dev/tasks/to-do/TASK-WF-designSpec-20261222-221656/TASK-WF-designSpec-20261222-221656.md. The diff is the one the coordinator supplied: /home/coder/workspaces/worktrees/IronClaude/issue-1582/.dev/reflect/rereview-TASK-WF-designSpec-20261222-221656-1/diff-w.txt
**Timestamp**: 2026-12-22
**Verdict**: PASS with notes. No blocking finding is open.

## Step 1: evidence block

Role self-check (done before any finding). I used Grep with regex-escaped literal strings.
- The BEFORE strings were found in BASELINE: "inline_repo_paths_exist` pass for these sections" at line 166, "failing both pinned tests for each removed name" at line 248, "and `/sc:iteration-plan` in backticks and does not wrap" at line 48, and "re-reads every row of every section and sets OK" at line 242.
- The same four strings are absent from CANDIDATE.
- The AFTER strings were found in CANDIDATE: "_hits_message(hits)" at line 36, "passes in full (its last old hit, in 8.5, is removed here)" at line 202, and "confirm that only the closeout test fails" at line 254.
- The roles were not swapped.

BEFORE (baseline) and AFTER (candidate): the changed lines are those of diff-w.txt in this folder (baseline lines 6, 35, 40, 48, 61, 67, 74, 89, 95, 102, 108, 117, 123, 130, 137, 145, 150, 151, 160, 166, 180, 194, 201, 208, 214, 220, 233, 242, 248; candidate lines 6, 25, 36, 41, 49, 62, 68, 75, 90, 96, 98, 104, 110, 112, 120, 126, 128, 134, 141, 142, 150, 155, 156, 158, 166, 172, 174, 187, 188, 202, 204, 210, 217, 218, 224, 230, 232, 244, 246, 254, 260).

## Re-check of the earlier blocking findings

All four are now resolved. I judged each one from the AFTER text only.

### B1: whole-guide tests could not pass at the end of their tasks. Resolved.

The repair has two parts:
- The helpers now say which heading each hit sits under. `_prose_lines` returns the heading of every line, and `_hits_message` prints heading, line number and matched text (candidate line 36).
- Each section task's criterion is now worded as "the failure output names no hit under this task's headings". Each test's first full pass sits where its last old hit is removed (candidate line 25).

I checked every reworded criterion against the old guide, /home/coder/workspaces/worktrees/IronClaude/issue-1582/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md.

| Test family | Hits in the old guide (outside fences, which is what the test reads) | Section and task that removes them | Does the reworded criterion hold? |
|---|---|---|---|
| Size ranges and old wrong sentences | 53, 54, 55, 59, 75 (section 1); 307, 370 (section 3); 592, 786 (section 5, 786 is under 5.10); 1212, 1215, 1240, 1287 (section 9). No hit after line 1306 | Tasks 5, 7, 9 and 13 | Yes. Task 5 (line 96) correctly keeps `~80-150` out of the "absent from the whole guide" clause. Task 13 (line 217) names exactly the last hits: 1212, 1215, 1240, 1287 |
| Counts and tag text ("drift") | 415, 419 (section 4); 981, 986, 987, 1000, 1002 (7.7); 1154 (8.5). Old lines 278, 1260 and 1757 match the pattern but sit inside fences: 278 is in a yaml block, 1260 in the block opened at 1253, 1757 in the block opened at 1670 | Tasks 8, 11 and 12 | Yes. Section 3 and sections 6 to 7.6 have no prose hits. Task 12 (line 202) is the first full pass, which is correct |
| Dead inline repo paths | Section 2: 134, 181, 220. Section 10: 1312, 1373, 1425, 1495. All 49 other inline paths exist (I checked with Glob, including 712, 999 to 1003, 1154, 1605 to 1943, 2195 and 2196) | Task 6 (section 2) and Task 14 (section 10) | Yes for Tasks 10, 12 and 14. One gap remains for section 2, see F3 |
| Labels and table of contents | The unlabelled `---` blocks in appendices A to C (old lines 2000 to 2180) | Task 15 | Yes (line 244) |

Tasks 7, 8 and 9 also name tests that read only labelled blocks, or the anchor test. Each of these passes once the earlier sections are labelled, because unlabelled old blocks are invisible to them. No unpassable criterion remains.

### B2: Task 2's own definition made its expected result impossible. Resolved.

- The phrase-rule test no longer requires `/sc:iteration-plan` (candidate line 49).
- Old guide line 992 is the only line starting `- The never-as-worker list (`, and it holds `/sc:agent`, `/sc:closeout` and `/sc:post-release` in backticks.
- The other lines that use the phrase (386, 981 and 2214) hold no `/sc:agent`.
- So the Task 2 criterion (candidate line 55, "phrase-rule test passes on the old guide") now holds.
- The contract line, /home/coder/workspaces/worktrees/IronClaude/issue-1582/src/superclaude/core/WORKER-CONTRACT.md line 24, names `/sc:iteration-plan` before the cut sentence. The contract-line test therefore fails on the old guide and passes after Task 11, as intended.

### B3: the mutation check expected two tests to fail when only one can. Resolved.

Candidate lines 254 and 260 now expect only the matching test to fail for each removed name:
- /home/coder/workspaces/worktrees/IronClaude/issue-1582/tests/docs/test_post_release_docs.py line 106 checks only `/sc:post-release`.
- /home/coder/workspaces/worktrees/IronClaude/issue-1582/tests/skills/test_closeout_protocol.py lines 4297 to 4302 check only `/sc:closeout`, on lines that hold the phrase and `/sc:agent`.

The line is restored from a saved copy of the new line, not from Task 1's copy of the old guide.

### B4: no task re-fetched the two Claude Code pages at the end. Resolved.

Task 16 (candidate line 254) now re-fetches both pages before the final ledger pass and before the gates, compares each class C quote, and records "changed" or "unchanged". Its acceptance criterion (line 260) requires that result together with the fetch dates.

## New findings in the changed lines

None of these is blocking. They are listed again under follow-up candidates.

- **F1. Medium (origin=changed, Task 1, candidate line 36). The heading level is not stated.** `_prose_lines` returns "the heading each line sits under" but does not say which heading levels count. The boundary fixture only mentions a `## ` line.
  - Tasks 10 and 11 (lines 172 and 187) must tell hits under `### 7.1` to `### 7.6` apart from hits under `### 7.7`.
  - That only works if `###` headings count. If the implementer counts only `##` headings, the 7.7 hits print under `## 7. Integration Patterns`, and neither criterion can be judged.
  - This needs one assumption by the implementer, so it is Medium, not Blocking.
  - Fix: say "the nearest heading of any level (`#` to `###`) outside fences".
- **F2. Note (origin=changed, Task 15, candidate line 244). "For the first time" may be false.** The criterion says the table-of-contents test passes in full "for the first time" at Task 15. But Task 5 already writes a table of contents that links every `## N.` heading and the old appendix headings, which exist at old lines 2000, 2072, 2140, 2185 and 2199. So the test can already pass after Task 5. The check itself ("passes") still holds; only the side remark may be wrong.
- **F3. Medium (origin=changed, Task 14 line 230, and Task 6 line 110). Section 2's dead paths are not checked until Task 14.**
  - Task 14 calls old lines 1312, 1373, 1425 and 1495 "the last dead inline paths".
  - Section 2 has three more, at old lines 134, 181 and 220: `src/superclaude/commands/hello.md`, `src/superclaude/agents/greeter.md` and `src/superclaude/skills/hello/SKILL.md`. None of these files exists.
  - Task 6's body tells the writer to move them into fenced `text` blocks, but no Task 6 criterion checks the inline-path test under section 2.
  - A miss would first show at Task 14, whose scope is section 10.
- **F4. Note (origin=changed, Task 16, candidate line 254). "The run folder" is never defined.** The mutation check saves the new pinned line "to a file in the run folder". The plan never says what that folder is. Task 1 names only the `mktemp -d` folder that holds the saved old guide, and ./artifacts/.

## Follow-up candidates (Medium and Note; none blocks)

- F1, Medium: say which heading levels `_prose_lines` uses.
- F3, Medium: add a Task 6 criterion that `test_guide_inline_repo_paths_exist` names no hit under section 2, or drop "last" from line 230.
- F2, Note: drop "for the first time" for the table-of-contents test.
- F4, Note: name the folder for the saved pinned line, for example ./artifacts/.

## Coverage

What I covered:
- All 41 changed AFTER lines and their 29 BEFORE lines.
- The four earlier blocking findings, checked against the old guide's headings and every hit for the size-range, wrong-sentence, drift and inline-path patterns. I used Grep over the whole old guide and checked file existence with Glob.
- The two pinned tests, the contract line, and the Revision 1 section of the spec at /home/coder/workspaces/worktrees/IronClaude/issue-1582/.dev/tasks/to-do/TASK-WF-designSpec-20261222-221656/source.md.

What I did not cover:
- Task bodies that did not change, except where a changed criterion depends on them.
- Whether YAML can parse the `plain` fragments in the future guide.
- I did not run any test. Pass and fail predictions come from reading the patterns and the old guide.

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "returns the line number, the heading each line sits under and the text of every line outside fences", "claim": "The heading level is unstated; if only ## headings are recorded, hits under 7.7 print under section 7 and the Task 10 and Task 11 section criteria cannot tell 7.1 to 7.6 from 7.7.", "origin": "changed"}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`test_guide_toc_targets_exist` and `test_guide_examples_are_labelled` pass in full for the first time", "claim": "The table-of-contents test can already pass after Task 5, which links the existing old appendix headings, so 'for the first time' at Task 15 may be false; the pass check itself holds.", "origin": "changed"}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "(the last dead inline paths, old lines 1312, 1373, 1425 and 1495, are removed here)", "claim": "Section 2 has three more dead inline paths (old lines 134, 181, 220) and no Task 6 criterion checks the inline-path test there, so a miss surfaces only at Task 14.", "origin": "changed"}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "to a file in the run folder", "claim": "The mutation check saves the new pinned line to 'the run folder', which the plan never defines.", "origin": "changed"}
{"prior": "B1", "status": "resolved"}
{"prior": "B2", "status": "resolved"}
{"prior": "B3", "status": "resolved"}
{"prior": "B4", "status": "resolved"}
```
