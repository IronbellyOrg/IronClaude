# Refactoring Plan: Merge into Base (Variant 2, sonnet:analyzer)

## Overview

- Base: Variant 2 (sonnet:analyzer), `variant-2-sonnet-analyzer.md`, selected in `base-selection.md` (0.945833, tiebreaker level 1: 14 of 30 points against 6).
- Incorporating strengths from: Variant 1 (opus:architect, `variant-1-opus-architect.md`) and Variant 3 (haiku:backend, `variant-3-haiku-backend.md`), and the four HIGH and nine MEDIUM findings of `invariant-probe.md`.
- Planned changes: 18 (14 from the debate, 4 resolutions of HIGH invariant findings).
- Risk level: Medium (the merged text touches the writer, the reader, create, claim and the closeout boundary bullets, but every change is additive to the base and stays inside the two standing rules).
- Debate evidence is cited as `R1-A<n>` (Round 1, advocate n), `R2-A<n>` (Round 2) and diff point ids.
- Standing rules kept by every change: closeout never commits, stages, pushes or writes a repository file; create screens and judges every flagged issue at every depth.
- Source facts re-checked by the orchestrator: the GitHub default branch is `integration`; `closeout.md` is pinned at 100 lines (`tests/commands/test_closeout_command.py:116`); `deny-names.txt` lists model names (`settle.sh` 226-235); `create.md` 49-54 (flag columns); `claim.md` 69 (summary written in Wave 4).

## Planned Changes

### Change 1: Writer also records merge-closed issues (from Variant 1)
- **Source**: Variant 1, Decisions "Who writes an entry, and when" and R4.
- **Target**: Base, Decisions "Who writes an entry, and when", and the paragraph "Known gap" (replace).
- **Rationale**: C-002, X-001, U-001: 95% (unanimous after Round 1; V2 and V3 conceded). `cmd_issue` returns `already_final how=already_closed` before any marker for a CLOSED issue (`settle.sh` 860-867), and the default branch is `integration`, so a `Fixes #N` merge closes the issue first (13 of the last 40 merged pull requests carry a closing reference, R1-A2).
- **Integration point**: Delete the "Known gap" paragraph and Owner decision 2 of the base. Step (d2) runs after the audit (d) and before terminal (e), is not an item, writes after `closed_now` and after `already_closed`, and its output line starts with the fixed word `PRECEDENT`, which step (e) and Wave 3 say is never passed to `terminal` or `check` (INV-010).
- **Risk**: Medium: a new step in a settled flow; mitigated by R5 (byte-identical ISSUE, TASK, CHECK, TERMINAL lines and `gh issue close` argv, with and without the step).

### Change 2: Eligibility proof (a) to (f) with stale-marker and freshness guards (merged V1 + V2 + V3)
- **Source**: Variant 1 R2-A1 section 4, Variant 2 R2-A2 section 4, Variant 3 R2-A3 section 4.
- **Target**: Base, R2 and Decisions "Who writes" (replace the done-marker-only gate).
- **Rationale**: C-003: all three adopted one rule in Round 2 (90%). INV-001 (MEDIUM): `verdict_load` checks identity and shape only (`settle.sh` 597-609), so freshness needs its own rule.
- **Integration point**: The step posts only when all hold, each read fresh by the step: (a) `--match` is not `differs`; (b) `mergedAt` set and a 40-hex `mergeCommit.oid`; (c) issue `CLOSED` with `stateReason` `COMPLETED`; (d) the issue is the run's own `ISSUE n=`; (e) either this run's done verdict passes `verdict_load`, or a done marker for this PR counts under `scan_marker` with no reopening at or after the marker (`settle.sh` 418-436); (f) the verdict belongs to this same PR. A historical marker never overrides a current not-done verdict. The `--dir` must hold an evidence file collected after the PR's `mergedAt`; a stale directory is refused with `not_written why=stale_evidence` (if `evidence.md` carries no collection time, the plan adds one and checks the tests that pin that file).
- **Risk**: Medium: touches evidence handling; rollback is removing the check, which leaves (a) to (f).

### Change 3: Named older issue without a note (from Variant 1)
- **Source**: Variant 1, Registry form "Older issues such as #926".
- **Target**: Base, Decisions "How create uses a precedent" and R8 (replace "prints `no precedent for #926`").
- **Rationale**: C-006, X-005, U-002: 95% unanimous. Issue 926 is CLOSED with 0 closeout markers (R1-A2), so only a derived entry makes REQ-1456003's own example work.
- **Integration point**: A named issue with no note gets a read-only derived entry when it is `CLOSED`/`COMPLETED` and exactly one merged pull request closes it (`closingIssuesReferences` or the timeline `cross-referenced` events, as `settle.sh evidence` does at 1037-1039). The entry is tagged `derived`, has no author test, leaves unproved routing values unknown and goes through the same path and state checks; nothing is posted. Zero or several merged closing pull requests print `no precedent for #N why=<token>`.
- **Risk**: Medium: UNVERIFIED for #926 itself until the plan's first step runs it read-only.

