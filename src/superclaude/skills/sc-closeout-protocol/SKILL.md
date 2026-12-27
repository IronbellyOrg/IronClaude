---
name: sc:closeout-protocol
description: "Behavioral protocol for /sc:closeout: after a pull request merged on the origin repo, settle its two items, the issue and the worker's Orca task. A script checks that the pull request really merged, the skill's own session decides whether the issue is done and writes a verdict, and scripts do every write with a read before it. Each item ends with a stated final status or an escalation that says why. Never leave an item silently in progress."
allowed-tools: Read, Write, Edit, Bash
---

<!-- Extended metadata (for documentation, not parsed):
category: workflow
complexity: standard
mcp-servers: []
-->

# /sc:closeout protocol

> Adapted from Jay Wedgeworth's `skills/closeout/SKILL.md` at https://github.com/Simple-With-Us/AI-Fleet-Coordinator (commit ec86182d70d5a77410774392439090f1e36ca367, 2026-11-05), Copyright 2026 Jay Wedgeworth, licensed under the Apache License, Version 2.0.
> Changed by IronClaude: see `PROVENANCE.md`.

The command (`~/.claude/commands/sc/closeout.md`) has already validated the arguments: `<PR>` (a number, `#number` or a URL of the origin repo) and the optional `--issue <N>` and `--dispatch <id>`. This skill runs after a merge, from a checkout of the origin repo, and settles two items for that pull request:

1. **The issue.** A model (this session) decides whether the issue is done and writes a verdict file; only a `done` verdict closes the issue. A `not_done` verdict leaves it open with one marked note of what remains and hands the unmet criteria back to the caller in the result. An unclear case is escalated.
2. **The worker's Orca task.** Set to completed, or escalated when Orca or its Run is not there.

Every status comes from a table in a script, from the verdict word and the read-backs. The words `Fixes`, `Closes` and `Refs` are read as data and decide nothing.

`<skill base>` below is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-closeout-protocol/` when installed; the project `.claude/skills/sc-closeout-protocol/` copy in a dev checkout). Read other skill files from the installed copy first and from the project copy second.

## Files of this skill

| Path (skill-relative) | Loaded or used |
|---|---|
| `LICENSE` | Apache License 2.0 of the two adopted files, kept verbatim |
| `PROVENANCE.md` | the source files, their commits and hashes, and what changed (kept as is, changed or dropped) |
| `refs/settle.md` | wave 2 and wave 3: the status tables, the closed `how` and `why` tokens, the escalation sentences, the hand-back sentence, the note's one sentence, "completed" and "deployed", the names rule |
| `refs/done-check.md` | wave 2 (b) only: how the model reads the evidence and writes the verdict |
| `refs/result.md` | wave 3: the result block, the check, the hand-back copy rules, how the orchestrator calls the scripts |
| `templates/closing-note.md` | rendered by `scripts/settle.sh issue` for a `done` verdict (the note on the issue) |
| `templates/done-verdict.md` | wave 2 (b): the stub the model copies and fills in |
| `templates/not-done-note.md` | rendered by `scripts/settle.sh issue` for a `not_done` verdict |
| `templates/precedent-note.md` | rendered by `scripts/settle.sh precedent`: the marked precedent comment on a solved issue |
| `templates/result.md` | wave 3: the fixed shape of the printed result block |
| `scripts/branch-landed.sh` | wave 1: the truth check (adopted from Jay Wedgeworth) |
| `scripts/settle.sh` | wave 2 and wave 3: the issue, audit, precedent, evidence, task, terminal and check steps |
| `scripts/deny-names.txt` | data read by `scripts/settle.sh`: the names no output may contain |

Every output file starts as a copy of its template (stub first) and is filled in place.

## Repository and GitHub call rules

- `<R>` is the `origin` repo, and nothing else is consulted: not `gh repo set-default`, not the fork-parent default, not a `--repo` flag of the command (there is none). Every `gh` call in the scripts names `--repo <R>`; this skill makes no `gh` call of its own except `gh auth status` and, only when no issue number is known, the one `gh pr view <PR> --repo <R>` of step (f). The `superclaude estimate record-time` command of step (f) makes its own read-only GitHub reads of the origin repo.
- Nothing is ever pushed to, fetched from or opened against any repo other than `origin`. The only fetch is the one inside `scripts/branch-landed.sh`.
- This skill's session writes one file itself, `done-verdict.md` in the private temporary directory that `settle.sh evidence` makes, and runs one command that saves the private working-time record of step (f) with its lock file; all are outside the checkout, so `git status` stays unchanged. Every write to GitHub or Orca is made by `scripts/settle.sh` (a note, a close, a task update) after a read.
- Completed means merged. Deployed means verified in the place it runs. This version never writes the word "deployed": no output of this skill or its scripts contains it, and a later change needs a recorded check (`refs/settle.md`).
- People are credited by name (their profile name, else their login). The agent and the model are never named, and the pull request title is never quoted (a title under 12 characters and 3 words is an ordinary word and may appear).
- The tools of this skill are `Read, Write, Edit, Bash`. The model's reading is bounded by a script: `settle.sh evidence` writes one file of fixed size (at most 30 comments, 10 pull requests, 100 file names each, 40 check results of the target pull request, 100 timeline events), and "read that file and `refs/done-check.md` and nothing else" is an instruction to this session, not a lock.
- Plain English, no em or en dashes, no secret printed or written.

## Waves

Run the waves in order. `<PR>` is the pull request number (the command gave it as a number, `#number` or a URL of the origin repo; use the number). `<N>` is the issue number.

