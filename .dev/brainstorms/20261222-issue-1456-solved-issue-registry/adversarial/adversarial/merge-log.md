# Merge Log: issue 1456 solved-issue registry

## Metadata

- Base: Variant 2 (sonnet:analyzer), `/home/coder/workspaces/worktrees/IronClaude/issue-1456/.dev/brainstorms/20261222-issue-1456-solved-issue-registry/adversarial/adversarial/variant-2-sonnet-analyzer.md` (191 lines).
- Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1456/.dev/brainstorms/20261222-issue-1456-solved-issue-registry/adversarial/adversarial/refactor-plan.md` (18 changes, auto-approved).
- Executor: merge-executor.
- Merged output: `/home/coder/workspaces/worktrees/IronClaude/issue-1456/.dev/brainstorms/20261222-issue-1456-solved-issue-registry/adversarial/merged-output.md` (318 lines, limit about 350).
- Changes applied: 18 of 18 (0 failed, 0 skipped).
- Status: complete.
- Timestamp: 2026-12-22.
- Read-only fact checks made against the repository: `closeout.md` has 100 lines and the pin is at `tests/commands/test_closeout_command.py:112-116`; `commands/issue.md:42` lists the 11 `--type` values; `create.md` 49-54 holds the flag columns; `claim.md:69` says the Wave 4 worker always writes `issue-summary.md`; `settle.sh` 860-867 returns `already_final how=already_closed`. No collection time in `evidence.md` could be found by a search of `settle.sh`, so it stays an open item (O6).

## Changes Applied

| # | Status | Before and after (one line) | Provenance tag used | Validation |
|---|---|---|---|---|
| 1 | applied | Before: "Known gap" says merge-closed issues get no entry, owner decision 2 asks about it. After: step (d2) writes after `closed_now` and `already_closed`, `PRECEDENT` first word never passed to `terminal` or `check`; gap paragraph and owner decision 2 deleted; coverage risk reworded to "no proof, no entry, visible as `not_written`". | Variant 1 (opus:architect), Section Decisions "Who writes an entry, and when" - merged per Change #1 | Decision text, R2, R5 and Risks agree; `integration` default branch stated in Root cause. |
| 2 | applied | Before: gate is the done marker only. After: proof (a) to (f), historical marker never overrides a not-done verdict, `--dir` evidence must be newer than `mergedAt`, refusal `stale_evidence`; `--verdict` and `--dir` added to the command. | Variants 1, 2 and 3, Round 2 section 4 eligibility rule - merged per Change #2 (freshness rule resolves INV-001) | R2 restates (a) to (f) and the stale token; O6 lists the unverified evidence time. |
| 3 | applied | Before: a named issue without a note prints `no precedent for #926`. After: a read-only derived entry when `CLOSED`/`COMPLETED` with exactly one merged closing PR, tagged `derived`; otherwise `no precedent for #N why=<token>`. | Variant 1 (opus:architect), Registry form "Older issues such as #926" - merged per Change #3 | R8 and the test row cover it; O4 settles #926. |
| 4 | applied | Before: 10 fields. After: adds `mode`, `area`, `deleted`, `other_merged_prs`, the test-path rule, the 100-file cap, the 48 KiB cap with secret-text refusal. | Variant 2 Entry schema; Variant 1 fields mode and area; Variant 3 identity and size cap - merged per Change #4 (deleted-file handling resolves INV-007) | R1, R14 and tests use the same field names. |
| 5 | applied | Before: summary row says "already screened by `text_refused`" and R7 ranks by summary words. After: summary uses the same rule and fallback sentence, never holds a model name, is never a matching input; model swaps found by `kind`, path words and issue number. | Orchestrator check of deny-names.txt and settle.sh 226-235 - merged per Change #5 (resolves INV-004) | R7 and its test (`test_model_swap_summary_falls_back_then_found_by_kind`) match; deny-names fact stated in Root cause. |
| 6 | applied | Before: R4 and R6 have a single post and a failed token. After: key (repo, issue, pr), `already_present`, `conflict`, full read-back, unknown POST re-read, every page read, one fixed-token `PRECEDENT` line, no raw payload. | Variant 3 (haiku:backend), Decisions "Repeat-safe writes" and "Failure handling" - merged per Change #6 | R4, R6 and the three failure tests are listed; tokens named as a closed set in `refs/settle.md`. |
| 7 | applied | Before: `--max-pages 30` with `scan: truncated`. After: complete scan or `unavailable`, 30 s per request and 120 s total, no cache, `since` cursor only above 60 s measured. | Variants 2 and 3 (no cache, complete scan) - merged per Change #7 | R7, Registry form and Risks agree; O8 re-measures the 19 s figure. |
| 8 | applied | Before: association-only filter. After: association, then `perm_lookup` roles, repo equals origin, marker `pr=` equals payload `pr`, issue and PR state now, reopen invalidates. | Variant 3 Entry schema; Variant 1 R2-A1 decision 7 - merged per Change #8 | R3 and Author trust agree; forgery risk reworded. |
| 9 | applied | Before: no rule for several pull requests. After: one entry per PR, reader returns all valid entries of an issue as one precedent tagged by PR, prints `precedent other PRs: #X (files not recorded)`. | Variant 1 R2-A1 decision 6; Variant 3 assumption - merged per Change #9 | Decision section, R7 and Assumptions agree. |
| 10 | applied | Before: no revert check. After: a merged PR whose body starts `Reverts <repo>#<P>` makes the entry `unusable`; fallback prints the `changed since` list. | Invariant probe INV-002 - merged per Change #10 | R17 and test row added; O7 lists the unverified search. |
| 11 | applied | Before: `git cat-file -e`. After: safe-path rule, `git ls-tree` mode 100644 or 100755, local symlink and existence test, `<ref>` is `origin/<B>` or `HEAD`, zero surviving files is `unusable`, missing merge object is `unavailable`. | Variants 2 and 3, Stale check - merged per Change #11 (zero surviving files resolves INV-009) | R14 and its three tests match. |
| 12 | applied | Before: Wave 2 skip with the standard validation still running. After: Wave 1c script, orchestrator writes `flags.md`, no chooser spawn, filled flags are not "given" flags, disagreeing matches fill no flag, saving is exactly one spawn. | Variant 2 Create use; Variant 1 R2-A1 decision 10 - merged per Change #12 (resolves INV-006) | R10 and the route test pin it; `create.md` 49-54 read-only check done. |
| 13 | applied | Before: nothing on the named precedent in the judge corpus. After: judge unchanged, the shown ruling question names `#<M>`. | Invariant probe INV-011 - merged per Change #13 | R9 and `test_overlap_ruling_names_chosen_precedent`. |
| 14 | applied | Before: one `Precedent:` line. After: four lines (`Precedent:`, files, tests, dropped) appended like `Merge order:`, body worker prompt names `precedent.md` as data, truncated list labelled partial. | Variant 1 (opus:architect), R15 and `render` - merged per Change #14 (resolves INV-013 in part) | R11 and the render test match; summary text excluded. |
| 15 | applied | Before: block seeded into `issue-summary.md` in Wave 4 by the orchestrator before the worker. After: `precedent.md` after Wave 1, named to the Wave 4 accuracy worker, marked block appended after Wave 4. | Variant 2 Claim use; invariant probe INV-014 - merged per Change #15 | R13 and the order test; `claim.md:69` read-only check done; O5 lists the block order. |
| 16 | applied | Before: `spawns.txt` written by the orchestrator. After: counter reads session transcripts; CI proves the counting rule only; acceptance is one pair of live runs with the pass rule. | Variant 3 Tests; Variants 1 and 2 counters - merged per Change #16 (resolves INV-013 in part) | R12, the Measuring rule and Risks agree; O10 and O11 list what is unmeasured. |
| 17 | applied | Before: files list without PROVENANCE, mirror or cross test. After: text merged into an existing bullet in both files, `settle.sh` header Writes line, `PROVENANCE.md` section 3.1, `make build-plugin` mirror, cross test, no agent or `commands/issue.md` change. | Variant 2 Files to change; Variant 3 Files to change - merged per Change #17 | R19 and Files to change agree; `closeout.md` is 100 lines (checked). |
| 18 | applied | Before: two options-style owner decisions. After: two `DECISION NEEDED:` blocks (amend REQ-1456004; accept the second comment) with Category, Context, Options, Recommend, Evidence; R18 states the criterion is not met as written without amendment. | Variants 1, 2 and 3, Owner decisions - merged per Change #18 (resolves INV-013 in part) | Two blocks present, `Refs` not `Fixes` stated; fallback and REQ-1456002 drop stated. |

