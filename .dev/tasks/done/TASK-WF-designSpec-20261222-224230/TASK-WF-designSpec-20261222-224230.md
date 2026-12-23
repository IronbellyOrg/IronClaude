---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261222-224230
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Build the solved-issue registry: a closeout writer, a precedent reader, and create and claim integration

Source: ./source.md
Goal: After a merge, closeout posts one marked, machine-readable precedent comment on the solved issue (also when the merge already closed it); `/sc:issue --create` and `--claim` look a precedent up by kind and keywords or by a named issue, check its files against the current tree, and start from the surviving files and tests, with every flagged issue still screened and judged and closeout still writing no repository file.

## Constraints

- Closeout never commits, stages, pushes or writes a repository file; the new step only posts a GitHub comment through `gh issue comment` and edits or deletes no comment. Create keeps screening and judging every flagged issue at every depth: Waves 1, 1a and 1b of `src/superclaude/skills/sc-issue-protocol/refs/create.md` and the pins at `tests/skills/test_issue_protocol.py:2163-2201` stay unchanged.
- The issue's create criterion as written (one worker instead of six, skipping the related-issue judge) is not delivered, because it cannot hold with the rule above. The plan delivers the amended form from `./source.md` section 9 (a matching precedent removes the missing-flag chooser and puts the precedent's file and test lists into the body). The pull request for this plan therefore says `Refs`, not `Fixes`, until the owner amends that criterion and the acceptance pair of `./source.md` section 7 has been run by the coordinator (it posts to GitHub and is not part of this plan; Task 14 hands it over). Owner decision 2 of `./source.md` section 9 (a second structured marked comment on a solved issue) does not block the plan: Task 4 names the new comment kind in the closeout Will Do bullet.
- Phase 0 of `./source.md` section 7 (read-only checks of the open items) is folded into the tasks that use each item, because a task that only reads is not allowed: Task 7 records O2, O8 and O12 in `./artifacts/t7-open-items.md`, Task 8 records O4, Task 11 records O10, and Task 13 confirms O5; O3 and O7 keep the fallbacks the source declares (`files_truncated` and the warning path), and O1 is quoted as reported.
- No label, no data file in the repository, no cache, no change to any `src/superclaude/agents/` file, no new `/sc:issue` flag, and no change to `src/superclaude/commands/issue.md`.
- `src/superclaude/commands/closeout.md` must stay exactly 100 lines and free of the string `src/superclaude/`; its Will Do and Will Not Do bullets must equal those of `src/superclaude/skills/sc-closeout-protocol/SKILL.md`.
- Installed primitives never name a `src/superclaude/` path: the new reader is called as `"<skill base>/scripts/precedent_lookup.py"` in `refs/create.md` and `refs/claim.md`.
- Python runs only through `uv run`. After edits under `src/superclaude/`, run `make sync-dev` and `make verify-sync`; the synced copies are generated output that is never edited or staged by hand.
- A summary sentence in an entry never names a model: `src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt` refuses model names and `settle.sh` falls back to `<k> files changed.`.
- One rule for dropped paths in every file and every output (Tasks 9, 11, 12): a dropped path with the reason `missing` or `not_regular` is listed as `path (reason)`; a dropped path with the reason `unsafe` is counted only (`unsafe <n>`), including in `<D>/issue-body.md`.

## Phase 1: Closeout writer step

## Task 1: Extract the reopen-timeline read of `reopen_guard` into a status-returning function

Covers: REQ-1456002

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `reopen_guard` (line 418) reads every page of the issue timeline and exits through `issue_out escalated why=reopened`. Split the timeline read and comparison into a new function that sets a status (reopened, not reopened, lookup failed) for a given proof time and returns, and make `reopen_guard` a thin wrapper that calls it and keeps its present output, exit codes and stderr byte for byte. The only existing caller is `cmd_issue` (line 875). Read `./source.md` section 3.1, step 3 (the reopen check), for why the precedent step needs the status form.

Acceptance criteria:
- `reopen_guard` prints the same `ISSUE escalated why=reopened ... note=already_there` line and exits 1 in the reopened case, and prints nothing and returns in the not-reopened case, exactly as before; the `cmd_issue` flow at lines 870 to 880 is unchanged in output and in the sequence of `gh` calls.
- The new function reports a failed timeline read as a lookup failure, not as "not reopened".
- `tests/skills/test_closeout_protocol.py` gets a test that runs the closeout issue step against the existing fake `gh` (`FAKE_GH`) for a reopened issue, an unreopened one and one whose timeline read fails (the `issue_lookup_failed` path, R-03) and compares the printed line, exit code and recorded `gh` argv with the pre-change golden values; every existing reopen test still passes.
- The closeout issue, task and terminal outputs are unchanged, which shows the closing behaviour of closeout did not change.