1. **Wave 0, intake.** Read the arguments the command validated. Resolve `origin` (`git remote get-url origin`; no origin or a remote that is not GitHub is STOP `E-NO-ORIGIN`, and a URL naming another repo is STOP `E-FOREIGN-REPO`). Run `gh auth status` (failure is STOP `E-GH-AUTH`, before any other call). Check that `jq` is on the path (missing is STOP `E-NO-JQ`).
2. **Wave 1, truth check.** Run `<skill base>/scripts/branch-landed.sh <PR>` and keep its one line. Only `MERGED` goes on. Any other verdict (`OPEN`, `CLOSED`, `NONE`, `UNKNOWN`) is STOP `E-NOT-MERGED` with the verdict in the message: nothing is written, and the run ends with the result block, status `stopped`. Keep the `match=` value (`same`, `differs` or `unchecked`), the merger (`by=`), the merge commit and the base branch for the later steps and the block.
3. **Wave 2, settle.** `<M>` below is the `match=` value, passed as `--match <M>` to every step. With `differs` each step prints `escalated why=merge_differs` and writes nothing, so the rule lives in the script. After that check, each step that reads the pull request prints `escalated why=not_merged` and changes nothing on GitHub or in Orca when the pull request has not merged, also when the step is run by hand; the order inside a step has exceptions, listed in full in `refs/settle.md` section 2, among them `evidence`, which first makes its temporary folder and reads the issue, and `task` without `--dispatch` and without `--issue-done`, which prints `not_reached` before it reads the pull request. A step that escalates does not stop the next one.
   - **(a) The find pass.** `<skill base>/scripts/settle.sh issue <PR> [--issue <N>] --match <M>` with no `--verdict`. Its line either ends the issue item (closed issue, a marker note, reopened, no issue, `merge_differs`) or says `why=no_verdict` with `n=<N>` for an open issue, which means the done-check is needed.
   - **(b) The done-check, only when (a) said `no_verdict` for an open issue and `<M>` is not `differs`.** Run `<skill base>/scripts/settle.sh evidence <PR> --issue <N>`; its `EVIDENCE` line gives `dir=<path>`, a private temporary directory outside the checkout. Read `<dir>/evidence.md` and `refs/done-check.md` and nothing else, and run no `gh` or `git` command of your own. Copy `templates/done-verdict.md` to `<dir>/done-verdict.md` (stub first), investigate, and fill it in place, listing what you checked in every verdict. Then run `settle.sh issue <PR> --issue <N> --verdict <dir>/done-verdict.md --dir <dir> --match <M> --what "<one plain sentence>"`, where the sentence follows the note rule of `refs/settle.md` (about the pull request's files, 25 words at most, no title, no name, no dash). When `evidence` prints `EVIDENCE fail why=gh_failed` there is no verdict file to write: make the next `issue` call without `--verdict`, which gives `no_verdict`, and do not retry the reads.
   - **(c) Task.** Run `settle.sh task <PR> [--issue <N>] [--issue-done] [--dispatch <id>] --match <M>`. `--match differs` is checked first. Pass `--dispatch` when it was given to the command: that dispatch's task is completed whatever the verdict. Without it the task is found by its title `<owner>/<repo>#<N>` (so pass `--issue <N>` whenever an issue number exists), and only when the issue item ended closed by a done verdict: pass `--issue-done` exactly when the `ISSUE` line is `settled how=closed_now`, or `already_final how=already_closed` with `note=posted` or `note=already_there`. Without `--dispatch` and without `--issue-done` (a `not_done` or unclear verdict, or no verdict) the script prints `escalated why=not_reached` and chooses no task, because a pull request can name any issue number. The title must match exactly one task that is not yet final (none is `none_found`, several are `escalated why=task_lookup_failed`). When no issue number exists (`no_issue_named`, `several_issues`, `not_an_issue` or `issue_lookup_failed`), the task item is not reached unless `--dispatch` was given: set such an item to `escalated why=not_reached` yourself (sentence in `refs/settle.md`).
   - **(d) The audit, only when the `ISSUE` line shows `links=closing` and `<M>` is not `differs`.** The issue may be open, already closed (by the merge or by a person) or closed by this run; the audit reads the link and the verdict and never the state. If (b) ran, reuse its `<dir>` and its verdict file. Otherwise run `settle.sh evidence <PR> --issue <N>`, copy and fill `templates/done-verdict.md` in `<dir>/done-verdict.md` as in (b), then run `settle.sh audit <PR> --issue <N> --verdict <dir>/done-verdict.md --dir <dir> --match <M>`. When `evidence` prints `EVIDENCE fail why=gh_failed` there is no verdict file to write: skip the audit and print `audit: not_run`; the `check` step is not affected. Its `AUDIT` line, `AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none`, goes into the `audit` field of the result (`refs/result.md`). The status is `clear` (`how=not_closing` or `how=done`), `flagged` (`how=remaining`, ending `remaining=<k>`) or `escalated` (`why=<token>`, one of `issue_lookup_failed`, `no_verdict`, `unclear`, `merge_differs`, `not_merged`, `no_issue_named`, `several_issues` or `not_an_issue`); `refs/settle.md` section 2 has the shapes. The audit only reports: it writes nothing, never changes the `ISSUE` line, the issue or the task, and the words `Fixes`, `Closes` and `Refs` still decide no item status. A `flagged` line (`remaining=<k>`) means the pull request named the issue with a closing word while the done-check lists `<k>` criteria not delivered.
   - **(d2) Precedent.** Run `<skill base>/scripts/settle.sh precedent <PR> --issue <N> [--verdict <D>/done-verdict.md] [--dir <D>] --match <M> --kind <slug> --area <area> --what "<one plain sentence>"` after step (d), on every run that did not stop and whose `ISSUE` line has an `n=<N>`. Skip it when `<M>` is `differs`. Pass `--verdict` and `--dir` when the run has a verdict file (the `<D>` of step (b) or (d)); when the run has none (the issue was already closed and no verdict was written), pass neither: that is Form M, where a done marker note that counts is the proof. Take `--kind` from the suggested words in `refs/settle.md` section 3 and `--area` from the area words there, and give `--what` as one plain sentence about the pull request's files under the note rule of step (b). When the issue is closed as completed, the proof holds and no person reopened it, the step posts one marked comment (the precedent entry: the merged pull request's files and tests, which a later `/sc:issue` reads) and prints one `PRECEDENT <status> n=<N> pr=<P> how=<token>` or `... why=<token>` line, always with exit 0; the statuses and tokens are in `refs/settle.md`. Its line goes into the `precedent` field of the result (`refs/result.md`). It is not an item: its line is never passed to `terminal` or `check`, a failure never changes the `ISSUE`, `TASK` or `TERMINAL` result, and the step never edits or deletes a comment.
   - **(e) Terminal.** Run `<skill base>/scripts/settle.sh terminal <PR> [--dispatch <id>] [--handback-clear] --match <M>` with, on standard input, every `ISSUE` line you got (in order), then the `TASK` line, then the `AUDIT` line when step (d) ran. Pass `--dispatch` and `--handback-clear` exactly when the command received them. The step ends the finished worker's terminal only after a done closeout of a merged pull request with no hand-back pending, and otherwise keeps it and says why. Its `TERMINAL` line goes into the `terminal` field of the result (`refs/result.md`). It is not an item: `check` does not read it, and a kept or failed terminal never changes the result status. Run it on every run that did not stop, so the block always says what happened to the terminal. The `PRECEDENT` line of step (d2) is never passed to it. The script calls `orca` itself; this skill never runs an Orca verb by hand.
   - **(f) Working time.** On every run that did not stop, when an issue number `<N>` is known (from `--issue`, or `n=` of an `ISSUE` line), run `superclaude estimate record-time <N>` once in the checkout, whatever the `ISSUE` line said, in the foreground and with the longest time limit the Bash tool allows, because it can read many session files. If the tool moves the command to the background, wait for it to end and print its line. Print its one `RECORD` line just before the result block. When it returns no `RECORD` line for any reason (it cannot start, it is cut off, or the installed `superclaude` does not have the command yet), print `RECORD failed issue=<N> cause=no_line` instead. It reads this computer's saved session timestamps, never their text, and the issue's public dates, and saves one private working-time record (and an empty lock file) under the user's state folder, by default `~/.local/state/superclaude/worktime/`, outside every checkout; it writes nothing on GitHub, in Orca or in ClickUp. An open issue, or one these sessions show no work on, saves nothing. It is not an item: `check` does not read it, and its line never changes the result status. With no known issue number, first run `gh pr view <PR> --repo <R> --json headRefName -q .headRefName` once and take `<N>` from `issue-<N>` in that branch name (at its start or after `/`, `_` or `-`, and followed by `-` or the end); when the name holds no such number print `RECORD none issue=unknown cause=no_issue`, and when the call fails print `RECORD failed issue=unknown cause=read_failed`.
