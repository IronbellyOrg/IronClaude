abaa3f3ce58fb12b41eba561c2fe1af47129e2d2
Review one task for spec compliance.

Task brief: Task 4 (id T4) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/TASK-WF-issueSummary-20261226-015542.md, lines 96 to 108; Read them (Task 4 refers to Tasks 2 and 3 of the same plan, lines 59 to 94). The AC ids T4.AC1 to T4.AC6 are the six bullets under its 'Acceptance criteria:' line (plan lines 103 to 108), in order. In the plan, './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/.
Global constraints: The section '## Constraints' of the same plan file, lines 18 to 31; Read them.
Start sha: abaa3f3ce58fb12b41eba561c2fe1af47129e2d2
Diff against the start snapshot: The saved output of 'git diff abaa3f3ce58fb12b41eba561c2fe1af47129e2d2 57c8b657d7a66d1dee8e646205d8e60eb79487a0' (start snapshot against the tree under review) for the delivery file, the ledger, the dispositions and the claims file is /tmp/ic919/diff-T4-3b.txt; Read it. The touched files, under /home/coder/workspaces/worktrees/IronClaude/issue-919/ : docs/designs/decide-call-sites.md (the delivery file; this task added 19 rows to the table of '## Coverage: skill folders', 15 rows to the table at the top of '## Asking places in skills' that says where a skill holds the stop of an earlier command entry, and the entries P-73 to P-125 at the end of the file); and in /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/ : places-ledger.md (rows of the 19 folders added and given dispositions), t4-read-b01.md to t4-read-b18.md (the helpers' answers, new files, not in the diff file), t4-places.tsv, t4-dispositions.tsv, t4-dispositions-r3.tsv (the ledger changes of this attempt, new rows found by a full read of the three release skills), t4-claims.md (one row per sentence of the new entries with its source line). read-check.py and set-dispositions.py in the same folder are unchanged tools of Task 1. You may Read the current files at those paths. The 19 folders hold 213 tracked files (git ls-files). No tracked file changed: 'git status --short -- src/superclaude plugins' printed nothing. Codegraph context: index_state: fresh; checked_at: 2026-12-26T02:03:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-919; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-919; call codegraph only when index_state: fresh, never to widen scope; Q2b found no changed code symbol (the task adds text to one Markdown file and evidence files). This is the third attempt: the delivery file was rebuilt from the task's start. It also changed, in the command table of '## Coverage: command files', the rows of release-prep.md and sweep.md and one sentence of that table's introduction; the 'File and step' line of the command entries P-12, P-13, P-15, P-16, P-17, P-18, P-23, P-24, P-25, P-26, P-27 and P-28; and it added one paragraph under the skill coverage table. After the third review a local repair changed the 'File and step' line of entry P-29, the 'File and step' and 'What is asked' lines of entry P-118, the pr-submit rows of both coverage tables and the last sentence of the command table's introduction, and added entry P-125 and six ledger rows (found by 'review r3-1' or 'probe-3-1').
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
index 1280c2750..dbace2da7 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
@@ -662,3 +662,9 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/commands/sweep.md | 20 | full read, attempt 3 | P-123 |
 | src/superclaude/skills/sc-sweep-protocol/SKILL.md | 66 | full read, attempt 3 | P-123 |
 | src/superclaude/skills/sc-validate-tests-protocol/SKILL.md | 437 | full read, attempt 3 | P-124 |
+| src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md | 53 | review r3-1 | P-118 |
+| src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md | 91 | probe-3-1 | P-118 |
+| src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md | 306 | probe-3-1 | P-118 |
+| src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md | 109 | review r3-1 | P-125 |
+| src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md | 248 | probe-3-1 | P-125 |
+| src/superclaude/commands/pr-submit.md | 81 | probe-3-1 | P-125 |
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-claims.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-claims.md
index 8e68e665a..6b808f3c5 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-claims.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-claims.md
@@ -1,4 +1,4 @@
-# Task 4: one row per sentence of entries P-73 to P-124
+# Task 4: one row per sentence of entries P-73 to P-125
 
 Kinds: a = the question or options, quoted or closely worded from the cited line; b = the trigger of the question, in the source's terms; c = a pointer to source lines; d = this list's own judgement (no new fact about the source unless a line is cited).
 
@@ -384,9 +384,10 @@ Kinds: a = the question or options, quoted or closely worded from the cited line
 | P-117 | Cost | the version stays the owner's choice, so an answer can only be advice. | d |  |
 | P-117 | Decide setting | the basic setting, as advice only. | d |  |
 | P-118 | Command | `/sc:pr-submit` (see entry P-33). | c | entry P-33 |
-| P-118 | File and step | `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`, "12. Halt reasons and messages", lines 301 to 326 (also line 194). The error table of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` has one of them in line 440. | c | the lines it names |
+| P-118 | File and step | `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`, "12. Halt reasons and messages", lines 301 to 326 (also line 194), and "4. Tier 3 HALT message (FR-10, R-210, R-212, J-13)", line 53 (also line 91). The error table of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` has one of them in line 440. | c | the lines it names |
 | P-118 | What is asked | the halt messages name ways on for the operator: "Finish or abort it yourself, then re-run" (line 305); "Re-run with a higher cap or resolve it yourself" (line 308); "commit it yourself after fixing the cause, or abort it" (line 316); "a local merge commit is named so the operator can push or drop it" (line 326). | a | conflict-mechanical.md:305,308,316,326 |
 | P-118 | What is asked | Lines 301, 312, 320 and 325 hold further messages of this form; when each message is printed is in lines 299 to 326 and is not repeated here. | c | conflict-mechanical.md:301-326 |
+| P-118 | What is asked | The message of the halt for a conflict that the run does not resolve says that the merge "needs a human decision" and that "Nothing was changed and nothing was pushed." (line 53); how to continue by hand is in line 53 and is not repeated here, line 306 points to this message and line 91 uses it again for the halt of the lock check. | a | conflict-mechanical.md:53,91,306 |
 | P-118 | What is asked | None of them puts a question. | d |  |
 | P-118 | Kind of answer | a choice between stated options. | d |  |
 | P-118 | Gain | Decide could read the state of the merge. | d |  |
@@ -445,3 +446,12 @@ Kinds: a = the question or options, quoted or closely worded from the cited line
 | P-124 | Gain | Decide could weigh the two places to change against the failed tests. | d |  |
 | P-124 | Cost | one model run per failed test run. | d |  |
 | P-124 | Decide setting | the basic setting. | d |  |
+| P-125 | Command | `/sc:pr-submit` (see entry P-33). | c | entry P-33 |
+| P-125 | File and step | `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`, "5. The merge cycle", step 8, line 109 (also line 248). The command file names the same stop at `src/superclaude/commands/pr-submit.md`, "Merge-conflict handling", line 81. | c | the lines it names |
+| P-125 | What is asked | at step 8 a run of level L2 stops and prints: "The merge of `origin/<base>`@<base_sha> is resolved and validated but not committed. Review it, then run `git commit` yourself and push; or `git merge --abort`." (line 109). | a | conflict-mechanical.md:109 |
+| P-125 | What is asked | The command file says of the same result: "review and finish it yourself, or abort it" (line 81). | a | pr-submit.md:81 |
+| P-125 | What is asked | The text puts no question; it names two ways on. | d |  |
+| P-125 | Kind of answer | a choice between stated options. | d |  |
+| P-125 | Gain | Decide could read the resolved merge and its validation result. | d |  |
+| P-125 | Cost | a wrong abort loses a resolved merge, so the act stays with the person. | d |  |
+| P-125 | Decide setting | the basic setting, as advice only. | d |  |
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-dispositions-r3.tsv b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-dispositions-r3.tsv
index 48b881cef..555c6d96e 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-dispositions-r3.tsv
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-dispositions-r3.tsv
@@ -44,3 +44,9 @@ src/superclaude/commands/sweep.md	20	P-123	full read, attempt 3
 src/superclaude/skills/sc-sweep-protocol/SKILL.md	66	P-123	full read, attempt 3
 src/superclaude/skills/sc-validate-tests-protocol/SKILL.md	437	P-124	full read, attempt 3
 src/superclaude/skills/sc-validate-tests-protocol/SKILL.md	456	ruled out: a line of the list of things the skill will not do; it puts no question, and the next steps after a failed run are entry P-124 (line 437)	full read, attempt 3
+src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md	53	P-118	review r3-1
+src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md	91	P-118	probe-3-1
+src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md	306	P-118	probe-3-1
+src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md	109	P-125	review r3-1
+src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md	248	P-125	probe-3-1
+src/superclaude/commands/pr-submit.md	81	P-125	probe-3-1
diff --git a/docs/designs/decide-call-sites.md b/docs/designs/decide-call-sites.md
index 70cdaf289..9e360aea6 100644
--- a/docs/designs/decide-call-sites.md
+++ b/docs/designs/decide-call-sites.md
@@ -53,7 +53,7 @@ The rule that says which questions a Decide answer may be sent for is in `src/su
 
 ## Coverage: command files
 
-One row per command file. "Asks itself" lists the entries of the next section that belong to the command; each entry names the file and line where its question is written. "Hands over to" names the skill folder the command file activates; the asking places of the skills are listed in their own section. A command file that hands over to a skill can still have entries of its own. Entries P-114 and P-123 stand in the section on skills and are listed here as well, because the command file holds the same words.
+One row per command file. "Asks itself" lists the entries of the next section that belong to the command; each entry names the file and line where its question is written. "Hands over to" names the skill folder the command file activates; the asking places of the skills are listed in their own section. A command file that hands over to a skill can still have entries of its own. Entries P-114, P-123 and P-125 stand in the section on skills and are listed here as well, because the command file names the same stop.
 
 | Command file | Asks itself | Hands over to |
 |---|---|---|
@@ -84,7 +84,7 @@ One row per command file. "Asks itself" lists the entries of the next section th
 | `src/superclaude/commands/iteration-plan.md` | P-13, P-14 | `src/superclaude/skills/sc-iteration-plan-protocol` |
 | `src/superclaude/commands/pm.md` | never asks the user anything | `src/superclaude/skills/sc-pm-protocol` |
 | `src/superclaude/commands/post-release.md` | never asks the user anything | `src/superclaude/skills/sc-post-release-protocol` |
-| `src/superclaude/commands/pr-submit.md` | P-33 | `src/superclaude/skills/sc-pr-submit-protocol` |
+| `src/superclaude/commands/pr-submit.md` | P-33, P-125 | `src/superclaude/skills/sc-pr-submit-protocol` |
 | `src/superclaude/commands/recommend.md` | P-15 | `src/superclaude/skills/sc-recommend` |
 | `src/superclaude/commands/reflect.md` | P-16 | `src/superclaude/skills/sc-reflect-protocol` |
 | `src/superclaude/commands/release-pipeline.md` | never asks the user anything | `src/superclaude/skills/sc-release-pipeline-protocol` |
@@ -395,7 +395,7 @@ Several command files state a stop that the skill they hand over to carries out.
 ### P-29: offer the repair chain after a diagnosis
 
 - Command: `/sc:troubleshoot`.
-- File and step: `src/superclaude/commands/troubleshoot.md`, "CRITICAL BOUNDARIES", line 214 (also lines 54, 71, 79, 192 and 209). The skill of `/sc:issue` names this step, with its offer, in the default chains it suggests for a bug (`src/superclaude/skills/sc-issue-protocol/refs/chains.md`, lines 14 to 16; line 7 says the final pick is made elsewhere).
+- File and step: `src/superclaude/commands/troubleshoot.md`, "CRITICAL BOUNDARIES", line 214 (also lines 54, 71, 79, 192 and 209). The skill of `/sc:issue` names this step, with its offer, in the default chains it suggests for a bug (`src/superclaude/skills/sc-issue-protocol/refs/chains.md`, lines 14 to 16; line 7 says the final pick is made elsewhere). The skill holds the same stop at `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, line 588.
 - What is asked: with the flag `--fix`, after the report the run offers to have a repair plan written; line 209 says in capitals that fixes need the flag and the user's explicit confirmation.
 - Kind of answer: a choice between stated options (yes or no).
 - Gain: the report states its confidence in the cause, so Decide could say whether it is strong enough to plan a repair.
@@ -481,7 +481,7 @@ One row per skill folder. The second column lists every entry with a stop writte
 | `src/superclaude/skills/sc-iteration-plan-protocol` | P-13, P-14 |
 | `src/superclaude/skills/sc-pm-protocol` | P-75 |
 | `src/superclaude/skills/sc-post-release-protocol` | P-76, P-77, P-78, P-79 |
-| `src/superclaude/skills/sc-pr-submit-protocol` | P-33, P-80, P-118, P-119, P-122 |
+| `src/superclaude/skills/sc-pr-submit-protocol` | P-33, P-80, P-118, P-119, P-122, P-125 |
 | `src/superclaude/skills/sc-recommend` | P-15, P-81, P-82, P-83, P-84, P-85, P-86 |
 | `src/superclaude/skills/sc-reflect-protocol` | P-16, P-87, P-88, P-89, P-90, P-91 |
 | `src/superclaude/skills/sc-release-pipeline-protocol` | P-18 |
@@ -1363,8 +1363,8 @@ Each entry is one stop and has the same fields as the entries of the command sec
 ### P-118: the ways on when the conflict handling of a pull request halts
 
 - Command: `/sc:pr-submit` (see entry P-33).
-- File and step: `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`, "12. Halt reasons and messages", lines 301 to 326 (also line 194). The error table of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` has one of them in line 440.
-- What is asked: the halt messages name ways on for the operator: "Finish or abort it yourself, then re-run" (line 305); "Re-run with a higher cap or resolve it yourself" (line 308); "commit it yourself after fixing the cause, or abort it" (line 316); "a local merge commit is named so the operator can push or drop it" (line 326). Lines 301, 312, 320 and 325 hold further messages of this form; when each message is printed is in lines 299 to 326 and is not repeated here. None of them puts a question.
+- File and step: `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`, "12. Halt reasons and messages", lines 301 to 326 (also line 194), and "4. Tier 3 HALT message (FR-10, R-210, R-212, J-13)", line 53 (also line 91). The error table of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` has one of them in line 440.
+- What is asked: the halt messages name ways on for the operator: "Finish or abort it yourself, then re-run" (line 305); "Re-run with a higher cap or resolve it yourself" (line 308); "commit it yourself after fixing the cause, or abort it" (line 316); "a local merge commit is named so the operator can push or drop it" (line 326). Lines 301, 312, 320 and 325 hold further messages of this form; when each message is printed is in lines 299 to 326 and is not repeated here. The message of the halt for a conflict that the run does not resolve says that the merge "needs a human decision" and that "Nothing was changed and nothing was pushed." (line 53); how to continue by hand is in line 53 and is not repeated here, line 306 points to this message and line 91 uses it again for the halt of the lock check. None of them puts a question.
 - Kind of answer: a choice between stated options.
 - Gain: Decide could read the state of the merge.
 - Cost: a wrong abort or drop loses a resolved merge, so the act stays with the person.
@@ -1429,3 +1429,13 @@ Each entry is one stop and has the same fields as the entries of the command sec
 - Gain: Decide could weigh the two places to change against the failed tests.
 - Cost: one model run per failed test run.
 - Decide setting: the basic setting.
+
+### P-125: finish or abort a resolved merge that a pull request run left uncommitted
+
+- Command: `/sc:pr-submit` (see entry P-33).
+- File and step: `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`, "5. The merge cycle", step 8, line 109 (also line 248). The command file names the same stop at `src/superclaude/commands/pr-submit.md`, "Merge-conflict handling", line 81.
+- What is asked: at step 8 a run of level L2 stops and prints: "The merge of `origin/<base>`@<base_sha> is resolved and validated but not committed. Review it, then run `git commit` yourself and push; or `git merge --abort`." (line 109). The command file says of the same result: "review and finish it yourself, or abort it" (line 81). The text puts no question; it names two ways on.
+- Kind of answer: a choice between stated options.
+- Gain: Decide could read the resolved merge and its validation result.
+- Cost: a wrong abort loses a resolved merge, so the act stays with the person.
+- Decide setting: the basic setting, as advice only.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:502 anchor=docs/designs/decide-call-sites.md:228 anchor="one entry naming both files where a place is the same stop as an earlier entry" chk=n,y,n,y family=same-stop-both-files fix=add the skill file to the "File and step" line of P-12, P-15, P-16, P-17, P-18, P-23, P-24, P-25, P-26, P-27 and P-28, as P-1 to P-11 already do first=A1 origin=new: the section says of an already entered stop that "its command entry names the skill's file as well". For these 11 entries, whose table rows Task 4 added under that sentence, the command entry names no skill file (line 228, for P-12, names only `commands/iteration-clickup.md`).
F1.2 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:487 anchor=src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:79 chk=n,y,n,n family=coverage-never-asks fix=give the `sc-release-pipeline-protocol` row the id P-18 (the same stop, shown again by the pipeline), add its file to that entry and add a ledger row first=A1 origin=new: the row says "never asks the user anything", but the skill runs release testing in the same session and its result step says "Keep testing's decision question last on escalation" (line 62 also says "Preserve its escalation for the person"). So the pipeline does put that question to the person. The helper answered "none" for the file (`artifacts/t4-read-b12.md`), so there is no ledger row and the wording of T4.AC3 is still met.
F1.3 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:1054 anchor=src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md:69 chk=n,y,n,n family=citation-same-sentence fix=say that lines 69 and 177 state the same choice in other words first=A1 origin=new: P-87 says the same sentence is in `deviation-taxonomy.md` line 70, and that `remediation-handoff.md` "holds it in lines 69 and 177". Line 70 does hold it. Line 69 reads "Drift items need a per-item backfill-or-revert decision" and line 177 is a table row, so neither holds that sentence.
F2.1 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:626 anchor=src/superclaude/skills/sc-release-protocol/SKILL.md:91 chk=n,y,n,n family=disposition-reason fix=give line 91 an entry (or a true reason for ruling it out), and add a row for line 93, which is the real wait for a hand merge first=A2 origin=fix-induced: The row for line 91 says it is a wait for a person to merge or approve a pull request, with "no options are shown". Both are false. Line 91 is about a temporary checkout that failed, and it shows the owner two ways on ("switch the project folder to another branch, or remove a checkout someone else made"). That is the same form as the stops entered as P-98 and P-112.
F2.2 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:500 anchor=src/superclaude/skills/sc-release-protocol/SKILL.md:32 chk=n,y,n,n family=ledger-completeness-claim fix=add the missing rows, or delete the sentence "The places ledger rules out each such line with its reason." first=A2 origin=fix-induced: The sentence is false. These waits for a merge have no ledger row: `sc-release-protocol/SKILL.md` lines 32 and 93, `sc-release-prep-protocol/SKILL.md` line 67, and `sc-release-pipeline-protocol/SKILL.md` line 52.
F2.3 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:488 anchor=src/superclaude/skills/sc-release-prep-protocol/SKILL.md:94 chk=n,y,n,n family=coverage-never-asks fix=give the stop `E-DOCS-COMMIT` (the documentation commit failed) an entry and a ledger row, or rule it out with a reason that also fits P-74, P-98 and P-112 first=A2 origin=late: The coverage row says the release-prep skill "never asks the user anything". This stop's printed next step shows the person two ways on ("fix what the hook names and commit them ..., or run `/sc:release-prep X.Y.Z` again"). The list counts such two-way stop messages as asking places elsewhere; applying that rule here is my reading.
F3.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:398 anchor=docs/designs/decide-call-sites.md:398 anchor="one entry naming both files where a place is the same stop as an earlier entry" chk=n,y,n,y family=same-stop-both-files fix=add `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, line 588, to the "File and step" line of P-29 first=A3 origin=late: line 504 says of an already entered stop that "its command entry names the skill's file as well" and line 530 says the troubleshoot skill holds P-29, but the P-29 entry (lines 395 to 403) names only `commands/troubleshoot.md` and the issue skill's `chains.md`, never a file of the troubleshoot skill. P-29 was not among the entries F1.1 listed; those are all fixed.
F3.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:109 anchor="one entry per stop not ruled out" chk=n,n,n,y family=missed-stop fix=add ledger rows for lines 109 and 53 and give each an entry id (P-118 or a new entry) or a true reason for ruling it out first=A3 origin=late: line 109 stops a level 2 run and prints "Review it, then run `git commit` yourself and push; or `git merge --abort`", two ways on shown to a person, the same form the file enters as P-118 and P-119; line 53 is the message for a conflict that halts the run, which says the merge "needs a human decision" and shows both sides per file (the table row at line 306 only points to it). Neither line has a ledger row or is named by any entry; P-118 cites only line 194 and lines 299 to 326. The helper answer (`artifacts/t4-read-b08.md`, lines 49 to 53) listed only line 45.
Saved-probe re-check hit locations (may be empty): docs/designs/decide-call-sites.md:56, docs/designs/decide-call-sites.md:87, docs/designs/decide-call-sites.md:395, docs/designs/decide-call-sites.md:484, docs/designs/decide-call-sites.md:516, docs/designs/decide-call-sites.md:530, docs/designs/decide-call-sites.md:1363, docs/designs/decide-call-sites.md:1433, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:665, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:666, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:667, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:668, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:669, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:670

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