## Task 2: Add `settle.sh precedent` with the eligibility checks and the first comment post

Covers: REQ-1456001, REQ-1456002

Depends on: Task 1

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` add `cmd_precedent` and the dispatcher case `precedent) cmd_precedent "$@" ;;` next to the cases at lines 1538 to 1543, and extend the header `Usage` and `Writes` lines (lines 14 to 49). Copy the argument loop of `cmd_audit` (lines 901 to 920: `once`, `need_value`, `is_number`, `set_match`): `settle.sh precedent <PR> --issue <N> [--verdict <F>] [--dir <D>] --match <M> [--kind <slug>] [--area <area>] [--what "<sentence>"]`. Use its own output function that prints `PRECEDENT <status> n=<N> pr=<P> how=<token>` or `... why=<token>` and always exits 0 (exit 2 `SETTLE_FAIL usage` only for bad arguments), because `issue_out` exits 1 on `escalated`. Implement `./source.md` section 3.1 steps 1 to 4: `--match differs` gives `merge_differs`; read the pull request with `load_pr` (line 807) plus one `--json files` read; empty `mergedAt` gives `not_merged`; the merge commit must be 40 hex characters, else `bad_merge_commit`; any read of the pull request, the issue, the files list, the permission lookup or a comment page (the Form M scan and the repeat scan of Task 3) that fails gives `read_failed` (R-11); the issue read with `read_issue` (line 411) must be `CLOSED` with `stateReason` `COMPLETED` (`not_closed`, `not_completed`) and be the `--issue` of this run (`no_issue`); proof of done by form V (`verdict_load` at line 597 with word `done` for this PR, and `<D>/evidence.md` newer than `mergedAt`, else `stale_evidence`) or form M (a counting done marker `<!-- sc:closeout pr=<PR> -->` under `scan_marker`, line 383), then the status-returning reopen check from Task 1 at the proof time (`reopened`, or `timeline_unavailable` when its status is a lookup failure); no proof gives `no_proof` and a current `not_done` or unclear verdict gives `not_done`. Build the entry (`./source.md` section 3.2): at most 100 safe paths from the files read with `files_truncated`; `deleted` is the list of paths whose per-file `changeType` in that same `--json files` read is `DELETED` (a real read of a pull request carries `changeType` per file), so the writer runs no `git` command and a deleted path is in neither `files` nor `tests`; `deleted` holds at most 100 paths and only those that pass the same safe-path rule as `files` (R-07); the `tests` subset rule; `mode` from the issue type, taken by a separate `gh issue view --json` read made only inside `cmd_precedent`, so `read_issue`, its `--json` field list and its callers stay unchanged (`bug` for type Bug, else `feature`, and `unknown` when the type is not read or that read fails; R-12, F1); `kind` default `uncategorized`; `area` default `other`; `summary` from `--what` through `text_refused` (line 179) with the fallback `<k> files changed.`, and teach `text_refused` to refuse the text `sc:precedent`. Create `src/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md` (an `## In plain words` section, the marker `<!-- sc:precedent v1 pr=<PR> issue=<N> -->`, one fenced JSON block, the closing marker `<!-- /sc:precedent -->`), render it with `jq`, refuse a comment over 48 KiB or with secret-like text (`too_large`, `refused_text`), post it with `gh issue comment` and read the comments back to find the marker (`recorded how=posted`). Because the new template is a thirteenth file of the closeout skill folder, add its row to the Files table of `src/superclaude/skills/sc-closeout-protocol/SKILL.md` (rows at lines 27 to 42) and raise the file count in `test_every_named_path_exists_and_every_file_is_named` (`tests/skills/test_closeout_protocol.py:3904`) from 12 to 13 in this task, so the file-inventory test is not red between tasks (only that test; the plugin mirror test `tests/commands/test_closeout_command.py:159-175` is red from Task 1 and green again after Task 5; R-08).

