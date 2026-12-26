abaa3f3ce58fb12b41eba561c2fe1af47129e2d2
Review one task for spec compliance.

Task brief: Task 4 (id T4) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/TASK-WF-issueSummary-20261226-015542.md, lines 96 to 108; Read them (Task 4 refers to Tasks 2 and 3 of the same plan, lines 59 to 94). The AC ids T4.AC1 to T4.AC6 are the six bullets under its 'Acceptance criteria:' line (plan lines 103 to 108), in order. In the plan, './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/.
Global constraints: The section '## Constraints' of the same plan file, lines 18 to 31; Read them.
Start sha: abaa3f3ce58fb12b41eba561c2fe1af47129e2d2
Diff against the start snapshot: The saved output of 'git diff abaa3f3ce58fb12b41eba561c2fe1af47129e2d2 762489a29302b5bc05d4cda635a62e98010147d7' (start snapshot against the tree under review) for the delivery file, the ledger, the dispositions and the claims file is /tmp/ic919/diff-T4-2.txt; Read it. The touched files, under /home/coder/workspaces/worktrees/IronClaude/issue-919/ : docs/designs/decide-call-sites.md (the delivery file; this task added 19 rows to the table of '## Coverage: skill folders', 15 rows to the table at the top of '## Asking places in skills' that says where a skill holds the stop of an earlier command entry, and the entries P-73 to P-112 at the end of the file); and in /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/ : places-ledger.md (rows of the 19 folders added and given dispositions), t4-read-b01.md to t4-read-b18.md (the helpers' answers, new files, not in the diff file), t4-places.tsv, t4-dispositions.tsv, t4-claims.md (one row per sentence of the new entries with its source line). read-check.py and set-dispositions.py in the same folder are unchanged tools of Task 1. You may Read the current files at those paths. The 19 folders hold 213 tracked files (git ls-files). No tracked file changed: 'git status --short -- src/superclaude plugins' printed nothing. Codegraph context: index_state: fresh; checked_at: 2026-12-26T02:03:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-919; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-919; call codegraph only when index_state: fresh, never to widen scope; Q2b found no changed code symbol (the task adds text to one Markdown file and evidence files). After the first review one fix pass changed: the 'File and step' line of the command entries P-12, P-13, P-15, P-16, P-17, P-18, P-23, P-24, P-25, P-26, P-27 and P-28; the P-18 row of the shared-stop table; the coverage rows of sc-release-pipeline-protocol and sc-release-protocol and one paragraph under that table; the entries P-87 and P-104; the new entry P-112; ten ledger rows at the end of places-ledger.md. The family probe of that pass is /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T4/probe-1-1.md.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
index 6ba9a5912..49dd25363 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
@@ -615,3 +615,13 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/skills/sc-workflow-protocol/refs/remediation.md | 115 | helper | P-111 |
 | src/superclaude/skills/sc-workflow-protocol/refs/remediation.md | 122 | helper | P-111 |
 | src/superclaude/skills/sc-workflow-protocol/refs/remediation.md | 124 | DECISION NEEDED; helper | P-111 |
+| src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md | 60 | review r1-1 | P-18 |
+| src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md | 79 | review r1-1 | P-18 |
+| src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md | 73 | probe-1-1 | ruled out: tells the person to merge one named request and waits for the merge; no question is put and no options are shown |
+| src/superclaude/skills/sc-release-prep-protocol/SKILL.md | 107 | probe-1-1 | ruled out: a wait for a person to merge or approve a pull request on GitHub; no question is put and no options are shown |
+| src/superclaude/skills/sc-release-prep-protocol/SKILL.md | 114 | probe-1-1 | ruled out: says the owner may type another version; the skill puts no question and reports the version the script picked |
+| src/superclaude/skills/sc-release-protocol/SKILL.md | 30 | probe-1-1 | ruled out: a wait for a person to merge or approve a pull request on GitHub; no question is put and no options are shown |
+| src/superclaude/skills/sc-release-protocol/SKILL.md | 45 | probe-1-1 | P-112 |
+| src/superclaude/skills/sc-release-protocol/SKILL.md | 47 | probe-1-1 | ruled out: a wait for a person to merge or approve a pull request on GitHub; no question is put and no options are shown |
+| src/superclaude/skills/sc-release-protocol/SKILL.md | 91 | probe-1-1 | ruled out: a wait for a person to merge or approve a pull request on GitHub; no question is put and no options are shown |
+| src/superclaude/skills/sc-release-protocol/SKILL.md | 110 | probe-1-1 | ruled out: a wait for a person to merge or approve a pull request on GitHub; no question is put and no options are shown |
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-claims.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-claims.md
index 357c544c7..04b1beee0 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-claims.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-claims.md
@@ -1,4 +1,4 @@
-# Task 4: one row per sentence of entries P-73 to P-111
+# Task 4: one row per sentence of entries P-73 to P-112
 
 Kinds: a = the question or options, quoted or closely worded from the cited line; b = the trigger of the question, in the source's terms; c = a pointer to source lines; d = this list's own judgement (no new fact about the source unless a line is cited).
 
@@ -121,7 +121,7 @@ Kinds: a = the question or options, quoted or closely worded from the cited line
 | P-86 | Cost | a wrong yes starts test runs against a resource that is not there. | d |  |
 | P-86 | Decide setting | none is suitable. | d |  |
 | P-87 | Command | `/sc:reflect` (see entry P-16). | c | the file named under File and step |
-| P-87 | File and step | `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, "10.3 Drift", line 1092 (also line 1178). The same sentence is in `src/superclaude/skills/sc-reflect-protocol/refs/deviation-taxonomy.md`, line 70; `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md` holds it in lines 69 and 177. | c | the lines it names |
+| P-87 | File and step | `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, "10.3 Drift", line 1092 (also line 1178). The same sentence is in `src/superclaude/skills/sc-reflect-protocol/refs/deviation-taxonomy.md`, line 70; `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md` states the same choice in other words in lines 69 and 177. | c | the lines it names |
 | P-87 | What is asked | "Surface in report with `Authorize-or-revert decision required`. If `--remediate`, offer Tier 3 task to either (a) backfill spec to authorize, or (b) revert the drift." (line 1092). | a | SKILL.md:1092 |
 | P-87 | What is asked | The table of the reference file says: "User picks per item: (a) backfill spec to authorize, or (b) revert the drift" (`refs/remediation-handoff.md`, line 177). | a | remediation-handoff.md:177 |
 | P-87 | Kind of answer | a choice between stated options. | d |  |
@@ -262,7 +262,7 @@ Kinds: a = the question or options, quoted or closely worded from the cited line
 | P-103 | Cost | one model run before a free practice run. | d |  |
 | P-103 | Decide setting | the quick mode of issue 1140, if any. | d |  |
 | P-104 | Command | `/sc:swarm-wizard`. | c | the file named under File and step |
-| P-104 | File and step | `src/superclaude/skills/sc-swarm-wizard-protocol/templates/summary.md`, lines 21 and 22. The step is `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, the section on the summary (its heading starts "Wave 5", line 155), line 164; `src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md`, line 91, says the same. | c | the lines it names |
+| P-104 | File and step | `src/superclaude/skills/sc-swarm-wizard-protocol/templates/summary.md`, lines 21 and 22. The step is `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, the section on the summary (its heading starts "Wave 5", line 155), line 164; `src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md`, line 91, states the same offer in other words. | c | the lines it names |
 | P-104 | What is asked | the summary ends: "Want me to run that next step, or try the review again with different settings (more reviewers, a different focus, or real models)?" (`templates/summary.md`, lines 21 and 22). | a | summary.md:21-22 |
 | P-104 | Kind of answer | a choice between stated options. | d |  |
 | P-104 | Gain | Decide could say whether the findings justify the next command. | d |  |
@@ -327,3 +327,13 @@ Kinds: a = the question or options, quoted or closely worded from the cited line
 | P-111 | Gain | This is a set of open findings with evidence, as in entry P-21. | d |  |
 | P-111 | Cost | the repair rounds before it have failed, so a single-model answer is unlikely to do better. | d |  |
 | P-111 | Decide setting | the deeper runs of issue 1720. | d |  |
+| P-112 | Command | `/sc:release`, which releases a tested candidate. | c | the file named under File and step |
+| P-112 | File and step | `src/superclaude/skills/sc-release-protocol/SKILL.md`, "Stop codes", line 45. | c | the lines it names |
+| P-112 | What is asked | on the stop `NOT_ANCESTOR` the session is to say: "the release branch holds a commit staging lacks: merge it back into the development branch, promote again and test again, or take it to the owner" (line 45). | a | SKILL.md:45 |
+| P-112 | What is asked | The stop is raised when "the release tip is not an ancestor of the record commit" (the same line). | b | SKILL.md:45 |
+| P-112 | What is asked | The message puts no question; it shows the person two ways on. | d |  |
+| P-112 | Kind of answer | a choice between stated options. | d |  |
+| P-112 | Gain | small. | d |  |
+| P-112 | Gain | The message names its two ways on itself. | d |  |
+| P-112 | Cost | one model run on a stop that ends the release run. | d |  |
+| P-112 | Decide setting | the quick mode of issue 1140, if any. | d |  |
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-dispositions.tsv b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-dispositions.tsv
index 84bd483ca..fbe391ed2 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-dispositions.tsv
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-dispositions.tsv
@@ -216,3 +216,13 @@ src/superclaude/skills/sc-validate-tests-protocol/SKILL.md	456	ruled out: a line
 src/superclaude/skills/sc-workflow-protocol/refs/remediation.md	115	P-111
 src/superclaude/skills/sc-workflow-protocol/refs/remediation.md	122	P-111
 src/superclaude/skills/sc-workflow-protocol/refs/remediation.md	124	P-111
+src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md	60	P-18	review r1-1
+src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md	79	P-18	review r1-1
+src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md	73	ruled out: tells the person to merge one named request and waits for the merge; no question is put and no options are shown	probe-1-1
+src/superclaude/skills/sc-release-prep-protocol/SKILL.md	107	ruled out: a wait for a person to merge or approve a pull request on GitHub; no question is put and no options are shown	probe-1-1
+src/superclaude/skills/sc-release-prep-protocol/SKILL.md	114	ruled out: says the owner may type another version; the skill puts no question and reports the version the script picked	probe-1-1
+src/superclaude/skills/sc-release-protocol/SKILL.md	30	ruled out: a wait for a person to merge or approve a pull request on GitHub; no question is put and no options are shown	probe-1-1
+src/superclaude/skills/sc-release-protocol/SKILL.md	45	P-112	probe-1-1
+src/superclaude/skills/sc-release-protocol/SKILL.md	47	ruled out: a wait for a person to merge or approve a pull request on GitHub; no question is put and no options are shown	probe-1-1
+src/superclaude/skills/sc-release-protocol/SKILL.md	91	ruled out: a wait for a person to merge or approve a pull request on GitHub; no question is put and no options are shown	probe-1-1
+src/superclaude/skills/sc-release-protocol/SKILL.md	110	ruled out: a wait for a person to merge or approve a pull request on GitHub; no question is put and no options are shown	probe-1-1
diff --git a/docs/designs/decide-call-sites.md b/docs/designs/decide-call-sites.md
index 56400e6c8..9a9255fd3 100644
--- a/docs/designs/decide-call-sites.md
+++ b/docs/designs/decide-call-sites.md
@@ -225,7 +225,7 @@ Several command files state a stop that the skill they hand over to carries out.
 ### P-12: the approver's exact line before ClickUp items are created
 
 - Command: `/sc:iteration-clickup`, which builds the items of a planned iteration in ClickUp (the team's task board).
-- File and step: `src/superclaude/commands/iteration-clickup.md`, "Usage", line 30 (also lines 15 and 50).
+- File and step: `src/superclaude/commands/iteration-clickup.md`, "Usage", line 30 (also lines 15 and 50). The skill holds the same stop at `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md`, line 53.
 - What is asked: the run ends at a preview of every item to create, close or comment on, "which waits for the approver", and goes on only when the approver sends an exact line.
 - Kind of answer: something only the owner (here the approver) may settle.
 - Gain: a check of the preview against the approved plan could point out mismatches.
@@ -235,7 +235,7 @@ Several command files state a stop that the skill they hand over to carries out.
 ### P-13: the approval brief of an iteration plan
 
 - Command: `/sc:iteration-plan`, which plans one iteration of a team.
-- File and step: `src/superclaude/commands/iteration-plan.md`, "/sc:iteration-plan: Plan the Next Iteration", line 14 (also line 58).
+- File and step: `src/superclaude/commands/iteration-plan.md`, "/sc:iteration-plan: Plan the Next Iteration", line 14 (also line 58). The skill holds the same stop at `src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md`, line 8.
 - What is asked: the run "ends with an approval brief for the person", which shows the plan for approval, and then waits for the approver's exact approval line (`src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md`, line 8).
 - Kind of answer: something only the owner may settle.
 - Gain: the plan is already checked by a fresh reviewer, so a further recommendation adds little.
@@ -255,7 +255,7 @@ Several command files state a stop that the skill they hand over to carries out.
 ### P-15: the one clarifying question of the recommender
 
 - Command: `/sc:recommend`, which says which command or skill fits a goal.
-- File and step: `src/superclaude/commands/recommend.md`, "Behavioral Summary", line 48.
+- File and step: `src/superclaude/commands/recommend.md`, "Behavioral Summary", line 48. The skill holds the same stop at `src/superclaude/skills/sc-recommend/SKILL.md`, line 61.
 - What is asked: "If the objective stays ambiguous, it asks one question and stops."
 - Kind of answer: a matter of fact that only the person knows (what they want).
 - Gain: none. The question exists because the session cannot tell what the person means.
@@ -265,7 +265,7 @@ Several command files state a stop that the skill they hand over to carries out.
 ### P-16: offer the repair plan after an audit
 
 - Command: `/sc:reflect`, which checks a plan before work or audits finished work.
-- File and step: `src/superclaude/commands/reflect.md`, "CRITICAL BOUNDARIES", line 302.
+- File and step: `src/superclaude/commands/reflect.md`, "CRITICAL BOUNDARIES", line 302. The skill holds the same stop at `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md`, line 136.
 - What is asked: with the flag `--remediate`, after the report the run offers to have a repair plan written, as a yes or no question.
 - Kind of answer: a choice between stated options (yes or no).
 - Gain: the report already grades the findings, so Decide could say whether they justify a repair plan.
@@ -275,7 +275,7 @@ Several command files state a stop that the skill they hand over to carries out.
 ### P-17: confirm between the phases of a release split
 
 - Command: `/sc:release-split`, which studies whether a release should be cut in two.
-- File and step: `src/superclaude/commands/release-split.md`, "Options", line 55.
+- File and step: `src/superclaude/commands/release-split.md`, "Options", line 55. The skill holds the same stop at `src/superclaude/skills/sc-release-split-protocol/SKILL.md`, line 185.
 - What is asked: with `--interactive` the run pauses "for user confirmation between phases".
 - Kind of answer: a choice between stated options (continue or stop).
 - Gain: small. Each phase ends with its own result, and continuing is the usual answer.
@@ -285,7 +285,7 @@ Several command files state a stop that the skill they hand over to carries out.
 ### P-18: the owner's ruling after two failed fix rounds of a release test
 
 - Command: `/sc:release-testing`, which tests a release candidate.
-- File and step: `src/superclaude/commands/release-testing.md`, "Outputs", line 58 (also line 70).
+- File and step: `src/superclaude/commands/release-testing.md`, "Outputs", line 58 (also line 70). The skill holds the same stop at `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, line 95.
 - What is asked: "The one time the session waits on the owner": the escalation after two failed fix rounds, or a waiver that needs the owner's own words.
 - Kind of answer: something only the owner may settle.
 - Gain: a weighing of the open failures could help the owner decide faster.
@@ -335,7 +335,7 @@ Several command files state a stop that the skill they hand over to carries out.
 ### P-23: the open blocking findings after the last allowed review (stop-rule variant)
 
 - Command: `/sc:spec-panel-stoprule`.
-- File and step: `src/superclaude/commands/spec-panel-stoprule.md`, "Review Loop", line 270.
+- File and step: `src/superclaude/commands/spec-panel-stoprule.md`, "Review Loop", line 270. The skill holds the same stop at `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, line 55.
 - What is asked: the same escalation as P-21: after at most 3 fix cycles, "escalate to the user with the open blocking findings".
 - Kind of answer: a choice between options the person has to form from the findings.
 - Gain: as for P-21.
@@ -345,7 +345,7 @@ Several command files state a stop that the skill they hand over to carries out.
 ### P-24: the goal and the target of a swarm review
 
 - Command: `/sc:swarm-wizard`, a guided setup of a review by many small agents.
-- File and step: `src/superclaude/commands/swarm-wizard.md`, "Required Input", lines 28 and 29 (also line 31, for a missing target).
+- File and step: `src/superclaude/commands/swarm-wizard.md`, "Required Input", lines 28 and 29 (also line 31, for a missing target). The skill holds the same stop at `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, lines 47 to 50.
 - What is asked: what to review and why, and which file or path, when the person did not pass them: "otherwise the wizard asks".
 - Kind of answer: a matter of fact that only the person knows.
 - Gain: none. These are the person's inputs.
@@ -355,7 +355,7 @@ Several command files state a stop that the skill they hand over to carries out.
 ### P-25: stop and ask when the review choice is unclear
 
 - Command: `/sc:swarm-wizard`.
-- File and step: `src/superclaude/commands/swarm-wizard.md`, "Required Input", line 31.
+- File and step: `src/superclaude/commands/swarm-wizard.md`, "Required Input", line 31. The skill holds the same stop at `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, line 59.
 - What is asked: the wizard must stop "and ask (do not guess)" when the goal fits two kinds of review, the target that was given is too small, or a real run was asked for without its connection settings. The same line also names a missing target; that question belongs to P-24.
 - Kind of answer: a choice between stated options, or a missing fact.
 - Gain: for the choice between two kinds of review, a recommendation with a reason would help a newcomer.
@@ -365,7 +365,7 @@ Several command files state a stop that the skill they hand over to carries out.
 ### P-26: ask before launching the swarm
 
 - Command: `/sc:swarm-wizard`.
-- File and step: `src/superclaude/commands/swarm-wizard.md`, "Boundaries", line 84.
+- File and step: `src/superclaude/commands/swarm-wizard.md`, "Boundaries", line 84. The skill holds the same stop at `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, line 143.
 - What is asked: the wizard will "ask before launching" the run it has prepared.
 - Kind of answer: a choice between stated options (launch or not).
 - Gain: small. The dry run before it already shows whether the setup works.
@@ -375,7 +375,7 @@ Several command files state a stop that the skill they hand over to carries out.
 ### P-27: choose the checking level when the classifier is unsure
 
 - Command: `/sc:task`, which runs a task at one of several levels of checking.
-- File and step: `src/superclaude/commands/task.md`, "Classification (MANDATORY FIRST OUTPUT)", line 95.
+- File and step: `src/superclaude/commands/task.md`, "Classification (MANDATORY FIRST OUTPUT)", line 95. The skill holds the same stop at `src/superclaude/skills/sc-task-protocol/SKILL.md`, line 78.
 - What is asked: "If confidence <0.70, prompt user" to set the level with `--compliance [tier]`.
 - Kind of answer: a choice between stated options (the levels).
 - Gain: high. The levels and their rules are written down, the stop comes before any work, and a second reading of the task text is what is missing.
@@ -385,7 +385,7 @@ Several command files state a stop that the skill they hand over to carries out.
 ### P-28: ask for more detail before a deep diagnosis
 
 - Command: `/sc:troubleshoot`, which finds the cause of a fault.
-- File and step: `src/superclaude/commands/troubleshoot.md`, "Required Input", line 33.
+- File and step: `src/superclaude/commands/troubleshoot.md`, "Required Input", line 33. The skill holds the same stop at `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, line 59.
 - What is asked: when a deep run is asked for with a description under 10 words and no scope, the run stops and asks "the user to add detail first".
 - Kind of answer: a matter of fact that only the person knows.
 - Gain: none. The detail is in the person's head.
@@ -484,9 +484,9 @@ One row per skill folder. The second column lists every entry with a stop writte
 | `src/superclaude/skills/sc-pr-submit-protocol` | P-33, P-80 |
 | `src/superclaude/skills/sc-recommend` | P-15, P-81, P-82, P-83, P-84, P-85, P-86 |
 | `src/superclaude/skills/sc-reflect-protocol` | P-16, P-87, P-88, P-89, P-90, P-91 |
-| `src/superclaude/skills/sc-release-pipeline-protocol` | never asks the user anything |
+| `src/superclaude/skills/sc-release-pipeline-protocol` | P-18 |
 | `src/superclaude/skills/sc-release-prep-protocol` | never asks the user anything |
-| `src/superclaude/skills/sc-release-protocol` | never asks the user anything |
+| `src/superclaude/skills/sc-release-protocol` | P-112 |
 | `src/superclaude/skills/sc-release-split-protocol` | P-17, P-92, P-93, P-94, P-95 |
 | `src/superclaude/skills/sc-release-testing-protocol` | P-18, P-96, P-97, P-98, P-99, P-100 |
 | `src/superclaude/skills/sc-spec-panel-stoprule-protocol` | P-23, P-101 |
@@ -497,6 +497,8 @@ One row per skill folder. The second column lists every entry with a stop writte
 | `src/superclaude/skills/sc-validate-tests-protocol` | never asks the user anything |
 | `src/superclaude/skills/sc-workflow-protocol` | P-111 |
 
+In the three release skills (`sc-release-pipeline-protocol`, `sc-release-prep-protocol` and `sc-release-protocol`) a step that only waits for a person to merge or approve a pull request on GitHub, with no question put and no options shown, is not counted as an asking place. The places ledger rules out each such line with its reason.
+
 ## Asking places in skills
 
 Each entry is one stop and has the same fields as the entries of the command section. A stop that was already entered for a command file gets no second entry: its command entry names the skill's file as well, and the table below says where the skill holds it. Where a step has a separate form for runs with nobody present, the entry describes the run with a person. Where a source sets several conditions or exceptions, the entry points to their lines and does not repeat them.
@@ -518,7 +520,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 | P-15 | `src/superclaude/skills/sc-recommend/SKILL.md`, the section on reading the routing guide (its heading starts "Step 0"), line 61, and line 162; `src/superclaude/skills/sc-recommend/refs/surface-enumeration.md`, "Cardinality and clarification", line 99 |
 | P-16 | `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md`, "Opt-in prompt", line 136 (the prompt text runs from line 117); `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, line 391 |
 | P-17 | `src/superclaude/skills/sc-release-split-protocol/SKILL.md`, "Part 1: Discovery & Proposal", line 185, and "Part 2: Adversarial Variant Generation & Validation", line 260 |
-| P-18 | `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Reactions to a script line", lines 95 and 110, and line 145; `src/superclaude/skills/sc-release-testing-protocol/refs/run.md`, "The fix loop and its cap", line 47; `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, lines 434 and 590 |
+| P-18 | `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, "Reactions to a script line", lines 95 and 110, and line 145; `src/superclaude/skills/sc-release-testing-protocol/refs/run.md`, "The fix loop and its cap", line 47; `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, lines 434 and 590; `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md`, "Result", line 79 (also line 60): the release pipeline runs release testing itself and shows this question again |
 | P-23 | `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, "Failure table", line 55 (also line 29); the printed text is in `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, line 1483 |
 | P-24 | `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, the list of required inputs, lines 47 to 50; `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md`, lines 12 and 29 |
 | P-25 | `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, lines 59, 95, 192 and 193; `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md`, lines 24 and 40 |
@@ -1051,7 +1053,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 ### P-87: authorize or revert each change the specification did not ask for
 
 - Command: `/sc:reflect` (see entry P-16).
-- File and step: `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, "10.3 Drift", line 1092 (also line 1178). The same sentence is in `src/superclaude/skills/sc-reflect-protocol/refs/deviation-taxonomy.md`, line 70; `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md` holds it in lines 69 and 177.
+- File and step: `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, "10.3 Drift", line 1092 (also line 1178). The same sentence is in `src/superclaude/skills/sc-reflect-protocol/refs/deviation-taxonomy.md`, line 70; `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md` states the same choice in other words in lines 69 and 177.
 - What is asked: "Surface in report with `Authorize-or-revert decision required`. If `--remediate`, offer Tier 3 task to either (a) backfill spec to authorize, or (b) revert the drift." (line 1092). The table of the reference file says: "User picks per item: (a) backfill spec to authorize, or (b) revert the drift" (`refs/remediation-handoff.md`, line 177).
 - Kind of answer: a choice between stated options.
 - Gain: Decide could weigh each item against the specification.
@@ -1221,7 +1223,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 ### P-104: run the next step or review again, after a swarm run
 
 - Command: `/sc:swarm-wizard`.
-- File and step: `src/superclaude/skills/sc-swarm-wizard-protocol/templates/summary.md`, lines 21 and 22. The step is `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, the section on the summary (its heading starts "Wave 5", line 155), line 164; `src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md`, line 91, says the same.
+- File and step: `src/superclaude/skills/sc-swarm-wizard-protocol/templates/summary.md`, lines 21 and 22. The step is `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md`, the section on the summary (its heading starts "Wave 5", line 155), line 164; `src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md`, line 91, states the same offer in other words.
 - What is asked: the summary ends: "Want me to run that next step, or try the review again with different settings (more reviewers, a different focus, or real models)?" (`templates/summary.md`, lines 21 and 22).
 - Kind of answer: a choice between stated options.
 - Gain: Decide could say whether the findings justify the next command.
@@ -1297,3 +1299,13 @@ Each entry is one stop and has the same fields as the entries of the command sec
 - Gain: high. This is a set of open findings with evidence, as in entry P-21.
 - Cost: the repair rounds before it have failed, so a single-model answer is unlikely to do better.
 - Decide setting: the deeper runs of issue 1720.
+
+### P-112: a release branch that holds a commit the tested branch lacks
+
+- Command: `/sc:release`, which releases a tested candidate.
+- File and step: `src/superclaude/skills/sc-release-protocol/SKILL.md`, "Stop codes", line 45.
+- What is asked: on the stop `NOT_ANCESTOR` the session is to say: "the release branch holds a commit staging lacks: merge it back into the development branch, promote again and test again, or take it to the owner" (line 45). The stop is raised when "the release tip is not an ancestor of the record commit" (the same line). The message puts no question; it shows the person two ways on.
+- Kind of answer: a choice between stated options.
+- Gain: small. The message names its two ways on itself.
+- Cost: one model run on a stop that ends the release run.
+- Decide setting: the quick mode of issue 1140, if any.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:502 anchor=docs/designs/decide-call-sites.md:228 anchor="one entry naming both files where a place is the same stop as an earlier entry" chk=n,y,n,y family=same-stop-both-files fix=add the skill file to the "File and step" line of P-12, P-15, P-16, P-17, P-18, P-23, P-24, P-25, P-26, P-27 and P-28, as P-1 to P-11 already do first=A1 origin=new: the section says of an already entered stop that "its command entry names the skill's file as well". For these 11 entries, whose table rows Task 4 added under that sentence, the command entry names no skill file (line 228, for P-12, names only `commands/iteration-clickup.md`).
F1.2 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:487 anchor=src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:79 chk=n,y,n,n family=coverage-never-asks fix=give the `sc-release-pipeline-protocol` row the id P-18 (the same stop, shown again by the pipeline), add its file to that entry and add a ledger row first=A1 origin=new: the row says "never asks the user anything", but the skill runs release testing in the same session and its result step says "Keep testing's decision question last on escalation" (line 62 also says "Preserve its escalation for the person"). So the pipeline does put that question to the person. The helper answered "none" for the file (`artifacts/t4-read-b12.md`), so there is no ledger row and the wording of T4.AC3 is still met.
F1.3 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:1054 anchor=src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md:69 chk=n,y,n,n family=citation-same-sentence fix=say that lines 69 and 177 state the same choice in other words first=A1 origin=new: P-87 says the same sentence is in `deviation-taxonomy.md` line 70, and that `remediation-handoff.md` "holds it in lines 69 and 177". Line 70 does hold it. Line 69 reads "Drift items need a per-item backfill-or-revert decision" and line 177 is a table row, so neither holds that sentence.
Saved-probe re-check hit locations (may be empty): docs/designs/decide-call-sites.md:111, docs/designs/decide-call-sites.md:225, docs/designs/decide-call-sites.md:235, docs/designs/decide-call-sites.md:255, docs/designs/decide-call-sites.md:265, docs/designs/decide-call-sites.md:275, docs/designs/decide-call-sites.md:285, docs/designs/decide-call-sites.md:335, docs/designs/decide-call-sites.md:345, docs/designs/decide-call-sites.md:355, docs/designs/decide-call-sites.md:365, docs/designs/decide-call-sites.md:375, docs/designs/decide-call-sites.md:385, docs/designs/decide-call-sites.md:487, docs/designs/decide-call-sites.md:488, docs/designs/decide-call-sites.md:489, docs/designs/decide-call-sites.md:494, docs/designs/decide-call-sites.md:497, docs/designs/decide-call-sites.md:500, docs/designs/decide-call-sites.md:504, docs/designs/decide-call-sites.md:523, docs/designs/decide-call-sites.md:1053, docs/designs/decide-call-sites.md:1223, docs/designs/decide-call-sites.md:1303, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:618, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:619, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:620, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:621, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:622, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:623, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:624, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:625, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:626, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:627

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
