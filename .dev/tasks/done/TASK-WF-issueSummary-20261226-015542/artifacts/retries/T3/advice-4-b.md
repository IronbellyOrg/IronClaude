model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | Why earlier attempts missed it | Change |
|---|---|---|
| T3.AC1 | Not missed: `review-3.md:12`. | None. Do not rerun the helpers. |
| T3.AC2 | Not missed: `review-3.md:13`. | None. Leave the ledger and dispositions as they are. |
| T3.AC3 | Not missed: `review-3.md:14`. | Restore the 19 rows (`attempt-3.diff:98-118`) unchanged. |
| T3.AC4 | Met for every cited line (`review-3.md:15`). The faults are in side statements around them: `review-3.md:18-19`, `review-2.md:15`, `review-1.md:8-10`. | Keep every "File and step" line, except the added P-29 sentence. Cut "What is asked" to the main case (steps 2 to 5). |
| T3.AC5 | Not missed: `review-3.md:16`. | Keep all fields and the ids P-35 to P-72. Shorten fields, never drop one. |
| T3.AC6 | Not missed: `review-3.md:17`. | Edit only the delivery file and one new evidence file under `artifacts/`. |

differs-by: Side statements are deleted, not corrected. An entry states only its main case and points to the source lines for conditions. Every earlier attempt answered a finding by adding another condition or exception, which the next review then found incomplete.

steps:

1. **Restore.** Run `git apply --check`, then `git apply`, on `attempt-3.diff`. If the check fails, copy its added lines by hand. Change no ledger row.

2. **State the scope once.** In the opening paragraph of `## Asking places in skills` (`attempt-3.diff:122`), add at the end:
   "An entry describes the main case in which its stop is reached. It does not list the flags, settings or earlier refusals that skip or change the stop; the cited file does. The kind of answer, the gain and the cost are this list's own judgement, not statements from the source."
   This does not excuse a false statement. It only makes clear that an entry is not a full list of conditions. Then delete the sentence at `attempt-3.diff:426`: P-42 and P-54 do not wait either, so the grouping misleads.

3. **Fix the two blocking findings by replacement.**
   - **P-69, "What is asked"** (`attempt-3.diff:482`; source `src/superclaude/skills/ccsession-tag/ccsession-orca:198-227`):
     "when the launcher uses the name `COORD-<RepoName>` for a start in a folder named `Coordinator` and finds a session of that name already running, it starts no second copy and prints three ways on: go to that terminal, end the old process if it is stale and start again, or use another name. It then exits (line 227) without reading an answer. The launcher's own comment (lines 198 to 207) and the guide (lines 539 to 557) say when that name is used."
   - **P-70, "What is asked"** (`attempt-3.diff:492`; source `src/superclaude/skills/ccsession-tag/retention.py:88-94` and `src/superclaude/skills/ccsession-tag/retention.py:146-154`):
     "when Claude Code would delete saved sessions sooner than the tool's minimum of 90 days and the tool finds no setting for it, the tool prints one line with two ways to change that: run the tool's installer, or add the setting to the settings file by hand. A settings file that is missing, unreadable or damaged counts as no setting (lines 88 to 94). The tool does not wait for an answer."
   - **P-70, Gain** (`attempt-3.diff:494`): "none. Both ways aim at the same value, 90 days." The installer leaves a damaged file unchanged (`src/superclaude/skills/ccsession-tag/retention.py:224-239`), so "lead to the same setting" is wrong.