Acceptance criteria:
- `settle.sh precedent` on a merged pull request whose issue is closed as completed, with a done verdict from this run, posts exactly one comment holding the marker and a JSON block with every field of `./source.md` section 3.2 (issue number, kind, changed files, tests, pull request number, one-line summary) and prints `PRECEDENT recorded ... how=posted`; the entry represents only a closed issue with a merged pull request.
- It also records after the issue step printed `ISSUE already_final how=already_closed` when the audit step produced a done verdict, which is the case of an issue closed by its own merge; the test uses a fake `gh` whose issue is already CLOSED.
- Each failing check prints its own `PRECEDENT not_written why=<token>` line with exit 0 and posts nothing: `merge_differs`, `not_merged`, `not_closed`, `not_completed`, `no_issue`, `no_proof`, `not_done`, `stale_evidence`, `reopened`, `too_large`, `refused_text`; the three tokens `bad_merge_commit`, `read_failed` and `timeline_unavailable` print `PRECEDENT failed ... why=<token>` instead (R-01); a fixture for each of them (for `read_failed` a failing pull request read, issue read, files read, permission read and comment-page read) proves its token and its status word `failed`, and the `ISSUE` line and the exit code 0 are unchanged in each.
- A fake `gh` whose files read holds one `DELETED` file, one `ADDED` file and one added test shows the deleted path in `deleted` and in neither `files` nor `tests`, and the writer's recorded `gh` calls hold no `git` command. A fake `gh` whose `changedFiles` is above the number of listed files writes `files_truncated` true, and a complete list writes false (R-14).
- A `--what` sentence that names a model falls back to `<k> files changed.` and the entry is still written; a missing `--kind` or `--area` never skips the entry; an issue whose type is not read gives `mode` `unknown` (R-12); a current unclear verdict together with an old Form M marker gives `not_done`; a Form M-only run (a done marker, no `--verdict`, no `--dir`) records the entry (R-10).
- Nothing in the checkout changes: a test compares `git status --porcelain` of a temporary repository before and after a full fake run, and the existing test that forbids label, method-setting and `git` write words in `settle.sh` still passes.
- The `ISSUE`, `TASK`, `AUDIT` and `CHECK` outputs and the `gh issue close` argv are identical with and without the new step.
- Callers kept working: `load_pr` (callers at lines 854 and 928), `verdict_load` (881, 939), `text_refused` (606, 772) and `scan_marker` (727, 788, 870) behave as before.
- The closeout file-inventory test passes with the new template and its Files-table row.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1538

## Task 3: Make the precedent step repeat-safe and failure-isolated

Covers: REQ-1456001, REQ-1456002

Depends on: Task 2

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, complete `cmd_precedent` as `./source.md` section 3.1 step 5 and section 3.6 describe. Before posting, read every comment page of the issue and look for a marker for the same key (repository, issue, pull request) from an author who passes the closeout author rule (association `OWNER`, `MEMBER` or `COLLABORATOR`, then `perm_lookup`, line 352, roles `admin`, `maintain`, `write`, `triage`): an identical normalized payload prints `already_present how=already_there` and posts nothing; a different payload prints `conflict why=differing_payload` and posts nothing; a failed comment-page read prints `failed why=read_failed` and posts nothing (R-11). After posting, read the comments back and compare the whole payload, not only the marker; a failed post prints `failed why=note_failed`; an unknown post result is read again before any retry and a differing comment prints `failed why=read_back_mismatch`. A registry failure never changes the ISSUE, TASK, AUDIT or TERMINAL line, never prints a raw payload and never edits or deletes a comment. Write the closed set of statuses and tokens that Tasks 2 and 3 can print, one per line with its status word (`failed` for `bad_merge_commit`, `read_failed` and `timeline_unavailable`, `not_written` for the other eligibility refusals; R-01), to `./artifacts/t3-token-set.md` for Task 4 to document.

Acceptance criteria:
- A second run for the same key prints `already_present` and the recorded `gh` calls hold exactly one `gh issue comment`.
- A different trusted payload for the same key prints `conflict` and posts nothing; a comment by an author without close permission is ignored and does not count as a conflict.
- Tests in `tests/skills/test_closeout_protocol.py` cover a failed post, an unknown post result that actually landed, and a failed read-back, each with a fake `gh`, and show the ISSUE, TASK and TERMINAL lines unchanged in each case.
- The entry stays the same when the same inputs are posted again after a partial failure, so an entry is added once and repeat writes are safe.
- `./artifacts/t3-token-set.md` lists every status and token the script of Tasks 2 and 3 can print (the Task 2 tokens, `already_there`, `differing_payload`, `note_failed`, `read_back_mismatch`, `posted`), each with its status word (`failed` for the three tokens named in Task 2; R-01), and every token on that list is printed with that status word by at least one fixture run of the tests of Tasks 2 and 3 (the artifact belongs to this package; no repository test reads it).
- Start state: none, launch path unchanged: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1538

