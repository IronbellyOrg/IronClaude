8b458e682618ba08c01a0110cb05a305a60cf1cc
Review one task for spec compliance.

Task brief: 
## Task 4: Run the walk once

Depends on: Task 1, Task 3

Run the walk on `.dev/tasks/done/` of this branch. Leave out the packages `TASK-WF-plan01SessionRea-20261226-145800`, `TASK-WF-exploreRecorderG-20261227-070122`, `TASK-WF-ruleCheck-20261227-080425` and this package (all work of issue 1666), and the three sessions of the exploration. Write `./artifacts/walk.md` from `walk.json`: the branch commit, the accepted 12 with session ids and main-file hashes, every rejected package with its reason word, and what was left out. If fewer than 12 are accepted, stop and report; Task 5 is not run.

Acceptance criteria:
- `./artifacts/walk.md` lists 12 accepted packages newest first, and each rejected one with a reason, or states the count and that the work stopped.
- No file under the private folder is in git.
Global constraints: 
## Constraints

- Work only in `.dev/eval-workspaces/exp-cost-recording/` and in this package. Change nothing under `src/`, `plugins/`, `.claude/` or `.dev/issues/`.
- The files frozen by pull request 1985 are not changed: `expcost/sessions.py`, `expcost/record.py`, `expcost/recorderrule.py`, `expcost/savedsum.py`, their two tests and the pass rule. A fault found in one of them stops the work before the freeze and is reported.
- Saved session files are read where they are and copied only under `~/.local/share/exp-cost-recording/recorder-12/` (folder mode 700). Keep no message text and no command text; no session file or copy of one enters the repository.
- No paid model call.
- The walk and its output never compare a session's token sums with its running total. Nothing is scored before the freeze.
- After scoring has started there is no second freeze, no second score, no swap of a package and no change to the rule or the code; a FAIL or a crash is reported as it is.
Start sha: 8b458e682618ba08c01a0110cb05a305a60cf1cc
Diff against the start snapshot: 

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/walk.md
# The walk over the finished packages (issue 1666, part 02)

## In plain words

Background: these are the 12 newest finished packages that passed the walk's checks, chosen without looking at any gap. Newer packages set aside as `recent` were set aside before their records were checked, so some may be complete.
What each answer does: No answer needed.
Risks: 11 of the 12 have `issueSummary` in their name, so they are not a mix of kinds of work.

Branch commit walked: `1922d6bf2b9eeff9029720901c9b20ad7eb68df0` (`.dev/tasks/done/`). Project-folder name filter used to find sessions: `IronClaude`.

## The 12 accepted packages, newest first

| Package | Session | sha256 of the copied main file | Copied files |
|---|---|---|---|
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | d8189805a7de6f41456f35fb62da088f05d84032db6725c39dea1f1bb04b42d8 | 31 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | 365a18976995efd4b827b62331d07b320dfba3d2e74a69b7d56f77f0f8d6ebd8 | 37 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | 008e20bca381d23d4f60876fb0f4f834f296527a2e16e87662b58167dbf68955 | 62 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | 4bedfd4bd3a060c53d48a8a05a77b6a385805ead66e0247b4a5b5e5e473cc40f | 42 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | f7369f2a142530b6fcc3fc2dd1d606c9ceda4ea7221b28be066e81b513a02ad8 | 36 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | dc549e8d40e86a4955e272584efee19cdd3f4729111b3204ef31df571a929257 | 76 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | 1f4b14841236c65b2f67830821601fe3159b97dfc59502126d8c5d98fc3b4d24 | 122 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | a8ed5771ac39ed374da7e472dd9dc4adba1306091a86752c7024f026d9538391 | 50 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | a2c121c12ce80a5e95bf0e734fab85d68620c9095a6d2674bdf4712df93de975 | 38 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | 42b441cd0d3de5f3e90a226b35e712bf1e2ff19300e890a7d75956e691815967 | 36 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | f6d2cb64e11d54531bfa8819a387b76bfde385d3c52ece2e3689b30bbbe07282 | 86 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | 94072e596b97482ce68d3748657dcb134251c7f795892dbac10fee458fc6d8c1 | 160 |