4. **Wave 3, check and return.** Load `refs/result.md` and `templates/result.md`. Run `<skill base>/scripts/settle.sh check`, giving it the two item lines (`ISSUE`, `TASK`) on standard input; the `PRECEDENT` line is not one of them and is never passed to `check`. Fill the `terminal` field from the `TERMINAL` line of step (e) and the `precedent` field from the `PRECEDENT` line of step (d2) (`not_run` when it did not run); the check reads neither. On `CHECK_FAIL <item>` set that item to `escalated why=not_reached` and the result status to `partial`; never print an item with no final status. Print the one result block of `templates/result.md`, filled in. For an issue line `settled ... how=left_open`, or an `audit` that is `flagged` (`refs/result.md`, the hand-back section), copy the hand-back values as `refs/result.md` says (`issue.remaining[]` from the unmet criteria of the verdict file, `issue.remaining_file`, `issue.handback_text`) and leave the temporary directory in place; do not delete it.

## Return contract

Print the result block last, also after a stop. It is printed from wave 0 on: a STOP in wave 0 or wave 1 prints the block with `status: stopped`, the STOP code in `stop`, and `null` in the two item fields (the exact rules are in `refs/result.md`). A usage stop of the command (a bad or missing argument) prints only the usage, before this skill starts, and no block. The block is the only output besides the one `RECORD` line of step (f), printed just before it: there is no second summary. `status: complete` means no item is `escalated`; `partial` means at least one is, and each has its fixed sentence in `escalations`; `stopped` means the verdict is not `MERGED` or a STOP code fired. The block never names the agent or the model. It also holds the `audit` field of step (d) (`not_run` when the step did not run) and the `precedent` field of step (d2) (`not_run` when the step did not run); the audit and the precedent step are not items and never change `status`.

