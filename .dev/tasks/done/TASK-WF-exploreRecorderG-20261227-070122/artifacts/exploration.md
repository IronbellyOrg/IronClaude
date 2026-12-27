# Issue 1666 part 02: exploration of recorder sums against the client's running total

## In plain words

Background: the recorder adds up token counts from the replies saved in a session file. The client also writes its own running total. This compares the two on three sessions.
What each answer does: No answer needed here; the proposed rule follows in this file.
Risks: all three sessions come from one folder and one kind of work, so another kind of session may differ.

## How the three sessions were chosen

Rule: newest first from `survey.session_paths`, helper files filtered out. Skipped: a session written in the last hour; one with a recorded folder equal to, inside or around the folder of a running `claude` process; one with no running total; one where any call writes a `progress.md`. The two newest that passed, then the newest that passed and has helper files.
Skip counts before the list was full: 28 write a `progress.md`, 38 were written in the last hour. 27 running client folders. These counts and the order of the list come from output the worker read at the time; it was not saved as evidence, and a new run would give other counts. The script is `./counts/pick-p2.py`.

All under `~/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-cleanupaudit-fable/`, read 2026-12-27.

| | Session id | sha256 of the main file | Model in the running total | Helper files |
|---|---|---|---|---|
| A | 490ea005-9034-453d-84fb-c6c4b633cade | a54821959f698caf8f84ca2990d4fc8c231a5121692acab2dc26133aa02b89d9 | glm-5.4 | 0 |
| B | 33970e3d-5db9-4f0d-8c8f-839fea6f16d9 | 11815f7469faf64d5fd8d7aede7841af856728da0a777a1c8ce5f3794a504420 | glm-5.4 | 0 |
| C | 34b1a79e-ad16-48d6-8cf3-6a1ea441fdb4 | 28aae009be5a3c093e6478989926e65e8875398e72c468dcba231ca7f7866245 | claude-fable-5-2 | 117 |

## Differences per token kind

Difference = recorder sum (main file plus helper files) minus running total. A minus sign means the recorder is short.

### Session A

| Token kind | Running total | Recorder sum | Difference |
|---|---|---|---|
| new input | 438,756 | 438,756 | 0 |
| cached read | 47,851,200 | 47,851,200 | 0 |
| cache write | 0 | 0 | 0 |
| output | 103,986 | 103,986 | 0 |

151 replies, 158 request records. The 7 records no reply points at are the last lines before an HTTP 429 (rate limit) error notice; they added nothing to the running total.

### Session B

| Token kind | Running total | Recorder sum | Difference | Share |
|---|---|---|---|---|
| new input | 260,998 | 260,007 | -991 | 0.38% |
| cached read | 18,071,680 | 17,813,632 | -258,048 | 1.43% |
| cache write | 0 | 0 | 0 | 0% |
| output | 58,166 | 58,121 | -45 | 0.08% |

86 replies and 86 request records, all matched. **Unexplained: -991 new input, -258,048 cached read, -45 output.** The size fits one call that read the whole conversation once (the last reply's input plus cached read is 258,061; the gap's is 259,039) and answered briefly, but no line in the file records such a call. Fits, not proven.

### Session C

| Token kind | Running total | Main file only | With helper files | Difference | Share |
|---|---|---|---|---|---|
| new input | 3,380 | 760 | 3,318 | -62 | 1.83% |
| cached read | 200,157,949 | 66,651,390 | 196,071,389 | -4,086,560 | 2.04% |
| cache write | 18,543,135 | 604,241 | 18,529,617 | -13,518 | 0.07% |
| output | 3,126,918 | 144,159 | 3,115,399 | -11,519 | 0.37% |

Helper files hold about two thirds of the cached reads and nearly all the cache writes and output: without them the recorder is 67% to 97% short. Main file: 274 replies, 274 request records. Helper files: 1,275 replies, 1,275 request records. No reply id appears in two files; no reply follows the last running total.

One known unrecorded call: the file has one compaction (line 2818: the client replaced the conversation with a summary of 23,876 characters). No reply or request record holds the call that wrote it.

**Unexplained: -62 new input, -4,086,560 cached read, -13,518 cache write, -11,519 output.** The compaction call may be part of this, but no count in the files gives its size, so no amount is put down to it.

There is also one reply cut off mid-stream in the main file and two error notices in helper files. No count shows what they cost.

## What the counts support

