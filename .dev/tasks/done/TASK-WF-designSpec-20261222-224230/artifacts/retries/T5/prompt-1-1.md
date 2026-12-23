9fff1513125ddc1d2423bbf183cd0e5bf79698d4
Review one task for spec compliance.

Task brief: ## Task 5: Regenerate the plugin copies of the closeout skill and command

Covers: REQ-1456002

Depends on: Task 4

Run `make build-plugin` so the copies under `plugins/superclaude/skills/sc-closeout-protocol/` and `plugins/superclaude/commands/closeout.md` equal their sources, then run `make sync-dev` and `make verify-sync`. Never stage the synced copies of the skills, agents, commands, hooks or templates; the `src/` and `plugins/` files are the ones that change.

Acceptance criteria:
- `tests/commands/test_closeout_command.py::test_closeout_plugin_mirror_is_a_byte_copy_of_src` passes.
- `make verify-sync` reports that the source and synced copies agree.
- `git status --short` shows changes only under `src/`, `plugins/`, `tests/` and `.dev/`.
Global constraints: - Closeout never commits, stages, pushes or writes a repository file; the new step only posts a GitHub comment through `gh issue comment` and edits or deletes no comment. Create keeps screening and judging every flagged issue at every depth: Waves 1, 1a and 1b of `src/superclaude/skills/sc-issue-protocol/refs/create.md` and the pins at `tests/skills/test_issue_protocol.py:2163-2201` stay unchanged.
- The issue's create criterion as written (one worker instead of six, skipping the related-issue judge) is not delivered, because it cannot hold with the rule above. The plan delivers the amended form from `./source.md` section 9 (a matching precedent removes the missing-flag chooser and puts the precedent's file and test lists into the body). The pull request for this plan therefore says `Refs`, not `Fixes`, until the owner amends that criterion and the acceptance pair of `./source.md` section 7 has been run by the coordinator (it posts to GitHub and is not part of this plan; Task 14 hands it over). Owner decision 2 of `./source.md` section 9 (a second structured marked comment on a solved issue) does not block the plan: Task 4 names the new comment kind in the closeout Will Do bullet.
- Phase 0 of `./source.md` section 7 (read-only checks of the open items) is folded into the tasks that use each item, because a task that only reads is not allowed: Task 7 records O2, O8 and O12 in `./artifacts/t7-open-items.md`, Task 8 records O4, Task 11 records O10, and Task 13 confirms O5; O3 and O7 keep the fallbacks the source declares (`files_truncated` and the warning path), and O1 is quoted as reported.
- No label, no data file in the repository, no cache, no change to any `src/superclaude/agents/` file, no new `/sc:issue` flag, and no change to `src/superclaude/commands/issue.md`.
- `src/superclaude/commands/closeout.md` must stay exactly 100 lines and free of the string `src/superclaude/`; its Will Do and Will Not Do bullets must equal those of `src/superclaude/skills/sc-closeout-protocol/SKILL.md`.
- Installed primitives never name a `src/superclaude/` path: the new reader is called as `"<skill base>/scripts/precedent_lookup.py"` in `refs/create.md` and `refs/claim.md`.
- Python runs only through `uv run`. After edits under `src/superclaude/`, run `make sync-dev` and `make verify-sync`; the synced copies are generated output that is never edited or staged by hand.
- A summary sentence in an entry never names a model: `src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt` refuses model names and `settle.sh` falls back to `<k> files changed.`.
- One rule for dropped paths in every file and every output (Tasks 9, 11, 12): a dropped path with the reason `missing` or `not_regular` is listed as `path (reason)`; a dropped path with the reason `unsafe` is counted only (`unsafe <n>`), including in `<D>/issue-body.md`.
Start sha: 9fff1513125ddc1d2423bbf183cd0e5bf79698d4
Diff against the start snapshot: diff --git a/plugins/superclaude/commands/closeout.md b/plugins/superclaude/commands/closeout.md
index 78f7122e9..6a8a62746 100644
--- a/plugins/superclaude/commands/closeout.md
+++ b/plugins/superclaude/commands/closeout.md
@@ -51,7 +51,7 @@ Print the usage block and stop, with no write, for: no `<PR>`; a `<PR>` that is
 
 ## Outputs
 
