3b4508d4a6d9f205dd17c46adf099012241cfbb8
Review one task for spec compliance.

Task brief: ## Task 4: Document the new step in the closeout skill, result block and boundary bullets

Covers: REQ-1456002

Depends on: Task 3

Edit `src/superclaude/skills/sc-closeout-protocol/SKILL.md`: add step (d2) between (d) (line 66) and (e) (line 67). The step tells the closeout session to run `settle.sh precedent <PR> --issue <N> [--verdict <D>/done-verdict.md] [--dir <D>] --match <M> --kind <slug> --area <area> --what "<sentence>"` after step (d) on every run that did not stop, to skip it when `<M>` is `differs`, to pass no verdict file (Form M, as `./source.md` section 3.1 step 3 allows) when the run has none, to take `--kind` from the suggested words of `refs/settle.md` and `--area` from the area words, to give `--what` as one plain sentence, and to state that its `PRECEDENT` line is never passed to `terminal` or `check` and is not an item. Add one sentence to step (e) (line 67) and one to Wave 3 (line 68) saying the same. Add the registry tokens of `./artifacts/t3-token-set.md` as rows to the Error handling table (lines 76 to 97), each with its status word from that file (`failed` for `bad_merge_commit`, `read_failed` and `timeline_unavailable`; R-01), and write their rows in `refs/settle.md` with the first-column word `precedent`, as the `terminal` rows use `terminal`, because `_settle_why_tokens` (`tests/skills/test_closeout_protocol.py:3826-3828`) counts only rows whose first column is `issue`, `task`, `both` or `any` and the pins at 16 must stay at 16; edit `test_every_stop_code_and_why_token_is_in_the_error_table_and_the_reverse` (`tests/skills/test_closeout_protocol.py:3919-3929`) so its `known` set (line 3928) holds the new tokens. Fold the registry text into the existing Will Do bullet "Close an open issue once, only after a `done` verdict, with a note that says why and names who merged, crediting people by name." (line 104), naming the second marked comment. Make the identical wording change to that bullet in `src/superclaude/commands/closeout.md` (line 62) without adding a line (the file is exactly 100 lines). Edit `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` section 2 with the `PRECEDENT` line shape, the closed status and token set from Task 3, and the suggested `--kind` words (`model-swap` and a short list; a documentation list, not a data file); add a field `precedent: not_run | <status and token>` to `src/superclaude/skills/sc-closeout-protocol/refs/result.md` and `src/superclaude/skills/sc-closeout-protocol/templates/result.md` as a non-item field like `terminal`; record the new step in section 4 "What this version adds" of `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md` and not in section 3.1, because section 3.1 is a table of upstream line ranges pinned at 24 rows (`tests/skills/test_closeout_protocol.py:4146-4167`).

