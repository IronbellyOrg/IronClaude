persona: qa
model_class: opus
model: claude-gw-tier1a (alias ANTHROPIC_DEFAULT_OPUS_MODEL)
agent_type: reflect-reviewer

## Verdict: FAIL. One Blocking finding: Task 2 has the record cite docs/designs/issue-pipeline-fu1.md:18 as "the owner's acceptance quote" for the worker row, but that line is only the sentence the owner is told to send, and its check passes on it anyway.

## Findings

**R2-1**
- **Grade:** Blocking (Decision). Affected actions: Task 2 row 1's "acceptance reference" field, and Task 2's acceptance check at plan:48.
- **Location:** TASK-WF-w10BSource-20261201-211753.md:44 and :48 (inherited from source.md:44 and :57).
- **Claim:** The plan names fu1.md:18 as "the owner quote" and checks only that the cited line "holds the owner's acceptance quote". Line 18 is a template that still says `#<N>`. No file records that the owner gave it, for issue 452 or for anything else.
- **Runbook basis:** The runbook defines the acceptance reference as "the line of docs/designs/issue-pipeline-fu1.md that covers this kind, or none" (setup.md:634). It also says the agent records acceptances in fu1.md, "the one home for acceptances" (setup.md:656), and that the 2026-11-14 acceptance "is not assumed to cover that worker" (setup.md:657).
- **Consequence if corrected:** Row 1's acceptance reference becomes "none recorded" (or "chat, not recorded"). The worker row then gives no section 14.2 pass (setup.md:660). As written, the file would imply the worker kind already meets the gate. The plan:48 check would also pass on the template line.
- **Evidence:**
  - fu1.md:16: "Copy this sentence into your own message, replace `<N>`, and send it"
  - fu1.md:150: "the written acceptance of section 2 are given in chat"
  - open-decisions.md:342: "the owner's written acceptance at test time"
- **Confidence:** 0.75

**R2-2**
- **Grade:** Medium.
- **Location:** plan:44, Task 2 row 1 ("timestamp 2026-11-17 (the cited run)").
- **Claim:** The field must be a "timestamp with timezone" (setup.md:631). The source line holds a date only (fu1.md:152). The check "each with all seven fields filled" (plan:47) passes with a bare date. The plan should tell the executor to write "date only; time and timezone not recorded".
- **Consequence if corrected:** Only the wording of the field changes. No verdict changes.
- **Evidence:** fu1.md:152 "Orca 1.4.245-aidev02.9cfecdd30b2a, 2026-11-17"
- **Confidence:** 0.8

**R2-3**
- **Grade:** Medium.
- **Location:** plan:56 and plan:59, Task 3.
- **Claim:** Task 3 tells the executor to "report: every process carries the exact token, none carries --permission-mode ...". These are planning-time facts, stated without depending on the write-time re-read that plan:23 requires. The check at plan:59 ("one-token and two-token counts add up to that total") assumes every process has one or two tokens. If any process has zero tokens or another mode at write time, an honest file fails the check, or the executor copies a stale claim.
- **Consequence if corrected:** The report is worded from the re-read, and the check allows other counts. No verdict depends on this context table.
- **Evidence:** plan:23 "the figures in ./source.md section 3 ... are the planning-time reading"
- **Confidence:** 0.65

**R2-4**
- **Grade:** Medium.
- **Location:** plan:30, Task 1 header ("and `enabled` stays `false`"), and plan:44, row 3's reason.
- **Claim:** The plan adds a claim about the current value of `enabled` that the spec does not make (source.md:9 says only that the gates are closed), and no step reads it. Runbook section 17 says the automatic path sets `enabled` to true after first_run without reading the record. The runbook itself notes this disagreement at setup.md:660. Whether `enabled` is true on this host is not known [INFERRED].
- **Consequence if corrected:** The header and row 3's reason are reworded or checked against the config. Row 3's verdict stays `unobserved`.
- **Evidence:** setup.md:739 "A passing check sets `enabled` to `true`"
- **Confidence:** 0.5

**R2-5**
- **Grade:** Medium.
- **Location:** plan:17-24, Constraints. The coverage matrix has no row for source.md:3.
- **Claim:** The spec says "No commit, no push. Do not stage .dev/issues/." Neither the matrix nor the plan carries this. Nothing in the plan tells the executor to commit, so this is not a Safety finding.
- **Consequence if corrected:** One constraint line is added.
- **Evidence:** source.md:3 "No commit, no push. Do not stage `.dev/issues/`."
- **Confidence:** 0.85

