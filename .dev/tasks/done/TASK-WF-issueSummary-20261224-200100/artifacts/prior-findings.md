review: 3 of 4

# Re-review of the plan for issue 1700 (worker questions shown twice or left open)

**verdict: PASS**

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

All eight prior blocking findings are resolved in the revised text. No new blocking finding. Three Medium findings are listed as follow-up candidates.

- Candidate: `/home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-195519/TASK-WF-issueSummary-20261224-195519.md`
- Baseline: `/home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/archive/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md`
- Prior report: `/home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/reflect/pre-TASK-WF-issueSummary-20261224-193623-20261224193716/REPORT.md`

## Step 1: evidence block

These lines come from the supplied `diff -w BASELINE CANDIDATE`.

### BEFORE (baseline)

```text
< slug: TASK-WF-issueSummary-20261224-193623
< In `src/superclaude/cli/sweep/asks.py`, add `_ends_exchange(record)` beside `_is_human_reply`: true for a record `_is_human_reply` accepts whose stripped text does not start with `<task-notification>`. Use it in three places: the `humans` positions of `_dedupe_announcements`; the later-reply check of `_file_asks` (so a notice does not drop a question file written before it); and `is_copy` inside `detect_asks`, in place of its inline test.
< - With a person's reply between the two records, or with a differing block, both asks stay listed.
< - An error result never answers. A text holding one of `_ORCA_NOTICES` never answers. Empty or blank text never answers.
< - The ask is gone for a plain `1`; it stays listed for empty text, a JSON result with `"answer": null` and `"timedOut": true`, a `"pending": true` receipt and an Orca give-up text. The existing tests of what answers a Bash ask pass unchanged.
< A later result is a late result of that command only when all of these hold: it is a `Read` of exactly that path with no `offset` and no `limit`, or a Bash command that is `cat` of that path alone (quoted or not); it is not an error; and, after removing Read line numbers, `<system-reminder>` blocks and `{"_keepalive"` lines, its last line is `[exited with code 0]`. Anything else (`tail`, `grep`, `wc`, `ls`, a partial read, a running or failed job, a placeholder for an empty file) is ignored. Remove the trailer, then handle the text exactly as the original command's own result: the same receipt split for a command that both checks and asks, the same reply rules (`--all` and `--peek` never answer, one reply id answers once) and the Task 3 function for an ask. A reply printed above a send receipt never answers the ask of that same command.
< A reply first seen in a late result may answer only asks that were waiting when the job's notice was read, or, with no notice, when the job's own result arrived. A question asked after that is never closed by it.
< - Tests in `tests/sweep/test_asks.py` use the record shapes listed under `## Run state` and `## Resolved symbols` of `./artifacts/codegraph-grounding.md`: a sent ask, a background `check --wait`, its notice and a whole `Read` of the output holding a `Re: Question` reply (plain, and pretty-printed JSON) leaves no ask; a `cat` of the file does the same; so does a background `ask` whose finished output holds the answer. They fail on the unchanged code; that output is saved in `./artifacts/t4-before.log`.
< In `_bash_answers`, note the message id each Bash ask reports in its own or late result (`Question msg_<id> sent.`, `"messageId"`, or `--resume msg_<id>` in a timeout text). A Bash `orchestration ask` with `--resume msg_<id>` and no question belongs to the ask that reported that id; its result, own or late, answers that ask by the Task 3 function. An id no ask reported answers nothing. A resume never becomes a new ask.
< A later `check` reply whose body equals, stripped, an answer a resume already returned is the same reply: it answers nothing. This only ever keeps a question open.
< - The ask stays listed after a resume that returns a timeout, an error, a receipt, a background notice or an Orca give-up text, and after a resume of another id. With two open asks only the resumed one is settled, and a later check showing that same reply leaves the other one open.
< - `./artifacts/t5-combined.md` records whether the tree of that test run holds issue 1685's merged change (`git log origin/integration`). If it does not, the note and the pull request say that whichever change merges second runs `tests/sweep` and `tests/asks` with both.
```

### AFTER (candidate)

```text
> slug: TASK-WF-issueSummary-20261224-195519
> In `src/superclaude/cli/sweep/asks.py`, add `_ends_exchange(record)` beside `_is_human_reply`: true for a record `_is_human_reply` accepts whose stripped text does not start with `<task-notification>`. Use it in four places: the `humans` positions of `_dedupe_announcements`; the later-reply check of `_file_asks` (so a notice does not drop a question file written before it); `is_copy` inside `detect_asks`, in place of its inline test; and `has_human_reply`, so a job notice neither ends the backward read of a long transcript nor makes its coverage known (S-07).
> - With a person's reply between the two records (the ask first), or with a differing block, both asks stay listed. In the order `Write`, reply, ask only the Bash ask is listed (S-01).
> - A test in `tests/sweep/test_asks.py`: in a long transcript with an open question-file `Write`, then a `<task-notification>` record in a later chunk, the backward read goes past the notice and lists the file ask (S-07).
> - An error result never answers. A text holding one of `_ORCA_NOTICES` never answers. Empty or blank text never answers; the exact text `(Bash completed with no output)` counts as empty (S-04).
> - The ask is gone for a plain `1`; it stays listed for empty text, `(Bash completed with no output)` (S-04), a JSON result with `"answer": null` and `"timedOut": true`, a `"pending": true` receipt and an Orca give-up text. The existing tests of what answers a Bash ask pass unchanged.
> A later result is a late result of that command only when all of these hold: it is a `Read` of exactly that path with no `offset` and no `limit`, or a Bash command that is `cat` of that path alone (quoted or not); it is not an error; and, after removing Read line numbers, `<system-reminder>` blocks and `{"_keepalive"` lines, its last non-blank line is `[exited with code 0]` (S-03). Anything else (`tail`, `grep`, `wc`, `ls`, a partial read, a running or failed job, a placeholder for an empty file) is ignored. Remove the trailer, then handle the text exactly as the original command's own result: the same receipt split for a command that both checks and asks, the same reply rules (`--all` and `--peek` never answer, one reply id answers once) and the Task 3 function for an ask. A reply printed above a send receipt never answers the ask of that same command.
> A reply first seen in a late result may answer only asks that were waiting when the job's own start result arrived. A question asked after that is never closed by it (S-05).
> - Tests in `tests/sweep/test_asks.py` use the record shapes listed under `## Run state` and `## Resolved symbols` of `./artifacts/codegraph-grounding.md`, the `Read` result ending in an empty numbered line after the trailer (S-03): a sent ask, a background `check --wait`, its notice and a whole `Read` of the output holding a `Re: Question` reply (plain, and pretty-printed JSON) leaves no ask; a `cat` of the file does the same; so does a background `ask` whose finished output holds the answer. They fail on the unchanged code; that output is saved in `./artifacts/t4-before.log`.
> In `_bash_answers`, note the message id each Bash ask reports in its own or late result (`Question msg_<id> sent.`, `"messageId"`, or `--resume msg_<id>` in a timeout text). The id is also taken from any whole `Read` or `cat` of that ask's output file that ends in an exit trailer, whatever the exit code; a non-zero one gives only the id and answers nothing (S-08). A Bash `orchestration ask` with `--resume msg_<id>` and no question belongs to the ask that reported that id; its result, own or late, answers that ask by the Task 3 function. An id no ask reported answers nothing. A resume never becomes a new ask.
> Known limit (S-06): a later `check` reply is not compared with an answer a resume returned; a local scan (66 asks that returned an answer, 46 later check results with a reply) found none delivered twice.
> - The ask stays listed after a resume that returns a timeout, an error, a receipt, a background notice, an Orca give-up text or `(Bash completed with no output)` (S-04), and after a resume of another id. With two open asks only the resumed one is settled.
> - A background ask that timed out (its output read with exit code 1), then a successful `ask --resume` with its id, leaves no ask (S-08).
> - `./artifacts/t5-combined.md` records the tested commit (`git rev-parse HEAD`) and whether that commit's own history holds issue 1685's merged change (`git log <tested commit>`) (S-02). If it does not, the note and the pull request say that whichever change merges second runs `tests/sweep` and `tests/asks` with both.
```

## Prior blocking findings

Code paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1700`.

| Prior id | Status | Why |
|---|---|---|
| S-01 (expected result depends on record order) | resolved | Candidate line 37 now gives a result for each order. It matches the code: a person's reply after a `Write` drops the file question (`src/superclaude/cli/sweep/asks.py:609-613`), so only the shell question remains. |
| S-02 (combined check read the wrong history) | resolved | Candidate line 124 records the tested commit and looks in that commit's own history, not in `origin/integration`. |
| S-03 (blank line after the exit trailer) | resolved | Candidate line 92 says "last non-blank line", and line 99 puts the blank line in the test record. I confirmed the shape in the cited transcript: a real Read result ends `[exited with code 0]\n4\t`. |
| S-04 (no-output text counted as an answer) | resolved | Candidate line 70 treats the exact text as empty. Line 80 tests it for an ask and line 121 for a resume. The recorded text is exactly `(Bash completed with no output)`. |
| S-05 (late reply could close a newer question) | resolved | Candidate line 94 sets the cut-off at the job's own start result, with or without a completion notice. |
| S-06 (same-words suppression kept an answered question open) | resolved | The suppression rule and its test clause are gone. Candidate line 113 states the limit, and its numbers match line 46 of the plan's `artifacts/codegraph-grounding.md`. See follow-up F1. |
| S-07 (job notice ended the backward read) | resolved | Candidate line 30 adds `has_human_reply`, and line 38 adds a test. Both uses in `src/superclaude/cli/sweep/probes.py` (lines 1113 and 1174) go through that function, so `probes.py` needs no edit, as line 39 says. |
| S-08 (timed-out background ask never gave its id) | resolved | Candidate line 111 takes the id whatever the exit code, and a non-zero exit answers nothing. Line 122 tests a timeout followed by a successful resume. This agrees with line 100, where exit code 1 leaves the question listed. |

## Follow-up candidates (none blocks)

**F1, Medium, origin=changed: a second question can still be closed by a repeated reply.**
- `source.md` line 76 lists this among the things the new plan "must also not repeat": a reply already returned by `ask --resume` shows again in a later check and closes a second question.
- Candidate line 113 leaves that possible. In the current code, a check reply goes to the latest question still open (`src/superclaude/cli/sweep/asks.py:461-468`).
- I considered blocking and demoted it. The previous review ordered the suppression removed because it caused a wrong result of its own, and the local scan found no double delivery.
- Fix: say in line 113 that a repeated reply would close another open question. Add one live observation if a free one is available. This continues the previous report's S-11.

**F2, Medium, origin=unchanged, depends on changed line 94: no test separates the new cut-off from the old one.**
- Line 94 now cuts off at "the job's own start result". Line 101 still sends the second question "after the job's notice".
- The old rule passes both parts of that test, because without a notice it already used the job's own result.
- Fix: send the second question between the job's start result and its notice. Also name the resulting limit: a check started before a question never settles that question. This continues the previous report's S-12.

**F3, Medium, origin=changed: a question whose command printed nothing can never be settled by a later check.**
- Line 70 makes the no-output text a non-answer. Line 74 keeps the waiting rule unchanged, and that rule only admits a send receipt or a timeout text (`src/superclaude/cli/sweep/asks.py:456-460`).
- An ask that sends its output to a file would therefore stay listed even after an ordinary `check` shows its reply. Today the same ask counts as answered.
- This errs on the safe side and fits line 23 ("the question stays open"). I found no recorded ask with this shape; the cited no-output record belongs to a `worker-list` command.
- Fix: name it as a known limit.

The previous report's S-09 (no test for a running job or an empty-file placeholder) and S-10 (two remaining duplicate cases in the saved record) are also not addressed in the changed lines. I did not recheck them, because Medium findings are not rechecked in later rounds.

## Coverage and limits

- I covered every changed hunk, the eight prior blocking findings, and the code those hunks touch in `asks.py`, `probes.py` and `decision_ingest.py`. I also read the existing tests they rely on.
- I read the candidate and the baseline in full, and the changed lines sit on the right sides. I could not run `grep`, so this replaces the mechanical self-check.
- I could not compute the sha256 values, run any test, or repeat the 66 and 46 local scan.
- Remaining risk: that a timed-out background ask ends with exit code 1 is still inferred, not observed. The revised rule works with either exit code.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "a later `check` reply is not compared with an answer a resume returned", "refs": ["REQ-1700001", "Task 5", "S-06", "S-11"], "claim": "If Orca delivers a resumed answer again in a later check, that reply closes a second, unanswered question, which source.md line 76 says the plan must not repeat; the limit does not state this consequence."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "may answer only asks that were waiting when the job's own start result arrived", "anchor2": "With two asks, one sent after the job's notice, the late reply settles only the earlier one", "refs": ["Task 4", "S-05", "S-12"], "claim": "The two-question test passes under the old notice-time cut-off too, so an implementation that ignores the new start-result cut-off would not be caught."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the exact text `(Bash completed with no output)` counts as empty (S-04)", "anchor2": "The waiting rule (`sent` or `_RESUMABLE`) is unchanged.", "refs": ["Task 3", "S-04"], "claim": "An ask whose command printed nothing is neither answered nor waiting, so it stays listed even after an ordinary check shows its reply, and the plan does not name this limit."}
{"prior": "S-01", "status": "resolved"}
{"prior": "S-02", "status": "resolved"}
{"prior": "S-03", "status": "resolved"}
{"prior": "S-04", "status": "resolved"}
{"prior": "S-05", "status": "resolved"}
{"prior": "S-06", "status": "resolved"}
{"prior": "S-07", "status": "resolved"}
{"prior": "S-08", "status": "resolved"}
```