4. **Replace these other statements, which I found false or too broad.** Read the source line first.
   - **P-29**, the added sentence (`attempt-3.diff:85`) and its table row (`attempt-3.diff:134`). The chains are only suggested rows, and the final pick can differ (`src/superclaude/skills/sc-issue-protocol/refs/chains.md:7`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md:20`). Write: "The default chains that `/sc:issue` suggests for a bug hold this step with its offer (`src/superclaude/skills/sc-issue-protocol/refs/chains.md`, lines 14 to 16); the final chain can differ (line 7)." Use the same meaning in the table row.
   - **P-36** (`attempt-3.diff:150-153`). Enter gives an automatic name only through the Orca launcher. The script's own default hint says "Enter = untagged" (`src/superclaude/skills/ccsession-tag/ccsession:2209`).
     - Asked: "the script asks "Session name" and shows a hint. For a start from Orca, the guide says it is asked only when Claude starts with no task, no name and no resume, and someone can answer (lines 433 to 435). There, Enter or no answer within the time limit gives an automatic name (line 445)." Delete the `Coordinator` sentence.
     - Gain: "none. Only the person knows what they are about to work on."
     - Cost: "a model run before the question, with nothing to judge."
   - **P-38, Cost** (`attempt-3.diff:173`). A low score can come from any of five checks, not only missing facts (`src/superclaude/skills/confidence-check/SKILL.md:56-112`). Write: "one model run; a second look by the same session may find nothing new."
   - **P-39, Cost** (`attempt-3.diff:183`). The chain can start at the planning phase, with no design run (`src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md:51-53`). Write: "one model run, after the plan has already been reviewed."
   - **P-42** (`attempt-3.diff:210`, `attempt-3.diff:213`). Delete "The run does not wait for the answers", which the cited template does not say. End the cost with "a wrong answer that is followed could delete or merge the wrong file."
   - **P-45, Gain** (`attempt-3.diff:242`). "Can often settle" conflicts with the source, which uses this verdict for "a criterion that cannot be checked from files" (`src/superclaude/skills/sc-closeout-protocol/refs/done-check.md:28`). Write: "Decide could check the criterion against the merged files again. Where the criterion cannot be checked from files, it would add nothing."
   - **P-46** (`attempt-3.diff:250`). It leaves out claims with no stage block (`src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:37`). Write "for stages other than `plan` and `implement`, and for a claim with no stage block (line 37)".
   - **P-47, Cost** (`attempt-3.diff:263`). "Stays with the person" contradicts the exception in the same entry (`src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md:8`). Write: "where a go is needed, the call adds a run and cannot replace the go."
   - **P-48** (`attempt-3.diff:270`). Add: "The closeout file calls itself a placeholder (line 3)." Source: `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md:3`.
   - **P-49** (`attempt-3.diff:280`, `attempt-3.diff:282`). The run can be refused or skipped (`src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:22-26`). Decide may also draft for the kinds kept with the person (`src/superclaude/core/WORKER-CONTRACT.md:166`), so "would break the rule file" is wrong.
     - Asked: "a question that a worker relays is shown to the person first, "word for word". The table on lines 14 to 20 says, by class of question, whether a Decide run is made, and that the coordinator looks up a question of fact itself. The lines after the table add conditions that are not repeated here. Line 34 lists what stays with the person."
     - Gain: "already taken for the classes the table sends to Decide. For what line 34 keeps with the person, Decide may only draft."
   - **P-50** (`attempt-3.diff:290`, `attempt-3.diff:293`). The report's time test uses the time the answer was recorded, not sent (`src/superclaude/cli/asks/decide_commands.py:1012-1017`). A question that already has a recorded result is not run again (`src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:35`).
     - Asked: "the coordinator shows the person the outstanding decisions and prints the output of `superclaude asks decide sent` right after them: Decide answers already sent and, under their own heading, "routed answers that have no recorded send"."
     - Cost: "one run per listed question that has no Decide result yet; the questions that only the owner may settle gain nothing."
   - **P-56** (`attempt-3.diff:350`, `attempt-3.diff:354`). The basic setting does not produce the card. Cards belong to the full pipeline, which is switched off (`src/superclaude/skills/sc-decide-protocol/SKILL.md:15-22`, `src/superclaude/skills/sc-decide-protocol/refs/stages.md:18`).
     - Asked: "in Decide's full pipeline, which is switched off today, the result is shown as cards: "A person sees `views/<id>.md`, one card at a time"."
     - Setting: "the deeper runs of issue 1720 produce the card; no further call on it is useful."
   - **P-57** (`attempt-3.diff:360`, `attempt-3.diff:363`). The source says the update "would orphan commits" (`src/superclaude/skills/sc-git-protocol/refs/submodule.md:48`). Replace "would lose them" with "would leave them on no branch", and "loses work" with "could lose work".
   - **P-58** (`attempt-3.diff:370`). Some uninitialized submodules are refused earlier (`src/superclaude/skills/sc-git-protocol/refs/submodule.md:54-55`). Start with "when the update would clone a submodule that is not yet initialized", and end with "; otherwise the update is refused."
   - **P-59** (`attempt-3.diff:378`, `attempt-3.diff:380`). The stop also occurs on a run without the commit flag, and for states where no commit was tried (`src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:3`, `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:79`).
     - Command: replace the clause about when the stop occurs with "the stop belongs to its step that commits finished tasks, and a later run without the commit flag can meet it too (lines 3 and 79)."
     - Asked: open with "when a finished task's commit is unsettled (line 79 names the states)". Keep the `abandon`, `adopt` and refused-check sentences.
   - **P-60** (`attempt-3.diff:390`, `attempt-3.diff:393-394`). The halt can also come when the retry steps never ran, or from a dispute (`src/superclaude/skills/sc-implement-protocol/refs/qa.md:247`, `src/superclaude/skills/sc-implement-protocol/refs/qa.md:281`).
     - Asked: open with "when a task's failed review ends in a final halt, the run prints".
     - Cost: "one deeper run; a ruling must come from the person (line 254), so for that choice a Decide answer is advice only."
     - Setting: "the deeper runs of issue 1720." Drop the reason.
   - **P-61, Cost** (`attempt-3.diff:403`). The move tool refuses an existing destination and leaves the package untouched (`src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:82`), so "can lose files" has no support. Write: "a wrong "stopped" clears the marker while another run may still be working on the package."
   - **P-62** (`attempt-3.diff:411`, `attempt-3.diff:413`). The cited line names no options (`src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:54`). Kind: "something only the owner may settle (what to do about the named blockers)." Cost: "one deeper run; a Decide answer must not open the push."
   - **P-63** (`attempt-3.diff:420`). The report lists the answers but does not explain them (`src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:834`). Replace "tells its reader what each answer does (...)" with "lists the answers "yes, no, or change and retest"".
   - **P-66** (`attempt-3.diff:452`). A failed or dry run never reaches this step (`src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:257`, `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:310`). Open with "when the run reaches its last step with no hand-over chosen, it prints".
   - **P-71** (`attempt-3.diff:502`, `attempt-3.diff:504`). Flags can also be filled from an earlier solved issue, with no worker choosing (`src/superclaude/skills/sc-issue-protocol/refs/create.md:65`). End "What is asked" with: "or a line saying that the flags are settled. The run does not wait for an answer." Delete who chose the flags. In Gain, write "the chosen flags" for "the worker's choice of flags".

5. **Sweep all of P-35 to P-72, including the replacements above.** Write `artifacts/t3-claims.tsv` with one row per sentence of "What is asked", Gain, Cost and Setting: entry id, field, sentence, source line, class.
   - **Q:** quoted words that occur exactly on the cited line.
   - **M:** the main case. Read the whole function, table or section around the line, including its comments and earlier branches. Keep the sentence only if no branch there makes it false.
   - **J:** a judgement worded with "could" or "may". It makes no claim about how often something happens or what a tool does.
   - Any other sentence is deleted, not extended. Keep an exception only when the main sentence would be false without it. The `--yes` sentence in P-35 is one (`src/superclaude/skills/ccsession-tag/session_keep.py:1089`).

6. **Search the new section for risky words.** Run a case-insensitive `grep -n -E` for `always|never|every|only|nothing|cannot|usually|often|not asked|no such|unless|else|the same|can lose|loses`. Each hit outside a quotation needs a Q or M row whose source line says the same thing. Otherwise delete the clause. Reword "usually" in P-54 as "could" (`attempt-3.diff:332`).

7. **Add nothing after the sweep.** If a later edit adds a sentence, give it a row in step 5 first.

8. **Final checks.**
   - Ids P-1 to P-72 each head one entry, and every entry has all its fields.
   - The 19 coverage rows match the ledger.
   - The phrase banned by plan line 47, the em dash and the en dash are all absent.
   - Every cited line exists.
   - `git status --short -- src/superclaude plugins .claude` prints nothing.
   - The text that caused each earlier blocker (`review-1.md:8-12`, `review-2.md:13-15`, `review-3.md:18-19`) is gone or corrected.

Paths: `review-*.md` and `attempt-3.diff` are in `/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T3/`. Paths starting `src/` are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-919/`.

Not checked: I ran no commands, including `git apply`. I read the main source lines behind P-35 to P-72, but not every secondary file, so step 5 must still cover every sentence. The smaller option is step 3 alone, but it leaves the faults listed in step 4 for the next review to find.