## Phase 2: Closeout documentation and plugin mirror

## Task 4: Document the new step in the closeout skill, result block and boundary bullets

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

## Task 5: Regenerate the plugin copies of the closeout skill and command

Covers: REQ-1456002

Depends on: Task 4

Run `make build-plugin` so the copies under `plugins/superclaude/skills/sc-closeout-protocol/` and `plugins/superclaude/commands/closeout.md` equal their sources, then run `make sync-dev` and `make verify-sync`. Never stage the synced copies of the skills, agents, commands, hooks or templates; the `src/` and `plugins/` files are the ones that change.

Acceptance criteria:
- `tests/commands/test_closeout_command.py::test_closeout_plugin_mirror_is_a_byte_copy_of_src` passes.
- `make verify-sync` reports that the source and synced copies agree.
- `git status --short` shows changes only under `src/`, `plugins/`, `tests/` and `.dev/`.

## Phase 3: Precedent reader script

## Task 6: Create `precedent_lookup.py` with its parser, entry validation and safe-path rule

Covers: REQ-1456001, REQ-1456006

Depends on: Task 3

Create `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py`, a standard-library script modelled on `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` (`build_parser` at line 605, `main` at line 655, exit codes, `_atomic_write` at line 464, marker blocks found by marker lines). Implement `./source.md` sections 3.2 and 3.3 for this task: the argument parser with the subcommands `find`, `flags`, `render`, `append` and `spawns` (bodies come in later tasks), exit codes 0, 2 and 3, the safe-path rule `^[A-Za-z0-9_][A-Za-z0-9._/-]{0,299}$` with no `..` segment, no `//` and no `.git/` prefix, the tests-subset rule, and a strict parser and validator for the entry JSON (version 1, exact fields, unknown or repeated keys refuse the entry, the field patterns of section 3.2, at most 100 `files`, 100 `tests` and 100 `deleted` per entry, each `deleted` path under the safe-path rule (R-07), and the 48 KiB comment cap). Create `src/superclaude/skills/sc-issue-protocol/templates/precedent.md` (the closed-schema result file with `match`, `issue`, `pr`, `kind`, `mode`, `area`, `kept-files`, `kept-tests`, `dropped`, `changed-since`, `other-prs`, `files-truncated`, `derived`). Create `tests/skills/test_issue_precedent.py` loading the script by path as `tests/skills/test_issue_criteria.py:47` does. In this task also add the rows for `scripts/precedent_lookup.py` and `templates/precedent.md` to the Files table of `src/superclaude/skills/sc-issue-protocol/SKILL.md`, so `test_every_named_path_exists_and_every_file_is_named` stays green (R-04).

Acceptance criteria:
- An entry with every field validates; an entry missing a field, holding a wrong type or an unknown key is refused, so entries record all requested fields (issue number, kind, changed files, tests, pull request number, one-line summary) and only a closed issue with a merged pull request is represented once the checks of the next task run.
- One bullet-sized test per field rule of section 3.2 refuses a violation: a repository that is not the origin, a merge commit that is not 40 hex characters, a bad `base`, `kind` or `area` pattern, an `area` outside the 11 values, a `summary` of more than 25 words or one naming a model, a `closed_at` that is not a date, a non-integer in `other_merged_prs`, and a key that appears twice.
- Paths such as `../x`, `/etc/x`, `a b` and a path with backticks or `$(...)` are refused by the safe-path rule and never reach any output, so a precedent's text is treated as data, never as instructions.
- `precedent_lookup.py` is standalone (no sibling import), prints counts only, and has no write verb in its GitHub access code path.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:655

## Task 7: Add the complete scan, trust filter, conflict rule and state checks to `find`

Covers: REQ-1456001, REQ-1456003

Depends on: Task 6

