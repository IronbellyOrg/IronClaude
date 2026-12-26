9ec3fcf7f9ff4df4e45f9583c493128adc4e2a77
Review one task for spec compliance.

Task brief: Task 3 (id T3) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/TASK-WF-issueSummary-20261226-015542.md, lines 76 to 94; Read them. The AC ids T3.AC1 to T3.AC6 are the six bullets under its 'Acceptance criteria:' line (plan lines 89 to 94), in order. In the plan, './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/.
Global constraints: The section '## Constraints' of the same plan file, lines 18 to 31; Read them.
Start sha: 9ec3fcf7f9ff4df4e45f9583c493128adc4e2a77
Diff against the start snapshot: The saved output of 'git diff 9ec3fcf7f9ff4df4e45f9583c493128adc4e2a77 ac9488864b01c714e9d270808d48e20eb95260c6' (start snapshot against the tree under review) for the touched files is the file /tmp/ic919/diff-T3-3.txt; Read it. The touched files, under /home/coder/workspaces/worktrees/IronClaude/issue-919/ : docs/designs/decide-call-sites.md (the delivery file; this task added the sections '## Coverage: skill folders' and '## Asking places in skills', and one sentence naming the skill file in the File and step field of the command entries P-1, P-4, P-5, P-6, P-8, P-9, P-10, P-11 and P-29); and in .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/ : places-ledger.md, t3-read-b01.md to t3-read-b21.md, t3-places.tsv, t3-dispositions.tsv, t3-dispositions-r1.tsv, t3-dispositions-r2.tsv (read-check.py and set-dispositions.py in the same folder are unchanged tools of Task 1). You may Read the current files at those paths. No tracked file changed: 'git status --short -- src/superclaude plugins' printed nothing. Codegraph context: index_state: fresh; checked_at: 2026-12-26T02:03:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-919; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-919; call codegraph only when index_state: fresh, never to widen scope; Q2b found no changed code symbol (the task adds text to one Markdown file and evidence files).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
index 719a906da..de1263df5 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
@@ -93,17 +93,17 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/modes/MODE_Business_Panel.md | 99 | review of Task 2 | P-32 |
 | src/superclaude/skills/ccsession-tag/README.md | 339 | helper | P-35 |
 | src/superclaude/skills/ccsession-tag/README.md | 433 | helper | P-36 |
-| src/superclaude/skills/ccsession-tag/README.md | 565 | helper | ruled out: a notice that names a running session and tells the reader where to go; no answer is read |
+| src/superclaude/skills/ccsession-tag/README.md | 565 | helper | P-69 |
 | src/superclaude/skills/ccsession-tag/README.md | 646 | helper | P-36 |
-| src/superclaude/skills/ccsession-tag/README.md | 1104 | STOP and ask | ruled out: a line of a sample prompt the reader may paste to an agent; no step of the tool asks it |
+| src/superclaude/skills/ccsession-tag/README.md | 1104 | STOP and ask | ruled out: an example, a line of a sample prompt the reader may paste to an agent (quoted text) |
 | src/superclaude/skills/ccsession-tag/SKILL.md | 42 | helper | P-35 |
 | src/superclaude/skills/ccsession-tag/ccsession | 2258 | helper | P-36 |
 | src/superclaude/skills/ccsession-tag/ccsession | 2299 | helper | P-36 |
 | src/superclaude/skills/ccsession-tag/ccsession | 2345 | helper | P-36 |
 | src/superclaude/skills/ccsession-tag/ccsession | 2348 | helper | P-36 |
-| src/superclaude/skills/ccsession-tag/ccsession-orca | 226 | helper | ruled out: an error notice with instructions; no answer is read |
+| src/superclaude/skills/ccsession-tag/ccsession-orca | 226 | helper | P-69 |
 | src/superclaude/skills/ccsession-tag/ccsession-orca | 251 | helper | P-36 |