-One YAML result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It holds the verdict of the truth check, who merged, the status of the issue and the task, the unmet criteria when the issue is not done, an `audit` field (a merged pull request that names the issue with a closing word while the done-check lists criteria not delivered is flagged; the audit only reports), and one fixed sentence for each escalation. The skill writes its working files (an evidence file and a verdict file) in a private temporary directory outside the checkout and nothing else on disk.
+One YAML result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It holds the verdict of the truth check, who merged, the status of the issue and the task, the unmet criteria when the issue is not done, an `audit` field (a merged pull request that names the issue with a closing word while the done-check lists criteria not delivered is flagged; the audit only reports), a `precedent` field (the line of the one marked comment that records the solved issue's files), and one fixed sentence for each escalation. The skill writes its working files (an evidence file and a verdict file) in a private temporary directory outside the checkout and nothing else on disk.
 
 ## Boundaries
 
@@ -59,7 +59,7 @@ One YAML result block, printed last and also after a stop (a stop of the skill,
 - Resolve the repo from `origin` only and pass it on every `gh` call.
 - Read the pull request state first and act only on `MERGED`.
 - Decide whether the issue is done by reading its own criteria against what the pull request and its linked pull requests delivered, writing the verdict into the fixed-shape file.
-- Close an open issue once, only after a `done` verdict, with a note that says why and names who merged, crediting people by name.
+- Close an open issue once, only after a `done` verdict, with a note that says why and names who merged, crediting people by name; after a done closeout, post one more marked comment on the closed issue (the precedent entry with the pull request's files and tests), only once and never edited.
 - Leave an issue that is not done open with one short marked note of what remains, and return the unmet criteria in the result for the orchestrator to continue the work.
 - Escalate only a case it still cannot tell after investigating.
 - Settle the task by read-then-write, or escalate with the reason.
diff --git a/plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md b/plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md
index acc91577f..4cc83e1a3 100644
--- a/plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md
+++ b/plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md
@@ -83,6 +83,8 @@ Each upstream element has one row. The label is one of three words. `kept as is`
 
 Only what the issue asks for: `scripts/settle.sh` (the two settle steps (the issue and the task), the evidence read and the check), the templates, the refs, `scripts/deny-names.txt`, the done-check by a model's judgment, the command file, the never-as-worker entry, the registration edits and the tests.
 
+The precedent step (issue 1456, `settle.sh precedent` with `templates/precedent-note.md`, step (d2) of `SKILL.md`) is new code of this version and adopts nothing from the two upstream files, so it adds no row to the table of section 3.1: after a done closeout it posts one marked comment on the solved issue, with the merged pull request's files and tests, for a later `/sc:issue` to read.
+
 ## 5. Drift review
 
 Nothing is fetched automatically. To review drift, read the two upstream files at the commits above and compare them with the "Where it went" files by the rows in section 3. A later pin updates the table in section 1 in the same change that updates the adopted file.
diff --git a/plugins/superclaude/skills/sc-closeout-protocol/SKILL.md b/plugins/superclaude/skills/sc-closeout-protocol/SKILL.md
index 850b084b0..afd5407ac 100644
--- a/plugins/superclaude/skills/sc-closeout-protocol/SKILL.md
+++ b/plugins/superclaude/skills/sc-closeout-protocol/SKILL.md
@@ -36,9 +36,10 @@ Every status comes from a table in a script, from the verdict word and the read-
 | `templates/closing-note.md` | rendered by `scripts/settle.sh issue` for a `done` verdict (the note on the issue) |
 | `templates/done-verdict.md` | wave 2 (b): the stub the model copies and fills in |
 | `templates/not-done-note.md` | rendered by `scripts/settle.sh issue` for a `not_done` verdict |
+| `templates/precedent-note.md` | rendered by `scripts/settle.sh precedent`: the marked precedent comment on a solved issue |
 | `templates/result.md` | wave 3: the fixed shape of the printed result block |
 | `scripts/branch-landed.sh` | wave 1: the truth check (adopted from Jay Wedgeworth) |
-| `scripts/settle.sh` | wave 2 and wave 3: the issue, audit, evidence, task, terminal and check steps |
+| `scripts/settle.sh` | wave 2 and wave 3: the issue, audit, precedent, evidence, task, terminal and check steps |
 | `scripts/deny-names.txt` | data read by `scripts/settle.sh`: the names no output may contain |
 
 Every output file starts as a copy of its template (stub first) and is filled in place.
@@ -64,12 +65,13 @@ Run the waves in order. `<PR>` is the pull request number (the command gave it a
    - **(b) The done-check, only when (a) said `no_verdict` for an open issue and `<M>` is not `differs`.** Run `<skill base>/scripts/settle.sh evidence <PR> --issue <N>`; its `EVIDENCE` line gives `dir=<path>`, a private temporary directory outside the checkout. Read `<dir>/evidence.md` and `refs/done-check.md` and nothing else, and run no `gh` or `git` command of your own. Copy `templates/done-verdict.md` to `<dir>/done-verdict.md` (stub first), investigate, and fill it in place, listing what you checked in every verdict. Then run `settle.sh issue <PR> --issue <N> --verdict <dir>/done-verdict.md --dir <dir> --match <M> --what "<one plain sentence>"`, where the sentence follows the note rule of `refs/settle.md` (about the pull request's files, 25 words at most, no title, no name, no dash). When `evidence` prints `EVIDENCE fail why=gh_failed` there is no verdict file to write: make the next `issue` call without `--verdict`, which gives `no_verdict`, and do not retry the reads.
    - **(c) Task.** Run `settle.sh task <PR> [--issue <N>] [--issue-done] [--dispatch <id>] --match <M>`. `--match differs` is checked first. Pass `--dispatch` when it was given to the command: that dispatch's task is completed whatever the verdict. Without it the task is found by its title `<owner>/<repo>#<N>` (so pass `--issue <N>` whenever an issue number exists), and only when the issue item ended closed by a done verdict: pass `--issue-done` exactly when the `ISSUE` line is `settled how=closed_now`, or `already_final how=already_closed` with `note=posted` or `note=already_there`. Without `--dispatch` and without `--issue-done` (a `not_done` or unclear verdict, or no verdict) the script prints `escalated why=not_reached` and chooses no task, because a pull request can name any issue number. The title must match exactly one task that is not yet final (none is `none_found`, several are `escalated why=task_lookup_failed`). When no issue number exists (`no_issue_named`, `several_issues`, `not_an_issue` or `issue_lookup_failed`), the task item is not reached unless `--dispatch` was given: set such an item to `escalated why=not_reached` yourself (sentence in `refs/settle.md`).
    - **(d) The audit, only when the `ISSUE` line shows `links=closing` and `<M>` is not `differs`.** The issue may be open, already closed (by the merge or by a person) or closed by this run; the audit reads the link and the verdict and never the state. If (b) ran, reuse its `<dir>` and its verdict file. Otherwise run `settle.sh evidence <PR> --issue <N>`, copy and fill `templates/done-verdict.md` in `<dir>/done-verdict.md` as in (b), then run `settle.sh audit <PR> --issue <N> --verdict <dir>/done-verdict.md --dir <dir> --match <M>`. When `evidence` prints `EVIDENCE fail why=gh_failed` there is no verdict file to write: skip the audit and print `audit: not_run`; the `check` step is not affected. Its `AUDIT` line, `AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none`, goes into the `audit` field of the result (`refs/result.md`). The status is `clear` (`how=not_closing` or `how=done`), `flagged` (`how=remaining`, ending `remaining=<k>`) or `escalated` (`why=<token>`, one of `issue_lookup_failed`, `no_verdict`, `unclear`, `merge_differs`, `not_merged`, `no_issue_named`, `several_issues` or `not_an_issue`); `refs/settle.md` section 2 has the shapes. The audit only reports: it writes nothing, never changes the `ISSUE` line, the issue or the task, and the words `Fixes`, `Closes` and `Refs` still decide no item status. A `flagged` line (`remaining=<k>`) means the pull request named the issue with a closing word while the done-check lists `<k>` criteria not delivered.
-   - **(e) Terminal.** Run `<skill base>/scripts/settle.sh terminal <PR> [--dispatch <id>] [--handback-clear] --match <M>` with, on standard input, every `ISSUE` line you got (in order), then the `TASK` line, then the `AUDIT` line when step (d) ran. Pass `--dispatch` and `--handback-clear` exactly when the command received them. The step ends the finished worker's terminal only after a done closeout of a merged pull request with no hand-back pending, and otherwise keeps it and says why. Its `TERMINAL` line goes into the `terminal` field of the result (`refs/result.md`). It is not an item: `check` does not read it, and a kept or failed terminal never changes the result status. Run it on every run that did not stop, so the block always says what happened to the terminal. The script calls `orca` itself; this skill never runs an Orca verb by hand.
-4. **Wave 3, check and return.** Load `refs/result.md` and `templates/result.md`. Run `<skill base>/scripts/settle.sh check`, giving it the two item lines (`ISSUE`, `TASK`) on standard input. Fill the `terminal` field from the `TERMINAL` line of step (e); the check does not read it. On `CHECK_FAIL <item>` set that item to `escalated why=not_reached` and the result status to `partial`; never print an item with no final status. Print the one result block of `templates/result.md`, filled in. For an issue line `settled ... how=left_open`, or an `audit` that is `flagged` (`refs/result.md`, the hand-back section), copy the hand-back values as `refs/result.md` says (`issue.remaining[]` from the unmet criteria of the verdict file, `issue.remaining_file`, `issue.handback_text`) and leave the temporary directory in place; do not delete it.
+   - **(d2) Precedent.** Run `<skill base>/scripts/settle.sh precedent <PR> --issue <N> [--verdict <D>/done-verdict.md] [--dir <D>] --match <M> --kind <slug> --area <area> --what "<one plain sentence>"` after step (d), on every run that did not stop and whose `ISSUE` line has an `n=<N>`. Skip it when `<M>` is `differs`. Pass `--verdict` and `--dir` when the run has a verdict file (the `<D>` of step (b) or (d)); when the run has none (the issue was already closed and no verdict was written), pass neither: that is Form M, where a done marker note that counts is the proof. Take `--kind` from the suggested words in `refs/settle.md` section 3 and `--area` from the area words there, and give `--what` as one plain sentence about the pull request's files under the note rule of step (b). When the issue is closed as completed, the proof holds and no person reopened it, the step posts one marked comment (the precedent entry: the merged pull request's files and tests, which a later `/sc:issue` reads) and prints one `PRECEDENT <status> n=<N> pr=<P> how=<token>` or `... why=<token>` line, always with exit 0; the statuses and tokens are in `refs/settle.md`. Its line goes into the `precedent` field of the result (`refs/result.md`). It is not an item: its line is never passed to `terminal` or `check`, a failure never changes the `ISSUE`, `TASK` or `TERMINAL` result, and the step never edits or deletes a comment.
+   - **(e) Terminal.** Run `<skill base>/scripts/settle.sh terminal <PR> [--dispatch <id>] [--handback-clear] --match <M>` with, on standard input, every `ISSUE` line you got (in order), then the `TASK` line, then the `AUDIT` line when step (d) ran. Pass `--dispatch` and `--handback-clear` exactly when the command received them. The step ends the finished worker's terminal only after a done closeout of a merged pull request with no hand-back pending, and otherwise keeps it and says why. Its `TERMINAL` line goes into the `terminal` field of the result (`refs/result.md`). It is not an item: `check` does not read it, and a kept or failed terminal never changes the result status. Run it on every run that did not stop, so the block always says what happened to the terminal. The `PRECEDENT` line of step (d2) is never passed to it. The script calls `orca` itself; this skill never runs an Orca verb by hand.
+4. **Wave 3, check and return.** Load `refs/result.md` and `templates/result.md`. Run `<skill base>/scripts/settle.sh check`, giving it the two item lines (`ISSUE`, `TASK`) on standard input; the `PRECEDENT` line is not one of them and is never passed to `check`. Fill the `terminal` field from the `TERMINAL` line of step (e) and the `precedent` field from the `PRECEDENT` line of step (d2) (`not_run` when it did not run); the check reads neither. On `CHECK_FAIL <item>` set that item to `escalated why=not_reached` and the result status to `partial`; never print an item with no final status. Print the one result block of `templates/result.md`, filled in. For an issue line `settled ... how=left_open`, or an `audit` that is `flagged` (`refs/result.md`, the hand-back section), copy the hand-back values as `refs/result.md` says (`issue.remaining[]` from the unmet criteria of the verdict file, `issue.remaining_file`, `issue.handback_text`) and leave the temporary directory in place; do not delete it.
 
 ## Return contract
 
-Print the result block last, also after a stop. It is printed from wave 0 on: a STOP in wave 0 or wave 1 prints the block with `status: stopped`, the STOP code in `stop`, and `null` in the two item fields (the exact rules are in `refs/result.md`). A usage stop of the command (a bad or missing argument) prints only the usage, before this skill starts, and no block. The block is the only output: there is no second summary. `status: complete` means no item is `escalated`; `partial` means at least one is, and each has its fixed sentence in `escalations`; `stopped` means the verdict is not `MERGED` or a STOP code fired. The block never names the agent or the model. It also holds the `audit` field of step (d) (`not_run` when the step did not run); the audit is not an item and never changes `status`.
+Print the result block last, also after a stop. It is printed from wave 0 on: a STOP in wave 0 or wave 1 prints the block with `status: stopped`, the STOP code in `stop`, and `null` in the two item fields (the exact rules are in `refs/result.md`). A usage stop of the command (a bad or missing argument) prints only the usage, before this skill starts, and no block. The block is the only output: there is no second summary. `status: complete` means no item is `escalated`; `partial` means at least one is, and each has its fixed sentence in `escalations`; `stopped` means the verdict is not `MERGED` or a STOP code fired. The block never names the agent or the model. It also holds the `audit` field of step (d) (`not_run` when the step did not run) and the `precedent` field of step (d2) (`not_run` when the step did not run); the audit and the precedent step are not items and never change `status`.
 
 ## Error handling
 
@@ -93,6 +95,10 @@ Print the result block last, also after a stop. It is printed from wave 0 on: a
 | Task: `why=no_orca`, `why=no_orca_run`, `why=task_lookup_failed` (also for several matching tasks) or `why=write_failed` | Not a stop: that item is `escalated` with its sentence |
 | Task: no `--dispatch` and no `--issue-done` (`why=not_reached`) | Not a stop: no task is chosen by its title; a person settles it from the coordinator's session, or runs closeout again with `--dispatch` |
 | `AUDIT escalated` (its tokens are in `refs/settle.md` section 2) | Not a stop and not an item: the `audit` field carries `escalated why=<token>`, nothing is written, the status does not change |
+| `PRECEDENT recorded` (`how=posted`) and `PRECEDENT already_present` (`how=already_there`) | Not a stop and not an item: one marked precedent comment is on the issue (this run's, or one that was already there); the `precedent` field carries the line |
+| `PRECEDENT conflict` (`why=differing_payload`) | Not a stop and not an item: a trusted comment of the same key holds another payload, nothing is posted, nobody edits it automatically |
+| `PRECEDENT not_written` with `why=merge_differs`, `why=not_merged`, `why=not_closed`, `why=not_completed`, `why=no_issue`, `why=no_proof`, `why=not_done`, `why=stale_evidence`, `why=reopened`, `why=too_large` or `why=refused_text` | Not a stop and not an item: the entry was not written, nothing was posted, exit 0; the `precedent` field carries the line |
+| `PRECEDENT failed` with `why=bad_merge_commit`, `why=read_failed`, `why=timeline_unavailable`, `why=note_failed` or `why=read_back_mismatch` | Not a stop and not an item: a read or the post failed, so the entry may be missing; the `ISSUE`, `TASK` and `TERMINAL` lines and the status do not change, and a rerun repairs it after reading the comments |
 | `settle.sh check` prints `CHECK_FAIL <item>` | Set that item to `escalated why=not_reached`, status `partial` (`why=not_reached` is also the value for an item wave 2 did not reach) |
 | `settle.sh` prints `SETTLE_FAIL <reason>` (exit 2, bad arguments or a directory that cannot be made) | Treat the item as `escalated why=not_reached` and print the reason in `escalations` |
 
@@ -101,7 +107,7 @@ Print the result block last, also after a stop. It is printed from wave 0 on: a
 - Resolve the repo from `origin` only and pass it on every `gh` call.
 - Read the pull request state first and act only on `MERGED`.
 - Decide whether the issue is done by reading its own criteria against what the pull request and its linked pull requests delivered, writing the verdict into the fixed-shape file.
-- Close an open issue once, only after a `done` verdict, with a note that says why and names who merged, crediting people by name.
+- Close an open issue once, only after a `done` verdict, with a note that says why and names who merged, crediting people by name; after a done closeout, post one more marked comment on the closed issue (the precedent entry with the pull request's files and tests), only once and never edited.
 - Leave an issue that is not done open with one short marked note of what remains, and return the unmet criteria in the result for the orchestrator to continue the work.
 - Escalate only a case it still cannot tell after investigating.
 - Settle the task by read-then-write, or escalate with the reason.
diff --git a/plugins/superclaude/skills/sc-closeout-protocol/refs/result.md b/plugins/superclaude/skills/sc-closeout-protocol/refs/result.md
index 0d894ced9..acf5dc4a8 100644
--- a/plugins/superclaude/skills/sc-closeout-protocol/refs/result.md
+++ b/plugins/superclaude/skills/sc-closeout-protocol/refs/result.md
@@ -19,6 +19,7 @@ Print one YAML block last, also after a stop. It is the only output; there is no
 | `closeout.issue` | `number`, `status`, `detail`, `note`, `handback`, `remaining_file`, `remaining`, `handback_text` (below) |
 | `closeout.task` | `id`, `status`, `detail`, `dispatch` |
 | `closeout.terminal` | `status`, `detail`, `dispatch_id`, `handle`, `state` |
+| `closeout.precedent` | the precedent step of step (d2): `not_run`, or the `PRECEDENT` line in its short form `<status> how=<token>` or `<status> why=<token>` (below) |
 | `closeout.escalations` | one string per escalated item: `"<item>: <the fixed sentence>"` |
 | `closeout.stop` | the STOP code, or `null` |
 
@@ -28,6 +29,8 @@ The `audit` field (`closeout.audit`) is not an item: it adds no `escalations` en
 
 The `terminal` field (`closeout.terminal`) is the `TERMINAL` line of step (e) of the skill, split into its parts. `status` is `released`, `already_gone`, `kept`, `failed`, `not_applicable` or `null`. `detail` is the `how` or `why` token of the line. `dispatch_id`, `handle` and `state` copy `dispatch_id=`, `terminal=` and `state=` of the line; `none`, or a `state=` that the line does not carry, prints `null`. A STOP of the skill prints all five keys `null`, because no terminal step ran and nothing was observed (a usage stop of the command still prints no block). A `SETTLE_FAIL` of step (e) prints `status: kept` and `detail: not_reached`. The terminal is not an item, like `closeout.audit`: it adds no `escalations` entry and never turns `complete` into `partial`, also when its status is `failed`. `complete` means that both items settled; it does not mean that the terminal was released. A complete block can carry `failed` with `release_unknown`, and the block says so instead of hiding it. The meaning of each token is in `refs/settle.md`.
 
+The `precedent` field (`closeout.precedent`) is a scalar, not an item, like `closeout.terminal`: it adds no `escalations` entry, never turns `complete` into `partial` and never changes the `ISSUE`, `TASK` or `TERMINAL` result. It is `not_run` when step (d2) did not run (the run stopped before the issue item, `--match differs` was passed, or the `ISSUE` line has no issue number). Otherwise it is the `PRECEDENT` line without its first word and its `n=` and `pr=` values, so that `PRECEDENT recorded n=12 pr=34 how=posted` prints `recorded how=posted` and `PRECEDENT not_written n=12 pr=34 why=no_proof` prints `not_written why=no_proof`. The statuses and tokens are in `refs/settle.md`. A `SETTLE_FAIL` of step (d2) prints `not_run`. `check` and `terminal` never read the `PRECEDENT` line.
+
 An `escalations` entry is the fixed sentence from `refs/settle.md` for its `why` token. For `why=unclear` the sentence is followed by the verdict's `unsettled:` and `question:` lines, copied as they are; they are the only text in the block that the model wrote.
 
 ## complete, partial, stopped
@@ -64,6 +67,7 @@ The orchestrator may call the skill (`Skill sc:closeout-protocol`), which is the
 <S>settle.sh issue <PR> [--issue N] [--match M]                                 the find pass: no --verdict, one line
 <S>settle.sh evidence <PR> --issue N                                            one line with dir=D; writes the evidence file (read only)
 <S>settle.sh audit <PR> --issue N --verdict F --dir D [--match M]               one line, an AUDIT line; writes nothing
+<S>settle.sh precedent <PR> --issue N --match M [--verdict F --dir D] [--kind K] [--area A] [--what TEXT]   one line, a PRECEDENT line; exit 0; posts one comment
 <S>settle.sh issue <PR> --issue N --verdict F --dir D [--what TEXT] [--match M] one line
 <S>settle.sh task <PR> [--issue N] [--issue-done] [--dispatch ID | --title T] [--match M]  one line
 <S>settle.sh terminal <PR> [--dispatch ID] [--handback-clear] [--match M]       reads the ISSUE, TASK and AUDIT lines on standard input; one line
diff --git a/plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md b/plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md
index ba7fc1b55..3a79b102f 100644
--- a/plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md
+++ b/plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md
@@ -22,6 +22,7 @@ Each script step prints one stdout line: `<ITEM> <status> <key>=<value> ... how=
 | `ISSUE` | `ISSUE <status> n=<N> links=<closing, refs or none> how=<token> note=<posted, already_there or none>`; `why=<token>` replaces `how=<token>` when escalated; a `settled` line with `how=left_open` ends with `remaining=<k>`; an `already_final` line may end with `reason=<state reason read as data>` |
 | `TASK` | `TASK <status> id=<id> how=<token>` or `... why=<token>`; with `--dispatch` it carries `dispatch=<state read>` |
 | `TERMINAL` | `TERMINAL <status> dispatch_id=<ID or none> terminal=<HANDLE or none> how=<token>` or `... why=<token>`; a `state=<terminalState>` ends the line once the worker's row was read; the status is `released`, `already_gone`, `not_applicable`, `kept` or `failed` (below) |
+| `PRECEDENT` | `PRECEDENT <status> n=<N> pr=<P> how=<token>` or `... why=<token>`; the status is `recorded`, `already_present`, `conflict`, `not_written` or `failed`; exit 0 for every status (below) |
 | `EVIDENCE` | `EVIDENCE ok prs=<k> comments=<c> events=<e> truncated=<yes or no> dir=<path>`, `EVIDENCE escalated why=<merge_differs or not_merged>` or `EVIDENCE fail why=gh_failed` |
 | `CHECK` | `CHECK ok` or `CHECK_FAIL <item>` |
 
@@ -29,6 +30,8 @@ The audit step (`settle.sh audit`, step (d) of the skill) prints its own line, `
 
 The terminal step (`settle.sh terminal`, step (e) of the skill) prints one `TERMINAL` line and ends the finished worker's terminal only after a done closeout, or keeps it and says why. The key is `dispatch_id=` because `dispatch=` on the `TASK` line already means the Dispatch status. The status is one of five words: `released` (this run released the terminal and the read-back shows it released), `already_gone` (the terminal was already released, so nothing was called), `not_applicable` (no Dispatch was passed), `kept` (the terminal was left as it is, and the `why` token says why) and `failed` (the release was tried and did not end as released). Exit 0 for `released`, `already_gone`, `not_applicable` and `kept`; exit 1 for `failed`; bad arguments print `SETTLE_FAIL <reason>` and exit 2. The step reads the `ISSUE`, `TASK` and `AUDIT` lines on standard input, so a flag value cannot forge a receipt, and it releases only when all of these hold: the final `ISSUE` line proves the issue is done (`settled` with `how=closed_now`, or `already_final` with `how=already_closed` and `note=posted` or `note=already_there`, or `already_final` with `how=already_closed` and an `AUDIT clear` line with `how=done`, and never with `reason=NOT_PLANNED`); no hand-back is pending; the `TASK` line shows `dispatch=completed`; the caller passed `--handback-clear`; the pull request and the issue read again as merged and closed; and the worker's row is the only row of that Dispatch and offers the release. It calls Orca's release operation once, never retries it and never parses its answer: the read-back of the worker list decides. The closed `how` tokens are `released` and `already_released`. The closed `why` tokens are `no_dispatch` for `not_applicable`; for `kept` the 19 tokens the script prints (`merge_differs`, `receipt_invalid`, `not_done`, `unclear`, `done_unproven`, `handback_pending`, `audit_escalated`, `audit_missing`, `task_open`, `dispatch_not_completed`, `handback_unknown`, `not_merged`, `issue_changed`, `lookup_failed`, `no_orca`, `no_orca_run`, `identity_uncertain`, `shared_handle`, `not_releasable`) and `not_reached`, which only the skill sets and the script never prints; and for `failed` `release_unknown`, `release_failed` and `readback_failed`. Their meanings are in the terminal table of section 3. The `check` of `settle.sh` reads only the `ISSUE` and `TASK` lines and ignores a `TERMINAL` line.
 
+The precedent step (`settle.sh precedent`, step (d2) of the skill) is not an item and writes no status of the issue. After a done closeout it posts one comment on the closed issue: a plain-words section, the marker `<!-- sc:precedent v1 pr=<P> issue=<N> -->`, one fenced JSON block (the entry: the merged pull request's files and tests, its kind, area and mode, a one-line summary) and the closing marker. It prints one `PRECEDENT` line and always exits 0 (exit 2 only for bad arguments and for the failures every step shares, `SETTLE_FAIL no_jq`, `no_origin`, `mktemp_failed` and `deny_names_unreadable`), because a registry failure never changes the `ISSUE`, `TASK` or `TERMINAL` result. The status is one of five words: `recorded` (this run posted the comment and read it back with the same payload), `already_present` (a comment of the same key from a trusted author holds the same payload, so nothing was posted), `conflict` (such a comment holds another payload, so nothing was posted and nobody edits it), `not_written` (a check refused the entry before any post) and `failed` (a read or the post did not work, so the entry may be missing). A trusted author is one who passes the marker rule of the issue step (association `OWNER`, `MEMBER` or `COLLABORATOR`, then a permission of `admin`, `maintain`, `write` or `triage`). The repeat check leaves out the summary and the closing date, which a later run words again; the read-back after a post compares the whole payload. The step never edits or deletes a comment, never retries a post, and runs no `git` command. `check` reads only the `ISSUE` and `TASK` lines and `terminal` reads only the `ISSUE`, `TASK` and `AUDIT` lines, so the `PRECEDENT` line is never passed to either. The `precedent` field of the result block is `not_run` or this line in its short form `<status> how=<token>` or `<status> why=<token>`. The closed `how` and `why` tokens, each with its status word, are in the table of section 3.
+
 Closed sets of `how` tokens: issue `closed_now`, `already_closed`, `left_open`; task `completed`, `already_completed`, `already_failed`.
 
 Closed sets of `why` tokens: issue `no_issue_named`, `several_issues`, `not_an_issue`, `issue_lookup_failed`, `no_verdict`, `unclear`, `reopened`, `note_failed`, `close_failed`; task `no_orca`, `no_orca_run`, `task_lookup_failed`, `write_failed`; for both items `merge_differs` and `not_merged`; for any item `not_reached` (the skill sets it when the check fails an item). The evidence step alone also prints `gh_failed`.
@@ -95,6 +98,39 @@ No terminal token is an escalation, so none has an escalation sentence and none
 | terminal | `release_failed` | The release call failed, or the read-back shows the terminal is not released, so the status is `failed`. |
 | terminal | `readback_failed` | The release call returned but the worker list could not be read afterwards, so the status is `failed` and nobody knows if the terminal is released. |
 
+### The precedent tokens
+
+No precedent token is an escalation, so none has an escalation sentence and none is read by `settle.sh check`. Each row says in plain words what the token means and gives the status word of the `PRECEDENT` line that carries it; the first cell is `precedent`. `bad_merge_commit`, `read_failed`, `timeline_unavailable`, `note_failed` and `read_back_mismatch` print the status `failed`, and the other refusals print `not_written`. A test reads the status word of each row against `scripts/settle.sh`.
+
+| Item | Token | Status | Meaning |
+|---|---|---|---|
+| precedent | `posted` | `recorded` | This run posted the comment and read it back with the same payload. |
+| precedent | `already_there` | `already_present` | A comment of the same key from a trusted author already holds the same payload, so nothing was posted. |
+| precedent | `differing_payload` | `conflict` | A comment of the same key from a trusted author holds another payload, so nothing was posted and nobody edits it. |
+| precedent | `merge_differs` | `not_written` | The merge changed different files than the pull request held. |
+| precedent | `not_merged` | `not_written` | The pull request has not merged. |
+| precedent | `not_closed` | `not_written` | The issue is not closed. |
+| precedent | `not_completed` | `not_written` | The issue was closed for another reason than completed. |
+| precedent | `no_issue` | `not_written` | No issue number was passed, or it is the pull request's own number. |
+| precedent | `no_proof` | `not_written` | Neither a done verdict of this run nor a done note that counts proves the issue is done. |
+| precedent | `not_done` | `not_written` | The verdict of this run says the issue is not done or unclear, whatever an older done note says. |
+| precedent | `stale_evidence` | `not_written` | The evidence file is not newer than the merge, so the verdict may describe an older state. |
+| precedent | `reopened` | `not_written` | A person reopened the issue at or after the proof of done. |
+| precedent | `too_large` | `not_written` | The comment would be over 48 KiB. |
+| precedent | `refused_text` | `not_written` | The comment holds text the name, dash or token checks refuse. |
+| precedent | `bad_merge_commit` | `failed` | The merge commit is not 40 lower-case hexadecimal characters. |
+| precedent | `read_failed` | `failed` | A read of the pull request, its files, the issue, a permission or the comments failed. |
+| precedent | `timeline_unavailable` | `failed` | The timeline of the issue could not be read for the reopen check. |
+| precedent | `note_failed` | `failed` | The post failed, or the comments could not be read back to confirm it. |
+| precedent | `read_back_mismatch` | `failed` | The comment is on the issue but its payload differs from the one posted. |
+
+### Suggested kind and area words
+
+These two lists are documentation, not a data file: the script accepts any `--kind` of the shape `^[a-z][a-z0-9-]{1,39}$` and replaces any other value, or none, with `uncategorized`; it accepts only the eleven area words and replaces any other value, or none, with `other`. The kind says what sort of change the pull request was, so a later request of the same sort can find it.
+
+- Kind words: `model-swap` (one agent or skill moved to another model setting), `rename`, `dependency-bump`, `config-change`, `doc-fix`, `test-fix`, `hook-change`, `ci-change`, `skill-change`, `command-change`, `uncategorized`.
+- Area words: `cicd`, `command`, `skill`, `agent`, `hook`, `cli`, `core`, `docs`, `tests`, `install`, `other`.
+
 ### The hand-back sentence
 
 A `not_done` run is not an escalation, so its sentence has no `why` token and is not in the table. When `issue.handback` is `remaining`, `issue.handback_text` holds exactly this sentence, with the issue's number filled in by the printing step and nothing else changed:
@@ -125,7 +161,7 @@ The closing note carries one sentence, `--what`, written by the model: one plain
 
 No output names the agent or the model, and the pull request title is never quoted. People are credited by name: the name on the merger's public profile, else the login; a merger that GitHub does not report is written "someone GitHub does not name".
 
-`scripts/deny-names.txt` holds the names (it is the one accepted place that lists them). The script refuses a verdict file, and replaces a `--what` sentence, whose text holds a listed name, the target pull request's title (any letter case), an em dash or an en dash, or the text of a closeout marker (`sc:closeout pr=`), which only this script writes, so a criterion copied from an issue can never plant one in a posted note. Matching rule for a name: case-insensitive, as a whole word; a name inside a path or file-name token (a run of letters, digits, underscore, dot, slash and hyphen that holds a slash, or a dot followed by a letter or digit, such as `skills/x.md` or `.config/settings.json`) is not a match, so a criterion that cites a repository path passes.
+`scripts/deny-names.txt` holds the names (it is the one accepted place that lists them). The script refuses a verdict file, and replaces a `--what` sentence, whose text holds a listed name, the target pull request's title (any letter case), an em dash or an en dash, or the text of a closeout marker (`sc:closeout pr=`) or a precedent marker (`sc:precedent`), which only this script writes, so a criterion copied from an issue can never plant one in a posted note. The precedent step applies the same rule to its `--what` sentence, which is cut to 25 words and falls back to "`<k>` files changed." when refused. Matching rule for a name: case-insensitive, as a whole word; a name inside a path or file-name token (a run of letters, digits, underscore, dot, slash and hyphen that holds a slash, or a dot followed by a letter or digit, such as `skills/x.md` or `.config/settings.json`) is not a match, so a criterion that cites a repository path passes.
 
 The same refusal covers a token-shaped string: a key, token or password written the way the credential scanner of the audit command looks for them (an access key, a GitHub or Slack or Stripe token, a private key header, or a password, token or API key written as a name, a colon or equals sign and a long value). The script reads the text with `grep`, prints only the fixed line "the text holds a token-shaped string", and never prints or copies the match. If the check itself cannot run (`grep` fails), the text is refused with the fixed line "the text could not be checked for token-shaped strings"; nothing is sent. The scanner's placeholder exclusion is not applied, so a token-shaped string is refused even when its line holds a placeholder word.
 
diff --git a/plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh b/plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
index 241bbdc9d..0d1ae2be1 100755
--- a/plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
+++ b/plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
@@ -14,6 +14,8 @@
 # Usage   : settle.sh issue    <PR> [--issue N] [--match M] [--verdict F --dir D] [--what TEXT]
 #           settle.sh evidence <PR> --issue N [--match M]     (prints dir=<path> on its line)
 #           settle.sh audit    <PR> [--issue N] [--match M] [--verdict F --dir D]   (reads only)
+#           settle.sh precedent <PR> --issue N --match M [--verdict F --dir D] [--kind K] [--area A]
+#                                [--what TEXT]   (posts one marked precedent comment on the solved issue)
 #           settle.sh task     <PR> [--issue N] [--issue-done] [--dispatch ID | --title T] [--match M]
 #           settle.sh terminal <PR> [--dispatch ID] [--handback-clear] [--match M]   (reads the
 #                                ISSUE, TASK and AUDIT lines on stdin; ends the worker's terminal)
@@ -36,17 +38,25 @@
 #           clear or flagged; "remaining=<k>" ends a flagged line) or "AUDIT escalated ...
 #           why=<token>". It writes nothing; the link word decides no status of the issue
 #           item, and a flagged line only reports.
+#           precedent prints "PRECEDENT <status> n=<N> pr=<P> how=<token>" or "... why=<token>";
+#           the status is recorded, already_present, conflict, not_written or failed, and the exit
+#           code is 0 for every status: a registry failure never changes the ISSUE, TASK or
+#           TERMINAL result. It writes one comment with a marker and a JSON block, and nothing
+#           in the checkout.
 #           terminal prints "TERMINAL <status> dispatch_id=<ID|none> terminal=<HANDLE|none>
 #           how=<token>" or "... why=<token>", with " state=<terminalState>" at the end once the
 #           row was read; the status is released, already_gone, not_applicable, kept or failed.
 # Exit    : 0 for settled, already_final and none_found; 1 for escalated and for a failed
 #           terminal release; 2 for bad arguments ("SETTLE_FAIL <reason>") and for a failed
 #           check ("CHECK_FAIL <item>"). terminal exits 0 for released, already_gone,
-#           not_applicable and kept.
+#           not_applicable and kept. precedent exits 0 for every status and 2 only for bad
+#           arguments and for the environment failures that every step shares (SETTLE_FAIL
+#           no_jq, no_origin, mktemp_failed and deny_names_unreadable).
 # Contract: no stdin read except in check and terminal, no prompt, never prints an
 #           environment value.
 # Writes  : gh issue comment and gh issue close for the issue, the Orca task update and the
-#           Orca terminal release. Nothing else is written to GitHub, and nothing in the checkout.
+#           Orca terminal release. The comments are the closing note, the not-done note and
+#           the precedent comment. Nothing else is written to GitHub, and nothing in the checkout.
 
 set -u -o pipefail
 
@@ -219,6 +229,10 @@ TOKEN_PATTERNS
         printf 'settle: the text holds a closeout marker\n' >&2
         return 0
     fi
+    if grep -qF -e 'sc:precedent' -- "$file"; then
+        printf 'settle: the text holds a precedent marker\n' >&2
+        return 0
+    fi
     if [ -n "$title" ] && grep -qiF -- "$title" "$file"; then
         printf 'settle: the text quotes the pull request title\n' >&2
         return 0
@@ -415,24 +429,34 @@ read_issue() {
     jq -e 'type == "object"' >/dev/null 2>&1 <<<"$IV" || issue_out escalated why=issue_lookup_failed none
 }
 
-reopen_guard() {
+REOPEN_RES=""
+reopen_status() {
+    # reopen_status <proof time>: sets REOPEN_RES to reopened, clear or failed. It prints
+    # nothing and never exits, so both the issue step and the precedent step can use it.
     # Reads every page of the timeline, kept to the closed and reopened events.
-    # A reopen at or after the marker note counts: the times are whole seconds, so a
+    # A reopen at or after the proof time counts: the times are whole seconds, so a
     # reopen in the same second as the note cannot be told from one after it.
-    local tl line ev at reopened=0 re
+    local proof=$1 tl line ev at reopened=0 re
     re=$'^(closed|reopened)\t[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$'
+    REOPEN_RES=failed
     tl=$(gh api --paginate "repos/$GH_REPO/issues/$ISSUE_N/timeline?per_page=100" --jq '.[] | select(.event=="closed" or .event=="reopened") | [.event, .created_at] | @tsv' </dev/null 2>/dev/null) ||
-        issue_out escalated why=issue_lookup_failed already_there
+        return 0
     while IFS= read -r line; do
         [ -n "$line" ] || continue
-        [[ "$line" =~ $re ]] || issue_out escalated why=issue_lookup_failed already_there
+        [[ "$line" =~ $re ]] || return 0
         ev=${line%%"$TAB"*}
         at=${line#*"$TAB"}
-        if [ "$ev" = reopened ] && [[ "$at" > "$MARK_AT" || "$at" == "$MARK_AT" ]]; then reopened=1; fi
+        if [ "$ev" = reopened ] && [[ "$at" > "$proof" || "$at" == "$proof" ]]; then reopened=1; fi
     done <<<"$tl"
-    if [ "$reopened" -eq 1 ]; then
-        issue_out escalated why=reopened already_there
-    fi
+    if [ "$reopened" -eq 1 ]; then REOPEN_RES=reopened; else REOPEN_RES=clear; fi
+}
+
+reopen_guard() {
+    reopen_status "$MARK_AT"
+    case "$REOPEN_RES" in
+        failed) issue_out escalated why=issue_lookup_failed already_there ;;
+        reopened) issue_out escalated why=reopened already_there ;;
+    esac
 }
 
 # ---------------------------------------------------------------------------
@@ -951,6 +975,236 @@ cmd_audit() {
     issue_out escalated why=no_verdict none
 }
 
+# ---------------------------------------------------------------------------
+# precedent: one marked comment on a solved issue, which /sc:issue reads later
+# (issue 1456). It checks, posts at most one comment and always exits 0, so a
+# registry failure never changes the ISSUE, TASK or TERMINAL result.
+# ---------------------------------------------------------------------------
+
+precedent_out() {
+    # precedent_out <status> <how=... or why=...>: the one PRECEDENT line; always exit 0.
+    printf 'PRECEDENT %s n=%s pr=%s %s\n' "$1" "${OPT_ISSUE:-none}" "$PR" "$2"
+    exit 0
+}
+
+prec_issue_out() {
+    # The stand-in for issue_out while this step runs: load_pr and read_issue end
+    # through issue_out, which exits 1 on escalated.
+    case "$2" in
+        why=not_merged) precedent_out not_written why=not_merged ;;
+        *) precedent_out failed why=read_failed ;;
+    esac
+}
+
+prec_entry() {
+    # prec_entry <files json> <merge commit> <base> <kind> <mode> <area> <summary> <closed_at>:
+    # prints the entry as sorted JSON (section 3.2 of the design). The files come from one
+    # read of the pull request; a deleted path is listed in deleted and nowhere else.
+    jq -S --arg repo "$GH_REPO" --argjson issue "$OPT_ISSUE" --argjson pr "$PR" \
+        --arg mc "$2" --arg base "$3" --arg kind "$4" --arg mode "$5" --arg area "$6" \
+        --arg summary "$7" --arg closed "$8" --argjson total "$PR_FILES" '
+        def safe: type == "string"
+            and test("^[A-Za-z0-9_][A-Za-z0-9._/-]{0,299}$")
+            and ((split("/") | index("..")) == null)
+            and (test("//") | not)
+            and (startswith(".git/") | not);
+        def istest: test("(^|/)(tests?|__tests__)/") or test("(^|/)test_[^/]*$")
+            or test("_test\\.[a-z]+$") or test("\\.(test|spec)\\.[a-z]+$");
+        (.files // [])[0:100] as $listed
+        | [$listed[] | select((.changeType // "") != "DELETED") | .path | select(safe)] as $files
+        | [$listed[] | select((.changeType // "") == "DELETED") | .path | select(safe)] as $deleted
+        | {v: 1, repo: $repo, issue: $issue, pr: $pr, merge_commit: $mc, base: $base,
+           kind: $kind, mode: $mode, area: $area, files: $files,
+           tests: [$files[] | select(istest)],
+           files_truncated: ($total > ($listed | length)),
+           deleted: $deleted, summary: $summary, closed_at: $closed,
+           other_merged_prs: []}' <<<"$1"
+}
+
+PREC_SAME=0
+PREC_DIFF=0
+PREC_STOP=0
+prec_scan() {
+    # prec_scan <issue json> <entry> <full>: counts the comments that carry the marker of this
+    # key and come from an author who can close the issue (the rule of scan_marker). PREC_SAME
+    # counts those whose payload equals the entry, PREC_DIFF the others (an unreadable payload
+    # included), and PREC_STOP is 1 when a permission lookup failed. With full 0 the summary
+    # and the closing date are left out of the comparison, because a later run words them
+    # again; with full 1 the whole payload must match.
+    local json=$1 want=$2 full=$3 rows row login assoc payload got filter='.'
+    PREC_SAME=0 PREC_DIFF=0 PREC_STOP=0
+    [ "$full" -eq 1 ] || filter='del(.summary, .closed_at)'
+    want=$(jq -S -c "$filter" <<<"$want" 2>/dev/null) || want=""
+    rows=$(jq -c --arg m "$PREC_MARK" '.comments[]? | select((.body // "") | contains($m))
+        | {login: (.author.login // ""), assoc: (.authorAssociation // ""),
+           payload: ((.body // "") | split($m) | (.[1] // "") | split("```json\n") | (.[1] // "")
+                     | split("\n```") | .[0])}' <<<"$json" 2>/dev/null) || {
+        PREC_STOP=1
+        return 0
+    }
+    while IFS= read -r row; do
+        [ -n "$row" ] || continue
+        login=$(jq -r '.login' <<<"$row")
+        assoc=$(jq -r '.assoc' <<<"$row")
+        case "$assoc" in
+            OWNER | MEMBER | COLLABORATOR) ;;
+            *) continue ;;
+        esac
+        perm_lookup "$login"
+        case "$PERM_RES" in
+            yes) ;;
+            fail)
+                PREC_STOP=1
+                continue
+                ;;
+            *) continue ;;
+        esac
+        payload=$(jq -r '.payload' <<<"$row")
+        got=$(jq -S -c "$filter" <<<"$payload" 2>/dev/null) || got=""
+        if [ -n "$got" ] && [ "$got" = "$want" ]; then
+            PREC_SAME=$((PREC_SAME + 1))
+        else
+            PREC_DIFF=$((PREC_DIFF + 1))
+        fi
+    done <<<"$rows"
+}
+
+cmd_precedent() {
+    [ $# -ge 1 ] || setfail usage "precedent needs <PR>"
+    parse_pr "$1"
+    shift
+    OPT_ISSUE="" OPT_MATCH="" OPT_VERDICT="" OPT_DIR="" OPT_WHAT="" OPT_KIND="" OPT_AREA=""
+    while [ $# -gt 0 ]; do
+        once "$1"
+        case "$1" in
+            --issue)
+                need_value "$1" $#
+                is_number "$2" || setfail usage "--issue needs a number"
+                OPT_ISSUE=$((10#$2))
+                shift 2
+                ;;
+            --match) need_value "$1" $#; set_match "$2"; shift 2 ;;
+            --verdict) need_value "$1" $#; OPT_VERDICT=$2; shift 2 ;;
+            --dir) need_value "$1" $#; OPT_DIR=$2; shift 2 ;;
+            --what) need_value "$1" $#; OPT_WHAT=$2; shift 2 ;;
+            --kind) need_value "$1" $#; OPT_KIND=$2; shift 2 ;;
+            --area) need_value "$1" $#; OPT_AREA=$2; shift 2 ;;
+            *) setfail usage "unknown argument $1" ;;
+        esac
+    done
+    [ -n "$OPT_MATCH" ] || setfail usage "precedent needs --match"
+    ISSUE_N=$OPT_ISSUE
+    # Step 1: the merge. A match that differs, or a pull request that has not merged, ends here.
+    if [ "$OPT_MATCH" = differs ]; then
+        precedent_out not_written why=merge_differs
+    fi
+    [ -n "$OPT_ISSUE" ] && [ "$OPT_ISSUE" -ne "$PR" ] || precedent_out not_written why=no_issue
+    resolve_repo
+    make_work
+    issue_out() { prec_issue_out "$@"; }
+    DONE_MARK="<!-- sc:closeout pr=$PR -->"
+    PREC_MARK="<!-- sc:precedent v1 pr=$PR issue=$OPT_ISSUE -->"
+    load_pr
+    local mc fj
+    mc=$(jq -r '.mergeCommit.oid // ""' <<<"$PRJ")
+    [[ "$mc" =~ ^[0-9a-f]{40}$ ]] || precedent_out failed why=bad_merge_commit
+    fj=$(gh pr view "$PR" --repo "$GH_REPO" --json files,baseRefName </dev/null 2>/dev/null) ||
+        precedent_out failed why=read_failed
+    jq -e 'type == "object"' >/dev/null 2>&1 <<<"$fj" || precedent_out failed why=read_failed
+
+    # Step 2: the issue is closed as completed, and it is the issue of this run.
+    read_issue
+    local state sr
+    state=$(jq -r '.state // ""' <<<"$IV")
+    sr=$(jq -r '.stateReason // ""' <<<"$IV")
+    [ "$state" = CLOSED ] || precedent_out not_written why=not_closed
+    [ "$sr" = COMPLETED ] || precedent_out not_written why=not_completed
+
+    # Step 3: proof that the issue is done, then the reopen check at the proof time.
+    local proof="" proof_at="" ev mt mat
+    if [ -n "$OPT_VERDICT" ] && verdict_load; then
+        case "$V_WORD" in
+            done) proof=V ;;
+            *) precedent_out not_written why=not_done ;;
+        esac
+    fi
+    if [ "$proof" = V ]; then
+        ev="$OPT_DIR/evidence.md"
+        mt=$(stat -c %Y "$ev" 2>/dev/null || stat -f %m "$ev" 2>/dev/null) || mt=""
+        mat=$(jq -rn --arg t "$(jq -r '.mergedAt // ""' <<<"$PRJ")" '$t | fromdateiso8601' 2>/dev/null) || mat=""
+        if ! is_number "$mt" || ! is_number "$mat"; then
+            precedent_out failed why=read_failed
+        fi
+        [ "$mt" -gt "$mat" ] || precedent_out not_written why=stale_evidence
+        proof_at=$(jq -rn --argjson e "$mt" '$e | todate')
+    else
+        scan_marker "$DONE_MARK" "$IV" 1
+        [ "$MARK_STOP" -eq 0 ] || precedent_out failed why=read_failed
+        [ "$MARK_FOUND" -eq 1 ] || precedent_out not_written why=no_proof
+        proof_at=$MARK_AT
+    fi
+    reopen_status "$proof_at"
+    case "$REOPEN_RES" in
+        reopened) precedent_out not_written why=reopened ;;
+        failed) precedent_out failed why=timeline_unavailable ;;
+    esac
+
+    # Step 4: the entry. Missing metadata never skips it.
+    local tj tname mode kind area what summary closed base entry body
+    tj=$(gh issue view "$OPT_ISSUE" --repo "$GH_REPO" --json issueType </dev/null 2>/dev/null) || tj=""
+    tname=$(jq -r '.issueType.name // ""' <<<"$tj" 2>/dev/null) || tname=""
+    case "$tname" in
+        '') mode=unknown ;;
+        [Bb]ug) mode=bug ;;
+        *) mode=feature ;;
+    esac
+    kind=$OPT_KIND
+    [[ "$kind" =~ ^[a-z][a-z0-9-]{1,39}$ ]] || kind=uncategorized
+    case "$OPT_AREA" in
+        cicd | command | skill | agent | hook | cli | core | docs | tests | install | other) area=$OPT_AREA ;;
+        *) area=other ;;
+    esac
+    what=$(printf '%s' "$OPT_WHAT" | tr '\r\n' '  ')
+    printf '%s\n' "$what" >"$WORK/what.txt"
+    if [ -z "$what" ] || text_refused "$WORK/what.txt" "$PR_TITLE"; then
+        what="$PR_FILES files changed."
+    fi
+    summary=$(printf '%s' "$what" | awk '{n = (NF > 25) ? 25 : NF; out = $1; for (i = 2; i <= n; i++) out = out " " $i; print out}')
+    closed=${proof_at%%T*}
+    [[ "$closed" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] || closed=$(jq -r '(.mergedAt // "") | split("T")[0]' <<<"$PRJ")
+    base=$(jq -r '.baseRefName // ""' <<<"$fj")
+    [[ "$base" =~ ^[A-Za-z0-9._/-]{1,100}$ ]] || base=unknown
+    entry=$(prec_entry "$fj" "$mc" "$base" "$kind" "$mode" "$area" "$summary" "$closed") ||
+        precedent_out failed why=read_failed
+
+    # Step 5: repeat safety. Read the comments again; a comment of a trusted author with the
+    # marker of this key decides whether to post at all.
+    read_issue
+    prec_scan "$IV" "$entry" 0
+    [ "$PREC_STOP" -eq 0 ] || precedent_out failed why=read_failed
+    [ "$PREC_DIFF" -eq 0 ] || precedent_out conflict why=differing_payload
+    [ "$PREC_SAME" -eq 0 ] || precedent_out already_present how=already_there
+    body=$(render "$TEMPLATES_DIR/precedent-note.md" "PR=$PR" "ISSUE=$OPT_ISSUE" "PAYLOAD=$entry") ||
+        precedent_out failed why=note_failed
+    [ "$(printf '%s' "$body" | wc -c)" -le 49152 ] || precedent_out not_written why=too_large
+    printf '%s\n' "$body" | grep -vF -e 'sc:precedent' >"$WORK/note.txt" || true
+    if text_refused "$WORK/note.txt" ""; then
+        precedent_out not_written why=refused_text
+    fi
+
+    # Post once, then read the comments back whatever the post said: a post whose answer was
+    # lost may have landed, and nothing is posted again in this run. The whole payload is
+    # compared, not only the marker.
+    gh issue comment "$OPT_ISSUE" --repo "$GH_REPO" --body "$body" </dev/null >/dev/null 2>"$WORK/post.err" || true
+    IV=$(gh issue view "$OPT_ISSUE" --repo "$GH_REPO" --json state,stateReason,comments </dev/null 2>/dev/null) ||
+        precedent_out failed why=note_failed
+    prec_scan "$IV" "$entry" 1
+    [ "$PREC_STOP" -eq 0 ] || precedent_out failed why=note_failed
+    [ "$PREC_DIFF" -eq 0 ] || precedent_out failed why=read_back_mismatch
+    [ "$PREC_SAME" -ge 1 ] || precedent_out failed why=note_failed
+    precedent_out recorded how=posted
+}
+
 # ---------------------------------------------------------------------------
 # evidence (section 5.2 step 4, "The evidence, read by a script")
 # ---------------------------------------------------------------------------
