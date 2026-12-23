---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261222-210028
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Build the solved-issue registry: a closeout writer, a precedent reader, and create and claim integration

Source: ./source.md
Goal: After a merge, closeout posts one marked, machine-readable precedent comment on the solved issue (also when the merge already closed it); `/sc:issue --create` and `--claim` look a precedent up by kind and keywords or by a named issue, check its files against the current tree, and start from the surviving files and tests, with every flagged issue still screened and judged and closeout still writing no repository file.

## Constraints

- Closeout never commits, stages, pushes or writes a repository file; the new step only posts a GitHub comment through `gh issue comment` and edits or deletes no comment. Create keeps screening and judging every flagged issue at every depth: Waves 1, 1a and 1b of `src/superclaude/skills/sc-issue-protocol/refs/create.md` and the pins at `tests/skills/test_issue_protocol.py:2163-2201` stay unchanged.
- The issue's create criterion as written (one worker instead of six, skipping the related-issue judge) is not delivered, because it cannot hold with the rule above. The plan delivers the amended form from `./source.md` section 9 (a matching precedent removes the missing-flag chooser and puts the precedent's file and test lists into the body). The pull request for this plan therefore says `Refs`, not `Fixes`, until the owner amends that criterion and the acceptance pair of `./source.md` section 7 has been run by the coordinator (it posts to GitHub and is not part of this plan).
- No label, no data file in the repository, no cache, no change to any `src/superclaude/agents/` file, no new `/sc:issue` flag, and no change to `src/superclaude/commands/issue.md`.
- `src/superclaude/commands/closeout.md` must stay exactly 100 lines and free of the string `src/superclaude/`; its Will Do and Will Not Do bullets must equal those of `src/superclaude/skills/sc-closeout-protocol/SKILL.md`.
- Installed primitives never name a `src/superclaude/` path: the new reader is called as `"<skill base>/scripts/precedent_lookup.py"` in `refs/create.md` and `refs/claim.md`.
- Python runs only through `uv run`. After edits under `src/superclaude/`, run `make sync-dev` and `make verify-sync`; the synced copies are generated output that is never edited or staged by hand.
- A summary sentence in an entry never names a model: `src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt` refuses model names and `settle.sh` falls back to `<k> files changed.`.

## Phase 1: Closeout writer step

## Task 1: Extract the reopen-timeline read of `reopen_guard` into a status-returning function

Covers: REQ-1456002

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `reopen_guard` (line 418) reads every page of the issue timeline and exits through `issue_out escalated why=reopened`. Split the timeline read and comparison into a new function that sets a status (reopened, not reopened, lookup failed) for a given proof time and returns, and make `reopen_guard` a thin wrapper that calls it and keeps its present output, exit codes and stderr byte for byte. The only existing caller is `cmd_issue` (line 875). Read `./source.md` section 3.1, step 3 (the reopen check), for why the precedent step needs the status form.

Acceptance criteria:
- `reopen_guard` prints the same `ISSUE escalated why=reopened ... note=already_there` line and exits 1 in the reopened case, and prints nothing and returns in the not-reopened case, exactly as before; the `cmd_issue` flow at lines 870 to 880 is unchanged in output and in the sequence of `gh` calls.
- The new function reports a failed timeline read as a lookup failure, not as "not reopened".
- `tests/skills/test_closeout_protocol.py` gets a test that runs the closeout issue step against the existing fake `gh` (`FAKE_GH`) for a reopened issue and an unreopened one and compares the printed line, exit code and recorded `gh` argv with the pre-change golden values; every existing reopen test still passes.
- The closeout issue, task and terminal outputs are unchanged, which shows the closing behaviour of closeout did not change.

## Task 2: Add `settle.sh precedent` with the eligibility checks and the first comment post

Covers: REQ-1456001, REQ-1456002

