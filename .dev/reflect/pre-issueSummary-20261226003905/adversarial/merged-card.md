<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (reviewer-1, analyzer) -->
<!-- Merge date: 2026-12-26T01:08:00Z -->
<!-- Source: Variant 1, header lines 1-5 + Variant 2, header lines 1-4 → Target header, Change #8, Disposition: modified-with-rationale, Decision basis: C-003 -->
merged_from: reviewer-1 (analyzer, claude-sonnet-5-6), reviewer-2 (qa, pinned claude-haiku-5-5, observed gpt-6.1-sol)

<!-- Source: Variant 1, verdict line → Target verdict, Change #8, Disposition: modified-with-rationale, Decision basis: C-003 -->
**Verdict: the plan should not be built as written.** It has 5 blocking defects, 1 medium and 2 minor ones.

<!-- Source: Base (original), scope note → Target scope note, Disposition: preserved-exact -->
Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1418`. "Plan" means `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md`.

<!-- Source: Base (original), "What I checked" → Target "What I checked", Disposition: preserved-exact -->
**What I checked.** I compared the plan with `source.md`, the coordinator's decisions, the guide section and the files the tasks edit, and the tests that pin them. I also checked the list of plugin copies (the four the plan names are the only ones needed) and searched for old branch prefixes. I ran nothing.

<!-- Source: Variant 2, line 19 → Target coverage statement after "What I checked", Change #7, Disposition: adopted-from-variant, Decision basis: U-008 -->
Coverage (statement of reviewer 2, not rechecked in the debate): All eight numbered requirements have task mappings. The two inferred requirements marked unmatched are covered in substance by the warning, pointer and agreement-test tasks.

<!-- Source: Variant 1, finding F1 + invariant probe INV-004 → Target F1, Change #6, Disposition: merged-from-multiple, Decision basis: U-001 -->
**F1 (blocking): Task 7 cannot pass.**
- `tests/skills/test_issue_protocol.py:2816-2841` locks the whole of `launch-prompt.md` with a checksum, checked at lines 2886-2893.
- Task 7 adds a sentence to that file (plan line 155), then requires that same test to pass with "no existing assertion changed" (plan line 161).
- The plan never mentions the checksum, and plan line 22 tells the builder to stop in this situation.
- Correction: Task 7 refreshes the pinned digest at `tests/skills/test_issue_protocol.py:2840` with a comment naming the previous digest (precedent at lines 2821-2839), adds that test file to its edits, and plan lines 22 and 161 state this one exception.
- Condition: the new sentence stays outside the `stage.md` clause of the template.

<!-- Source: Variant 1, finding F2 + debate rounds 1 and 2 + invariant probe INV-002 → Target F2, Change #5, Disposition: modified-with-rationale, Decision basis: U-002 -->
**F2 (blocking): Task 3 edits a locked section of `CLAUDE.md`.**
- `tests/core/test_project_claude_md_absolute_rules.py:31-44,70-74` locks the section "Parallel Development with Git Worktrees" with a checksum. The section starts at `CLAUDE.md:139` and includes line 155.
- The test says a change needs the yes of the owner of issue 769 (the earlier trim of `CLAUDE.md`).
- Task 3 runs only the other `CLAUDE.md` test (plan line 90), so this would show up only in the final full test run.
- Ground: a locked rule is broken, not a check Task 3 names; the failure appears in the full test run.
- Line 155 already points to the guide, so the edit can simply be dropped.
- Residue of that remedy: once the line 155 edit is dropped, `CLAUDE.md:155` still says "Two exceptions, as in the guide" while the guide draft (plan line 65) adds a list headed "Exceptions:"; either the guide draft avoids calling the new items exceptions, or line 155 needs the owner approval.

<!-- Source: Variant 1, finding F3 + debate rounds 1 and 2 + invariant probe INV-003 → Target F3, Change #4 and Change #5, Disposition: modified-with-rationale, Decision basis: U-003, S-003 -->
**F3 (blocking): Task 3 makes `CLAUDE.md` larger than allowed.**
- The same test file caps `CLAUDE.md` at 18846 bytes (lines 93-105).
- Measured, the file is now 18785 bytes, so there is room for 61 bytes.
- The planned change to line 128 alone adds about 70 bytes net (30 removed, 29 and 71 added), so the limit is exceeded even when the line 155 edit is dropped.
- This is separate from F2: refreshing the checksum would not lift the size limit.
- Ground: a locked rule is broken, not a check Task 3 names; the failure appears in the full test run.
- Condition: the correction needs a byte budget (net growth of lines 128 plus 132 at most 61, which means no pointer on line 128) and `tests/core/test_project_claude_md_absolute_rules.py` added to Task 3's check.

<!-- Source: Variant 1, finding F4 + Variant 2, finding F1 → Target F4, Change #1, Disposition: merged-from-multiple, Decision basis: C-001 -->
**F4 (blocking): Task 2's check cannot pass as worded.** Plan line 71 excuses missing pointers only in files that Tasks 3 to 8 change. The required list (plan line 43) also includes `WORKER-CONTRACT.md` and `start-worker.md`. Only Task 9 changes those, and neither holds the pointer today.
- Correction: change the permitted range at plan line 71 to Tasks 3 to 9.
- Sources: reviewer-1 F4, reviewer-2 F1

<!-- Source: Variant 1, finding F5 + Variant 2, finding F2 + invariant probe INV-001 → Target F5, Change #2, Disposition: merged-from-multiple, Decision basis: C-002 -->
**F5 (blocking): Task 2's trim drops two reasons to stop.**
- `src/superclaude/core/HOW-WE-WORK.md:415` names "several worktrees" and "a worktree missing from `orca worktree list`" as reasons to stop and ask.
- Neither is among the checks listed earlier in that bullet (same repository, issue and branch; issue open; no other live agent; no uncommitted changes; merged pull request).
- After the cut to "Any other state: stop and ask", an agent whose listed checks all pass would carry on.
- That contradicts "without dropping a rule" (plan line 67) and "still states every rule it stated before" (plan line 70). I found no test that pins these words.
- The finding rests first on "several worktrees" and second on "a worktree missing from `orca worktree list`".
- Correction: keep both stop cases and trim explanatory wording elsewhere in the section.
- Condition: measured with `wc -w`, the section is 499 words, the plan as written lands at 497, keeping "several worktrees" alone gives 499, keeping both cases gives 506, so 6 more words must be trimmed to stay at or under the tested 500.
- Sources: reviewer-1 F5, reviewer-2 F2

<!-- Source: Base (original), finding F6 → Target F6, Disposition: preserved-exact -->
**F6 (minor): the new examples would set off the new warning.** `issue-289-wtrule` (plan lines 118 and 137) has no login name in front. The guide allows that only for a login containing a run of 2 to 4 digits.

<!-- Source: Base (original), finding F7 → Target F7, Disposition: preserved-exact -->
**F7 (minor): some people get no valid name for work with no issue.** Someone whose login has a run of 2 to 4 digits cannot use `<login>/<words>`, and the plan's checker also rejects the words alone (plan line 41). The coordinator's decision does not cover this case.

<!-- Source: Variant 2, finding 3 → Target F8, Change #3, Disposition: adopted-from-variant, Decision basis: U-007 -->
**F8 (medium): final checks named by the source have no task.**
- `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/source.md:34` names lint, formatting and final bounded-diff review. The plan explicitly defers the full test run, but does not similarly assign those other checks (plan lines 29 and 202-208).
- `source.md:34` is a row of an effort estimate, not one of the acceptance criteria at `source.md:77-84`.
- CI runs lint and formatting (`.github/workflows/test.yml:235-241`).
- The final whole-diff review stays uncarried.

<!-- Source: Base (original), note that is not a finding → Target note, Disposition: preserved-exact -->
Noted, not a finding: `docs/user-guide/commands.md:1665` still shows `/sc:git branch create feature/login`. That file is outside the issue's file list.

<!-- Source: Variant 1, findings block rows F1 to F7 + Variant 2, findings block rows F1 to F3 → Target findings block rows F1 to F8, Changes #1, #2, #3, #4, #5, Disposition: merged-from-multiple, Decision basis: C-001, C-002, U-002, U-003, U-007 -->
## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 7 edits launch-prompt.md, which test_issue_protocol.py pins whole by sha256, yet requires that test to pass with no assertion changed; the check cannot pass.","refs":["REQ-1418004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md","line_start":155,"line_end":161},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md","line_start":22,"line_end":22}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 edits CLAUDE.md line 155, inside a section pinned by sha256 in test_project_claude_md_absolute_rules.py (change needs the issue 769 owner's yes); the plan never mentions or runs that test.","refs":["REQ-1418002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md","line_start":83,"line_end":83},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md","line_start":90,"line_end":90}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"CLAUDE.md is 61 bytes under its tested 18846-byte ceiling; Task 3's added text at lines 128 and 155 exceeds it, failing test_claude_md_does_not_grow.","refs":["REQ-1418002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md","line_start":83,"line_end":83}]}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 2's acceptance excuses agreement errors only for files of Tasks 3 to 8, but two listed pointer files (worker contract, start-worker) are changed only by Task 9.","refs":["REQ-1418007"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md","line_start":71,"line_end":71},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md","line_start":43,"line_end":43},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md","line_start":195,"line_end":198},{"role":"spec","path":"src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md","line_start":1,"line_end":8}]}
{"id":"F5","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 2's trim removes the stop cases 'several worktrees' and 'worktree missing from orca worktree list', which no listed check covers, despite requiring that no rule be dropped.","refs":["REQ-1418001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md","line_start":67,"line_end":70},{"role":"spec","path":"src/superclaude/core/HOW-WE-WORK.md","line_start":415,"line_end":415}]}
{"id":"F6","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"The new git and pr-submit examples use login-less issue-289-wtrule, which the guide allows only for digit-run logins, so the new warning would flag them.","refs":["REQ-1418002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md","line_start":118,"line_end":118},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md","line_start":137,"line_end":137}]}
{"id":"F7","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"A login with a 2 to 4 digit run has no valid name for work with no issue: <login>/<words> and the login-less words form are both rejected.","refs":["REQ-1418001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md","line_start":41,"line_end":41}]}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Medium: The coverage matrix omits source.md:34's final verification work. Full tests are explicitly deferred outside the plan, but lint, formatting and final bounded-diff review have no corresponding task or explicit handoff.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/source.md","line_start":34,"line_end":34},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md","line_start":29,"line_end":29},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md","line_start":202,"line_end":208}]}
```