@@ -1537,6 +1791,7 @@ shift
 case "$sub" in
     issue) cmd_issue "$@" ;;
     audit) cmd_audit "$@" ;;
+    precedent) cmd_precedent "$@" ;;
     evidence) cmd_evidence "$@" ;;
     task) cmd_task "$@" ;;
     terminal) cmd_terminal "$@" ;;
diff --git a/plugins/superclaude/skills/sc-closeout-protocol/templates/result.md b/plugins/superclaude/skills/sc-closeout-protocol/templates/result.md
index 036d1ce2a..cbd53bbd1 100644
--- a/plugins/superclaude/skills/sc-closeout-protocol/templates/result.md
+++ b/plugins/superclaude/skills/sc-closeout-protocol/templates/result.md
@@ -30,6 +30,7 @@ closeout:
     dispatch_id: <dispatch id or null>
     handle: <terminal handle or null>
     state: <terminalState read or null>
+  precedent: not_run | <recorded, already_present, conflict, not_written or failed> <how=token or why=token>
   escalations: ["<item>: <one sentence: why not, and the one next step>"]
   stop: <STOP code or null>
 ```

--- new untracked file plugins/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md (full contents) ---
<!-- slots: {{PR}} {{ISSUE}} {{PAYLOAD}} -->
## In plain words

Background: Pull request {{PR}} was merged and this issue was closed as completed. This comment records which files and tests the fix touched, so a later request of the same kind can start from them.
What each answer does: No answer needed.
Risks: The record is only a starting point and can be out of date; a reader checks every path against the current tree before using it.

<!-- sc:precedent v1 pr={{PR}} issue={{ISSUE}} -->
```json
{{PAYLOAD}}
```
<!-- /sc:precedent -->


Codegraph context
index_state: fresh
checked_at: 2026-12-22T22:46:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1456
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1456
call codegraph only when index_state: fresh, never to widen scope
Q2b / run facts for the reviewer. The task text says to run `make build-plugin`. That target runs scripts/build_superclaude_plugin.py, which builds into dist/ and stops at once with FileNotFoundError for plugins/superclaude/manifest/metadata.json (the folder does not exist in this checkout, before this task). It never copies into plugins/superclaude/skills, so it cannot make the mirror equal the source; the mirror is a hand-kept byte copy, as the docstring of test_closeout_plugin_mirror_is_a_byte_copy_of_src says. The seven changed or new files of the closeout skill and the command file were therefore copied byte for byte (cp -p) from src/superclaude to plugins/superclaude; `diff -r` of the two skill folders printed no difference and the scripts keep their executable bits. `make sync-dev` and `make verify-sync` ran; verify-sync printed "All components in sync." The synced local copies are ignored by git and are not part of this diff. No test of the mirror, the command or the skill reads the build script. Dependents: nothing else in the repository reads plugins/superclaude/skills/sc-closeout-protocol except that mirror test.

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