Other edits, not plan changes: the Summary design list was renumbered from five to six lines to carry the merged decisions; every UNVERIFIED item was gathered into one table (Open items, O1 to O12); the base Risk "Coverage" and "Forgery" bullets were reworded only as far as Changes 1 and 8 required; glosses were added on first use for internal names.

## Post-Merge Validation

### Structural Integrity

- Heading levels: one H1, then H2 sections (Summary, Root cause and evidence, Decisions, Entry schema, Files to change, Requirements, Tests, Risks, Owner decisions needed, Assumptions, Open items for the first step of the plan), H3 only under Decisions. No gaps in levels, no orphan subsection.
- Required sections present: all of the lead's list. The eight named decisions are H3 under Decisions, plus the H3 "The two rules".
- Frontmatter has `title`, `issue: 1456`, `status: merged requirements`, `base: sonnet:analyzer`, `date: 2026-12-22`; the three header comments follow it; every section has at least one `Source` tag (Requirements, Tests, Risks, Assumptions and Open items carry combined or base-modified tags).
- Style checks: no em dash or en dash (grep, 0 hits); line count 318; both required statements present (default branch `integration`, `closeout.md` pinned at 100 lines).

### Internal References

| Kind | Total | Resolved | Broken |
|---|---|---|---|
| `R<n>` mentions in prose (49 mentions minus 19 row labels) | 30 | 30 | 0 |
| `Change #<n>` numbers in provenance tags (21 comment lines, 35 numbers) | 35 | 35 | 0 |
| `INV-` ids in provenance tags | 10 | 10 | 0 |
| Section references (Open items x3, Measuring rule x2, Owner decisions needed x2, Entry schema, Who writes an entry, Tests) | 10 | 10 | 0 |
| Total | 85 | 85 | 0 |

