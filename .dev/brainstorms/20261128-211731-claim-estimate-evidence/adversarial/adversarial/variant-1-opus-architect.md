# Specification: evidence-based claim estimate (#721)

- Status: draft for the design step (variant 1, architecture lens: maintainability and extension points). Clay approves the evidence and the proposal before anything is built.
- Sources: `seed-brief.md`, `enrichment/codebase-context.md`, `enrichment/research-deep.md`, `.dev/issues/721/`, `.dev/iterations/iteration-3/stories/721.md`.
- Paths without a prefix are relative to the `sc-issue-protocol` skill folder of the package source tree; `agents/`, `commands/`, `core/` are package source folders. Line numbers read at commit 44e877319. F1 to F9 are the findings of `research-deep.md`.

## 1. Overview and non-goals

`/sc:issue --claim` writes complexity and hours as a model's guess. Four causes: one hours number with no breakdown (`templates/issue-summary.md:9`); the estimator sees the scout's first guess (`refs/claim.md:31`, `:56`; `agents/issue-worker-t1.md:21` says its job runs "when `scout.md` sizes the issue `complex`"); "more than one subsystem" is undefined (`refs/claim.md:72`); that word or the 16-hour line picks the launch level (`refs/claim.md:82`).

The target has five parts with one-way data flow, so each changes without touching the others:

| Part | Role | Changes when |
|---|---|---|
| P1 Evidence dataset | one record per closed issue, built by source adapters | a time source is added or fixed |
| P2 Reference table | per-class distributions derived from P1, versioned, shipped with the skill | the dataset is rebuilt |
| P3 Definitions block | complexity, "subsystem", time basis, thin-evidence floor, class keys | Clay and #923 agree a change |
| P4 Estimate step | Wave 4: worker writes facts and a breakdown; a deterministic lookup reads P2 and P3 | the method changes |
| P5 Launch level rule | one named place in `refs/claim.md`, read by Wave 5 and #773 | #772 settles what Full means |

Non-goals: building before Clay agrees; any live Jev call; a calibrated-probability model (F7) or Monte Carlo (F2), which our sample cannot support; changing "an explicit value always wins" or "every bug gets `full`"; changing which model serves each tier; choosing a new cutoff value here.

## 2. Evidence dataset requirements

Population: closed issues of the IronbellyOrg repositories. Counted so far for one repository only: 191 closed (109 completed, 81 not planned, 1 duplicate); types 45 Feature, 13 Bug, 3 Task, 3 Test, 127 none. Complexity field fill and the other repositories: UNVERIFIED.

Record fields: repository, number, type, Complexity field and claim-summary complexity (kept apart), size facts (changed files, subsystems per P3), claim-time estimate, claimant kind (person, Orca worker, watcher), clock events, active hours per threshold, sources used, exclusion reason.

Clocks (research F8; never mixed): lead time starts at issue creation; cycle time starts at the earliest of, in precedence order, the claim comment with `<!-- sc:issue:claim -->`, the watcher `claimed` event, the first Orca worker event, the first transcript event of a session in the issue's worktree. End: merge of the last pull request linked to the issue before its final close; close time and pull-request-opened time are recorded beside it. No merged pull request means excluded with a reason, never dropped silently.

Active time: from event streams. A gap counts in full up to the idle threshold and the excess is idle (the design cited in F9). Overlapping sessions of one issue (parallel subagents, two terminals) count once, as the union of intervals. The gap rule and the thresholds are frozen in the dataset header before any row is computed; results are reported at every threshold.

Each source is an adapter emitting the same interval record; aggregation never branches on source.

| Source | Gives | Status |
|---|---|---|
| Issue and pull request timestamps | lead clock, end events | reachable |
| Claim comments, `.dev/issues/<N>/issue-summary.md` | claim time, claim-time estimate | 24 past summaries in this checkout; other checkouts UNVERIFIED |
| Session transcripts (two parsers under `.dev/tasks/done/`) | active time | retention UNVERIFIED |
| Orca `worker_done` heartbeats | active time | history depth UNVERIFIED |
| Watcher audit (`approved_at`, `launched`, `claimed`) | watcher-claim start | history depth UNVERIFIED |
| PR monitor log, plan `progress.md` | phase times | partial by construction |

Thin evidence: the floor is one named constant in P3; the research says under about 10 items gives an order of magnitude at most, and Clay confirms the value. A class below the floor shows `thin evidence` and no quantiles; the report names every thin class and each source's coverage count.

## 3. Estimate method

The estimate places the issue in a reference class and reports that class's measured distribution (outside view, F1). The worker's reasoning survives only as an auditable breakdown, compared with the class, never averaged with it.

1. The worker writes a facts block (expected paths, their subsystems, security and data-migration flags) and the per-piece breakdown, before any class figure is in front of it.
2. A deterministic lookup script, beside the existing `scripts/origin_repo.py` and `scripts/orca_worktree.py`, computes the complexity word from the facts and P3. It picks the most specific class key in P2 whose n reaches the floor, falling back to coarser keys (type plus complexity, then complexity alone).
3. Headline hours are the class p50 at the primary threshold. With no key at the floor, the headline is the breakdown total and the basis says `thin evidence`.
4. A breakdown total outside the class range adds one `Estimate check:` line; the gap is a signal to investigate.

