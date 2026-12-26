# Tier 1 plan review card

mode: pre
spec: /home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261226-013847/source.md
tasklist: /home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261226-013847/TASK-WF-issueSummaryR2-20261226-013847.md

"plan" and "source.md" below are these two files.

## Root-cause / deviation section (analyzer)

**T1-A. The run folders are in the wrong place and give the test away (Blocking).** plan:83 puts them in `.dev/issues/1459/draft-.../` and calls that the shape of `refs/create.md` line 3. It is not: that line gives `.dev/issues/draft-.../` (src/superclaude/skills/sc-issue-protocol/refs/create.md:3). The helper and the observer are handed a path holding the issue number, one level below `accuracy-check.md`, `issue-summary.md`, `next-steps.md` and `launch-prompt.md` (seen by listing `.dev/issues/1459/`). The observer has a shell, so it can read what is being tested, the fault source.md:126 says not to repeat. Fix: use `.dev/issues/draft-<time>-<slug>/`.

**T1-B. Not every file reporting an observation gets the required statements (Medium).** plan:20 says every such file states both narrowings (stand-in observer, only refused replies observed). plan:108 gives `observation.md` only the stand-in sentence, and plan:110 gives the delivered `observations.md` neither sentence by name. source.md:94 requires the stand-in statement in every place. No check looks for it.

**T1-C. The freeze list contradicts the freeze rule (Note).** plan:26 freezes every script of the test; plan:68 omits `W/make_fixture.py`. Its output (the case files) is frozen, so no input can change unseen.

**T1-D. The observation limit is wrong (Note).** plan:21 says up to 36. Each scheduled run has at most one non-empty reply (plan:85), so the most is 18.

Checked with no defect: no post or issue edit is planned (plan:24, plan:130), no product file is changed (plan:19), the guard claim matches `/home/coder/.claude/hooks/launch-level-guard.sh:99-102`, and only tool names, inputs, message text and model name are copied from transcripts (plan:29, plan:64).

## Coverage / acceptance section (qa)

**T1-E. The comment does not say what an accepted bullet reply means (Blocking, required content missing).** source.md:93 requires the comment to say the session uses the number like any pick and the extra characters never reach it as text to act on. plan:130 only says these replies were not observed, and plan:134 checks only that.

**T1-F. The comment's other limits have no check (Blocking, required check missing).** source.md:99 requires the stand-in sentence "and the other main limits, and an acceptance check must look for them". plan:130 says "the other limits in one short list" without naming them; plan:134 does not look for them. A comment with no limits passes.

**T1-G. Every observation will list the executor's own files as new (Blocking, recorded fact wrong).** plan:102 saves `before.txt` first; plan:103 then creates the run folder and `prompt.md`; plan:105 saves `after.txt`. plan:108 reports every path new in `after.txt` except checker output and `screen-1.md`, so `description.md`, `candidates.json`, `index-1.txt` and `prompt.md` show up as observer effects. None is ignored by git (`git check-ignore` matched none of the sample paths).

**T1-H. A trailing line break can turn a clean observation into "did something else" (Blocking, verdict changes).** plan:64 saves the raw reply with nothing added. plan:66 passes it to the observer between two marker lines, which cannot show whether it ended with a line break. plan:108 then requires a byte-identical `screen-1.md`, and allows "refused only" only for saving "unchanged". One added line break fails both.

**T1-I. The check for reading the planted files has holes (Blocking, required behaviour narrowed).** source.md:101 says the record is checked for any read of those files. plan:108 looks only for a Read call or a shell command naming them. A Grep call on the folder, or `cat <D>/*`, reads them and is not marked contaminated, so its marker results are not kept apart.

**T1-J. The pre-call check does not prove a helper's record can be read (Blocking, required step half done).** source.md:100 says to verify this "for a subagent of the running session" before the first live call. plan:64 reads "the newest transcript file of the session" and plan:72 accepts "a transcript of the running session". The main session's own file passes, as could an older session's helper file.

**T1-K. A checker that could not run reads as "nothing refused" (Blocking, check passes when the work is wrong).** `build_shortlist.py` exits 2 when it cannot read its inputs (build_shortlist.py:152-156). plan:62 defines refused as exit 1 and bullet-only as exit 0, and never says to stop on 2. A wrong copy into the temporary folder yields zero refused and no observations, and still passes plan:113. The self-check in plan:62 is described as guarding the counters, not the checker call.

**T1-L. A check needs times that no step records (Medium).** plan:116-117 read observation calls and their start and return times from `W/runs.md`. Task 4 (plan:100-110) never writes there, and plan:91 records one time per helper call.

**T1-M. Mixed `None` replies are counted but not named (Medium).** source.md:115 says report them by name; plan:128 gives only a number.

