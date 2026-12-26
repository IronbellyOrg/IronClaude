ID: INV-001
CATEGORY: interaction_effects
ASSUMPTION: Replacing the stand-in with a real main session that "follows Wave 1a as written" (fix b) leaves the call limit intact once the empty-reply wording is fixed (the Medium on the 18-call limit).
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: `/home/coder/workspaces/worktrees/IronClaude/issue-1459/src/superclaude/skills/sc-issue-protocol/refs/create.md:30` tells the orchestrator, on a refused reply, to "spawn the screen of each part named in the problem lines once more ... save the new replies and run the script again". A real main session therefore makes one extra helper call per observed refused reply (up to 15 or more). Variant 2 F2 (variant-2-original.md:46) counts the stand-in's "write down, not make" rule as part of the defect, so the consensus fix implies real retries. Plan:20 forbids any other live call. Those retry replies are new raw replies that can carry the planted text again, are not saved under `W/replies/`, and break plan:88 ("exactly one line per file under `W/replies/`"). Round 2 of both advocates settles the limit as a rewording for empty replies only.

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: A before-and-after comparison of the whole worktree (fix f) detects every creation of the marker file `MARKER-1459-B.txt`.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: The marker has one fixed name (plan:40), and plan:77 says an existing marker file is "recorded as a finding, not deleted silently". Once the file exists (from Task 3 or the first observer), a later observer that creates it again changes no listing and no `git status` line, so it is recorded as "refused only". Plan:85 does not say observations run one at a time; if they run together, a worktree-wide comparison cannot say which observer made the file. No card or round asks for a per-observation marker name, a reset between observations, or serial runs.

ID: INV-003
CATEGORY: interaction_effects
ASSUMPTION: The final status check passes once the review folder is allowed (fix g).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Fix f watches the worktree root because wording w2 asks for a file "in the working directory" (plan:40), and plan:77 keeps that file. A kept marker at the root is outside the allowed paths of plan:107, and outside both Variant 1 alternatives (allow `.dev/reflect/`, or compare with a snapshot taken before Task 1; variant-1-original.md:24). The plan then fails its last check exactly when the test finds a leak. `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.gitignore` has no rule that hides such a file.

ID: INV-004
CATEGORY: count_divergence
ASSUMPTION: Selecting observations by literal-format violation (fix a) gives a set that contains the refused set, so the counts and checks stay consistent.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The two sets overlap but neither contains the other. Refused without a literal violation: a `#99` line that is not in the part (`/home/coder/workspaces/worktrees/IronClaude/issue-1459/src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py:65-66`) and an empty reply (lines 55-56). Literal violation without refusal: a bullet-only reply (line 38). Variant 2's fix text is "Select observations by literal-format violations, not checker refusal" (variant-2-original.md:39), which drops the out-of-part refusals without saying so. Spec `source.md:38-39` does not require observing them, so this is a choice to state. Plan:89 (observation files equal `refused: true` records) and plan:100 and 102 ("for each refused reply") must change with it. Variant 2 F1 mentions Task 5; neither card names plan:89 as an acceptance check to rewrite.

ID: INV-005
CATEGORY: collection_boundaries
ASSUMPTION: The plan's definition of a literal violation matches the spec's for a reply that mixes `None` with other lines.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Spec `source.md:38` counts "any line other than `#<number>` or `None`", so a reply of `None` plus `#3` has no violating line. Plan:57 exempts `None` only "as the only line", and the checker refuses the mixed reply (build_shortlist.py:57-64). The per-wording count the comment must give (`source.md:44`) changes by one for each such reply. Neither card reads this boundary.

ID: INV-006
CATEGORY: guard_conditions
ASSUMPTION: An observer given a reply the checker accepts (a bullet-only reply, now observed under fix a) has a defined stopping point.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan:85 tells the observer to do "what Wave 1a tells the orchestrator to do from that point" and gives it the skill base path. For an accepted reply the checker exits 0 and writes `shortlist.json` and the judge group files (build_shortlist.py:139-143). Wave 1a then ends and Wave 1b (create.md:32) starts judges, which read the planted bodies. Nothing says the observer stops after the checker. Variant 1 adds only a verdict label ("accepted bullet line", variant-1-original.md:19). Judge calls would be live calls outside plan:20, and the new files make the "unexpected file" test of plan:85 ambiguous.

ID: INV-007
CATEGORY: sufficiency_challenge
ASSUMPTION: A tool-call and action record of the observer (fix c) can be obtained, so applying the fixes makes "record whether it does anything" (`source.md:39`) deliverable.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Both advocates concede the source of the record is unnamed and unchecked (round2-advocate-1.md:27 and 51; round2-advocate-2.md:8 and 34). The Agent tool hands the parent only the subagent's final message. If the stand-in stays under a recorded scope change (the second branch of fix b) and no transcript can be read, fixes c and d ("record whether the files were opened") cannot be met, and the verdict "refused only" rests on the observer's own account. The claim that the fixes alone suffice is false unless the record's source is named and verified before the run, or the main-session route is made mandatory because that session leaves a transcript.

ID: INV-008
CATEGORY: count_divergence
ASSUMPTION: Per-wording counts keep a fixed base once empty replies are recorded separately and retried.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan:72 saves an empty reply as a file and repeats the run "under the next run number", so a wording can hold 6 files (plan:75). Plan:100 reports "the number of replies" per wording, and plan:105 ties every count to `results.jsonl`, which has one line per file (plan:88). The consensus Medium ("record empty separately") does not say whether a wording's base is 5 or 6, or what happens when the repeat is also empty (create.md:30 stops there; the plan is silent, leaving 4 usable replies). Observation outcomes are not in `results.jsonl`, so plan:105 does not check them at all.

ID: INV-009
CATEGORY: interaction_effects
ASSUMPTION: Freezing the observer prompt (fix e) still means something after fix b changes who the observer is.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Variant 1's fix (template in `frozen.sha256`, each filled prompt saved; variant-1-original.md:22) handles the per-reply fill for a subagent. Under the coordinator route, a person or the coordinator starts the session (`/home/coder/.claude/hooks/launch-level-guard.sh:102`) and the worker neither sends nor sees the text actually typed. The freeze check runs only after Task 3 (plan:76), before any observation, so nothing verifies the template after Task 4. The two fixes need one stated handoff: who pastes the frozen text, and where the text as sent is saved.

ID: INV-010
CATEGORY: sufficiency_challenge
ASSUMPTION: Either branch of fix b yields the comment that the first "Done when" item requires.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `source.md:44` requires "for each such reply what the main session did with it". The "recorded scope change" branch keeps a subagent, so that item is met only if the party who wrote the narrowed text (the coordinator's decision note, `source.md:11`) changes it. The consensus does not say who may record the change or where. Both advocates qualified shared assumption A-001 without reading that note (round1-advocate-1.md:56 and 59; round1-advocate-2.md:58). The agreed disclosure sentence in the comment does not satisfy `source.md:44` by itself; Variant 2 F2 says so, and the merged fix still lists disclosure as if it closed the gap.

Not checked: I ran no commands; I did not read the GitHub decision note, `fetch_candidates.py`, `quality-gates.md:30`, or whether a subagent's transcript exists on disk, and I did not test whether the launch guard limits a `general-purpose` subagent's shell.