## Error handling

| Scenario | Behavior |
|---|---|
| Bad or missing arguments | The command STOPs with usage before Activation; no block |
| No `origin`, or `origin` is not GitHub | STOP `E-NO-ORIGIN` |
| A URL naming another repo | STOP `E-FOREIGN-REPO` |
| `gh auth status` fails | STOP `E-GH-AUTH`, before any other call |
| `jq` missing | STOP `E-NO-JQ` |
| Verdict `OPEN`, `CLOSED` (closed without merge), `NONE` or `UNKNOWN` (`gh_failed`, `bad_json`) | STOP `E-NOT-MERGED` with the verdict in the message; no write; status `stopped` |
| No issue qualifies (`ISSUE escalated why=no_issue_named`) | Code `E-NO-ISSUE`, not a stop: nothing is written to any issue; the task is not reached unless `--dispatch` was given |
| `why=several_issues`, `why=not_an_issue`, `why=issue_lookup_failed` | Not a stop: the issue item is `escalated`, nothing is written to the issue, the sentence is in `refs/settle.md` |
| The done-check gives `not_done` | Not an escalation: `ISSUE settled how=left_open remaining=<k>`, one marked note, the issue is never closed; the block hands back (`issue.handback: remaining`); the task is completed only through `--dispatch` (otherwise `why=not_reached`) |
| `why=unclear` (verdict `unclear_escalate`) or `why=no_verdict` (no usable verdict) | Not a stop: the issue item is `escalated`, nothing is written to the issue; the task is completed only through `--dispatch` (otherwise `why=not_reached`) |
| `why=reopened`, or `why=issue_lookup_failed` from the reopen guard or the permission lookup of a marker's author | Not a stop: the issue item is `escalated`, nothing is written |
| `match=differs` (`why=merge_differs`) | Not a stop: both items are `escalated`, nothing is written, status `partial` |
| `why=not_merged` (a hand-run step on a pull request whose `mergedAt` is empty) | Not a stop: that item is `escalated`, nothing is written or changed, the sentence is in `refs/settle.md` |
| `why=note_failed` (the note was not posted or its marker was not read back) | Not a stop: the issue is not closed; the task item still runs |
| `why=close_failed` | Not a stop: one note is on the open issue; a rerun closes it and posts no second note |
| Task: `why=no_orca`, `why=no_orca_run`, `why=task_lookup_failed` (also for several matching tasks) or `why=write_failed` | Not a stop: that item is `escalated` with its sentence |
| Task: no `--dispatch` and no `--issue-done` (`why=not_reached`) | Not a stop: no task is chosen by its title; a person settles it from the coordinator's session, or runs closeout again with `--dispatch` |
| `AUDIT escalated` (its tokens are in `refs/settle.md` section 2) | Not a stop and not an item: the `audit` field carries `escalated why=<token>`, nothing is written, the status does not change |
| `PRECEDENT recorded` (`how=posted`) and `PRECEDENT already_present` (`how=already_there`) | Not a stop and not an item: one marked precedent comment is on the issue (this run's, or one that was already there); the `precedent` field carries the line |
| `PRECEDENT conflict` (`why=differing_payload`) | Not a stop and not an item: a trusted comment of the same key holds another payload, nothing is posted, nobody edits it automatically |
| `PRECEDENT not_written` with `why=merge_differs`, `why=not_merged`, `why=not_closed`, `why=not_completed`, `why=no_issue`, `why=no_proof`, `why=not_done`, `why=stale_evidence`, `why=reopened`, `why=too_large` or `why=refused_text` | Not a stop and not an item: the entry was not written, nothing was posted, exit 0; the `precedent` field carries the line |
| `PRECEDENT failed` with `why=bad_merge_commit`, `why=read_failed`, `why=timeline_unavailable`, `why=note_failed` or `why=read_back_mismatch` | Not a stop and not an item: a read or the post failed, so the entry may be missing; the `ISSUE`, `TASK` and `TERMINAL` lines and the status do not change, and a rerun repairs it after reading the comments |
| `settle.sh check` prints `CHECK_FAIL <item>` | Set that item to `escalated why=not_reached`, status `partial` (`why=not_reached` is also the value for an item wave 2 did not reach) |
| `settle.sh` prints `SETTLE_FAIL <reason>` (exit 2, bad arguments or a directory that cannot be made) | Treat the item as `escalated why=not_reached` and print the reason in `escalations` |

## Will Do

- Resolve the repo from `origin` only and pass it on every `gh` call.
- Read the pull request state first and act only on `MERGED`.
- Decide whether the issue is done by reading its own criteria against what the pull request and its linked pull requests delivered, writing the verdict into the fixed-shape file.
- Close an open issue once, only after a `done` verdict, with a note that says why and names who merged, crediting people by name; after a done closeout, post one more marked comment on the closed issue (the precedent entry with the pull request's files and tests), only once and never edited.
- Leave an issue that is not done open with one short marked note of what remains, and return the unmet criteria in the result for the orchestrator to continue the work.
- Escalate only a case it still cannot tell after investigating.
- Settle the task by read-then-write, or escalate with the reason.
- Release the finished worker's terminal after a done closeout, or keep it and say why, in the `terminal` field of the result.
- Print the result block last, also after a stop.

## Will Not Do

- Merge, push, commit, stage or delete a branch or a worktree.
- Use commit ancestry or a two-dot diff.
- Decide whether an issue is done by matching the words `Fixes`, `Closes` or `Refs`.
- Write a status or an escalation sentence, or run a `gh` command of its own while judging (it reads the evidence file only).
- Close an issue that is already closed or that a person reopened after its note.
- Write the word "deployed".
- Edit or delete any comment or text on GitHub, or reopen an issue.
- Stop, abandon or message a worker or its Dispatch, or release a worker's terminal in any way other than `settle.sh terminal`. Under the owner's standing order of 2026-12-04 (O9) that step releases only the one Dispatch passed as `--dispatch`, with Orca's release operation, only after a done closeout of a merged pull request with no hand-back pending, and never ends a terminal with the terminal close command.
- Start the work that a not-done issue still needs (a worker, a plan or a Dispatch) or count rounds of hand-backs.
- Write a report file by hand.
- Name the agent or the model, or quote the pull request title.
- Ask the person a question.
- Start a worker agent.
- Pass an Orca link flag, or call `orca` anywhere but in `settle.sh task` and `settle.sh terminal`.
- Print or write a secret.