`R1` to `R19` all exist in the table; `Change #1` to `#18` all exist in the plan; each INV id exists in `invariant-probe.md`; each section name matches a heading or a labelled paragraph ("Measuring rule" is a labelled paragraph under Tests).

### Contradiction Re-Scan

First checks, no new contradiction found:
1. Rule 1 (closeout never commits, stages, pushes or writes a repository file): stated in Summary, Decisions "Who writes an entry" (no repository file, no `git` write), R6, the two rules section and Owner decision 2. All say the step only posts a comment.
2. Rule 2 (create screens and judges every flagged issue at every depth): stated in Summary, Wave 1c text ("changes none of them"), R9, R18 and Owner decision 1. The only place that changes it is the rejected option "exception".
3. The 100-line pin: Root cause pins, Files to change (`closeout.md` same bullet text, no new line), R19 and Risks all say exactly 100 lines; verified read-only.

Other checks: Summary design line 6 and R18 agree on REQ-1456004 as unmet without amendment; R10 and the Create use text agree that a filled flag runs no validation; R7 (matching by kind and path words) agrees with the schema summary rule; the Coverage risk no longer says merge-closed issues are missed. Observation, not a contradiction: the output style says an asking file holds one ask block, while the lead's instruction and the plan require two `DECISION NEEDED:` blocks, so the file has two and no `ask_format: 1` frontmatter line was added (the lead's frontmatter list was followed).

## Summary

- Planned: 18.
- Applied: 18.
- Failed: 0.
- Skipped: 0.
- Open for the next step: 12 items (O1 to O12 in the merged file), two owner decisions (REQ-1456004 amendment; second marked comment).

## Orchestrator note after the merge

- One addition was made by the orchestrator to `../merged-output.md` after reading it: open item O13 (the matching score and its threshold are not defined; found by scoring criterion CLR-1 of Variant 2 and not repaired by any plan change). No other text was edited.
- Reading check by the orchestrator: all 18 planned changes are present; REQ-1456004 is shown as unmet without the owner's amendment (R18, Owner decision 1); the two standing rules and the 100-line pin are stated in Summary, Root cause, Files to change and R19; no em or en dash.
- Return contract: `return-contract.yaml` in this folder (status partial because INV-013 stays open for the owner).
