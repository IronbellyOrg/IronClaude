# Task 4: one row per sentence of entries P-73 to P-131 (and the three sentences added to entry P-62)

Kinds: a = the question or options, quoted or closely worded from the cited line; b = the trigger of the question, in the source's terms; c = a pointer to source lines; d = this list's own judgement (no new fact about the source unless a line is cited).

| Entry | Field | Sentence | Kind | Source |
|---|---|---|---|---|
| P-73 | Command | `/sc:iteration-clickup` (see entry P-12). | c | the file named under File and step |
| P-73 | File and step | `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md`, "Rules", line 32. | c | the lines it names |
| P-73 | What is asked | the tool permission of the skill "does not pre-approve `apply`, so the tool asks the person before it runs" (line 32). | a | SKILL.md:32 |
| P-73 | What is asked | This is the permission question of the program that runs the session, and it comes after the approver's line of entry P-12. | c | SKILL.md:32 |
| P-73 | Kind of answer | something only the owner may settle. | d |  |
| P-73 | Gain | none. | d |  |
| P-73 | Gain | The same line calls that prompt "the check no title can skip". | d |  |
| P-73 | Cost | a Decide answer cannot stand in for a permission prompt. | d |  |
| P-73 | Decide setting | none is suitable. | d |  |
| P-74 | Command | `/sc:iteration-clickup`. | c | the file named under File and step |
| P-74 | File and step | `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md`, "Steps", line 39. The printed message is in `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py`, lines 51 and 52. | c | the lines it names |
| P-74 | What is asked | "Without `--previous` the previous iteration is the newest earlier run whose apply ended; with none, the run stops and says to pass `--previous <dir>` or `--previous none`." (line 39). | a | SKILL.md:39 |
| P-74 | What is asked | The script's message says the second form is "to skip the review of the previous iteration" (`scripts/iterclick.py`, line 52). | a | iterclick.py:52 |
| P-74 | Kind of answer | a choice between stated options. | d |  |
| P-74 | Gain | Decide could look for the hand-over folder of the earlier iteration. | d |  |
| P-74 | Cost | one model run for a choice between two stated forms. | d |  |
| P-74 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-75 | Command | `/sc:pm`, the project manager command. | c | the file named under File and step |
| P-75 | File and step | `src/superclaude/skills/sc-pm-protocol/SKILL.md`, "Vague Feature Request Pattern", line 60. | c | the lines it names |
| P-75 | What is asked | step 1 of the pattern reads "Activate Brainstorming Mode → Socratic questioning" (line 60). | a | SKILL.md:60 |
| P-75 | Kind of answer | a matter of fact that only the person knows (what they want built). | d |  |
| P-75 | Gain | none. | d |  |
| P-75 | Gain | The questions collect the person's own wishes. | d |  |
| P-75 | Cost | a guess would send the later steps of the pattern after the wrong feature. | d |  |
| P-75 | Decide setting | none is suitable; | d |  |
| P-75 | Decide setting | the quick mode of issue 1140 at most. | d |  |
| P-76 | Command | `/sc:post-release`, the follow-through after a release. | c | the file named under File and step |
| P-76 | File and step | `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, "Outputs", line 310 (also lines 117 and 410). | c | the lines it names |
| P-76 | What is asked | "Confirm the exact output directory with the user if the repo's convention is ambiguous; otherwise use the default and state where things went." (line 310). | a | SKILL.md:310 |
| P-76 | What is asked | The form of a message that waits for the person is in line 461. | c | SKILL.md:461 |
| P-76 | Kind of answer | a choice between stated options. | d |  |
| P-76 | Gain | Decide could read the repository for its convention. | d |  |
| P-76 | Cost | one model run for a question with a stated default. | d |  |
| P-76 | Decide setting | the basic setting. | d |  |
| P-77 | Command | `/sc:post-release`. | c | the file named under File and step |
| P-77 | File and step | `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, "Guardrails", line 461 (also lines 23, 428 and 444). | c | the lines it names |
| P-77 | What is asked | "provisioning a VM, running install scripts against a real target, committing, and opening a PR all get confirmed first unless the user pre-authorized them this session" (line 461). | a | SKILL.md:461 |
| P-77 | What is asked | Line 428 says when the commit or pull request is offered as a next step and when it is not; those conditions are not repeated here. | c | SKILL.md:428 |
| P-77 | Kind of answer | something only the owner may settle. | d |  |
| P-77 | Gain | small. | d |  |
| P-77 | Gain | A check of what would be committed could be shown with the question. | d |  |
| P-77 | Cost | these are outward actions, so a recommendation must not count as the confirmation. | d |  |
| P-77 | Decide setting | the basic setting, as advice only. | d |  |
| P-78 | Command | `/sc:post-release`. | c | the file named under File and step |
| P-78 | File and step | `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, "Wave 0: Prerequisites & Inputs", line 100 (also line 405). | c | the lines it names |
| P-78 | What is asked | on `TAG_DIFFERS` the run is to "STOP before any scan or write" with a finding "that gives both commits", and "which commit is right is the owner's decision" (line 100). | a | SKILL.md:100 |
| P-78 | Kind of answer | something only the owner may settle. | d |  |
| P-78 | Gain | Decide could compare the two commits and say what differs. | d |  |
| P-78 | Cost | the answer stays the owner's, and it concerns a published tag. | d |  |
| P-78 | Decide setting | the basic setting, as advice only. | d |  |
| P-79 | Command | `/sc:post-release`. | c | the file named under File and step |
| P-79 | File and step | `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, "Guardrails", line 456. | c | the lines it names |
| P-79 | What is asked | for the base branch of a pull request, "a value that came from the offline fallback is never used as a PR base: ask the user" (line 456). | a | SKILL.md:456 |
| P-79 | Kind of answer | a matter of fact. | d |  |
| P-79 | Gain | none. | d |  |
| P-79 | Gain | The file says to ask the person. | d |  |
| P-79 | Cost | a guessed base branch sends a pull request to the wrong place. | d |  |
| P-79 | Decide setting | none is suitable; | d |  |
| P-79 | Decide setting | the quick mode of issue 1140 at most. | d |  |
| P-80 | Command | `/sc:pr-submit` (see entry P-33). | c | the file named under File and step |
| P-80 | File and step | `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`, "3. The plan report (FR-4, R-51)", line 45. | c | the lines it names |
| P-80 | What is asked | the plan report holds, "at L1 Wave 8a", a prompt worded "resolve these conflicts? y/n" (line 45). | a | conflict-mechanical.md:45 |
| P-80 | What is asked | The conditions are in line 45 and are not repeated here. | c | conflict-mechanical.md:45 |
| P-80 | Kind of answer | a choice between stated options (yes or no). | d |  |
| P-80 | Gain | the same report lists each conflicted path with its class and reason (line 43), so a recommendation would have evidence. | d | cites line 43 |
| P-80 | Cost | one model run per such stop. | d |  |
| P-80 | Decide setting | the basic setting. | d |  |
| P-81 | Command | `/sc:recommend` (see entry P-15). | c | the file named under File and step |
| P-81 | File and step | `src/superclaude/skills/sc-recommend/SKILL.md`, the section on checking each candidate (its heading starts "Step C", line 142), line 148. The same rule is in `src/superclaude/skills/sc-recommend/refs/surface-enumeration.md`, lines 53 and 64. | c | the lines it names |
| P-81 | What is asked | "Uncertain ownership of a same-named custom override needs clarification, never automatic deletion or rejection." (line 148). | a | SKILL.md:148 |
| P-81 | What is asked | The outcomes table of the reference file says: "Ask one targeted clarification; do not delete, reinstall or silently substitute" (`refs/surface-enumeration.md`, line 64). | a | surface-enumeration.md:64 |
| P-81 | Kind of answer | a matter of fact that only the person knows. | d |  |
| P-81 | Gain | none. | d |  |
| P-81 | Gain | The file asks because the owner cannot be read from the files. | d |  |
| P-81 | Cost | a guess could recommend against the person's own command. | d |  |
| P-81 | Decide setting | none is suitable; | d |  |
| P-81 | Decide setting | the quick mode of issue 1140 at most. | d |  |
| P-82 | Command | `/sc:recommend`. | c | the file named under File and step |
| P-82 | File and step | `src/superclaude/skills/sc-recommend/SKILL.md`, "Ordered-workflow template (Step 0 matched a routing row)", line 255 (also line 91). | c | the lines it names |
| P-82 | What is asked | "a missing required input needs clarification or an explicit not-ready limitation, not an unqualified runnable promise" (line 255). | a | SKILL.md:255 |
| P-82 | What is asked | For a cached answer line 91 says: "A genuinely missing required input needs clarification, not a guessed replacement." | a | SKILL.md:91 |
| P-82 | Kind of answer | a matter of fact. | d |  |
| P-82 | Gain | small. | d |  |
| P-82 | Gain | Decide could look for the missing input in the repository. | d |  |
| P-82 | Cost | the file forbids a guessed replacement. | d |  |
| P-82 | Decide setting | the basic setting. | d |  |
| P-83 | Command | `/sc:recommend`. | c | the file named under File and step |
| P-83 | File and step | `src/superclaude/skills/sc-recommend/SKILL.md`, "Ordered-workflow template (Step 0 matched a routing row)", line 256. | c | the lines it names |
| P-83 | What is asked | "If a stronger project rule conflicts with the requested authority ceiling, disclose the conflict and stop for clarification; never silently increase authority." (line 256). | a | SKILL.md:256 |
| P-83 | Kind of answer | something only the owner may settle. | d |  |
| P-83 | Gain | Decide could set out the two rules side by side. | d |  |
| P-83 | Cost | a Decide answer must never raise the authority of a run. | d |  |
| P-83 | Decide setting | the basic setting, as advice only. | d |  |
| P-84 | Command | `/sc:recommend`. | c | the file named under File and step |
| P-84 | File and step | `src/superclaude/skills/sc-recommend/SKILL.md`, "Output", line 35 (also `src/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md`, line 98, and `src/superclaude/skills/sc-recommend/refs/surface-enumeration.md`, line 97). | c | the lines it names |
| P-84 | What is asked | "Multiple prompt blocks are only for genuinely different requested outcomes or justified machinery needs, each with a one-line disambiguator." (line 35). | a | SKILL.md:35 |
| P-84 | What is asked | The reference file sets the number: "Carry at most three candidates into output construction: one primary, at most two genuinely distinct net-value alternatives." (`refs/surface-enumeration.md`, line 97). | a | surface-enumeration.md:97 |
| P-84 | Kind of answer | a choice between stated options. | d |  |
| P-84 | Gain | small. | d |  |
| P-84 | Gain | The output already names one primary candidate. | d |  |
| P-84 | Cost | a second recommendation on top of a recommendation. | d |  |
| P-84 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-85 | Command | `/sc:recommend` (its `--plugin` mode). | c | the file named under File and step |
| P-85 | File and step | `src/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md`, "Result format (per candidate)", line 62. | c | the lines it names |
| P-85 | What is asked | when the search returns "multiple credible candidates", the run is to "list the top 3", each with a line worded "pick this if..." (line 62). | a | plugin-ecosystem-sources.md:62 |
| P-85 | Kind of answer | a choice between stated options. | d |  |
| P-85 | Gain | Decide could weigh the listed candidates against the person's stated need. | d |  |
| P-85 | Cost | one model run on results that come from the web. | d |  |
| P-85 | Decide setting | the basic setting. | d |  |
| P-86 | Command | `/sc:recommend` (its `--plugin --eval` mode). | c | the file named under File and step |
| P-86 | File and step | `src/superclaude/skills/sc-recommend/SKILL.md`, "`--plugin --eval` adoption lifecycle (4 phases)", line 307. | c | the lines it names |
| P-86 | What is asked | install steps that need a sign-in, keys or environment variables "are EMITTED for the user to run", and "the user confirms readiness before the with-resource runs" (line 307). | a | SKILL.md:307 |
| P-86 | Kind of answer | a matter of fact that only the person knows (whether they finished the setup). | d |  |
| P-86 | Gain | none. | d |  |
| P-86 | Cost | a wrong yes starts test runs against a resource that is not there. | d |  |
| P-86 | Decide setting | none is suitable. | d |  |
| P-87 | Command | `/sc:reflect` (see entry P-16). | c | the file named under File and step |
| P-87 | File and step | `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, "10.3 Drift", line 1092 (also line 1178). The same sentence is in `src/superclaude/skills/sc-reflect-protocol/refs/deviation-taxonomy.md`, line 70; `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md` states the same choice in other words in lines 69 and 177 and heads the list of items with it in line 131. | c | the lines it names |
| P-87 | What is asked | "Surface in report with `Authorize-or-revert decision required`. If `--remediate`, offer Tier 3 task to either (a) backfill spec to authorize, or (b) revert the drift." (line 1092). | a | SKILL.md:1092 |
| P-87 | What is asked | The table of the reference file says: "User picks per item: (a) backfill spec to authorize, or (b) revert the drift" (`refs/remediation-handoff.md`, line 177). | a | remediation-handoff.md:177 |
| P-87 | What is asked | Line 131 of that file heads the items with "Drift items (authorize-or-revert per item):". | a | remediation-handoff.md:131 |
| P-87 | What is asked | Line 1178 of `SKILL.md` names a third way for a finding of missed reuse that maps to drift: "authorize-or-revert OR consolidate". | a | SKILL.md:1178 |
| P-87 | Kind of answer | a choice between stated options. | d |  |
| P-87 | Gain | Decide could weigh each item against the specification. | d |  |
| P-87 | Cost | one model run per report; | d |  |
| P-87 | Cost | the pick is made per item. | d |  |
| P-87 | Decide setting | the deeper runs of issue 1720. | d |  |
| P-88 | Command | `/sc:reflect`. | c | the file named under File and step |
| P-88 | File and step | `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md`, "In plain words", line 49. The findings without enough evidence are in `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, lines 1155 to 1159. | c | the lines it names |
| P-88 | What is asked | the report's plain section has a line that is to hold "one line per decision the report leaves to a person, saying what each answer would do" (line 49). | a | report-template.md:49 |
| P-88 | What is asked | When the file of findings without enough evidence is not empty, "`needs_human_decision: true` is emitted to the return contract" (`SKILL.md`, line 1158). | b | SKILL.md:1158 |
| P-88 | What is asked | Lines 1001 and 1002 of `SKILL.md` say that the repair chain of `/sc:troubleshoot` and the end-of-task step of `/sc:task` bring it to the user; lines 1005 to 1007 name the flag as well and are not repeated here. | c | SKILL.md:1001-1002 |
| P-88 | Kind of answer | a choice between stated options. | d |  |
| P-88 | Gain | this is a set of open decisions with a stated effect per answer, a form Decide can read. | d |  |
| P-88 | Cost | one model run per report. | d |  |
| P-88 | Decide setting | the basic setting. | d |  |
| P-89 | Command | `/sc:reflect`. | c | the file named under File and step |
| P-89 | File and step | `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, "14. Error Handling Matrix", line 1486. | c | the lines it names |
| P-89 | What is asked | for "`--depth deep` on under-specified input (≤10 words spec/diff)" the table says: "STOP at Wave 0; ask user to add detail" (line 1486). | a | SKILL.md:1486 |
| P-89 | Kind of answer | a matter of fact that only the person knows. | d |  |
| P-89 | Gain | as for P-28. | d |  |
| P-89 | Cost | as for P-28. | d |  |
| P-89 | Decide setting | none is suitable; | d |  |
| P-89 | Decide setting | the quick mode of issue 1140 at most. | d |  |
| P-90 | Command | `/sc:reflect`. The chain is the one that entry P-16 offers. | c | the file named under File and step |
| P-90 | File and step | `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md`, the section on the plan's own review (its heading starts "Phase B", line 77), line 85. | c | the lines it names |
| P-90 | What is asked | on findings or a blocker the run is to "surface them and ask" the question "refactor the plan before running, or proceed as-is? [refactor / proceed]" (line 85). | a | remediation-handoff.md:85 |
| P-90 | What is asked | What a blocker adds is in the same line, and the form for a run with nobody present is in line 86; they are not repeated here. | c | remediation-handoff.md:85-86 |
| P-90 | Kind of answer | a choice between stated options. | d |  |
| P-90 | Gain | as for P-39. | d |  |
| P-90 | Cost | as for P-39. | d |  |
| P-90 | Decide setting | the basic setting. | d |  |
| P-91 | Command | `/sc:reflect`. | c | the file named under File and step |
| P-91 | File and step | `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md`, the section on the check after the repair (its heading starts "Phase D", line 105), line 109. | c | the lines it names |
| P-91 | What is asked | "Issues → surface them; do not auto-fix. The user decides whether to revert, patch, or accept." (line 109). | a | remediation-handoff.md:109 |
| P-91 | What is asked | Line 107 says when this check runs. | c | remediation-handoff.md:107 |
| P-91 | Kind of answer | a choice between stated options. | d |  |
| P-91 | Gain | as for P-41. | d |  |
| P-91 | Cost | as for P-41. | d |  |
| P-91 | Decide setting | the basic setting. | d |  |
| P-92 | Command | `/sc:release-split` (see entry P-17). | c | the file named under File and step |
| P-92 | File and step | `src/superclaude/skills/sc-release-split-protocol/SKILL.md`, "3. Required Input", line 88. | c | the lines it names |
| P-92 | What is asked | one of the warning conditions is "File appears to be a tasklist rather than a spec", with the instruction "confirm with user" (line 88). | a | SKILL.md:88 |
| P-92 | What is asked | The form for a run with nobody present is in line 89. | c | SKILL.md:89 |
| P-92 | Kind of answer | a matter of fact. | d |  |
| P-92 | Gain | Decide could read the file and say which of the two it is. | d |  |
| P-92 | Cost | one model run before the work starts. | d |  |
| P-92 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-93 | Command | `/sc:release-split`. | c | the file named under File and step |
| P-93 | File and step | `src/superclaude/skills/sc-release-split-protocol/SKILL.md`, "Part 1: Discovery & Proposal", line 177. | c | the lines it names |
| P-93 | What is asked | for the option `--r1-scope` the step says: "If `custom`, prompt user for Release 1 scope guidance." (line 177). | a | SKILL.md:177 |
| P-93 | Kind of answer | a matter of fact that only the person knows. | d |  |
| P-93 | Gain | none. | d |  |
| P-93 | Gain | The person chose `custom` to give the scope themselves. | d |  |
| P-93 | Cost | a guess would replace the person's own scope. | d |  |
| P-93 | Decide setting | none is suitable. | d |  |
| P-94 | Command | `/sc:release-split`. | c | the file named under File and step |
| P-94 | File and step | `src/superclaude/skills/sc-release-split-protocol/SKILL.md`, "Part 2: Adversarial Variant Generation & Validation", line 228. The same rule is in `src/superclaude/skills/sc-release-split-protocol/refs/adversarial-integration.md`, line 117. | c | the lines it names |
| P-94 | What is asked | "if `--interactive`, prompt user to confirm or abort" (line 228). | a | SKILL.md:228 |
| P-94 | What is asked | The score range that leads to this prompt, and what happens without `--interactive`, are in the same line and are not repeated here. | c | SKILL.md:228 |
| P-94 | Kind of answer | a choice between stated options (confirm or abort). | d |  |
| P-94 | Gain | Decide could read the points the variants disagree on. | d |  |
| P-94 | Cost | a low score is the reason for the stop, so a single-model answer adds little certainty. | d |  |
| P-94 | Decide setting | the deeper runs of issue 1720. | d |  |
| P-95 | Command | `/sc:release-split`. | c | the file named under File and step |
| P-95 | File and step | `src/superclaude/skills/sc-release-split-protocol/SKILL.md`, "Part 4: Deep Fidelity Verification", line 374 (also line 439). | c | the lines it names |
| P-95 | What is asked | "If NOT VERIFIED and `--interactive`: prompt user with remediation options before concluding." (line 374). | a | SKILL.md:374 |
| P-95 | Kind of answer | a choice between stated options. | d |  |
| P-95 | Gain | Decide could rank the options against the failed checks. | d |  |
| P-95 | Cost | one model run at the end of a long run. | d |  |
| P-95 | Decide setting | the basic setting. | d |  |
| P-96 | Command | `/sc:release-testing` (see entry P-18). | c | the file named under File and step |
| P-96 | File and step | `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Waves", line 89. | c | the lines it names |
| P-96 | What is asked | the run is to "show the missing rows and stop for the owner with a last line `DECISION NEEDED:`", and the question is: "post the missing evidence, waive the non-safety rows one by one, or drop the candidate" (line 89). | a | SKILL.md:89 |
| P-96 | What is asked | The conditions are in line 89 and are not repeated here; line 95 says how the question changes for a parent filed with `--fast`. Line 89 also holds the question of the stop after the second failed fix round, which is entry P-18. | c | SKILL.md:89 |
| P-96 | Kind of answer | something only the owner may settle. | d |  |
| P-96 | Gain | Decide could say which missing rows matter most. | d |  |
| P-96 | Cost | a waiver needs the owner's own words (see entry P-18). | d |  |
| P-96 | Decide setting | the basic setting, as advice only. | d |  |
| P-97 | Command | `/sc:release-testing`. | c | the file named under File and step |
| P-97 | File and step | `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Reactions to a script line", line 101. The error table of the same file points to this reaction in line 134. | c | the lines it names |
| P-97 | What is asked | on `candidate_open P=<P> X=<X>` the session is to "tell the owner that parent `<P>` holds `<X>`: to resume it, run this command again with `--commit <X>`, or drop it" (line 101). | a | SKILL.md:101 |
| P-97 | Kind of answer | a choice between stated options. | d |  |
| P-97 | Gain | small. | d |  |
| P-97 | Gain | Decide could say how far the open candidate got. | d |  |
| P-97 | Cost | dropping a candidate is the owner's call. | d |  |
| P-97 | Decide setting | the basic setting, as advice only. | d |  |
| P-98 | Command | `/sc:release-testing`. | c | the file named under File and step |
| P-98 | File and step | `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Error handling", line 138. The script's message is in `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, line 491. | c | the lines it names |
| P-98 | What is asked | for one case of `REFUSE mode_conflict` the table says: "the owner drops the candidate (`refs/promote.md`) or detaches the stray sub-issue" (line 138). | a | SKILL.md:138 |
| P-98 | What is asked | For the other case it says: "the owner runs again with the matching option or with none" (line 138). When each case holds is in line 138 and is not repeated here. | c | SKILL.md:138 |
| P-98 | Kind of answer | something only the owner may settle. | d |  |
| P-98 | Gain | none worth a call. | d |  |
| P-98 | Gain | The ways on are stated. | d |  |
| P-98 | Cost | a Decide answer cannot drop a candidate. | d |  |
| P-98 | Decide setting | none is suitable. | d |  |
| P-99 | Command | `/sc:release-testing`. | c | the file named under File and step |
| P-99 | File and step | `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Error handling", line 149. | c | the lines it names |
| P-99 | What is asked | for `REFUSE not_on_development` the table says: "Ask the owner for a commit the development branch holds" (line 149). | a | SKILL.md:149 |
| P-99 | Kind of answer | a matter of fact. | d |  |
| P-99 | Gain | Decide could look up a commit on the development branch. | d |  |
| P-99 | Cost | which commit to test is the owner's choice. | d |  |
| P-99 | Decide setting | the basic setting, as advice only. | d |  |
| P-100 | Command | `/sc:release-testing` (its promotion step). | c | the file named under File and step |
| P-100 | File and step | `src/superclaude/skills/sc-release-testing-protocol/refs/promote.md`, "Reactions of `run` and `merge`", line 28 (also line 62). The script's messages are in `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh`, lines 470 and 472. The error table of `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` says the same in line 157. | c | the lines it names |
| P-100 | What is asked | for `REFUSE tree_differs` the table says: "Do not release; the owner decides" (line 28). | a | promote.md:28 |
| P-100 | What is asked | Line 62 adds: "the way out is a revert pull request into staging, which a person decides". | a | promote.md:62 |
| P-100 | Kind of answer | something only the owner may settle. | d |  |
| P-100 | Gain | Decide could set out what differs between the two commits. | d |  |
| P-100 | Cost | the stop guards a release, so the answer must stay a person's. | d |  |
| P-100 | Decide setting | the deeper runs of issue 1720, as advice only. | d |  |
| P-101 | Command | `/sc:spec-panel-stoprule` (see entry P-22). | c | the file named under File and step |
| P-101 | File and step | `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, "Unattended mode (worker run)", line 78. | c | the lines it names |
| P-101 | What is asked | for review 1, 2 or 3 the line `blocked_question` holds "the question whether to start review N+1 as a new Task" (line 78). | a | SKILL.md:78 |
| P-101 | What is asked | What else that line names is in line 78 and is not repeated here. | c | SKILL.md:78 |
| P-101 | Kind of answer | a choice between stated options (start the next review or not). | d |  |
| P-101 | Gain | small. | d |  |
| P-101 | Gain | It is a go or no go on one more review. | d |  |
| P-101 | Cost | line 78 says "The line never carries finding text", so Decide would have to read the report itself. | d | cites line 78 says "The line never carries finding text", so Decide would have to read the report itself. |
| P-101 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-102 | Command | `/sc:swarm-wizard` (see entry P-24). | c | the file named under File and step |
| P-102 | File and step | `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, the section on the interview (its heading starts "Wave 1", line 79), line 84 (also line 88). The questions are in `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md`, lines 33 to 58. | c | the lines it names |
| P-102 | What is asked | the step says: "Conduct a short Socratic interview using `AskUserQuestion`" (line 84). | a | SKILL.md:84 |
| P-102 | What is asked | Besides the goal and the target of entry P-24, the question bank holds a third question, "Real models, or a safe practice run first?" (`refs/interview.md`, line 33), and three more in lines 43 to 58. | a | interview.md:33 |
| P-102 | What is asked | When each of them is asked is stated in those lines and in lines 4 and 5 of that file, and is not repeated here. | c | interview.md:4-5 |
| P-102 | Kind of answer | a choice between stated options. | d |  |
| P-102 | Gain | small. | d |  |
| P-102 | Gain | The skill file lists these settings as optional, with "sensible defaults" (`SKILL.md`, line 52). | d | cites line 52 |
| P-102 | Cost | one model run per question in a short interview. | d |  |
| P-102 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-103 | Command | `/sc:swarm-wizard`. | c | the file named under File and step |
| P-103 | File and step | `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md`, "Goal → settings mapping (the translation table)", line 77 (also lines 4 and 23, and `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, line 52). | c | the lines it names |
| P-103 | What is asked | "After mapping, restate the plan in one plain sentence and confirm before building" (line 77); the example on line 78 ends "Sound right?". | a | interview.md:77-78 |
| P-103 | What is asked | A goal typed in free words gets its own short confirmation (line 23: "skip the menu and confirm"). | a | interview.md:23 |
| P-103 | Kind of answer | a choice between stated options (yes, or a correction). | d |  |
| P-103 | Gain | small. | d |  |
| P-103 | Gain | The plan is restated from the person's own answers. | d |  |
| P-103 | Cost | one model run before a free practice run. | d |  |
| P-103 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-104 | Command | `/sc:swarm-wizard`. | c | the file named under File and step |
| P-104 | File and step | `src/superclaude/skills/sc-swarm-wizard-protocol/templates/summary.md`, lines 21 and 22. The step is `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, the section on the summary (its heading starts "Wave 5", line 155), line 164; `src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md`, line 91, states the same offer in other words. | c | the lines it names |
| P-104 | What is asked | the summary ends: "Want me to run that next step, or try the review again with different settings (more reviewers, a different focus, or real models)?" (`templates/summary.md`, lines 21 and 22). | a | summary.md:21-22 |
| P-104 | Kind of answer | a choice between stated options. | d |  |
| P-104 | Gain | Decide could say whether the findings justify the next command. | d |  |
| P-104 | Cost | the summary already names one recommended next step (lines 18 and 19). | d | cites lines 18 and 19 |
| P-104 | Decide setting | the basic setting. | d |  |
| P-105 | Command | `/sc:swarm-wizard`. | c | the file named under File and step |
| P-105 | File and step | `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, "Error Handling", line 194. | c | the lines it names |
| P-105 | What is asked | for "Mutually-exclusive flags requested" the table says: "Pick the one that matches the user's intent and confirm." (line 194). | a | SKILL.md:194 |
| P-105 | Kind of answer | a choice between stated options. | d |  |
| P-105 | Gain | none. | d |  |
| P-105 | Gain | The wizard has already picked and only asks for a yes. | d |  |
| P-105 | Cost | one model run for a yes or no. | d |  |
| P-105 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-106 | Command | `/sc:swarm-wizard`. | c | the file named under File and step |
| P-106 | File and step | `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, "Error Handling", line 196. `src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md`, line 104, offers the resume as well. | c | the lines it names |
| P-106 | What is asked | for a real run that ends `partial` or `failed` the table says: "Offer a `--resume` (skips succeeded workers) or a retry." (line 196). | a | SKILL.md:196 |
| P-106 | What is asked | The reference file says: "offer `--resume` to retry only the failed ones" (`refs/run-monitor-summarize.md`, line 104). | a | run-monitor-summarize.md:104 |
| P-106 | Kind of answer | a choice between stated options. | d |  |
| P-106 | Gain | Decide could read why the reviewers failed and say which of the two fits. | d |  |
| P-106 | Cost | a real run spends model calls, so the go stays a person's (see entry P-26). | d |  |
| P-106 | Decide setting | the basic setting. | d |  |
| P-107 | Command | `/sc:task` (see entry P-27). | c | the file named under File and step |
| P-107 | File and step | `src/superclaude/skills/sc-task-protocol/SKILL.md`, "TFEP Execution Flow", lines 235 and 236 (also line 161). | c | the lines it names |
| P-107 | What is asked | "If `test_is_wrong == true`: Present to user for review. Do NOT auto-fix tests." (line 235). | a | SKILL.md:235 |
| P-107 | What is asked | The next branch (line 236) is also to "present to user for spec/stakeholder review. Do NOT auto-insert a code remediation." | a | SKILL.md:236 |
| P-107 | What is asked | The form for a run with nobody present is in line 243. | c | SKILL.md:243 |
| P-107 | Kind of answer | something only the owner may settle. | d |  |
| P-107 | Gain | Decide could check the diagnosis against the test and the specification. | d |  |
| P-107 | Cost | the file forbids fixing the test without the person, so the answer can only be advice. | d |  |
| P-107 | Decide setting | the basic setting, as advice only. | d |  |
| P-108 | Command | `/sc:troubleshoot`. The chain is the one that entry P-29 offers. | c | the file named under File and step |
| P-108 | File and step | `src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md`, the section on the plan's own review (its heading starts "Phase B", line 105), line 111 (also line 159). The skill file names the step at `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, line 593. | c | the lines it names |
| P-108 | What is asked | on findings the run is to ask "refactor the plan before running, or proceed as-is? [refactor / proceed]" (line 111). | a | remediation-handoff.md:111 |
| P-108 | What is asked | For a blocker the failure table says: "offer to re-build with the blocker addressed" (line 159). | a | remediation-handoff.md:159 |
| P-108 | Kind of answer | a choice between stated options. | d |  |
| P-108 | Gain | as for P-39. | d |  |
| P-108 | Cost | as for P-39. | d |  |
| P-108 | Decide setting | the basic setting. | d |  |
| P-109 | Command | `/sc:troubleshoot`. | c | the file named under File and step |
| P-109 | File and step | `src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md`, the section on the check after the repair (its heading starts "Phase D", line 132), line 142. | c | the lines it names |
| P-109 | What is asked | "Issues → surface them; do not auto-fix. The user decides whether to revert, patch, or accept." (line 142). | a | remediation-handoff.md:142 |
| P-109 | Kind of answer | a choice between stated options. | d |  |
| P-109 | Gain | as for P-41. | d |  |
| P-109 | Cost | as for P-41. | d |  |
| P-109 | Decide setting | the basic setting. | d |  |
| P-110 | Command | `/sc:troubleshoot`. | c | the file named under File and step |
| P-110 | File and step | `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md`, "Template", lines 174 and 175 (also lines 119 and 219). The error table of `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md` holds another advice line in line 664. | c | the lines it names |
| P-110 | What is asked | one advice line reads: "Apply the fix manually, or re-run with `/sc:troubleshoot --fix <args>` to generate a plan." (line 174). | a | report-template.md:174 |
| P-110 | What is asked | Which advice line a report prints is set in lines 172 to 178 and is not repeated here; line 177 is the offer of entry P-29. | c | report-template.md:172-178 |
| P-110 | What is asked | The error table of the skill file has: "recommend rerun with `--depth deep` or different focus" (`SKILL.md`, line 664). | a | SKILL.md:664 |
| P-110 | What is asked | When the cap of three rounds is reached, the report adds a paragraph that says to "escalate to structural change (a different repro harness, a different test scope, or a redesign of the failing component's observability)" (`refs/report-template.md`, line 219). | a | report-template.md:219 |
| P-110 | Kind of answer | a choice between stated options. | d |  |
| P-110 | Gain | small. | d |  |
| P-110 | Gain | The report states its own confidence, and the advice line follows from it. | d |  |
| P-110 | Cost | one model run after each report. | d |  |
| P-110 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-111 | Command | `/sc:workflow`, which writes an implementation plan and has it reviewed. | c | the file named under File and step |
| P-111 | File and step | `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, "6. Cap, verdict and `mark`", line 122 (also lines 115 and 124). | c | the lines it names |
| P-111 | What is asked | on `escalate` the package's record carries `review_verdict: FAIL` and `open_blockers`, and "the run escalates to the user" (line 122). | a | remediation.md:122 |
| P-111 | What is asked | When `escalate` is printed is stated in the same line and is not repeated here. | c | remediation.md:122 |
| P-111 | What is asked | A launched worker instead ends its final message "with a `DECISION NEEDED:` line that names the open blocker ids and the head sha" (line 124); that line also covers the refused check of entry P-62. | a | remediation.md:124 |
| P-111 | Kind of answer | something only the owner may settle (what to do about the open findings). | d |  |
| P-111 | Gain | high. | d |  |
| P-111 | Gain | This is a set of open findings with evidence, as in entry P-21. | d |  |
| P-111 | Cost | the repair rounds before it have failed, so a single-model answer is unlikely to do better. | d |  |
| P-111 | Decide setting | the deeper runs of issue 1720. | d |  |
| P-112 | Command | `/sc:release`, which releases a tested candidate. | c | the file named under File and step |
| P-112 | File and step | `src/superclaude/skills/sc-release-protocol/SKILL.md`, "Stop codes", line 45. | c | the lines it names |
| P-112 | What is asked | on the stop `NOT_ANCESTOR` the session is to say: "the release branch holds a commit staging lacks: merge it back into the development branch, promote again and test again, or take it to the owner" (line 45). | a | SKILL.md:45 |
| P-112 | What is asked | The stop is raised when "the release tip is not an ancestor of the record commit" (the same line). | b | SKILL.md:45 |
| P-112 | What is asked | The message puts no question; it shows the person two ways on. | d |  |
| P-112 | Kind of answer | a choice between stated options. | d |  |
| P-112 | Gain | small. | d |  |
| P-112 | Gain | The message names its two ways on itself. | d |  |
| P-112 | Cost | one model run on a stop that ends the release run. | d |  |
| P-112 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-113 | Command | `/sc:release` (see entry P-112). | c | entry P-112 |
| P-113 | File and step | `src/superclaude/skills/sc-release-protocol/SKILL.md`, "Failed reads", line 91; one printed message is in `src/superclaude/skills/sc-release-protocol/scripts/release.sh`, line 642. | c | the lines it names |
| P-113 | What is asked | on `branch_checked_out_elsewhere` the session is to tell the owner that "the owner moves it off the branch (switch the project folder to another branch, or remove a checkout someone else made)" (line 91). | a | SKILL.md:91 |
| P-113 | What is asked | For `local_branch_ahead` the script's message ends: "push or move them by hand, this script never resets it" (`scripts/release.sh`, line 642). | a | release.sh:642 |
| P-113 | What is asked | The other tokens of the row are in line 91 and are not repeated here. | c | SKILL.md:91 |
| P-113 | What is asked | Neither text puts a question; each shows two ways on. | d |  |
| P-113 | Kind of answer | a choice between stated options. | d |  |
| P-113 | Gain | Decide could look at what the other checkout or the local branch holds. | d |  |
| P-113 | Cost | a wrong removal takes away a checkout someone else made, so the act stays with the person. | d |  |
| P-113 | Decide setting | the basic setting, as advice only. | d |  |
| P-114 | Command | `/sc:release-prep`, which prepares a release. | c | the file named under File and step |
| P-114 | File and step | `src/superclaude/commands/release-prep.md`, "Outputs", line 52. The skill holds the same stop at `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, "Error handling", line 94 (the stop is raised in line 64). | c | the lines it names |
| P-114 | What is asked | on the stop `E-DOCS-COMMIT` the printed next step says: "fix what the hook names and commit them with the title `docs(release): sync the docs of X.Y.Z`, or run `/sc:release-prep X.Y.Z` again" (both lines). | a | release-prep.md:52; SKILL.md:94 |
| P-114 | What is asked | The stop is raised when "The docs commit exits with an error, or a hook changed files" (skill file, line 94). | b | SKILL.md:94 |
| P-114 | What is asked | The text puts no question; it shows two ways on. | d |  |
| P-114 | Kind of answer | a choice between stated options. | d |  |
| P-114 | Gain | small. | d |  |
| P-114 | Gain | Decide could read what the hook (a check that runs at a commit) reported. | d |  |
| P-114 | Cost | one model run for a repair that the message already describes. | d |  |
| P-114 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-115 | Command | `/sc:release-prep` (see entry P-114). | c | entry P-114 |
| P-115 | File and step | `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, "Waves", line 54. | c | the line it names |
| P-115 | What is asked | for a `PROPOSED` line of a run without a version, the session is to "say which version the script picked and why, in the script's words, and say that running this command again with that version starts prep (the owner may type a different version above the newest release tag)" (line 54). | a | SKILL.md:54 |
| P-115 | What is asked | The text puts no question; it leaves the version to the owner. | d |  |
| P-115 | Kind of answer | something only the owner may settle. | d |  |
| P-115 | Gain | Decide could check the picked version against the changelog. | d |  |
| P-115 | Cost | the script already gives its reasons, so a call adds little. | d |  |
| P-115 | Decide setting | the basic setting, as advice only. | d |  |
| P-116 | Command | `/sc:release-prep` (see entry P-114). | c | entry P-114 |
| P-116 | File and step | `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, "Waves", line 68. | c | the line it names |
| P-116 | What is asked | with `merge_guard` `held` the sentence about the pull request is: "The pull request is still a draft that pr-submit holds (<why>); the owner decides when to make it ready for review and merges it by hand." (line 68). | a | SKILL.md:68 |
| P-116 | What is asked | What is said for any other value except `released`, and when the live state disagrees, is in line 68 and is not repeated here. | c | SKILL.md:68 |
| P-116 | Kind of answer | something only the owner may settle. | d |  |
| P-116 | Gain | Decide could weigh the reason the draft is held. | d |  |
| P-116 | Cost | the answer leads to a merge, so it can only be advice. | d |  |
| P-116 | Decide setting | the basic setting, as advice only. | d |  |
| P-117 | Command | `/sc:release-prep` (see entry P-114). | c | entry P-114 |
| P-117 | File and step | `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md`, "Part 2: the nine legs of the check", lines 37, 57 and 69 (a leg is one part of the check). | c | the lines it names |
| P-117 | What is asked | for the leg `version_format`: "the owner chooses the version" (line 37). | a | prep-items.md:37 |
| P-117 | What is asked | For the leg `tag_absent`: "The next sentence tells the owner to type the next version, or to fix the remote and run again." (line 57). | a | prep-items.md:57 |
| P-117 | What is asked | For the leg `scope`, on a path that is not one of the allowed ones: "the owner decides what to do with it" (line 69). | a | prep-items.md:69 |
| P-117 | What is asked | What each leg proves is in the same lines and is not repeated here. | c | prep-items.md:37,57,69 |
| P-117 | Kind of answer | something only the owner may settle. | d |  |
| P-117 | Gain | Decide could say where the path of line 69 belongs. | d |  |
| P-117 | Cost | the version stays the owner's choice, so an answer can only be advice. | d |  |
| P-117 | Decide setting | the basic setting, as advice only. | d |  |
| P-118 | Command | `/sc:pr-submit` (see entry P-33). | c | entry P-33 |
| P-118 | File and step | `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`, "12. Halt reasons and messages", lines 301 to 326 (also line 194), and "4. Tier 3 HALT message (FR-10, R-210, R-212, J-13)", line 53 (also line 91). The error table of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` covers these halts in lines 440, 442 and 443. `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md`, line 14, halts with the message of section 4 as well. | c | the lines it names |
| P-118 | What is asked | the halt messages name ways on for the operator: "Finish or abort it yourself, then re-run" and, for a merge left by an earlier run of level L2, "commit and push it yourself, or abort it" (line 305; that merge is the one of entry P-125); "Re-run with a higher cap or resolve it yourself" (line 308); "commit it yourself after fixing the cause, or abort it" (line 316); "a local merge commit is named so the operator can push or drop it" (line 326). | a | conflict-mechanical.md:305,308,316,326 |
| P-118 | What is asked | Lines 301, 312, 320 and 325 hold further messages of this form; when each message is printed is in lines 299 to 326 and is not repeated here. | c | conflict-mechanical.md:301-326 |
| P-118 | What is asked | The message of the halt for a conflict that the run does not resolve says that the merge "needs a human decision" and that "Nothing was changed and nothing was pushed." (line 53); how to continue by hand is in line 53 and is not repeated here, lines 306 and 321 point to this message, line 14 of `refs/conflict-intent.md` halts with it, and line 91 uses it again for the halt of the lock check. | a | conflict-mechanical.md:53,91,306 |
| P-118 | What is asked | None of them puts a question. | d |  |
| P-118 | Kind of answer | a choice between stated options. | d |  |
| P-118 | Gain | Decide could read the state of the merge. | d |  |
| P-118 | Cost | a wrong abort or drop loses a resolved merge, so the act stays with the person. | d |  |
| P-118 | Decide setting | the basic setting, as advice only. | d |  |
| P-119 | Command | `/sc:pr-submit` (see entry P-33). | c | entry P-33 |
| P-119 | File and step | `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, the list of waves (its heading starts "Wave / Phase Structure"), the bullet "Wave 6 (L3 only)", line 361, and the bullet that starts "Wave 6 open check", line 362. The error table of the same file covers these halts in lines 444 to 447. | c | the lines it names |
| P-119 | What is asked | these messages to the operator each name two ways on: "either commit and push the fix yourself or discard it" (line 361); "drop it, or rebase it onto the new head and push it yourself" (line 361); "Publish those commits yourself if you want them on the PR, otherwise drop them" (line 361); "drop it, or rebase it onto the branch you want and publish it yourself" (line 362). | a | SKILL.md:361,362 |
| P-119 | What is asked | When each message is given is in those two lines and is not repeated here. | c | SKILL.md:361-362 |
| P-119 | What is asked | None of them puts a question. | d |  |
| P-119 | Kind of answer | a choice between stated options. | d |  |
| P-119 | Gain | Decide could compare the fix with the new commits. | d |  |
| P-119 | Cost | a wrong drop loses the fix or the other local commits, so the act stays with the person. | d |  |
| P-119 | Decide setting | the basic setting, as advice only. | d |  |
| P-120 | Command | `/sc:release-testing` (see entry P-18). | c | entry P-18 |
| P-120 | File and step | `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Error handling", line 136. | c | the line it names |
| P-120 | What is asked | for `REFUSE no_steps` the row says: "Nothing was created; the owner fetches the commit or adds the step file" (line 136). | a | SKILL.md:136 |
| P-120 | What is asked | The row puts no question; it names two ways on. | d |  |
| P-120 | Kind of answer | a choice between stated options. | d |  |
| P-120 | Gain | small. | d |  |
| P-120 | Gain | Decide could check whether the file exists in a newer commit. | d |  |
| P-120 | Cost | one model run for a missing file. | d |  |
| P-120 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-121 | Command | `/sc:swarm-wizard` (see entry P-24). | c | entry P-24 |
| P-121 | File and step | `src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md`, the table of errors (the section whose heading starts "§Errors", line 93), lines 102 and 103. | c | the lines it names |
| P-121 | What is asked | the next action for a background run that cannot start is: "install/enable tmux, or run in the foreground" (line 102; tmux is a tool that keeps a terminal running in the background). | a | run-monitor-summarize.md:102 |
| P-121 | What is asked | For a dashboard that does not show it is: "run in a real terminal, or just watch the normal output" (line 103). | a | run-monitor-summarize.md:103 |
| P-121 | What is asked | Neither row puts a question. | d |  |
| P-121 | Kind of answer | a choice between stated options. | d |  |
| P-121 | Gain | none worth a call. | d |  |
| P-121 | Cost | one model run for a display setting. | d |  |
| P-121 | Decide setting | none is suitable. | d |  |
| P-122 | Command | `/sc:pr-submit` (see entry P-33). | c | entry P-33 |
| P-122 | File and step | `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, "Worktree binding (--worktree <path>)", line 282 (also line 441). | c | the lines it names |
| P-122 | What is asked | on the halt `worktree_invalid` the operator is told: "Pass the folder where the PR branch is checked out, or run the command from that folder." (line 282). | a | SKILL.md:282 |
| P-122 | What is asked | The checks that lead to the halt are in line 282 and are not repeated here. | c | SKILL.md:282 |
| P-122 | What is asked | The message puts no question; it names two ways on. | d |  |
| P-122 | Kind of answer | a choice between stated options. | d |  |
| P-122 | Gain | none. | d |  |
| P-122 | Gain | Both ways lead to the same folder. | d |  |
| P-122 | Cost | one model run for a path. | d |  |
| P-122 | Decide setting | none is suitable. | d |  |
| P-123 | Command | `/sc:sweep`, which writes one read-only report on runs, worktrees and sessions. | c | the file named under File and step |
| P-123 | File and step | `src/superclaude/commands/sweep.md`, the opening section (its heading starts "/sc:sweep"), line 20. The skill holds the same sentence at `src/superclaude/skills/sc-sweep-protocol/SKILL.md`, "Boundaries", line 66. | c | the lines it names |
| P-123 | What is asked | "The report also states, as facts to review, `Safe to close`, `Removable` and `Next inspection` (what to read next); these are observations, not advice, and the coordinator or person decides." (both lines). | a | sweep.md:20; SKILL.md:66 |
| P-123 | What is asked | The text puts no question; it leaves the decision on the listed facts to the coordinator or person. | d |  |
| P-123 | Kind of answer | something only the owner may settle. | d |  |
| P-123 | Gain | Decide could weigh the listed facts for each session. | d |  |
| P-123 | Cost | the skill will not "Recommend anything, propose an action, or add advice of its own to the reply or the report" (skill file, line 61), so a call here needs that rule changed. | a | SKILL.md:61 |
| P-123 | Decide setting | the basic setting, as advice only. | d |  |
| P-124 | Command | `/sc:validate-tests`, which validates tier classification against test specifications. | c | the file named under File and step |
| P-124 | File and step | `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, "Integration with /sc:task", line 437 (also lines 436 and 438). | c | the lines it names |
| P-124 | What is asked | for a run with failures the text lists three next steps, the second of which is: "Update tier-keywords.yaml or classification logic" (line 437). | a | SKILL.md:437 |
| P-124 | What is asked | The text puts no question; that step names two places to change. | d |  |
| P-124 | Kind of answer | a choice between stated options. | d |  |
| P-124 | Gain | Decide could weigh the two places to change against the failed tests. | d |  |
| P-124 | Cost | one model run per failed test run. | d |  |
| P-124 | Decide setting | the basic setting. | d |  |
| P-125 | Command | `/sc:pr-submit` (see entry P-33). | c | entry P-33 |
| P-125 | File and step | `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`, "5. The merge cycle", step 8, line 109 (also line 248). The command file names the same stop at `src/superclaude/commands/pr-submit.md`, "Merge-conflict handling", line 81. | c | the lines it names |
| P-125 | What is asked | at step 8 a run of level L2 stops and prints: "The merge of `origin/<base>`@<base_sha> is resolved and validated but not committed. Review it, then run `git commit` yourself and push; or `git merge --abort`." (line 109). | a | conflict-mechanical.md:109 |
| P-125 | What is asked | The command file says of the same result: "review and finish it yourself, or abort it" (line 81). | a | pr-submit.md:81 |
| P-125 | What is asked | The text puts no question; it names two ways on. | d |  |
| P-125 | Kind of answer | a choice between stated options. | d |  |
| P-125 | Gain | Decide could read the resolved merge and its validation result. | d |  |
| P-125 | Cost | a wrong abort loses a resolved merge, so the act stays with the person. | d |  |
| P-125 | Decide setting | the basic setting, as advice only. | d |  |
| P-126 | Command | `/sc:pr-submit` (see entry P-33). | c | entry P-33 |
| P-126 | File and step | `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, "Error Handling", line 439 (also line 348, the bullet "Wave 0 evidence range check" of the list of waves). | c | the lines it names |
| P-126 | What is asked | when the check refuses, the error table says: "a refusal from an earlier commit of the branch is the repository owner's to decide" (line 439). | a | SKILL.md:439 |
| P-126 | What is asked | The bullet of the check says: "this skill never rewrites history, so stop for the repository owner" (line 348). | a | SKILL.md:348 |
| P-126 | What is asked | The text puts no question and names no ways on; it leaves the decision to the repository owner. | d |  |
| P-126 | Kind of answer | something only the owner may settle. | d |  |
| P-126 | Gain | Decide could say what the refused file holds. | d |  |
| P-126 | Cost | the way out can mean rewriting history, so the act stays with the owner. | d |  |
| P-126 | Decide setting | the basic setting, as advice only. | d |  |
| P-127 | Command | `/sc:release-testing` (see entry P-18). | c | entry P-18 |
| P-127 | File and step | `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Waves", line 80 (also line 128 of the error table). | c | the lines it names |
| P-127 | What is asked | a `REFUSE` line of the start check ends the run, and for `prep` the text says: "the owner merges the prep pull request, or fixes the leg its line names in a fix pull request into the development branch" (line 80; a leg is one part of the check). | a | SKILL.md:80 |
| P-127 | What is asked | What the owner runs after that is in line 80 and is not repeated here. | c | SKILL.md:80 |
| P-127 | What is asked | The text puts no question; it names two ways on. | d |  |
| P-127 | Kind of answer | a choice between stated options. | d |  |
| P-127 | Gain | small. | d |  |
| P-127 | Gain | The line of the check names what is not ready. | d |  |
| P-127 | Cost | one model run on a stop that ends the run. | d |  |
| P-127 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-128 | Command | `/sc:troubleshoot` (see entry P-29). | c | entry P-29 |
| P-128 | File and step | `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md`, "In plain words", line 35. | c | the line it names |
| P-128 | What is asked | the report's plain section has a line that is to hold "one line per decision the report leaves to a person, saying what each answer would do" (line 35). | a | report-template.md:35 |
| P-128 | What is asked | What the line holds when no decision is open is in line 35 and is not repeated here. | c | report-template.md:35 |
| P-128 | Kind of answer | a choice between stated options. | d |  |
| P-128 | Gain | this is a set of open decisions with a stated effect per answer, a form Decide can read (as in entry P-88). | d |  |
| P-128 | Cost | one model run per report. | d |  |
| P-128 | Decide setting | the basic setting. | d |  |
| P-62 | File and step | The pull request skill runs the same check at `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, the bullet "Wave 0 plan gate", line 347. | c | SKILL.md:347 |
| P-62 | What is asked | In a pull request run a refusal of the same check halts the run before anything is created (line 347 of that file); line 353 says that such a refusal "would stop the run with `plan_gate_refused` for a person to decide". | a | SKILL.md:347,353 |
| P-129 | Command | `/sc:pr-submit` (see entry P-33). | c | entry P-33 |
| P-129 | File and step | `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md`, "5.1 States and terminals", line 52, and "5.2 The ordinal as a capability ceiling (transition table, NOT nested ifs)", line 83. The error table of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` has the halt in line 455. | c | the lines it names |
| P-129 | What is asked | the run ends in the state `HALT_HUMAN` when "a `needs_human_decision` finding short-circuited" (line 52). | a | state-machine.md:52 |
| P-129 | What is asked | The rule holds "even at L3 (FR-4.4)" (line 83). | a | state-machine.md:83 |
| P-129 | What is asked | The error table says of it: "`terminal_halted`; no auto-mutation (override, FR-4.4)" (`SKILL.md`, line 455). | a | SKILL.md:455 |
| P-129 | What is asked | The text puts no question and names no ways on; it leaves the finding to a person. | d |  |
| P-129 | Kind of answer | something only the owner may settle. | d |  |
| P-129 | Gain | Decide could read the finding and say what speaks for each answer. | d |  |
| P-129 | Cost | the skill lets no level of the run pass this halt, so a Decide answer can only be advice. | d |  |
| P-129 | Decide setting | the basic setting, as advice only. | d |  |
| P-62 | File and step | The workflow skill holds the stop definition for the refused check at `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, "6. Cap, verdict and `mark`", line 124. | c | remediation.md:124 |
| P-130 | Command | `/sc:swarm-wizard` (see entry P-24). | c | entry P-24 |
| P-130 | File and step | `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, "Error Handling", line 191. | c | the line it names |
| P-130 | What is asked | when `swarm --help` errors, the row says: "STOP. Explain swarm isn't installed/reachable here." and gives as the fallback: "offer to check the dir" (line 191). | a | SKILL.md:191 |
| P-130 | What is asked | The command the row suggests first is in line 191 and is not repeated here. | c | SKILL.md:191 |
| P-130 | What is asked | The offer waits for the person's yes or no. | d |  |
| P-130 | Kind of answer | a choice between stated options (yes or no). | d |  |
| P-130 | Gain | small. The session can see for itself which folder it is in. | d |  |
| P-130 | Cost | one model run for a check that changes nothing. | d |  |
| P-130 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-131 | Command | `/sc:post-release`. | c |  |
| P-131 | File and step | `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, "Error handling", line 399 (also line 97, in the table of "Wave 0: Prerequisites & Inputs"). | c | the lines it names |
| P-131 | What is asked | for a partial match the error table says: "STOP, list the `similar` names, never pick one", and the way on is "run again with the exact tag" (line 399). | a | SKILL.md:399 |
| P-131 | What is asked | The table of Wave 0 says the same for the word `TAG_MISSING`: "list those longer names that merely start with `<version>` and never pick one" (line 97). | a | SKILL.md:97 |
| P-131 | What is asked | The text puts no question; it leaves the pick among the listed names to the person. | d |  |
| P-131 | Kind of answer | a choice between stated options. | d |  |
| P-131 | Gain | Decide could compare the listed names with the version the repository files hold. | d |  |
| P-131 | Cost | a wrong pick runs the post-release work on the wrong release, so the pick stays with the person. | d |  |
| P-131 | Decide setting | the basic setting, as advice only. | d |  |
