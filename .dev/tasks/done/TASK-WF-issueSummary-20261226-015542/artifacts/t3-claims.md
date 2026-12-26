# Task 3, attempt 4: one row per sentence of entries P-35 to P-72

Kinds: a = the question or options, quoted or closely worded from the cited line; b = the trigger of the question, in the source's terms; c = a pointer to source lines; d = this list's own judgement (no new fact about the source unless a line is cited).

| Entry | Field | Sentence | Kind | Source |
|---|---|---|---|---|
| P-35 | Command | none. The stop belongs to the session tool, a script in the folder `src/superclaude/skills/ccsession-tag`. | c | the file named under File and step |
| P-35 | File and step | `src/superclaude/skills/ccsession-tag/session_keep.py`, function `confirm_delete`, line 1111. The tool's guide describes the same wait (`src/superclaude/skills/ccsession-tag/README.md`, lines 337 to 340). | c | the lines it names |
| P-35 | What is asked | when the clean-up is run with `--apply` (line 1221) and there is something to delete (line 1089), it prints what will go and asks: "Type %d to delete them, anything else cancels: " (line 1111; the number is the count of things to delete). | a | session_keep.py:1111 |
| P-35 | What is asked | With the flag `--yes` it deletes without asking (lines 1075 and 1089). | b | session_keep.py:1089 |
| P-35 | What is asked | When standard input is not a terminal and that flag is absent, it deletes nothing (lines 1091 to 1096). | b | session_keep.py:1091-1096 |
| P-35 | Kind of answer | something only the owner may settle. | d |  |
| P-35 | Gain | none. | d |  |
| P-35 | Gain | The prompt is a guard against deleting by accident. | d |  |
| P-35 | Cost | a Decide answer here would remove the guard. | d |  |
| P-35 | Decide setting | the basic setting, and only as advice shown beside the prompt. | d |  |
| P-36 | Command | none. The stop belongs to the session tool of entry P-35. | c | the file named under File and step |
| P-36 | File and step | `src/superclaude/skills/ccsession-tag/ccsession`, the session-name question, line 2299. The guide states when it is asked (`src/superclaude/skills/ccsession-tag/README.md`, "The one question rule", line 433). | c | the lines it names |
| P-36 | What is asked | the script asks "Session name" with a hint and reads one typed line (line 2299). | a | ccsession:2299 |
| P-36 | What is asked | The guide says when it is asked (lines 433 to 435) and lists what each kind of launch does in a table (lines 461 to 473); those conditions are not repeated here. | c | README.md:433-435 |
| P-36 | What is asked | What an empty answer does depends on the caller (guide lines 445 and 651). | c | README.md:445 |
| P-36 | Kind of answer | a matter of fact (what the person wants to call the session, or which one to resume). | d |  |
| P-36 | Gain | none. | d |  |
| P-36 | Gain | Only the person knows what they are about to work on. | d |  |
| P-36 | Cost | a model run before a session starts, with nothing to judge. | d |  |
| P-36 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-37 | Command | none. The stop belongs to the skill `confidence-check`. | c | the file named under File and step |
| P-37 | File and step | `src/superclaude/skills/confidence-check/SKILL.md`, "Confidence Score Calculation", line 120. | c | the lines it names |
| P-37 | What is asked | for a total score of at least 0.70 that is below 0.90 the score table says: "Present alternatives, ask questions" (line 120; line 119 covers 0.90 and above). | a | SKILL.md:120 |
| P-37 | Kind of answer | a choice between stated options. | d |  |
| P-37 | Gain | a recommendation with reasons could be added to the alternatives. | d |  |
| P-37 | Cost | one model run per check. | d |  |
| P-37 | Decide setting | the deeper runs of issue 1720. | d |  |
| P-38 | Command | none. The stop belongs to the skill `confidence-check` of entry P-37. | c | the file named under File and step |
| P-38 | File and step | `src/superclaude/skills/confidence-check/SKILL.md`, "Confidence Score Calculation", line 121. | c | the lines it names |
| P-38 | What is asked | for a total score below 0.70 the score table says: "STOP - Request more context" (line 121). | a | SKILL.md:121 |
| P-38 | Kind of answer | a matter of fact (the missing context). | d |  |
| P-38 | Gain | small. | d |  |
| P-38 | Gain | Decide could look for the missing context in the files before the person is asked. | d |  |
| P-38 | Cost | one model run that may not find the missing context. | d |  |
| P-38 | Decide setting | the basic setting. | d |  |
| P-39 | Command | `/sc:auggie-review`. The chain is the one that entry P-4 offers. | c | the file named under File and step |
| P-39 | File and step | `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, "Wave 4: Post & Handoff", line 476. The reference file words the question (`src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md`, lines 98 and 99). | c | the lines it names |
| P-39 | What is asked | when the review of the repair plan flags issues, the run is to "ask the user whether to refactor or accept-as-is" (line 476). | a | SKILL.md:476 |
| P-39 | What is asked | The reference file words a question for each of the two results of that review (lines 98 and 99). | c | remediation-handoff.md:98-99 |
| P-39 | Kind of answer | a choice between stated options. | d |  |
| P-39 | Gain | Decide could say which of the review's findings justify a rework. | d |  |
| P-39 | Cost | one model run. | d |  |
| P-39 | Decide setting | the basic setting. | d |  |
| P-40 | Command | `/sc:auggie-review`. | c | the file named under File and step |
| P-40 | File and step | `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, "Wave 4: Post & Handoff", line 477. The reference file has the text the person is shown (`src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md`, lines 109 to 112). | c | the lines it names |
| P-40 | What is asked | the run is to "Wait for explicit user sign-off"; "the user runs" the plan, and "the skill does NOT auto-execute" (line 477). | a | SKILL.md:477 |
| P-40 | Kind of answer | something only the owner may settle. | d |  |
| P-40 | Gain | none. | d |  |
| P-40 | Gain | The step exists so that a person starts the change. | d |  |
| P-40 | Cost | a Decide answer cannot stand in for the sign-off. | d |  |
| P-40 | Decide setting | the basic setting, as advice only. | d |  |
| P-41 | Command | `/sc:auggie-review`. | c | the file named under File and step |
| P-41 | File and step | `src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md`, the section on the check after the plan was carried out (its heading starts "Phase E"), line 135. | c | the lines it names |
| P-41 | What is asked | when that check fails, the run is to "ask the user how to proceed (re-run Phase D? Open a new review? Bail?)" (line 135). | a | remediation-handoff.md:135 |
| P-41 | What is asked | Phase D is the carrying out of the plan (its heading is on line 102). | c | remediation-handoff.md:102 |
| P-41 | Kind of answer | a choice between stated options. | d |  |
| P-41 | Gain | Decide could match the reported issues to one of the three ways on. | d |  |
| P-41 | Cost | one model run. | d |  |
| P-41 | Decide setting | the basic setting. | d |  |
| P-42 | Command | `/sc:cleanup-audit`. | c | the file named under File and step |
| P-42 | File and step | `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md`, "Requires Decision (needs human judgment)", line 28. | c | the lines it names |
| P-42 | What is asked | the section of the report template lists two kinds of item for a person to decide: files to merge, each with the overlap and a recommended file to keep (line 30), and files to review, each with the reason it is uncertain (line 31). | a | final-report.md:30-31 |
| P-42 | Kind of answer | a choice between stated options (item by item). | d |  |
| P-42 | Gain | Decide could give a first recommendation for each item. | d |  |
| P-42 | Cost | one Decide run per item, or one run over the whole list; | d |  |
| P-42 | Cost | a wrong answer that is followed could change the wrong file. | d |  |
| P-42 | Decide setting | the basic setting. | d |  |
| P-43 | Command | `/sc:cli-eval`. | c | the file named under File and step |
| P-43 | File and step | `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, "Required (STOP if missing)", line 39. | c | the lines it names |
| P-43 | What is asked | the first argument selects `create` or `run`, and the run is to "STOP and ask if neither is present" (line 39). | a | SKILL.md:39 |
| P-43 | What is asked | Line 40 says what happens under `--unattended`. | c | SKILL.md:40 |
| P-43 | Kind of answer | a choice between stated options. | d |  |
| P-43 | Gain | none. | d |  |
| P-43 | Gain | The person knows which of the two they meant. | d |  |
| P-43 | Cost | one model run to guess an intention. | d |  |
| P-43 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-44 | Command | `/sc:cli-eval`. | c | the file named under File and step |
| P-44 | File and step | `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, the section on the first step (its heading starts "Wave 0"), line 56. | c | the lines it names |
| P-44 | What is asked | when the loader reports a missing or moved source, the run is to "surface it and confirm with the user before proceeding" (lines 56 and 57). | a | SKILL.md:56-57 |
| P-44 | Kind of answer | a choice between stated options (yes or no to going on). | d |  |
| P-44 | Gain | Decide could check whether the document moved to a new path. | d |  |
| P-44 | Cost | one model run. | d |  |
| P-44 | Decide setting | the basic setting. | d |  |
| P-45 | Command | `/sc:closeout`. | c | the file named under File and step |
| P-45 | File and step | `src/superclaude/skills/sc-closeout-protocol/refs/done-check.md`, "The three words", line 28. | c | the lines it names |
| P-45 | What is asked | the verdict `unclear_escalate` is for use "only after all of the investigation above, when you still cannot tell", and it fills "the one question for a person" (line 28). | a | done-check.md:28 |
| P-45 | Kind of answer | a matter of fact (whether a criterion was delivered). | d |  |
| P-45 | Gain | Decide could check the criterion against the merged files again. | d |  |
| P-45 | Gain | Where the criterion cannot be checked from files, it would add nothing. | d |  |
| P-45 | Cost | one model run per unclear issue. | d |  |
| P-45 | Decide setting | the deeper runs of issue 1720. | d |  |
| P-46 | Command | `/sc:issue` (the prompt it writes for a worker) and `/sc:coordinator`. | c | the file named under File and step |
| P-46 | File and step | `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, the paragraph that starts "For stages other than", line 37. The coordinator's side is `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md`, "Wave 3: Plan approval", line 8. | c | the lines it names |
| P-46 | What is asked | at the level `worktree` (line 35), "For stages other than `plan` and `implement`, and for a claim with no stage block below, when the plan exists", the worker prints the path of its plan, ends its message with "DECISION NEEDED: approve the plan at <path>?" and waits (line 37). | a | launch-prompt.md:37 |
| P-46 | What is asked | When the coordinator sends the worker on by itself and when the person is asked is in line 8 of the coordinator's file, which calls itself a placeholder (line 3). | c | plan-approval.md:8 |
| P-46 | Kind of answer | something only the owner may settle. | d |  |
| P-46 | Gain | a summary of the plan and of its review could shorten the person's reading. | d |  |
| P-46 | Cost | a Decide answer cannot be the approval: line 34 of the watch file (entry P-49) keeps a plan approval with the person. | d | cites line 34 of the watch file (entry P-49 |
| P-46 | Decide setting | the basic setting, as advice only. | d |  |
| P-47 | Command | `/sc:coordinator`. | c | the file named under File and step |
| P-47 | File and step | `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md`, "Wave 8: Closeout and hand-back", line 8. | c | the lines it names |
| P-47 | What is asked | the wave ends when "closeout ran only under a go that names the close (or, on the owner's own pull requests, under standing order O5)" (line 8). | a | closeout.md:8 |
| P-47 | What is asked | The file calls itself a placeholder (line 3). | c | closeout.md:3 |
| P-47 | Kind of answer | something only the owner may settle. | d |  |
| P-47 | Gain | small. | d |  |
| P-47 | Gain | Decide could say whether the merged work covers the issue before the person gives the go. | d |  |
| P-47 | Cost | a Decide answer cannot be the go that the line asks for, so the call is advice only. | d |  |
| P-47 | Decide setting | the basic setting, as advice only. | d |  |
| P-48 | Command | `/sc:coordinator`. | c | the file named under File and step |
| P-48 | File and step | `src/superclaude/skills/sc-coordinator-protocol/templates/handoff.md`, "Approval needed before the work restarts", line 17. The wave that uses the template is `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md`, line 5. | c | the lines it names |
| P-48 | What is asked | the hand-back template has a section headed "Approval needed before the work restarts" (line 17). | a | handoff.md:17 |
| P-48 | What is asked | The closeout wave hands "work that is not done back for a new approval" (`refs/closeout.md`, line 5); that file calls itself a placeholder (line 3). | c | closeout.md:5 |
| P-48 | Kind of answer | something only the owner may settle. | d |  |
| P-48 | Gain | Decide could propose what the restart should cover, from the template's section "What remains" (line 13). | d | cites line 13 |
| P-48 | Cost | one model run per hand-back; | d |  |
| P-48 | Cost | a Decide answer cannot be the approval. | d |  |
| P-48 | Decide setting | the basic setting, as advice only. | d |  |
| P-49 | Command | `/sc:coordinator`. | c | the file named under File and step |
| P-49 | File and step | `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, "Wave 5: Watch the worker", line 11. | c | the lines it names |
| P-49 | What is asked | a question that a worker relays is shown to the person first, "word for word" (line 11). | a | watch.md:11 |
| P-49 | What is asked | What happens next is set by the class table (lines 14 to 20) and the rules under it (from line 22 on), which are not repeated here. | c | watch.md:14-20, 22 on |
| P-49 | What is asked | Line 34 names what stays with the person. | c | watch.md:34 |
| P-49 | Kind of answer | all three kinds occur; the class of the question is its ledger category (line 12). | d |  |
| P-49 | Gain | already taken where the rules allow it. | d |  |
| P-49 | Cost | none beyond today's call. | d |  |
| P-49 | Decide setting | the basic setting (line 23 names the one configuration that runs). | d | cites line 23 names the one configuration that runs |
| P-50 | Command | `/sc:coordinator`. | c | the file named under File and step |
| P-50 | File and step | `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, "Wave 5: Watch the worker", line 38. | c | the lines it names |
| P-50 | What is asked | whenever the coordinator shows the outstanding decisions, it prints the output of `superclaude asks decide sent` right after them (line 38). | a | watch.md:38 |
| P-50 | What is asked | That output "lists routed answers that have no recorded send under their own heading" (line 38). | a | watch.md:38 |
| P-50 | Kind of answer | all three kinds may occur, one per listed decision. | d |  |
| P-50 | Gain | high. | d |  |
| P-50 | Gain | A recommendation beside each open decision could let the person answer faster. | d |  |
| P-50 | Cost | one run per listed decision that has had none. | d |  |
| P-50 | Cost | Line 10 makes a newly relayed question the trigger of a run, "never the outstanding list", so a call here needs that rule changed. | d |  |
| P-50 | Decide setting | the basic setting. | d |  |
| P-51 | Command | none. The stop belongs to the skill `sc-crash-recovery`, which calls itself diagnostic (line 95). | c | the file named under File and step |
| P-51 | File and step | `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Input validation (STOP conditions)", line 35. | c | the lines it names |
| P-51 | What is asked | when a project path was given that "does not resolve to an existing directory", the skill is to "Tell the user the path is invalid and ask them to clarify" (line 35). | a | SKILL.md:35 |
| P-51 | Kind of answer | a matter of fact (the right path). | d |  |
| P-51 | Gain | small. | d |  |
| P-51 | Gain | Decide could suggest a nearby folder name. | d |  |
| P-51 | Cost | one model run for a path the person can correct. | d |  |
| P-51 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-52 | Command | none (the skill of entry P-51). | c | the file named under File and step |
| P-52 | File and step | `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Input validation (STOP conditions)", line 37. | c | the lines it names |
| P-52 | What is asked | the line is a warning, not a stop: when the resolved path "has no `.dev/`, no `.git/`, no `.superclaude/`, and no recent session logs", the skill is to "Tell the user the project looks untouched; ask whether they want to continue anyway" (line 37). | a | SKILL.md:37 |
| P-52 | Kind of answer | a choice between stated options (yes or no). | d |  |
| P-52 | Gain | none. | d |  |
| P-52 | Gain | The person knows whether the path was meant. | d |  |
| P-52 | Cost | one model run for a yes or no. | d |  |
| P-52 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-53 | Command | none (the skill of entry P-51). | c | the file named under File and step |
| P-53 | File and step | `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Step 1: Resolve scope (sequential, fast)", line 56. | c | the lines it names |
| P-53 | What is asked | with `--all` the skill is to "Confirm before launching if there are more than 6 projects" (line 56). | a | SKILL.md:56 |
| P-53 | Kind of answer | a choice between stated options (yes or no). | d |  |
| P-53 | Gain | none. | d |  |
| P-53 | Gain | The question is about what the person is willing to spend. | d |  |
| P-53 | Cost | one model run for a yes or no. | d |  |
| P-53 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-54 | Command | none (the skill of entry P-51). | c | the file named under File and step |
| P-54 | File and step | `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Edge cases (data-level)", line 129. | c | the lines it names |
| P-54 | What is asked | for conflicting signals the skill is to "surface the conflict explicitly. Do not pick a side; the user will decide" (line 129). | a | SKILL.md:129 |
| P-54 | Kind of answer | a matter of fact (which record is right). | d |  |
| P-54 | Gain | high. | d |  |
| P-54 | Gain | Decide could check the conflicting records against the files and the history and cite what it finds. | d |  |
| P-54 | Cost | one model run per conflict. | d |  |
| P-54 | Decide setting | the basic setting. | d |  |
| P-55 | Command | none (the skill of entry P-51). | c | the file named under File and step |
| P-55 | File and step | `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Tool-failure fallbacks", line 141. | c | the lines it names |
| P-55 | What is asked | when the codebase search is unreachable, the skill is to "offer the user the option to run a Grep-based fallback" (line 141). | a | SKILL.md:141 |
| P-55 | Kind of answer | a choice between stated options (yes or no). | d |  |
| P-55 | Gain | none. | d |  |
| P-55 | Gain | The offer is a yes or no. | d |  |
| P-55 | Cost | one model run for a yes or no. | d |  |
| P-55 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-56 | Command | `/sc:decide`. | c | the file named under File and step |
| P-56 | File and step | `src/superclaude/skills/sc-decide-protocol/refs/stages.md`, "Running the pipeline", line 88. | c | the lines it names |
| P-56 | What is asked | in the full pipeline "A person sees `views/<id>.md`, one card at a time" (line 88). | a | stages.md:88 |
| P-56 | What is asked | The skill says "Only `v0` runs for now" (`src/superclaude/skills/sc-decide-protocol/SKILL.md`, line 15); the table under it names the configurations that run the full pipeline (line 22). | c | SKILL.md:15 |
| P-56 | Kind of answer | all three kinds may occur, one per card. | d |  |
| P-56 | Gain | none. | d |  |
| P-56 | Gain | The card is itself the result of a Decide run. | d |  |
| P-56 | Cost | a second run for every card. | d |  |
| P-56 | Decide setting | the deeper runs of issue 1720; | d |  |
| P-56 | Decide setting | no further call on a card is useful. | d |  |
| P-57 | Command | `/sc:git`. | c | the file named under File and step |
| P-57 | File and step | `src/superclaude/skills/sc-git-protocol/refs/submodule.md`, "Preflight, for every path before any write", line 48. | c | the lines it names |
| P-57 | What is asked | for a submodule (a repository kept inside another) whose "HEAD is detached and on no branch, so an update would orphan commits", the run is to "Stop and ask" and to print a command "as the way to keep them" (line 48). | a | submodule.md:48 |
| P-57 | Kind of answer | something only the owner may settle (what to do with the commits). | d |  |
| P-57 | Gain | Decide could check whether the commits already exist elsewhere. | d |  |
| P-57 | Cost | one model run; | d |  |
| P-57 | Cost | a wrong recommendation that is followed could lose work. | d |  |
| P-57 | Decide setting | the basic setting, as advice only. | d |  |
| P-58 | Command | `/sc:git`. | c | the file named under File and step |
| P-58 | File and step | `src/superclaude/skills/sc-git-protocol/refs/submodule.md`, "Preflight, for every path before any write", line 55. | c | the lines it names |
| P-58 | What is asked | for a row with "`update.needs_url` true (an uninitialized module)" the run prints the address the update would clone from, and "The update runs only when the person's line repeats that displayed text, byte for byte" (line 55). | a | submodule.md:55 |
| P-58 | Kind of answer | something only the owner may settle. | d |  |
| P-58 | Gain | none. | d |  |
| P-58 | Gain | The repeat is a guard. | d |  |
| P-58 | Cost | a Decide answer here would remove the guard. | d |  |
| P-58 | Decide setting | the basic setting, and only as advice on whether the address is the expected one. | d |  |
| P-59 | Command | `/sc:implement` (its commit step). The scripts of `/sc:git` name the same stop. | c | the file named under File and step |
| P-59 | File and step | `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md`, "Owner resolution", line 89 (also lines 79 and 86). The scripts name the stop at `src/superclaude/skills/sc-git-protocol/scripts/vcs.py`, line 90. | c | the lines it names |
| P-59 | What is asked | for an unsettled stop of the commit step (line 79 names the states, "flagged run or not"), "the STOP message waits for the person" and ends with the question and the offered choices (line 89). | a | commit-step.md:89 |
| P-59 | What is asked | Which of `abandon` and `adopt` is offered, and when nothing is offered, is in line 86 and is not repeated here. | c | commit-step.md:86 |
| P-59 | What is asked | Under `--unattended` the stop "asks nothing" (line 98). | a | commit-step.md:98 |
| P-59 | Kind of answer | something only the owner may settle. | d |  |
| P-59 | Gain | Decide could explain the offered choices against the state the check printed. | d |  |
| P-59 | Cost | line 93 counts "Only the person's own reply", so a Decide answer cannot be the answer. | d | cites line 93 counts "Only the person's own reply", so a Decide answer cannot be the answer. |
| P-59 | Decide setting | the basic setting, as advice only. | d |  |
| P-60 | Command | `/sc:implement`. The prompt that `/sc:issue` writes for a worker says how the worker passes the stop on. | c | the file named under File and step |
| P-60 | File and step | `src/superclaude/skills/sc-implement-protocol/refs/qa.md`, "Halt table", line 247. The worker's side is `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, the paragraph that starts "Ruling halt:", line 28. | c | the lines it names |
| P-60 | What is asked | for a terminal halt the table names three ways on: `fix`, `ruling` or `resume` (line 247). | a | qa.md:247 |
| P-60 | What is asked | What counts as a ruling is in line 254 and is not repeated here. | c | qa.md:254 |
| P-60 | Kind of answer | something only the owner may settle. | d |  |
| P-60 | Gain | Decide could weigh the open findings and say which of the three ways on fits. | d |  |
| P-60 | Cost | line 34 of the watch file (entry P-49) keeps a ruling with the person, so on that choice Decide can only advise. | d | cites line 34 of the watch file (entry P-49 |
| P-60 | Decide setting | the deeper runs of issue 1720. | d |  |
| P-61 | Command | `/sc:implement`. The skill of entry P-51 points to the same stop. | c | the file named under File and step |
| P-61 | File and step | `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md`, "Recovery (explicit, never automatic)", line 86 (also `src/superclaude/skills/sc-crash-recovery/refs/pipelines.md`, line 35). | c | the lines it names |
| P-61 | What is asked | an existing marker of an archive run "always stops"; the way to clear it starts "Only after the operator confirms the original run has stopped" (line 86). | a | managed-workspace.md:86 |
| P-61 | Kind of answer | a matter of fact (whether the earlier run has stopped). | d |  |
| P-61 | Gain | Decide could look for a live process and for recent writes and report what it sees. | d |  |
| P-61 | Cost | a wrong "stopped" removes the guard while the earlier run may still be working. | d |  |
| P-61 | Decide setting | the basic setting, as advice only. | d |  |
| P-62 | Command | `/sc:issue` (the prompt it writes for a worker). | c | the file named under File and step |
| P-62 | File and step | `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, step 5 of the block for `--submit`, line 54. | c | the lines it names |
| P-62 | What is asked | in the block for a claim made with `--submit` (line 48), step 5 runs a check of "the plan packages this branch touches"; "If it exits 1, do not push", and the worker is to end its final message "with a `DECISION NEEDED:` line that names the open blocker ids" (line 54). | a | launch-prompt.md:54 |
| P-62 | Kind of answer | something only the owner may settle (what to do about the open blockers). | d |  |
| P-62 | Gain | Decide could read the open findings and say whether each still holds. | d |  |
| P-62 | Cost | a Decide answer must not open a push that the check refused. | d |  |
| P-62 | Decide setting | the deeper runs of issue 1720. | d |  |
| P-63 | Command | `/sc:issue` (a trial script in its skill folder). | c | the file named under File and step |
| P-63 | File and step | `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `report_text`, line 834. | c | the lines it names |
| P-63 | What is asked | the report of a trial of "an outside scoring model, Jev" (line 831) names the answers "yes, no, or change and retest" and says "The owner alone decides" (line 834). | a | jev_trial.py:834 |
| P-63 | Kind of answer | something only the owner may settle. | d |  |
| P-63 | Gain | small. | d |  |
| P-63 | Gain | Decide could check the report's numbers before the owner reads it. | d |  |
| P-63 | Cost | one model run per report. | d |  |
| P-63 | Decide setting | the basic setting, as advice only. | d |  |
| P-64 | Command | `/sc:git` (the `cleanup` step of its branch file). | c | the file named under File and step |
| P-64 | File and step | `src/superclaude/skills/sc-git-protocol/refs/branch.md`, "cleanup", line 36 (the table follows on lines 38 to 43). | c | the lines it names |
| P-64 | What is asked | when the checkout has the clean-up script (lines 34 and 35), the step is to "print this route and stop. The person chooses and types the line; this command types none of them" (line 36). | a | branch.md:36 |
| P-64 | What is asked | The route is a table of four `/sc:worktrees` lines, each with what it does (lines 40 to 43). | a | branch.md:40-43 |
| P-64 | Kind of answer | a choice between stated options. | d |  |
| P-64 | Gain | Decide could recommend one of the four lines. | d |  |
| P-64 | Cost | one model run; | d |  |
| P-64 | Cost | two of the lines remove worktrees (lines 42 and 43). | d | cites lines 42 and 43 |
| P-64 | Decide setting | the basic setting, as advice only. | d |  |
| P-65 | Command | none (the skill of entry P-51). | c | the file named under File and step |
| P-65 | File and step | `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Step 4: Synthesize the report (sequential)", line 91 (also lines 19 and 95). | c | the lines it names |
| P-65 | What is asked | the report is to end with a block of "Suggested next actions": "numbered, copy-pasteable shell commands", each marked `SAFE` or `REVIEW` (line 91). | a | SKILL.md:91 |
| P-65 | What is asked | "The user picks where to focus" (line 19), and "the user decides what to fire" (line 95). | a | SKILL.md:95 |
| P-65 | What is asked | The skill is not to run the commands itself (line 95); line 97 says what happens when the person names one. | c | SKILL.md:97 |
| P-65 | Kind of answer | a choice between stated options. | d |  |
| P-65 | Gain | small. | d |  |
| P-65 | Gain | The report already sorts the commands in a recommended order ("diagnose-then-act, lowest-risk-first", `src/superclaude/skills/sc-crash-recovery/refs/report-template.md`, line 98); a call could add only a reason for each place in that order. (changed by Task 5, attempt 3, for finding F2.1 of its second review) | a | refs/report-template.md:98 |
| P-65 | Cost | one model run per report; | d |  |
| P-65 | Cost | a recommendation must never run a command marked `REVIEW`. | d |  |
| P-65 | Decide setting | the basic setting, as advice only. | d |  |
| P-66 | Command | `/sc:brainstorm`. | c | the file named under File and step |
| P-66 | File and step | `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, the section on the hand-over at the end of a run (its heading starts "Wave 4"), line 329. | c | the lines it names |
| P-66 | What is asked | for the hand-over value `none`, the default, the last wave is to "Suggest text-only next steps": `/sc:design` on the merged requirements file, "or /sc:implement for direct execution"; then "Exit" (line 329). | a | SKILL.md:329 |
| P-66 | Kind of answer | a choice between stated options. | d |  |
| P-66 | Gain | Decide could judge from the requirements whether they are small enough to implement directly. | d |  |
| P-66 | Cost | one model run. | d |  |
| P-66 | Decide setting | the basic setting. | d |  |
| P-67 | Command | `/sc:brainstorm`. | c | the file named under File and step |
| P-67 | File and step | `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, "5. Error Handling Matrix", line 402. | c | the lines it names |
| P-67 | What is asked | for the removed hand-over value `task` the matrix says `STOP` and "User must choose `design` or `none`" (line 402). | a | SKILL.md:402 |
| P-67 | Kind of answer | a choice between stated options. | d |  |
| P-67 | Gain | none. | d |  |
| P-67 | Gain | The person knows which value they want. | d |  |
| P-67 | Cost | one model run for a choice of two values. | d |  |
| P-67 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-68 | Command | `/sc:issue` (the template of its issue summary). | c | the file named under File and step |
| P-68 | File and step | `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md`, "In plain words", line 17. | c | the lines it names |
| P-68 | What is asked | the summary's opening section has "one line per decision the summary leaves open, saying what each answer would do", or a line saying that none is open (line 17). | a | issue-summary.md:17 |
| P-68 | Kind of answer | all three kinds may occur, one per open decision. | d |  |
| P-68 | Gain | high. | d |  |
| P-68 | Gain | A recommendation beside each open decision could be written when the summary is. | d |  |
| P-68 | Cost | one run per open decision. | d |  |
| P-68 | Decide setting | the basic setting. | d |  |
| P-69 | Command | none. The message is printed by the launcher script of the session tool of entry P-35. | c | the file named under File and step |
| P-69 | File and step | `src/superclaude/skills/ccsession-tag/ccsession-orca`, the check that refuses a second live copy, line 226 (the message starts on line 225). The guide describes it (`src/superclaude/skills/ccsession-tag/README.md`, "The Coordinator folder: COORD-<RepoName>", lines 563 to 566). | c | the lines it names |
| P-69 | What is asked | the launcher can give a launch in a folder named `Coordinator` a fixed name. Its own comment lists the cases in which it does (lines 198 to 207), and they are not repeated here. | c | ccsession-orca:198-207 |
| P-69 | What is asked | When a session of that name is found running, the launcher starts no second copy and prints three ways on: go to that terminal, end the old process if it is stale and start again, or use another name (lines 225 and 226). | a | ccsession-orca:225-226 |
| P-69 | What is asked | It then exits (line 227) without reading an answer. | a | ccsession-orca:227 |
| P-69 | Kind of answer | a choice between stated options. | d |  |
| P-69 | Gain | small. | d |  |
| P-69 | Gain | Decide could check whether the old process is stale. | d |  |
| P-69 | Cost | a wrong "stale" that is followed ends a live session. | d |  |
| P-69 | Decide setting | the basic setting, as advice only. | d |  |
| P-70 | Command | none. The line comes from the session tool of entry P-35 (`src/superclaude/skills/ccsession-tag/ccsession`, function `retention_warning`, lines 2178 to 2190). | c | the file named under File and step |
| P-70 | File and step | `src/superclaude/skills/ccsession-tag/retention.py`, function `check`, line 150. | c | the lines it names |
| P-70 | What is asked | for the case "not set, so Claude Code's default applies" (line 148) the function builds a line of advice with two ways: run the tool's installer, or add the setting to the settings file (lines 150 and 151). | a | retention.py:148-151 |
| P-70 | What is asked | The other cases, and when no line is returned, are in the same function (lines 123 to 159) and are not repeated here. | c | retention.py:123-159 |
| P-70 | What is asked | The tool prints the returned line and reads no answer (`ccsession`, lines 2188 to 2190). | a | ccsession:2188-2190 |
| P-70 | Kind of answer | a choice between stated options. | d |  |
| P-70 | Gain | none. | d |  |
| P-70 | Gain | Both ways aim at the same value. | d |  |
| P-70 | Cost | one model run for a line of settings. | d |  |
| P-70 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-71 | Command | `/sc:issue` (the record of the flags that its `--create` path writes). | c | the file named under File and step |
| P-71 | File and step | `src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md`, "In plain words", line 9. The step that writes the record is `src/superclaude/skills/sc-issue-protocol/refs/create.md`, the section on settling the flags (its heading starts "Wave 2"), line 71. | c | the lines it names |
| P-71 | What is asked | the record of the flags has "one line per flag the person may change, saying what changing it would do", or a line saying that the flags are settled (line 9). | a | flags-decision.md:9 |
| P-71 | What is asked | How the issue is filed is in `refs/create.md`, line 71. | c | create.md:71 |
| P-71 | Kind of answer | a choice between stated options (keep or change each flag). | d |  |
| P-71 | Gain | small. | d |  |
| P-71 | Gain | Decide could check the chosen flags against the issue text. | d |  |
| P-71 | Cost | one model run per new issue. | d |  |
| P-71 | Decide setting | the quick mode of issue 1140, if any. | d |  |
| P-72 | Command | `/sc:issue` (a template of a feature issue). | c | the file named under File and step |
| P-72 | File and step | `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md`, "Alternatives Considered", line 57. | c | the lines it names |
| P-72 | What is asked | the section is to hold "Other approaches, each with one reason for and one against", to say which one is recommended and "that the pick is a suggestion, not a decision", or to read "Not known yet" (line 57). | a | issue-feature-complex.md:57 |
| P-72 | Kind of answer | a choice between stated options. | d |  |
| P-72 | Gain | Decide could test the suggested pick against the reasons listed for the others. | d |  |
| P-72 | Cost | one model run per such issue. | d |  |
| P-72 | Decide setting | the basic setting. | d |  |
