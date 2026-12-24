This is a `/sc:workflow` plan re-review. You are read-only and run no commands.

### RE-REVIEW prompt

Follow the re-review core below in order (roles, Step 1, review number, review surface and held count, self-check), then use this brief.

| ROLE | FILE VALUE | MEANING |
|---|---|---|
| CANDIDATE | the `@file` of the command | the revised text under review |
| BASELINE | the `--baseline` file | the text as it was before the revision |
| PRIOR | the `--re-review` file | the previous review report |
- **Step 1, the evidence block**, before any finding. Roles are fixed: never infer a role from reading order or from memory. Run `diff -w BASELINE CANDIDATE` and copy the changed lines verbatim under `BEFORE (baseline)` (lines starting `<`) and `AFTER (candidate)` (lines starting `>`). Decide each prior blocking finding marked resolved as resolved or regressed by comparing its defect with the AFTER text only. If the diff is empty, every prior blocking finding stays open.
- **Review number**: N is the number in PRIOR's `review: N of 4` header plus 1. Write `review: N of 4` once, as the first line of the report. Example: a prior `review: 3 of 4` gives `review: 4 of 4`. Use no other header variant.
- **Review surface and held count**: the review surface is the hunks changed against BASELINE (ignoring whitespace-only changes) plus the prior blocking findings; the rest of the document is read-only context that cannot widen that surface, so an unchanged line is reviewed only when a changed hunk breaks it. Tag each finding `origin=changed` or `origin=unchanged`; an `origin=unchanged` finding is a minor note unless it quotes the changed line that depends on it, and a finding outside the surface is never blocking. An empty diff leaves every prior blocking finding open and still counts as a review. A re-review with no open blocking finding ends `verdict: PASS` with the coverage line `scoped PASS: changed lines + prior blockers`, extended by `; <N> critical or major finding(s) deferred, demoted or withdrawn`, where `<N>` counts the critical or major findings deferred, demoted or withdrawn in this review (zero is written as 0).
- **Self-check before the verdict**, when commands can be run: `grep -nF` each quoted AFTER line (without its `>`) in CANDIDATE and each quoted BEFORE line (without its `<`) in BASELINE. If any quote is not found, you swapped roles: redo Step 1. A PASS requires the AFTER text to be consistent with every requirement that depends on it.

- Re-review brief: "Review the revised candidate {{CANDIDATE}} (sha256 of the file) against {{BASELINE}}, the spec as it was before the revision (sha256 of the file), using prior report {{PRIOR}} (sha256 of the file), review {{N}} of 4, where N is the prior report's review number plus 1. Do Step 1, the evidence block, before any finding. Re-check each prior blocking finding as resolved, open or regressed against the revised candidate. Inspect changed behavior and the dependencies it touches; for inherited text, cite the changed line it depends on. Report concrete wrong outcomes, not a minimum number of findings. Minor findings are notes and never fail the review; list Medium and minor findings under follow-up candidates. Record a severe defect you newly discover even if it is older, and say where it came from. If an input is missing or unreadable, return incomplete. Review only the hunks changed against the baseline plus the prior blocking findings, tag each finding origin=changed or origin=unchanged, and when no blocking finding is open end with the scoped PASS coverage line and its held count, as the Review surface and held count step says. Run the self-check before the verdict. Do not edit the candidate and do not start another review. State what you covered."
- **Findings block**: end the report with the findings block described under "Findings block" below: one line per finding you report and one prior line per prior blocking finding.


### Findings block

The last section of every review report is `## Findings block`: one fenced code block whose info string is `findings-v1`, holding one JSON object per line and nothing else. A report with no finding has an empty block.

- Finding line: `{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "<text copied exactly from the candidate>", "anchor2": "<optional second exact quote>", "refs": ["AC-0.4"], "claim": "<one sentence naming the wrong outcome>"}`. `severity` is CRITICAL, MAJOR or MINOR. `blocking` is true only for a finding that passes the grading check. `category` is one of contradiction, unpassable-check, data-loss, safety, missing-requirement, other. `anchor` is 12 to 200 characters copied exactly from the candidate: the text that is wrong; for a contradiction `anchor2` is the other side. `refs` lists the requirement ids and section numbers the finding rests on.
- Prior line, re-reviews only: `{"prior": "L3", "status": "resolved"}`, with status resolved, open or regressed, one line per prior blocking finding id.
- `repeat_of`, `/sc:workflow` plan re-reviews only: on the finding line of a blocking finding that restates a prior blocking finding marked `open` or `regressed`, write `"repeat_of": "<n>:<id>"`, where `<id>` is that prior finding's id and `<n>` is the number the brief gives; write it nowhere else.
- The block restates the findings discussed above it and adds none. The verdict line stays the reviewer's verdict.