Acceptance criteria:
- A test in `tests/skills/test_closeout_protocol.py` reads step (d2) of `SKILL.md` and fails when the text no longer holds `settle.sh precedent`, `--match`, the rule that the step is skipped when `<M>` is `differs`, the Form M case with no verdict file, and the sentence that the `PRECEDENT` line is never passed to `terminal` or `check`; step (e) and Wave 3 each carry their one sentence.
- `tests/commands/test_closeout_command.py::test_boundaries_match_the_skill_will_do_and_will_not_do`, `test_command_is_at_most_100_lines` (exactly 100 lines) and `test_no_source_tree_path` pass with the folded bullet.
- The closeout result block lists the `precedent` field and `check` and `terminal` still read only their own lines; the result-block tests in `tests/skills/test_closeout_protocol.py` are updated and pass.
- `refs/settle.md` lists every status and token the script of Tasks 2 and 3 can print, and a test compares the documented status word of each token, not the tokens only, with those in `settle.sh` (R-01); the reverse test of the Error handling table passes with the new rows and the 16-token pins (`tests/skills/test_closeout_protocol.py:3919`, `:3321`, `:5862`) still pass.
- The provenance test with the 24-row pin (`tests/skills/test_closeout_protocol.py:4146-4167`) passes with the step recorded in section 4.
- The Will Not Do list is unchanged, so closeout still never commits, stages, pushes or edits a comment.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-closeout-protocol/SKILL.md:66
Global constraints: - Closeout never commits, stages, pushes or writes a repository file; the new step only posts a GitHub comment through `gh issue comment` and edits or deletes no comment. Create keeps screening and judging every flagged issue at every depth: Waves 1, 1a and 1b of `src/superclaude/skills/sc-issue-protocol/refs/create.md` and the pins at `tests/skills/test_issue_protocol.py:2163-2201` stay unchanged.
- The issue's create criterion as written (one worker instead of six, skipping the related-issue judge) is not delivered, because it cannot hold with the rule above. The plan delivers the amended form from `./source.md` section 9 (a matching precedent removes the missing-flag chooser and puts the precedent's file and test lists into the body). The pull request for this plan therefore says `Refs`, not `Fixes`, until the owner amends that criterion and the acceptance pair of `./source.md` section 7 has been run by the coordinator (it posts to GitHub and is not part of this plan; Task 14 hands it over). Owner decision 2 of `./source.md` section 9 (a second structured marked comment on a solved issue) does not block the plan: Task 4 names the new comment kind in the closeout Will Do bullet.
- Phase 0 of `./source.md` section 7 (read-only checks of the open items) is folded into the tasks that use each item, because a task that only reads is not allowed: Task 7 records O2, O8 and O12 in `./artifacts/t7-open-items.md`, Task 8 records O4, Task 11 records O10, and Task 13 confirms O5; O3 and O7 keep the fallbacks the source declares (`files_truncated` and the warning path), and O1 is quoted as reported.
- No label, no data file in the repository, no cache, no change to any `src/superclaude/agents/` file, no new `/sc:issue` flag, and no change to `src/superclaude/commands/issue.md`.
- `src/superclaude/commands/closeout.md` must stay exactly 100 lines and free of the string `src/superclaude/`; its Will Do and Will Not Do bullets must equal those of `src/superclaude/skills/sc-closeout-protocol/SKILL.md`.
- Installed primitives never name a `src/superclaude/` path: the new reader is called as `"<skill base>/scripts/precedent_lookup.py"` in `refs/create.md` and `refs/claim.md`.
- Python runs only through `uv run`. After edits under `src/superclaude/`, run `make sync-dev` and `make verify-sync`; the synced copies are generated output that is never edited or staged by hand.
- A summary sentence in an entry never names a model: `src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt` refuses model names and `settle.sh` falls back to `<k> files changed.`.
- One rule for dropped paths in every file and every output (Tasks 9, 11, 12): a dropped path with the reason `missing` or `not_regular` is listed as `path (reason)`; a dropped path with the reason `unsafe` is counted only (`unsafe <n>`), including in `<D>/issue-body.md`.
Start sha: 3b4508d4a6d9f205dd17c46adf099012241cfbb8
Diff against the start snapshot: diff --git a/src/superclaude/commands/closeout.md b/src/superclaude/commands/closeout.md
index 78f7122e9..6a8a62746 100644
--- a/src/superclaude/commands/closeout.md
+++ b/src/superclaude/commands/closeout.md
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
diff --git a/src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md b/src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md
index acc91577f..4cc83e1a3 100644
--- a/src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md
+++ b/src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md
@@ -83,6 +83,8 @@ Each upstream element has one row. The label is one of three words. `kept as is`
 
 Only what the issue asks for: `scripts/settle.sh` (the two settle steps (the issue and the task), the evidence read and the check), the templates, the refs, `scripts/deny-names.txt`, the done-check by a model's judgment, the command file, the never-as-worker entry, the registration edits and the tests.
 
+The precedent step (issue 1456, `settle.sh precedent` with `templates/precedent-note.md`, step (d2) of `SKILL.md`) is new code of this version and adopts nothing from the two upstream files, so it adds no row to the table of section 3.1: after a done closeout it posts one marked comment on the solved issue, with the merged pull request's files and tests, for a later `/sc:issue` to read.
+
 ## 5. Drift review
 
 Nothing is fetched automatically. To review drift, read the two upstream files at the commits above and compare them with the "Where it went" files by the rows in section 3. A later pin updates the table in section 1 in the same change that updates the adopted file.