### Change 4: Entry schema with `mode`, `area`, test rule and deleted-file handling (merged V2 + V1 + V3)
- **Source**: Variant 2 Entry schema; Variant 1 fields `mode`, `area`; Variant 3 full identity and size cap.
- **Target**: Base, Entry schema (replace).
- **Rationale**: C-016: 85%. `--type` is the 11-value area enum (`commands/issue.md:42`), so without `area` the flag chooser can never be skipped (R2-A2 section 1). INV-007 (MEDIUM): `cmd_evidence` lists changed paths only (`settle.sh` 1087-1097), so a deleted file would be reported stale on every lookup.
- **Integration point**: JSON fields `v`, `repo`, `issue`, `pr`, 40-hex `merge_commit`, `base`, `kind`, `mode` (from the issue type: Bug gives `bug`, else `feature`), `area` (the 11 values), `files` and `tests` (at most 100 each), `files_truncated`, `deleted` (paths absent at the merge commit, kept out of `files` and `tests`), `summary` (at most 25 words), `closed_at`, `other_merged_prs` (integers only). `tests` is the subset of `files` matching `(^|/)(tests?|__tests__)/`, `(^|/)test_[^/]*$`, `_test\.[a-z]+$` or `\.(test|spec)\.[a-z]+$`. The whole comment is capped at 48 KiB and runs through the secret-like-text refusal.
- **Risk**: Low: additive; the reader refuses unknown keys.

### Change 5: Summary cannot name a model, matching cannot rest on it (resolves INV-004, HIGH)
- **Source**: Orchestrator check of `deny-names.txt` and `settle.sh` 226-235 (finding INV-004).
- **Target**: Base, Entry schema "summary" row and R7.
- **Rationale**: `text_refused` refuses `opus`, `sonnet`, `haiku` and other model names as whole words, and `SKILL.md` line 52 says the agent and the model are never named. A model-swap summary is therefore refused, and `write_done` already falls back to "<k> files changed." (`settle.sh` 773).
- **Integration point**: State that the summary is written with the same rule and the same fallback, never holds a model name, and is never an input to matching. Model swaps are found by `kind` (for example `model-swap`, which holds no denied word), by words of the changed file paths and by the issue number. Test: write a model-swap entry whose `--what` names a model, assert the fallback sentence, then find the entry by kind and file-path words.
- **Risk**: Low: uses the existing refusal and fallback.

### Change 6: Repeat safety and failure isolation (from Variant 3)
- **Source**: Variant 3, Decisions "Repeat-safe writes", "Failure handling"; R2-A3 section 5.
- **Target**: Base, Requirements R4 and R6 (extend).
- **Rationale**: C-015: 95% unanimous. `post_note` checks a marker only, and its failures go through the settlement output as `escalated` (`settle.sh` 714-730; R2-A3 section 3), so the step needs its own post and read-back.
- **Integration point**: Key (repo, issue, pr). An identical normalized payload gives `already_present`; a different trusted payload gives `conflict` and posts nothing; the whole payload is read back after posting; an unknown POST result is read again before any retry; every comment page is read before deciding absence. Every registry failure prints one `PRECEDENT not_written|failed why=<fixed token>` line, never changes the ISSUE, TASK or terminal result, never prints a raw payload. Tests for post failure, unknown outcome and failed read-back each.
- **Risk**: Medium: more states to test; the tokens are a closed set listed in `refs/settle.md`.

### Change 7: No cache, complete scan or `unavailable` (from Variants 2 and 3)
- **Source**: Variant 2 (no cache) and Variant 3 requirement 3.
- **Target**: Base, Registry form and "Discovery cost" risk (replace the `--max-pages 30` truncation).
- **Rationale**: C-004 (95%), C-005 (90%). R2-A2 measured 449 closed issues in a full scan of about 19 s (one run, UNVERIFIED as stable); V1 dropped its cache.
- **Integration point**: The reader scans every closed issue or returns `unavailable`, never `none` on a partial read. Limits: 30 seconds per request and 120 seconds in total including permission, merge, state and timeline checks. The plan's first step re-measures the scan; a `since` cursor is added behind the same interface only if a measured scan exceeds 60 seconds.
- **Risk**: Medium: a large repository may reach the limit and take the ordinary route; this is visible as `unavailable`.