- Helper files must be summed; leaving them out is by far the largest error.
- The recorder never came out above the running total (3 of 3).
- In these three sessions the shortfall stays within 2.1% for every token kind. It is not within 1% for new input (C) or cached read (B and C).
- The client counts calls that the session file does not record. One kind is seen directly (compaction); the rest is not identified.
- No counting fault of the recorder was found: every recorded request in B and C has its reply in the sum.

## Resume check

Run once, on session A, on 2026-12-27.

Change from the plan: the coordinator ordered one added flag, `--model claude-sonnet-5-6` (orchestration message msg_3489d09b3852), so that the call uses neither GLM 5.4 nor Fable. Everything else is the command stated in Task 2 of the plan: resume by session id, print mode, tools off, no outside tool servers, no slash commands, the one-word prompt of the plan. It was started from a script, in `/home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable` (the first folder recorded in the session).

Both skips (written in the last hour; running process in a related folder) were checked again and passed at 07:27:22Z, right before the call. Exit code 0. The skip check, the flags and the exit code rest on the script `./counts/resume-p2.py` and on output the worker read at the time, which was not saved as evidence; the session file itself shows the new totals.

| Running total | New input | Cached read | Cache write | Output |
|---|---|---|---|---|
| glm-5.4 before | 438,756 | 47,851,200 | 0 | 103,986 |
| glm-5.4 after | 438,756 | 47,851,200 | 0 | 103,986 |
| claude-sonnet-5-6 before | 0 | 0 | 0 | 0 |
| claude-sonnet-5-6 after | 2 | 0 | 621,885 | 4 |

The new running total is at least the old one in every model and token kind. The difference stayed 0 for both models. The resume added to the same session file (a third running total at line 2395); no other session file in the folder was written in the ten minutes before the check. The sha256 of session A in the table above is from before the call.

What this does not show: the call ran on another model than the session, so the conversation was written to the cache anew (621,885). It does not show what a resume on the same model costs.

## Proposed rule

Nothing is frozen and no pass rule is in effect. This is a proposal.

**The rule.** Each session is checked on its own, per model and per token kind (new input, cached read, cache write, output). "Per model" means per **requested** model name, the name the running total is keyed by, for all three figures; the served model name is not used. Three figures:

- F: the sum, over every reply id in the main file and its helper files, each id once, of the counts on that reply's last line.
- R: the `main_plus_helpers` figure of the recorder's `totals_check` row for that session (`expcost/record.py`); its task, round and other rows are grouped by served model and are not used here.
- T: the `total` figure of the same row, which is the client's last running total in the main file.

The session passes when R equals F and R is not above T, for every model and token kind. Otherwise it fails. Both comparisons are exact: no tolerance. T minus R is written beside the result for every model and kind, and neither passes nor fails anything. Where T is 0 (or the model is missing from the running total), R must be 0. A session with no running total is not checked: it counts as neither pass nor fail.

**Observed gap per token kind** (T minus R: how far the recorder is short):

| Session | New input | Cached read | Cache write | Output |
|---|---|---|---|---|
| A (490ea005) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| B (33970e3d) | 991 (0.38%) | 258,048 (1.43%) | 0 (0%) | 45 (0.08%) |
| C (34b1a79e) | 62 (1.83%) | 4,086,560 (2.04%) | 13,518 (0.07%) | 11,519 (0.37%) |

**What the rule relies on and leaves open.** It relies on one named cause of a large shortfall: helper files that are not summed (the comparison of R with F catches that). Every gap in the table is unexplained. A compaction call is not saved in the file; whether the running total counts it is not shown (this narrows the line about compaction under "What the counts support"). The rule was not run here as a separate computation of F: in this exploration R and F are the same reader's sums. R was not above T in any of the three.

**What the rule gives up.** It puts no limit on how far the recorder may be short of the client's total. A limit above 0 would need a named cause with a size, and none was found. A saving measured by the recorder is a saving in recorded calls only.

**Recorder fault.** No counting fault was found, so no fix is proposed ahead of the freeze.

**Question 1 of the source.** "The issue says the sum per task must be within 1% of the session total. May the check be made per kind of token (new input, cached read, cache write, output), which is stricter, and if exploration shows 1% cannot be met, what should the rule be?" Recommendation: yes, per model and token kind; 1% was not met here (new input 1.83%, cached read 1.43% and 2.04%), so use the rule above in its place and report the shortfall.

**Question 2 of the source.** The plan and all pass rules are frozen now, and each saving's own cases and scorer are frozen before that saving's first scored call: confirm? Recommendation: confirm, with the freeze made only after question 1 is answered, so the rule that is frozen is the answered one.