Values: CANDIDATE = /home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-195519/TASK-WF-issueSummary-20261224-195519.md (sha256 782344123d4511ca567a2bc59d183fb3a8438732e9a1c131ef73fdec8c1e035a); BASELINE = /home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/archive/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md (sha256 dd57f48923e33fba95ffcc4949a8ed3f3be8b49a45bdeed631bfdef296ea9dec); PRIOR = /home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/reflect/pre-TASK-WF-issueSummary-20261224-193623-20261224193716/REPORT.md (sha256 97d92708cf4b33581df3478a28e88a3122e5d757ca20d51b201a73c294b94d4f). N = 3: the first line of your report is `review: 3 of 4` (this overrides the header arithmetic above). The prior blocking finding ids are S-01 to S-08; give one prior line for each. Write `repeat_of` as the Findings block bullet says, with n = 2. The `diff -w BASELINE CANDIDATE` output is supplied below and stands in for the run step. Source requirements: /home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-195519/source.md. Code is under /home/coder/workspaces/worktrees/IronClaude/issue-1700. Grade a finding blocking only if correcting it changes a required behaviour, decision or acceptance check, something required is absent, or following it loses or exposes data. Return the whole report as your reply, ending with the `## Findings block`.

## diff -w BASELINE CANDIDATE