### Change 8: Author trust (from Variants 1, 2 and 3 after Round 1)
- **Source**: Variant 3 Entry schema, Variant 1 R2-A1 decision 7.
- **Target**: Base, R3 (replace the association-only filter).
- **Rationale**: A-007 REJECT (unanimous, 95%): `scan_marker` requires association and `perm_lookup` (`settle.sh` 383-409, 352-378).
- **Integration point**: Association `OWNER`, `MEMBER` or `COLLABORATOR`, then `perm_lookup` with role `admin`, `maintain`, `write` or `triage`, cached once per login; a failed lookup gives `unavailable`. Also `repo` equals origin, the marker `pr=` equals the payload `pr`, the issue is `CLOSED`/`COMPLETED` now and the pull request is merged now. A reopen at or after the entry's proof invalidates it.
- **Risk**: Low.

### Change 9: One entry per pull request, several pull requests of one issue (resolves A-004)
- **Source**: Variant 1 R2-A1 decision 6, Variant 3 assumption.
- **Target**: Base, Assumptions and R7 (add).
- **Rationale**: A-004 QUALIFY (85%).
- **Integration point**: Closeout writes one entry per pull request it carried to a done proof; the reader returns all valid entries of a matching issue as one precedent with each file tagged by its pull request, and prints `precedent other PRs: #X (files not recorded)` for numbers in `other_merged_prs`. No text calls an entry the complete solution.
- **Risk**: Low.

### Change 10: Reverted precedent (resolves INV-002, MEDIUM)
- **Source**: Invariant probe INV-002.
- **Target**: Base, Stale check (add).
- **Rationale**: A precedent PR later reverted passes every state check.
- **Integration point**: The reader looks for a merged pull request whose body starts `Reverts <repo>#<P>`; a match makes the entry `unusable`. If the lookup cannot be made, the reader prints the `changed since` list as a warning when every surviving file changed after the merge. UNVERIFIED how a revert is searched cheaply; the plan's first step decides.
- **Risk**: Medium.

### Change 11: Stale check by `git ls-tree` mode plus local path (merged V2 + V3)
- **Source**: Variant 2 Stale check, Variant 3 requirement 6.
- **Target**: Base, Stale check (replace `git cat-file -e`).
- **Rationale**: C-007, X-006: 90% (all three changed position in Round 2).
- **Integration point**: A path is kept only if it passes the safe-path rule `^[A-Za-z0-9_][A-Za-z0-9._/-]{0,299}$` with no `..` segment, `git ls-tree <ref> -- <path>` shows mode `100644` or `100755` (never `120000`), and the local path and its parents are not symlinks and exist before a worker reads them. `<ref>` is `origin/<B>` in claim and `HEAD` in create; the `changed since` list from `git diff --name-only <merge_commit> <ref>` is kept as a hint. An entry with zero surviving files is `unusable`: no flag fill, no body lines, ordinary route (INV-009). A missing merge object prints `changed check: unavailable`, never "unchanged".
- **Risk**: Low.

### Change 12: Create flow, flag fill only (resolves INV-006, HIGH; from Variants 1 and 2)
- **Source**: Variant 2 Create use; Variant 1 R2-A1 decision 10 and evidence 6.
- **Target**: Base, "How create uses a precedent" (replace) and R10.
- **Rationale**: C-008 (90%), C-013 (95%): V1 dropped its skip of the validation worker, V3 dropped the combined worker and the agent edits. INV-006: at `create.md` 49-54 only the "a flag missing" column runs a chooser (`issue-worker-t2` at quick, `issue-worker-t1` at standard, `issue-worker-t1` with `/sc:analyze` at deep); "all flags given" runs a validation (standard) or a variant debate (deep).
- **Integration point**: Wave 1c (a script, after Wave 1b; Waves 1, 1a and 1b are not touched) writes `<D>/precedent.md`. When a flag is missing and a `named` or `kind` match has both `mode` and `area` known, the orchestrator writes `flags.md` itself with `Chosen from precedent #<M> (PR #<P>)` and spawns no chooser; flags filled this way are not "given" flags, so no validation or variant step runs on them, and flags the person passed keep their existing column. Two matches that disagree on `mode` or `area` fill no flag (INV-015). The saving is exactly one chooser spawn at every depth, and only when a flag was omitted.
- **Risk**: Medium: the count depends on branch selection; pinned by a route test (flag omitted with and without a precedent).

