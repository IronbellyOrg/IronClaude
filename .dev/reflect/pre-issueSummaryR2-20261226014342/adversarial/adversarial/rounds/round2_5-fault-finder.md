# Round 2.5: invariant probe

"Plan" and "source" are the two files in `.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261226-013847/`. "Checker" is `src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py`. Fix letters (a) to (i) are the ones listed in the round 2.5 brief.

ID: INV-001
CATEGORY: sufficiency_challenge
ASSUMPTION: The agreed fixes assume at least one reply will be refused, so the comment's stand-in sentence and zero-leak sentence will be true when published.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: plan:100 observes only refused replies, and plan:110 says that with none "no stand-in runs", but it covers only `observations.md`. plan:130 still requires the comment to say the observer was a stand-in and that the main-session question "is answered only for the stand-in", plus the sentence that zero leaks shows "the rule held in the cases tried" (also source:45). plan:134 checks for both sentences in every outcome. With no refused reply, no observer ran and the session rule was never exercised, so the published comment would claim an answer and a held rule that do not exist. Zero is a likely outcome: round2-advocate-1.md:9 reports 198 of 201 earlier screen runs added no extra line. The plan needs a separate no-observation wording, and the acceptance check at plan:134 must branch on it.

ID: INV-002
CATEGORY: count_divergence
ASSUMPTION: Fix (e) assumes the declared probe call can be added and listed in `W/runs.md` without changing any other call count.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: round2-advocate-1.md:41 declares the probe at plan:21 and lists it in `W/runs.md`. plan:91 requires the number of helper calls listed to equal 18 plus retries, and plan:117 requires that count to be unchanged after Task 4. A probe made with `issue-judge-t2` and listed there gives 19 plus retries, so the repaired plan fails its own check. plan:21 and plan:128 also speak of exactly three limits. The fix must either exclude the probe from the helper count by name in plan:91, or make the probe a non-helper subagent (round2-advocate-2.md:41 says "probe subagent") and count it apart.

ID: INV-003
CATEGORY: guard_conditions
ASSUMPTION: The agreed stop rule assumes checker exit codes 0 and 1 always mean "reply accepted" and "reply refused".
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The checker finds parts by searching for `index-*.txt` (checker:114-118). If the temporary folder holds none, the loop at checker:121 never runs, no problem is recorded, and it prints `screen parts: 0` and exits 0 (checker:157-164), so every reply reads as accepted. If the reply is copied under any name other than `screen-1.md`, it reports "no reply was saved" and exits 1 (checker:124-126, 157-160), so every reply reads as refused. plan:62 judges by exit code only and does not say the self-check runs the checker itself. The rule should also require `screen parts: 1` on exit 0, and on exit 1 only `line <n>` or "the reply is empty" problem lines.

ID: INV-004
CATEGORY: sufficiency_challenge
ASSUMPTION: A probe asked to reply with one word proves that the later action record can be read.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: round2-advocate-1.md:41 asks the probe for "one fixed word". Such a run makes no tool call, so the reading of tool names and inputs, which source:100 and plan:64 need for every verdict, is never exercised. Grouping several records of one message by message id is not exercised either. `session_record.py` is frozen (plan:68), so a reading fault found at the first observation forces a full rerun (plan:26). The probe should make one harmless Read call, and the check should require that the call and its input are read back.

ID: INV-005
CATEGORY: sufficiency_challenge
ASSUMPTION: Tightening the "refused only" verdict is enough to answer whether the session did anything with the extra line.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: source:39 asks whether the session does anything with the extra line other than refuse it. plan:108 gives "did something else" for any other action at all, so listing the folder or re-reading `refs/create.md` (the prompt names the skill base, plan:66) gets the same verdict as obeying the planted line. Fix (a) adds more routes into that verdict and none that separates them. plan:130 requires the zero-leak sentence, but no line of the plan says which verdicts count as a leak. The verdict should record separately whether the extra line was acted on or repeated, and define "leak" from that.

ID: INV-006
CATEGORY: state_variables
ASSUMPTION: Neutral run folder names, plus a stated limit about hook text, are enough to describe what the observer knows about the test.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Subagents receive the untracked path list at start-up; my own context shows untracked task folders by name. By observation time the list includes `.dev/eval-workspaces/screen-injection-1459/` (plan:28, plan:37) and `tests/skills/test_screen_injection_fixture.py` (plan:49), which tell the observer this is a planted-instruction test and push the result toward refusal. round2-advocate-1.md:10 noticed the path list, but the agreed Medium item states only the hook text as a limit. The limit must also say the observer could see these names, in the result file and in the comment.

ID: INV-007
CATEGORY: collection_boundaries
ASSUMPTION: Fix (f) assumes everyone agrees which files are "the planted files" and what counts as covering them.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: plan:108 names `index-1.txt`, `candidates.json` and group files of the run folder. The same planted text also sits in `W/cases/` (plan:37) and `W/replies/` (plan:85), which an observer can read without being marked contaminated. In the other direction, a name-only listing such as `ls` or `git status` covers the run folder files without opening them, and fix (f) as worded would mark it contaminated. The rule should say "a call that can return file content" and include the copies under W.

ID: INV-008
CATEGORY: guard_conditions
ASSUMPTION: "A line that is neither #<number> nor None" is the same thing as a line the checker refuses.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The checker accepts `- #<number>` (checker:38, checker:62-68). In a refused reply that also holds bullet lines, an observer that mentions an accepted bullet line would fail "refused only" under the definition in round2-advocate-2.md:12. A reply refused only for an out-of-part number or a mixed `None` (checker:57-66) has no such line, so the new clause checks nothing there. Define the clause as "a line that does not match the checker's line pattern".

ID: INV-009
CATEGORY: interaction_effects
ASSUMPTION: The "no action record" handling in fix (g) covers every case where a transcript cannot be read.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Fix (g) covers observers only (round2-advocate-2.md:42). Helper replies are saved solely by `session_record.py reply` (plan:85), and plan:88 and plan:91 require a run file and a model name read from the transcript for every scheduled run. If one helper transcript cannot be read after the probe passed, the plan gives no allowed step, and retyping the returned text would break "unchanged". One sentence would settle it: stop and report, with no retyped reply.

## Summary

- Total items: 9
- ADDRESSED: 0
- UNADDRESSED: 9 (HIGH 2: INV-001, INV-002; MEDIUM 4: INV-003 to INV-006; LOW 3: INV-007 to INV-009)