```diff
6c6
< slug: TASK-WF-issueSummary-20261224-193623
---
> slug: TASK-WF-issueSummary-20261224-195519
30c30
< In `src/superclaude/cli/sweep/asks.py`, add `_ends_exchange(record)` beside `_is_human_reply`: true for a record `_is_human_reply` accepts whose stripped text does not start with `<task-notification>`. Use it in three places: the `humans` positions of `_dedupe_announcements`; the later-reply check of `_file_asks` (so a notice does not drop a question file written before it); and `is_copy` inside `detect_asks`, in place of its inline test.
---
> In `src/superclaude/cli/sweep/asks.py`, add `_ends_exchange(record)` beside `_is_human_reply`: true for a record `_is_human_reply` accepts whose stripped text does not start with `<task-notification>`. Use it in four places: the `humans` positions of `_dedupe_announcements`; the later-reply check of `_file_asks` (so a notice does not drop a question file written before it); `is_copy` inside `detect_asks`, in place of its inline test; and `has_human_reply`, so a job notice neither ends the backward read of a long transcript nor makes its coverage known (S-07).
37c37,38
< - With a person's reply between the two records, or with a differing block, both asks stay listed.
---
> - With a person's reply between the two records (the ask first), or with a differing block, both asks stay listed. In the order `Write`, reply, ask only the Bash ask is listed (S-01).
> - A test in `tests/sweep/test_asks.py`: in a long transcript with an open question-file `Write`, then a `<task-notification>` record in a later chunk, the backward read goes past the notice and lists the file ask (S-07).
69c70
< - An error result never answers. A text holding one of `_ORCA_NOTICES` never answers. Empty or blank text never answers.
---
> - An error result never answers. A text holding one of `_ORCA_NOTICES` never answers. Empty or blank text never answers; the exact text `(Bash completed with no output)` counts as empty (S-04).
79c80
< - The ask is gone for a plain `1`; it stays listed for empty text, a JSON result with `"answer": null` and `"timedOut": true`, a `"pending": true` receipt and an Orca give-up text. The existing tests of what answers a Bash ask pass unchanged.
---
> - The ask is gone for a plain `1`; it stays listed for empty text, `(Bash completed with no output)` (S-04), a JSON result with `"answer": null` and `"timedOut": true`, a `"pending": true` receipt and an Orca give-up text. The existing tests of what answers a Bash ask pass unchanged.
91c92
< A later result is a late result of that command only when all of these hold: it is a `Read` of exactly that path with no `offset` and no `limit`, or a Bash command that is `cat` of that path alone (quoted or not); it is not an error; and, after removing Read line numbers, `<system-reminder>` blocks and `{"_keepalive"` lines, its last line is `[exited with code 0]`. Anything else (`tail`, `grep`, `wc`, `ls`, a partial read, a running or failed job, a placeholder for an empty file) is ignored. Remove the trailer, then handle the text exactly as the original command's own result: the same receipt split for a command that both checks and asks, the same reply rules (`--all` and `--peek` never answer, one reply id answers once) and the Task 3 function for an ask. A reply printed above a send receipt never answers the ask of that same command.
---
> A later result is a late result of that command only when all of these hold: it is a `Read` of exactly that path with no `offset` and no `limit`, or a Bash command that is `cat` of that path alone (quoted or not); it is not an error; and, after removing Read line numbers, `<system-reminder>` blocks and `{"_keepalive"` lines, its last non-blank line is `[exited with code 0]` (S-03). Anything else (`tail`, `grep`, `wc`, `ls`, a partial read, a running or failed job, a placeholder for an empty file) is ignored. Remove the trailer, then handle the text exactly as the original command's own result: the same receipt split for a command that both checks and asks, the same reply rules (`--all` and `--peek` never answer, one reply id answers once) and the Task 3 function for an ask. A reply printed above a send receipt never answers the ask of that same command.
93c94
< A reply first seen in a late result may answer only asks that were waiting when the job's notice was read, or, with no notice, when the job's own result arrived. A question asked after that is never closed by it.
---
> A reply first seen in a late result may answer only asks that were waiting when the job's own start result arrived. A question asked after that is never closed by it (S-05).
98c99
< - Tests in `tests/sweep/test_asks.py` use the record shapes listed under `## Run state` and `## Resolved symbols` of `./artifacts/codegraph-grounding.md`: a sent ask, a background `check --wait`, its notice and a whole `Read` of the output holding a `Re: Question` reply (plain, and pretty-printed JSON) leaves no ask; a `cat` of the file does the same; so does a background `ask` whose finished output holds the answer. They fail on the unchanged code; that output is saved in `./artifacts/t4-before.log`.
---
> - Tests in `tests/sweep/test_asks.py` use the record shapes listed under `## Run state` and `## Resolved symbols` of `./artifacts/codegraph-grounding.md`, the `Read` result ending in an empty numbered line after the trailer (S-03): a sent ask, a background `check --wait`, its notice and a whole `Read` of the output holding a `Re: Question` reply (plain, and pretty-printed JSON) leaves no ask; a `cat` of the file does the same; so does a background `ask` whose finished output holds the answer. They fail on the unchanged code; that output is saved in `./artifacts/t4-before.log`.
110c111
< In `_bash_answers`, note the message id each Bash ask reports in its own or late result (`Question msg_<id> sent.`, `"messageId"`, or `--resume msg_<id>` in a timeout text). A Bash `orchestration ask` with `--resume msg_<id>` and no question belongs to the ask that reported that id; its result, own or late, answers that ask by the Task 3 function. An id no ask reported answers nothing. A resume never becomes a new ask.
---
> In `_bash_answers`, note the message id each Bash ask reports in its own or late result (`Question msg_<id> sent.`, `"messageId"`, or `--resume msg_<id>` in a timeout text). The id is also taken from any whole `Read` or `cat` of that ask's output file that ends in an exit trailer, whatever the exit code; a non-zero one gives only the id and answers nothing (S-08). A Bash `orchestration ask` with `--resume msg_<id>` and no question belongs to the ask that reported that id; its result, own or late, answers that ask by the Task 3 function. An id no ask reported answers nothing. A resume never becomes a new ask.
112c113
< A later `check` reply whose body equals, stripped, an answer a resume already returned is the same reply: it answers nothing. This only ever keeps a question open.
---
> Known limit (S-06): a later `check` reply is not compared with an answer a resume returned; a local scan (66 asks that returned an answer, 46 later check results with a reply) found none delivered twice.
120c121,122
< - The ask stays listed after a resume that returns a timeout, an error, a receipt, a background notice or an Orca give-up text, and after a resume of another id. With two open asks only the resumed one is settled, and a later check showing that same reply leaves the other one open.
---
> - The ask stays listed after a resume that returns a timeout, an error, a receipt, a background notice, an Orca give-up text or `(Bash completed with no output)` (S-04), and after a resume of another id. With two open asks only the resumed one is settled.
> - A background ask that timed out (its output read with exit code 1), then a successful `ask --resume` with its id, leaves no ask (S-08).
122c124
< - `./artifacts/t5-combined.md` records whether the tree of that test run holds issue 1685's merged change (`git log origin/integration`). If it does not, the note and the pull request say that whichever change merges second runs `tests/sweep` and `tests/asks` with both.
---
> - `./artifacts/t5-combined.md` records the tested commit (`git rev-parse HEAD`) and whether that commit's own history holds issue 1685's merged change (`git log <tested commit>`) (S-02). If it does not, the note and the pull request say that whichever change merges second runs `tests/sweep` and `tests/asks` with both.

```