### Change 13: Named precedent in the judge corpus (resolves INV-011, MEDIUM)
- **Source**: Invariant probe INV-011.
- **Target**: Base, Create use (add).
- **Rationale**: The named closed issue is itself screened (`fetch_candidates.py` reads every issue, `create.md` line 22) and "A closed issue may be ruled Duplicate" (`create.md` 43), so a near-copy request may be ruled Overlap.
- **Integration point**: The judge is unchanged. When a ruling is shown to the person, the question names `#<M>` as the chosen precedent. Test a run where the named precedent is ruled Overlap.
- **Risk**: Low.

### Change 14: Create body appendix, four lines (resolves INV-013, HIGH, in part; from Variant 1)
- **Source**: Variant 1 R15 and `render`.
- **Target**: Base, Create use (replace the single `Precedent:` line).
- **Rationale**: REQ-1456004 asks the body to hold the precedent's file and test lists; a one-line appendix with the lists was unspecified in V2 (INV-013).
- **Integration point**: After the Wave 4 body worker returns, a script appends `Precedent:`, `Precedent files:` (kept files only), `Precedent tests:` (kept tests only) and `Precedent dropped:` (paths or `none`) to `## Fix approach`, the way the `Merge order:` line is appended (`create.md` line 88). The body worker's spawn prompt names `<D>/precedent.md` as data. A truncated list is labelled partial everywhere.
- **Risk**: Low.

### Change 15: Claim flow (resolves INV-014, HIGH; from Variant 2 with Variant 3 limits)
- **Source**: Variant 2 Claim use; invariant probe INV-014.
- **Target**: Base, "How claim uses a precedent" (replace).
- **Rationale**: C-009 (85%). `claim.md` line 69: the Wave 4 worker "always writes `<D>/issue-summary.md`", so a block written after Wave 1 would be overwritten and the workers would never see it.
- **Integration point**: After the Wave 1 lookup worker returns, a script writes `<D>/precedent.md`. The Wave 4 accuracy worker's spawn prompt names it as the starting set of files and tests and as data. After Wave 4, a script appends the marked block `<!-- sc:issue:precedent v1 -->` to `issue-summary.md`, replaced on a re-claim, placed so the criteria hash check of `issue_criteria.py append` and the estimate block of step 4b still pass; the plan's first step tests the order against the real scripts. A lookup failure is one warning, never a STOP.
- **Risk**: Medium: ordering against the criteria and estimate blocks.

### Change 16: Measuring the saving (resolves INV-013, HIGH, in part; merged)
- **Source**: Variant 3 Tests (real calls), Variant 1 and Variant 2 counters, R2-A2 evidence 2.
- **Target**: Base, Tests (replace `spawns.txt` written by the orchestrator) and Risks.
- **Rationale**: C-010, X-004: 90%. A log the session writes itself is an instruction, not a record (V1 A5); the session transcript holds one `subagent_type` per Agent call (R2-A2, checked, 18 lines in that session).
- **Integration point**: CI tests prove the counting rule, the route text and the flag decision table; they are never cited as meeting REQ-1456004. Acceptance is one pair of real `/sc:issue --create` runs on one frozen description at standard depth with `--mode` and `--type` omitted, with and without "like 926", counted from the session transcripts. Pass: equal screen and judge counts, exactly one fewer non-judge call, no added validation call; attempts and retries are reported separately; failed or fallback runs do not establish the saving. `fetch_candidates.py` makes a live read and has no replay, so the pair is two back-to-back live runs and the report states the issue count of each. The 35.6 percent figure is a ceiling; token savings need token evidence.
- **Risk**: Medium: the acceptance run cannot run in CI.

### Change 17: Placement, line budget, mirror and cross test (from Variants 2 and 3)
- **Source**: Variant 2 Files to change and Tests; Variant 3 Files to change.
- **Target**: Base, Files to change and Tests (extend).
- **Rationale**: X-002, C-011 (95%): `closeout.md` is exactly 100 lines. X-003 (95%): `PROVENANCE.md:75` replaced `python3` by `jq`, so the writer stays bash plus `jq` and the reader is Python in the issue skill (V3 conceded).
- **Integration point**: The closeout text is merged into an existing Will Do bullet in both `closeout.md` and `SKILL.md`; `settle.sh` header "Writes" names the new comment; `PROVENANCE.md` section 3.1 gains the step; the plugin copy of the closeout skill and `commands/closeout.md` are regenerated by `make build-plugin` (pinned by `test_closeout_plugin_mirror_is_a_byte_copy_of_src`); the cross test feeds a real `settle.sh` rendering into the reader. No agent file, no `commands/issue.md`, no related-issue script changes.
- **Risk**: Low.