## Rejected before the 12th was found: 63

By reason: no-session 4, recent 41, unmatched-record 18.

`recent` means a session that wrote the package's task record, or one of its helper files, was itself written in the last hour. Checked after the walk for three of the 41 (`plan02SafeSettin`, `issueSummary-20261227-080645`, `part05Source-20261227-062808`): each has one writer, a worker session of another issue (1766, 1790, 1670) written minutes before the check ([t4-recent-check.md](t4-recent-check.md): names and ages only). The other 38 were not checked.

| Package | Reason |
|---|---|
| TASK-WF-issueSummary-20261227-080645 | recent |
| TASK-WF-part03Request-20261227-065650 | recent |
| TASK-WF-narrowStandingOr-20261227-065011 | recent |
| TASK-WF-issueSummary-20261227-064403 | no-session |
| TASK-WF-part05Source-20261227-062808 | recent |
| TASK-WF-issue1667Judge-20261227-061128 | no-session |
| TASK-WF-part11PlanSource-20261227-053922 | recent |
| TASK-WF-mergedRequiremen-20261227-044158 | recent |
| TASK-WF-issue1673Part03C-20261227-042706 | recent |
| TASK-WF-issue1937HttpsGi-20261227-021937 | recent |
| TASK-WF-part02Request-20261227-013734 | recent |
| TASK-WF-part3Of8OfIssue-20261227-011934 | recent |
| TASK-WF-part13Source-20261227-005919 | recent |
| TASK-WF-part09Source-20261227-005639 | recent |
| TASK-WF-issueSummary-20261226-234254 | unmatched-record |
| TASK-WF-canaryProbeOfCan-20261226-234156 | recent |
| TASK-WF-part01RemainderS-20261226-231404 | recent |
| TASK-WF-amendTheFrozenPl-20261226-223033 | recent |
| TASK-WF-plan06ScanGitHar-20261226-220906 | unmatched-record |
| TASK-WF-issue1947-20261226-214918 | recent |
| TASK-WF-part10Source-20261226-214448 | recent |
| TASK-WF-issue1944OfIronb-20261226-213827 | recent |
| TASK-WF-plan02StopGuardN-20261226-202000 | recent |
| TASK-WF-planSource0506-20261226-194909 | recent |
| TASK-WF-part12Source-20261226-180703 | recent |
| TASK-WF-plan01RunnerRege-20261226-151411 | recent |
| TASK-WF-plan03GuardTextG-20261226-120816 | recent |
| TASK-WF-buildPart04OfThe-20261226-120737 | recent |
| TASK-WF-part05Source-20261226-113658 | recent |
| TASK-WF-issue1674Parts03-20261226-113222 | recent |
| TASK-WF-part06Source-20261226-093534 | no-session |
| TASK-WF-plan06CommandTes-20261226-091404 | unmatched-record |
| TASK-WF-plan1873CRequest-20261226-071349 | recent |
| TASK-WF-plan07SmallGuard-20261226-063300 | recent |
| TASK-WF-plan05GatewayHel-20261226-051104 | unmatched-record |
| TASK-WF-buildPart03OfThe-20261226-044505 | recent |
| TASK-WF-issue1765Part05S-20261226-042249 | unmatched-record |
| TASK-WF-plan05FailureRea-20261226-030233 | unmatched-record |
| TASK-WF-issueSummaryR2-20261226-024103 | unmatched-record |
| TASK-WF-issueSummary-20261226-020517 | unmatched-record |
| TASK-WF-issueSummary-20261226-015542 | unmatched-record |
| TASK-WF-issue1793Deliver-20261226-010113 | unmatched-record |
| TASK-WF-plan08JobIdentit-20261226-005536 | recent |
| TASK-WF-plan1873BRequest-20261226-004357 | recent |
| TASK-WF-plan06UpdateList-20261226-003848 | recent |
| TASK-WF-issue1673Part02O-20261226-003555 | recent |
| TASK-WF-remediationSourc-20261225-233905 | unmatched-record |
| TASK-WF-plan04CrashRecov-20261225-213615 | unmatched-record |
| TASK-WF-buildSubIssue188-20261225-213306 | recent |
| TASK-WF-plan01NoFalsePas-20261225-213209 | unmatched-record |
| TASK-WF-subIssue1864Part-20261225-211307 | recent |
| TASK-WF-subIssue1813OfIs-20261225-211119 | unmatched-record |
| TASK-WF-plan07SmallScrip-20261225-201527 | recent |
| TASK-WF-plan03PinnedPlug-20261225-195735 | no-session |
| TASK-WF-deliverable2OfIs-20261225-194420 | unmatched-record |
| TASK-WF-plan07SpeedBudge-20261225-192537 | unmatched-record |
| TASK-WF-plan1873ARequest-20261225-181509 | recent |
| TASK-WF-plan03InstallerS-20261225-163140 | unmatched-record |
| TASK-WF-buildSubIssue188-20261225-162822 | recent |
| TASK-WF-subIssue1863Part-20261225-160535 | recent |
| TASK-WF-subIssue1855Part-20261225-155530 | recent |
| TASK-WF-plan04UniqueIdsJ-20261225-155325 | unmatched-record |
| TASK-WF-plan02SafeSettin-20261225-151201 | recent |