Depends on: Task 1

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` add `cmd_precedent` and the dispatcher case `precedent) cmd_precedent "$@" ;;` next to the cases at lines 1538 to 1543, and extend the header `Usage` and `Writes` lines (lines 14 to 49). Copy the argument loop of `cmd_audit` (lines 901 to 920: `once`, `need_value`, `is_number`, `set_match`): `settle.sh precedent <PR> --issue <N> --verdict <F> --dir <D> --match <M> [--kind <slug>] [--area <area>] [--what "<sentence>"]`. Use its own output function that prints `PRECEDENT <status> n=<N> pr=<P> how=<token>` or `... why=<token>` and always exits 0 (exit 2 `SETTLE_FAIL usage` only for bad arguments), because `issue_out` exits 1 on `escalated`. Implement `./source.md` section 3.1 steps 1 to 4: `--match differs` gives `merge_differs`; read the pull request with `load_pr` (line 807) plus one `--json files` read; empty `mergedAt` gives `not_merged`; a 40-hex merge commit; the issue read with `read_issue` (line 411) must be `CLOSED` with `stateReason` `COMPLETED` (`not_closed`, `not_completed`) and be the `--issue` of this run (`no_issue`); proof of done by form V (`verdict_load` at line 597 with word `done` for this PR, and `<D>/evidence.md` newer than `mergedAt`, else `stale_evidence`) or form M (a counting done marker `<!-- sc:closeout pr=<PR> -->` under `scan_marker`, line 383), then the status-returning reopen check from Task 1 at the proof time (`reopened`); no proof gives `no_proof` and a current `not_done` verdict gives `not_done`. Build the entry (`./source.md` section 3.2): at most 100 safe paths from the files read with `files_truncated`, `deleted` paths absent at the merge commit, the `tests` subset rule, `mode` from the issue type, `kind` default `uncategorized`, `area` default `other`, `summary` from `--what` through `text_refused` (line 179) with the fallback `<k> files changed.`, and teach `text_refused` to refuse the text `sc:precedent`. Create `src/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md` (an `## In plain words` section, the marker `<!-- sc:precedent v1 pr=<PR> issue=<N> -->`, one fenced JSON block, the closing marker `<!-- /sc:precedent -->`), render it with `jq`, refuse a comment over 48 KiB or with secret-like text (`too_large`, `refused_text`), post it with `gh issue comment` and read the comments back to find the marker (`recorded how=posted`).

Acceptance criteria:
- `settle.sh precedent` on a merged pull request whose issue is closed as completed, with a done verdict from this run, posts exactly one comment holding the marker and a JSON block with every field of `./source.md` section 3.2 (issue number, kind, changed files, tests, pull request number, one-line summary) and prints `PRECEDENT recorded ... how=posted`; the entry represents only a closed issue with a merged pull request.
- It also records after the issue step printed `ISSUE already_final how=already_closed` when the audit step produced a done verdict, which is the case of an issue closed by its own merge; the test uses a fake `gh` whose issue is already CLOSED.
- Each failing check prints its own `PRECEDENT not_written why=<token>` line with exit 0 and posts nothing: `merge_differs`, `not_merged`, `not_closed`, `not_completed`, `no_issue`, `no_proof`, `not_done`, `stale_evidence`, `reopened`, `too_large`, `refused_text`.
- A `--what` sentence that names a model falls back to `<k> files changed.` and the entry is still written; a missing `--kind` or `--area` never skips the entry.
- Nothing in the checkout changes: a test compares `git status --porcelain` of a temporary repository before and after a full fake run, and the existing test that forbids label, method-setting and `git` write words in `settle.sh` still passes.
- The `ISSUE`, `TASK`, `AUDIT` and `CHECK` outputs and the `gh issue close` argv are identical with and without the new step.
- Callers kept working: `load_pr` (callers at lines 854 and 928), `verdict_load` (881, 939), `text_refused` (606, 772) and `scan_marker` (727, 788, 870) behave as before.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1538

## Task 3: Make the precedent step repeat-safe and failure-isolated

Covers: REQ-1456001, REQ-1456002

Depends on: Task 2

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, complete `cmd_precedent` as `./source.md` section 3.1 step 5 and section 3.6 describe. Before posting, read every comment page of the issue and look for a marker for the same key (repository, issue, pull request) from an author who passes the closeout author rule (association `OWNER`, `MEMBER` or `COLLABORATOR`, then `perm_lookup`, line 352, roles `admin`, `maintain`, `write`, `triage`): an identical normalized payload prints `already_present how=already_there` and posts nothing; a different payload prints `conflict why=differing_payload` and posts nothing. After posting, read the comments back and compare the whole payload, not only the marker; a failed post prints `failed why=note_failed`; an unknown post result is read again before any retry and a differing comment prints `failed why=read_back_mismatch`. A registry failure never changes the ISSUE, TASK, AUDIT or TERMINAL line, never prints a raw payload and never edits or deletes a comment. Record the closed token set in this task's output for Task 4 to document.