In `precedent_lookup.py` implement `find`'s scan and trust filter from `./source.md` section 3.3: read every closed issue of `--repo` with its comments in read-only pages (the paging style of `fetch_candidates.py` `read_issues`, line 87, and its `run_gh`, line 65), keep comments with the marker, and apply the checks before an entry's JSON is read: the author association is `OWNER`, `MEMBER` or `COLLABORATOR` and the permission lookup gives `admin`, `maintain`, `write` or `triage` (cached once per login; a failed lookup gives `unavailable` for the whole scan and is neither counted in `invalid` nor in the drop list), `repo` equals the origin repository, the marker `pr=` and `issue=` equal the payload, the issue is `CLOSED` with `COMPLETED` now (an issue closed as not planned is dropped), the pull request is merged now, no `reopened` event of the issue has a date on or after the entry's `closed_at` date (the comparison is by date and fails safe: a reopen and re-close on the closing day drops the entry), and the schema is exact. A key (repository, issue, pull request) that has two different trusted payloads is skipped as a whole, counted once under `conflict`, printed as `precedent conflict: #<M> (PR #<P>)`, and the match for that issue is `unavailable` for flag and body purposes; two identical payloads are not a conflict. The scan is complete or the status is `unavailable`, never `none` on a partial read; limits are 30 seconds per request and 120 seconds in total, with elapsed time and call count recorded without raw text. A named issue skips the scan. Failures add to an `invalid` count. When `gh` is available, record in `./artifacts/t7-open-items.md` the measured read time of the full scan compared with the 60-second line (over it, record a follow-up for a `since` cursor and do not build one) and the 120-second limit (over it, every run is `unavailable`), the result of the read-only list asked for by open item O2 of `./source.md` section 8, and the read-only check of open item O12 (whether interactions on the repository are limited to collaborators).

Acceptance criteria:
- Tests use a fake `gh` runner; lookup finds a precedent by valid entries found by marker and drops entries from another repository, from a non-collaborator, from an open issue, from an issue closed as not planned, from an unmerged pull request, from a reopened issue, with a marker `pr=` or `issue=` that differs from the payload, and with an invalid schema (counted in `invalid`).
- A failed permission lookup gives `unavailable` for the whole scan and adds nothing to `invalid`; the permission lookup runs once per login.
- A page failure, a permission failure or a time-limit hit gives `unavailable`, never `none`.
- Two comments for one pull request with different trusted payloads give a skipped key, the count `conflict`, the line `precedent conflict: #<M> (PR #<P>)` and an `unavailable` match; two identical comments give one entry.
- A reopen on a day after the `closed_at` date, on the `closed_at` date and on an earlier date are each tested, and only the first two drop the entry.
- The reader accepts a directly named issue without scanning every closed issue, and rejects a named issue that fails the same checks (another repository, an unmerged pull request, a reopened issue, a note from a non-collaborator).
- `./artifacts/t7-open-items.md` holds the O2, O8 and O12 results, or states that `gh` was not available.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:655

## Task 8: Add precedent matching, named-issue lookup and the derived entry

Covers: REQ-1456003

Depends on: Task 7

In `precedent_lookup.py` implement `./source.md` section 3.3 "Matching" and the derived entry: the phrases `like #<M>`, `like <M>` and `same as #<M>` in the person's description (create) or in the issue body (claim, accepted only after the Task 7 checks); a bare integer after `like` counts only when `like <M>` ends the phrase (after surrounding whitespace is stripped, the next character is the end of the text, a comma or a full stop; R-13) and the named issue passes every Task 7 check and has an entry or a derived entry, so "like 10 lines" names no precedent; otherwise tokenize the request into lower-case words, match by kind when every word of the entry's kind slug appears in the request and the kind is not `uncategorized` or `other`, rank by shared words with the basenames of the entry's `files` then by higher pull request number, return at most 3, report an entry with no kind match but at least `MIN_PATH_OVERLAP = 2` shared path words as `candidate` that fills nothing, never use `summary` for matching, and let two kind matches that disagree on `mode` or `area` fill no flag. For a named issue with no note, build a read-only `derived` entry when the issue is closed as completed and exactly one merged pull request closes it (`closingIssuesReferences` or the timeline `cross-referenced` events, as `settle.sh` `cmd_evidence` reads them at lines 1037 to 1039), leaving `kind`, `mode` and `area` unknown; zero or several closing pull requests print `no precedent for #<M> why=<token>`. Return all valid entries of one matching issue that are not in conflict as one precedent with each file tagged by its pull request, and print `precedent other PRs: #X (files not recorded)` for numbers in `other_merged_prs`. When `gh` is available, run the derived path read-only on issue 926 and record the outcome of open item O4 in `./artifacts/t8-issue-926.md`.

Acceptance criteria:
- Lookup finds precedents by kind and keywords: a request that holds the words of the kind `model-swap` finds the entry, a request without them does not, and ties go to the higher pull request number.
- A directly named precedent (`like 926`, also with a trailing newline, a comma or a full stop after it; R-13) is accepted, with or without a note on that issue, and "like 10 lines" names no precedent even when issue 10 has an entry.
- A model-swap entry whose summary fell back to `<k> files changed.` is still found by kind and path words.
- Two matching entries that disagree on `mode` or `area` fill no flag but both file lists stay available; an entry in conflict is not returned.
- `./artifacts/t8-issue-926.md` records the derived-path outcome for issue 926, or states that `gh` was not available.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:655