-| src/superclaude/skills/ccsession-tag/retention.py | 150 | helper | ruled out: a printed instruction to run the installer; no answer is read |
+| src/superclaude/skills/ccsession-tag/retention.py | 150 | helper | P-70 |
 | src/superclaude/skills/ccsession-tag/session_keep.py | 1111 | input(; helper | P-35 |
 | src/superclaude/skills/confidence-check/SKILL.md | 120 | helper | P-37 |
 | src/superclaude/skills/confidence-check/SKILL.md | 121 | helper | P-38 |
@@ -323,7 +323,7 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/skills/sc-crash-recovery/SKILL.md | 91 | helper | P-65 |
 | src/superclaude/skills/sc-crash-recovery/SKILL.md | 95 | helper | P-65 |
 | src/superclaude/skills/sc-crash-recovery/SKILL.md | 129 | helper | P-54 |
-| src/superclaude/skills/sc-crash-recovery/SKILL.md | 132 | confirm before; helper | ruled out: one piece of advice printed in the report (confirm before resuming); it shows no set of options or decisions |
+| src/superclaude/skills/sc-crash-recovery/SKILL.md | 132 | confirm before; helper | ruled out: the line shows one piece of advice in the report (confirm before resuming), with no question and fewer than two options; the report's choices are entry P-65 |
 | src/superclaude/skills/sc-crash-recovery/SKILL.md | 141 | helper | P-55 |
 | src/superclaude/skills/sc-crash-recovery/refs/pipelines.md | 35 | helper | P-61 |
 | src/superclaude/skills/sc-crash-recovery/refs/report-template.md | 71 | helper | P-65 |
@@ -362,7 +362,7 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/skills/sc-implement-protocol/refs/qa.md | 254 | helper | P-60 |
 | src/superclaude/skills/sc-implement-protocol/refs/qa.md | 264 | prompt the user | ruled out: a table of which attempts may stop; the stop itself is entry P-60 |
 | src/superclaude/skills/sc-implement-protocol/refs/qa.md | 281 | user decision | P-60 |
-| src/superclaude/skills/sc-implement-protocol/refs/qa.md | 284 | asks the user | ruled out: a stop for a tool failure that tells the person to run the same command again; no decision is asked |
+| src/superclaude/skills/sc-implement-protocol/refs/qa.md | 284 | asks the user | ruled out: the line shows one instruction (run the same command again after a tool failure), with no question and no set of options or decisions |
 | src/superclaude/skills/sc-implement-protocol/refs/qa.md | 288 | prompt the user | ruled out: a rule that no other path may prompt the user; the stop is entry P-60 |
 | src/superclaude/skills/sc-implement-protocol/refs/qa.md | 345 | y/n | ruled out: the search term matched the format of a finding line; nothing is asked |
 | src/superclaude/skills/sc-implement-protocol/refs/qa.md | 385 | user approval | ruled out: says the file move needs no approval |
@@ -390,8 +390,8 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py | 834 | helper | P-63 |
 | src/superclaude/skills/sc-issue-protocol/templates/draft-notes.md | 3 | helper | ruled out: says how an empty list is written; the question the notes feed is entry P-11 |
 | src/superclaude/skills/sc-issue-protocol/templates/draft-notes.md | 13 | helper | P-11 |
-| src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md | 9 | helper | ruled out: a line of a record of flags that were already decided by the user or a worker; issues are posted without an approval (SKILL.md line 102), so the record puts no open decision to a person |
-| src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md | 57 | helper | ruled out: a field of an issue body that lists approaches for whoever later plans the work; the template calls the pick a suggestion, and the command puts no decision to its user here |
+| src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md | 9 | helper | P-71 |
+| src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md | 57 | helper | P-72 |
 | src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md | 17 | helper | P-68 |
 | src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md | 24 | DECISION NEEDED; helper | ruled out: the general rule on the form of any ask; the single stops are entries P-46, P-60 and P-62 |
 | src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md | 28 | DECISION NEEDED; helper | P-60 |
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t3-dispositions-r2.tsv b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t3-dispositions-r2.tsv
new file mode 100644
index 000000000..4a1497509
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t3-dispositions-r2.tsv
@@ -0,0 +1,8 @@
+src/superclaude/skills/ccsession-tag/ccsession-orca	226	P-69
+src/superclaude/skills/ccsession-tag/README.md	565	P-69
+src/superclaude/skills/ccsession-tag/retention.py	150	P-70
+src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md	9	P-71
+src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md	57	P-72
+src/superclaude/skills/ccsession-tag/README.md	1104	ruled out: an example, a line of a sample prompt the reader may paste to an agent (quoted text)
+src/superclaude/skills/sc-implement-protocol/refs/qa.md	284	ruled out: the line shows one instruction (run the same command again after a tool failure), with no question and no set of options or decisions
+src/superclaude/skills/sc-crash-recovery/SKILL.md	132	ruled out: the line shows one piece of advice in the report (confirm before resuming), with no question and fewer than two options; the report's choices are entry P-65
diff --git a/docs/designs/decide-call-sites.md b/docs/designs/decide-call-sites.md
index 090b2cbab..9fb6d5c25 100644
--- a/docs/designs/decide-call-sites.md
+++ b/docs/designs/decide-call-sites.md
@@ -458,7 +458,7 @@ One row per skill folder. The second column lists every entry with a stop writte
 
 | Skill folder | Entries |
 |---|---|
-| `src/superclaude/skills/ccsession-tag` | P-35, P-36 |
+| `src/superclaude/skills/ccsession-tag` | P-35, P-36, P-69, P-70 |
 | `src/superclaude/skills/confidence-check` | P-37, P-38 |
 | `src/superclaude/skills/sc-adversarial-protocol` | P-1 |
 | `src/superclaude/skills/sc-auggie-review-protocol` | P-4, P-39, P-40, P-41 |
@@ -476,11 +476,11 @@ One row per skill folder. The second column lists every entry with a stop writte
 | `src/superclaude/skills/sc-impact-protocol` | never asks the user anything |
 | `src/superclaude/skills/sc-implement-protocol` | P-59, P-60, P-61 |
 | `src/superclaude/skills/sc-init-lite-protocol` | never asks the user anything |
-| `src/superclaude/skills/sc-issue-protocol` | P-11, P-29, P-46, P-60, P-62, P-63, P-68 |
+| `src/superclaude/skills/sc-issue-protocol` | P-11, P-29, P-46, P-60, P-62, P-63, P-68, P-71, P-72 |
 
 ## Asking places in skills
 
-Each entry is one stop and has the same fields as the entries of the command section. A stop that was already entered for a command file gets no second entry: its command entry names the skill's file as well, and the table below says where the skill holds it.
+Each entry is one stop and has the same fields as the entries of the command section. A stop that was already entered for a command file gets no second entry: its command entry names the skill's file as well, and the table below says where the skill holds it. Where a step has a separate form for runs with nobody present, the entry describes the run with a person.
 
 | Entry | Where the skill holds the same stop |
 |---|---|
@@ -508,7 +508,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: none. The stop belongs to the session tool of entry P-35.
 - File and step: `src/superclaude/skills/ccsession-tag/ccsession`, function `ask_session_name`, line 2299. The guide states when it is asked (`src/superclaude/skills/ccsession-tag/README.md`, "The one question rule", line 433).
-- What is asked: when Claude is started with no task, no name and nothing to resume, and someone can answer at a terminal, the script lists the saved sessions and asks "Session name" with a hint; the person types a name or presses Enter for an automatic one.
+- What is asked: when Claude is started with no task, no name and nothing to resume, and someone can answer at a terminal, the script lists the saved sessions and asks "Session name" with a hint; the person types a name or presses Enter for an automatic one. No answer within the time limit (30 seconds by default, guide lines 445 and 512) also gives an automatic name. A launch in a folder named `Coordinator` is not asked (guide line 469).
 - Kind of answer: a matter of fact (what the person wants to call the session, or which one to resume).
 - Gain: none. Only the person knows what they are about to work on, and an empty answer already gives a name.
 - Cost: a model run before every start of a session, with nothing to judge.
@@ -538,7 +538,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: `/sc:auggie-review`. The chain is the one that entry P-4 offers.
 - File and step: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, "Wave 4: Post & Handoff", line 476. The reference file gives the wording of the question (`src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md`, lines 98 and 99).
-- What is asked: when the review of the repair plan flags issues, the run is to "ask the user whether to refactor or accept-as-is".
+- What is asked: when the review of the repair plan flags issues, the run is to "ask the user whether to refactor or accept-as-is". The reference file asks in both cases: when the review reports no significant concerns the run still asks whether to go on to carrying the plan out or to rework the plan first (line 98), and when it reports concerns it asks whether to rework the plan or to override and go on (line 99).
 - Kind of answer: a choice between stated options.
 - Gain: the review's findings are on file, so Decide could say which of them justify a rework.
 - Cost: one model run, in a chain that has already run a design, a plan and a review.
@@ -568,7 +568,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: `/sc:cleanup-audit`, which audits a repository for files that can be deleted, moved or merged.
 - File and step: `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md`, "Requires Decision (needs human judgment)", line 28 (also line 111). The first scan collects the same kind of item under "Need Decision" (`src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass1-surface-scan.md`, line 53).
-- What is asked: the report lists the files the audit could not classify, each with the reason it is uncertain, for a person to decide. The run does not wait for the answers.
+- What is asked: the section of the report lists two things for a person to decide: files to merge, with the overlap and a recommended file to keep (line 30), and files to review, each with the reason it is uncertain (line 31). The run does not wait for the answers.
 - Kind of answer: a choice between stated options (keep, delete or merge, file by file).
 - Gain: high. Each item is a small question with evidence in the repository, and there can be many of them.
 - Cost: one Decide run per item, or one run over the whole list; a wrong answer that is followed deletes a file.
@@ -608,7 +608,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: `/sc:issue` writes the prompt the worker session runs under, and `/sc:coordinator` handles the approval.
 - File and step: `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, the paragraph that starts "For stages other than", line 37. The coordinator's side is `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md`, "Wave 3: Plan approval", line 8.
-- What is asked: the worker prints the path of its plan, ends its message with "DECISION NEEDED: approve the plan at <path>?" and waits. The coordinator sends the worker on by itself when the plan passed its review; when the review is missing or its repair gave up, "the person's own answer is recorded first".
+- What is asked: at the level `worktree`, for stages other than `plan` and `implement` (lines 35 to 39), the worker prints the path of its plan, ends its message with "DECISION NEEDED: approve the plan at <path>?" and waits. The coordinator sends the worker on by itself when the plan passed its review; when the review is missing or its repair gave up, "the person's own answer is recorded first". The coordinator's file calls itself a placeholder (line 3).
 - Kind of answer: something only the owner may settle.
 - Gain: a summary of the plan and of its review could shorten the person's reading in the cases that still reach them.
 - Cost: the rule file named under "Decide today" keeps a plan approval with the person, so a Decide answer can never be the approval.
@@ -618,7 +618,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: `/sc:coordinator`.
 - File and step: `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md`, "Wave 8: Closeout and hand-back", line 8.
-- What is asked: the settling of a merged pull request runs "only under a go that names the close". The same line makes one exception, the owner's own pull requests under the standing permission that entry P-10 describes.
+- What is asked: the settling of a merged pull request runs "only under a go that names the close". The same line makes one exception, the owner's own pull requests under the standing permission that entry P-10 describes. The file calls itself a placeholder (line 3).
 - Kind of answer: something only the owner may settle.
 - Gain: small. Decide could say whether the merged work covers the issue before the person gives the go.
 - Cost: a close is an outward action that stays with the person, so the call adds a run and settles nothing.
@@ -638,7 +638,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: `/sc:coordinator`.
 - File and step: `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, "Wave 5: Watch the worker", line 11 (also lines 22, 31, 33 and 34).
-- What is asked: every question a worker sends is shown to the person first, "word for word". What happens next depends on the class of the question, in the table from line 14 on. A question of fact gets no Decide run: the coordinator looks the answer up and replies with a cited source (line 16). An open decision gets the Decide call described under "Decide today" (line 18). Line 34 keeps with the person a ruling (the person's recorded acceptance of a failed task), a plan approval, a permission prompt and every outward action.
+- What is asked: a question that a worker relays is shown to the person first, "word for word". What happens next depends on the class of the question, in the table from line 14 on. A question of fact gets no Decide run: the coordinator looks the answer up and replies with a cited source (line 16). An open decision gets the Decide call described under "Decide today" (line 18). A question like one the owner answered before (line 17) and a high-stakes question (line 19) also get one Decide run. A question that only the owner may settle gets no Decide run (line 20). Line 34 keeps with the person a ruling (the person's recorded acceptance of a failed task), a plan approval, a permission prompt and every outward action.
 - Kind of answer: all three kinds occur; the class of the question is recorded with it.
 - Gain: already taken where the rules allow it. Widening the call to the kinds that line 34 keeps with the person would break the rule file named under "Decide today".
 - Cost: none beyond today's call, unless it is widened.
@@ -648,7 +648,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: `/sc:coordinator`.
 - File and step: `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, "Wave 5: Watch the worker", line 38.
-- What is asked: the coordinator shows the person the list of decisions that still wait for an answer, and prints right after it the Decide answers the owner has not yet seen: the answers already sent to a worker and, under their own heading, the answers that were prepared and not sent.
+- What is asked: the coordinator shows the person the list of decisions that still wait for an answer, and prints right after it the Decide answers the owner has not yet seen: the answers sent since the previous report to the owner and, under their own heading, the answers that were routed but have no recorded send.
 - Kind of answer: all three kinds occur, one per listed decision.
 - Gain: high. The list is where the person's waiting questions pile up; a Decide recommendation beside each open one would let the person answer faster.
 - Cost: one run per listed decision each time the list is shown, unless answers are kept; the questions that only the owner may settle gain nothing.
@@ -719,7 +719,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 - Command: `/sc:git`, which runs routine Git work with checks around it.
 - File and step: `src/superclaude/skills/sc-git-protocol/refs/submodule.md`, "Preflight, for every path before any write", line 48.
 - What is asked: when a submodule (a repository kept inside another repository) has new commits that sit on no branch, an update would lose them, and the run is to "Stop and ask", printing the command that would keep them.
-- Kind of answer: a choice between stated options (keep the commits on a new branch, or go on without them).
+- Kind of answer: something only the owner may settle (what to do with the commits). The file prints one way on, the command that keeps them on a new branch; the update of that path is refused (lines 40 and 48).
 - Gain: Decide could check whether the commits already exist elsewhere and recommend accordingly.
 - Cost: one model run; a wrong recommendation that is followed loses work.
 - Decide setting: the basic setting, as advice only.
@@ -728,7 +728,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: `/sc:git`.
 - File and step: `src/superclaude/skills/sc-git-protocol/refs/submodule.md`, "Preflight, for every path before any write", line 55.
-- What is asked: for a submodule that was never fetched, the run prints the address it would clone from, and the update "runs only when the person's line repeats that displayed text, byte for byte".
+- What is asked: for a submodule that is not yet initialized, the run prints the address it would clone from, and the update "runs only when the person's line repeats that displayed text, byte for byte".
 - Kind of answer: something only the owner may settle.
 - Gain: none. The repeat is a guard against fetching code from an address nobody looked at.
 - Cost: a Decide answer here would remove the guard.
@@ -738,9 +738,9 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: `/sc:implement`, which carries out a written plan task by task; the stop occurs when it is asked to commit each finished task. The helper scripts are those of `/sc:git`.
 - File and step: `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md`, "Owner resolution", line 89 (also lines 79, 86 and 100). The scripts name the stop at `src/superclaude/skills/sc-git-protocol/scripts/vcs.py`, line 90.
-- What is asked: when a commit was refused or its state is unclear, "the STOP message waits for the person" and ends with the question and the offered choices: `abandon` (give the commit attempt up) always, and `adopt` (keep the commit that exists) when the check allows it.
+- What is asked: when a commit was refused or its state is unclear, "the STOP message waits for the person" and ends with the question and the offered choices. When the check of the stopped commit succeeds, `abandon` (give the commit attempt up) is offered, and `adopt` (keep the commit that exists) only when the check lists it. A refused check offers no choice and prints its reason (line 86). A run with nobody present asks nothing (line 98).
 - Kind of answer: something only the owner may settle.
-- Gain: Decide could explain the two choices against the state the check printed.
+- Gain: Decide could explain the offered choices against the state the check printed.
 - Cost: the answer is recorded with the person's own words, so a Decide answer cannot be the answer.
 - Decide setting: the basic setting, as advice only.
 
@@ -768,7 +768,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: `/sc:issue` (the prompt it writes for a worker).
 - File and step: `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, the numbered step 5 that checks the plan packages, line 54.
-- What is asked: before a push a script checks that every plan of the branch passed its review. When it refuses, the worker does not push and ends its final message "with a `DECISION NEEDED:` line that names the open blocker ids" and the commit it stopped at.
+- What is asked: the step exists when the claim was made with `--submit` (line 48). Before a push a script checks the plan packages the branch touches. When it refuses, the worker does not push and ends its final message "with a `DECISION NEEDED:` line that names the open blocker ids" and the commit it stopped at.
 - Kind of answer: something only the owner may settle (repair the plan, or accept it as it stands).
 - Gain: Decide could read the open findings and say whether each still holds.
 - Cost: the check exists to stop unreviewed plans from being published, so a Decide answer must not open it.
@@ -784,23 +784,23 @@ Each entry is one stop and has the same fields as the entries of the command sec
 - Cost: one model run for a report that is written once.
 - Decide setting: the basic setting, as advice only.
 
-The next five entries were added after an independent review of this section. Each is a step that shows a person a set of options or open decisions and does not wait for the answer.
+Entries P-64 to P-72 are steps that show a person a set of options or open decisions without waiting for a typed answer.
 
 ### P-64: the clean-up lines a person may choose from
 
 - Command: `/sc:git` (its `branch cleanup` step).
 - File and step: `src/superclaude/skills/sc-git-protocol/refs/branch.md`, "cleanup", line 36 (the table follows on lines 38 to 43).
-- What is asked: the step prints four lines of `/sc:worktrees` (list, archive, retire and prune), each with what it does, and stops: "The person chooses and types the line". The step types none of them itself.
+- What is asked: when the checkout has the clean-up script (line 35), the step prints four lines of `/sc:worktrees` (list, archive, retire and prune), each with what it does, and stops: "The person chooses and types the line". The step types none of them itself.
 - Kind of answer: a choice between stated options.
 - Gain: Decide could check which working copies are merged and recommend one of the four lines.
-- Cost: one model run; two of the lines remove working copies, and that removal has its own yes of the person (entry P-30).
+- Cost: one model run; two of the lines remove working copies. Typing such a line with `--apply` is itself the person's consent, and no second question follows; the separate yes of entry P-30 is for the case where the coordinator runs the removal (`src/superclaude/commands/worktrees.md`, line 42).
 - Decide setting: the basic setting, as advice only.
 
 ### P-65: the work found after a crash and the next commands to choose from
 
 - Command: none (the skill of entry P-51).
 - File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Step 4: Synthesize the report (sequential)", line 91 (also lines 19 and 95, and `refs/report-template.md`, line 71).
-- What is asked: the report lists every piece of work it found ("The user picks where to focus", line 19) and ends with numbered commands for going on, each marked as safe or as one to read first; "the user decides what to fire" (line 95). The skill runs none of them.
+- What is asked: the report lists the pieces of work it found ("The user picks where to focus", line 19) and ends with numbered commands for going on, each marked as safe or as one to read first; "the user decides what to fire" (line 95). The skill runs none of them by itself. When the person then names one, it runs with the normal approval (line 97).
 - Kind of answer: a choice between stated options.
 - Gain: high. After a crash the person faces several pieces of work at once, and a recommended order with reasons would save the most time here.
 - Cost: one model run per report; a command marked for review changes state, so a recommendation must never run it.
@@ -830,8 +830,48 @@ The next five entries were added after an independent review of this section. Ea
 
 - Command: `/sc:issue` (with `--claim`, it writes a summary of the claimed issue for the person and for the worker).
 - File and step: `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md`, "In plain words", line 17.
-- What is asked: the summary's opening section has "one line per decision the summary leaves open, saying what each answer would do", or the words "No answer needed." when none is open.
+- What is asked: the summary's opening section has "one line per decision the summary leaves open, saying what each answer would do", or a line saying that nothing is open.
 - Kind of answer: all three kinds occur, one per open decision.
 - Gain: high. These are the decisions a person meets first when work on an issue starts, and a recommendation beside each one could be written when the summary is.
 - Cost: one run per open decision at every claim.
 - Decide setting: the basic setting for questions of fact and stated choices; decisions that only the owner may settle gain nothing.
+
+### P-69: the ways on when a session of that name is already running
+
+- Command: none. The message is printed by the launcher script of the session tool of entry P-35.
+- File and step: `src/superclaude/skills/ccsession-tag/ccsession-orca`, the check that refuses a second live copy, line 226 (the message starts on line 225). The guide describes it (`src/superclaude/skills/ccsession-tag/README.md`, "The Coordinator folder: COORD-<RepoName>", lines 563 to 566).
+- What is asked: a launch in a folder named `Coordinator`, with no name and no resume option, uses the name `COORD-<RepoName>` (guide line 469). When the check finds a session of that name running, the launcher starts no second copy and prints three ways on: go to that terminal, end the old process if it is stale and start again, or use another name. It then exits (line 227) without reading an answer. A list of running sessions that cannot be read does not block the launch (lines 219 and 220).
+- Kind of answer: a choice between stated options.
+- Gain: small. Decide could check whether the old process is stale and say so.
+- Cost: a wrong "stale" that is followed ends a live session.
+- Decide setting: the basic setting, as advice only.
+
+### P-70: how to keep saved sessions longer
+
+- Command: none. The line is printed by the session tool of entry P-35 after its lists of sessions (`src/superclaude/skills/ccsession-tag/ccsession`, line 2442).
+- File and step: `src/superclaude/skills/ccsession-tag/retention.py`, function `check`, line 150.
+- What is asked: when Claude Code would delete saved sessions sooner than the tool's minimum and no setting for it is in place, the tool prints one line that offers two ways to change that: run the tool's installer, or add the setting to the settings file by hand. It does not wait. When the setting exists and is too low, or a managed settings file sets it, the line gives one piece of advice (lines 135 to 137 and 144), and when the value is long enough or cannot be read the tool prints no such line (lines 153 and 154).
+- Kind of answer: a choice between stated options.
+- Gain: none. Both ways lead to the same setting.
+- Cost: one model run for a line of settings.
+- Decide setting: the quick mode of issue 1140, if any.
+
+### P-71: the flags of a new issue that the person may change
+
+- Command: `/sc:issue` (with `--create`, which files a new issue).
+- File and step: `src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md`, "In plain words", line 9. The step that writes the record is `src/superclaude/skills/sc-issue-protocol/refs/create.md`, the section on settling the flags (its heading starts "Wave 2"), line 71.
+- What is asked: the record of the chosen flags (mode, type, issue type and complexity) has "one line per flag the person may change, saying what changing it would do". The run does not wait: the issue is filed with the person's flags when the person gave them, else with the worker's choice (`refs/create.md`, line 71).
+- Kind of answer: a choice between stated options (keep or change each flag).
+- Gain: small. Decide could check the worker's choice of flags against the issue text.
+- Cost: one model run per new issue.
+- Decide setting: the quick mode of issue 1140, if any.
+
+### P-72: the other approaches listed in a new feature issue
+
+- Command: `/sc:issue` (with `--create`, for a feature issue written from this template).
+- File and step: `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md`, "Alternatives Considered", line 57.
+- What is asked: the section of the issue body lists other approaches, "each with one reason for and one against", names the recommended one and says that the pick is "a suggestion, not a decision"; it may instead read "Not known yet". The run does not wait for a choice.
+- Kind of answer: a choice between stated options.
+- Gain: Decide could test the suggested pick against the reasons listed for the others.
+- Cost: one model run per such issue, before the design work weighs the approaches again.
+- Decide setting: the basic setting.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:641 anchor=src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:16 chk=n,y,n,n family=claim-overstated fix=Say that questions of fact are looked up and answered by the coordinator with a cited source, without a Decide run; only the kinds the rules name stay with the person. first=A1 origin=new: Entry P-49 (a worker's question shown to the person) says some questions get a Decide call and "the others stay with the person". Line 16 of the watch file says that for a question of fact the coordinator looks the answer up and replies itself.
F1.2 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:651 anchor=src/superclaude/cli/asks/decide_commands.py:1077 chk=n,y,n,n family=claim-overstated fix=Say it prints the Decide answers already sent that the owner has not yet seen, then under a separate heading any that were routed but not sent. first=A1 origin=new: Entry P-50 (showing the outstanding decisions) says the coordinator then prints "the Decide answers that were prepared and not yet sent". The command mainly lists answers that were sent (lines 1077-1080); unsent ones are only an extra section under their own heading.
F1.3 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:501 anchor=src/superclaude/skills/ccsession-tag/session_keep.py:1089 chk=n,y,n,n family=claim-overstated fix=Add that with the `--yes` flag it deletes without asking, and that without a terminal and without that flag it deletes nothing. first=A1 origin=new: Entry P-35 (typed number before saved sessions are deleted) says "before the clean-up deletes anything it prints what will go and asks". With `--yes`, line 1089 returns go-ahead with no question.
F1.4 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:335 anchor="it shows a person two or more open decisions, options or findings to choose among, approve or rule on, whether or not the text words a question or says to wait" chk=n,n,n,y family=ruled-out-against-definition fix=Give this row an entry, and add its id to the sc-git-protocol coverage row. covers=An asking place is a step that does one of two things first=A1 origin=new: the second is putting a set of decisions to the user: `src/superclaude/skills/sc-git-protocol/refs/branch.md:36` prints a table of four cleanup commands and says "The person chooses and types the line". It was ruled out partly because "nothing waits", which the definition says does not matter.
F1.5 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:324 anchor="it shows a person two or more open decisions, options or findings to choose among, approve or rule on, whether or not the text words a question or says to wait" chk=n,n,n,y family=ruled-out-against-definition fix=Give the crash-recovery "suggested next actions" rows (SKILL.md 91 and 95, and report-template.md 71) one entry and add its id to the coverage row; recheck the other rows ruled out with the same reason. covers=whether or not the text words a question or says to wait first=A1 origin=new: `src/superclaude/skills/sc-crash-recovery/SKILL.md:91-95` prints a numbered list of next commands and says "the user decides what to fire". It was ruled out because "nothing is asked and nothing waits".
F2.1 sev=blocking trigger=B4 ac=scope at=docs/designs/decide-call-sites.md:833 anchor="the file nowhere says \"No answer needed\"" chk=n,n,n,y family=banned-phrase fix=Reword the new entry about issue summaries so it does not quote the template's phrase, for example "or a line saying that nothing is open". covers="and the file nowhere says \"No answer needed\"" first=A2 origin=fix-induced: The new entry P-68 (the decisions an issue summary leaves open) quotes "No answer needed." The plan forbids that phrase anywhere in the file (plan line 47), and the final checks repeat the ban (plan line 142).
F2.2 sev=blocking trigger=B4 ac=scope at=PKG/artifacts/places-ledger.md:104 anchor="whether or not the text words a question or says to wait" chk=n,n,n,y family=ruled-out-against-definition fix=Give the session launcher's "already running" message (`ccsession-orca` line 226) and the guide line describing it (ledger line 96) one entry, and add its id to that folder's coverage row. covers="it shows a person two or more open decisions, options or findings to choose among, approve or rule on, whether or not the text words a question or says to wait" first=A2 origin=late: The message gives the person a choice: go to the other terminal, end the stale process and start again, or use another name. It was ruled out because "no answer is read", which the plan's definition says does not matter.
F2.3 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:741 anchor=src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:86 chk=n,y,n,n family=claim-overstated fix=Say that `abandon` (give up the commit attempt) is offered whenever the check itself succeeds, and that a refused check offers no choice. first=A2 origin=late: The entry about a stopped commit step (P-59) says `abandon` is offered "always". The source says a refused check "offers nothing".
Saved-probe re-check hit locations (may be empty): docs/designs/decide-call-sites.md:461, docs/designs/decide-call-sites.md:462, docs/designs/decide-call-sites.md:463, docs/designs/decide-call-sites.md:464, docs/designs/decide-call-sites.md:465, docs/designs/decide-call-sites.md:466, docs/designs/decide-call-sites.md:467, docs/designs/decide-call-sites.md:468, docs/designs/decide-call-sites.md:469, docs/designs/decide-call-sites.md:470, docs/designs/decide-call-sites.md:471, docs/designs/decide-call-sites.md:472, docs/designs/decide-call-sites.md:473, docs/designs/decide-call-sites.md:474, docs/designs/decide-call-sites.md:475, docs/designs/decide-call-sites.md:476, docs/designs/decide-call-sites.md:477, docs/designs/decide-call-sites.md:478, docs/designs/decide-call-sites.md:479, docs/designs/decide-call-sites.md:497, docs/designs/decide-call-sites.md:507, docs/designs/decide-call-sites.md:537, docs/designs/decide-call-sites.md:567, docs/designs/decide-call-sites.md:607, docs/designs/decide-call-sites.md:617, docs/designs/decide-call-sites.md:637, docs/designs/decide-call-sites.md:647, docs/designs/decide-call-sites.md:717, docs/designs/decide-call-sites.md:727, docs/designs/decide-call-sites.md:737, docs/designs/decide-call-sites.md:767, docs/designs/decide-call-sites.md:787, docs/designs/decide-call-sites.md:789, docs/designs/decide-call-sites.md:799, docs/designs/decide-call-sites.md:809, docs/designs/decide-call-sites.md:819, docs/designs/decide-call-sites.md:829, docs/designs/decide-call-sites.md:839, docs/designs/decide-call-sites.md:849, docs/designs/decide-call-sites.md:859, docs/designs/decide-call-sites.md:869, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:96, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:98, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:104, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:106, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:326, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:335, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:365, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:393, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:394, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:395, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:396

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
