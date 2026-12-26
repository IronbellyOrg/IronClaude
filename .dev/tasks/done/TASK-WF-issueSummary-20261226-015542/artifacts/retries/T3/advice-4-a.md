model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T3.AC1 | Not missed (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T3/review-3.md:12`). | None. Do not rerun the helpers or edit the read records. |
| T3.AC2 | Not missed in attempt 3 (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T3/review-3.md:13`). | None. The ledger already carries P-35 to P-72. |
| T3.AC3 | Not missed (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T3/review-3.md:14`). | Restore the 19 rows unchanged. |
| T3.AC4 | Marked met. The cited lines were right, but side statements around them were wrong (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T3/review-3.md:15`, findings at `/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T3/review-3.md:18-19`). | Keep the cited lines. Cut the side statements (steps 2 to 5). |
| T3.AC5 | Not missed (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T3/review-3.md:16`). | Keep every field and id. Shorten fields, never remove one. |
| T3.AC6 | Not missed (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T3/review-3.md:17`). | None. Edit only the delivery file and the package's artifacts. |

differs-by: Faulty side statements are deleted or replaced by a pointer to the source lines that hold the conditions, never corrected by adding more detail. Every earlier attempt repaired a wrong summary with a longer summary, and the next review found a fault in the longer one.

steps:

1. **Restore attempt 3.** After the revert, run `git apply --check` and then `git apply` on `attempt-3.diff`. If the check fails, copy its added lines by hand. Keep all ids, the 19 coverage rows and the ledger as they are. Do not ask for a review before step 6 is done.
   - `attempt-3.diff` and `review-3.md` are in `/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T3/`.
   - Paths starting `src/` are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-919/`.

2. **Apply this writing rule to P-35 to P-72 and to the changed lines of the nine command entries.** Each sentence must be one of these four kinds. Delete any other sentence.
   - (a) The question or options, quoted or closely worded from the cited line.
   - (b) The one trigger of that question, in the source's own terms, with its line.
   - (c) A pointer: "The conditions are in lines X to Y and are not repeated here."
   - (d) A judgement in Gain, Cost or Decide setting that states no new fact about the source.

   If a source has more than one condition or exception, use (c). Never list some of them. Add this sentence to the opening of `## Asking places in skills`: "Where a source sets several conditions or exceptions, the entry points to their lines and does not repeat them."

3. **Fix the two blocking findings by replacing the whole "What is asked" line.**
   - **P-69** (`attempt-3.diff:482`; source `src/superclaude/skills/ccsession-tag/ccsession-orca:198-227`):
     ```
     - What is asked: the launcher can give a launch in a folder named `Coordinator` a fixed name. Its own comment lists the cases in which it does (lines 198 to 207), and they are not repeated here. When a session of that name is found running, the launcher starts no second copy and prints three ways on: go to that terminal, end the old process if it is stale and start again, or use another name. It then exits (line 227) without reading an answer.
     ```
   - **P-70** (`attempt-3.diff:492`; source `src/superclaude/skills/ccsession-tag/retention.py:123-159`):
     ```
     - What is asked: when the tool finds no setting for how long sessions are kept, so that Claude Code's default applies (lines 146 to 149), it prints one line that offers two ways to change that: run the tool's installer, or add the setting to the settings file by hand. It does not wait. The other cases are in the same function (lines 123 to 159) and are not repeated here.
     ```