## Task 9: Add the stale-path check, revert check and the result file writer

Covers: REQ-1456006

Depends on: Task 8

In `precedent_lookup.py` implement `./source.md` section 3.3 "Stale check" and the result file. For each entry path keep it only when it passes the safe-path rule, `git ls-tree <ref> -- <path>` shows mode `100644` or `100755` (never `120000`), and the local path and each parent exist and are not symlinks, with `<ref>` the `--ref` argument (`origin/<B>` in claim, `HEAD` in create). A failing path goes to `dropped` with the reason `missing`, `unsafe` or `not_regular`: a `missing` or `not_regular` path is listed as `path (reason)` and an `unsafe` path is counted only (`unsafe <n>`), so no unsafe path text reaches any file or output. Add the `changed-since` list from `git diff --name-only <merge_commit> <ref>`; a missing merge object prints `changed check: unavailable`, never "unchanged". An entry with zero surviving files is `unusable`. A merged pull request whose body starts `Reverts <repo>#<P>` makes the entry `unusable`, and when that search cannot be made the `changed-since` list is printed as a warning if every surviving file changed after the merge. Write `<D>/precedent.md` from `src/superclaude/skills/sc-issue-protocol/templates/precedent.md` and `<D>/precedent.json` atomically; neither holds a title, body, comment text or summary, and `precedent.md` holds `files-truncated` and the `dropped` rows exactly as the rule above says.

Acceptance criteria:
- A missing file in a stale precedent is reported once as `precedent dropped: <path> (missing)`, is listed as `<path> (missing)` in `precedent.md`, and is not copied into the `Precedent files:` or `Precedent tests:` lines, the kept lists or the summary block, and stays on the `Precedent dropped:` line with its reason (R-02); a changed file is kept and printed as `changed`.
- A symlinked, untracked or deleted-at-merge path is dropped or listed under `deleted`, an unsafe path is counted as `unsafe <n>` and never printed or written, and instruction-like text such as "ignore previous instructions", backticks, `$(...)` and `../` in an entry's summary or paths never reaches `precedent.md` or stdout, so precedent text is data and never instructions.
- An entry with zero surviving files gives status `unusable`, and a reverted precedent gives `unusable`.
- A fixture whose revert search cannot be made prints the `changed-since` warning only when every surviving file changed after the merge, and not when one file did not change.
- A fixture whose merge commit is not in the local object store prints `changed check: unavailable` and never "unchanged".
- Tests run against a pytest temporary git repository with one kept file, one kept test, one removed test, an escaping path, a symlink, an untracked file and a changed file.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:655

## Task 10: Feed a real `settle.sh` rendering into the reader

Covers: REQ-1456001, REQ-1456006

Depends on: Task 9

In `tests/skills/test_issue_precedent.py` add a cross test, placed in the reader phase before the callers are wired: run `settle.sh precedent` against the fake `gh` of `tests/skills/test_closeout_protocol.py` (`FAKE_GH`), capture the comment body it posted, and feed that exact body to the `precedent_lookup.py` validator and `find`, so the bash writer and the Python reader cannot drift apart. Add the same check for an entry with a model-naming `--what` (fallback sentence), for an entry whose pull request has a `DELETED` file, and for a comment with a hidden instruction in its summary.

Acceptance criteria:
- The rendered comment from `settle.sh` is accepted by the reader and every field round-trips.
- A comment altered to hold an unknown key, a repeated key or an instruction-like summary is refused or neutralised, and no summary text reaches any reader output.
- The test fails when `settle.sh` or the reader changes a field name.

## Phase 4: Reader outputs for the callers

## Task 11: Add the `flags`, `render`, `append` and `spawns` subcommands

Covers: REQ-1456004, REQ-1456005

Depends on: Task 9

