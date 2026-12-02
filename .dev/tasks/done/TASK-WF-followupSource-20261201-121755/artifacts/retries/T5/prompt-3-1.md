1c6a3be4781ba939d0bb5bedabb03599ce46d32a
Review one task for spec compliance.

Task brief: ## Task 5: Wire the audit into the closeout skill steps, result block and references

Depends on: Task 4

Edit `src/superclaude/skills/sc-closeout-protocol/SKILL.md`, `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`, `src/superclaude/skills/sc-closeout-protocol/refs/result.md`, `src/superclaude/skills/sc-closeout-protocol/templates/result.md`, `src/superclaude/commands/closeout.md` and `tests/skills/test_closeout_protocol.py`. In wave 2 of the skill, after the issue step (a) or (b) has ended and its `ISSUE` line shows `links=closing` (the issue may be open, closed by GitHub at merge, or closed by closeout), add a step that runs `settle.sh evidence` for the issue when no evidence directory exists yet, has this session write the done verdict file as in step (b), then runs `settle.sh audit <PR> --issue <N> --dir <D> --verdict <file> --match <M>`. The audit is run after the issue item has its final line and never changes that line. Add a top-level `audit` field to the result block (`templates/result.md`, `refs/result.md`) with the closed values `not_run`, `clear how=<token>`, `flagged remaining=<k>` and `escalated why=<token>`, so a failed audit keeps its reason; for a `flagged` result the `issue.handback` sentence names the issue number and the remaining count and says that nobody reopened or edited the issue. Document the `AUDIT` line shape and its closed `how` tokens (`not_closing`, `done`, `remaining`) and `why` tokens (`issue_lookup_failed`, `no_verdict`, `unclear`) in `refs/settle.md` in a paragraph after the line-shape table of section 2, not as rows of the `why` token table of section 3 (a test counts those rows). Update the one place where the result template says every key stays and none is added, `refs/result.md` (a mention of `closeout.audit`), the description of the result block in `src/superclaude/commands/closeout.md`, and in `tests/skills/test_closeout_protocol.py` the assertion in `test_result_template_holds_every_field_and_parses` (the exact key set at lines 3318 to 3326) so it expects the `audit` key, with its sample values. State in the skill that `Fixes`, `Closes` and `Refs` stay data that decide no item status and that the audit never changes the `ISSUE` line or the issue. When the skill points at its own files it uses `<skill base>` or installed paths, never a `src/superclaude/` path.

Acceptance criteria:
- The skill text, `refs/settle.md`, `refs/result.md` and `templates/result.md` name the audit step, the `AUDIT` line shapes and the `audit` result field with the same tokens as `settle.sh audit`; a test greps those four files for each token of the closed sets.
- `test_result_template_holds_every_field_and_parses` passes with the `audit` key in the template and the `closeout.audit` mention in `refs/result.md`; the count test of the `why` token table (near line 3217 of the test file) still passes unchanged.
- A `flagged` run keeps the `ISSUE` line byte-identical to an unflagged run (golden test), and the result template holds the four `audit` values with their reasons.
- `grep -rn 'src/superclaude' src/superclaude/skills/sc-closeout-protocol src/superclaude/commands/closeout.md` finds no new hit compared with the committed tree.
- `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py -q` passes, and `make sync-dev` followed by `make verify-sync` passes.

AC ids:
T5.AC1: The skill text, `refs/settle.md`, `refs/result.md` and `templates/result.md` name the audit step, the `AUDIT` line shapes and the `audit` result field with the same tokens as `settle.sh audit`; a test greps those four files for each token of the closed sets.
T5.AC2: `test_result_template_holds_every_field_and_parses` passes with the `audit` key in the template and the `closeout.audit` mention in `refs/result.md`; the count test of the `why` token table (near line 3217 of the test file) still passes unchanged.
T5.AC3: A `flagged` run keeps the `ISSUE` line byte-identical to an unflagged run (golden test), and the result template holds the four `audit` values with their reasons.
T5.AC4: `grep -rn 'src/superclaude' src/superclaude/skills/sc-closeout-protocol src/superclaude/commands/closeout.md` finds no new hit compared with the committed tree.
T5.AC5: `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py -q` passes, and `make sync-dev` followed by `make verify-sync` passes.
Global constraints: ---

# Issue 790 follow-up: coordinator brief rules, closeout already_closed and the post-merge Fixes audit

Source: ./source.md
Goal: The coordinator's own worker brief carries the Secrets line, the Fixes or Refs rule, the regression gate line and a hand-back round block in a test-pinned order; closeout's `already_closed` for an issue that GitHub closed at merge is confirmed and left unchanged; and a read-only audit after merge flags a merged `Fixes` pull request whose issue still has remaining items, whether the issue is open or closed.

## Constraints

- Edit sources under `src/superclaude/` and `tests/` only, then refresh the dev copies with `make sync-dev`; `.claude/` mirrors are never staged and never listed in a task.
- Never hardcode a `src/superclaude/` path in an installed primitive (a skill, command, agent, core file or hook text); name the installed path (`~/.claude/skills/sc-closeout-protocol/...`) when one skill points at another.
- Python runs only through `uv run` (for example `uv run pytest tests/issue_pipeline/test_brief.py -q`).
- No task makes a commit, a push or a pull request; the owner opens the pull request after approving this plan. Nothing touches `SuperClaude-Org`, and no Orca link flag is used.
- Do not change `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` or the `launch` subcommand: they shipped in pull request 1017. The wording this plan reuses is read from them, never edited.
Start sha: 1c6a3be4781ba939d0bb5bedabb03599ce46d32a
Diff against the start snapshot: diff --git a/src/superclaude/commands/closeout.md b/src/superclaude/commands/closeout.md
index 9cb02e9a1..6d4ce4496 100644
--- a/src/superclaude/commands/closeout.md
+++ b/src/superclaude/commands/closeout.md
@@ -51,7 +51,7 @@ Print the usage block and stop, with no write, for: no `<PR>`; a `<PR>` that is
 
 ## Outputs
 
-One YAML result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It holds the verdict of the truth check, who merged, the status of the issue, the entry and the task, the unmet criteria when the issue is not done, and one fixed sentence for each escalation. The skill writes its working files (an evidence file and a verdict file) in a private temporary directory outside the checkout and nothing else on disk.
+One YAML result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It holds the verdict of the truth check, who merged, the status of the issue, the entry and the task, the unmet criteria when the issue is not done, an `audit` field (a merged pull request that names the issue with a closing word while the done-check lists criteria not delivered is flagged; the audit only reports), and one fixed sentence for each escalation. The skill writes its working files (an evidence file and a verdict file) in a private temporary directory outside the checkout and nothing else on disk.
 
 ## Boundaries
 
diff --git a/src/superclaude/skills/sc-closeout-protocol/SKILL.md b/src/superclaude/skills/sc-closeout-protocol/SKILL.md
index 0193f4b96..ba52829ac 100644
--- a/src/superclaude/skills/sc-closeout-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-closeout-protocol/SKILL.md
@@ -39,7 +39,7 @@ Every status comes from a table in a script, from the verdict word and the read-
 | `templates/not-done-note.md` | rendered by `scripts/settle.sh issue` for a `not_done` verdict |
 | `templates/result.md` | wave 3: the fixed shape of the printed result block |
 | `scripts/branch-landed.sh` | wave 1: the truth check (adopted from Jay Wedgeworth) |