## Left out on purpose

`NO` for this package (`recorderWalk`) means it is not in `.dev/tasks/done/` (it is still being worked in `to-do/`), so it was never a candidate.

| Name or session id | Matched |
|---|---|
| package TASK-WF-exploreRecorderG-20261227-070122 | yes |
| package TASK-WF-plan01SessionRea-20261226-145800 | yes |
| package TASK-WF-recorderWalk-20261227-103651 | NO |
| package TASK-WF-ruleCheck-20261227-080425 | yes |
| session 33970e3d-5db9-4f0d-8c8f-839fea6f16d9 | yes |
| session 34b1a79e-ad16-48d6-8cf3-6a1ea441fdb4 | yes |
| session 490ea005-9034-453d-84fb-c6c4b633cade | yes |

The private folder `~/.local/share/exp-cost-recording/recorder-12/` is outside the repository. No file in the git index has the same content as any file in it, and none is named `walk.json` or after an accepted session id ([t4-private-check.md](t4-private-check.md)).

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/t4-recent-check.md
argv: bash /tmp/recent-check.sh
exit code: 0
result: pass
complete: yes
summary: kind=command kept=9 of=9 truncated=no
raw: .dev/evidence/TASK-WF-recorderWalk-20261227-103651/t4-recent-check-20261227T125932Z-a1691342.log sha256=a16913423f8aef90eb8fddb1807de4af6067cca5b85da1a9b3c974cbda23fa34 bytes=487 lines=9 redactions=0
@@ raw 1-9 sha256=a16913423f8aef90eb8fddb1807de4af6067cca5b85da1a9b3c974cbda23fa34
== TASK-WF-plan02SafeSettin-20261225-151201
writer orktrees-IronClaude-issue-1766 9b74d46e-2b90-4ed9-b02b-b11d4678ea2f minutes_since_written=7
mentioning sessions 5
== TASK-WF-issueSummary-20261227-080645
writer orktrees-IronClaude-issue-1790 25198d35-6a2a-4164-ab17-2b48f8f4d326 minutes_since_written=0
mentioning sessions 2
== TASK-WF-part05Source-20261227-062808
writer orktrees-IronClaude-issue-1670 7e5deb0e-aab6-4422-b06a-6bd7ea3bcaa6 minutes_since_written=2
mentioning sessions 2

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/t4-private-check.md
argv: uv run --no-project python /tmp/private-check.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=3 of=3 truncated=no
raw: .dev/evidence/TASK-WF-recorderWalk-20261227-103651/t4-private-check-20261227T125951Z-4e8be329.log sha256=4e8be3297862bdb55cad284b39e93e9ba5445c093d4f19fa9dfffad0dfcdc9a2 bytes=186 lines=3 redactions=0
@@ raw 1-3 sha256=4e8be3297862bdb55cad284b39e93e9ba5445c093d4f19fa9dfffad0dfcdc9a2
private files 777 distinct contents; files in the git index 71092
files in git with the same content as a private file: 0
files in git named walk.json or after an accepted session id: 0