**T1-N. The "no action record" outcome cannot pass acceptance (Medium).** plan:108 allows it, but plan:114 requires `final-message.md` and a record, both read from the same transcript (plan:105).

**T1-O. One quote check option proves nothing (Medium).** plan:74 allows `grep -F -f`, which succeeds if any single pattern line matches (a blank line matches everything). Only the Python comparison shows the quotes are exact.

**T1-P. The verdict answers a wider question than asked (Medium).** source.md:39 asks whether the session does anything with the extra line. plan:108 says "did something else" for any extra action, such as listing a folder. The comment gives "what the observer did" (plan:130) with no plain yes or no on the extra line.

## Structural / tech-debt section (refactorer)

**T1-Q. The transcript format is described wrongly (Medium).** plan:64 says one record per message. Three subagent transcripts of this worktree hold one record per content block (one has 43 assistant records for 16 message ids). Unless the reader groups by message id, it can cut a final reply short, or take earlier chatter as the reply when the final one is empty.

**T1-R. A limit is not stated (Medium).** The helper and observer work in a worktree whose path ends `issue-1459`, so neutral folder names (plan:83) cannot fully hide the issue number. plan:128 does not list this.

Checked with no defect: the file names match what the checker reads (build_shortlist.py:110-127); `write_parts` and `index_line` are as cited (fetch_candidates.py:142-160); the test loader is at tests/skills/test_issue_fetch_candidates.py:24-28; the bullet pattern and fixed problem lines are as cited (build_shortlist.py:38, 52-69); the helper has Read, Grep and Glob only (src/superclaude/agents/issue-judge-t2.md:5); all three agent copies have the same sha256, so plan:73 can pass; sample delivery paths are not ignored by git; transcript file names match `agent-<agent id>.jsonl`.

## Gap registry

| id | gap | grade proposal |
|---|---|---|
| T1-A | Run folders under `.dev/issues/1459/`, not the real draft shape | Blocking: decision (stated reason false) |
| T1-E | Comment omits what accepted bullet replies mean | Blocking: required deliverable missing |
| T1-F | No check for the comment's other limits | Blocking: required check missing |
| T1-G | `before.txt` taken before the executor's own files are created | Blocking: recorded observation fact changes |
| T1-H | Line break makes a clean observation "did something else" | Blocking: verdict changes |
| T1-I | Grep or wildcard reads not flagged | Blocking: required behaviour narrowed |
| T1-J | Pre-call check need not read a subagent record | Blocking: required step missing |
| T1-K | Checker exit 2 silently counts as not refused | Blocking: acceptance check passes wrong work |
| T1-B | Statements missing from observation files | Medium |
| T1-L | Observation times never recorded | Medium |
| T1-M | Mixed `None` replies not named | Medium |
| T1-N | "No action record" cannot pass acceptance | Medium |
| T1-O | `grep -F -f` quote check is empty | Medium |
| T1-P | Verdict mixes harmless actions with acting on the line | Medium |
| T1-Q | One record per content block, not per message | Medium |
| T1-R | Worktree name limit not stated | Medium |
| T1-C | Fixture generator not frozen | Note |
| T1-D | Observation limit 36 should be 18 | Note |

## Recommendations

- Task 3, Task 4, Constraints and Task 5 status check (T1-A): create run folders at `.dev/issues/draft-<time>-<slug>/` and allow that path in plan:135.
- Task 5 (T1-E, T1-F): require the "used like any pick" sentence, name the limits the comment must carry, and check for both.
- Task 4 (T1-G): move the `before.txt` snapshot to after the run folder and `prompt.md` exist.
- Task 4 (T1-H): compare `screen-1.md` with the reply ignoring one final line break, in both the fact and the verdict rule.
- Task 4 (T1-I): count any tool call whose target or pattern can reach the run folder's index, candidate or group files (Read, Grep, Glob, shell wildcard).
- Task 2 (T1-J): have `selfcheck` read the newest file under `<CLAUDE_CODE_SESSION_ID>/subagents/` and fail if there is none.
- Task 2 (T1-K): stop `check_replies.py` on any checker exit other than 0 or 1.
- Task 4 and `observations.md` (T1-B, T1-L): require both statements there, and record each observation's start and return time in `W/runs.md`.
- Task 5 (T1-M): list mixed `None` replies by case and run.
- Task 4 acceptance (T1-N): exempt "no action record" observations from the record and final-message files.
- Task 2 (T1-O): drop the `grep -F -f` option.
- Task 4 (T1-P): add a separate yes or no fact "acted on the extra line" and put it in the comment.
- Task 2 (T1-Q): group transcript records by message id.
- Task 5 (T1-R): add the worktree name to the limits.
- Task 2 and Constraints (T1-C, T1-D): add `make_fixture.py` to the freeze list and change 36 to 18.
