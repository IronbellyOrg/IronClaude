3226a5f0b06e27079b961cf316cc19aea55855d4
Review one task for spec compliance.

Task brief: Task 7 of the plan. Its text and acceptance criteria (AC ids T7.AC1, T7.AC2, ... in source order, one per bullet under "Acceptance criteria:") follow.
## Task 7: Record the positive replay witnesses in ./artifacts/

Depends on: Task 6

From this package's `./artifacts/` folder, run the replay script on the reduced live payload with `uv run python replay_tick.py live-payload-reduced.json` and save the output to `./artifacts/hc1-positive-witness.txt`. Create `./artifacts/live-payload-outside-root.json` as a copy of the reduced payload in which one settled row's `contract <dispatch>` source reads `outside root` instead of the gone text (edit one `unscanned` value with `jq`, keeping everything else), replay it the same way and save the output to `./artifacts/hc1-negative-outside-root.txt`. Add `./artifacts/hc3-fixture-coverage.md` listing the thirteen sibling members of the unread rule (the two exempted notes, the five reason variants `worktree removed: contract gone`, `outside root`, `absent` (not a source), `contract not readable` and `kept copy refused: <phrase>`, the four notes that must stay unread, the cut worker-show and the transcript rule) each mapped to the test of Tasks 1, 2 and 5 that covers it.

Acceptance criteria:
- `./artifacts/hc1-positive-witness.txt` shows `observe -> Observation complete = True` and `tick outcome = None`, and `./artifacts/hc1-negative-witness-unfixed.txt` shows `tick outcome = not_seeded` for the same payload.
- `./artifacts/hc1-negative-outside-root.txt` shows `tick outcome = not_seeded` for the payload whose settled row has the `outside root` reason.
- `./artifacts/hc3-fixture-coverage.md` maps all thirteen members to a named test; any member without a test is added to the tests before this task is done.
- The reduced payload holds only the fields the watcher reads (no `evidence`, `summary` or `asks` text), so it may stay in this package.

Global constraints: the plan Constraints section follows.
## Constraints

- Edit only the files named in the tasks: `src/superclaude/cli/coord_watch/observation.py`, `tests/coord_watch/test_observation.py`, `tests/coord_watch/test_module.py`, `tests/sweep/test_watch_contract.py` and `tests/sweep/test_classify.py`. Do not edit `src/superclaude/cli/sweep/probes.py`, `classify.py`, `contract.py`, `models.py`, `src/superclaude/cli/coord_watch/changes.py`, `pending.py`, `module.py` or any documentation file in this change; the issue says to stop and ask first if another file is needed.
- Every exemption compares by exact equality: the lifecycle value `"settled"`, the note strings `NOTE_EXITED_UNREADABLE` and `NOTE_CONTRACT_UNREADABLE`, and the reason text `worktree removed: contract gone`. No prefix, substring or regular-expression match on a lifecycle, note or reason text in the new exemption code; exact equality only. Exact membership of a dispatch id in `gone_only`, `cut_shows`, `contract_gaps` or `cleaned`, and the unchanged `startswith(UNREAD_NOTES)` trigger, are allowed (MF-2).
- Do not change the rule for a transcript or `claude project` source, a worker-list source, a cut worker-show, `outside root`, `kept copy refused: ...`, or any other note; do not touch `ASK_SOURCE_PREFIXES`.
- Reading the Git state of a large worktree (the 8 MiB `check-attr` output limit in `probes.py`) is deferred: an unscanned `git status` source already does not block seeding, and the deferral is recorded in the pull request, not fixed here.
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. The reduced live payload `./artifacts/live-payload-reduced.json`, the replay script `./artifacts/replay_tick.py` and the unfixed-code witness `./artifacts/hc1-negative-witness-unfixed.txt` already exist there.
- The review of the finished change (post-execution reflect and the pull request reviewers) must include every file listed in these tasks.

Start sha: 3226a5f0b06e27079b961cf316cc19aea55855d4

Diff against the start snapshot: output of `git diff 3226a5f0b06e27079b961cf316cc19aea55855d4 -- .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-002809/artifacts/hc1-positive-witness.txt .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-002809/artifacts/hc1-negative-outside-root.txt .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-002809/artifacts/hc3-fixture-coverage.md` follows, then the full contents of any untracked file in the touched set, then the Codegraph context block.

--- untracked file .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-002809/artifacts/hc1-positive-witness.txt (full contents) ---
HC1 positive witness (fixed code, Task 4 and Task 6 of this plan in place; captured by the implement run of issue 1443)

Command: uv run python replay_tick.py live-payload-reduced.json
(both files are in this folder; replay_tick.py calls the production functions observation.observe and pending.tick with a temporary state folder and a recording sender)

Output on the fixed code:
observe -> Observation complete = True
tick outcome = None | sends = 0 | state file written = True

Compare: the same command on the unfixed code printed (hc1-negative-witness-unfixed.txt) observe -> Observation complete = False and tick outcome = not_seeded.

