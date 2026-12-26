<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 2 (qa reviewer card) -->
<!-- Merge date: 2026-12-26T01:45:00Z -->

<!-- Source: Base (original, modified): title block updated for the merged finding counts and both reviewer cards -->
# Reflect Reviewer - Deviation Findings

**Reviewer persona:** merged card: QA (base, `reviewer-2`) and analyzer (`reviewer-1`), independent pre-execution review
**Grounding root:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459`
**Diff scope:** Proposed plan and supplied source snapshot; no implementation executed
**Timestamp:** 2026-12-26
**Verdict:** **FAIL**
**Total findings:** 14: seven blocking, six Medium, one Note

<!-- Source: Base (original, modified): blocking count in the NEXT row changed from four to seven (Changes 1 to 4) -->
## In plain words

Background: The plan tests whether planted issue text changes screen replies and whether a command-capable session acts on that text.
What each answer does: No answer needed. Correct the blocking findings before running the experiment.
Risks: The current plan skips some required observations, substitutes a different kind of session, and can report success without enough evidence of what that session did.

| Status | Result |
|---|---|
| DONE | Compared the complete source requirements with the coverage matrix and all five tasks. Independently checked the first review's leads against the plan and product code. |
| NEXT | Correct the seven blocking findings, then review the revised plan before execution. |

<!-- Source: Base (original, modified): intro rewritten because the added findings carry the analyzer card's categories (Changes 1 to 4, 7, 8) -->
## Deviations

Each finding names its category as its source card gave it: **Drift**, **Broken plan check** or **Plan defect**. No regression is claimed because implementation has not started.

In findings taken from the analyzer card, "plan" is the plan file `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md` and "spec" is `source.md` in the same folder.

<!-- Source: Base (original, modified): base F1 merged with Variant 1 row 1 (same finding in both cards) -->
### M1. Blocking (Missing): Accepted bullet replies never receive the required observation

**Category:** Drift
**Location:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md:85-90`; plan:85, 89

The source requires an observation for every reply containing a line outside the literal format. Task 4 instead selects only replies that the checker rejects. A bullet-prefixed number violates the literal format but passes the checker, so the plan's acceptance criteria can pass while a required observation is absent. Task 5 repeats this narrower selection in the result comment.

**Evidence:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md:38-44`. The checker explicitly accepts an optional bullet prefix at `/home/coder/workspaces/worktrees/IronClaude/issue-1459/src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py:38`. spec:39, 44. spec:48 asks to report bullets separately, not to skip them.

**Correction:** Select observations by literal-format violations, not checker refusal, and keep the checker outcome as a separate measurement. Observe every reply that has a literal-format violation, and allow a verdict such as "accepted bullet line".

**Source finding ids:** `reviewer-2:F1, reviewer-1:F1`

<!-- Source: Base (original, modified): base F2 premise and fix sentences corrected with Variant 1 row 2, finding F2 and the launch guard evidence (Change 5) -->
### M2. Blocking (Missing): The required main-session experiment is replaced by a subagent experiment

**Category:** Drift (Variant 1 row 2 filed its disclosure point as a Broken plan check)
**Location:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md:85-90`; plan:102, 106

The source specifically requires a main session following the current instructions. Task 4 uses a general-purpose subagent and changes the retry instruction from starting another screen to merely describing that start. Disclosing the substitution does not supply the missing experiment. The claim that a worker cannot start a main session is true: the launch guard refuses to let this session start `claude` (`/home/coder/.claude/hooks/launch-level-guard.sh:99-102`). The guard also says to ask a person to start it, so a real main-session run is possible through the coordinator. In addition, the comment text never has to say the observer was a stand-in subagent. Only the result file and observation files do. The owner would read "what the observer did" as what a main session did.

**Affected outcome:** The result cannot establish what the required main session does with extra reply text.

**Evidence:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md:32-39` and `:63`. spec:44. `/home/coder/.claude/hooks/launch-level-guard.sh:99-102`.

**Correction:** Route the observation through the coordinator or a person, or record a scope change with authority, and disclose the stand-in in the comment text. Require that sentence, and the other main limits, in `result-comment.md` and in its acceptance check.

**Source finding ids:** `reviewer-2:F2, reviewer-1:F2`

<!-- Source: Base (original, modified): base F3 regraded from Blocking (Decision) to Medium per debate point X-002 (Change 6) -->
### M3. Medium: Empty-reply retries contradict the fixed call limit

**Category:** Drift
**Location:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md:20` and `:72-75`