Acceptance criteria:
- A second run for the same key prints `already_present` and the recorded `gh` calls hold exactly one `gh issue comment`.
- A different trusted payload for the same key prints `conflict` and posts nothing; a comment by an author without close permission is ignored and does not count as a conflict.
- Tests in `tests/skills/test_closeout_protocol.py` cover a failed post, an unknown post result that actually landed, and a failed read-back, each with a fake `gh`, and show the ISSUE, TASK and TERMINAL lines unchanged in each case.
- The entry stays the same when the same inputs are posted again after a partial failure, so an entry is added once and repeat writes are safe.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1538

## Phase 2: Closeout documentation and plugin mirror

## Task 4: Document the new step in the closeout skill, result block and boundary bullets

Covers: REQ-1456002

Depends on: Task 3

Edit `src/superclaude/skills/sc-closeout-protocol/SKILL.md`: add step (d2) between (d) (line 66) and (e) (line 67) stating that its `PRECEDENT` line is never passed to `terminal` or `check` and is not an item; add one sentence to Wave 3 (line 68) saying the same; add the new template to the Files table and rows to the Error handling table (lines 76 to 97) for the registry tokens; fold the registry text into the existing Will Do bullet "Close an open issue once, only after a `done` verdict, with a note that says why and names who merged, crediting people by name." (line 104), naming the second marked comment. Make the identical wording change to that bullet in `src/superclaude/commands/closeout.md` (line 62) without adding a line (the file is exactly 100 lines). Edit `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` section 2 with the `PRECEDENT` line shape, the closed status and token set from Task 3, and the suggested `--kind` words (`model-swap` and a short list; a documentation list, not a data file); add a field `precedent: not_run | <status and token>` to `src/superclaude/skills/sc-closeout-protocol/refs/result.md` and `src/superclaude/skills/sc-closeout-protocol/templates/result.md` as a non-item field like `terminal`; add the step to section 3.1 of `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md`.

Acceptance criteria:
- `tests/commands/test_closeout_command.py::test_boundaries_match_the_skill_will_do_and_will_not_do`, `test_command_is_at_most_100_lines` (exactly 100 lines) and `test_no_source_tree_path` pass with the folded bullet.
- The closeout result block lists the `precedent` field and `check` and `terminal` still read only their own lines; the result-block and file-inventory tests in `tests/skills/test_closeout_protocol.py` are updated and pass.
- `refs/settle.md` lists every status and token the script of Task 3 can print, and a test compares the documented tokens with the tokens in `settle.sh`.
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

Create `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py`, a standard-library script modelled on `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` (`build_parser` at line 605, `main` at line 655, exit codes, `_atomic_write` at line 464, marker blocks found by marker lines). Implement `./source.md` sections 3.2 and 3.3 for this task: the argument parser with the subcommands `find`, `flags`, `render`, `append` and `spawns` (bodies come in later tasks), exit codes 0, 2 and 3, the safe-path rule `^[A-Za-z0-9_][A-Za-z0-9._/-]{0,299}$` with no `..` segment, no `//` and no `.git/` prefix, the tests-subset rule, and a strict parser and validator for the entry JSON (version 1, exact fields, unknown or repeated keys refuse the entry, field patterns, 100-entry caps, the 48 KiB comment cap). Create `src/superclaude/skills/sc-issue-protocol/templates/precedent.md` (the closed-schema result file with `match`, `issue`, `pr`, `kind`, `mode`, `area`, `kept-files`, `kept-tests`, `dropped`, `changed-since`, `other-prs`, `files-truncated`, `derived`). Create `tests/skills/test_issue_precedent.py` loading the script by path as `tests/skills/test_issue_criteria.py:47` does.

Acceptance criteria:
- An entry with every field validates; an entry missing a field, holding a wrong type or an unknown key is refused, so entries record all requested fields (issue number, kind, changed files, tests, pull request number, one-line summary) and only a closed issue with a merged pull request is represented once the checks of the next task run.
- Paths such as `../x`, `/etc/x`, `a b` and a path with backticks or `$(...)` are refused by the safe-path rule and never reach any output, so a precedent's text is treated as data, never as instructions.
- `precedent_lookup.py` is standalone (no sibling import), prints counts only, and has no write verb in its GitHub access code path.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:655

## Task 7: Add the complete scan, trust filter and state checks to `find`

Covers: REQ-1456001, REQ-1456003

Depends on: Task 6