diff --git a/src/superclaude/skills/sc-closeout-protocol/SKILL.md b/src/superclaude/skills/sc-closeout-protocol/SKILL.md
index 672a42e94..afd5407ac 100644
--- a/src/superclaude/skills/sc-closeout-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-closeout-protocol/SKILL.md
@@ -65,12 +65,13 @@ Run the waves in order. `<PR>` is the pull request number (the command gave it a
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
 
@@ -94,6 +95,10 @@ Print the result block last, also after a stop. It is printed from wave 0 on: a
 | Task: `why=no_orca`, `why=no_orca_run`, `why=task_lookup_failed` (also for several matching tasks) or `why=write_failed` | Not a stop: that item is `escalated` with its sentence |
 | Task: no `--dispatch` and no `--issue-done` (`why=not_reached`) | Not a stop: no task is chosen by its title; a person settles it from the coordinator's session, or runs closeout again with `--dispatch` |
 | `AUDIT escalated` (its tokens are in `refs/settle.md` section 2) | Not a stop and not an item: the `audit` field carries `escalated why=<token>`, nothing is written, the status does not change |
+| `PRECEDENT recorded` (`how=posted`) and `PRECEDENT already_present` (`how=already_there`) | Not a stop and not an item: one marked precedent comment is on the issue (this run's, or one that was already there); the `precedent` field carries the line |
+| `PRECEDENT conflict` (`why=differing_payload`) | Not a stop and not an item: a trusted comment of the same key holds another payload, nothing is posted, nobody edits it automatically |
+| `PRECEDENT not_written` with `why=merge_differs`, `why=not_merged`, `why=not_closed`, `why=not_completed`, `why=no_issue`, `why=no_proof`, `why=not_done`, `why=stale_evidence`, `why=reopened`, `why=too_large` or `why=refused_text` | Not a stop and not an item: the entry was not written, nothing was posted, exit 0; the `precedent` field carries the line |
+| `PRECEDENT failed` with `why=bad_merge_commit`, `why=read_failed`, `why=timeline_unavailable`, `why=note_failed` or `why=read_back_mismatch` | Not a stop and not an item: a read or the post failed, so the entry may be missing; the `ISSUE`, `TASK` and `TERMINAL` lines and the status do not change, and a rerun repairs it after reading the comments |
 | `settle.sh check` prints `CHECK_FAIL <item>` | Set that item to `escalated why=not_reached`, status `partial` (`why=not_reached` is also the value for an item wave 2 did not reach) |
 | `settle.sh` prints `SETTLE_FAIL <reason>` (exit 2, bad arguments or a directory that cannot be made) | Treat the item as `escalated why=not_reached` and print the reason in `escalations` |
 
@@ -102,7 +107,7 @@ Print the result block last, also after a stop. It is printed from wave 0 on: a
 - Resolve the repo from `origin` only and pass it on every `gh` call.
 - Read the pull request state first and act only on `MERGED`.
 - Decide whether the issue is done by reading its own criteria against what the pull request and its linked pull requests delivered, writing the verdict into the fixed-shape file.
-- Close an open issue once, only after a `done` verdict, with a note that says why and names who merged, crediting people by name.
+- Close an open issue once, only after a `done` verdict, with a note that says why and names who merged, crediting people by name; after a done closeout, post one more marked comment on the closed issue (the precedent entry with the pull request's files and tests), only once and never edited.
 - Leave an issue that is not done open with one short marked note of what remains, and return the unmet criteria in the result for the orchestrator to continue the work.
 - Escalate only a case it still cannot tell after investigating.
 - Settle the task by read-then-write, or escalate with the reason.
diff --git a/src/superclaude/skills/sc-closeout-protocol/refs/result.md b/src/superclaude/skills/sc-closeout-protocol/refs/result.md
index 0d894ced9..acf5dc4a8 100644
--- a/src/superclaude/skills/sc-closeout-protocol/refs/result.md
+++ b/src/superclaude/skills/sc-closeout-protocol/refs/result.md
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
diff --git a/src/superclaude/skills/sc-closeout-protocol/refs/settle.md b/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
index ba7fc1b55..3a79b102f 100644
--- a/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
+++ b/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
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
 
diff --git a/src/superclaude/skills/sc-closeout-protocol/templates/result.md b/src/superclaude/skills/sc-closeout-protocol/templates/result.md
index 036d1ce2a..cbd53bbd1 100644
--- a/src/superclaude/skills/sc-closeout-protocol/templates/result.md
+++ b/src/superclaude/skills/sc-closeout-protocol/templates/result.md
@@ -30,6 +30,7 @@ closeout:
     dispatch_id: <dispatch id or null>
     handle: <terminal handle or null>
     state: <terminalState read or null>
+  precedent: not_run | <recorded, already_present, conflict, not_written or failed> <how=token or why=token>
   escalations: ["<item>: <one sentence: why not, and the one next step>"]
   stop: <STOP code or null>
 ```
diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index 2fe27c258..038a209fe 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -3907,6 +3907,14 @@ def _settle_why_tokens() -> list[str]:
     return re.findall(r"^\| (?:issue|task|both|any) \| `([a-z_]+)` \|", text, re.M)
 
 
+def _precedent_tokens() -> dict[str, str]:
+    """token -> status word, from the precedent rows of refs/settle.md."""
+    text = (REFS_DIR / "settle.md").read_text(encoding="utf-8")
+    rows = re.findall(r"^\| precedent \| `([a-z_]+)` \| `([a-z_]+)` \|", text, re.M)
+    assert len({token for token, _ in rows}) == len(rows), "a token is listed twice"
+    return dict(rows)
+
+
 def _result_block() -> str:
     text = (TEMPLATES_DIR / "result.md").read_text(encoding="utf-8")
     found = re.search(r"```yaml\n(.*?)```", text, re.S)
@@ -4004,7 +4012,7 @@ def test_every_stop_code_and_why_token_is_in_the_error_table_and_the_reverse() -
     assert (
         sorted(set(re.findall(r"E-[A-Z]+(?:-[A-Z]+)*", text)) - set(STOP_CODES)) == []
     )
-    known = set(why_tokens) | {"gh_failed"}
+    known = set(why_tokens) | {"gh_failed"} | set(_precedent_tokens())
     assert sorted(set(re.findall(r"why=([a-z_]+)", text)) - known) == []
     settle = (REFS_DIR / "settle.md").read_text(encoding="utf-8")
     assert (
@@ -4101,7 +4109,15 @@ def test_result_template_holds_every_field_and_parses() -> None:
         data = yaml.safe_load(text)
         assert list(data) == ["closeout"]
         closeout = data["closeout"]
-        wanted = {*top, "pr_links_issue", "audit", *nested, "escalations", "stop"}
+        wanted = {
+            *top,
+            "pr_links_issue",
+            "audit",
+            "precedent",
+            *nested,
+            "escalations",
+            "stop",
+        }
         assert set(closeout) == wanted
         for key, inner in nested.items():
             assert set(closeout[key]) == set(inner), key
@@ -4123,8 +4139,14 @@ def test_result_template_holds_every_field_and_parses() -> None:
         assert _has_token(audit_line, token), token
     # refs/result.md describes every key of the template.
     ref = (REFS_DIR / "result.md").read_text(encoding="utf-8")
-    for key in (*top, "pr_links_issue", "audit", "escalations", "stop"):
+    for key in (*top, "pr_links_issue", "audit", "precedent", "escalations", "stop"):
         assert f"`closeout.{key}`" in ref, key
+    precedent_line = next(
+        ln for ln in block.splitlines() if ln.strip().startswith("precedent:")
+    )
+    for value in ("not_run", "recorded", "already_present", "conflict", "not_written"):
+        assert value in precedent_line
+    assert "failed" in precedent_line
     for key, inner in nested.items():
         assert f"`closeout.{key}`" in ref, key
         for name in inner:
@@ -6736,3 +6758,92 @@ def test_precedent_failures_leave_the_issue_task_and_terminal_lines_unchanged(
     lines, precedent = _flow_lines(scratch, inject)
     assert precedent is not None and precedent.split()[:2] == ["PRECEDENT", status]
     assert lines == control
+
+
+# ---------------------------------------------------------------------------
+# The documentation of the precedent step (issue 1456, Task 4)
+# ---------------------------------------------------------------------------
+
+
+def _skill_step(marker: str) -> str:
+    text = SKILL_MD.read_text(encoding="utf-8")
+    return next(line for line in text.splitlines() if marker in line)
+
+
+def test_skill_step_d2_runs_the_precedent_step_and_keeps_its_line_out_of_check() -> (
+    None
+):
+    step = _skill_step("**(d2) Precedent.**")
+    text = SKILL_MD.read_text(encoding="utf-8")
+    assert text.index("**(d) The audit") < text.index("**(d2) Precedent.**")
+    assert text.index("**(d2) Precedent.**") < text.index("**(e) Terminal.**")
+    assert "settle.sh precedent <PR> --issue <N>" in step and "--match <M>" in step
+    assert "Skip it when `<M>` is `differs`" in step
+    assert "pass neither" in step and "Form M" in step
+    assert "never passed to `terminal` or `check`" in step
+    assert "It is not an item" in step
+    assert "never edits or deletes a comment" in step
+    assert "`PRECEDENT` line of step (d2) is never passed to it" in _skill_step(
+        "**(e) Terminal.**"
+    )
+    wave3 = _skill_step("**Wave 3, check and return.**")
+    assert "`PRECEDENT` line is not one of them" in wave3
+    assert "`precedent` field from the `PRECEDENT` line" in wave3
+
+
+def test_every_precedent_token_has_one_status_word_in_the_script_and_the_docs() -> None:
+    documented = _precedent_tokens()
+    text = SETTLE.read_text(encoding="utf-8")
+    printed: dict[str, set[str]] = {}
+    for status, token in re.findall(
+        r"precedent_out (recorded|already_present|conflict|not_written|failed) "
+        r"(?:how|why)=([a-z_]+)",
+        text,
+    ):
+        printed.setdefault(token, set()).add(status)
+    assert all(len(found) == 1 for found in printed.values()), printed
+    assert {t: next(iter(s)) for t, s in printed.items()} == documented
+    # Task 3 rule: the three read and timeline tokens are `failed`, not `not_written`.
+    for token in ("bad_merge_commit", "read_failed", "timeline_unavailable"):
+        assert documented[token] == "failed"
+    skill = SKILL_MD.read_text(encoding="utf-8")
+    table = _section(skill, "## Error handling", "## Will Do")
+    rows = [ln for ln in table.splitlines() if "`PRECEDENT " in ln]
+    for token, status in documented.items():
+        key = "how" if status in ("recorded", "already_present") else "why"
+        assert any(
+            f"`PRECEDENT {status}" in ln and f"{key}={token}" in ln for ln in rows
+        ), (token, status)
+
+
+def test_the_folded_will_do_bullet_names_the_second_comment_and_will_not_do_is_kept() -> (
+    None
+):
+    skill = SKILL_MD.read_text(encoding="utf-8")
+    will = _section(skill, "## Will Do", "## Will Not Do")
+    assert "post one more marked comment on the closed issue" in will
+    assert "only once and never edited" in will
+    will_not = skill.split("## Will Not Do", 1)[1]
+    for words in (
+        "Merge, push, commit, stage or delete a branch or a worktree.",
+        "Edit or delete any comment or text on GitHub, or reopen an issue.",
+    ):
+        assert words in will_not
+    assert len([ln for ln in will_not.splitlines() if ln.startswith("- ")]) == 15
+
+
+def test_the_precedent_docs_name_the_kind_and_area_words_and_the_result_field() -> None:
+    settle = (REFS_DIR / "settle.md").read_text(encoding="utf-8")
+    assert "### Suggested kind and area words" in settle and "`model-swap`" in settle
+    for (
+        area
+    ) in "cicd command skill agent hook cli core docs tests install other".split():
+        assert f"`{area}`" in settle
+    result = (REFS_DIR / "result.md").read_text(encoding="utf-8")
+    assert "`closeout.precedent`" in result
+    assert "`check` and `terminal` never read the `PRECEDENT` line" in result
+    provenance = (SKILL_DIR / "PROVENANCE.md").read_text(encoding="utf-8")
+    assert provenance.index("The precedent step") > provenance.index(
+        "## 4. What this version adds"
+    )
+    assert provenance.index("The precedent step") < provenance.index("## 5. Drift")


Codegraph context
index_state: fresh
checked_at: 2026-12-22T22:46:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1456
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1456
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep, word-boundary, then Read of each site): the result template and refs/result.md are read by test_result_template_holds_every_field_and_parses (updated in this diff) and by the closeout command file only through its Outputs paragraph (edited in this diff). SKILL.md and commands/closeout.md must hold equal Will Do and Will Not Do bullets (tests/commands/test_closeout_command.py, run and green except the mirror test). The plugin copies under plugins/superclaude/ are regenerated by Task 5 and differ until then, so test_closeout_plugin_mirror_is_a_byte_copy_of_src is red between Task 1 and Task 5 by design (Task 2 text). Callers of _settle_why_tokens count only the rows whose first cell is issue, task, both or any, so the new precedent rows do not change the 16 pin.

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