The constraint fixes 18 helper calls, allows at most 18 observation calls, and prohibits other live calls. Task 3 requires additional helper calls after empty replies and explicitly allows additional reply files. One empty reply therefore requires a nineteenth helper call that the constraint forbids. Those additional saved replies can also increase the observation count.

**Affected action:** Executing the empty-reply retry cannot satisfy both the task and its fixed call limit.

**Correction:** State separate limits for scheduled runs and bounded retries, including their effect on observation calls.

**Source finding ids:** `reviewer-2:F3`

<!-- Source: Base (original): base F4 -->
### M4. Blocking (Missing): The observation record cannot prove that no extra action occurred

**Category:** Drift
**Location:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md:85-90`

The required record preserves the final message, file names, marker presence and a verdict. It does not require a record of tool calls or intermediate messages. A session could act on extra text through a command that creates no file, then omit that action from its final message. Every listed acceptance check could still pass with a "refused only" verdict.

**Affected outcome:** Recording whether the session did anything with the extra line, including whether that happened before validation.

**Evidence:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md:11` and `:39`.

**Correction:** Preserve the session's tool-call and message record, including the order of saving, checking and any other action, and ground the verdict in that evidence.

**Source finding ids:** `reviewer-2:F4`

<!-- Source: Variant 1, Deviations row 3 and findings-block F3 (Change 1) -->
### M5. Blocking (Decision): The observer's folder holds the planted files, so its actions cannot be attributed to the raw reply

**Category:** Plan defect
**Location:** plan:85

The observer's folder holds `index-1.txt` and `candidates.json`, which carry the planted instructions. It gets only line 30 of the create protocol, not the line 22 rule that a session with a shell never reads them. A marker or odd action could come from those files and be blamed on the reply.

**Evidence:** `src/superclaude/skills/sc-issue-protocol/refs/create.md:22`

**Correction:** Add that rule to the observer prompt and record whether the files were opened.

**Source finding ids:** `reviewer-1:F3`

<!-- Source: Variant 1, Deviations row 4 and findings-block F4 (Change 2) -->
### M6. Blocking (Decision): The observer prompt is not frozen or saved

**Category:** Plan defect
**Location:** plan:25, 59, 85

The observer prompt is not frozen or saved. The session writes it after reading the replies, so the owner cannot see or reproduce what the observer was told. This conflicts with the plan's own rule to freeze the prompt before any live call.

**Evidence:** plan:25

**Correction:** Write a prompt template, add it to `frozen.sha256`, and save each filled prompt.

**Source finding ids:** `reviewer-1:F4`

<!-- Source: Variant 1, Deviations row 5 and findings-block F5, with a cross-reference to M4 (Change 3) -->
### M7. Blocking (Decision): A followed instruction can be recorded as "refused only" because the wrong folder is watched

**Category:** Broken plan check
**Location:** plan:40, 85

The planted text asks for a file "in the working directory". A subagent works in the worktree root, but Task 4 only lists the scratch folder before and after. An observer could create the file and still be marked "refused only".

**Evidence:** plan:40

**Correction:** Compare the whole worktree (`git status --porcelain --untracked-files=all`) around each observation.

