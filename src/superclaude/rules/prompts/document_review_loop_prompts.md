# Document Review Loop Prompts

Prompts for a coordinator that briefs a reviewer or a reviser in a document review loop (`/sc:spec-panel --mode critique`). This file is read on demand and never auto-loaded. `/sc:spec-panel` makes reading it a hard gate before a re-review and before any review or revise brief is written or accepted.

## When to use which prompt

| Situation | Prompt |
|---|---|
| First review of a document | FIRST-REVIEW prompt |
| Any re-review (review 2, 3 or 4) | RE-REVIEW prompt |
| After a review report with open blocking findings, to revise | REVISE prompt |

At `review: 4` with an open blocking finding the loop escalates to the user; no REVISE prompt and no fifth review.

## Values to fill

- `{{CANDIDATE}}`: the revised file under review, the `@file` of the command.
- `{{BASELINE}}`: the `--baseline` file.
- `{{PRIOR}}`: the `--re-review` file.
- `{{N}}`: the number in the prior report's `review: N of 4` header plus 1.
- `{{IDS}}`: the blocking finding ids listed in the report's `Reviser brief`, and only those.

A brief that names the roles differently, or does not name them, does not change them: the table in the re-review core below decides.

## Prompts

### FIRST-REVIEW prompt

Write `review: 1 of 4` once, as the first line of the report.

- **Grading check**, for each finding before you mark it blocking. Write the sentence "An implementer who follows the stated text as written builds X, and X is wrong because Y." Blocking needs a sentence that holds with no further assumption: two stated texts that contradict each other, a stated text that causes data loss or breaks a security or safety boundary, or a stated text that an acceptance criterion cannot pass. Grade it Medium when the sentence needs a guess that the implementer picks the worse of two readings the text allows, or when the finding is a requirement the document never states (a missing restriction, an undefined state, an unspecified edge case) rather than a stated text that does harm. A Medium finding goes under follow-up candidates even when its label is MAJOR.
- First-review brief: "Review the candidate {{CANDIDATE}} (sha256 of the file) against the requirements it states, review 1 of 4. Inspect behavior and the dependencies it touches. Report concrete wrong outcomes, not a minimum number of findings. Minor findings are notes and never fail the review; list Medium and minor findings under follow-up candidates. If an input is missing or unreadable, return incomplete. Do not edit the candidate and do not start another review. State what you covered."
- **Findings block**: end the report with the findings block described under "Findings block" below, one line per finding, blocking or not.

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

### REVISE prompt

- Revise brief: "Repair only the blocking findings {{IDS}} in the revised candidate {{CANDIDATE}}. Prefer deleting or narrowing text when the requirements are still met. Add no rule, mechanism or section that a listed finding does not call for, and cite the finding id on every addition. Report the byte size before and after, and the bytes added and deleted per finding id. End your output with the fix map: for each blocking finding id you applied, name the changed hunk you edited inside the reason of that id's line; for each id you did not apply, write a line with the action rejected (the only actions are applied and rejected, never declined) whose reason starts with declined <id> and says why it was declined, so a re-review can see which changed hunk answers which finding. Leave minor and Medium findings alone. Return the candidate once and do not award yourself a PASS."
- **Fix map**: end your output with the fix map described under "Fix map" below.

### Findings block

The last section of every review report is `## Findings block`: one fenced code block whose info string is `findings-v1`, holding one JSON object per line and nothing else. A report with no finding has an empty block.

- Finding line: `{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "<text copied exactly from the candidate>", "anchor2": "<optional second exact quote>", "refs": ["AC-0.4"], "claim": "<one sentence naming the wrong outcome>"}`. `severity` is CRITICAL, MAJOR or MINOR. `blocking` is true only for a finding that passes the grading check. `category` is one of contradiction, unpassable-check, data-loss, safety, missing-requirement, other. `anchor` is 12 to 200 characters copied exactly from the candidate: the text that is wrong; for a contradiction `anchor2` is the other side. `refs` lists the requirement ids and section numbers the finding rests on.
- Prior line, re-reviews only: `{"prior": "L3", "status": "resolved"}`, with status resolved, open or regressed, one line per prior blocking finding id.
- `repeat_of`, `/sc:workflow` plan re-reviews only: on the finding line of a blocking finding that restates a prior blocking finding marked `open` or `regressed`, write `"repeat_of": "<n>:<id>"`, where `<id>` is that prior finding's id and `<n>` is the number the brief gives; write it nowhere else.
- `regraded`, `/sc:workflow` plan re-reviews of a Simple plan only: a prior line may carry status `regraded` (`{"prior": "L3", "status": "regraded"}`) only on a Simple plan, only for a prior blocking finding whose only defect is test method, never for a Safety or data-loss finding. Pair each `regraded` prior line with exactly one finding line of severity MAJOR, `blocking` false, with an `anchor`, that carries `"regraded_of": "<n>:<id>"` (the same `n` rule as `repeat_of`) and is graded `Medium:`; the pair line never carries `repeat_of`. Write `regraded` and `regraded_of` nowhere else.
- The block restates the findings discussed above it and adds none. The verdict line stays the reviewer's verdict.