**R2-6**
- **Grade:** Medium.
- **Location:** No task carries source.md:75-84 (INF-021).
- **Claim:** Section 7 says the six conflicts in issue 818 are "to list in the final report", followed by an amend request to the coordinator. No task, constraint or check carries this. It is unclear whether "final report" means the executor's report or the planner's report [INFERRED], so I grade it Medium rather than Missing.
- **Consequence if corrected:** One report step is added. The file itself does not change.
- **Evidence:** source.md:84 "The coordinator should ask the owner to amend items 1, 2 and 5 and 6"
- **Confidence:** 0.6

**R2-7**
- **Grade:** Medium.
- **Location:** plan:75, Task 4 check `git diff --stat origin/integration -- src tests`.
- **Claim:** This compares the working tree with a moving branch, not with the branch base. Any src/tests change merged to integration after HEAD (51fc627) makes the check print something even though nothing was touched. Whether integration has already moved is [INFERRED]. Comparing against HEAD or the merge-base would test what the check means.
- **Consequence if corrected:** Only the command changes.
- **Evidence:** plan:75 "(`git diff --stat origin/integration -- src tests` prints nothing)"
- **Confidence:** 0.5

**R2-8**
- **Grade:** Note.
- **Location:** plan:21.
- **Claim:** The constraint says the rule is "not weakened", but its list leaves out "a mode= item in the session-context envelope" and "the hook fallback to default". Task 1 (plan:30) still copies the full list from source section 2, so the written file is not affected.
- **Evidence:** setup.md:645 "a missing `mode=` item ..., the hook's fallback to `default`"
- **Confidence:** 0.8

## T1 findings check
- **F1:** Confirmed, and upgraded to Blocking (Decision) as R2-1. The plan:48 acceptance check and the row 1 field rest on the false premise. open-decisions.md:342 confirms the acceptance is given "at test time" and is not recorded.
- **F2:** Confirmed. A case-insensitive grep of "second approver" and "second-approver" in setup.md finds no matches. The R19 row says "whatever the number of approvers" (setup.md:679). The plan does not carry section 7, so the false fact does not reach the file. Medium, as T1 graded it.
- **F3:** Confirmed as a Note. `{...}` at plan:44 is a placeholder, not JSON content. It matches fu1.md:152 word for word, so nothing is printed.
- **F4:** Confirmed as a Note. `grep -c` prints a line count and cannot show "never with a value". It also counts the required "--allow-dangerously-skip-permissions is not bypass" line (plan:34).
- **INF-010 / INF-012** (source.md:20; I am inferring which clauses these rows hold [INFERRED]): carried. Constraint plan:21 and Task 1 at plan:30 copy section 2 and check it against setup.md:637-645. The session-id clause ("never infer it from timing") has no dedicated check.
- **INF-021:** Confirmed as a false match. No task carries section 7 (R2-6).
- **INF-023:** Carried by plan:22, plan:35 and plan:62.
- **INF-025:** Carried by plan:86. The quoted runbook links resolve today: setup.md:266, :617, :623, :725.
- **Runbook facts the plan quotes:** the 14.1.2 field list (plan:44) matches setup.md:629-635; the five verdicts (plan:30 and :34) match setup.md:639-643; the line 660 rule (plan:44) matches setup.md:660; the worker row (plan:44) matches setup.md:649; the R19 and FU-6 quotes (plan:70) match setup.md:679 and :706; launch_argv (launch.py:145), retry_argv (launch.py:169) and the claim-launcher block (orca_worktree.py:2013) are at the cited lines. No verdict the plan sets breaks the 637-645 rule. The risk is the gate pass implied through the acceptance reference (R2-1).

## What I checked
- reviewer-briefs/reviewer-2.md, all of it
- source.md:1-94
- TASK-WF-w10BSource-20261201-211753.md:1-87
- artifacts/coverage-run.json, all 27 rows
- docs/designs/issue-watcher-setup.md:615-664 and :733-744, plus greps for second approver, R19, FU-6, live-test and enabled
- docs/designs/issue-pipeline-fu1.md, all 164 lines
- .dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/open-decisions.md:340-343
- A grep of the repo for "I accept, for test issue"
- Greps for the launch_argv, retry_argv and claim-launcher lines in launch.py and orca_worktree.py
- A glob of tests/issue_watch/

Not checked: the git refs for origin/integration (R2-7), the live value of `enabled` (R2-4), and the PR 1027 body.

## reviewer_model_self_report
Running as claude-gw-tier1a (Claude, Anthropic).