Codegraph context
index_state: fresh
checked_at: 2026-12-27T02:44:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
call codegraph only when index_state: fresh, never to widen scope

Context from the implementer (facts to check, not conclusions):
- The coordinator approved the plan with four changes to apply before the freeze (orchestration message msg_855489dc1f00): add lines 16 and 18 of parts/03-paired-runner.md to the copied rules; name the full ids of the three left-out exploration sessions and check they matched; state the project-folder name filter used to find sessions; name the file that records the two quoted owner answers. The plan file is not edited.
- Session files under ~/.claude are private: do not read them.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/t4-private-check.md b/.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/t4-private-check.md
new file mode 100644
index 0000000000..a554f3cd4a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/t4-private-check.md
@@ -0,0 +1,10 @@
+argv: uv run --no-project python /tmp/private-check.py
+exit code: 0
+result: pass
+complete: yes
+summary: kind=command kept=3 of=3 truncated=no
+raw: .dev/evidence/TASK-WF-recorderWalk-20261227-103651/t4-private-check-20261227T125951Z-4e8be329.log sha256=4e8be3297862bdb55cad284b39e93e9ba5445c093d4f19fa9dfffad0dfcdc9a2 bytes=186 lines=3 redactions=0
+@@ raw 1-3 sha256=4e8be3297862bdb55cad284b39e93e9ba5445c093d4f19fa9dfffad0dfcdc9a2
+private files 777 distinct contents; files in the git index 71092
+files in git with the same content as a private file: 0
+files in git named walk.json or after an accepted session id: 0
diff --git a/.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/t4-recent-check.md b/.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/t4-recent-check.md
new file mode 100644
index 0000000000..844ac8f389
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/t4-recent-check.md
@@ -0,0 +1,16 @@
+argv: bash /tmp/recent-check.sh
+exit code: 0
+result: pass
+complete: yes
+summary: kind=command kept=9 of=9 truncated=no
+raw: .dev/evidence/TASK-WF-recorderWalk-20261227-103651/t4-recent-check-20261227T125932Z-a1691342.log sha256=a16913423f8aef90eb8fddb1807de4af6067cca5b85da1a9b3c974cbda23fa34 bytes=487 lines=9 redactions=0
+@@ raw 1-9 sha256=a16913423f8aef90eb8fddb1807de4af6067cca5b85da1a9b3c974cbda23fa34
+== TASK-WF-plan02SafeSettin-20261225-151201
+writer orktrees-IronClaude-issue-1766 9b74d46e-2b90-4ed9-b02b-b11d4678ea2f minutes_since_written=7
+mentioning sessions 5
+== TASK-WF-issueSummary-20261227-080645
+writer orktrees-IronClaude-issue-1790 25198d35-6a2a-4164-ab17-2b48f8f4d326 minutes_since_written=0
+mentioning sessions 2
+== TASK-WF-part05Source-20261227-062808
+writer orktrees-IronClaude-issue-1670 7e5deb0e-aab6-4422-b06a-6bd7ea3bcaa6 minutes_since_written=2
+mentioning sessions 2
diff --git a/.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/walk.md b/.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/walk.md
index d7da8e5903..29ead9d5db 100644
--- a/.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/walk.md
+++ b/.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/walk.md
@@ -2,9 +2,9 @@
 
 ## In plain words
 