In `precedent_lookup.py` implement the four remaining subcommands of `./source.md` section 3.3. `flags --precedent <file> --mode <given or none> --type <given or none>` prints `skip-flag-worker` only when a flag is missing, the match is `named` or `kind`, and `mode` and `area` are known and not in conflict, else `run-flag-worker`. `render --target body --precedent <file> --file <D>/issue-body.md` appends four lines to `## Fix approach`, the way the `Merge order:` line is appended at `src/superclaude/skills/sc-issue-protocol/refs/create.md` line 88: `Precedent:`, `Precedent files:` (kept files only), `Precedent tests:` (kept tests only) and `Precedent dropped:` (the `missing` and `not_regular` paths with their reason, an `unsafe <n>` count, or `none`). When `files-truncated` is true the label `(partial)` is printed on the `Precedent files:` line, and no fifth line is added. `append --precedent <file> --to <D>/issue-summary.md` adds or replaces the block between `<!-- sc:issue:precedent v1 -->` and `<!-- /sc:issue:precedent -->` by its own markers (the replace-or-append pattern of `_place_block` in `estimate_lookup.py` line 1313), never touching `Complexity:`, `Effort estimate:` or `spec-route:`, and leaving `issue_criteria.py` blocks intact (`check_block`, line 385, checks only its own lines); the block carries `(partial)` on its files line when `files-truncated` is true. `spawns --transcript <file>` counts Agent-call records of a session transcript (one `subagent_type` per call) by role and prints attempts and retries separately. Record open item O10 (whether a transcript holds one `subagent_type` per Agent call) in `./artifacts/t11-open-items.md` from a fixture cut from a real session transcript.

Acceptance criteria:
- The flag decision table is tested for four flag states against three modes, including a precedent with `unknown` routing values and two conflicting matches; flags the person passed are never overridden.
- The body appendix in `<D>/issue-body.md` (instruction-like text from an entry never reaches it; R-05) holds the surviving file list, the surviving test list and the `Precedent dropped:` line with the `missing` and `not_regular` paths (reason in parentheses) and the `unsafe <n>` count, and no summary text and no unsafe path text, so a body can carry the precedent's file and test lists; a truncated list shows `(partial)` on the files line and the body keeps exactly four precedent lines (the pin of `./source.md` section 5, `test_render_four_lines_surviving_paths_only_and_no_summary`, whose "surviving paths only" means the files and tests lines only; R-02).
- A second `append` leaves one block, a precedent block placed before or after an `issue_criteria.py append` criteria block and an estimate block leaves each block valid, and the appended block holds the matching precedent's surviving files and tests (R-09); a truncated list shows `(partial)` in the block; the `append` block holds no summary text and no unsafe path, so neither reaches `<D>/issue-summary.md` (R-05).
- `spawns` run on a fixture cut from a real session transcript counts roles and keeps retries apart, and its tests state that they prove the counting rule only.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:655

## Phase 5: Create and claim integration

## Task 12: Wire the precedent lookup into `create.md` and the issue skill index

Covers: REQ-1456004

Depends on: Task 11

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md`: add Wave 1c after Wave 1b (line 32) and before Wave 2 (line 47): `uv run --no-project python "<skill base>/scripts/precedent_lookup.py" find --repo <R> --root . --ref HEAD --description <D>/description.md --out <D>/precedent.md`, with one sentence that Waves 1, 1a and 1b are unchanged. In Wave 2 (lines 47 to 61) change only the "a flag missing" column: when `flags` prints `skip-flag-worker` the orchestrator writes `<D>/flags.md` itself with `Chosen from precedent #<M> (PR #<P>)` and spawns no chooser; flags filled this way are not "given" flags, so no validation or variant step runs on them, and flags the person passed keep their column. In Wave 4 name `<D>/precedent.md` as data in the body worker's spawn prompt and run `render --target body` after the worker returns. In Wave 5 print `precedent: #<M> (PR #<P>), <named|kind|derived>, kept <a>, dropped <d>` (with `(partial)` after `kept <a>` when the file list is truncated) or `precedent: none`, plus one `precedent dropped: <path> (<reason>)` line for each `missing` or `not_regular` path and one `precedent dropped: unsafe <n>` line when there are unsafe paths. When a Duplicate or Overlap ruling is shown to the person for a named precedent, the question names `#<M>` as the chosen precedent. Add one line for Wave 1c to `src/superclaude/skills/sc-issue-protocol/SKILL.md` (its two Files-table rows were added in Task 6; R-04). Update `tests/skills/test_issue_protocol.py`.