-| `scripts/settle.sh` | wave 2 and wave 3: the issue, evidence, entry, task and check steps |
+| `scripts/settle.sh` | wave 2 and wave 3: the issue, audit, evidence, entry, task and check steps |
 | `scripts/deny-names.txt` | data read by `scripts/settle.sh`: the names no output may contain |
 
 Every output file starts as a copy of its template (stub first) and is filled in place.
@@ -64,11 +64,12 @@ Run the waves in order. `<PR>` is the pull request number (the command gave it a
    - **(a) The find pass.** `<skill base>/scripts/settle.sh issue <PR> [--issue <N>] --match <M>` with no `--verdict`. Its line either ends the issue item (closed issue, a marker note, reopened, no issue, `merge_differs`) or says `why=no_verdict` with `n=<N>` for an open issue, which means the done-check is needed.
    - **(b) The done-check, only when (a) said `no_verdict` for an open issue and `<M>` is not `differs`.** Run `<skill base>/scripts/settle.sh evidence <PR> --issue <N>`; its `EVIDENCE` line gives `dir=<path>`, a private temporary directory outside the checkout. Read `<dir>/evidence.md` and `refs/done-check.md` and nothing else, and run no `gh` or `git` command of your own. Copy `templates/done-verdict.md` to `<dir>/done-verdict.md` (stub first), investigate, and fill it in place, listing what you checked in every verdict. Then run `settle.sh issue <PR> --issue <N> --verdict <dir>/done-verdict.md --dir <dir> --match <M> --what "<one plain sentence>"`, where the sentence follows the note rule of `refs/settle.md` (about the pull request's files, 25 words at most, no title, no name, no dash). When `evidence` prints `EVIDENCE fail why=gh_failed` there is no verdict file to write: make the next `issue` call without `--verdict`, which gives `no_verdict`, and do not retry the reads.
    - **(c) Entry and task.** Run `settle.sh entry --key <key> [--issue-open] --match <M>` and `settle.sh task <PR> [--issue <N>] [--issue-done] [--dispatch <id>] --match <M>`. `<key>` is `--entry-key` when given, else `<owner>__<repo>__<N>`. Pass `--issue-open` when the issue item did not end closed (`left_open`, `unclear`, `no_verdict`, `reopened` or any escalation); `--match differs` is still checked first. Pass `--dispatch` when it was given to the command: that dispatch's task is completed whatever the verdict. Without it the task is found by its title `<owner>/<repo>#<N>` (so pass `--issue <N>` whenever an issue number exists), and only when the issue item ended closed by a done verdict: pass `--issue-done` exactly when the `ISSUE` line is `settled how=closed_now`, or `already_final how=already_closed` with `note=posted` or `note=already_there`. Without `--dispatch` and without `--issue-done` (a `not_done` or unclear verdict, or no verdict) the script prints `escalated why=not_reached` and chooses no task, because a pull request can name any issue number. The title must match exactly one task that is not yet final (none is `none_found`, several are `escalated why=task_lookup_failed`). When no issue number exists (`no_issue_named`, `several_issues`, `not_an_issue` or `issue_lookup_failed`), the entry item is not reached unless `--entry-key` was given and the task item is not reached unless `--dispatch` was given: set such an item to `escalated why=not_reached` yourself (sentence in `refs/settle.md`).
-4. **Wave 3, check and return.** Load `refs/result.md` and `templates/result.md`. Run `<skill base>/scripts/settle.sh check`, giving it the three item lines (`ISSUE`, `ENTRY`, `TASK`) on standard input. On `CHECK_FAIL <item>` set that item to `escalated why=not_reached` and the result status to `partial`; never print an item with no final status. Print the one result block of `templates/result.md`, filled in. For an issue line `settled ... how=left_open`, copy the hand-back values as `refs/result.md` says (`issue.remaining[]` from the unmet criteria of the verdict file, `issue.remaining_file`, `issue.handback_text`) and leave the temporary directory in place; do not delete it.
+   - **(d) The audit, only when the `ISSUE` line shows `links=closing` and `<M>` is not `differs`.** The issue may be open, already closed (by the merge or by a person) or closed by this run; the audit reads the link and the verdict and never the state. If (b) ran, reuse its `<dir>` and its verdict file. Otherwise run `settle.sh evidence <PR> --issue <N>`, copy and fill `templates/done-verdict.md` in `<dir>/done-verdict.md` as in (b), then run `settle.sh audit <PR> --issue <N> --verdict <dir>/done-verdict.md --dir <dir> --match <M>`. When `evidence` prints `EVIDENCE fail why=gh_failed` there is no verdict file to write: skip the audit and print `audit: not_run`; the `check` step is not affected. Its `AUDIT` line, `AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none`, goes into the `audit` field of the result (`refs/result.md`). The status is `clear` (`how=not_closing` or `how=done`), `flagged` (`how=remaining`, ending `remaining=<k>`) or `escalated` (`why=<token>`, one of `issue_lookup_failed`, `no_verdict`, `unclear`, `merge_differs`, `no_issue_named`, `several_issues` or `not_an_issue`); `refs/settle.md` section 2 has the shapes. The audit only reports: it writes nothing, never changes the `ISSUE` line, the issue, the entry or the task, and the words `Fixes`, `Closes` and `Refs` still decide no item status. A `flagged` line (`remaining=<k>`) means the pull request named the issue with a closing word while the done-check lists `<k>` criteria not delivered.
+4. **Wave 3, check and return.** Load `refs/result.md` and `templates/result.md`. Run `<skill base>/scripts/settle.sh check`, giving it the three item lines (`ISSUE`, `ENTRY`, `TASK`) on standard input. On `CHECK_FAIL <item>` set that item to `escalated why=not_reached` and the result status to `partial`; never print an item with no final status. Print the one result block of `templates/result.md`, filled in. For an issue line `settled ... how=left_open`, or an `audit` that is `flagged` (`refs/result.md`, the hand-back section), copy the hand-back values as `refs/result.md` says (`issue.remaining[]` from the unmet criteria of the verdict file, `issue.remaining_file`, `issue.handback_text`) and leave the temporary directory in place; do not delete it.
 
 ## Return contract
 
-Print the result block last, also after a stop. It is printed from wave 0 on: a STOP in wave 0 or wave 1 prints the block with `status: stopped`, the STOP code in `stop`, and `null` in the three item fields (the exact rules are in `refs/result.md`). A usage stop of the command (a bad or missing argument) prints only the usage, before this skill starts, and no block. The block is the only output: there is no second summary. `status: complete` means no item is `escalated`; `partial` means at least one is, and each has its fixed sentence in `escalations`; `stopped` means the verdict is not `MERGED` or a STOP code fired. The block never names the agent or the model.
+Print the result block last, also after a stop. It is printed from wave 0 on: a STOP in wave 0 or wave 1 prints the block with `status: stopped`, the STOP code in `stop`, and `null` in the three item fields (the exact rules are in `refs/result.md`). A usage stop of the command (a bad or missing argument) prints only the usage, before this skill starts, and no block. The block is the only output: there is no second summary. `status: complete` means no item is `escalated`; `partial` means at least one is, and each has its fixed sentence in `escalations`; `stopped` means the verdict is not `MERGED` or a STOP code fired. The block never names the agent or the model. It also holds the `audit` field of step (d) (`not_run` when the step did not run); the audit is not an item and never changes `status`.
 
 ## Error handling
 
@@ -91,6 +92,7 @@ Print the result block last, also after a stop. It is printed from wave 0 on: a
 | Entry: `why=surface_absent` or `why=entry_command_failed` | Not a stop: that item is `escalated` with its sentence |
 | Task: `why=no_orca`, `why=no_orca_run`, `why=task_lookup_failed` (also for several matching tasks) or `why=write_failed` | Not a stop: that item is `escalated` with its sentence |
 | Task: no `--dispatch` and no `--issue-done` (`why=not_reached`) | Not a stop: no task is chosen by its title; a person settles it from the coordinator's session, or runs closeout again with `--dispatch` |
+| `AUDIT escalated` (its tokens are in `refs/settle.md` section 2) | Not a stop and not an item: the `audit` field carries `escalated why=<token>`, nothing is written, the status does not change |
 | `settle.sh check` prints `CHECK_FAIL <item>` | Set that item to `escalated why=not_reached`, status `partial` (`why=not_reached` is also the value for an item wave 2 did not reach) |
 | `settle.sh` prints `SETTLE_FAIL <reason>` (exit 2, bad arguments or a directory that cannot be made) | Treat the item as `escalated why=not_reached` and print the reason in `escalations` |
 
diff --git a/src/superclaude/skills/sc-closeout-protocol/refs/result.md b/src/superclaude/skills/sc-closeout-protocol/refs/result.md
index 8e3eb898c..80c1d4869 100644
--- a/src/superclaude/skills/sc-closeout-protocol/refs/result.md
+++ b/src/superclaude/skills/sc-closeout-protocol/refs/result.md
@@ -15,6 +15,7 @@ Print one YAML block last, also after a stop. It is the only output; there is no
 | `closeout.merge_commit` | the first 7 characters of the merge commit, or `null` |
 | `closeout.match` | `same`, `differs` or `unchecked` from the `MERGED` line, else `null` |
 | `closeout.pr_links_issue` | the `links=` value of the `ISSUE` line: `closing`, `refs` or `none`; `null` when there is no `ISSUE` line |
+| `closeout.audit` | the post-merge audit of step (d): `not_run`, or the `AUDIT` line in its short form `clear how=<token>`, `flagged remaining=<k>` or `escalated why=<token>` (below) |
 | `closeout.issue` | `number`, `status`, `detail`, `note`, `handback`, `remaining_file`, `remaining`, `handback_text` (below) |
 | `closeout.entry` | `key`, `status`, `detail` |
 | `closeout.task` | `id`, `status`, `detail`, `dispatch` |
@@ -23,6 +24,8 @@ Print one YAML block last, also after a stop. It is the only output; there is no
 
 `status` of an item is one of the four words `settled`, `already_final`, `none_found`, `escalated` (`refs/settle.md`). `detail` is the `how` or `why` token of its line. `issue.note` is the `note=` value of the `ISSUE` line: `posted` (this run posted the note, the done note or the not-done note), `already_there` (a note with the marker was already on the issue), `none` (no note was written or found) or `null` (the run stopped before the issue item). `task.dispatch` is the `dispatch=` value of the `TASK` line, or `null`.
 
+The `audit` field (`closeout.audit`) is not an item: it adds no `escalations` entry, never turns `complete` into `partial`, and never changes the `ISSUE` line. It is `not_run` when step (d) did not run: the `ISSUE` line has no `links=closing`, `--match differs` was passed, `evidence` printed `EVIDENCE fail why=gh_failed` (so no verdict file exists), or the run stopped before the issue item. Otherwise it is the `AUDIT` line without its first word, its `n=`, `links=` and `note=` values, so that `AUDIT clear n=12 links=closing how=done note=none` prints `clear how=done` and `AUDIT flagged n=12 links=closing how=remaining note=none remaining=2` prints `flagged remaining=2`; an escalated audit prints `escalated why=<token>`. The line shape is `AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none` (`refs/settle.md` section 2): the `how` tokens are `not_closing`, `done` and `remaining`, and the `why` tokens are `issue_lookup_failed`, `no_verdict`, `unclear`, `merge_differs`, `no_issue_named`, `several_issues` and `not_an_issue`. A flagged audit does not reopen or edit the issue; it is reported and handed back (below).
+
 An `escalations` entry is the fixed sentence from `refs/settle.md` for its `why` token. For `why=unclear` the sentence is followed by the verdict's `unsettled:` and `question:` lines, copied as they are; they are the only text in the block that the model wrote.
 
 ## complete, partial, stopped
@@ -37,15 +40,17 @@ Before printing, run `settle.sh check` with the three item lines (`ISSUE`, `ENTR
 
 Two rules apply to every item step. `--match differs` is checked first, before any read or write, so it also wins over a `done` verdict and over `--issue-open`. `--issue-open` means the issue item did not end closed, and then the entry item is `already_final` with `how=issue_open` and the report command is not run.
 
-## The hand-back (when the issue item is `settled` with `how=left_open`)
+## The hand-back (when the issue item is `settled` with `how=left_open`, or the audit is `flagged`)
 
 Copy these values with no judgment from the `ISSUE` line and from the verdict file the script already checked:
 
-- `issue.handback: remaining`. Every other issue line, a `done` and its close, an issue that was already closed, a rerun after a failed close and an escalation of any kind (`unclear` included), prints `none`; a run that stopped before the issue item prints `null`.
+- `issue.handback: remaining`. Every other issue line, a `done` and its close, an issue that was already closed, a rerun after a failed close and an escalation of any kind (`unclear` included), prints `none` (a flagged audit changes that for an already closed issue, below); a run that stopped before the issue item prints `null`.
 - `issue.remaining_file` is the path of `done-verdict.md` in the private temporary directory (the `dir=` of the `EVIDENCE` line). It is `null` when `handback` is not `remaining`.
 - `issue.remaining` has one line for each criterion whose delivered word in the verdict file is `partly` or `not_delivered`, in the order of the file, with no cap (the comment lists at most 10; the block lists all). A line is `<criterion> (delivered in part by PR #<n>)` or `<criterion> (no pull request yet)`. The number of lines equals the `remaining=<k>` value of the line. It is `[]` when `handback` is not `remaining`.
 - `issue.handback_text` is the hand-back sentence of `refs/settle.md` with the issue number filled in and nothing else changed. It is `null` when `handback` is not `remaining`.
 
+A `flagged` audit hands back too, when the issue item did not already do so (`issue.handback` would print `none`, in practice an issue that was already closed): then `issue.handback` is `remaining`, `issue.remaining_file` is the verdict file the audit read, `issue.remaining` lists the unmet criteria of that file by the same rule, and `issue.handback_text` is the audit sentence of `refs/settle.md` with the issue number and the count (`<k>` of the `AUDIT` line) filled in. `issue.status`, `issue.detail` and `issue.note` keep the values of the `ISSUE` line, so an issue that was already closed still prints `already_final` and `already_closed`. An issue that ends `left_open` and is also `flagged` keeps the hand-back of the `left_open` case and its sentence; the audit sentence is not used for it.
+
 The skill does not delete the temporary directory (the operating system's temporary space does). A caller that needs the criteria later copies them into its own state at once. The skill starts no worker, writes no plan and counts no rounds: a rerun that finds the issue still not done returns the same unmet criteria again.
 
 ## How the orchestrator calls the scripts directly
@@ -56,6 +61,7 @@ The orchestrator may call the skill (`Skill sc:closeout-protocol`), which is the
 <S>branch-landed.sh <PR>                                                        one line, exit 0 only for MERGED
 <S>settle.sh issue <PR> [--issue N] [--match M]                                 the find pass: no --verdict, one line
 <S>settle.sh evidence <PR> --issue N                                            one line with dir=D; writes the evidence file (read only)
+<S>settle.sh audit <PR> --issue N --verdict F --dir D [--match M]               one line, an AUDIT line; writes nothing
 <S>settle.sh issue <PR> --issue N --verdict F --dir D [--what TEXT] [--match M] one line
 <S>settle.sh entry --key <key> [--issue-open] [--match M]                       one line
 <S>settle.sh task <PR> [--issue N] [--issue-done] [--dispatch ID | --title T] [--match M]  one line
diff --git a/src/superclaude/skills/sc-closeout-protocol/refs/settle.md b/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
index ea3c77be8..8f03b5ad6 100644
--- a/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
+++ b/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
@@ -25,6 +25,8 @@ Each script step prints one stdout line: `<ITEM> <status> <key>=<value> ... how=
 | `EVIDENCE` | `EVIDENCE ok prs=<k> comments=<c> events=<e> truncated=<yes or no> dir=<path>` or `EVIDENCE fail why=gh_failed` |
 | `CHECK` | `CHECK ok` or `CHECK_FAIL <item>` |
 
+The audit step (`settle.sh audit`, step (d) of the skill) prints its own line, `AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none`, with the status `clear` or `flagged`. A `flagged` line ends with `remaining=<k>`, and `why=<token>` replaces `how=<token>` when it is `escalated`. A lookup stop prints only what is known by then: `n=` is missing for `not_an_issue`, `no_issue_named`, `several_issues`, for `issue_lookup_failed` before the issue is found and for `merge_differs` without `--issue`, and `links=` is missing for `merge_differs` and for `issue_lookup_failed` before the link is read. Exit 0 for `clear` and `flagged`, exit 1 for `escalated`. The `audit` field of the result block (`closeout.audit`) is `not_run` when the step did not run, else this line in its short form (`refs/result.md`). It is a report only: it writes nothing and never changes the `ISSUE` line or the issue, and the link word still decides no status of the issue item. Its `how` tokens are `not_closing` (the pull request does not name the issue with a closing word, so no verdict is read), `done` (the verdict says every criterion is delivered) and `remaining` (the verdict lists `<k>` criteria that are not delivered, so the closing word named an issue that still has items left). Its `why` tokens are the ones of the issue step: `issue_lookup_failed`, `no_verdict` and `unclear`, `merge_differs` when `--match differs` is passed, and `no_issue_named`, `several_issues` and `not_an_issue` from the issue lookup; their sentences are in section 3. The state of the issue (open, closed by the merge, or closed by this run) does not change the audit, so a still open or reopened issue is audited like a closed one.
+
 Closed sets of `how` tokens: issue `closed_now`, `already_closed`, `left_open`; entry `moved`, `already_closed`, `issue_open`; task `completed`, `already_completed`, `already_failed`.
 
 Closed sets of `why` tokens: issue `no_issue_named`, `several_issues`, `not_an_issue`, `issue_lookup_failed`, `no_verdict`, `unclear`, `reopened`, `note_failed`, `close_failed`; entry `surface_absent`, `entry_command_failed`; task `no_orca`, `no_orca_run`, `task_lookup_failed`, `write_failed`; for all three `merge_differs`; for any item `not_reached` (the skill sets it when the check fails an item). The evidence step alone also prints `gh_failed`.
@@ -67,6 +69,14 @@ The issue is not done and stays open with one note of what remains. The orchestr
 
 `settle.sh check` does not read this sentence (it checks the three item lines); a test does.
 
+### The audit sentence
+
+When the `audit` field of the result is `flagged` and the issue item did not itself end with the hand-back above (`issue.handback` would be `none`: in practice an issue that was already closed when this run read it), `issue.handback_text` holds exactly this sentence, with the issue's number and the count filled in by the printing step and nothing else changed:
+
+This pull request names the issue with a closing word, but the done-check lists <k> criteria that are not delivered. Closeout reopened nothing and edited nothing; the orchestrator takes the rest from here; by hand, run `/sc:issue --plan <N>` and start a worker on what remains.
+
+The count is the `remaining=<k>` value of the `AUDIT` line. A test reads this sentence too.
+
 ## 4. The note's one sentence
 
 The closing note carries one sentence, `--what`, written by the model: one plain sentence from the pull request's files, at most 25 words. Without `--what`, or when the sentence fails the title, name or dash checks of section 6, the script writes "`<n>` files changed." in its place.
diff --git a/src/superclaude/skills/sc-closeout-protocol/templates/result.md b/src/superclaude/skills/sc-closeout-protocol/templates/result.md
index d4e2a4909..f3ccf1365 100644
--- a/src/superclaude/skills/sc-closeout-protocol/templates/result.md
+++ b/src/superclaude/skills/sc-closeout-protocol/templates/result.md
@@ -9,6 +9,7 @@ closeout:
   merge_commit: <first 7 characters or null>
   match: same | differs | unchecked | null
   pr_links_issue: closing | refs | none | null
+  audit: not_run | clear how=<not_closing or done> | flagged remaining=<k> | escalated why=<issue_lookup_failed, no_verdict, unclear, merge_differs, no_issue_named, several_issues or not_an_issue>
   issue:
     number: <number or null>
     status: <settled | already_final | none_found | escalated | null>
diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index a57893dd3..78fe12d4c 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -3320,7 +3320,7 @@ def test_result_template_holds_every_field_and_parses() -> None:
         data = yaml.safe_load(text)
         assert list(data) == ["closeout"]
         closeout = data["closeout"]
-        wanted = {*top, "pr_links_issue", *nested, "escalations", "stop"}
+        wanted = {*top, "pr_links_issue", "audit", *nested, "escalations", "stop"}
         assert set(closeout) == wanted
         for key, inner in nested.items():
             assert set(closeout[key]) == set(inner), key
@@ -3333,9 +3333,16 @@ def test_result_template_holds_every_field_and_parses() -> None:
     )
     for value in ("remaining", "none", "null"):
         assert value in back_line
+    audit_line = next(
+        ln for ln in block.splitlines() if ln.strip().startswith("audit:")
+    )
+    for value in ("not_run", "clear how=", "flagged remaining=", "escalated why="):
+        assert value in audit_line
+    for token in (*AUDIT_HOW_TOKENS, *AUDIT_WHY_TOKENS):
+        assert _has_token(audit_line, token), token
     # refs/result.md describes every key of the template.
     ref = (REFS_DIR / "result.md").read_text(encoding="utf-8")
-    for key in (*top, "pr_links_issue", "escalations", "stop"):
+    for key in (*top, "pr_links_issue", "audit", "escalations", "stop"):
         assert f"`closeout.{key}`" in ref, key
     for key, inner in nested.items():
         assert f"`closeout.{key}`" in ref, key
@@ -3800,6 +3807,110 @@ def test_audit_bad_arguments_print_settle_fail(
     assert res.code == 2 and res.line.startswith("SETTLE_FAIL "), res.stdout
 
 
+AUDIT_HOW_TOKENS = ("not_closing", "done", "remaining")
+AUDIT_WHY_TOKENS = (
+    "issue_lookup_failed",
+    "no_verdict",
+    "unclear",
+    "merge_differs",
+    "no_issue_named",
+    "several_issues",
+    "not_an_issue",
+)
+AUDIT_SENTENCE = (
+    "This pull request names the issue with a closing word, but the done-check "
+    "lists <k> criteria that are not delivered. Closeout reopened nothing and edited "
+    "nothing; the orchestrator takes the rest from here; by hand, run "
+    "`/sc:issue --plan <N>` and start a worker on what remains."
+)
+
+
+AUDIT_STATUS_WORDS = ("clear", "flagged", "escalated")
+
+
+def _has_token(text: str, token: str) -> bool:
+    return (
+        re.search(rf"(?<![A-Za-z_]){re.escape(token)}(?![A-Za-z_])", text) is not None
+    )
+
+
+def _fn_body(script: str, name: str) -> str:
+    found = re.search(rf"^{name}\(\) \{{\n(.*?)^\}}", script, re.M | re.S)
+    assert found, name
+    return found.group(1)
+
+
+def test_the_audit_tokens_and_field_are_written_in_the_skill_files() -> None:
+    files = {
+        "SKILL.md": SKILL_MD.read_text(encoding="utf-8"),
+        "refs/settle.md": (REFS_DIR / "settle.md").read_text(encoding="utf-8"),
+        "refs/result.md": (REFS_DIR / "result.md").read_text(encoding="utf-8"),
+        "templates/result.md": (TEMPLATES_DIR / "result.md").read_text(
+            encoding="utf-8"
+        ),
+    }
+    # Every closed-set token is named in each of the four files, one file at a time.
+    for name, text in files.items():
+        for token in (
+            *AUDIT_STATUS_WORDS,
+            *AUDIT_HOW_TOKENS,
+            *AUDIT_WHY_TOKENS,
+            "not_run",
+        ):
+            assert _has_token(text, token), (name, token)
+        assert "audit" in text, name
+    skill, settle = files["SKILL.md"], files["refs/settle.md"]
+    result, template = files["refs/result.md"], files["templates/result.md"]
+    for name in ("SKILL.md", "refs/settle.md", "refs/result.md"):
+        assert "`AUDIT <status> n=<N> links=" in files[name], name
+        assert "settle.sh audit" in files[name], name
+    assert "(d) The audit" in skill and "`links=closing`" in skill
+    for value in ("clear how=", "flagged remaining=", "escalated why="):
+        assert value in result and value in template, value
+    # The audit is a report only, in the skill, the reference and the script header.
+    assert "never changes the `ISSUE` line" in skill
+    assert "never changes the `ISSUE` line" in result
+    assert "writes nothing" in settle and "writes nothing" in skill
+    assert "settle.sh audit" in SETTLE.read_text(encoding="utf-8")
+    # The audit sentence is written word for word, once, in the settle reference.
+    assert settle.count(AUDIT_SENTENCE) == 1
+    assert "audit sentence of `refs/settle.md`" in result
+    # A flagged audit of an issue that ends left_open keeps the left_open hand-back.
+    assert "keeps the hand-back of the `left_open` case and its sentence" in result
+
+
+def test_the_documented_audit_tokens_are_the_ones_settle_sh_can_print() -> None:
+    script = SETTLE.read_text(encoding="utf-8")
+    audit_body = _fn_body(script, "cmd_audit")
+    for helper in ("load_pr", "find_issue", "read_issue"):
+        assert helper in audit_body, helper
+    bodies = "\n".join(
+        _fn_body(script, name)
+        for name in ("cmd_audit", "load_pr", "find_issue", "read_issue")
+    )
+    printed = re.findall(r"issue_out (\w+) (how|why)=(\w+)", bodies)
+    assert {s for s, _, _ in printed} == set(AUDIT_STATUS_WORDS)
+    assert {v for _, k, v in printed if k == "how"} == set(AUDIT_HOW_TOKENS)
+    assert {v for _, k, v in printed if k == "why"} == set(AUDIT_WHY_TOKENS)
+
+
+@pytest.mark.parametrize("state", ["CLOSED", "OPEN"])
+def test_a_flagged_audit_leaves_the_issue_line_as_an_unflagged_run_does(
+    scratch: Scratch, state: str
+) -> None:
+    issue_lines: list[str] = []
+    statuses: list[str] = []
+    for text in (verdict_text("not_done", criteria=TWO_REMAINING), verdict_text()):
+        make_world(scratch, state=state)
+        issue_lines.append(run_issue(scratch).line)
+        audit = audit_with_verdict(scratch, text)
+        issue_lines.append(run_issue(scratch).line)
+        statuses.append(audit.line.split()[1])
+        assert writes(scratch) == []
+    assert statuses == ["flagged", "clear"]
+    assert len(set(issue_lines)) == 1, issue_lines
+
+
 def test_the_audit_adds_no_pull_request_read_line_to_the_script() -> None:
     text = SETTLE.read_text(encoding="utf-8")
     view = 'PRJ=$(gh pr view "$PR" --repo "$GH_REPO" --json '


Codegraph context
index_state: fresh
checked_at: 2026-12-01T13:39:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none. The diff changes Markdown text and test functions only; settle.sh is unchanged by this task (Grep/Read floor used).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-closeout-protocol/SKILL.md b/src/superclaude/skills/sc-closeout-protocol/SKILL.md
index 760d03e85..ba52829ac 100644
--- a/src/superclaude/skills/sc-closeout-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-closeout-protocol/SKILL.md
@@ -64,7 +64,7 @@ Run the waves in order. `<PR>` is the pull request number (the command gave it a
    - **(a) The find pass.** `<skill base>/scripts/settle.sh issue <PR> [--issue <N>] --match <M>` with no `--verdict`. Its line either ends the issue item (closed issue, a marker note, reopened, no issue, `merge_differs`) or says `why=no_verdict` with `n=<N>` for an open issue, which means the done-check is needed.
    - **(b) The done-check, only when (a) said `no_verdict` for an open issue and `<M>` is not `differs`.** Run `<skill base>/scripts/settle.sh evidence <PR> --issue <N>`; its `EVIDENCE` line gives `dir=<path>`, a private temporary directory outside the checkout. Read `<dir>/evidence.md` and `refs/done-check.md` and nothing else, and run no `gh` or `git` command of your own. Copy `templates/done-verdict.md` to `<dir>/done-verdict.md` (stub first), investigate, and fill it in place, listing what you checked in every verdict. Then run `settle.sh issue <PR> --issue <N> --verdict <dir>/done-verdict.md --dir <dir> --match <M> --what "<one plain sentence>"`, where the sentence follows the note rule of `refs/settle.md` (about the pull request's files, 25 words at most, no title, no name, no dash). When `evidence` prints `EVIDENCE fail why=gh_failed` there is no verdict file to write: make the next `issue` call without `--verdict`, which gives `no_verdict`, and do not retry the reads.
    - **(c) Entry and task.** Run `settle.sh entry --key <key> [--issue-open] --match <M>` and `settle.sh task <PR> [--issue <N>] [--issue-done] [--dispatch <id>] --match <M>`. `<key>` is `--entry-key` when given, else `<owner>__<repo>__<N>`. Pass `--issue-open` when the issue item did not end closed (`left_open`, `unclear`, `no_verdict`, `reopened` or any escalation); `--match differs` is still checked first. Pass `--dispatch` when it was given to the command: that dispatch's task is completed whatever the verdict. Without it the task is found by its title `<owner>/<repo>#<N>` (so pass `--issue <N>` whenever an issue number exists), and only when the issue item ended closed by a done verdict: pass `--issue-done` exactly when the `ISSUE` line is `settled how=closed_now`, or `already_final how=already_closed` with `note=posted` or `note=already_there`. Without `--dispatch` and without `--issue-done` (a `not_done` or unclear verdict, or no verdict) the script prints `escalated why=not_reached` and chooses no task, because a pull request can name any issue number. The title must match exactly one task that is not yet final (none is `none_found`, several are `escalated why=task_lookup_failed`). When no issue number exists (`no_issue_named`, `several_issues`, `not_an_issue` or `issue_lookup_failed`), the entry item is not reached unless `--entry-key` was given and the task item is not reached unless `--dispatch` was given: set such an item to `escalated why=not_reached` yourself (sentence in `refs/settle.md`).
-   - **(d) The audit, only when the `ISSUE` line shows `links=closing` and `<M>` is not `differs`.** The issue may be open, already closed (by the merge or by a person) or closed by this run; the audit reads the link and the verdict and never the state. If (b) ran, reuse its `<dir>` and its verdict file. Otherwise run `settle.sh evidence <PR> --issue <N>`, copy and fill `templates/done-verdict.md` in `<dir>/done-verdict.md` as in (b), then run `settle.sh audit <PR> --issue <N> --verdict <dir>/done-verdict.md --dir <dir> --match <M>`. When `evidence` prints `EVIDENCE fail why=gh_failed` there is no verdict file to write: skip the audit and print `audit: not_run`; the `check` step is not affected. Its `AUDIT` line goes into the `audit` field of the result (`refs/result.md`). The audit only reports: it writes nothing, never changes the `ISSUE` line, the issue, the entry or the task, and the words `Fixes`, `Closes` and `Refs` still decide no item status. A `flagged` line (`remaining=<k>`) means the pull request named the issue with a closing word while the done-check lists `<k>` criteria not delivered.
+   - **(d) The audit, only when the `ISSUE` line shows `links=closing` and `<M>` is not `differs`.** The issue may be open, already closed (by the merge or by a person) or closed by this run; the audit reads the link and the verdict and never the state. If (b) ran, reuse its `<dir>` and its verdict file. Otherwise run `settle.sh evidence <PR> --issue <N>`, copy and fill `templates/done-verdict.md` in `<dir>/done-verdict.md` as in (b), then run `settle.sh audit <PR> --issue <N> --verdict <dir>/done-verdict.md --dir <dir> --match <M>`. When `evidence` prints `EVIDENCE fail why=gh_failed` there is no verdict file to write: skip the audit and print `audit: not_run`; the `check` step is not affected. Its `AUDIT` line, `AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none`, goes into the `audit` field of the result (`refs/result.md`). The status is `clear` (`how=not_closing` or `how=done`), `flagged` (`how=remaining`, ending `remaining=<k>`) or `escalated` (`why=<token>`, one of `issue_lookup_failed`, `no_verdict`, `unclear`, `merge_differs`, `no_issue_named`, `several_issues` or `not_an_issue`); `refs/settle.md` section 2 has the shapes. The audit only reports: it writes nothing, never changes the `ISSUE` line, the issue, the entry or the task, and the words `Fixes`, `Closes` and `Refs` still decide no item status. A `flagged` line (`remaining=<k>`) means the pull request named the issue with a closing word while the done-check lists `<k>` criteria not delivered.
 4. **Wave 3, check and return.** Load `refs/result.md` and `templates/result.md`. Run `<skill base>/scripts/settle.sh check`, giving it the three item lines (`ISSUE`, `ENTRY`, `TASK`) on standard input. On `CHECK_FAIL <item>` set that item to `escalated why=not_reached` and the result status to `partial`; never print an item with no final status. Print the one result block of `templates/result.md`, filled in. For an issue line `settled ... how=left_open`, or an `audit` that is `flagged` (`refs/result.md`, the hand-back section), copy the hand-back values as `refs/result.md` says (`issue.remaining[]` from the unmet criteria of the verdict file, `issue.remaining_file`, `issue.handback_text`) and leave the temporary directory in place; do not delete it.
 
 ## Return contract
diff --git a/src/superclaude/skills/sc-closeout-protocol/refs/result.md b/src/superclaude/skills/sc-closeout-protocol/refs/result.md
index bad80efd1..80c1d4869 100644
--- a/src/superclaude/skills/sc-closeout-protocol/refs/result.md
+++ b/src/superclaude/skills/sc-closeout-protocol/refs/result.md
@@ -24,7 +24,7 @@ Print one YAML block last, also after a stop. It is the only output; there is no
 
 `status` of an item is one of the four words `settled`, `already_final`, `none_found`, `escalated` (`refs/settle.md`). `detail` is the `how` or `why` token of its line. `issue.note` is the `note=` value of the `ISSUE` line: `posted` (this run posted the note, the done note or the not-done note), `already_there` (a note with the marker was already on the issue), `none` (no note was written or found) or `null` (the run stopped before the issue item). `task.dispatch` is the `dispatch=` value of the `TASK` line, or `null`.
 
-The `audit` field (`closeout.audit`) is not an item: it adds no `escalations` entry, never turns `complete` into `partial`, and never changes the `ISSUE` line. It is `not_run` when step (d) did not run: the `ISSUE` line has no `links=closing`, `--match differs` was passed, `evidence` printed `EVIDENCE fail why=gh_failed` (so no verdict file exists), or the run stopped before the issue item. Otherwise it is the `AUDIT` line without its first word, its `n=`, `links=` and `note=` values, so that `AUDIT clear n=12 links=closing how=done note=none` prints `clear how=done` and `AUDIT flagged n=12 links=closing how=remaining note=none remaining=2` prints `flagged remaining=2`; an escalated audit prints `escalated why=<token>` (the tokens are in `refs/settle.md`). A flagged audit does not reopen or edit the issue; it is reported and handed back (below).
+The `audit` field (`closeout.audit`) is not an item: it adds no `escalations` entry, never turns `complete` into `partial`, and never changes the `ISSUE` line. It is `not_run` when step (d) did not run: the `ISSUE` line has no `links=closing`, `--match differs` was passed, `evidence` printed `EVIDENCE fail why=gh_failed` (so no verdict file exists), or the run stopped before the issue item. Otherwise it is the `AUDIT` line without its first word, its `n=`, `links=` and `note=` values, so that `AUDIT clear n=12 links=closing how=done note=none` prints `clear how=done` and `AUDIT flagged n=12 links=closing how=remaining note=none remaining=2` prints `flagged remaining=2`; an escalated audit prints `escalated why=<token>`. The line shape is `AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none` (`refs/settle.md` section 2): the `how` tokens are `not_closing`, `done` and `remaining`, and the `why` tokens are `issue_lookup_failed`, `no_verdict`, `unclear`, `merge_differs`, `no_issue_named`, `several_issues` and `not_an_issue`. A flagged audit does not reopen or edit the issue; it is reported and handed back (below).
 
 An `escalations` entry is the fixed sentence from `refs/settle.md` for its `why` token. For `why=unclear` the sentence is followed by the verdict's `unsettled:` and `question:` lines, copied as they are; they are the only text in the block that the model wrote.
 
@@ -49,7 +49,7 @@ Copy these values with no judgment from the `ISSUE` line and from the verdict fi
 - `issue.remaining` has one line for each criterion whose delivered word in the verdict file is `partly` or `not_delivered`, in the order of the file, with no cap (the comment lists at most 10; the block lists all). A line is `<criterion> (delivered in part by PR #<n>)` or `<criterion> (no pull request yet)`. The number of lines equals the `remaining=<k>` value of the line. It is `[]` when `handback` is not `remaining`.
 - `issue.handback_text` is the hand-back sentence of `refs/settle.md` with the issue number filled in and nothing else changed. It is `null` when `handback` is not `remaining`.
 
-A `flagged` audit hands back too, when the issue item did not already do so (`issue.handback` would print `none`, in practice an issue that was already closed): then `issue.handback` is `remaining`, `issue.remaining_file` is the verdict file the audit read, `issue.remaining` lists the unmet criteria of that file by the same rule, and `issue.handback_text` is the audit sentence of `refs/settle.md` with the issue number and the count (`<k>` of the `AUDIT` line) filled in. `issue.status`, `issue.detail` and `issue.note` keep the values of the `ISSUE` line, so an issue that was already closed still prints `already_final` and `already_closed`.
+A `flagged` audit hands back too, when the issue item did not already do so (`issue.handback` would print `none`, in practice an issue that was already closed): then `issue.handback` is `remaining`, `issue.remaining_file` is the verdict file the audit read, `issue.remaining` lists the unmet criteria of that file by the same rule, and `issue.handback_text` is the audit sentence of `refs/settle.md` with the issue number and the count (`<k>` of the `AUDIT` line) filled in. `issue.status`, `issue.detail` and `issue.note` keep the values of the `ISSUE` line, so an issue that was already closed still prints `already_final` and `already_closed`. An issue that ends `left_open` and is also `flagged` keeps the hand-back of the `left_open` case and its sentence; the audit sentence is not used for it.
 
 The skill does not delete the temporary directory (the operating system's temporary space does). A caller that needs the criteria later copies them into its own state at once. The skill starts no worker, writes no plan and counts no rounds: a rerun that finds the issue still not done returns the same unmet criteria again.
 
diff --git a/src/superclaude/skills/sc-closeout-protocol/refs/settle.md b/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
index fbea8816d..8f03b5ad6 100644
--- a/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
+++ b/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
@@ -25,7 +25,7 @@ Each script step prints one stdout line: `<ITEM> <status> <key>=<value> ... how=
 | `EVIDENCE` | `EVIDENCE ok prs=<k> comments=<c> events=<e> truncated=<yes or no> dir=<path>` or `EVIDENCE fail why=gh_failed` |
 | `CHECK` | `CHECK ok` or `CHECK_FAIL <item>` |
 
-The audit step prints its own line, `AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none`, with the status `clear` or `flagged`. A `flagged` line ends with `remaining=<k>`, and `why=<token>` replaces `how=<token>` when it is `escalated`. Exit 0 for `clear` and `flagged`, exit 1 for `escalated`. It is a report only: it writes nothing and never changes the `ISSUE` line or the issue, and the link word still decides no status of the issue item. Its `how` tokens are `not_closing` (the pull request does not name the issue with a closing word, so no verdict is read), `done` (the verdict says every criterion is delivered) and `remaining` (the verdict lists `<k>` criteria that are not delivered, so the closing word named an issue that still has items left). Its `why` tokens are the ones of the issue step: `issue_lookup_failed`, `no_verdict` and `unclear`, `merge_differs` when `--match differs` is passed, and `no_issue_named`, `several_issues` and `not_an_issue` from the issue lookup; their sentences are in section 3. The state of the issue (open, closed by the merge, or closed by this run) does not change the audit, so a still open or reopened issue is audited like a closed one.
+The audit step (`settle.sh audit`, step (d) of the skill) prints its own line, `AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none`, with the status `clear` or `flagged`. A `flagged` line ends with `remaining=<k>`, and `why=<token>` replaces `how=<token>` when it is `escalated`. A lookup stop prints only what is known by then: `n=` is missing for `not_an_issue`, `no_issue_named`, `several_issues`, for `issue_lookup_failed` before the issue is found and for `merge_differs` without `--issue`, and `links=` is missing for `merge_differs` and for `issue_lookup_failed` before the link is read. Exit 0 for `clear` and `flagged`, exit 1 for `escalated`. The `audit` field of the result block (`closeout.audit`) is `not_run` when the step did not run, else this line in its short form (`refs/result.md`). It is a report only: it writes nothing and never changes the `ISSUE` line or the issue, and the link word still decides no status of the issue item. Its `how` tokens are `not_closing` (the pull request does not name the issue with a closing word, so no verdict is read), `done` (the verdict says every criterion is delivered) and `remaining` (the verdict lists `<k>` criteria that are not delivered, so the closing word named an issue that still has items left). Its `why` tokens are the ones of the issue step: `issue_lookup_failed`, `no_verdict` and `unclear`, `merge_differs` when `--match differs` is passed, and `no_issue_named`, `several_issues` and `not_an_issue` from the issue lookup; their sentences are in section 3. The state of the issue (open, closed by the merge, or closed by this run) does not change the audit, so a still open or reopened issue is audited like a closed one.
 
 Closed sets of `how` tokens: issue `closed_now`, `already_closed`, `left_open`; entry `moved`, `already_closed`, `issue_open`; task `completed`, `already_completed`, `already_failed`.
 
diff --git a/src/superclaude/skills/sc-closeout-protocol/templates/result.md b/src/superclaude/skills/sc-closeout-protocol/templates/result.md
index 31d2591ba..f3ccf1365 100644
--- a/src/superclaude/skills/sc-closeout-protocol/templates/result.md
+++ b/src/superclaude/skills/sc-closeout-protocol/templates/result.md
@@ -9,7 +9,7 @@ closeout:
   merge_commit: <first 7 characters or null>
   match: same | differs | unchecked | null
   pr_links_issue: closing | refs | none | null
-  audit: not_run | clear how=<token> | flagged remaining=<k> | escalated why=<token>
+  audit: not_run | clear how=<not_closing or done> | flagged remaining=<k> | escalated why=<issue_lookup_failed, no_verdict, unclear, merge_differs, no_issue_named, several_issues or not_an_issue>
   issue:
     number: <number or null>
     status: <settled | already_final | none_found | escalated | null>
diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index 4748547d4..78fe12d4c 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -3338,6 +3338,8 @@ def test_result_template_holds_every_field_and_parses() -> None:
     )
     for value in ("not_run", "clear how=", "flagged remaining=", "escalated why="):
         assert value in audit_line
+    for token in (*AUDIT_HOW_TOKENS, *AUDIT_WHY_TOKENS):
+        assert _has_token(audit_line, token), token
     # refs/result.md describes every key of the template.
     ref = (REFS_DIR / "result.md").read_text(encoding="utf-8")
     for key in (*top, "pr_links_issue", "audit", "escalations", "stop"):
@@ -3823,21 +3825,46 @@ AUDIT_SENTENCE = (
 )
 
 
+AUDIT_STATUS_WORDS = ("clear", "flagged", "escalated")
+
+
+def _has_token(text: str, token: str) -> bool:
+    return (
+        re.search(rf"(?<![A-Za-z_]){re.escape(token)}(?![A-Za-z_])", text) is not None
+    )
+
+
+def _fn_body(script: str, name: str) -> str:
+    found = re.search(rf"^{name}\(\) \{{\n(.*?)^\}}", script, re.M | re.S)
+    assert found, name
+    return found.group(1)
+
+
 def test_the_audit_tokens_and_field_are_written_in_the_skill_files() -> None:
-    skill = SKILL_MD.read_text(encoding="utf-8")
-    settle = (REFS_DIR / "settle.md").read_text(encoding="utf-8")
-    result = (REFS_DIR / "result.md").read_text(encoding="utf-8")
-    template = (TEMPLATES_DIR / "result.md").read_text(encoding="utf-8")
-    # The line shape and every closed token sit in the settle reference.
-    assert "`AUDIT <status> n=<N> links=" in settle
-    for token in (*AUDIT_HOW_TOKENS, *AUDIT_WHY_TOKENS, "clear", "flagged"):
-        assert f"`{token}`" in settle, token
-    # The step, the field and the not-an-item rule sit in the skill and the result reference.
-    for text in (skill, result):
-        assert "settle.sh audit" in text and "AUDIT" in text
-        assert "`audit`" in text
+    files = {
+        "SKILL.md": SKILL_MD.read_text(encoding="utf-8"),
+        "refs/settle.md": (REFS_DIR / "settle.md").read_text(encoding="utf-8"),
+        "refs/result.md": (REFS_DIR / "result.md").read_text(encoding="utf-8"),
+        "templates/result.md": (TEMPLATES_DIR / "result.md").read_text(
+            encoding="utf-8"
+        ),
+    }
+    # Every closed-set token is named in each of the four files, one file at a time.
+    for name, text in files.items():
+        for token in (
+            *AUDIT_STATUS_WORDS,
+            *AUDIT_HOW_TOKENS,
+            *AUDIT_WHY_TOKENS,
+            "not_run",
+        ):
+            assert _has_token(text, token), (name, token)
+        assert "audit" in text, name
+    skill, settle = files["SKILL.md"], files["refs/settle.md"]
+    result, template = files["refs/result.md"], files["templates/result.md"]
+    for name in ("SKILL.md", "refs/settle.md", "refs/result.md"):
+        assert "`AUDIT <status> n=<N> links=" in files[name], name
+        assert "settle.sh audit" in files[name], name
     assert "(d) The audit" in skill and "`links=closing`" in skill
-    assert "not_run" in skill and "not_run" in result and "not_run" in template
     for value in ("clear how=", "flagged remaining=", "escalated why="):
         assert value in result and value in template, value
     # The audit is a report only, in the skill, the reference and the script header.
@@ -3848,6 +3875,40 @@ def test_the_audit_tokens_and_field_are_written_in_the_skill_files() -> None:
     # The audit sentence is written word for word, once, in the settle reference.
     assert settle.count(AUDIT_SENTENCE) == 1
     assert "audit sentence of `refs/settle.md`" in result
+    # A flagged audit of an issue that ends left_open keeps the left_open hand-back.
+    assert "keeps the hand-back of the `left_open` case and its sentence" in result
+
+
+def test_the_documented_audit_tokens_are_the_ones_settle_sh_can_print() -> None:
+    script = SETTLE.read_text(encoding="utf-8")
+    audit_body = _fn_body(script, "cmd_audit")
+    for helper in ("load_pr", "find_issue", "read_issue"):
+        assert helper in audit_body, helper
+    bodies = "\n".join(
+        _fn_body(script, name)
+        for name in ("cmd_audit", "load_pr", "find_issue", "read_issue")
+    )
+    printed = re.findall(r"issue_out (\w+) (how|why)=(\w+)", bodies)
+    assert {s for s, _, _ in printed} == set(AUDIT_STATUS_WORDS)
+    assert {v for _, k, v in printed if k == "how"} == set(AUDIT_HOW_TOKENS)
+    assert {v for _, k, v in printed if k == "why"} == set(AUDIT_WHY_TOKENS)
+
+
+@pytest.mark.parametrize("state", ["CLOSED", "OPEN"])
+def test_a_flagged_audit_leaves_the_issue_line_as_an_unflagged_run_does(
+    scratch: Scratch, state: str
+) -> None:
+    issue_lines: list[str] = []
+    statuses: list[str] = []
+    for text in (verdict_text("not_done", criteria=TWO_REMAINING), verdict_text()):
+        make_world(scratch, state=state)
+        issue_lines.append(run_issue(scratch).line)
+        audit = audit_with_verdict(scratch, text)
+        issue_lines.append(run_issue(scratch).line)
+        statuses.append(audit.line.split()[1])
+        assert writes(scratch) == []
+    assert statuses == ["flagged", "clear"]
+    assert len(set(issue_lines)) == 1, issue_lines
 
 
 def test_the_audit_adds_no_pull_request_read_line_to_the_script() -> None:

Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B1 ac=T5.AC1 at=tests/skills/test_closeout_protocol.py:3833 anchor="a test greps those four files for each token of the closed sets" chk=y,n,n,n family=audit-token-grep fix=loop each of AUDIT_HOW_TOKENS, AUDIT_WHY_TOKENS, clear and flagged over the union of SKILL.md, refs/settle.md, refs/result.md and templates/result.md, and add the missing tokens to the skill and result texts; alternatively assert per file the tokens that file is meant to hold first=A1 origin=late: the test checks every closed-set token only against refs/settle.md; SKILL.md and refs/result.md get fixed phrases only.
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-closeout-protocol/refs/settle.md:28:The audit step (`settle.sh a
src/superclaude/skills/sc-closeout-protocol/refs/settle.md:66:A `not_done` run is not an e
src/superclaude/skills/sc-closeout-protocol/refs/settle.md:74:When the `audit` field of th
src/superclaude/skills/sc-closeout-protocol/refs/settle.md:76:This pull request names the 
src/superclaude/skills/sc-closeout-protocol/refs/result.md:50:- `issue.handback_text` is t
src/superclaude/skills/sc-closeout-protocol/refs/result.md:52:A `flagged` audit hands back
tests/skills/test_closeout_protocol.py:3822:    "lists <k> criteria that are not delivered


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