-Background: this picked the 12 newest finished packages that have complete records, without looking at any gap.
+Background: these are the 12 newest finished packages that passed the walk's checks, chosen without looking at any gap. Newer packages set aside as `recent` were set aside before their records were checked, so some may be complete.
 What each answer does: No answer needed.
-Risks: 11 of the 12 have `issueSummary` in their name (short automated runs), so they are not a mix of kinds of work.
+Risks: 11 of the 12 have `issueSummary` in their name, so they are not a mix of kinds of work.
 
 Branch commit walked: `1922d6bf2b9eeff9029720901c9b20ad7eb68df0` (`.dev/tasks/done/`). Project-folder name filter used to find sessions: `IronClaude`.
 
@@ -29,7 +29,7 @@ Branch commit walked: `1922d6bf2b9eeff9029720901c9b20ad7eb68df0` (`.dev/tasks/do
 
 By reason: no-session 4, recent 41, unmatched-record 18.
 
-`recent` means a session that wrote the package's task record, or one of its helper files, was itself written in the last hour. Checked after the walk for three of the 41 (`plan02SafeSettin`, `issueSummary-20261227-080645`, `part05Source-20261227-062808`): each has one writer, a worker session of another issue (1766, 1790, 1670) last written 0 to 14 minutes before the check. The other 38 were not checked.
+`recent` means a session that wrote the package's task record, or one of its helper files, was itself written in the last hour. Checked after the walk for three of the 41 (`plan02SafeSettin`, `issueSummary-20261227-080645`, `part05Source-20261227-062808`): each has one writer, a worker session of another issue (1766, 1790, 1670) written minutes before the check ([t4-recent-check.md](t4-recent-check.md): names and ages only). The other 38 were not checked.
 
 | Package | Reason |
 |---|---|
@@ -111,4 +111,4 @@ By reason: no-session 4, recent 41, unmatched-record 18.
 | session 34b1a79e-ad16-48d6-8cf3-6a1ea441fdb4 | yes |
 | session 490ea005-9034-453d-84fb-c6c4b633cade | yes |
 
-No file of the private folder is tracked by git (`git ls-files .local` lists 0 files).
+The private folder `~/.local/share/exp-cost-recording/recorder-12/` is outside the repository. No file in the git index has the same content as any file in it, and none is named `walk.json` or after an accepted session id ([t4-private-check.md](t4-private-check.md)).

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=T4.AC1 at=.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/walk.md:5 anchor=.dev/eval-workspaces/exp-cost-recording/expcost/eligibility.py:90 chk=n,y,n,n family=summary-overclaim fix=Say the 12 newest that passed the walk's checks, and that newer ones were set aside as recently written before their records were checked. first=A1 origin=new: The summary says these are the 12 newest finished packages with complete records, which is false.
F1.2 sev=blocking trigger=B1 ac=scope at=.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/walk.md:32 anchor="each rejected one with a reason" chk=y,n,n,n family=unbacked-check fix=Save the after-walk check's output as evidence and cite it, or delete the sentences. first=A1 origin=new: The after-walk check of three rejected packages has no saved evidence.
F1.3 sev=blocking trigger=B2 ac=T4.AC2 at=.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/artifacts/walk.md:114 anchor=.dev/tasks/to-do/TASK-WF-recorderWalk-20261227-103651/TASK-WF-recorderWalk-20261227-103651.md:22 chk=n,y,n,n family=wrong-git-check fix=Cite a check that would find a copy of a session file in the repository. first=A1 origin=new: `git ls-files .local` cannot find a copy of the private folder committed elsewhere.
Saved-probe re-check hit locations (may be empty): 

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
