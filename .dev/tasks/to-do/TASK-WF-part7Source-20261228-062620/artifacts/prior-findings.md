```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.58
citations_total: 20
citations_revalidated: 20
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: the plan for part 7 of issue 1774 (keeping text chosen by others out of the shell commands written in the pull request tool's documents) was checked before any change is made.
What each answer does: No answer needed. One test description in the plan must be fixed before the plan is carried out.
Risks: as written, one new test would still pass if the safety line it is meant to prove were left out.

Verdict: **fix the plan first.** 1 blocking finding, 3 medium, 2 notes. All 12 requirements drawn from part 7 are addressed; 3 of them only in part.

Short names used below:

- `plan.md`: `/home/coder/workspaces/worktrees/IronClaude/issue-1774/.dev/tasks/to-do/TASK-WF-part7Source-20261228-060841/TASK-WF-part7Source-20261228-060841.md`
- `source.md`: `source.md` in the same folder as `plan.md`
- `issue.md`: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1774-o1/issue.md`
- `S/`: `/home/coder/workspaces/worktrees/IronClaude/issue-1774/src/superclaude/skills/sc-pr-submit-protocol/`
- `T/`: `/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/`

## Findings

### M1, Blocking (Decision): the blank-value test cannot detect a missing check

- Evidence: `plan.md:60` asks only that each of four commands "stops with a non-zero exit" on a file holding spaces. `plan.md:25` adds the check line this is meant to prove.
- Tried: in an empty folder with a blank file and **no** check line, the four commands exited 127, 4, 4 and 127, because the programs they call were absent or failed for other reasons. With stand-in programs that succeed, all four ran and exited 0.
- The existing test helper at `T/pr_submit/test_static_grep.py:1536-1553` records stand-in calls but discards the exit status, and finds stand-ins only by name, so commands starting with `scripts/` would not reach one.
- Changes: the acceptance check at `plan.md:60`.
- Fix: use stand-ins that succeed and record each call, including ones at `scripts/` in the working folder. With a blank file: non-zero exit and no recorded call. With a non-blank file: exactly one call.
- An earlier review of this plan line graded the need for stand-in programs as medium. This review grades it blocking because the criterion can pass with the check missing.

### M2, Medium: the reply wrapper's table row adds no blank-file stop

- Evidence: `source.md:39` only renames the placeholder. `S/refs/thread-reply.md:42` calls the wrapper with `--body-file <path>`, and `S/scripts/reply-resolve-thread.sh:48-49` tests only that a file was given and exists.
- `plan.md:61` and `source.md:11` already require the check, so this is one table row out of line. Both reviewers labelled it blocking.
- Fix: change `source.md:39` to "check, then `--body-file <reply-file>`". The script stays unchanged.

### M3, Medium: the listed test covers command blocks only

- Evidence: `source.md:61` says "command block". `plan.md:61` covers any body-file command. `S/refs/thread-reply.md:42`, `:100`, `:109` and `S/refs/merge-guard.md:235` are inline text.
- Fix: say "command block and command span" at `source.md:61`, and make sure the bare text at `S/refs/thread-reply.md:109` is matched.

### M4, Medium: nothing checks that the "left as it is" list reaches the pull request

- Evidence: `source.md:48` says to put it in the pull request text, but no task or acceptance line does. `plan.md:23` covers only gaps found by the search. `issue.md:175` asks to say what cannot be made safe.
- Fix: add a Task 2 criterion that `./artifacts/t2-search.md` holds every item of that list with its reason, and that the pull request text is built with that section. The notes file alone does not check the pull request.

### M5, Note: one inline delete command is not listed

- `S/refs/conflict-intent.md:71` is not in `source.md:28`. The placeholder test and the plan's search would find it.

### M6, Note: the plan's files are wider than the issue text's list

- `issue.md:65` names three folders. `plan.md:35` edits a test under `tests/skills/`, and `plan.md:54` may edit the pull request command file.
- Both files are on the issue's recorded file table (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1774/allowed-files.md`), listed there as files that pin wording rather than files to be changed, so this is weaker support than an explicit permission. It is not graded as leaving scope. `issue.md:90` says to stop and ask if a change would leave the allowed files. An earlier commit of this issue (9a591c0a9d) changed them too.

## Inferred requirements (Pass 2)

The requirement text has no numbered requirements, so all rows were drawn from `issue.md:175`.

| INF id | Verbatim quote | Citation | Result |
|---|---|---|---|
| INF-001 | "file paths (refs/conflict-intent.md:21,65-66; refs/conflict-mechanical.md:103,140; SKILL.md git add, git commit and pytest lines)" | issue.md:175 | covered |
| INF-002 | "code symbols (refs/conflict-intent.md:29)" | issue.md:175 | covered |
| INF-003 | "reviewer-derived reply text inside double quotes (refs/thread-reply.md:12)" | issue.md:175 | covered |
| INF-004 | "and any other such place" | issue.md:175 | covered |
| INF-005 | "Pass text through a file or a quoted variable" | issue.md:175 | covered |
| INF-006 | "--body-file or -F body=@file" | issue.md:175 | covered |
| INF-007 | "-- before paths" | issue.md:175 | covered |
| INF-008 | "stop on an empty value" | issue.md:175 | in part (M2) |
| INF-009 | "pin it with a failing-first test" | issue.md:175 | in part (M1, M3) |
| INF-010 | "Keep it surgical" | issue.md:175 | covered |
| INF-011 | "if something cannot be made safe this way, say so" | issue.md:175 | in part (M4) |
| INF-012 | "no working attack string in published text" | issue.md:175 | covered |

## How this was checked, and its limits

- One first pass, then two independent reviewers (Sonnet and Haiku), each re-scored blind. Their two reviews were merged by a separate judge.
- No debate ran because the reviews did not contradict each other, so there is no agreement score. Their briefs included the first-pass findings, so their agreement is not independent discovery.
- The Haiku reviewer described itself as a model from another company, so which model served that seat is not confirmed.
- One scoring helper also saw the other reviewer's card, so that score was not fully blind.
- The automatic citation pre-check flagged all 7 reviewer citations as "file not in snapshot"; the paths were relative. It flags only, and the citations were re-read.
- Not checked: whether GitHub itself refuses a blank reply.
- No memory or run-log files were written, because only this output folder may change.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred fraction: 0 / 20 = 0.00

## Recommendations

### Recommendation R-001: make the blank-value test able to fail

- **File:** plan.md (line 60)
- **Change:** stand-ins that succeed and record calls; assert no call on a blank file, one call on a non-blank file.
- **Verifier:** removing any one check line makes the new test fail.
- **Linked deviation(s):** none
- **Priority:** P0

### Recommendation R-002: align the wrapper row and the test description

- **File:** source.md (lines 39 and 61)
- **Change:** add the check to the wrapper row; cover command spans as well as blocks.
- **Verifier:** removing the check from `S/refs/thread-reply.md:42` makes a test fail.
- **Linked deviation(s):** none
- **Priority:** P1

### Recommendation R-003: carry the left-as-is list and add line 71

- **File:** plan.md (Tasks 1 and 2)
- **Change:** add the M4 criterion and list `S/refs/conflict-intent.md:71`.
- **Verifier:** `./artifacts/t2-search.md` holds the list.
- **Linked deviation(s):** none
- **Priority:** P2