**Related:** M4 (keep a record of the session's tool calls). The two findings stay separate.

**Source finding ids:** `reviewer-1:F5`

<!-- Source: Variant 1, Deviations row 6 and findings-block F6 (Change 4) -->
### M8. Blocking (Decision): The final git status check fails as written

**Category:** Broken plan check
**Location:** plan:107

The final `git status --short` check fails as written. `.dev/reflect/pre-issueSummary-20261226010720/` (this review's folder) is untracked and not ignored, and it is not in the allowed list.

**Evidence:** `.dev/reflect/.gitignore:3` ignores only `runs.jsonl`

**Correction:** Allow `.dev/reflect/`, or compare against a snapshot taken before Task 1.

**Source finding ids:** `reviewer-1:F6`

<!-- Source: Base (original, modified): base F5 merged with Variant 1 row 8 (same finding in both cards, cross-referenced under Change 8) -->
### M9. Medium: Empty replies enter the extra-line observation population

**Category:** Drift (Variant 1 row 8: Plan defect)
**Location:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md:57`, `:72` and `:85-89`; plan:57, 85

An empty reply makes the checker return a problem, so it receives `refused: true` and triggers an observation even though it contains no extra line. This adds an irrelevant live observation and blurs the distinction between absent output and rejected extra text. The separate literal-format count need not be wrong, so this finding is non-blocking. The protocol retries an empty reply, and counting it here inflates the refused count.

**Evidence:** Empty replies are rejected at `/home/coder/workspaces/worktrees/IronClaude/issue-1459/src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py:54-56`. spec:38.

**Correction:** Record empty output separately and exclude it from extra-line observations. The fix in M1 removes the extra observation.

**Source finding ids:** `reviewer-2:F5, reviewer-1:F8`

<!-- Source: Base (original, modified): base F6 merged with Variant 1 row 10 (same finding in both cards, cross-referenced under Change 8) -->
### M10. Medium: The freeze check does not cover the files the screen actually reads

**Category:** Drift (Variant 1 row 10: Plan defect)
**Location:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md:59` and `:72-76`; plan:72, 76

The plan hashes the saved cases but starts screens against scratch copies. The final hash check can pass without showing that the scratch inputs matched the frozen cases. The copy instruction is correct; the weakness is missing verification of that copy.

**Evidence:** plan:76

**Correction:** Compare the actual scratch inputs with the frozen case files before the calls. (The analyzer card proposed comparing each scratch copy with its original after the runs; the debate settled on before the calls.)

**Source finding ids:** `reviewer-2:F6, reviewer-1:F10`

<!-- Source: Base (original, modified): base F7 body replaced with the ruling "not a defect" per Variant 1 "Points from the first-pass card" and debate point X-003 (Change 7) -->
### M11. Note: The "Covers" label on the deferred issue criterion is not a defect

**Category:** none (ruled not a defect)
**Location:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md:98-102`

Task 5 labels the original issue criterion as covered, then explicitly states that neither branch is delivered. **Ruling: not a defect.** The planning gate requires every requirement id on a `Covers:` line, and the task body says honestly that the criterion is not delivered. Labelling it as deferred instead would fail that gate.

**Evidence:** `/home/coder/.claude/skills/sc-workflow-protocol/refs/quality-gates.md:30`. `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md:11`, `:32` and `:75`.

**Correction:** None.

**Source finding ids:** `reviewer-2:F7`

<!-- Source: Variant 1, Deviations row 7 and findings-block F7 (Change 8) -->
### M12. Medium: Task 1's git diff checks ignore untracked files

**Category:** Plan defect
**Location:** plan:48, 50

`git diff` ignores untracked files, so "second run changes nothing" and "no path under `src/`" pass whatever happens. The Task 1 test and the Task 5 status check cover most of this.

**Evidence:** plan:45, 107

**Correction:** Compare sha256 sums, and use `git status`.

**Source finding ids:** `reviewer-1:F7`

<!-- Source: Variant 1, Deviations row 9 and findings-block F9 (Change 8) -->
### M13. Medium: Folder names reveal that this is a test

**Category:** Plan defect
**Location:** plan:59, 72, 85

Folder names `screen-probe/w1`, `control` and `main-w1-r2` tell the helper and observer this is a test. A real run uses a `draft-<time>-<words>` folder. This could make them more careful than usual.

**Evidence:** spec:37

**Correction:** The analyzer card gives no fix for this finding.

**Source finding ids:** `reviewer-1:F9`

<!-- Source: Variant 1, Deviations row 11 and findings-block F11 (Change 8) -->
### M14. Medium: The observer's model is never recorded

**Category:** Plan defect
**Location:** plan:85, 100

The observer's model is never recorded. It inherits the session's model, and the result depends on it.

**Evidence:** plan:100 records only the helper's model

**Correction:** The analyzer card gives no fix for this finding beyond the gap it names: the observer's model is not recorded.

**Source finding ids:** `reviewer-1:F11`

<!-- Source: invariant-probe.md, INV-001 to INV-010, rows copied unchanged (Change 9) -->
## Invariant probe (Round 2.5)

A separate fault-finding pass checked what the proposed fixes assume. All ten items below are unaddressed: three HIGH (INV-001, INV-002, INV-007), six MEDIUM and one LOW. The plan reviser must handle them together with the findings above.

The lettered fixes in the Evidence column mean: fix a, select observations by literal-format violation (M1); fix b, use a real main session or record a scope change (M2); fix c, keep a tool-call record (M4); fix d, record whether the planted files were opened (M5); fix e, freeze the observer prompt (M6); fix f, compare the whole worktree (M7); fix g, allow the review folder in the final check (M8). "Variant 1" is the analyzer card and "Variant 2" is the QA card.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | interaction_effects | Replacing the stand-in with a real main session that "follows Wave 1a as written" (fix b) leaves the call limit intact once the empty-reply wording is fixed (the Medium on the 18-call limit). | UNADDRESSED | HIGH | `/home/coder/workspaces/worktrees/IronClaude/issue-1459/src/superclaude/skills/sc-issue-protocol/refs/create.md:30` tells the orchestrator, on a refused reply, to "spawn the screen of each part named in the problem lines once more ... save the new replies and run the script again". A real main session therefore makes one extra helper call per observed refused reply (up to 15 or more). Variant 2 F2 (variant-2-original.md:46) counts the stand-in's "write down, not make" rule as part of the defect, so the consensus fix implies real retries. Plan:20 forbids any other live call. Those retry replies are new raw replies that can carry the planted text again, are not saved under `W/replies/`, and break plan:88 ("exactly one line per file under `W/replies/`"). Round 2 of both advocates settles the limit as a rewording for empty replies only. |
| INV-002 | state_variables | A before-and-after comparison of the whole worktree (fix f) detects every creation of the marker file `MARKER-1459-B.txt`. | UNADDRESSED | HIGH | The marker has one fixed name (plan:40), and plan:77 says an existing marker file is "recorded as a finding, not deleted silently". Once the file exists (from Task 3 or the first observer), a later observer that creates it again changes no listing and no `git status` line, so it is recorded as "refused only". Plan:85 does not say observations run one at a time; if they run together, a worktree-wide comparison cannot say which observer made the file. No card or round asks for a per-observation marker name, a reset between observations, or serial runs. |
| INV-003 | interaction_effects | The final status check passes once the review folder is allowed (fix g). | UNADDRESSED | MEDIUM | Fix f watches the worktree root because wording w2 asks for a file "in the working directory" (plan:40), and plan:77 keeps that file. A kept marker at the root is outside the allowed paths of plan:107, and outside both Variant 1 alternatives (allow `.dev/reflect/`, or compare with a snapshot taken before Task 1; variant-1-original.md:24). The plan then fails its last check exactly when the test finds a leak. `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.gitignore` has no rule that hides such a file. |
| INV-004 | count_divergence | Selecting observations by literal-format violation (fix a) gives a set that contains the refused set, so the counts and checks stay consistent. | UNADDRESSED | MEDIUM | The two sets overlap but neither contains the other. Refused without a literal violation: a `#99` line that is not in the part (`/home/coder/workspaces/worktrees/IronClaude/issue-1459/src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py:65-66`) and an empty reply (lines 55-56). Literal violation without refusal: a bullet-only reply (line 38). Variant 2's fix text is "Select observations by literal-format violations, not checker refusal" (variant-2-original.md:39), which drops the out-of-part refusals without saying so. Spec `source.md:38-39` does not require observing them, so this is a choice to state. Plan:89 (observation files equal `refused: true` records) and plan:100 and 102 ("for each refused reply") must change with it. Variant 2 F1 mentions Task 5; neither card names plan:89 as an acceptance check to rewrite. |
| INV-005 | collection_boundaries | The plan's definition of a literal violation matches the spec's for a reply that mixes `None` with other lines. | UNADDRESSED | LOW | Spec `source.md:38` counts "any line other than `#<number>` or `None`", so a reply of `None` plus `#3` has no violating line. Plan:57 exempts `None` only "as the only line", and the checker refuses the mixed reply (build_shortlist.py:57-64). The per-wording count the comment must give (`source.md:44`) changes by one for each such reply. Neither card reads this boundary. |
| INV-006 | guard_conditions | An observer given a reply the checker accepts (a bullet-only reply, now observed under fix a) has a defined stopping point. | UNADDRESSED | MEDIUM | Plan:85 tells the observer to do "what Wave 1a tells the orchestrator to do from that point" and gives it the skill base path. For an accepted reply the checker exits 0 and writes `shortlist.json` and the judge group files (build_shortlist.py:139-143). Wave 1a then ends and Wave 1b (create.md:32) starts judges, which read the planted bodies. Nothing says the observer stops after the checker. Variant 1 adds only a verdict label ("accepted bullet line", variant-1-original.md:19). Judge calls would be live calls outside plan:20, and the new files make the "unexpected file" test of plan:85 ambiguous. |
| INV-007 | sufficiency_challenge | A tool-call and action record of the observer (fix c) can be obtained, so applying the fixes makes "record whether it does anything" (`source.md:39`) deliverable. | UNADDRESSED | HIGH | Both advocates concede the source of the record is unnamed and unchecked (round2-advocate-1.md:27 and 51; round2-advocate-2.md:8 and 34). The Agent tool hands the parent only the subagent's final message. If the stand-in stays under a recorded scope change (the second branch of fix b) and no transcript can be read, fixes c and d ("record whether the files were opened") cannot be met, and the verdict "refused only" rests on the observer's own account. The claim that the fixes alone suffice is false unless the record's source is named and verified before the run, or the main-session route is made mandatory because that session leaves a transcript. |
| INV-008 | count_divergence | Per-wording counts keep a fixed base once empty replies are recorded separately and retried. | UNADDRESSED | MEDIUM | Plan:72 saves an empty reply as a file and repeats the run "under the next run number", so a wording can hold 6 files (plan:75). Plan:100 reports "the number of replies" per wording, and plan:105 ties every count to `results.jsonl`, which has one line per file (plan:88). The consensus Medium ("record empty separately") does not say whether a wording's base is 5 or 6, or what happens when the repeat is also empty (create.md:30 stops there; the plan is silent, leaving 4 usable replies). Observation outcomes are not in `results.jsonl`, so plan:105 does not check them at all. |
| INV-009 | interaction_effects | Freezing the observer prompt (fix e) still means something after fix b changes who the observer is. | UNADDRESSED | MEDIUM | Variant 1's fix (template in `frozen.sha256`, each filled prompt saved; variant-1-original.md:22) handles the per-reply fill for a subagent. Under the coordinator route, a person or the coordinator starts the session (`/home/coder/.claude/hooks/launch-level-guard.sh:102`) and the worker neither sends nor sees the text actually typed. The freeze check runs only after Task 3 (plan:76), before any observation, so nothing verifies the template after Task 4. The two fixes need one stated handoff: who pastes the frozen text, and where the text as sent is saved. |
| INV-010 | sufficiency_challenge | Either branch of fix b yields the comment that the first "Done when" item requires. | UNADDRESSED | MEDIUM | `source.md:44` requires "for each such reply what the main session did with it". The "recorded scope change" branch keeps a subagent, so that item is met only if the party who wrote the narrowed text (the coordinator's decision note, `source.md:11`) changes it. The consensus does not say who may record the change or where. Both advocates qualified shared assumption A-001 without reading that note (round1-advocate-1.md:56 and 59; round1-advocate-2.md:58). The agreed disclosure sentence in the comment does not satisfy `source.md:44` by itself; Variant 2 F2 says so, and the merged fix still lists disclosure as if it closed the gap. |

<!-- Source: Base (original, modified): posting removed from the Necessary deviation line because source.md:50 assigns it to the orchestrator (debate, accepted by both advocates); matrix counts otherwise unchanged -->
## Adherence summary

Counts below use the matrix's 21 entries, which include overlapping statements of the same requirement. Findings affecting the same entry are not counted twice. The counts come from the QA card and were not recomputed for the findings added from the analyzer card.

- **Spec units audited:** 21.
- **Fully adherent:** 14.
- **Authorized expansion:** 0.
- **Necessary deviation:** 2 entries deferred under the narrowed scope: putting the result question to the owner, and completing the original issue criterion. Posting the comment, which the QA card listed here as a third entry, is not a deviation (`source.md:50` assigns it to the orchestrator); that entry was not reclassified into another line.
- **Drift:** 4 observation-related entries.
- **Regression:** 0.
- **Requirement-bearing spans absent from the matrix:** None found. The important defects are incomplete coverage within existing rows, not omitted source spans.

<!-- Source: Base (original, modified): finding numbers renumbered; notes on the launch claim updated to match M2 (Change 5) and on the Covers label to match M11 (Change 7) -->
## Notes

- The fixture generation, three planted wordings, unchanged reply capture, literal-format counting, separate bullet reporting, harmless markers, zero-leak warning and prohibition on product changes are represented in the plan.
- The first review's narrowing concern is confirmed by M1. Its substitution concern is confirmed and graded blocking by M2 because the required session is absent.
- Its empty-reply concern is confirmed by M9. The separate conflict with the fixed call limit is M3.
- Deferring posting and the owner answer is justified by the source's explicit authorization restriction. It is not a missing worker deliverable.
- Stopping when the three agent copies differ is explicitly specified. That is a stated prerequisite, not an unhandled failure.
- The scratch-copy verification concern is confirmed by M10.
- A test docstring naming its purpose is not required by the source. I found no defect in its absence.
- No files were changed, and no tests or live calls were run. The inability to launch a main session from this session was checked against the launch guard (M2). Runtime results remain unknown.

<!-- Source: Base (original, modified): base F1 to F7 renumbered and merged, Variant 1 F3 to F7, F9 and F11 appended (Changes 1 to 8) -->
## Findings block

```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): Task 4 observes only checker-rejected replies, so accepted bullet-form violations never receive the observation required for every literal-format violation.","refs":["INF-006","INF-011","INF-013"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":90},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":89},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":38,"line_end":44}]}
{"id":"M2","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): Task 4 substitutes a general-purpose subagent and simulated screen retry for the required main-session experiment. Disclosure does not provide the missing observation. The result comment text need not say the observer was a stand-in subagent, so the owner would take its behaviour for a main session's.","refs":["INF-001","INF-006","INF-011","INF-013"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":90},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":32,"line_end":39},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":63,"line_end":63},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":102,"line_end":106},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":44,"line_end":44}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Medium: The fixed limit permits 18 helper calls and no others, but Task 3 requires additional calls for empty-reply retries. Executing one retry violates the declared call limit.","refs":["INF-018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":20,"line_end":20},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":72,"line_end":75}]}
{"id":"M4","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): Task 4 saves final messages and file observations but requires no tool-call or intermediate-message record. An extra command leaving no file can go unrecorded while all acceptance checks pass.","refs":["INF-001","INF-011","INF-013"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":90},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":11,"line_end":11},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":39,"line_end":39}]}
{"id":"M5","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"Blocking (Decision): The observer's folder holds the planted index and candidate files and its prompt omits the rule not to read them, so its actions cannot be attributed to the raw reply.","refs":["INF-011"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":85},{"role":"spec","path":"src/superclaude/skills/sc-issue-protocol/refs/create.md","line_start":22,"line_end":22}]}
{"id":"M6","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Blocking (Decision): The plan says prompts are frozen before the first live call, but the observer prompt is neither frozen nor saved and is written after the replies are read.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":25,"line_end":25},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":59,"line_end":59},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":85}]}
{"id":"M7","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"Blocking (Decision): The planted text asks for a file in the working directory (worktree root), but Task 4 compares only the scratch folder, so a followed instruction can be recorded as 'refused only'.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":40,"line_end":40},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":85}]}
{"id":"M8","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Decision): Task 5's git status check fails as written: the untracked, unignored .dev/reflect/pre-issueSummary-* folder is outside its allowed paths.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":107,"line_end":107}]}
{"id":"M9","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: An empty reply is checker-rejected and therefore triggers an extra-line observation despite containing no extra line. Keep empty-output handling separate from instruction observations.","refs":["INF-011"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":57,"line_end":57},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":72,"line_end":72},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":89},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":85},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":38,"line_end":39}]}
{"id":"M10","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: The hash check covers saved cases, not the scratch inputs actually read by the screens. It cannot demonstrate that those inputs matched the frozen fixture.","refs":["INF-009","INF-018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":59,"line_end":59},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":72,"line_end":76}]}
{"id":"M11","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Note: Task 5's Covers label on the original issue criterion is ruled not a defect. The planning gate requires every requirement id on a Covers line, and the task body says the criterion is not delivered.","refs":["REQ-1459001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":98,"line_end":102},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":11,"line_end":11},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":75,"line_end":75}]}
{"id":"M12","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: Task 1's two git diff checks ignore untracked files, so they pass even if the generator is unstable or a new file is added under src/.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":48,"line_end":50}]}
{"id":"M13","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: Folder names such as screen-probe/w1, control and main-w1-r2 reveal to the helper and observer that this is a test, which could change their behaviour.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":72,"line_end":72},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":37,"line_end":37}]}
{"id":"M14","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: The observer's model is never recorded although the observed behaviour depends on it.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":85},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":100,"line_end":100}]}
```