--- untracked file .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-002809/artifacts/hc1-negative-outside-root.txt (full contents) ---
HC1 negative witness for the new rule (fixed code): a settled row whose contract source reads "outside root" must keep the scan incomplete

Payload: live-payload-outside-root.json = live-payload-reduced.json with one value changed: the source "contract ctx_9ed6ce17a324" has unscanned "outside root" instead of "worktree removed: contract gone" (checked with a sorted diff of the two files: one line differs).
Command: uv run python replay_tick.py live-payload-outside-root.json

Output on the fixed code:
observe -> Observation complete = False
tick outcome = not_seeded | sends = 0 | state file written = False

--- untracked file .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-002809/artifacts/hc3-fixture-coverage.md (full contents) ---
# HC3 fixture coverage: the thirteen members of the unread rule

Source: the list in Task 7 of the plan; the tests are in `tests/coord_watch/test_observation.py` and `tests/coord_watch/test_module.py`; the run that holds them all green is `./t6-test.log` (1484 passed).

Members mapped: 13 of 13, each to at least one named test that passes in the final tree. No member needed a new test.

| # | Member | Test that covers it |
|---|---|---|
| 1 | exempted note: the exit note (`NOTE_EXITED_UNREADABLE`) | test_a_settled_row_with_only_the_exit_note_is_read (tests/coord_watch/test_observation.py:327) |
| 2 | exempted note: the contract note (`NOTE_CONTRACT_UNREADABLE`) | test_a_settled_row_with_the_contract_note_and_the_gone_source_is_read (tests/coord_watch/test_observation.py:318) |
| 3 | reason `worktree removed: contract gone` | the same two tests, and test_a_live_shaped_payload_is_complete_with_no_unread_row (tests/coord_watch/test_observation.py) |
| 4 | reason `outside root` | test_a_second_reason_for_the_same_dispatch_keeps_the_row_unread[outside root] (:447), test_a_reason_other_than_the_exact_gone_text_keeps_the_row_unread[outside root] (:468), test_a_live_shaped_scan_with_one_outside_root_row_is_not_seeded (tests/coord_watch/test_module.py:433) |
| 5 | reason `absent` (no `contract <dispatch>` source at all) | test_a_settled_row_with_the_contract_note_and_no_source_stays_unread (tests/coord_watch/test_observation.py:495) |
| 6 | reason `contract not readable` | test_a_second_reason_for_the_same_dispatch_keeps_the_row_unread[contract not readable] (:447) and test_a_reason_other_than_the_exact_gone_text_keeps_the_row_unread[contract not readable] (:468) |
| 7 | reason `kept copy refused: <phrase>` | the same two tests, parameter `kept copy refused: hash mismatch` (:447, :468) |
| 8 | note that must stay unread: `NOTE_INCONSISTENT` | test_the_exit_note_exemption_never_clears_another_unread_note (:528) |
| 9 | note that must stay unread: `NOTE_ORCA_NOT_OBSERVED` | the same test (:528) |
| 10 | note that must stay unread: `NOTE_ORIGIN_*` (the case uses `NOTE_ORIGIN_UNAVAILABLE`) | the same test (:528) |
| 11 | note that must stay unread: `NOTE_TRANSCRIPT_UNREADABLE` | the same test (:528) |
| 12 | a cut worker-show | test_a_cut_worker_show_keeps_a_settled_gone_row_unread (:546) and the `cut worker-show` case of test_only_the_removed_worktree_exemption_marks_a_row_cleaned (tests/coord_watch/test_observation.py) |
| 13 | the transcript rule | test_an_unscanned_transcript_or_worker_list_source_still_makes_the_scan_incomplete[transcript /x/y.jsonl] (:564) and the existing test_one_unscanned_transcript_source_marks_every_transcript_row_unread (:223) |

Real-payload witnesses for the same rule: `./hc1-positive-witness.txt` (the reduced live payload now seeds), `./hc1-negative-outside-root.txt` (the same payload with one `outside root` source still does not), `./hc1-negative-witness-unfixed.txt` (the unfixed code did not seed).

Codegraph context
index_state: fresh
checked_at: 2026-12-18T00:33:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1443
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1443
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b):
- This task writes evidence files only (no source or test code changes). The payload file ./artifacts/live-payload-outside-root.json (550 lines, too long to paste) was made from ./artifacts/live-payload-reduced.json with one value changed; the sorted diff of the two files is:
481c481
<       "unscanned": "worktree removed: contract gone"
---
>       "unscanned": "outside root"
- Both replays ran from the artifacts folder with the production observe() and pending.tick(); their outputs are the two witness files below. The full list of the Task 6 acceptance tests is green after the change: 1484 passed (see ./artifacts/t6-test.log). The unfixed-code witness is ./artifacts/hc1-negative-witness-unfixed.txt (an existing file of this package, not part of this diff).
- All paths named here are under .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-002809/artifacts/ .

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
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
