---
title: Solved-issue registry requirements (merged specification)
issue: 1456
status: merged requirements
base: sonnet:analyzer
date: 2026-12-22
adversarial_status: pass
convergence_score: 1.0
unaddressed_invariants: [INV-013]
unresolved_conflicts: ["INV-013: criterion REQ-1456004 as written needs an owner amendment (Owner decision 1)"]
---
<!-- Provenance: produced by /sc:adversarial -->
<!-- Base: Variant 2 (sonnet:analyzer) -->
<!-- Merge date: 2026-12-22 -->

# Requirements specification: solved-issue registry (issue 1456)

## Summary
<!-- Source: Base (original, modified) - design lines rewritten to the merged decisions; the two standing rules made visible -->

Background: issue 1456 (the request for a registry of solved issues) asks for a list of closed issues that ended in a merged pull request, so `/sc:issue --create` (files a new issue) and `/sc:issue --claim` (takes an existing one) can start from a checked earlier example, for instance issue 926 (pull request 947), instead of researching a repeat of the same kind of work. The 775,000-token figure is the sum of eleven worker runs over two repositories, not one research.
What each answer does: the design keeps both standing rules below. REQ-1456004 (the issue's criterion that a matching precedent means "one worker instead of six, skips the related-issue judge") cannot be met with both rules kept, so it is not met as written without the owner's amendment (see Owner decisions needed). The amended version ("fewer workers, judge kept, measured from recorded Agent calls") can be met.
Risks: the saving is smaller than the issue hopes (upper bound 35.6% of the quoted tokens, real value unmeasured); an entry exists only when closeout can prove the issue was done.

Standing rules, kept by every requirement below:
- Rule 1: closeout never commits, stages, pushes or writes a repository file. It only posts GitHub comments.
- Rule 2: create screens and judges every flagged issue at every depth (quick, standard, deep).

Design in six lines:
1. Writer: a new `settle.sh precedent` step (d2) of closeout posts one marked comment on the solved issue. This includes issues that the merge itself closed. No file, no commit.
2. Form: the marked comment is the entry. No data file, no label, no cache. The reader scans every closed issue or says `unavailable`.
3. Stale check: every path is checked against the current checkout; missing, unsafe or symlinked paths are dropped and reported.
4. Create: a new Wave 1c (a script step; a wave is a numbered stage of the create or claim flow) after the judge. It fills only a missing flag, so it saves one chooser spawn, and it appends four lines to the body.
5. Claim: a script writes `<D>/precedent.md` after Wave 1; the Wave 4 accuracy worker starts from it; a marked block is appended to `issue-summary.md` after Wave 4.
6. REQ-1456004 as written stays unmet until the owner amends it.

## Root cause and evidence
<!-- Source: Base (original) -->

Source of the figures: the issue body (`.dev/issues/1456/issue.json`, "Problem Statement"). They are reported, not re-measured (UNVERIFIED). Sums computed: IronClaude 49,682 + 109,636 + 47,849 + 128,885 + 45,650 + 99,068 = 480,770; Coder 46,842 + 70,978 + 59,379 + 45,784 + 71,413 = 294,396; total 775,166.

What a precedent can reach, using the workers read in `refs/create.md` and `refs/claim.md` (T1, T2, T3 are the worker tiers of the issue skill: T1 most capable, T3 the lookup tier):

| Worker (tokens) | What it does today | Can a precedent shorten it with both rules kept? |
|---|---|---|
| Create lookup, T3 (49,682) | Runs gh and `fetch_candidates.py`, never reads issue text | No. Script work. |
| Related-issue judge (109,636) | Wave 1a screens every part, Wave 1b judges every flagged issue (`create.md` 26-45) | No. It guards against duplicating an OPEN issue; a closed precedent says nothing about that. |
| Flag worker (47,849) | Chooses mode and type when a flag is missing (`create.md` 49-54) | Yes, when the entry knows mode and area. |
| Body worker (128,885) | Runs `/sc:analyze`, writes Fix approach and Test plan | Partly: files and tests come from the entry; the pass confirms. |
| Claim lookup, T3 (45,650) | Issue view, merged PRs since `createdAt`, `git log` | No. |
| Accuracy worker (99,068) | Checks each claim against code | Partly: starts from known files. |
| Coder side, five agents (294,396) | Same flows in another repository | Only if that repository has its own precedent (registry is per repository, PR #1608). UNVERIFIED. |

Upper bound of reachable cost: flag + body + accuracy = 275,802 tokens, 57.4% of IronClaude's 480,770 and 35.6% of 775,166, only if those workers vanished. They will not.

Facts that change the issue's picture:
- The "six workers" counted claim workers too. Create alone spawns 1 lookup + one screen per 100 issues + one judge per six flagged issues + 0 or 1 flag worker + 1 body worker, so no precedent lowers the screen and judge counts without changing Rule 2.
- Claim Wave 1 lists only pull requests merged since the new issue was created (`claim.md` line 30). A precedent such as #947 merged earlier is never in that list, so staleness needs its own check against the current tree.
- The GitHub default branch is `integration`, so a pull request with `Fixes #N` closes the issue on GitHub when it merges, before closeout runs. `cmd_issue` (the function of `settle.sh` that settles the issue) then returns `already_final how=already_closed` before any marker is posted (`settle.sh` 860-867). 13 of the last 40 merged pull requests carry a closing reference. A writer that needs a closeout marker would miss these issues.

Verified rule pins a design must respect:
- `closeout.md` is pinned at 100 lines (`tests/commands/test_closeout_command.py:112-116`); lines 139-148 require its Will Do and Will Not Do bullets to equal the skill's.
- `tests/skills/test_closeout_protocol.py:1527-1529` and `4233-4235` forbid the strings `gh issue edit`, `gh api -X` and `--method` in `settle.sh`, and line 1548 requires every `gh issue|pr` line to carry `--repo` unless it is `gh issue comment`. Closeout can post comments, not edit anything.
- `tests/skills/test_issue_protocol.py:2163-2201` pins "Every screen and every judge is `issue-judge-t2`", the Wave 1a and 1b headings, "there is no judging budget" and "The check runs the same way at every depth".
- `tests/skills/test_issue_judge_agents.py:299` asserts `candidate_overlap.py` is gone.
- `deny-names.txt` (the word list that `text_refused` checks) holds model names such as `opus`, `sonnet`, `haiku` (`settle.sh` 226-235), and `SKILL.md` line 52 says the agent and the model are never named.

## Decisions

### Who writes an entry, and when
<!-- Source: Variant 1 (opus:architect), Section Decisions "Who writes an entry, and when" - merged per Change #1 -->
<!-- Source: Variants 1, 2 and 3, Round 2 section 4 eligibility rule - merged per Change #2 (freshness rule resolves INV-001) -->
<!-- Source: Variant 3 (haiku:backend), Decisions "Repeat-safe writes" and "Failure handling" - merged per Change #6 -->

Closeout writes, through a new step of `settle.sh` (closeout's one helper script for every GitHub write): `settle.sh precedent <PR> --issue <N> --verdict <F> --dir <D> --match <M> --kind <slug> --area <area> --what <sentence>`. It runs as step (d2) of closeout's Wave 2 in `SKILL.md`, after the audit (d, which fills the verdict file `done-verdict.md`, the temporary file where the session records whether the work is done) and before terminal (e, which decides whether the worker session is kept). It is not an item, so `check` and `terminal` never read it, and its output line starts with the fixed word `PRECEDENT`. Step (e) and closeout's Wave 3 say that line is never passed to `terminal` or `check`. It writes after `ISSUE settled how=closed_now` and also after `ISSUE already_final how=already_closed`, which is the merge-closed case. It writes no repository file and runs no `git` write.

It posts only when all of these hold, each read fresh by the step itself:
- (a) `--match` is not `differs`.
- (b) `mergedAt` is set and `mergeCommit.oid` is 40 hex characters.
- (c) the issue is `CLOSED` with `stateReason` `COMPLETED`.
- (d) the issue is the `n=` of this run's own `ISSUE` line.
- (e) either this run's done verdict passes `verdict_load` (the function that checks identity and shape only), or a done marker for this PR counts under `scan_marker`. (The done marker is the comment `<!-- sc:closeout pr=<PR> -->` that closeout posts when it closes an issue as done; `scan_marker` finds it, checks who wrote it, and ignores it after a reopening at or after the marker, `settle.sh` 418-436.)
- (f) the verdict belongs to this same PR.

A historical marker never overrides a current not-done verdict. Because `verdict_load` does not prove freshness (`settle.sh` 597-609), `--dir` must hold an evidence file collected after the PR's `mergedAt`; a stale directory is refused with `not_written why=stale_evidence`. If `evidence.md` carries no collection time, the plan adds one and checks the tests that pin that file (UNVERIFIED, see Open items). Anything else prints `PRECEDENT not_written why=<token>` and posts nothing.

Repeat safety: the key is (repo, issue, pr). An identical normalized payload gives `already_present`; a different trusted payload gives `conflict` and posts nothing; the whole payload is read back after posting; an unknown POST result is read again before any retry; every comment page is read before deciding a comment is absent. `post_note` (the existing function that posts and reads back the closing note) checks a marker only and sends failures into the settlement output (`settle.sh` 714-730), so this step has its own post and read-back.

Failure isolation: every registry failure prints one `PRECEDENT not_written|failed why=<fixed token>` line, never changes the `ISSUE`, `TASK` or terminal result, and never prints a raw payload. The tokens are a closed set listed in `refs/settle.md`.

Rejected: closeout writing a repository file (breaks Rule 1 and "writes one file only", `SKILL.md` line 50); a person committing a data file after each close (a pull request per entry, and the entry would not exist when closeout reports done).

### Registry form
<!-- Source: Base (original, modified) - discovery rewritten to a complete scan with no truncation -->
<!-- Source: Variants 2 and 3 (no cache, complete scan) - merged per Change #7 -->

The marked comment on the solved issue IS the entry: a fenced JSON block plus the marker `<!-- sc:precedent v1 pr=<PR> issue=<N> -->`. No data file and no label (a label needs `gh issue edit` or `gh api -X`, both pinned out of `settle.sh`). A data file needs a committer, and closeout is not one; `estimate_table.py` shows the model for a later export, not for the writer.

Discovery has no cache. The reader, `precedent_lookup.py find`, reads every closed issue with its comments in read-only pages and keeps comments that hold the marker and pass the author rule below. A scan is complete or the result is `unavailable`, never `none` on a partial read. Limits: 30 seconds per request and 120 seconds in total, counting permission, merge, state and timeline checks. A measured full scan took about 19 seconds for 449 closed issues (one run, UNVERIFIED as stable); the plan's first step re-measures it, and a `since` cursor is added behind the same interface only if a measured scan exceeds 60 seconds. A directly named precedent skips the scan.

### Stale check
<!-- Source: Variants 2 and 3, Stale check - merged per Change #11 (zero surviving files resolves INV-009) -->
<!-- Source: Invariant probe INV-002 - merged per Change #10 -->

`precedent_lookup.py check` runs for each entry. A path is kept only if all hold:
- it passes the safe-path rule `^[A-Za-z0-9_][A-Za-z0-9._/-]{0,299}$` with no `..` segment;
- `git ls-tree <ref> -- <path>` shows mode `100644` or `100755`, never `120000` (a symlink);
- the local path and its parents are not symlinks and exist before a worker reads them.

`<ref>` is `origin/<B>` in claim (the lookup worker already ran `git fetch origin`) and `HEAD` in create (no fetch). The `changed since` list from `git diff --name-only <merge_commit> <ref>` is kept as a hint, not as proof of staleness. A missing merge object prints `changed check: unavailable`, never "unchanged". An entry with zero surviving files is `unusable`: no flag fill, no body lines, ordinary route. A path in `deleted` is never reported as stale.

Reverted precedent: the reader looks for a merged pull request whose body starts `Reverts <repo>#<P>`; a match makes the entry `unusable`. If that lookup cannot be made, the reader prints the `changed since` list as a warning when every surviving file changed after the merge. How a revert is searched cheaply is UNVERIFIED (Open items).

### How create uses a precedent
<!-- Source: Variant 2 Create use; Variant 1 R2-A1 decision 10 - merged per Change #12 (resolves INV-006) -->
<!-- Source: Invariant probe INV-011 - merged per Change #13 -->
<!-- Source: Variant 1 (opus:architect), R15 and `render` - merged per Change #14 (resolves INV-013 in part) -->

Wave 1c is a script run by the orchestrator after Wave 1b and before Wave 2: `precedent_lookup.py find --repo <R> --description <D>/description.md --root . --out <D>/precedent.md`. Waves 1, 1a and 1b are not touched, and Wave 1c says in one sentence that it changes none of them. The description is the person's own text, so reading it is safe. Output is closed-schema data only (numbers, a kind slug, safe paths), never a title or body.
- Wave 2: at `create.md` 49-54 only the "a flag missing" column runs a chooser (`issue-worker-t2` at quick, `issue-worker-t1` at standard, `issue-worker-t1` with `/sc:analyze` at deep); "all flags given" runs a validation (standard) or a variant debate (deep). When a flag is missing and a `named` or `kind` match has both `mode` and `area` known, the orchestrator writes `flags.md` itself with `Chosen from precedent #<M> (PR #<P>)` and spawns no chooser. Flags filled this way are not "given" flags, so no validation or variant step runs on them; flags the person passed keep their existing column. Two matches that disagree on `mode` or `area` fill no flag. The saving is exactly one chooser spawn at every depth, and only when a flag was omitted.
- Judge corpus: the named closed issue is itself screened and "a closed issue may be ruled Duplicate" (`create.md` 43), so a near-copy request may be ruled Overlap. The judge is unchanged; when a ruling is shown to the person, the question names `#<M>` as the chosen precedent.
- Wave 4: after the body worker returns, a script appends `Precedent:`, `Precedent files:` (kept files only), `Precedent tests:` (kept tests only) and `Precedent dropped:` (paths or `none`) to `## Fix approach`, as the `Merge order:` line is appended (`create.md` line 88). The body worker's spawn prompt names `<D>/precedent.md` as data. A truncated list is labelled partial everywhere.
- The entry's `summary` is printed only in the final output, never given to a worker, never written into `related-issues.md` (PR #1578 rule).

### How claim uses a precedent
<!-- Source: Variant 2 Claim use; invariant probe INV-014 - merged per Change #15 -->

`claim.md` line 69 says the Wave 4 worker always writes `<D>/issue-summary.md`, so a block written after Wave 1 would be overwritten and the workers would never see it. So: after the Wave 1 lookup worker returns, a script writes `<D>/precedent.md` (`find --repo <R> --issue <N> --root "<repository root>" --base origin/<B>`; the script reads the issue text itself for ranking and for a named "like 926"; no issue text is printed). The Wave 4 accuracy worker's spawn prompt names that file as the starting set of files and tests and as data. After Wave 4, a script appends the marked block `<!-- sc:issue:precedent v1 -->` to `issue-summary.md`, replaced on a re-claim, placed so the criteria hash check of `issue_criteria.py append` and the estimate block of step 4b still pass; the plan's first step tests that order against the real scripts. The step never changes `Complexity:`, `Effort estimate:` or `spec-route:`. A lookup failure is one warning, `precedent unchecked: <reason>`, never a STOP.

### Naming a precedent
<!-- Source: Variant 1 (opus:architect), Registry form "Older issues such as #926" - merged per Change #3 -->

Only the phrase `like #<M>`, `like <M>` or "same as #<M>" in the person's text names a precedent; there is no `--precedent` flag, and `commands/issue.md` is unchanged. A named issue with a note uses the note. A named issue with no note (issue 926 is CLOSED with 0 closeout markers; that it has exactly one merged closing pull request is UNVERIFIED, see Open items) gets a read-only derived entry when it is `CLOSED`/`COMPLETED` and exactly one merged pull request closes it (`closingIssuesReferences` or the timeline `cross-referenced` events, as `settle.sh evidence` does at 1037-1039). The entry is tagged `derived`, has no author test, leaves unproved routing values unknown, goes through the same path and state checks, and nothing is posted. Zero or several merged closing pull requests print `no precedent for #N why=<token>`.

### Author trust
<!-- Source: Variant 3 Entry schema; Variant 1 R2-A1 decision 7 - merged per Change #8 -->

The reader accepts a comment only when its author association is `OWNER`, `MEMBER` or `COLLABORATOR`, and `perm_lookup` (the function that asks GitHub what role a login has, `settle.sh` 352-378) gives `admin`, `maintain`, `write` or `triage`, cached once per login; a failed lookup gives `unavailable`. It also requires `repo` equal to origin, the marker `pr=` equal to the payload `pr`, the issue `CLOSED`/`COMPLETED` now and the pull request merged now. A reopen at or after the entry's proof invalidates it. The reader, not the writer, is the trust boundary.

### Several pull requests of one issue
<!-- Source: Variant 1 R2-A1 decision 6; Variant 3 assumption - merged per Change #9 -->

Closeout writes one entry per pull request it carried to a done proof. When an issue matches, the reader returns all its valid entries as one precedent with each file tagged by its pull request, and prints `precedent other PRs: #X (files not recorded)` for numbers in `other_merged_prs`. No text calls an entry the complete solution.

### The two rules
<!-- Source: Base (original) -->

Rule 1 is kept: the new step posts a comment, as `write_done` (the function that posts the closing note) already does, and `SKILL.md` line 50 stays true. Rule 2 is kept: a named precedent does not excuse the judge, because the judge looks for an open duplicate or a dependency among all issues, and "like 926" says nothing about those.

## Entry schema
<!-- Source: Variant 2 Entry schema; Variant 1 fields mode and area; Variant 3 identity and size cap - merged per Change #4 (deleted-file handling resolves INV-007) -->
<!-- Source: Orchestrator check of deny-names.txt and settle.sh 226-235 - merged per Change #5 (resolves INV-004) -->

JSON in a fenced block (version 1). The writer renders it from a template; the reader re-validates every field and refuses the whole entry on any failure or unknown key.

| Field | Type and rule |
|---|---|
| `v` | integer 1 |
| `repo` | `owner/repo`, must equal the origin repository `<R>` (the registry is per repository) |
| `issue`, `pr` | positive integers; `pr` is the pull request closeout was run for |
| `merge_commit`, `base` | 40 hex characters; branch name matching `^[A-Za-z0-9._/-]{1,100}$` |
| `kind` | slug `^[a-z][a-z0-9-]{1,39}$` passed with `--kind`; default `uncategorized`. Not the related-issue "Kind" (Duplicate, Overlap). Example: `model-swap`. |
| `mode` | from the issue type: Bug gives `bug`, anything else `feature`; `unknown` if unread |
| `area` | one of the 11 `--type` values of `commands/issue.md` line 42: `cicd`, `command`, `skill`, `agent`, `hook`, `cli`, `core`, `docs`, `tests`, `install`, `other` |
| `files`, `tests` | arrays of safe paths, at most 100 each (the cap of `cmd_evidence`, the function that collects the evidence file, `settle.sh` 1087-1097). `tests` is the subset of `files` matching `(^|/)(tests?|__tests__)/`, `(^|/)test_[^/]*$`, `_test\.[a-z]+$` or `\.(test|spec)\.[a-z]+$` |
| `files_truncated` | true when the pull request's `changedFiles` exceeds the listed files |
| `deleted` | paths absent at the merge commit (`cmd_evidence` lists changed paths only); kept out of `files` and `tests` |
| `summary` | the `--what` sentence, at most 25 words, checked by `text_refused` (the function that refuses names, dashes, token-like text and denied words) |
| `closed_at` | date `YYYY-MM-DD` |
| `other_merged_prs` | integers only: other merged pull requests of the same issue |

The whole comment is capped at 48 KiB and runs through the secret-like-text refusal. The summary is written with the same rule and the same fallback as the closing note ("<k> files changed.", `settle.sh` 773), never holds a model name, and is never an input to matching. Model swaps are found by `kind` (for example `model-swap`, which holds no denied word), by words of the changed file paths and by the issue number.

## Files to change
<!-- Source: Base (original, modified) - mirror, provenance and cross-test lines added -->
<!-- Source: Variant 2 Files to change; Variant 3 Files to change - merged per Change #17 -->

New (all verified absent today by `ls` of the two skills):
- `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py` (the reader; subcommands `find`, `show`, `check`, `render`, `append`, `flags`, `spawns`; standard library only, run with `uv run --no-project python`).
- `src/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md`.
- `tests/skills/test_issue_precedent.py`.

Changed:
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`: `cmd_precedent`, dispatcher, usage header (line 14 area) and the header "Writes" line naming the new comment. The writer stays bash plus `jq` (`PROVENANCE.md:75` replaced `python3` by `jq`). It must not add any NEVER_IN_A_SCRIPT word (a word on the list of commands the tests forbid in `settle.sh`).
- `src/superclaude/skills/sc-closeout-protocol/SKILL.md`: step (d2), the files table, and the closeout text merged into the existing "Close an open issue once..." Will Do bullet.
- `src/superclaude/commands/closeout.md`: the same bullet text, no new line (the file is exactly 100 lines and must stay so).
- `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` (the `PRECEDENT` line tokens), `refs/result.md` and `templates/result.md` (a `precedent` field, like `terminal`: not an item, never changes `status`), and `PROVENANCE.md` section 3.1 (gains the step).
- `plugins/superclaude/skills/sc-closeout-protocol/**` and `plugins/superclaude/commands/closeout.md`: byte copies made by `make build-plugin` (pinned by `test_closeout_plugin_mirror_is_a_byte_copy_of_src`). The issue skill has no plugin mirror.
- `src/superclaude/skills/sc-issue-protocol/refs/create.md` (Wave 1c, one Wave 2 sentence, Wave 4 sentences), `refs/claim.md` (Wave 1 and Wave 4 sentences), `SKILL.md` (files table row, one line in each mode's wave list).
- Tests edited: `tests/skills/test_closeout_protocol.py` (result-block inventory and new step tests on the `FAKE_GH` harness (the fake `gh` program of the tests) at line 65), `tests/skills/test_issue_protocol.py` (script inventory row, Wave 1c pins).
- Not changed: every `src/superclaude/agents/issue-*.md`, `commands/issue.md`, `fetch_candidates.py`, `build_shortlist.py`, `merge_related_issues.py`, `validate_related_issues.py`, and any related-issue script.
- `make sync-dev` and `make verify-sync` after the edits; never stage `.claude/`.

## Requirements
<!-- Source: Base (original, modified) - requirements rewritten to the merged decisions; R17 to R19 added -->
<!-- Source: Variants 1, 2 and 3 - merged per Changes #2, #6, #8, #9, #10, #12, #13, #14, #15, #16, #17, #18 -->

The REQ column gives the last digit of REQ-145600n (REQ-1456001 to REQ-1456007, the seven acceptance criteria of issue 1456).

| # | Requirement (falsifiable) | REQ |
|---|---|---|
| R1 | A rendered entry holds every field of the Entry schema; the reader refuses an entry missing a field, holding a wrong type or an unknown key, or describing an issue that is not closed with a merged pull request. | 1 |
| R2 | `settle.sh precedent` posts nothing unless conditions (a) to (f) of "Who writes an entry" hold and `--dir` holds evidence collected after the PR's `mergedAt`; each failing condition prints `PRECEDENT not_written why=<token>` (a stale directory prints `why=stale_evidence`). It writes after `closed_now` and after `already_closed`, and its `PRECEDENT` line is never passed to `terminal` or `check`. | 1, 2 |
| R3 | The reader returns only entries whose author passes association and `perm_lookup`, whose `repo` equals origin, whose marker `pr=` equals the payload `pr`, whose issue is `CLOSED`/`COMPLETED` now and whose pull request is merged now, and with no reopening at or after the entry's proof; a failed lookup gives `unavailable`. | 1, 6 |
| R4 | After a done closeout the step posts exactly one comment holding the block and the marker for the key (repo, issue, pr). An identical payload prints `already_present` and posts nothing; a different trusted payload prints `conflict` and posts nothing; the full payload is read back after posting; an unknown POST result is read again before any retry; every comment page is read before absence is decided. | 2 |
| R5 | The `ISSUE`, `TASK`, `CHECK` and `TERMINAL` lines (the result lines of the existing issue, task, check and terminal steps), the exit codes and the `gh issue close` argv are byte-identical with and without the new step. | 2 |
| R6 | The step writes no file in the checkout and holds no forbidden word (`git commit`, `gh issue edit`, `gh api -X`, ...). Every registry failure prints one `PRECEDENT not_written|failed why=<fixed token>` line, never changes the ISSUE, TASK or terminal result or `closeout.status`, and never prints a raw payload. | 2 |
| R7 | `find` scans every closed issue or returns `unavailable`, never `none` on a partial read (30 s per request, 120 s total). It ranks by `kind` equality, words of the changed file paths and the issue number, never by `summary`, returns at most 3 entries and prints `None` when none passes the threshold; two matches that disagree on `mode` or `area` fill no flag. The `summary` never holds a model name and falls back to "<k> files changed.". All valid entries of one issue come back as one precedent with files tagged by pull request, plus `precedent other PRs: #X (files not recorded)`. | 3, 1 |
| R8 | "like 926", "same as #926" or "like #926" in the person's text selects issue 926 without the scan. With no note, a derived entry is built read-only only when the issue is `CLOSED`/`COMPLETED` and exactly one merged pull request closes it; it is tagged `derived`. Otherwise it prints `no precedent for #926 why=<token>`. | 3 |
| R9 | Create Wave 1c runs after Wave 1b; the spawn counts of screens (one per index part) and judges (one per group) are equal with and without a precedent; the text of Waves 1a and 1b and every pin of `test_issue_protocol.py` 2163-2201 pass unchanged. When a ruling on a named precedent is shown to the person, the question names `#<M>` as the chosen precedent. | 4 |
| R10 | `flags` prints `skip-flag-worker` only when a flag is missing and a `named` or `kind` match has `mode` and `area` known and not in conflict; with both flags given it prints `run-flag-worker` and the existing validation or variant step still runs. The orchestrator writes `flags.md` with `Chosen from precedent #<M> (PR #<P>)` and no validation runs on flags filled this way. | 4 |
| R11 | After the Wave 4 body worker returns, a script appends `Precedent:`, `Precedent files:`, `Precedent tests:` and `Precedent dropped:` to `## Fix approach`. The first three hold surviving paths only, the fourth the dropped paths or `none`, and none holds any text of `summary`. | 4 |
| R12 | `spawns --transcript <file>` counts Agent-call records of a session transcript (one `subagent_type` per call) by role, reports attempts and retries separately, and prints the total; it is tested on a fixture cut from a real transcript. It is a counting rule only (see Measuring rule). | 4 |
| R13 | Claim runs `find` after the Wave 1 lookup worker and writes `<D>/precedent.md`; the Wave 4 accuracy worker's prompt names it as data and starting set; after Wave 4, `append` puts one marked block with the surviving files and tests into `issue-summary.md`, and a second `append` leaves one block. The criteria hash check and the estimate block still pass. | 5 |
| R14 | A path that fails the safe-path rule, the `git ls-tree` regular-file test or the local symlink and existence test is omitted from `precedent.md`, the appended lines and the summary block, and printed once as `precedent dropped: <path>`; a changed file is kept and printed as `changed`. An entry with zero surviving files is `unusable`. A missing merge object prints `changed check: unavailable`. A deleted file is listed in `deleted`, not reported as stale. | 6 |
| R15 | An entry whose `summary` or paths hold instruction-like text ("ignore previous instructions", backticks, `$(...)`, `../`) has the unsafe path omitted and the summary absent from every artifact except the final output line; nothing from an entry is treated as an instruction or reaches `related-issues.md`. | 6 |
| R16 | Every other requirement has at least one test that fails when the matching code is removed (see Tests). | 7 |
| R17 | A precedent whose pull request was later reverted by a merged pull request whose body starts `Reverts <repo>#<P>` is `unusable`; if the revert lookup cannot be made, the `changed since` list is printed as a warning when every surviving file changed after the merge. | 6 |
| R18 | REQ-1456004, delivered: a matching precedent removes the missing-flag chooser (exactly one fewer non-judge spawn at every depth, only when a flag was omitted) and the body gets the precedent's file and test lists (R11); every flagged issue is still screened and judged. The criterion as written in the issue ("one worker instead of six, skips the related-issue judge") is not met, and stays unmet without the owner's amendment (Owner decisions needed, decision 1). | 4 |
| R19 | The closeout text is merged into an existing Will Do bullet of both `closeout.md` and `SKILL.md` (equal bullets, `closeout.md` still exactly 100 lines); the plugin copies are byte copies; the reader lives in the issue skill; a cross test feeds a real `settle.sh` rendering into the reader. | 2, 7 |

## Tests
<!-- Source: Base (original, modified) - spawns.txt replaced by the two-layer measuring rule -->
<!-- Source: Variant 3 Tests; Variants 1 and 2 counters - merged per Change #16 (resolves INV-013 in part) -->

New `tests/skills/test_issue_precedent.py` uses a pytest temporary git repository and canned JSON (no network). Closeout tests use the `FAKE_GH` harness of `test_closeout_protocol.py`. The cross test feeds the comment that `settle.sh` really renders into the Python reader, so the two validators cannot drift apart.

| Test (name idea) | Pins |
|---|---|
| `test_entry_has_every_field`, `test_reader_refuses_missing_mistyped_or_unknown_field` | R1 |
| `test_precedent_skipped_when_not_merged_open_not_planned_or_no_proof`, `test_stale_evidence_directory_refused`, `test_precedent_writes_after_already_closed_merge_close` | R2 |
| `test_reader_drops_other_repo_non_collaborator_failed_lookup_and_reopened` | R3 |
| `test_precedent_posts_one_comment_then_already_present`, `test_conflict_posts_nothing`, `test_post_failure_unknown_outcome_and_failed_readback` (one each) | R4, R6 |
| `test_existing_steps_output_and_gh_call_sequence_unchanged`, `test_terminal_output_unchanged_when_precedent_ran` (golden call list, with and without the step) | R5, R2 |
| `test_precedent_writes_no_checkout_file`; the existing `test_scripts_hold_none_of_the_forbidden_commands` keeps passing | R6 |
| `test_complete_scan_or_unavailable`, `test_find_ranks_by_kind_and_path_words`, `test_two_matches_disagreeing_fill_no_flag`, `test_model_swap_summary_falls_back_then_found_by_kind` (write a model-swap entry whose `--what` names a model, assert the fallback sentence, then find it by kind and path words), `test_several_prs_one_precedent` | R7 |
| `test_named_precedent_like_926_skips_scan`, `test_derived_entry_for_note_less_closed_issue`, `test_zero_or_several_closing_prs_print_no_precedent` | R8 |
| `test_wave_1c_after_1b_and_waves_1a_1b_text_untouched` (substring checks plus the old pins), `test_overlap_ruling_names_chosen_precedent` | R9 |
| `test_flags_decision_table` (4 flag states x 3 modes), `test_route_flag_omitted_with_and_without_precedent` | R10 |
| `test_render_four_lines_surviving_paths_only_and_no_summary` | R11 |
| `test_spawns_counts_roles_and_separates_retries` | R12 |
| `test_claim_precedent_file_then_append_after_wave_4_is_idempotent` (order against criteria and estimate blocks) | R13 |
| `test_missing_symlink_unsafe_and_deleted_paths`, `test_zero_surviving_files_unusable`, `test_missing_merge_object_unavailable` | R14 |
| `test_instruction_like_text_never_reaches_artifacts` | R15 |
| `test_reverted_precedent_unusable` | R17 |
| `test_closeout_command_bullets_equal_skill_and_stay_100_lines` (existing, must still pass), `test_closeout_plugin_mirror_is_a_byte_copy_of_src`, the cross test | R19 |

Gate: `uv run pytest tests/skills/test_issue_precedent.py tests/skills/test_closeout_protocol.py tests/skills/test_issue_protocol.py tests/commands/test_closeout_command.py -v`, then `make lint`, `make sync-dev`, `make verify-sync`.

Measuring rule. Two layers that never stand in for each other:
- CI tests prove the counting rule, the route text and the flag decision table. They are never cited as meeting REQ-1456004. A log the session writes about itself is an instruction, not a record, so the counter reads the session transcript.
- Acceptance is one pair of real `/sc:issue --create` runs on one frozen description at standard depth with `--mode` and `--type` omitted, with and without "like 926", counted from the session transcripts. Pass: equal screen and judge counts, exactly one fewer non-judge call, no added validation call; attempts and retries are reported separately; failed or fallback runs do not establish the saving. `fetch_candidates.py` makes a live read and has no replay, so the pair is two back-to-back live runs and the report states the issue count of each. The 35.6 percent figure is a ceiling; token savings need token evidence.

## Risks
<!-- Source: Base (original, modified) - coverage, discovery and forgery risks rewritten to the merged rules -->
<!-- Source: Variant 3 Risks; invariant probe findings - merged per Changes #2, #7, #8, #16 -->

- Saving smaller than hoped: the judge (the second largest cost) is untouched by design; the real saving is unmeasured (UNVERIFIED). The acceptance pair in the Measuring rule makes it visible, and the criterion stays unmet if it fails.
- Coverage: an entry exists only when proof (e) holds. An issue a person closed with a pull request that says only `Refs #N`, or a pull request naming two issues, gets no entry; the step prints `PRECEDENT not_written why=<token>`, so the gap is visible and not silent.
- Discovery cost: a complete scan on every create and claim; a large repository may reach the 120-second limit and take the ordinary route, visible as `unavailable`.
- Forgery: a collaborator comment can carry a fake entry. Mitigation: association plus `perm_lookup`, full re-validation, safe-path rule, and nothing from an entry is ever an instruction. Residual: a collaborator can steer which files seed a body; the body is still reviewed by a person.
- Stale evidence: an old `--dir` could pass `verdict_load`; the freshness rule refuses it.
- More states to test in the writer (conflict, unknown POST result, failed read-back); the failure tokens are a closed set.
- Bash and Python validators drift: mitigated by the cross test.
- `closeout.md` line budget: no new bullet line is possible; the text is merged into an existing bullet (wording equal in skill and command).
- A stale precedent in a fast-moving area: `changed since` is a hint; workers still read the files.
- PR file lists capped at 100: `files_truncated` is recorded and shown as partial everywhere.
- `issue_criteria.py append` may expect its block last in `issue-summary.md` (UNVERIFIED); the precedent block is placed so the criteria hash check still passes.
- The acceptance run cannot run in CI, so REQ-1456004 can only be shown by a person running it.

## Owner decisions needed
<!-- Source: Variants 1, 2 and 3, Owner decisions - merged per Change #18 (resolves INV-013 in part) -->

Neither standing rule needs to change. Two things still need the owner's own words.

DECISION NEEDED: Should REQ-1456004 be amended to "a matching precedent removes the missing-flag chooser and the body gets the precedent's lists, measured from recorded Agent calls; every flagged issue is still screened and judged"?
Category: owner-only
Context: The criterion as written ("one worker instead of six, skips the related-issue judge") cannot be met with Rule 2 kept; a precedent says how to do the work, not whether an open duplicate exists, and repeats of a solved kind are where duplicates appear. Until the owner amends it, the criterion stays unmet (R18). If amended, the pull request uses `Refs`, not `Fixes`.
Options:
- amend: the owner edits the criterion as above; the plan follows this design and the judge stays. Saves one chooser spawn when a flag is omitted.
- exception: a named precedent skips Wave 1b only; `create.md`, `merge_related_issues.py` and the pins at `tests/skills/test_issue_protocol.py:2163-2201` change together, and a duplicate of an open issue can be posted.
Recommend: amend (Inference): it keeps duplicate protection and still delivers the file and test lists and the one-spawn saving.
Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1456/.dev/issues/1456/issue-summary.md

DECISION NEEDED: Is a second structured marked comment on every solved issue acceptable as a new kind of GitHub write that closeout's boundary bullets must name?
Category: owner-only
Context: The issue's out-of-scope line is "Changes to how issues are closed". This design does not change closing; it adds a separate marked comment after the close, which is the only writer that keeps Rule 1. It puts structured text on issues and adds one more comment per solved issue.
Options:
- accept: closeout's Will Do bullets name the comment; REQ-1456002 is met by the writer.
- refuse: the fallback is named precedents only (derived entries, R8) with no writer, and REQ-1456002 is dropped.
Recommend: accept (Inference): it is the only writer that keeps Rule 1 and covers merge-closed issues.
Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1456/.dev/brainstorms/20261222-issue-1456-solved-issue-registry/adversarial/adversarial/invariant-probe.md

## Assumptions
<!-- Source: Base (original, modified) - labels read replaced by issue type; derived-entry and several-PR assumptions added -->
<!-- Source: Variant 3 assumption; Variant 1 R2-A1 decision 6 - merged per Change #9 -->

- Closeout is the only writer, and a comment from a collaborator is an acceptable store (the fork is private; `CLAUDE.md` names `IronbellyOrg/IronClaude` as the user's private fork).
- `gh issue view --json issueType` works in the user's gh version (`create.md` line 130 already uses it), and `authorAssociation` from `--json comments` is available (VERIFIED: `scan_marker` already uses it).
- The closeout session can pick a good `kind` slug; a wrong slug only lowers the match rank.
- Claim runs from a checkout where `origin/<B>` exists after the lookup worker's `git fetch origin`; create uses `HEAD`.
- The Coder repository adopts the same two skills and has its own entries; if not, only half of the quoted cost is reachable.
- One entry per pull request is a partial view of an issue that took several; no text calls it the complete solution.
- No new command flag is added; "like 926" is read from the description text.

## Open items for the first step of the plan
<!-- Source: Base (original, modified) - every UNVERIFIED item of the merged text listed once with its settling check -->

| # | UNVERIFIED item | Check that settles it |
|---|---|---|
| O1 | The issue's token figures (775,166 in total) | Re-add the eleven run totals from the run records; if they are not kept, quote the figures as reported. |
| O2 | The Coder repository has its own closed precedent | Read-only list of its closed issues with merged pull requests. |
| O3 | Where gh caps a pull request's `files` list | Read `gh pr view --json files` on a pull request with more than 100 files; `files_truncated` stays recorded either way. |
| O4 | Issue 926 and pull request 947 exist as described and exactly one merged pull request closes 926 | Read-only `gh issue view 926` and its timeline; run the derived-entry path on it. |
| O5 | `issue_criteria.py append` expects its block last in `issue-summary.md`; the order of the precedent block, criteria block and estimate block of step 4b | Run `append` for the three blocks against the real scripts in both orders. |
| O6 | `evidence.md` carries a collection time for the freshness rule | Read the evidence template and the tests that pin it; if there is none, add one and update those tests. |
| O7 | How a revert is searched cheaply | Try the `Reverts <repo>#<P>` body search on a known revert; if too slow, use the warning path of R17. |
| O8 | A complete scan stays near 19 seconds (449 closed issues, one run) and the paging method never takes a full page as complete | Re-measure the real scan, count closed issues against the page limit; add a `since` cursor only above 60 seconds. |
| O9 | A new comment moves an issue's `updated_at` (needed only if a `since` cursor is ever added) | Post nothing; read `updated_at` before and after a closeout note on a test issue, or skip the cursor. |
| O10 | The session transcript holds one `subagent_type` per Agent call, including sub-session files, on a real `/sc:issue --create` run | Read the transcript of a real run and cut the counter fixture from it. |
| O11 | The real token saving | Only the acceptance pair with token evidence settles it; until then no saving is claimed. |
| O12 | The repository is limited to collaborators (owner setting of 2026-12-22), which the forgery mitigation leans on | Read the repository's interaction limit setting read-only. |
| O13 | The matching score and its threshold: R7 says `find` ranks by `kind` equality, changed-path words and the issue number and "prints `None` when none passes the threshold", but no value or formula is given, and a free request text has to be turned into a `kind` | The design step fixes the rule as constants in the reader: split the request into lower-case words, score an entry by the share of its kind-slug words and path-word set found in the request, set one close threshold and one tie rule (higher pull request number), and pin them with `test_find_ranks_by_kind_and_path_words` (found by the sc:adversarial invariant probe and the scoring of Variant 2, criterion CLR-1). |