The header keeps its keys and gains one line; the breakdown is its own section, so readers that go by key (#776, #898, #899) are undisturbed:

```text
- Effort estimate: <number> hours
- Estimate basis: reference class <key> (n=<n>, p50 <h>, range <low>-<high> h, snapshot <date>)
## Effort breakdown
- <piece>: <number> hours
- Total: <number> hours
```

No Python code parses the hours line today (grep over `*.py`); its readers are the Wave 5 step 3 text and the token pins at `tests/skills/test_issue_protocol.py:903`. FR-8 keeps the contract.

## 4. Complexity and "subsystem" definition

One definitions block, the only place these words are defined. It sits in its own reference file (proposed `refs/estimate.md`) that the rubric heading of `refs/claim.md` (lines 66-74) points to, because the estimator must read the definitions without reading the Wave 4 routing text (`refs/claim.md:56`), which reveals the scout's guess (D-11). Per the story, the rubric owner reads #923's factor list first; if #923 has none, #721 defines and #923 adopts. #921 does not edit it.

Subsystem: an entry of a per-repository map of path prefixes to names. A change's subsystem count is the number of distinct names among its paths. A source file's own tests and docs carry the same name. An unmapped path counts as `unmapped:<top-level folder>` and is listed. A repository with no map uses the fallback in D-3. Under any map, the one-folder change that started this issue counts as one.

Complexity comes from facts, not hours: subsystem count plus the security and data-migration flags. The hour bands leave the definition (D-1), which breaks the circle "hours pick the class, the class picks the hours".

All five consumers read the one word: Wave 4 tier routing, the next-step tier line (`refs/tiers.md:58`), the default chain row (`refs/chains.md:9`), the `spec-route` line (`refs/claim.md:61`) and the launch rule. Create mode's depth-to-Complexity map (`refs/create.md:36`) is a second definition (D-4).

## 5. Anchoring removal

| Estimator may read | Estimator may not read |
|---|---|
| issue body and comments; scout facts (merged pull requests, commits, changed files); code; P2; P3 | the scout `First guesses` block (`templates/scout-report.md:35-38`); the routing reason in its job text; the template comment "handled a complex claim" (`templates/issue-summary.md:3`); the issue's own Complexity field and body effort lines (D-5) |

The mechanism is structural, not an instruction to ignore: guesses move to a routing file that only the orchestrator reads and no worker definition names. Tier routing keeps the guess; the T1 to T2 fallback is unchanged. Whether a worker sees its own frontmatter `description` (t1's says "complex claims") is UNVERIFIED. The anchoring evidence is on humans (F3), so the back-test reports whether removal changed anything.

## 6. Launch rule and the 16-hour line

The named place is Wave 5 step 3 itself, given a stable label at its start ("Launch level rule") and kept between step 2 and the plan-boundary step, so the order test at `test_issue_protocol.py:895-901` still finds it. #773's setup command cites the label, not a line number: one rule, not two. Inputs: `Type`, `Complexity`, `Effort estimate`, plus `Estimate basis` if D-6 needs it. Unreadable gives `worktree` first, then bug gives `full`; an explicit value always wins.

Edit-last ordering: (1) dataset and table, no `claim.md` change; (2) definitions, anchoring removal, template, the step 3 label, cutoff still 16, every pinned sentence kept; (3) only after #772 has said what Full means, the cutoff decision as the plan's last commit, with its restated copies (`commands/issue.md:43`, `core/HOW-WE-WORK.md:301` and plugin mirror, `docs/user-guide/commands.md:327`, `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/sc-issue-command.md`) and tests. Merge order for `claim.md`: #774, #721, then #773 and #891.

The cutoff names its time basis: agent active hours and human-equivalent hours differ (F5), so keeping "16" while changing the basis changes the rule.

## 7. Back-test design

- Frozen sample: one file, staged before any measurement, lists issue numbers, snapshot commit and date, exclusions with reasons, idle thresholds (research example: 5, 15, 30 minutes; Clay fixes them), measures, arms, candidate cutoffs and the acceptance threshold. Clay fixes the threshold; this spec proposes none. A change after measuring starts makes a new version with a reason.
- Arms: A, recorded claim-time estimate where one exists; B, the new method; C, class p50 alone.
- No leakage: B sees only what existed at claim time, read with `git show <commit>:<path>` (a replay checkout is not one of the allowed internal temporary checkouts). Each tested issue is left out of its own class, unless D-7 picks a date split.
- Measures per arm, per threshold, with n: factor error |log(estimate/actual)|; share within a factor of 2 and of 4 (F4); range coverage; complexity disagreements; launch confusion counts for features on both sides of 16 and of each pre-listed candidate cutoff.
- Sensitivity: if the arm ranking changes across thresholds, the report says the result is not robust.
- No live Jev call, no external model service. Re-running B uses our own workers; Clay approves that cost first.

## 8. Interactions and merge order

| Issue | Constraint on #721 |
|---|---|
| #774 | merges first; fixes the "Full implements" sentence and `test_issue_protocol.py:878-880` |
| #772 | says what Full means; the cutoff edit waits for it |
| #773 | cites the Launch level rule label; merges after #721 |
| #891 | per-stage next steps in Wave 5; merges after #721; current state UNVERIFIED |
| #898, #899 | same summary template; each keeps the other's fields, breakdown included; builds sequenced |
| #572 | workers are live; run in sequence; its user map points to the skill, not a frozen copy |
| #918 | `Stage:` and `Level:` lines of `templates/next-steps.md` keep their position |
| #923 | one definition of complexity, "subsystem" and time (section 4) |
| #930 | never parses the hours line; uses the plan task count; current state UNVERIFIED |
| #602 | owns the confidence-score vocabulary if the back-test reuses it |
| #611 | Jev rules: public repository only, fresh grant per live run; precedent only |

## 9. Requirements

Dataset

- FR-1: Every population issue has one record with every section 2 field; a schema test fails on a missing field.
- FR-2: Included plus excluded equals the population count; each exclusion has one reason from a fixed list.
- FR-3: The dataset header states start precedence, end rule and clock labels; each record's start event name is in that list.
- FR-4: In a fixture, two overlapping sessions give the union, not the sum; a gap over the threshold adds exactly the threshold.
- FR-5: A stub adapter added in a test is aggregated with no change to aggregation code.
- FR-6: The table gives n, p25, p50, p75 and the D-2 range quantile per class key and threshold, plus snapshot date, source commit, repositories covered and schema version.
- FR-7: A class with n one below the floor shows `thin evidence`, no quantiles, and is in the thin list.

Estimate

- FR-8: A rendered summary contains `Effort estimate:` exactly once, matching `^- Effort estimate: [0-9]+(\.[0-9]+)? hours$`.
- FR-9: `Estimate basis:` matches one of three forms: reference class, thin evidence, `no reference class for <repo>`.
- FR-10: Breakdown pieces add up to its `Total:`.
- FR-11: Same facts and table give the same complexity word and headline on two runs; the headline is the p50 of the most specific key at the floor, else the breakdown total.
- FR-12: A total outside the class range adds `Estimate check:`; the headline stays the class value.
- FR-13: `templates/claim-comment.md` and `templates/next-steps.md` print the summary headline and no breakdown.

Definitions

- FR-14: In installed primitives the subsystem definition and complexity rules appear only in the definitions block (grep test).
- FR-15: A fixture change under one map entry counts one subsystem; an unmapped path is listed as `unmapped:<folder>`.
- FR-16 (if D-1 is accepted): changing only hours in a facts fixture never changes the complexity word.

Anchoring

- FR-17: No worker definition body, and no file a worker is told to read for the estimate, contains `First guesses`, "sizes the issue" or "complex claim" (grep test).
- FR-18: Tier routing reads the routing file; the existing T1 fallback tests pass unchanged.

Launch

- FR-19: `refs/claim.md` has one Launch level rule label, inside Wave 5 step 3; #773's text cites the label.
- FR-20: Until the cutoff step, `test_issue_protocol.py:895-927` passes without being edited.
- FR-21: The cutoff edit, if any, is the plan's last step, starts after #772 merges, and changes the rule, each section 6 copy and their tests in one commit.
- FR-22: The rule names its time basis next to the cutoff.
- FR-23: Nothing is inserted above the `Stage:`/`Level:` placeholder line of `templates/next-steps.md`.

Back-test

- FR-24: The measurement script refuses to run when the frozen sample file is missing or its acceptance-threshold field is empty.
- FR-25: A leakage test confirms no estimator input of a tested issue is dated after its claim time.
- FR-26: The report gives every measure per arm and threshold with n, and pass or fail against the pre-fixed threshold.
- FR-27: Neither the dataset build nor the back-test calls Jev or any external model service.
- FR-28: Edits land in the package source tree; `make sync-dev` and `make verify-sync` pass; no installed primitive gains a source-tree path.

## 10. Risks and open decisions for Clay

Risks: Complex and Bug classes are thin by construction. Old transcripts and Orca history may be gone (UNVERIFIED), leaving active time for recent work only. A table from one repository misleads in another (FR-9 shows it). The claim flow is recent, so arm A is small. Restated rule copies can drift until the cutoff step.

Decisions:

- D-1: Complexity from facts only, hour bands dropped from the definition?
- D-2: Which range quantiles to show (research cites the 85th-percentile practice)?
- D-3: Fallback subsystem rule for repositories without a map; who keeps each map?
- D-4: Create mode: same factors, or label its value "filing depth"?
- D-5: Withhold the issue's own Complexity field and body effort lines from the estimator?
- D-6: Launch level for a thin-evidence estimate?
- D-7: Leave-one-out or date split?
- D-8: Floor, idle thresholds, acceptance threshold, candidate cutoffs.
- D-9: Keep a separate hours number, or adopt #923's band (affects #930)?
- D-10: Table rebuild cadence and owner.
- D-11: Definitions in their own file (keeps rubric ownership with #721, changes its location)?