4. **Fix these other statements, which I checked against their sources and which no review has flagged yet.** The first group is wrong. The second says more than its source.

   Wrong:
   - **P-56** (`attempt-3.diff:350-354`). It says a Decide run ends in cards and that the basic setting "produces the card today". Cards belong to the full pipeline, which is switched off. The basic setting writes only a result file (`src/superclaude/skills/sc-decide-protocol/SKILL.md:15-22`, `src/superclaude/skills/sc-decide-protocol/SKILL.md:32-35`).
     - What is asked: "the full pipeline, which is switched off today (`src/superclaude/skills/sc-decide-protocol/SKILL.md`, lines 15 and 22), writes cards, and "A person sees `views/<id>.md`, one card at a time"."
     - Decide setting: "the deeper runs of issue 1720, which produce the card; no further call is useful."
   - **P-36** (`attempt-3.diff:150-153`). It says Enter gives an automatic name. That holds only when the Orca launcher asks. Asked directly, the same question reads "Enter = untagged" (`src/superclaude/skills/ccsession-tag/ccsession:2209`, `src/superclaude/skills/ccsession-tag/README.md:646-652`).
     - What is asked: "the script asks "Session name" and reads one typed line. The guide says when it is asked (lines 433 to 435) and lists the kinds of launch (lines 461 to 473); those conditions are not repeated here. What an empty answer does depends on the caller (guide lines 445 and 651)."
     - Gain: "none. Only the person knows what they are about to work on."
     - Cost: "a model run before a session starts, with nothing to judge."
   - **P-50** (`attempt-3.diff:290-294`). "Sent since the previous report" is wrong: the time that counts is when the answer was recorded, not when it was sent (`src/superclaude/cli/asks/decide_commands.py:1012-1017`). The cost "each time the list is shown" conflicts with the ban on a second run for one question (`src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:35`).
     - What is asked: "whenever the coordinator shows the person the outstanding decisions, it prints a list of Decide answers right after them. Routed answers with no recorded send stand there under their own heading."
     - Gain: "high. A recommendation beside each open decision could let the person answer faster."
     - Cost: "one run per listed decision that has had none. Today a run starts only for a newly relayed question, never for this list (line 10), so a call here needs that rule changed."
     - Decide setting: "the basic setting."
   - **P-59** (`attempt-3.diff:378-380`). It says the stop occurs when the run is asked to commit each task. A later run without that option stops too (`src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:79`).
     - Command: "`/sc:implement`, which carries out a written plan task by task. The stop concerns a commit step that was left unsettled, and it also reaches a later run that was not asked to commit (line 79). The helper scripts are those of `/sc:git`."
     - Start "What is asked" with "for an unsettled commit step (line 79 names the states), "the STOP message waits for the person"". Keep the sentences on `abandon`, `adopt`, a refused check and line 98.
   - **P-61** cost (`attempt-3.diff:403`). "Can lose files" has no support. The move never replaces an existing destination and otherwise leaves the package untouched (`src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:82`). Write: "a wrong "stopped" removes the guard while the earlier run may still be working."
   - **P-47** cost (`attempt-3.diff:263`). It says a close "stays with the person", but the entry itself names an exception (`src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md:8`). Write: "a Decide answer cannot be the go that the line asks for, so the call is advice only."

   Wider than the source:
   - **P-49** (`attempt-3.diff:280-282`). It gives the class table without its exceptions: a relay from the Coordinator checkout gets no run, and a refused `build` ends without a draft (`src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:22-25`). Widening the call would not "break" the rule file either, because Decide may draft for those kinds (`src/superclaude/core/WORKER-CONTRACT.md:166`).
     - What is asked: "a question that a worker relays is shown to the person first, "word for word" (line 11). What happens next is set by the class table (lines 14 to 20) and the rules under it (lines 22 to 36), which are not repeated here. Line 34 names what stays with the person."
     - Gain: "already taken where the rules allow it. For the kinds that line 34 keeps with the person, Decide can only draft."
   - **P-71** (`attempt-3.diff:502`). It leaves out the template's other form (`src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md:9`). End the quoted sentence with ", or a line saying that the flags are settled". Then write: "The record itself waits for no answer; how the issue is filed is in `src/superclaude/skills/sc-issue-protocol/refs/create.md`, line 71." Do not quote the template's words for the settled case, because they hold the banned phrase.
   - **P-60** (`attempt-3.diff:390-394`). "After the allowed repairs" is not always so: a task run in a batch halts without the repair ladder (`src/superclaude/skills/sc-implement-protocol/refs/retry.md:44-48`).
     - What is asked: "when a task's failed review ends in a final halt, the run prints its three ways on: `fix`, `ruling` or `resume` (line 247). A ruling is the person's recorded acceptance of the gap that was explained to them (line 254)."
     - Cost: "a ruling stays with the person (line 34 of the watch file, entry P-49), so on that choice Decide can only advise."
     - Decide setting: "the deeper runs of issue 1720."
   - **P-62** (`attempt-3.diff:411-413`). The source names no choice between repairing and accepting (`src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:54`).
     - Kind: "something only the owner may settle (what to do about the open blockers)."
     - Cost: "a Decide answer must not open a push that the check refused."
   - **P-46** (`attempt-3.diff:250`; sources `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:37`, `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md:3-8`). Add "and for a claim made without a stage" after the stages, and "once the plan exists". Replace the coordinator sentence with: "When the coordinator sends the worker on by itself and when the person is asked is in line 8 of its file, which calls itself a placeholder (line 3)."
   - **P-66** (`attempt-3.diff:452`). A failed merge and a dry run never reach this step (`src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:252-257`, `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:310`). Start with "with no hand-over chosen, a run that reaches its last step prints its results".
   - **P-29** (`attempt-3.diff:85` and the table row at `attempt-3.diff:134`). These are default rows, and another route may be picked (`src/superclaude/skills/sc-issue-protocol/refs/chains.md:7`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md:65`). In both places say that the skill "names this step, with its offer, in the default chains it suggests for a bug".
   - **P-44** (`attempt-3.diff:231`). The source names no options (`src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:56-58`). Kind: "a choice between stated options (yes or no to going on)."
   - **P-35** (`attempt-3.diff:140`). Without `--apply` the clean-up is a dry run, and with nothing to delete it asks nothing (`src/superclaude/skills/ccsession-tag/session_keep.py:1088-1090`, `src/superclaude/skills/ccsession-tag/session_keep.py:1221-1227`). Start with "when the clean-up is run with `--apply` and there is something to delete, it prints what will go and asks". Keep the sentence on `--yes`.
   - **Unsupported reasons.** Replace or delete these:
     - P-38 cost (`attempt-3.diff:173`): "one model run that may not find the missing background."
     - P-39 cost (`attempt-3.diff:183`): "one model run." The person may skip phases (`src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md:51-53`).
     - P-41 and P-44 cost (`attempt-3.diff:203`, `attempt-3.diff:233`): drop "for a stop that is rare".
     - P-45 setting (`attempt-3.diff:244`): "the deeper runs of issue 1720, because the basic setting adds no second model."
     - P-68 gain (`attempt-3.diff:474`): drop "These are the decisions a person meets first when work on an issue starts".
     - P-72 cost (`attempt-3.diff:515`): "one model run per such issue."

5. **Sweep every remaining sentence of the same kind.** Create `t3-claims.md` in the package's artifacts folder, with one row per sentence of P-35 to P-72 and of the nine changed command lines. The columns are entry, sentence, kind (a, b, c or d from step 2), and source line.
   - Work source file by source file. Read the whole paragraph, table or function around the cited line, plus every place in the same file that names the same flag or step. The missed exceptions were often there, not on the cited line.
   - For each (a) or (b) row ask: "Is there a run where this trigger holds and this does not happen?" If yes, change the sentence to a pointer.
   - For each (d) row ask: "Does this state how often, why, or what today's tool does?" If yes, cite a line that says so or delete it.
   - Then search the entries for these words and check each hit again: always, never, every, all, only, none, nothing, both, also, already, today, before, after, when, unless, rare, usually, cannot.
   - Do not add a new fact during this step. Its only edits are delete, shorten or point.

6. **Run the final checks and fix any failure before review.**
   - Every quotation in the 38 entries is found in its cited file, allowing for line breaks.
   - Every cited line number was opened in this attempt.
   - `grep -n -i "no answer needed"` on the delivery file prints nothing, and it holds no em dash and no en dash.
   - Ids P-1 to P-72 each head exactly one entry, and each new entry has all its fields.
   - The coverage ids of each of the 19 folders equal the ids on its ledger rows.
   - `git status --short -- src/superclaude plugins .claude` prints nothing.

7. **Leave the note F4.3 alone** (`review-3.md:20`). It asks for no change. List it as a follow-up for the pull request text.

I ran no commands and did not test `git apply`. I read the main cited passage behind each of P-35 to P-72, but not every secondary citation, and I did not re-judge the ruled-out ledger rows. The main risk is that a reviewer calls a pointer too thin; each entry still states its question and trigger, so the criteria hold. The smaller option is step 3 alone, but it would leave the six wrong entries in step 4 for the next review to find.