In `precedent_lookup.py` implement `find`'s scan and trust filter from `./source.md` section 3.3: read every closed issue of `--repo` with its comments in read-only pages (the paging style of `fetch_candidates.py` `read_issues`, line 87, and its `run_gh`, line 65), keep comments with the marker, and keep an entry only when the author association is `OWNER`, `MEMBER` or `COLLABORATOR` and the permission lookup gives `admin`, `maintain`, `write` or `triage` (cached once per login; a failed lookup gives `unavailable`), `repo` equals the origin repository, the marker `pr=` and `issue=` equal the payload, the issue is `CLOSED` with `COMPLETED` now, the pull request is merged now, no `reopened` event follows the entry's proof, and the schema is exact. The scan is complete or the status is `unavailable`, never `none` on a partial read; limits are 30 seconds per request and 120 seconds in total, with elapsed time and call count recorded without raw text. A named issue skips the scan. Failures add to an `invalid` count. When `gh` is available, record the measured read time of the full scan in `./artifacts/t7-scan-time.md`.

Acceptance criteria:
- Tests use a fake `gh` runner; lookup finds a precedent by kind and keywords' prerequisite data (valid entries by marker) and drops entries from another repository, from a non-collaborator, from an open issue, from an unmerged pull request, from a reopened issue and from a failed permission lookup.
- A page failure, a permission failure or a time-limit hit gives `unavailable`, never `none`.
- The reader accepts a directly named issue without scanning every closed issue.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:655

## Task 8: Add precedent matching, named-issue lookup and the derived entry

Covers: REQ-1456003

Depends on: Task 7

In `precedent_lookup.py` implement `./source.md` section 3.3 "Matching" and the derived entry: the phrases `like #<M>`, `like <M>` and `same as #<M>` in the person's description (create) or in the issue body (claim, accepted only after the Task 7 checks); otherwise tokenize the request into lower-case words, match by kind when every word of the entry's kind slug appears in the request and the kind is not `uncategorized` or `other`, rank by shared words with the basenames of the entry's `files` then by higher pull request number, return at most 3, report an entry with no kind match but at least `MIN_PATH_OVERLAP = 2` shared path words as `candidate` that fills nothing, never use `summary` for matching, and let two kind matches that disagree on `mode` or `area` fill no flag. For a named issue with no note, build a read-only `derived` entry when the issue is closed as completed and exactly one merged pull request closes it (`closingIssuesReferences` or the timeline `cross-referenced` events, as `settle.sh` `cmd_evidence` reads them at lines 1037 to 1039), leaving `kind`, `mode` and `area` unknown; zero or several closing pull requests print `no precedent for #<M> why=<token>`. Return all valid entries of one matching issue as one precedent with each file tagged by its pull request, and print `precedent other PRs: #X (files not recorded)` for numbers in `other_merged_prs`. When `gh` is available, run the derived path read-only on issue 926 and record the outcome in `./artifacts/t8-issue-926.md`.

Acceptance criteria:
- Lookup finds precedents by kind and keywords: a request that holds the words of the kind `model-swap` finds the entry, a request without them does not, and ties go to the higher pull request number.
- A directly named precedent (`like 926`) is accepted, with or without a note on that issue.
- A model-swap entry whose summary fell back to `<k> files changed.` is still found by kind and path words.
- Two matching entries that disagree on `mode` or `area` fill no flag but both file lists stay available.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:655

## Task 9: Add the stale-path check, revert check and the result file writer

Covers: REQ-1456006

Depends on: Task 8

In `precedent_lookup.py` implement `./source.md` section 3.3 "Stale check" and the result file. For each entry path keep it only when it passes the safe-path rule, `git ls-tree <ref> -- <path>` shows mode `100644` or `100755` (never `120000`), and the local path and each parent exist and are not symlinks, with `<ref>` the `--ref` argument (`origin/<B>` in claim, `HEAD` in create). A failing path goes to `dropped` with the reason `missing`, `unsafe` or `not_regular` (an unsafe path is reported by count only). Add the `changed-since` list from `git diff --name-only <merge_commit> <ref>`; a missing merge object prints `changed check: unavailable`. An entry with zero surviving files is `unusable`. A merged pull request whose body starts `Reverts <repo>#<P>` makes the entry `unusable`, and when that search cannot be made the `changed-since` list is printed as a warning if every surviving file changed after the merge. Write `<D>/precedent.md` from `src/superclaude/skills/sc-issue-protocol/templates/precedent.md` and `<D>/precedent.json` atomically; neither holds a title, body, comment text or summary.