### Change 18: Owner decisions and the unmet criterion (resolves INV-013, HIGH, in part; from Variants 1 and 2)
- **Source**: Variant 1 Owner decisions, Variant 2 Owner decisions, Variant 3 Owner decisions.
- **Target**: Base, Owner decisions needed (replace).
- **Rationale**: A-001 QUALIFY (90%), A-002; all three keep both rules and ask for the same amendment.
- **Integration point**: Two decisions, each with a `DECISION NEEDED:` block: (1) REQ-1456004 as written ("one worker instead of six, skips the related-issue judge") cannot be met with both rules kept; recommended amendment: "a matching precedent removes the missing-flag chooser and the body gets the precedent's lists, measured from recorded Agent calls; every flagged issue is still screened and judged"; the pull request then uses `Refs`, not `Fixes`. (2) A second structured marked comment on every solved issue is a new kind of GitHub write that closeout's boundary bullets must name; the fallback if refused is named precedents only (derived entries), with REQ-1456002 dropped.
- **Risk**: Medium: depends on the owner's answer; the design does not assume it.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-004 / C-005 | V1 cache outside the checkout with a `since` cursor | Rests on an UNVERIFIED assumption that a new comment moves `updated_at` (V1 A2); V1 dropped it in Round 2; measured full scan about 19 s (R2-A2) |
| C-018 | V1 `--precedent <number>` option in `commands/issue.md` | The phrase "like 926" meets REQ-1456003; V1 conceded; keeps `commands/issue.md` and its tests unchanged |
| C-008 | V1 skip of the Wave 2 validation or variant steps when the person's flags equal the precedent | Agreement with a precedent is not an independent check; V1 conceded |
| C-008 / C-013 | V3 combined flag-and-body worker and three agent-file edits | Saves the same one worker as the flag skip; widens scope beyond the issue's files; V3 conceded |
| C-014 | V1 kinds data file `data/precedent-kinds.json` | Writer would read a file of a skill the plugin does not ship, so every plugin entry gets `other`; V2 and V3 reject it, V1 kept it only in amended form (minority view, 65% for the free slug); thresholds become constants in the reader |
| X-003 | V3 Python parser inside the closeout skill, shared with `settle.sh` | Undoes the `jq` replacement of `python3` (`PROVENANCE.md:75`) and makes issue lookup depend on closeout being installed; V3 conceded |
| C-016 | V3 1000-file cap and verdict-file registry section | `cmd_evidence` lists at most 100 (`settle.sh` 1087-1096); a second parser for one optional field; V3 conceded |
| C-017 | V2 association-only author filter | Weaker than `scan_marker`; V2 conceded |
| C-002 | V2 "known gap" for merge-closed issues | Covers most solved issues on `integration`; V2 conceded (Change 1) |
| S-002 / S-004 | V1 prose bullets, V3 absolute paths | V2's table with a REQ column and repo-relative paths are kept |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | Closeout flow changes for settled issues | Remove step (d2); rule R5 keeps the other lines identical |
| 2 | Medium | Entry written from stale evidence | Drop the freshness check and keep (a) to (f) |
| 3 | Medium | Derived entry wrong for old issues | Refuse derivation; named issues without a note print `no precedent` |
| 4 | Low | Reader refuses entries | Revert to the base fields |
| 5 | Low | Model swaps unfindable | Match on kind and file-path words only |
| 6 | Medium | Duplicate or conflicting entries | Reader skips a conflicting key and reports it |
| 7 | Medium | Lookup slow on a large repository | `unavailable` takes the ordinary route |
| 8 | Low | Entries from untrusted authors | Reader refuses the entry |
| 9 | Low | Multi-PR issue under-described | Entries tagged by PR, other PRs listed by number |
| 10 | Medium | Reverted precedent offered | Warning with the changed-since list |
| 11 | Low | Stale path adopted | Drop the path, ordinary route |
| 12 | Medium | Saving zero (validation replaces chooser) | Route test fails; revert to no fill |
| 13 | Low | Question about own precedent | Wording only |
| 14 | Low | Body lacks lists | Append nothing, ordinary body |
| 15 | Medium | Summary overwritten or criteria hash fails | Append after Wave 4; revert to no block |
| 16 | Medium | No proof of the saving | Report counts honestly; criterion stays unmet |
| 17 | Low | Line pin or mirror test fails | Merge text into an existing bullet; rebuild the mirror |
| 18 | Medium | Owner refuses the extra comment | Fallback: named precedents only, REQ-1456002 dropped |

## Review Status

- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-22T21:05:00+00:00