### Fix map

The reviser ends its output with `## Fix map`: one fenced code block whose info string is `fixmap-v1`, one JSON object per line, `{"id": "L3", "action": "applied", "reason": "<one sentence>"}`, with action applied or rejected, one line per blocking id in the brief. An applied line's one-sentence reason names the changed hunk the reviser edited; a rejected line's reason starts with `declined <id>` and says why it was declined, so a re-review can see which changed hunk answers which finding.

### Review panel

Run each review with the reviewers that `superclaude review panel resolve --run-id <loop id> --kind <first or re-review> --launch-role reflect-reviewer` prints (a panel for a first review, one reviewer for a re-review by default): each in a fresh context with the same brief, none seeing another's report or transcript. Merge the reports with `superclaude review merge`, also for a single reviewer; its merged report and the ledger it keeps give the verdict and the Reviser brief ids. After the reviser finishes, record its work before the next merge with `superclaude review ledger revise --ledger <ledger> --old <candidate before the revision> --new <candidate after it> --fixmap <the reviser's output>`: it moves the rows the reviser applied to `resolved_check`, the only state a clean re-review clears, so without it corrected findings stay open and the next review still fails. A merge refuses a round in which no reviewer produced a valid findings block; run that review again. Only these scripts change a finding's status. If the `superclaude` command is not installed, run one reviewer and say so in the loop summary. If it is installed but does not know `--launch-role`, stop and say to run `superclaude update`. If the resolve command fails in any other way, times out after 120 seconds or prints no readable JSON, the agent-file check has not passed: start no reviewer and report the review as not done.

Save the output of that command to `<ledger folder>/panel/resolution.json` (`<ledger folder>` is the folder that holds `<ledger>`) and start each reviewer by its `launch_route`: kind `agent` starts the agent type the route names, with no `model` argument; kind `alias` starts `reflect-reviewer` with the route's name as `model`. The brief says that its output format replaces the output table of that agent file, and that the report ends with the `findings-v1` block above. These reviewers have no shell: for a re-review, run `diff -w BASELINE CANDIDATE` yourself and put its output in the brief as the input of Step 1. If no printed reviewer starts, stop, report the review as not done and say that setting `SUPERCLAUDE_REVIEW_ENV=anthropic-only` runs it on Claude models. If only some start, continue and name the ones that failed. When a route has a `file`, name it: that project agent file or folder stopped the start. Never switch by yourself.

Record each printed reviewer with `superclaude review identity record --out <ledger folder> --run-id <loop id> --step document-loop --round <review number> --reviewer-id <id> --agent-id <agent id> --resolution <ledger folder>/panel/resolution.json` (a reviewer that failed also gets `--failure-reason <short code>`, and no `--agent-id` when it never started). Before `review merge`, run `superclaude review identity check --out <ledger folder> --run-id <loop id> --agent-id <agent id> --failed <reviewer id>`, repeating `--agent-id` for every started reviewer and `--failed` for every failed one, and run the repair command it prints for each gap. When a review is run again for the same review number because the merge refused it, record each new call with `--reask` (the one extra call for a broken findings block, stored as a second attempt). The log holds no third one: if that run is refused too, stop and report the review as not done. The class result it prints is ignored here: a re-review has one reviewer by design.

## Never

Never put "any finding of any severity is FAIL", "assume defects remain", a required number of findings, or "apply all findings" in a brief: a brief may narrow the command's scope but may not widen it or regrade a minor finding as blocking.