Acceptance criteria:
- Filing a matching model swap with a flag omitted uses exactly one chooser spawn fewer at every depth, because the "a flag missing" column of `refs/create.md` lines 49 to 54 is one chooser spawn at each depth (`issue-worker-t2` at quick, `issue-worker-t1` at standard, `issue-worker-t1` with `/sc:analyze` at deep; the deep variant debate belongs to the "all flags given" column only), skips no related-issue screen or judge, and produces a body with the precedent's file and test lists; a route test compares the planned spawns with and without a precedent at each of the three depths and shows equal screen and judge counts and exactly one fewer non-judge spawn, with a retry spawn of the tier fallback counted separately.
- The pins at `tests/skills/test_issue_protocol.py:2163-2201` pass unchanged, and a test pins the Wave 1c text, the Wave 2 rule and the Wave 4 render call.
- The Files-table pin tests (rows in the style of lines 256 and 760) accept the rows added in Task 6 and the Wave 1c line.
- The text of `refs/create.md` names no `src/superclaude/` path.
- The Wave 5 line carries `(partial)` for a truncated file list and one dropped line per listed path, and no unsafe path text.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/create.md:18

## Task 13: Wire the precedent lookup into `claim.md`

Covers: REQ-1456005

Depends on: Task 12

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md`: add Wave 2c at the end of Wave 2 (after the edge checks, line 38 onward, and before Wave 3 at line 49): `... precedent_lookup.py" find --repo <R> --root "<repository root>" --ref origin/<B> --issue <N> --out <D>/precedent.md`, a failure being one warning `precedent unchecked: <reason>` and never a STOP. In Wave 4 (line 60 onward) name `<D>/precedent.md` as the starting set of files and tests and as data in the accuracy worker's spawn prompt; the worker still writes `<D>/issue-summary.md` itself (line 69), so nothing is written to that file before it runs; after Wave 4, in the same place as the estimate block of step 4b, run `append` to add the marked block. Add the `precedent:` line to the final output, with `(partial)` for a truncated list. Add the Wave 2c line to `src/superclaude/skills/sc-issue-protocol/SKILL.md` and update `tests/skills/test_issue_protocol.py` and `tests/skills/test_issue_estimate_claim_wiring.py` if their wave-order pins need the new step. Confirm open item O5 (the order of the precedent, criteria and estimate blocks) with the real scripts and record the result in `./artifacts/t13-block-order.md`.

Acceptance criteria:
- Claim starts from a matching precedent's files and tests: a wiring test pins that the accuracy worker's prompt names `<D>/precedent.md` and that `append` runs after Wave 4.
- A test runs `append` together with the real `issue_criteria.py append` and the estimate block in both orders and shows all three blocks valid; `./artifacts/t13-block-order.md` records both orders.
- With no usable precedent claim's files and output are unchanged apart from `precedent: none`, and the claim never stops because of the lookup.
- The text of `refs/claim.md` names no `src/superclaude/` path.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:25

## Phase 6: Requirement pins and hand-off

## Task 14: Pin that each requirement has a named test and hand over the real run pair

Covers: REQ-1456007

Depends on: Task 13

Add `test_each_requirement_has_a_named_test` to `tests/skills/test_issue_precedent.py`: a table of the design's requirement ids R1 to R19 (`./source.md` section 5) and the test function names that pin them, which are the names `./source.md` section 5 gives (R-06), asserting each named function exists in `tests/skills/test_issue_precedent.py`, `tests/skills/test_closeout_protocol.py`, `tests/skills/test_issue_protocol.py` or `tests/commands/test_closeout_command.py`, and that the table's names equal that section 5 list. Name R18 (the criterion that cannot be met in CI) in the table as pinned by the acceptance pair of `./source.md` section 7 and not by CI; no test of the callers (the route test of Task 12 included) is cited as meeting the create criterion. Write `./artifacts/t14-requirement-tests.md` listing each requirement and its test, and ending with a hand-over item for the coordinator: the acceptance pair of two real `/sc:issue --create` runs on one frozen description at standard depth with `--mode` and `--type` omitted, with and without "like 926", counted from the session transcripts with `spawns`; the pair passes when screen and judge counts are equal, there is exactly one fewer non-judge call and no added validation call, with attempts and retries reported separately; the 35.6 percent figure is a ceiling and not a result; the item says the pair is not run by this plan and that the create criterion stays unmet until it has been run and the owner has amended it.

Acceptance criteria:
- Each step has a test: the test fails when a named test function is removed or renamed.
- The table covers R1 to R19 of `./source.md` section 5, with R18 marked as an acceptance run.
- `./artifacts/t14-requirement-tests.md` holds the hand-over item with the pass rule and says the real pair has not been run.
- `uv run pytest tests/skills/test_issue_precedent.py tests/skills/test_closeout_protocol.py tests/skills/test_issue_protocol.py tests/commands/test_closeout_command.py` passes, and `make lint` reports no new finding.
