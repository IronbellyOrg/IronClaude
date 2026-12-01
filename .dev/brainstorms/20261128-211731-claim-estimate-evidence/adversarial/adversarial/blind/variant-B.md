# Specification: evidence-based claim estimate (#721), analyzer variant

What the refactored `/sc:issue --claim` estimate must do, as input to a later design step. Every count below was read on 2026-11-28 with read-only `gh` queries against `IronbellyOrg/IronClaude` and from this checkout (commit 44e877319). Quantiles use the nearest-rank rule (element floor((n-1)p) of the sorted list). Anything not checked is marked UNVERIFIED.

## Overview and non-goals

Today the Wave 4 worker writes one complexity word and one hours number from judgment, and Wave 5 turns them into the launch level. The refactor must place each claim in a distribution of our own completed issues, keep the worker's view only as an auditable per-piece breakdown, define complexity and "subsystem" once, keep the scout's guess from the estimator, and re-test the 16-hour line with data.

Non-goals: no live Jev call (#611, #602); no external benchmark standing in for our time (METR measures human time, research F5); no Monte Carlo (about 50 items per class needed, F2); no change to explicit `--pipeline` precedence; nothing built before Clay approves.

## Root causes

**RC1. No per-piece breakdown.** `templates/issue-summary.md:9` has one line, `- Effort estimate: <hours> hours`; `templates/claim-comment.md:10` and `templates/next-steps.md:14` repeat the single number. Workers improvise: #721's summary puts its breakdown in a free paragraph (`.dev/issues/721/issue-summary.md:29`), and #339's appends it after the number on the hours line itself, the line a script must read. Removed by FR-9 and FR-10.

**RC2. Anchoring on the scout's guess.** The scout writes a first complexity guess (`refs/claim.md:31`, `templates/scout-report.md:37`). The orchestrator routes on it (`refs/claim.md:56`). Both worker definitions name the routing condition in the job title ("when `scout.md` sizes the issue `complex`", or "`simple` or `medium`") and tell the worker to read `scout.md` (`agents/issue-worker-t1.md:21`, `agents/issue-worker-t2.md:21`). Hiding the guess line is therefore not enough: the tier-1 worker knows it was routed as complex. In the 24 local claims where both files parse, the summary's complexity equals the scout's in 23 (only #512 differs). That is consistent with anchoring, not proof. Removed by FR-15 and FR-16.

**RC3. "More than one subsystem" is undefined.** `refs/claim.md:72` makes it an `or` branch of Complex, so it overrides hours. Of the 24 completed claims labelled complex, 5 carry estimates of 16 hours or less (#390 10, #512 12, #571 3, #638 14, #826 12): a non-hours branch made them complex. Of 30 completed claims that also carry the create-time Complexity field, 8 disagree with the claim, and 7 of those 8 are rated higher at claim. #504 and #764 had the field Simple and the claim complex at 18 hours; they closed 4.3 and 1.8 wall-clock hours after the claim. Removed by FR-13 and FR-14.

**RC4. The 16-hour line picks the level.** `refs/claim.md:82`, pinned by `tests/skills/test_issue_protocol.py:908-915`. In the sample the hours clause never decided a level on its own: no simple or medium claim was estimated above 12 hours, because the rubric already maps "over 16 hours" to complex (`refs/claim.md:72`). For features, the complexity word decides, so moving the number alone would change nothing. Removed by FR-17 and FR-18.

**RC5 (contributing; found here, not in the seed). Hours are filled in from the label and have no time basis.** `refs/claim.md:74` says only "Effort is always recorded in hours". The 18 medium estimates take only the values 6, 8 and 12, and 10 of them are exactly 8. 28 of 51 completed claims estimated more hours than passed between claim comment and close (complex 14 of 24, medium 10 of 18, simple 4 of 9). If one agent works at a time between claim and close, active time cannot exceed that interval, so those 28 are over-estimates whatever idle threshold is chosen. Removed by FR-4 and FR-11.

## Evidence dataset requirements

What exists:

| Source | What was found | Use |
|---|---|---|
| Closed issues | 191 (109 completed, 81 not planned, 1 duplicate); 64 with an issue type | population |
| Claim comments (`<!-- sc:issue:claim -->`) | 87 issues, all with a parseable hours value; first on 2026-11-04; 51 closed as completed (24 complex, 18 medium, 9 simple) | estimate at claim, clock start |
| Create-time Complexity field | 73 closed issues, 46 of them completed | class key independent of the claim |
| Merged pull requests | 567 since 2026-01-27; 47 carry a closing-issue reference | clock end, size |
| Session transcripts on this host | 130, oldest modified 2026-11-16; 29 of the 51 were claimed on or after that date | active time (attribution to an issue UNVERIFIED) |
| `.dev/issues/*/issue-summary.md` here | 25, local to this checkout | cross-check only |
| Orca `worker_done`, project board, other IronbellyOrg repositories | not checked | UNVERIFIED |

Claim-to-close wall clock is an upper bound under assumptions, not effort: complex median 16.2 h (p25 8.7, p75 43.8, max 373.1, n 24); medium 8.0 h (3.9, 13.6, n 18); simple 2.0 h (0.6, 10.5, n 9). Close can lag the work: #346 and #394 closed two seconds apart, ten days after their claims.

**Clock start.** The claim comment's `createdAt`. With no claim comment, the first commit on the linked pull request's branch, flagged `start=first-commit`; otherwise the issue is excluded. A re-claim edits the comment in place (`refs/claim.md:93`), so the hours text belongs to the last edit while `createdAt` belongs to the first claim: record `updatedAt` and flag any difference.

**Clock end.** Both ends are recorded and reported: the merge of the last linked pull request merged before close, and the issue's `closedAt`. The pull request's opening is recorded as a milestone.

**Active time.** Built from transcript events attributed to the issue. Each gap g between consecutive events counts as min(g, T). T is frozen before measuring, and results are reported at T = 5, 15 and 30 minutes (research F9). Parallel sessions report both summed agent-hours and the union of active intervals.

**Thin evidence.** A class with n < 10 prints `thin evidence (n=<n>)` in place of quantiles. On claim-era data the simple class (n 9) is already thin.

## Estimate method

The method uses two views and never averages them (research F1).

1. **Inside view.** The worker lists pieces. Each piece has a subsystem id (FR-13), a kind (`code`, `test`, `docs`, `research`, `review`), hours and one line of description. The total is the sum of the pieces.
2. **Outside view.** The class quantiles from a shipped table: class key (decision D3), median, p25 to p75, n, thin flag, T and snapshot date.

Format, kept below the existing line so the Wave 5 step 3 reader and its test pins still work:

```
- Effort estimate: <number> hours
- Effort pieces:
  - piece: <subsystem id> | <kind> | <number> hours | <one line>
- Reference class: <key> | median <h> | p25-p75 <h>-<h> | n=<n> | T=<minutes> | snapshot <date>
```

The number on the effort line comes from a rule the back-test picks (FR-21). Rule E-A uses the inside-view total. Rule E-B uses the class median when n ≥ 10, else the inside-view total. When the inside total lies outside the class p25 to p75, one `Estimate divergence:` line names both numbers.

## Complexity and "subsystem" definition

**Subsystem.** One entry in a single registry that maps path prefixes to names. A source path, its test file, its sync copy, its plugin mirror and any doc that restates it all map to the source's entry. "More than one subsystem" means the predicted changed paths map to two or more entries, so one folder always maps to one entry.

**Complexity.** Defined once, in one file that `claim.md`, `create.md`, both workers and #923 refer to. Recommendation (decision D5): make complexity purely structural (subsystem count, security path, data migration) and remove its hours clauses, so complexity and hours stop restating each other (RC4, RC5). `refs/create.md:36` maps depth straight to Complexity. It either points to the same definition or is relabelled as documentation depth (decision D11).

## Anchoring removal

- The estimator reads facts only: the issue text, merged pull requests, changed files and commits. The scout's "First guesses" block is moved out of any file the estimator reads.
- No text the estimator sees states or implies the routing outcome. The job titles drop the "when `scout.md` sizes" clause, and the tier-2 fallback note is added by the orchestrator after the worker returns.
- The guess may stay for tier routing, in the orchestrator only (decision D7).
- One anchor remains: complex create-mode bodies carry their own `Effort Estimate (hours)` (`templates/issue-feature-complex.md:66`). Whether to mask it is decision D8, and the back-test measures its effect.

## Launch rule and the 16-hour line

- The level is computed in one named place in `claim.md` that #773 calls. Its text is edited after #772 defines Full. Merge order: #774, then #721, then #773 and #891 (owner decisions).
- Inputs: type, structural complexity and the effort number. An unreadable input gives `worktree`, and an explicit value still wins.
- Before any change, the back-test reports both sides of 16 hours for features: a two-by-two table of estimated side against measured side (active time at the primary T) per arm, and the list of features whose estimate and actual fall on different sides.
- A probability form ("`worktree` when the class share above the line exceeds p") is a candidate only where n ≥ 10.
- The line moves only when the pre-fixed acceptance rule says so; its 7 restating files (16 occurrences of "16 hours" or "over 16") and the test pins change in one pull request.

## Back-test design

- **Frozen sample.** Completed issues with a claim comment, closed before a cutoff date named in a pre-registration file. The issue list, the raw `gh` JSON, the query text and its SHA-256 hash are committed before any estimate is computed. Exclusion rules are written in advance, and every excluded issue is listed with its reason.
- **Leakage.** Re-estimating a past issue runs on a checkout of `origin/integration` at claim time, with the issue body as of claim time (edit history through GraphQL). Class tables are computed leave-one-out.
- **Arms.** (0) the recorded claim estimate; (1) E-A; (2) E-B; (3) the class median alone.
- **Measures**, per arm, per class and at each T: median |log2(estimate/actual)|; share within a factor of 2 and of 4; median signed log2 (bias); coverage of the stated p25 to p75 range (nominal 50 percent); agreement of each feature's launch level with the level computed from its actual time; and the share of estimates above claim-to-close wall clock (run on all 51 issues, needs no transcripts).
- **Idle-threshold sensitivity.** Every measure at T = 5, 15 and 30 minutes. A decision that flips between thresholds is reported as `threshold-sensitive`, and the launch rule does not change.
- **Acceptance**, fixed before the first run. An arm is adopted only if, at the primary T: its median |log2| error beats arm 0 by at least margin M (Clay sets M); its bias is closer to zero than arm 0's; and its launch agreement is no lower than arm 0's. If no arm passes, the breakdown and the class line ship, but the launch rule stays.

## Requirements

- **FR-1** The dataset holds one row per completed issue in the named repositories, with: number, issue type, create-time Complexity, claim complexity and hours, comment `createdAt` and `updatedAt`, linked pull requests (opened, merged, changed files, subsystem count), `closedAt`, active time at each T, and a source and flag for every value.
- **FR-2** Every row names the start rule and end it used.
- **FR-3** T is pre-registered before any active time is computed; results exist at 5, 15 and 30 minutes.
- **FR-4** Every row whose estimate exceeds claim-to-close wall clock is flagged. Rows that break the single-agent, pre-claim or re-claim assumptions are flagged rather than dropped.
- **FR-5** The snapshot is reproducible: the query text, the raw JSON and its hash are stored, and rebuilding from them yields byte-identical class tables.
- **FR-6** Every class figure prints with its n. A class with n < 10 prints `thin evidence (n=<n>)` and no quantiles.
- **FR-7** The proposal names the thin classes, how many issues each source can reach, and every UNVERIFIED source.
- **FR-8** Nothing under `src/` changes before Clay approves the dataset and proposal in writing.
- **FR-9** `issue-summary.md` carries the `Effort pieces:` list. Each piece matches `piece: <id> \| <kind> \| <number> hours \| <text>`.
- **FR-10** The effort line matches `^- Effort estimate: [0-9]+(\.[0-9]+)? hours$`, with nothing after `hours`. Under E-A it equals the sum of the pieces.
- **FR-11** The rubric states that hours mean active working time at the frozen T.
- **FR-12** The class table ships inside the skill folder and is read by its installed path, never by a source-checkout `src/` path.
- **FR-13** A single subsystem registry exists. A test proves that a path list from one folder yields one subsystem, and that a source, its test, its mirror and its restating doc yield one.
- **FR-14** Complexity is defined in one file. `claim.md`, `create.md`, both workers and #923's engine refer to it and restate no rule.
- **FR-15** No file the estimator reads contains the scout's complexity guess. A test greps the worker definitions and the files they are told to read.
- **FR-16** Neither worker definition, nor any spawn prompt sent to it, states or implies the tier routing condition.
- **FR-17** The launch level is computed in one named place, edited only after #772 merges, and keeps the unreadable-input rule and explicit precedence.
- **FR-18** The both-sides table at 16 hours exists for every arm before any edit to the line.
- **FR-19** Sample, exclusions and acceptance rule (with M) are committed before any estimate exists; a later edit invalidates the run.
- **FR-20** Re-estimation uses the claim-time commit and issue text; class tables are leave-one-out.
- **FR-21** Only an arm that passes the acceptance rule is adopted; when none passes, the launch rule is unchanged.
- **FR-22** The 7 files that restate the launch rule and the pinned tests change in the same pull request as the rule.

## Risks, failure modes and open decisions for the owner (Clay)

Risks:

- **Circular classes.** A class keyed on the old claim label inherits its upward bias (RC3, RC5).
- **Small, young sample.** Claim history spans 24 days (2026-11-04 to 2026-11-28) while the process itself changed.
- **Thin active-time coverage.** Transcripts here start 2026-11-16; other hosts and older work may have none; issue attribution is UNVERIFIED.
- **Parallel agents** can push agent-hours above wall clock, voiding the upper-bound test for that row.
- **Feedback.** Once the table drives the level, plan-only launches stretch elapsed time; only active time is immune.
- **File conflicts** on the shared files with #774, #899, #572, #773, #918, #923 and #930 (#930 must not parse the hours line; #918 keeps `Stage:` and `Level:`).

Open decisions:

- **D1** primary T; **D2** primary end (merge or close); **D3** class key (claim complexity, create-time field, subsystem count, type).
- **D4** E-A or E-B fixed in advance, or left to the back-test; **D5** complexity without hours clauses; **D6** owner of the definition (#721, #923, shared file).
- **D7** scout guess kept for tier routing; **D8** mask the issue body's own hours; **D9** margin M.
- **D10** 16-hour line stays, moves or becomes a probability (after #772); **D11** `create.md` depth rule.
- **D12** a later, audited Jev yes-or-no question ("more than one subsystem?") under a #611 grant; **D13** other IronbellyOrg repositories in scope (none queried).