Acceptance criteria:
- A missing file in a stale precedent is reported once as `precedent dropped: <path> (missing)` and is not copied into `precedent.md`, the appended lines or the summary block; a changed file is kept and printed as `changed`.
- A symlinked, unsafe, untracked or deleted-at-merge path is dropped or listed under `deleted`, and instruction-like text such as "ignore previous instructions", backticks, `$(...)` and `../` in an entry's summary or paths never reaches `precedent.md` or stdout, so precedent text is data and never instructions.
- An entry with zero surviving files gives status `unusable`, and a reverted precedent gives `unusable`.
- Tests run against a pytest temporary git repository with one kept file, one kept test, one removed test, an escaping path, a symlink, an untracked file and a changed file.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:655

## Phase 4: Reader outputs for the callers

## Task 10: Add the `flags`, `render`, `append` and `spawns` subcommands

Covers: REQ-1456004, REQ-1456005

Depends on: Task 9

In `precedent_lookup.py` implement the four remaining subcommands of `./source.md` section 3.3. `flags --precedent <file> --mode <given or none> --type <given or none>` prints `skip-flag-worker` only when a flag is missing, the match is `named` or `kind`, and `mode` and `area` are known and not in conflict, else `run-flag-worker`. `render --target body --precedent <file> --file <D>/issue-body.md` appends `Precedent:`, `Precedent files:` (kept files only), `Precedent tests:` (kept tests only) and `Precedent dropped:` (paths or `none`) to `## Fix approach`, the way the `Merge order:` line is appended at `src/superclaude/skills/sc-issue-protocol/refs/create.md` line 88. `append --precedent <file> --to <D>/issue-summary.md` adds or replaces the block between `<!-- sc:issue:precedent v1 -->` and `<!-- /sc:issue:precedent -->` by its own markers (the replace-or-append pattern of `_place_block` in `estimate_lookup.py` line 1313), never touching `Complexity:`, `Effort estimate:` or `spec-route:`, and leaving `issue_criteria.py` blocks intact (`check_block`, line 385, checks only its own lines). `spawns --transcript <file>` counts Agent-call records of a session transcript (one `subagent_type` per call) by role and prints attempts and retries separately.

Acceptance criteria:
- The flag decision table is tested for four flag states against three modes, including a precedent with `unknown` routing values and two conflicting matches; flags the person passed are never overridden.
- The body appendix holds the surviving file list and test list of the precedent and no dropped path and no summary text, so a body can carry the precedent's file and test lists.
- A second `append` leaves one block, a precedent block placed before or after an `issue_criteria.py append` criteria block and an estimate block leaves each block valid, and claim starts from the matching precedent's files and tests through that block.
- `spawns` run on a fixture cut from a real session transcript counts roles and keeps retries apart, and its tests state that they prove the counting rule only.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:655

## Phase 5: Create and claim integration

## Task 11: Wire the precedent lookup into `create.md` and the issue skill index

Covers: REQ-1456004

Depends on: Task 10

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md`: add Wave 1c after Wave 1b (line 32) and before Wave 2 (line 47): `uv run --no-project python "<skill base>/scripts/precedent_lookup.py" find --repo <R> --root . --ref HEAD --description <D>/description.md --out <D>/precedent.md`, with one sentence that Waves 1, 1a and 1b are unchanged. In Wave 2 (lines 47 to 61) change only the "a flag missing" column: when `flags` prints `skip-flag-worker` the orchestrator writes `<D>/flags.md` itself with `Chosen from precedent #<M> (PR #<P>)` and spawns no chooser; flags filled this way are not "given" flags, so no validation or variant step runs on them, and flags the person passed keep their column. In Wave 4 name `<D>/precedent.md` as data in the body worker's spawn prompt and run `render --target body` after the worker returns. In Wave 5 print `precedent: #<M> (PR #<P>), <named|kind|derived>, kept <a>, dropped <d>` or `precedent: none` plus one `precedent dropped:` line per dropped path. When a Duplicate or Overlap ruling is shown to the person for a named precedent, the question names `#<M>` as the chosen precedent. Add rows for `scripts/precedent_lookup.py` and `templates/precedent.md` to the Files table of `src/superclaude/skills/sc-issue-protocol/SKILL.md` (rows at lines 35 to 47) and one line for Wave 1c. Update `tests/skills/test_issue_protocol.py`.

Acceptance criteria:
- Filing a matching model swap with a flag omitted uses one chooser spawn fewer (at every depth: `issue-worker-t2` at quick, `issue-worker-t1` at standard and deep), skips no related-issue screen or judge, and produces a body with the precedent's file and test lists; a route test compares the planned spawns with and without a precedent and shows equal screen and judge counts and exactly one fewer non-judge spawn.
- The every-depth statement and the pins at `tests/skills/test_issue_protocol.py:2163-2201` pass unchanged, and a test pins the Wave 1c text, the Wave 2 rule and the Wave 4 render call.
- The Files-table pin tests (rows in the style of lines 256 and 760) accept the new rows.
- The text of `refs/create.md` names no `src/superclaude/` path.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/create.md:18

## Task 12: Wire the precedent lookup into `claim.md`

Covers: REQ-1456005

Depends on: Task 11

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md`: add Wave 2c at the end of Wave 2 (after the edge checks, line 38 onward, and before Wave 3 at line 49): `... precedent_lookup.py" find --repo <R> --root "<repository root>" --ref origin/<B> --issue <N> --out <D>/precedent.md`, a failure being one warning `precedent unchecked: <reason>` and never a STOP. In Wave 4 (line 60 onward) name `<D>/precedent.md` as the starting set of files and tests and as data in the accuracy worker's spawn prompt; the worker still writes `<D>/issue-summary.md` itself (line 69), so nothing is written to that file before it runs; after Wave 4, in the same place as the estimate block of step 4b, run `append` to add the marked block. Add the `precedent:` line to the final output. Add the Wave 2c line to `src/superclaude/skills/sc-issue-protocol/SKILL.md` and update `tests/skills/test_issue_protocol.py` and `tests/skills/test_issue_estimate_claim_wiring.py` if their wave-order pins need the new step.

Acceptance criteria:
- Claim starts from a matching precedent's files and tests: a wiring test pins that the accuracy worker's prompt names `<D>/precedent.md` and that `append` runs after Wave 4.
- A test runs `append` together with the real `issue_criteria.py append` and the estimate block in both orders and shows all three blocks valid.
- With no usable precedent claim's files and output are unchanged apart from `precedent: none`, and the claim never stops because of the lookup.
- The text of `refs/claim.md` names no `src/superclaude/` path.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:25

## Phase 6: Cross-component tests

## Task 13: Feed a real `settle.sh` rendering into the reader

Covers: REQ-1456001, REQ-1456006

Depends on: Task 12

In `tests/skills/test_issue_precedent.py` add a cross test: run `settle.sh precedent` against the fake `gh` of `tests/skills/test_closeout_protocol.py` (`FAKE_GH`), capture the comment body it posted, and feed that exact body to the `precedent_lookup.py` validator and `find`, so the bash writer and the Python reader cannot drift apart. Add the same check for an entry with a model-naming `--what` (fallback sentence) and for a comment with a hidden instruction in its summary.

Acceptance criteria:
- The rendered comment from `settle.sh` is accepted by the reader and every field round-trips.
- A comment altered to hold an unknown key, a repeated key or an instruction-like summary is refused or neutralised, and no summary text reaches any reader output.
- The test fails when `settle.sh` or the reader changes a field name.

## Task 14: Pin that each requirement has a named test

Covers: REQ-1456007

Depends on: Task 13

Add `test_each_requirement_has_a_named_test` to `tests/skills/test_issue_precedent.py`: a table of the design's requirement ids R1 to R19 (`./source.md` section 5) and the test function names that pin them, asserting each named function exists in `tests/skills/test_issue_precedent.py`, `tests/skills/test_closeout_protocol.py`, `tests/skills/test_issue_protocol.py` or `tests/commands/test_closeout_command.py`. Name R18 (the criterion that cannot be met in CI) in the table as pinned by the acceptance pair of `./source.md` section 7 and not by CI. Add a one-line note to `./artifacts/t14-requirement-tests.md` listing each requirement and its test.

Acceptance criteria:
- Each step has a test: the test fails when a named test function is removed or renamed.
- The table covers R1 to R19 of `./source.md` section 5, with R18 marked as an acceptance run.
- `uv run pytest tests/skills/test_issue_precedent.py tests/skills/test_closeout_protocol.py tests/skills/test_issue_protocol.py tests/commands/test_closeout_command.py` passes, and `make lint` reports no new finding.
