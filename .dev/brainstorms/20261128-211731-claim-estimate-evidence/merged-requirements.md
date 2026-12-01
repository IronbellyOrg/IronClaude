---
topic: "Refactor the /sc:issue --claim estimate to use evidence from our own repositories (#721)"
status: draft for owner approval
adversarial_status: pass
convergence: "100% of 32 diff points by the majority rule (28 unanimous, 4 two-of-three); CONVERGED with owner decisions outstanding; invariant gate passed after Round 3 (0 HIGH items unaddressed)"
created: 2026-11-28T22:47:19Z
---

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant A (architect lens) -->
<!-- Merge date: 2026-11-28T22:47:19Z -->
<!-- Merge plan: adversarial/refactor-plan.md (16 changes); debate rules: round2-advocate-{A,B,C}.md, round3-advocate-{A,B,C}.md, invariant-probe.md Resolution Log -->

# Requirements specification: evidence-based claim estimate (#721)

<!-- Source: Base header and section 1 (original, modified); Variant B FR-8; seed-brief.md Constraints; round3-advocate-A.md INV-030 — merged per Change 1 -->
## 1. Status and constraints

**Status.** This is a requirements specification for a later design step and for the owner, Clay, to review. It is a proposal: nothing in it is implemented behaviour. Clay approves the evidence (section 3) and this proposal in writing before anything under `src/` changes (FR-66). The story file for #721 makes plan approval mandatory: the agent stops after its plan, and again after its findings or proposal, and waits for Clay's go.

**How to read the figures.** Every count in this document was read before the merge: by an advocate of the debate on 2026-11-28, by the invariant probe, or by the enrichment step. Each figure keeps the value its source gives and names that source. The merge re-verified none of them. File and line citations are the ones the sources give at commit 44e877319; the merge re-read none of them. Anything a source marked UNVERIFIED stays UNVERIFIED here. No value that is an owner decision (a floor, threshold, margin, band, cap or cadence) is chosen in this document; each one is listed in section 13.

**Paths.** A path without a prefix, such as `refs/claim.md` or `templates/issue-summary.md`, is relative to the `sc-issue-protocol` skill folder of the package source tree. `agents/`, `commands/` and `core/` are package source folders. `<skill base>` is the folder that holds the loaded `SKILL.md`, installed or project copy (`SKILL.md:22`). `<D>` is the claim's run folder under `.dev/issues/<N>/`.

**Sources named in the text.** "Seed brief" is `.dev/brainstorms/20261128-211731-claim-estimate-evidence/seed-brief.md`; "research F1" to "research F9" are the findings of `enrichment/research-deep.md` beside it; "the story file" is `.dev/iterations/iteration-3/stories/721.md`. Debate files (`blind/variant-*.md`, `round2-advocate-*.md`, `round3-advocate-*.md`, `invariant-probe.md`, `diff-analysis.md`, `base-selection.md`) are in the `adversarial/` subfolder next to this document; D1 to D8 are the debate's numbered rules in those files.

**Constraints this spec must respect.**

1. Evidence first. The first deliverable is the dataset, the per-class distributions with sample sizes and a proposal for Clay. Build nothing until he agrees (seed brief, Constraints; story file, plan approval).
2. Effort is active working time, not wall-clock time; idle waiting is excluded (seed brief; story file, Question).
3. The hours line `- Effort estimate: <hours> hours` stays script-readable (the Wave 5 step 3 contract and its tests).
4. No `src/superclaude/` path appears in an installed primitive. Edit `src/superclaude/`, then run `make sync-dev`; `make verify-sync` passes (seed brief; the existing test `tests/skills/test_issue_protocol.py:972-983`).
5. Never stage `.claude/` or `.dev/issues/` (seed brief).
6. The pull request target is the fork only, through `/sc:pr-submit --monitor 3`. Never merge (seed brief).
7. A live Jev run needs a data-sharing permission (public repository only, a fresh grant per run, see #611); #602 owns the confidence-score vocabulary. No live Jev call is part of this work (seed brief).
8. The dataset collector makes no GitHub write (`blind/variant-C.md`, Overview and non-goals).

<!-- Source: Base section 1 (original, modified) — the P4 row and the non-goals updated to the Round 3 rules (estimate agent, shadow-until-switch) per Change 16 ground rules; Variant B Overview non-goals (METR, Monte Carlo) -->
## 2. Overview and non-goals

`/sc:issue --claim` writes complexity and hours as a model's guess. Four causes are in today's code:

1. One hours number with no breakdown (`templates/issue-summary.md:9`).
2. The estimating worker sees the scout's first guess (`refs/claim.md:31`, `:56`; `agents/issue-worker-t1.md:21` says its job runs "when `scout.md` sizes the issue `complex`").
3. "More than one subsystem" is undefined (`refs/claim.md:72`).
4. That word, or the 16-hour line, picks the launch level (`refs/claim.md:82`).

A fifth, contributing cause was found in the data: hours are filled in from the label and have no time basis (section 3, E-9 and E-10).

The target has five parts with one-way data flow, so each part changes without touching the others:

| Part | Role | Changes when |
|---|---|---|
| P1 Evidence dataset | one record per closed issue, built by source adapters; stored in the repository, never read at claim time (section 4) | a time source is added or fixed |
| P2 Reference table | per-class aggregates derived from P1, versioned, shipped in the skill folder (section 5) | the dataset or the registry is rebuilt |
| P3 Definitions | the definitions file (complexity, "subsystem", time basis, thin-evidence floor, class keys) plus the subsystem registry it names (section 7) | Clay and #923 agree a change |
| P4 Estimate step | Wave 4: a separate estimate agent writes the per-piece breakdown with predicted paths; a deterministic lookup script reads P2 and P3 (sections 6 and 8) | the method changes |
| P5 Launch level rule | one named place in `refs/claim.md`, read by Wave 5 and called by #773 (section 9) | #772 settles what Full means |

The new lines run in shadow first: they are written on every claim but no rule reads them until one switch commit, made after #772 (section 9).

**Non-goals.**

- Building anything before Clay agrees.
- Any live Jev call.
- A calibrated-probability model (research F7) or Monte Carlo (research F2: about 50 items per class needed), which our sample cannot support.
- An external benchmark standing in for our time: METR measures human task time, not agent time (research F5).
- Changing "an explicit value always wins" or "every readable bug gets `full`".
- Changing which model serves each existing worker tier.
- Choosing a new cutoff value, floor, band, margin or cap in this document.
- Redesigning the skill installer (its behaviour is an accepted risk, section 5).

<!-- Source: Variant B "Root causes" RC1-RC5 and "Evidence dataset requirements"; round2-advocate-B.md section 0 (recounts); round3-advocate-B.md section 4 ([D1]-[D6]); round3-advocate-A.md header (git ls-files); invariant-probe.md; enrichment/codebase-context.md — inserted per Change 2 -->
## 3. Evidence found so far

These are the facts the proposal rests on. All were read from `IronbellyOrg/IronClaude` with read-only `gh` queries or from this checkout at commit 44e877319, by the reader named in the Source column. Quantiles use the nearest-rank rule (element floor((n-1)p) of the sorted list), as their source states. In the last column, "merge: no" means the merge did not re-check the figure.

| ID | Finding | Source (reader) | Re-checked |
|---|---|---|---|
| E-1 | 191 closed issues: 109 completed, 81 not planned, 1 duplicate. Issue types on closed issues: 45 Feature, 13 Bug, 3 Task, 3 Test, 127 with no type; 64 carry a type | `enrichment/codebase-context.md` (enrichment step); `blind/variant-B.md` | 191, 109 and 81 re-checked by an advocate 2026-11-28 (`round2-advocate-B.md`); merge: no |
| E-2 | The create-time Complexity field is set on 73 closed issues, 46 of them completed | `blind/variant-B.md` | advocate 2026-11-28; merge: no |
| E-3 | 87 issues carry a claim comment (`<!-- sc:issue:claim -->`), all with a parseable hours value; the first is dated 2026-11-04, so claim history spans 24 days (2026-11-04 to 2026-11-28) | `blind/variant-B.md` | advocate 2026-11-28; merge: no |
| E-4 | 51 claimed issues closed as completed. Counted from the later claim text: 24 complex, 18 medium, 9 simple. Counted from each issue's first claim comment: 24 complex, 19 medium, 8 simple; the difference is #517, re-claimed from medium to simple. One claim comment in 51 was edited | `blind/variant-B.md`; `round3-advocate-B.md` [D1]; `round2-advocate-B.md` section 0 | advocate 2026-11-28; merge: no |
| E-5 | In the 24 local claims where both files parse, the summary's complexity equals the scout's in 23 (only #512 differs). 14 of the 24 are throwaway live checks (#452 and 13 issues that each create one `ob-442/T*.txt` file); on the 10 real claims it is 9 of 10. Consistent with anchoring, not proof | `blind/variant-B.md` RC2; `round2-advocate-B.md` section 0 | advocate 2026-11-28; merge: no |
| E-6 | Of the 24 completed claims labelled complex, 5 carry estimates of 16 hours or less: #390 10, #512 12, #571 3, #638 14, #826 12. A non-hours branch of the rubric made them complex | `blind/variant-B.md` RC3 | held on recount, `round2-advocate-B.md`; merge: no |
| E-7 | Of 30 completed claims that also carry the create-time field, 8 disagree with the claim, and 7 of those 8 are rated higher at claim. #504 and #764 had the field Simple and the claim complex at 18 hours; they closed 4.3 and 1.8 wall-clock hours after the claim | `blind/variant-B.md` RC3 | advocate 2026-11-28; merge: no |
| E-8 | No simple or medium completed claim was estimated above 12 hours, so the hours clause never decided a level on its own for features. Across all 87 claims: simple 26 claims (0.1-4 h), medium 24 (6-16 h), complex 35 (3-56 h); these three counts sum to 85, and the source does not say how the other 2 were classed | `blind/variant-B.md` RC4; `round3-advocate-B.md` [D2] | advocate 2026-11-28; merge: no |
| E-9 | The 18 medium estimates take only the values 6, 8 and 12, and 10 of them are exactly 8. `refs/claim.md:74` says only "Effort is always recorded in hours" | `blind/variant-B.md` RC5 | held on recount, `round2-advocate-B.md`; merge: no |
| E-10 | 28 of 51 completed claims estimated more hours than passed between claim comment and close (complex 14 of 24, medium 10 of 18, simple 4 of 9). With the last linked merge as the end: 28 of 46. Without two scratch probes (#452, #365): 26 of 49. 15 of 51 exceed twice the window. Parallel agents break this bound only for summed agent-hours, never for the union of active time; #517 merged before its claim and is not among the 28. Still assumed: no unrecorded work before the claim, and that the hours meant elapsed agent time, not human-equivalent time | `blind/variant-B.md` RC5; `round2-advocate-B.md` section 0 | advocate 2026-11-28; merge: no |
| E-11 | Claim-to-close wall clock, an upper bound under assumptions, not effort: complex median 16.2 h (p25 8.7, p75 43.8, max 373.1, n 24); medium 8.0 h (p25 3.9, p75 13.6, n 18); simple 2.0 h (p25 0.6, p75 10.5, n 9). Close can lag the work: #346 and #394 closed two seconds apart, ten days after their claims | `blind/variant-B.md` | advocate 2026-11-28; merge: no |
| E-12 | 567 merged pull requests since 2026-01-27; 47 carry a closing-issue reference. Of the 51 completed claims: 25 have a closing reference, 40 a branch named `issue-<N>`, 24 a closing keyword in the body; 46 have at least one of the three. 46 of the 51 link a merged pull request; #365, #407, #452, #571 and #647 do not. 88 pull requests merged since 2026-11-22. 65 merge commits reached `origin/integration` between 2026-11-04 and 2026-11-28 | `blind/variant-B.md`; `round2-advocate-B.md` section 0; `round3-advocate-B.md` [D1]; `enrichment/codebase-context.md`; `invariant-probe.md` INV-025 | advocate or probe 2026-11-28; merge: no |
| E-13 | 130 session transcripts on this host, the oldest modified 2026-11-16; 29 of the 51 completed claims were claimed on or after that date. Attribution of a transcript to an issue: UNVERIFIED. Two transcript parsers already exist under `.dev/tasks/done/`. Retention on other hosts: UNVERIFIED | `blind/variant-B.md`; `enrichment/codebase-context.md` | advocate 2026-11-28; merge: no |
| E-14 | Local claim summaries: 25 `.dev/issues/*/issue-summary.md` files in this checkout by one count, 24 past summaries by another, and 24 `issue-summary.md` files among 1932 tracked `.dev/issues` files by a third. The merge does not reconcile 24 and 25 | `blind/variant-B.md`; `blind/variant-A.md` section 2; `round3-advocate-B.md` INV-036 | advocate 2026-11-28; merge: no |
| E-15 | Tracked `.dev/` files: 16750 under `.dev/tasks/`, 1932 under `.dev/issues/`, 2803 under `.dev/brainstorms/`. A Grep with no path also reaches 79 iteration files, including `stories/721.md:12` ("complexity: Complex"). `.gitignore:239-250` ignores only three `.dev/` subfolders | `round3-advocate-A.md` (git ls-files); `round3-advocate-B.md` INV-036 | advocate 2026-11-28; merge: no |
| E-16 | With no registry and no ignore list, every one of the 46 linked completed claims counts 2 or more top folders; with `.dev/` and `.claude/` excluded, 41 of 46 still do | `round3-advocate-B.md` [D3] | advocate 2026-11-28; merge: no |
| E-17 | `.dev/` paths appear in 41 of 46 linked claims and make up 6826 of 7603 merged paths | `round3-advocate-B.md` [D4] | advocate 2026-11-28; merge: no |
| E-18 | Two subsystem-count proxies (not the registry; tests ignored, `docs/` and `core/` treated as `restates`). Strict proxy: simple (n=5) entries 1/2 = 3/2; medium (n=19) entries 0/1/2/3/4+ = 3/5/5/0/6; complex (n=22) entries 1/2/3/4+ = 3/5/2/12. Lenient proxy: simple 3/2; medium 3/12/1/1/2; complex 6/6/2/8. Holding today's hours fixed, the lenient proxy moves the features #290 and #848 from `full` to `worktree` and #390 from `worktree` to `full`. Completed complex claims that map to one entry under the lenient proxy: #315, #361, #390, #450, #606, #838 | `round3-advocate-B.md` [D5], INV-038 | advocate 2026-11-28; merge: no |
| E-19 | 17 of 58 linked pull requests return 100 or more files, and `gh pr view --json files` stops at 100; full file lists need REST pagination (`pulls/<n>/files`); the largest pull request has 2831 files | `round3-advocate-B.md` [D6], INV-012 | advocate 2026-11-28; merge: no |
| E-20 | Edit history on #721: the body has 0 edits and one comment has 2. On that comment each `userContentEdits.diff` holds that version's full text (193 and 192 characters), and the oldest `editedAt` equals the comment's `createdAt`; checked on one comment only. GraphQL accepts `RENAMED_TITLE_EVENT` with `previousTitle` and `currentTitle` (0 renames on #721). `includesCreatedEdit` is true on the edited comment and false on the body, whose `lastEditedAt` is null | `round2-advocate-A.md`; `round2-advocate-B.md` section 0; `round3-advocate-B.md` INV-039 | advocate 2026-11-28; merge: no |
| E-21 | No Python code parses the hours line (grep over `*.py`); a grep of the skill's `scripts/` for `Effort estimate` and `Complexity:` returns no match. The line's readers are the Wave 5 step 3 text and the token pins at `tests/skills/test_issue_protocol.py:903` | `blind/variant-A.md` section 3; `invariant-probe.md` INV-034 | source's own grep; merge: no |
| E-22 | The repository has no size labels today | `round2-advocate-B.md` D7 | advocate 2026-11-28; merge: no |
| E-23 | In binary floating point, 4.4 + 5.7 + 5.3 + 0.6 sums to 16.000000000000004, which reads as "over 16" | `invariant-probe.md` INV-015 | checked by the probe; merge: no |
| E-24 | The subagent documentation, section "Hooks in subagent frontmatter", says hooks defined in a subagent's file "only run while that specific subagent is active" and shows a `PreToolUse` validator example. This resolves an earlier UNVERIFIED on whether a per-agent hook exists | `round3-advocate-B.md` INV-036 (page read 2026-11-28) | advocate 2026-11-28; merge: no |
| E-25 | A review comment on #721 dated 2026-11-24 reads `Complexity / size: Complex / L` | `diff-analysis.md` A-007; `round2-advocate-A.md` D7 | advocate 2026-11-28; merge: no |
| E-26 | The launch rule is restated in 7 files, with 16 occurrences of "16 hours" or "over 16" | `blind/variant-B.md`, Launch rule | variant author; merge: no |

Not checked by any source: Orca `worker_done` history depth, watcher audit history depth, the project board, and the other IronbellyOrg repositories (all UNVERIFIED).

**What the findings show** (root causes as traced in `blind/variant-B.md`):

- No per-piece breakdown: the template has one hours line, and workers improvise; one summary appends its breakdown after the number on the hours line itself (`blind/variant-B.md` RC1, citing #339's summary).
- Anchoring on the scout's guess is likely but unproven (E-5); both worker job titles name the routing condition, so hiding the guess line alone is not enough.
- The undefined subsystem branch overrides hours (E-6, E-7).
- The 16-hour clause has not decided a feature's level on its own so far (E-8); it becomes the only hours gate once complexity loses its hour bands.
- Hours are filled in from the label and have no time basis (E-9, E-10).
- The data is thin: Complex and Bug classes will have a handful of records, and active time can be rebuilt only for recent work (E-1, E-4, E-13).

<!-- Source: Base section 2 (original, restructured) — source-adapter table kept; Variant B "Evidence dataset requirements" (clock start, clock end, active time); Variant C "Data contract" and "Back-test and operations" (record fields, rejects ledger, byte-identical rebuild, null on partial coverage); round2-advocate-A.md criticism 2; round2-advocate-B.md D8 and section 0; round3-advocate-A.md INV-018; round3-advocate-B.md INV-012, INV-018; round3-advocate-C.md INV-012, INV-018 — merged per Change 3 -->
## 4. Evidence dataset

**Population.** Closed issues of the IronbellyOrg repositories in scope (O-15). Only `IronbellyOrg/IronClaude` has been counted so far (section 3). Completed issues are records; other closures (not planned, duplicate) go to the exclusion ledger with a reason. Included plus excluded equals the population count.

**Sources.** Each source is an adapter that emits the same interval record; aggregation never branches on source, so a new source is added without changing aggregation code.

| Source | Gives | Status |
|---|---|---|
| Issue and pull request timestamps | lead clock, end events, linked pull requests | reachable (E-1, E-12) |
| Claim comments, `.dev/issues/<N>/issue-summary.md` | claim time, claim-time estimate (evaluation only) | 87 claim comments (E-3); local summaries per checkout (E-14); other checkouts UNVERIFIED |
| Session transcripts (two parsers under `.dev/tasks/done/`) | active time | 130 on this host from 2026-11-16 (E-13); retention and issue attribution UNVERIFIED |
| Orca `worker_done` heartbeats | active time | history depth UNVERIFIED |
| Watcher audit (`approved_at`, `launched`, `claimed`) | watcher-claim start | history depth UNVERIFIED |
| PR monitor log, plan `progress.md` | phase times | partial by construction |
| Prospective shadow records (section 9) | predicted paths, pieces and lookup result at claim time | written from the first shadow claim onward |

**Record fields.** Every record has exactly these fields. Nullable means JSON `null`, never a guessed value. The field names follow `blind/variant-C.md` where it named them; the design step fixes the rest.

| Field | Meaning |
|---|---|
| `schema_version` | supported contract version; an unknown version fails validation |
| `record_key` | canonical lowercase repository identity plus issue number; duplicates collapse on it, and a conflict is flagged, never resolved by arrival order |
| `repo`, `issue_number`, `issue_url` | repository, positive integer, evidence URL |
| `completion_reason` | `completed`; other closures go to the exclusion ledger |
| `issue_type` | `feature`, `bug` or null |
| create-time Complexity field and claim-summary complexity | kept as two separate fields, each with its timestamp and source; used for evaluation only, never as a class key (section 7) |
| `size` | changed files, added lines, deleted lines, and the sorted unique subsystem ids of the merged paths (section 7) |
| `claim_estimate_hours`, `claim_estimate_source` | nullable estimate recorded at claim and its locator; evaluation only |
| claim comment `createdAt` and `updatedAt` | both recorded; a difference is flagged (a re-claim edits the comment in place, `refs/claim.md:93`) |
| claimant kind | person, Orca worker or watcher |
| `start_at`, `start_kind` | start timestamp and the name of the event that supplied it |
| `merged_prs` | sorted unique pull requests with number, URL, merge time, and the link channel that tied each to the issue |
| `closed_at`, `end_at`, `end_kind` | close time; end timestamp; `merge` or `close` |
| `elapsed_hours`, `active_hours`, summed agent-hours | separate clocks; active hours at the primary threshold |
| `active_sensitivity` | one entry per idle threshold with its hours |
| `measurement_policy` | version naming the frozen clock, gap and concurrency rules |
| `active_coverage` | `complete`, `partial` or `unavailable` |
| `sources` | sorted entries with kind, locator and content hash; no transcript bodies and no credentials |
| `quality_flags` | sorted unique reason codes (for example `pre-claim`, `start=first-commit`, the `updatedAt` difference, estimate above wall clock) |

**Clock start.** The start is the earliest timestamp among these events: the claim comment with `<!-- sc:issue:claim -->` (its `createdAt`), the watcher `claimed` event, the first Orca worker event, and the first transcript event of a session in the issue's worktree, planning included. The order of that list only breaks ties and names `start_kind`. A start before the claim comment is kept and flagged `pre-claim`. With none of these events, the start is the first commit on the linked pull request's branch, flagged `start=first-commit`; otherwise the issue is excluded with a reason. The hours text of a re-claimed comment belongs to its last edit while `createdAt` belongs to the first claim, so both are recorded. Lead time is a separate clock that starts at issue creation; clocks are never mixed (research F8).

**Clock end.** The end is the merge of the last linked pull request merged before the issue's final close. A pull request counts as linked through any of three channels: a closing reference, a branch named `issue-<N>`, or a closing keyword in its body; the record flags which (E-12). `closedAt` is recorded beside it, and the pull request's opening is recorded as a milestone. An issue with no linked merged pull request ends at `closedAt` and forms its own close-only population, never pooled with the merge population. Ambiguous linkage yields no authoritative end. No issue is dropped silently. Which end is primary is O-2.

**Active time.** Built from event streams attributed to the issue. Each gap g between consecutive events counts as min(g, T), so a gap counts in full up to the idle threshold T and the excess is idle (research F9). The gap rule and the thresholds are frozen in the dataset header before any row is computed. Results are reported at every threshold; the research example is 5, 15 and 30 minutes, and Clay fixes the list and the primary T (O-1). Overlapping sessions of one issue (parallel subagents, two terminals) count once, as the union of intervals; summed agent-hours are reported beside it. Known approval, queue and external waits are excluded. A record whose session coverage is partial or unavailable has null authoritative active hours: elapsed hours, zero, transcript lifetime, claim-to-merge time or a completion heartbeat never stand in. Attribution of sessions to an issue is a coverage field of the record (UNVERIFIED source quality, E-13).

**Thin evidence.** The floor is one named constant in the definitions file, set by Clay (O-3). Research F1 says 10 to 15 comparable items give an order of magnitude at most, not a precise percentile; that guidance is not a locally validated threshold. Whether a class is thin is computed at lookup from the floor, never stored (section 5). While the floor is unset, every class is thin.

**Rejects and completeness.** Invalid JSON, impossible event order, conflicting identity, negative durations and non-finite values go to a rejects ledger with locator and reason; every rejection is counted. A record missing its complexity is kept but left out of class groups. A reopened issue stays one record under a frozen final-completion rule.

**Acquisition.** Read-only and repository-explicit. Every connection is paginated in full: pull request files through REST (`pulls/<n>/files`, E-19), comments, edits and title events. A truncated enumeration is detected and cannot be published as complete. Retries are bounded by the operations policy (O-18); exhaustion aborts publication.

**Paths.** One path normalizer, using the registry's `ignore` list (section 7; at least `.dev/` and generated mirrors), applies to merged paths and to predicted paths alike, because merged work carries `.dev/` paths the estimator rarely predicts (E-17). In a registered repository, every path changed by a dataset pull request is mapped, ignored or listed as unmapped.

**Reproducibility and storage.** The query text, the raw JSON and its SHA-256 hash are stored. Rebuilding from the same captured inputs and policies gives byte-identical dataset and table files, with stable ordering; snapshot identity comes from source and policy hashes, not execution time. Published snapshots are immutable. The per-record dataset lives under a project path (proposed `.dev/estimation/`) and is never read at claim time. Raw transcripts stay local and access-restricted.

Requirements: FR-1 to FR-14, FR-71.

<!-- Source: Base section 1 P2 (original, expanded); Variant B FR-12; Variant C "Back-test and operations" (publishing, pinning); round2-advocate-A.md D6; round2-advocate-B.md D6; round2-advocate-C.md D6; round3-advocate-A.md INV-001, INV-002, INV-003, INV-011, INV-019, INV-040; round3-advocate-B.md INV-001; round3-advocate-C.md INV-001, INV-040 — inserted per Change 4 -->
## 5. Reference table and publishing

**Where it lives.** The reference table is a file in the skill folder, read at `<skill base>/data/`, the same way the skill already runs `<skill base>/scripts/` (`SKILL.md:22`). It is never read from a project path. The per-record dataset (section 4) and the subsystem registry (section 7) live in the repository; no claim reads the dataset.

**What it holds.** Class aggregates only, with no issue numbers: for each class key and each idle threshold, n, p25, p50, p75, the range quantile chosen under O-6, and the observed minimum and maximum that the thin-class line needs (section 6). Whether a class is thin is not stored; the lookup computes it from the floor in the definitions file.

**Header.** The table header carries:

- `schema_version`, source commit, dataset hash, snapshot date;
- `repositories_covered`;
- the clock, gap, concurrency, complexity and quantile policies;
- `registry_sha256`, the hash of the registry its records were keyed with;
- the hash of the definitions file;
- `adopted_arm`, with the adoption date and the hash of the back-test that passed it (empty until an arm passes).

**Publishing.** Git is the publish step. The table changes only through a reviewed pull request and a reinstall, because the installer copies the whole skill folder (`install_skill.py:52`) and replaces an existing copy only with `--force` (`install_skills.py:102`). There is no runtime pointer file. A rebuild comes from committed inputs, byte for byte (section 4). A rebuilt table starts unadopted and is adopted again only after it passes the acceptance rule again (section 10); adoption is bound to the exact table content and the registry, definitions and evaluation-policy hashes. Every rebuild pull request prints the class keys and p50 values that changed. No hysteresis band is added, because it would need an invented value.

**At claim time.** The lookup reads and validates the table once per claim and pins that content for the whole claim. It never rebuilds during a claim.

- A missing, invalid or unsupported table counts as no table: no class is used and the basis line names the cause.
- The lookup hashes the registry it reads. On a mismatch with `registry_sha256` it uses no class, and the basis reads `registry changed since table <date>`.
- A mismatch with the definitions hash also means no class is used, with the cause recorded.
- The orchestrator passes absolute `<skill base>` paths to the estimate agent and the lookup, so both read the same skill copy (round3-advocate-A.md INV-002).
- The origin repository is compared with `repositories_covered` case-insensitively, as `origin_repo.py:135` already compares the claim argument. Any other repository, a renamed one included, gets no class, and the basis says `no reference class for <repo>`.
- The `Estimate basis:` line always prints the table's snapshot date and source commit, because an installed copy can be older than the repository's.

**Registry and table stay in step.** A test hashes the IronClaude registry and fails when the hash differs from the shipped table's `registry_sha256`, so no registry change merges without its rebuilt, re-accepted table. In other covered repositories the basis line shows the mismatch until the table is rebuilt.

**Accepted risk (installer).** The installer deletes the old skill folder before it copies the new one (`install_skill.py:46-55`), so a failed copy can leave no skill; an installed skill is skipped without `--force` (`install_skills.py:102-104`); `make sync-dev` copies files but never deletes, so a removed or renamed table stays in `.claude/skills/` until `make verify-sync` flags it; each Orca worktree has its own `.claude/` copy or none (`refs/claim.md:144`). Detection: the basis line's date and commit, schema and hash validation, and `make verify-sync`. Installer repair is out of scope; pinning validated content once per claim prevents a mixed read within one claim. Accepting this risk is part of O-21. Rebuild cadence and owner are O-18.

Requirements: FR-14, FR-64, FR-65, FR-67, FR-68, FR-69.

<!-- Source: Base section 3 (original, replaced) — outside-view principle, lookup beside the existing scripts, Estimate check line and coarser-key fallback kept; round2-advocate-A.md D1-D4; round2-advocate-B.md D1-D4 (piece fields, whole-rule adoption); round2-advocate-C.md D1-D4; round3-advocate-A.md INV-007, INV-008, INV-009, INV-015, INV-020, INV-021, INV-026, INV-027, INV-037; round3-advocate-B.md INV-007; round3-advocate-C.md INV-007, INV-015, INV-026, NEW-005; Variant C "Script-readable contract" (legacy and duplicate lines) — merged per Change 5 -->
## 6. Estimate method and summary format

**Principle.** The estimate places the issue in a reference class and reports that class's measured distribution (the outside view, research F1). The worker's reasoning survives only as an auditable per-piece breakdown, which is compared with the class and never averaged with it. The class statistic is never divided among the pieces, and the pieces are never scaled to it.

**Steps.**

1. The estimate agent (section 8) writes the per-piece breakdown with each piece's predicted paths. It writes before any class figure exists: its input list holds no table path, and the orchestrator runs the lookup only after the job returns.
2. A deterministic lookup script, beside the existing `scripts/origin_repo.py` and `scripts/orca_worktree.py`, parses and validates the pieces, assigns each piece's subsystem id from the registry by its predicted paths, adds the Total with exact decimal arithmetic, computes the structural class (section 7), and reads the pinned table (section 5).
3. It picks the most specific class key whose n reaches the floor: type plus `complex|not-complex` first, then the coarser `complex|not-complex` alone (section 7, O-4).
4. It writes the headline for the current phase (below) and the `Estimate basis:` line. A breakdown Total outside the class range adds one `Estimate check:` line; the gap is a signal to investigate, not a correction.

**The headline has three phases.** `Effort estimate` is always a number; no phase writes `unavailable` or any other non-numeric value, because `refs/claim.md:82` sends an unreadable value to `worktree` before the bug check, which would take every bug without data off `full` (pinned at `tests/skills/test_issue_protocol.py:905-907`).

| Phase | `Effort estimate` is | New lines |
|---|---|---|
| 1. Shadow (until the switch commit, section 9) | today's number, written by the accuracy worker under today's rubric with today's inputs | the breakdown, the structural class and the lookup result are written, but no rule reads them |
| 2. Switched (from the switch commit until an arm passes the acceptance rule, section 10) | the breakdown `Total:`, added up by the script | `Estimate basis:` shows the class line for information, marked not adopted |
| 3. Adopted (after an arm passes) | the p50, at the primary T, of the most specific class key at or above the floor; failing that, a coarser key; failing that, the breakdown Total with basis `no adopted reference class: worker breakdown total` | as phase 2 |

A mismatch in the registry hash or the definitions hash means no class is used, in every phase (section 5). The class key is type plus `complex|not-complex`, so the p50 never depends on the worker's hours (section 7). Moving from phase 1 to phase 2 is itself a reviewed routing change and is part of the switch commit (section 9).

**Summary format.** The header keeps its keys, so readers that go by key (#776, #898, #899) are undisturbed; the breakdown is its own section:

```text
- Type: <feature | bug>
- Complexity: <simple | medium | complex> (rubric: `refs/claim.md`)
- Effort estimate: <number> hours
- spec-route: <design | brainstorm> — <reason>
- Estimate basis: <one or more of the forms listed below>
- Estimate check: <present only when the Total lies outside the class range; names both>

## Effort breakdown (worker estimate, not measured)
- <subsystem id> | <kind> | <number> hours | <predicted paths> | <text>
- Total: <number> hours
```

- During phase 1 the breakdown heading reads `## Effort breakdown (worker estimate, not measured, not used for routing)`.
- The worker writes kind, hours, predicted paths and text; the script writes the subsystem id. Kinds are `code`, `test`, `docs`, `research` and `review` (`blind/variant-B.md`, Estimate method). The design step fixes the exact field syntax.
- The breakdown has at least one piece. Every piece has finite, positive hours. Any number of decimal places is accepted, and the sum is compared without intermediate rounding (`round3-advocate-C.md` NEW-005), so 4.4 + 5.7 + 5.3 + 0.6 is exactly 16 (E-23).
- A missing, empty, zero, negative or non-numeric piece makes the whole breakdown invalid.
- `Total:` is the exact sum of the pieces. It is never scaled to the class figure. Changing only the table leaves every piece unchanged.
- `Effort estimate:` and `Complexity:` each appear exactly once; a summary with a duplicate of either is invalid. A legacy summary without the breakdown section or the basis line still parses.
- `templates/claim-comment.md` and `templates/next-steps.md` print the headline only, copied without recalculation, and no breakdown.

**`Estimate basis:` forms.** The line uses only these forms, and always prints the table's snapshot date and source commit when a table was read:

| Form | When |
|---|---|
| `reference class <key> (n=<n>, p50 <h>, range <low>-<high> h, table <date> <commit>)` | a class at or above the floor; in phase 2 it is marked not adopted |
| `no adopted reference class: worker breakdown total` | the headline is the Total in phase 3, or in phase 2 |
| `thin evidence (class <key>, n=<n>, observed <min>-<max> h)` | after the coarser keys are tried, the class is below the floor and n is 3 or more |
| `thin evidence (class <key>, n=<n>)` | n is 1 or 2: at n=1 the range is that one record, and at n=2 its midpoint is the median |
| `no records for class <key>` | n=0 at every key |
| `no reference class for <repo>` | the origin repository is not in `repositories_covered` |
| `no subsystem registry for <repo>` | no registry, or an invalid one (section 7) |
| `registry changed since table <date>` | registry hash mismatch |
| `no predicted paths` | verified zero predicted paths (section 7) |
| `estimate job: invalid breakdown` | the breakdown failed validation (phase 1) |
| a line naming the cause | a missing, invalid or unsupported table, or a definitions-hash mismatch; the source rules give no fixed text |

A thin class never shows a median or quantiles and is never the headline. The design step fixes how two forms share one line.

**Who writes which line** (`round3-advocate-A.md` INV-027):

| Line | Phase 1 (shadow) | Phases 2 and 3 |
|---|---|---|
| `Complexity:`, `Effort estimate:` | the accuracy worker, as today | the lookup script |
| `spec-route:` | the accuracy worker, as today | the orchestrator, derived from the script's Complexity and Effort estimate; the accuracy worker reports only whether an acceptance criterion is stated |
| `## Effort breakdown` | the estimate agent (pieces) and the script (ids, Total) | same |
| `Estimate basis:`, `Estimate check:` | the orchestrator, from the lookup result | same |

**Failures.** In phase 1, every failure on the new path (filter, validation, an unavailable estimate agent, scope discovery) records a failed observation, writes the cause on the basis line, and never stops, retries into a STOP, or changes the claim. After the switch, an invalid breakdown is handled by the post-switch failure policy (O-13); the proposal on the table is to retry once and then STOP with `E-WORKER-NO-OUTPUT` (`refs/claim.md:64`).

Requirements: FR-15 to FR-26.

<!-- Source: Base section 4 (original, replaced) — own definitions file and the five consumers kept; Variant B "Complexity and subsystem definition" (mirror rule, FR-11 time basis); Variant C same section (capability and boundary); round2-advocate-A.md D5 and criticism 4; round2-advocate-B.md D5; round2-advocate-C.md D5; round3-advocate-A.md INV-006, INV-014, INV-018, INV-023, INV-030, INV-031, INV-038; round3-advocate-B.md INV-014, INV-038; round3-advocate-C.md INV-006, INV-014, INV-023, INV-038, NEW-003; story file (#923, #921) — merged per Change 7 -->
## 7. Complexity and "subsystem" definition

**One definitions file.** Complexity, "subsystem", the time basis, the thin-evidence floor and the class keys are defined in one file, proposed `refs/estimate.md`, and nowhere else in the installed primitives. The rubric heading of `refs/claim.md` (lines 66-74) points to it. It is a separate file because the estimate agent must read the definitions without reading the Wave 4 routing text (`refs/claim.md:56`), which reveals the scout's guess. `refs/claim.md`, `refs/create.md`, both workers and #923 refer to it and restate no rule. Per the story file, the owner of the rubric rewrite reads #923's factor list first and records one definition; if #923 has none, #721 defines it and #923 adopts it. #921 does not edit the rubric. The definitions file states that hours mean active working time at the frozen idle threshold T (section 4).

**The subsystem registry.** A subsystem is one entry of the repository's subsystem registry. The registry lives in the repository at one fixed path named in the definitions file (proposed `.dev/estimation/subsystems.yaml`). It never lives in the skill folder: an IronClaude entry for this very skill needs a `src/superclaude/` prefix, and the existing test `tests/skills/test_issue_protocol.py:972-983` fails when any file under the skill folder contains that text.

Each entry has:

- a name;
- a one-line capability;
- the contract or persistent state it owns;
- its path prefixes;
- optionally, a `restates` marking with the source relationship it restates.

The registry also has an `ignore` list (at least `.dev/` and generated mirrors), applied by the one path normalizer of section 4 to predicted and merged paths alike. The capability is judged once, when the entry is added in a reviewed pull request, never on each claim.

**Counting.** After the `ignore` list, each path matches the entry with the longest matching prefix. A source path, its tests, its sync copy, its plugin mirror and any doc that restates only it map to the source's entry. A change's subsystem count is the number of distinct entries matched.

- Two entries in one folder count 2; that split is a reviewed registry decision, not a claim-time guess.
- A `restates` path (for example a doc that restates many sources, such as `core/HOW-WE-WORK.md`) adds 0 only when the change also touches a source whose relationship to it is recorded in the registry; otherwise it counts 1 (`round3-advocate-C.md` NEW-003).
- An unmatched path counts as `unmapped:<top folder>` and is listed. Unmapped paths are counted only inside a registered repository.
- The lookup script assigns subsystem ids from the registry; the worker never judges them.

**No registry.** When the repository has no registry at the fixed path, or the registry is invalid, no structural count is computed. The claim behaves exactly as today (worker rubric, today's Complexity and Effort lines), and the basis reads `no subsystem registry for <repo>`. Without a registry almost every claim would count as complex (E-16), so this is the only safe fallback. It keeps today's limitation outside registered repositories rather than solving it there.

**Zero paths.** A verified scope with zero predicted paths (for example a research issue, a question, or work that already landed) gives `not-complex`, with the basis `no predicted paths`. A failed scope discovery is not zero paths: it is recorded as a failure (section 6, Failures) and never yields `not-complex`, so unknown scope cannot help authorize implementation.

**Complexity.**

- **Complex** is structural under option (a) of O-4, which all three advocates recommend: the change maps to two or more registry entries, or it carries the security flag or the data-migration flag. Hours never decide complex versus not complex.
- **Simple versus medium** splits not-complex work by the breakdown Total (never by the class median). The band is an owner decision (O-5). One advocate recommends 4 hours on the Total (`round3-advocate-A.md` INV-014). Another notes that a 4-hour band reproduces past labels exactly only because the rubric wrote them (E-8), and that the active-time basis lowers estimates, which moves medium work to the quick chain; so the band is decided in the same approval as the 16-hour line (`round3-advocate-B.md` INV-014).
- Whether complexity loses its hour bands at all is O-4. Until Clay approves it, today's meanings stay in force, which is what the shadow phase does (section 9).

**Class key.** Issue type plus `complex|not-complex` (under O-4 (a)). No class key uses a recorded label, because a class keyed on the old claim label inherits its upward bias (E-7, E-10). Past records are keyed by the same lookup over their merged-PR paths, and a new claim by its predicted paths. The back-test compares predicted with actual counts (section 10).

**Consumers of the word.** These consumers read the one complexity word:

- Wave 4 tier routing of the accuracy job;
- the next-step tier line (`refs/tiers.md:58`);
- the default chain rows (`refs/chains.md:9`, rows at `refs/chains.md:11-16`);
- the `spec-route` line (`refs/claim.md:61`);
- the Launch level rule;
- the Complexity issue field.

Simple and medium pick the same launch level (`refs/claim.md:82` treats them alike), but they pick different chains and tier lines (`refs/chains.md:11` against `:12`, `refs/tiers.md:58`), so the band has real planning consequences. Create mode's depth-to-Complexity map (`refs/create.md:36`) is a second definition (O-14).

**Registry review.** A pull request that adds or changes the registry prints, for every completed claim in the dataset, its entry count, its complexity word, and the Level and chain row it would get. Clay approves the registry together with that table, because the registry's granularity is itself a routing decision (E-18). A regression fixture lists the completed complex claims whose paths map to one entry; the lenient proxy gives #315, #361, #390, #450, #606 and #838 (E-18). The issue body names the original case only as "a small change confined to one template folder", and the accuracy check marks it not re-checkable (`.dev/issues/721/accuracy-check.md:11`); Clay names it if he knows it (O-20).

**Accepted risk.** Reviewed capability splits and the security and data-migration flags can still make one-folder work complex, so the guarantee is not "one folder always counts one". The back-test reports the flag rate for each class (O-21).

One definition of "subsystem", complexity and time is shared with #923 (section 11).

Requirements: FR-27 to FR-36.

<!-- Source: Base section 5 (original, replaced) — structural removal, routing file and grep test kept; round2-advocate-A.md D7 channel table; round2-advocate-B.md D7 (story files, depth, body hours, labels); round2-advocate-C.md D7 (retrieval and context channels); round3-advocate-A.md INV-002, INV-004, INV-028, INV-029, INV-036; round3-advocate-B.md INV-028, INV-036; round3-advocate-C.md INV-004, INV-028, INV-036, NEW-001, NEW-002; Variant C "Anchoring removal" (invariance fixture) — merged per Change 6 -->
## 8. Estimate agent and anchoring removal

The estimate must not see the scout's first guess, the routing outcome, or any earlier size or effort statement. The mechanism is structural, not an instruction to ignore: the estimate runs in a separate agent whose inputs are built by a deterministic filter and whose tools are confined by a hook. Anchoring evidence is on humans (research F3); applying it to automated estimation is UNVERIFIED, so the back-test reports whether removal changed anything.

**Wave 4 splits in two.** The accuracy job reads everything, as today, and is still routed to a worker tier by the scout's guess; the T1 to T2 fallback is unchanged. The estimate job is new and runs at one fixed tier, whatever the scout guessed. The guess moves to a routing file that only the orchestrator reads and no worker or agent definition names. At the switch (section 9), the guess and the routing outcome are also removed from the accuracy worker's view: the routing clause leaves its job title, the T2 fallback note is added by the orchestrator after the worker returns, and the template comment is deleted.

### Estimate agent

- **Definition.** A new agent file, pinned to the tier that Member users are served (the tier of `issue-worker-t2`, `refs/tiers.md:36`), so it needs no fallback and one model's output is back-tested (O-12). Its job text is neutral: it names no routing condition and no complexity word.
- **Tools.** Read, Grep, Glob and Write. No Bash, so it can run no `gh` and no `git log` (`agents/issue-worker-t1.md:5`, `:28`).
- **Inputs.** Exactly three things, passed as absolute paths in a spawn prompt that carries only the job, repository, issue number, run identifier and those paths:
  - the run's filtered facts file (`estimate-input.md` for this run), written by the deterministic filter;
  - the definitions file at `<skill base>`;
  - the code tree outside `.dev/` and `.claude/`.

  The input list holds no table path, no analysis report, no story file and no earlier run file.
- **Output.** The per-piece breakdown with predicted paths (section 6). The lookup script, not the agent, assigns subsystem ids.
- **Run isolation.** Every run gets fresh run-specific input and output paths and a run identifier. No shared filename is deleted or reused. The allowlist is the exact current input file (the one `.dev/` path it may read), the definitions file and the permitted code roots, never a wildcard over other issues' inputs. The orchestrator publishes only validated output stamped with the current run identifier. Shared-filename deletion could remove another concurrent claim's files (`round3-advocate-C.md` NEW-002), and the Write tool's read-before-overwrite rule would otherwise make the agent read its own earlier breakdown on a re-claim (`round3-advocate-B.md` INV-028).
- **Tool guard.** The agent's frontmatter carries a `PreToolUse` hook, scoped to this one agent (E-24), with a hook script installed with the other hooks under `~/.claude/hooks/`. The hook:
  - refuses any Read, Grep or Glob whose canonical path, or whose default working directory, falls outside the allowlist;
  - constrains searches that give no path, and patterns that escape the allowed roots;
  - refuses symlink traversal outside the allowed roots;
  - refuses any Write except to the current run's output path (`round3-advocate-C.md` NEW-001).

  A deny list is not enough: Grep and Glob default to the working directory, and `.dev/` is mostly tracked, so a Grep with no path reaches 1932 tracked `.dev/issues` files and 79 iteration files (E-15). The guard is unit-tested with sample tool inputs and exercised in one real spawn that shows allowed reads succeed and denied escapes fail. One advocate preferred an instruction plus a transcript audit while the lines are shadow-only (`round3-advocate-A.md` INV-036); the other two adopted the hook. Clay confirms the hook or prefers that option (O-11).

### Input channels

Every channel through which an earlier size, effort or routing statement could reach the estimate, and its rule:

| Channel | Evidence | Rule |
|---|---|---|
| Scout `First guesses` block | `templates/scout-report.md:35-38`; `refs/claim.md:31` | moved to the routing file only the orchestrator reads |
| Worker job titles and the t1 description | `agents/issue-worker-t1.md:21`, `agents/issue-worker-t2.md:21`, `agents/issue-worker-t1.md:3` ("complex claims") | routing clause deleted at the switch; the estimate agent has its own neutral text. Whether a worker sees its own frontmatter description is UNVERIFIED |
| Wave 4 routing text, reached through the rubric link | `refs/claim.md:56`; `templates/issue-summary.md:8` | definitions move to the definitions file |
| T2 fallback note and the template comment "handled a complex claim" | `refs/claim.md:56`; `templates/issue-summary.md:3` | the orchestrator adds the note after the worker returns; the template comment is deleted |
| Effort and complexity lines in the issue body | `templates/issue-feature-complex.md:64-67` | always masked by the filter |
| Complexity issue field, labels, project metadata | `refs/create.md:36`; E-22 | never fetched for the estimate job; size or complexity metadata is excluded even though no size labels exist today |
| Issue title, body, comments, edit history, linked discussions | fetched at `refs/claim.md:27`, read at `refs/claim.md:58`; E-25 | comments with the claim marker or the accuracy-check marker are dropped whole; all other text goes through the filter |
| Iteration story files and plans | `stories/721.md:12` ("complexity: Complex; size: L") | never on the input list; any needed requirement excerpt goes through the filter |
| Earlier run files in `<D>` on a re-claim | Wave 0 reuses `<D>`; `refs/claim.md:43` | off the input list; run-specific paths |
| Analysis reports of the accuracy pass and their depth | `refs/claim.md:60` runs `--depth deep` "when complex" | not on the input list |
| `.dev/` and `.claude/` trees | E-15 | outside the allowlist |
| Bash, `gh`, `git log` | `agents/issue-worker-t1.md:5`, `:28` | no Bash tool |
| Code, docs and code comments; pull request and commit titles and bodies; search and tool results | code tree | read only inside the code tree outside `.dev/` and `.claude/`; tool results confined by the hook |
| Parent conversation, memory, other generated files | spawn context | no inherited context; the input is rebuilt fresh on each run |
| The reference table | section 5 | no table path on the input list |
| Injected session context (SubagentStart hooks) | observed on the probe's own spawn (`invariant-probe.md` INV-036) | accepted residual risk: not issue-specific, but varies with the session mode a user picks; each shadow record stores the mode names |

**The filter.** A deterministic script writes the run's facts file. It masks only a closed list of patterns, pinned by fixtures. The requirement lines of #721's body survive, and `Complexity / size: Complex / L` is masked. Free prose such as "about two days" is an accepted residual, measured by the invariance fixture.

### Tests and accepted residual risks

- A grep test: no worker or estimate-agent definition body, and no file on the estimate agent's input list, contains `First guesses`, "sizes the issue", "complex claim" or the routing reason.
- An invariance fixture: changing only the scout guess, the Complexity field, the body's effort lines, earlier claim comments or the original hours leaves the filtered facts file and the lookup result unchanged, for identical scope and table.
- Filter fixtures as above, plus a precision check of the filter on a fixture set (no requirement line lost).
- The hook tests and the real-spawn test above.
- Accepted residual risks (O-21): allowed source prose and injected session context can still anchor an estimate; free prose that the closed pattern list does not catch. Each shadow record stores the session mode names, and the back-test splits by mode when more than one appears. Total removal of anchoring is not claimed.

Requirements: FR-37 to FR-44.

<!-- Source: Base section 6 (original, restructured) — Wave 5 step 3 label, order test, restated copies and time-basis rule kept; edit-last step 2 corrected to shadow-only; Variant B "Launch rule and the 16-hour line" (both-sides table, probability form, 7 restating files); Variant C "Launch rule and the 16-hour line" (stored level, unknown evidence); round3-advocate-A.md INV-005, INV-026, INV-032, INV-037; round3-advocate-B.md INV-014, INV-026; round3-advocate-C.md INV-026, INV-037 — merged per Change 8 -->
## 9. Launch rule, shadow period and the switch

**The Launch level rule.** The named place is Wave 5 step 3 itself, given a stable label at its start ("Launch level rule") and kept between step 2 and the plan-boundary step, so the order test at `tests/skills/test_issue_protocol.py:895-901` still finds it. #773's setup command cites the label, not a line number. The rule takes a summary path as its input; #773 calls it with an existing summary, and no summary means the unreadable branch, which gives `worktree`. That is one rule, not two.

The rule reads `Type`, `Complexity` and `Effort estimate` from the summary (plus `Estimate basis` only if O-7 needs it). Today's outcomes stay:

- An explicit `--pipeline` value always wins.
- Otherwise an unreadable Type, Complexity or hours gives `worktree`, before the bug check.
- Every readable bug gets `full`.
- A simple or medium feature at or below 16 hours gets `full`.
- A complex feature, or a feature above 16 hours, gets `worktree`.

The rule preserves `none`, plan boundaries, submission permissions, and the stored level of an already launched agent. A re-claim never changes a launched agent's stored level or launch count, never restarts it, and a refreshed estimate never escalates it. The `launch` entry in `worktree.json` stores the estimate and basis behind its level, so the back-test pairs those two and not a re-claim's values (`round3-advocate-A.md` INV-005). Unknown evidence never grants implementation permission.

**Why the new lines start in shadow.** New definitions and an active-time basis change routes even with the cutoff still at 16: dropping the hour bands changes what Complexity means (E-6: five complex claims at 16 hours or less would become simple or medium), the hours come from a different job and are a sum of pieces, and the active-time wording lowers estimates (E-10). Together these would move features from `worktree` to `full` before #772 says what Full means.

**Three steps.**

1. **Shadow.** From the first build commit until the switch, `refs/claim.md:82` and the pinned sentences (`tests/skills/test_issue_protocol.py:895-927`) read Type, Complexity and Effort estimate written exactly as today, by the accuracy worker under today's rubric with today's inputs. The estimate agent's breakdown, the structural class and the lookup result are written only under the shadow breakdown heading and on the `Estimate basis:` line, which no rule reads. They never influence recommendations, tier selection, the chain row, the Level or spec-route. Shadow failures record a failed observation and never stop a claim (section 6). Each claim's shadow lines form a prospective shadow record (section 10). The debate does not fix where shadow records are stored; the design step does, so that the dataset build can read them.
2. **The switch commit.** One commit, made only after #772 has said what Full means (story file). It contains together:
   - the definitions as launch inputs (structural complexity, the simple-medium band of O-5, the time basis);
   - the launch inputs written by the script (section 6, who writes which line), with the breakdown Total as the headline until an arm passes;
   - the removal of the guess and the routing outcome from the accuracy worker (section 8);
   - the cutoff decision (O-10), with its time basis named next to it;
   - every restated copy of the rule. The base source lists `commands/issue.md:43`, `core/HOW-WE-WORK.md:301` and its plugin mirror, `docs/user-guide/commands.md:327`, `docs/designs/sc-issue-claim-pipeline-flag.md` and `docs/designs/sc-issue-command.md`; another source counts 7 restating files with 16 occurrences (E-26). The two counts are not reconciled here, so the switch covers every copy a fresh search finds;
   - the tests, including the pinned sentences.

   Before the switch, Clay approves a before-and-after route table computed over the shadow records: for each claim, the complexity word, the default chain row (and the recommended chain where available), the tier line and the Level, before and after.
3. **Evaluation and adoption.** After the switch, the breakdown Total is the headline until an arm passes the acceptance rule (section 10). Adoption is recorded in the table header (`adopted_arm`) through a reviewed table pull request (section 5). If no arm passes, the breakdown and the basis line ship and the launch rule stays as switched.

**The cutoff names its time basis.** Agent active hours and human-equivalent hours differ (research F5), so keeping "16" while changing the basis changes the rule. Before any change to the line, the back-test reports for features, per arm, a two-by-two table of estimated side against measured side (active time at the primary T) at 16 hours and at each pre-listed candidate cutoff, and lists the features whose estimate and actual fall on different sides. Today the hours clause has not decided a feature's level on its own (E-8), so moving the number alone would change nothing; once complexity loses its hour bands, the 16-hour clause becomes the only hours gate. Routing fixtures cover an explicit override, unreadable bugs and features, readable bugs, and simple, medium and complex features below, at and above the cutoff.

**A probability form** ("`worktree` when the class share above the line exceeds p") is a reported back-test arm only, for classes at or above the floor. It is never a launch input.

**Merge order** for `refs/claim.md`: #774, then #721, then #773 and #891 (story file). Nothing is inserted above the `Stage:`/`Level:` placeholder line of `templates/next-steps.md` (#918).

Requirements: FR-45 to FR-53.

<!-- Source: Base section 7 (original, replaced) — frozen sample file, refusal guard, no external model service kept; Variant B "Back-test design" (arms, measures, acceptance with margin M, threshold sensitivity); round2-advocate-A.md D8; round2-advocate-B.md D8 (evaluable minimum); round2-advocate-C.md D8; round3-advocate-A.md INV-017, INV-018, INV-025, INV-039; round3-advocate-B.md INV-012, INV-018, INV-039; round3-advocate-C.md INV-012, INV-018, INV-039, NEW-004 — merged per Change 9 -->
## 10. Back-test and evaluation

**Primary evaluation.** Prospective shadow records are the recommended primary evaluation: each is written at claim time, so it cannot leak hindsight, but records accumulate slowly. A rolling-origin replay of past claims is secondary, and leave-one-out is a sensitivity row of the replay. All three advocates recommend this order; Clay decides it (O-8).

**Pre-registration.** One file, committed before any estimate is computed, fixes:

- the inclusion rule, the cutoff date and, for replay, the issue list, the raw `gh` JSON, the query text and its SHA-256 hash;
- the exclusion rules, with every excluded issue listed with its reason;
- the idle thresholds and the primary T (O-1);
- the measures and the arms below;
- the candidate cutoffs (O-10);
- the acceptance rule with margin M, the confusion cap and the minimum evaluable coverage (O-9).

A change after measuring has started makes a new version with a reason, and an edit invalidates the earlier run. The measurement script refuses to run when the file is missing or any acceptance field is empty; a missing threshold forbids a pass.

**Arms.**

- Arm 0: the recorded claim estimate (from the `launch` entry of `worktree.json` where one exists, section 9).
- Arm 1: the breakdown Total.
- Arm 2: the whole class rule that would ship: p50 of the most specific key at the floor, then coarser keys, then the breakdown Total. It is adopted for all classes or none.
- Arm 3: the class median alone. Reported only; it has no fallback and cannot ship.
- The probability form of section 9. Reported only.

**Measures.** Per arm, per class and at each T, each with its n:

- the median |log2(estimate/actual)|;
- the share within a factor of 2 and within a factor of 4 (research F4);
- the median signed log2, which is the bias;
- coverage of the stated range;
- agreement of each feature's launch level with the level computed from its actual time;
- launch confusion counts for features on both sides of 16 and of each candidate cutoff (section 9);
- complexity disagreements, and the predicted-versus-actual confusion table on the `complex|not-complex` key;
- the unmapped-path share and the security and data-migration flag rate per class;
- the share of estimates above the claim-to-close wall clock. This needs no transcripts and runs on all 51 completed claims (E-10).

**Acceptance.** An arm is adopted only if, at the primary T, all of these hold:

- its median |log2| error beats arm 0's by at least margin M;
- its bias is closer to zero than arm 0's;
- its launch agreement is no lower than arm 0's;
- the predicted-versus-actual disagreement share is at or below the confusion cap;
- the number of tested issues whose class reaches the floor meets the minimum evaluable coverage.

Below that minimum, the class arm is `not evaluable`. If no arm passes, the breakdown and the class line ship, and the launch rule stays. A decision that flips between idle thresholds is reported as `threshold-sensitive`, and the launch rule does not change on it. Each tested issue is scored under the key the shipped rule would pick from that issue's own training set; a shipped key that was never evaluated ships as thin. The confusion table and its cap are computed on prospective records, which hold paths predicted at claim and actual paths at merge, and each prospective record counts toward the evaluable minimum; a replay confusion table is a sensitivity row only.

**Replay isolation.** A replay never uses a checkout or a worktree of the repository.

- Code is read from a `git archive` export of the last `origin/integration` commit before the claim, in a temporary directory (or with `git show <commit>:<path>`). Clay confirms that the worktree rule does not cover such an export (O-19). The `.dev/` ban still applies inside the export.
- The tool-guard allowlist of section 8 is rooted at the export, because a job's tools otherwise act on the parent session's folder.
- Commit facts are materialized outside the estimator as sanitized, bounded facts, using `git log --until=<claim time>`. The estimator does not run repository-dependent scouting inside the export (`round3-advocate-C.md` NEW-004). If the facts cannot be built, the replay of that issue fails rather than resolving git context elsewhere.
- The pull request search is bounded at the claim time, `merged:<createdAt>..<claim time>`, not post-filtered after a `--limit 200` query (`invariant-probe.md` INV-025).
- The title as of the claim comes from `RENAMED_TITLE_EVENT` history (E-20).
- The body and each comment as of the claim are reconstructible only when `lastEditedAt` is null, or when `includesCreatedEdit` is true and every `userContentEdits` page was read. Every connection is paginated in full. Any other item is unreconstructible, is left out of the primary replay and is counted.
- Rolling origin: each tested issue's table is built only from issues that ended before its claim time.
- Accepted risk: the registry and the definitions file are written today, with knowledge of later paths. Issues whose matched registry entries were added after their claim are reported separately (O-21).

**No external services.** Neither the dataset build nor the back-test calls Jev or any external model service. Re-running the estimate on past issues uses our own agents, and Clay approves that cost first.

Requirements: FR-54 to FR-63.

<!-- Source: Base section 8 (original, updated) — rows #930, #773, #572, #898/#899 updated, existing-test row added; Variant C "Consumer obligations"; story file 721.md "What other issues decide"; round3-advocate-A.md INV-030, INV-032 — merged per Change 10 -->
## 11. Interactions and merge order

| Issue or file | Constraint on #721 |
|---|---|
| #774 | merges first; fixes the "Full implements" sentence (`refs/claim.md:145`) and the test at `tests/skills/test_issue_protocol.py:878-880` |
| #772 | says what Full means; the switch commit, which holds the cutoff decision, waits for it |
| #773 | its setup command writes the Pipeline field; it calls the Launch level rule by its label, with a summary path; merges after #721 |
| #891 | next steps and status moves per stage in Wave 5 (`refs/claim.md:80-94`); merges after #721; current state UNVERIFIED |
| #898, #899 | the same summary template and workflow depth; each keeps the other's fields; #721's breakdown section and its script-readable lines are kept by any change from #899's follow-up, and the other way round; builds are sequenced |
| #776 | reads the summary through the template (`refs/claim.md:55-61`), so the breakdown shows without a second change |
| #572 | the workers `issue-worker-t1`, `-t2` and `-t3` are live and #721 edits them freely; the two issues run in sequence; the estimate agent is a new file; #572's user map for the workers points to `sc-issue-protocol`, not to a frozen copy |
| #918 | the `Stage:` and `Level:` lines of `templates/next-steps.md` keep their position (lines 6 and 7 in finished claims); if Wave 5 changes how it recommends a level, only the copy changes, not the launched line |
| #923 | one shared definition of complexity, "subsystem" and time (section 7); #721's owner reads #923's factor list first; if #923 has none, #721 defines and #923 adopts |
| #921 | must not invent its own complexity words and does not edit the rubric; #721 keeps `refs/claim.md` |
| #930 | never parses the hours line or depends on its format; until O-17 is settled it uses the plan task count; for progress or permission it reads explicit launch and return state fields such as `pipeline_level` and `launch_status` (`SKILL.md:124,131`), never hours; current state UNVERIFIED |
| #602 | owns the confidence-score vocabulary if the back-test reuses it |
| #611 | Jev rules: public repository only, a fresh grant per live run; precedent only |
| `tests/skills/test_issue_protocol.py:972-983` | fails when any file under the skill folder contains `src/superclaude/`; the registry therefore lives in the repository (section 7) |

Requirements: FR-35, FR-45, FR-52.

<!-- Source: Base section 9 (original, rebuilt) — FR-1..FR-28 renumbered into groups; Variant B FR-1..FR-22; Variant C FR-1..FR-10; round2-advocate-{A,B,C}.md D1-D8 as amended in round3-advocate-{A,B,C}.md; invariant-probe.md Resolution Log and NEW-001..NEW-005 — rebuilt per Change 11 -->
## 12. Requirements

Each requirement is testable; a test or a review step can show it false. "Owner value" means a value Clay sets under section 13.

**Dataset**

- **FR-1** Every population issue has exactly one record with every field of section 4. A schema test fails on a missing field, an unknown `schema_version` or a duplicate `record_key`.
- **FR-2** Included plus excluded records equal the population count. Each exclusion and each rejection has exactly one reason from a fixed list and appears in the exclusion or rejects ledger with its locator.
- **FR-3** Each record names its `start_kind`. In a fixture, the start is the earliest listed event, and the list order changes only which event is named on a tie. A start before the claim comment carries `pre-claim`; a first-commit start carries `start=first-commit`; a claim comment whose `updatedAt` differs from `createdAt` is flagged.
- **FR-4** Each record names its `end_kind` and the link channel of each merged pull request. An issue with no linked merged pull request is in the close-only population and in no merge-population statistic. An issue with ambiguous linkage has a null authoritative end.
- **FR-5** In a fixture, two overlapping sessions of one issue give the union of their intervals as active time and the sum as agent-hours, and a gap longer than T adds exactly T.
- **FR-6** The dataset header holds the gap rule and every idle threshold before any active time is computed, and every record has active hours at each threshold (the research example is 5, 15 and 30 minutes; the list is an owner value).
- **FR-7** A fixture with missing or partial transcripts keeps null authoritative active hours through aggregation; no elapsed hours, zero, transcript lifetime or heartbeat value is substituted.
- **FR-8** A stub adapter added in a test is aggregated with no change to the aggregation code.
- **FR-9** Rebuilding twice from the same stored query text, raw JSON and policies gives byte-identical dataset and table files; the stored raw JSON matches its stored SHA-256.
- **FR-10** Every connection is paginated in full. A fixture pull request with more than 100 files yields its full file list. A truncated enumeration fails publication.
- **FR-11** One path normalizer with the registry's `ignore` list is applied to predicted and merged paths. In a registered repository, a test fails when any path of a dataset pull request is neither mapped, ignored nor listed as unmapped.
- **FR-12** Every record whose claim estimate exceeds its claim-to-close wall clock is flagged; records that break the single-agent, pre-claim or re-claim assumptions are flagged, not dropped.
- **FR-13** The evidence report names every thin class, the number of issues each source reaches, and every UNVERIFIED source.
- **FR-14** The table gives n, p25, p50, p75, the chosen range quantile, and the observed minimum and maximum per class key and idle threshold. It contains no issue number and no stored `thin` field.

**Estimate**

- **FR-15** A rendered summary contains `Effort estimate:` exactly once, matching `^- Effort estimate: [0-9]+(\.[0-9]+)? hours$` with nothing after `hours`, in every phase; no fixture in any phase yields a non-numeric value.
- **FR-16** A summary with two `Effort estimate:` lines or two `Complexity:` lines fails validation. A legacy summary with neither the breakdown section nor the `Estimate basis:` line still parses.
- **FR-17** A breakdown with no piece, or with any piece whose hours are missing, empty, zero, negative or non-numeric, is invalid.
- **FR-18** The lookup script computes `Total:` with exact decimal arithmetic. A fixture of pieces 4.4, 5.7, 5.3 and 0.6 gives a Total of exactly 16, which the rule reads as "16 hours or less". A piece with two or more decimal places is accepted.
- **FR-19** `Total:` equals the sum of the pieces in every phase and is never scaled. Changing only the table leaves every piece unchanged. The estimate agent's input list contains no table path.
- **FR-20** The headline follows the phase table of section 6: in phase 1 it equals the value the accuracy worker writes today; in phase 2 it equals `Total:`; in phase 3 it equals the p50 of the most specific key at or above the floor, else a coarser key, else `Total:`. The same inputs give the same complexity word and headline on two runs.
- **FR-21** `Estimate basis:` uses only the forms listed in section 6, and prints the table's snapshot date and source commit whenever a table was read.
- **FR-22** A Total outside the class range adds exactly one `Estimate check:` line, and the headline is the same with or without it.
- **FR-23** For a class below the floor, the basis shows n only at n of 1 or 2, n and the observed minimum and maximum at n of 3 or more, and `no records for class <key>` at n=0 on every key. No thin class shows a median or a quantile, and none supplies the headline. With the floor unset, every class is thin.
- **FR-24** `templates/claim-comment.md` and `templates/next-steps.md` print the headline copied from the summary and no breakdown line.
- **FR-25** In phase 1, a fixture with an invalid breakdown, a failed filter, a failed scope discovery or an unavailable estimate agent completes the claim with the same Type, Complexity, Effort estimate, spec-route and Level as without the new path, and records a failed observation with its cause.
- **FR-26** The line owners follow the table of section 6 for each phase. In phase 2 and phase 3 fixtures, `Complexity:` and `Effort estimate:` are the lookup script's values, and `spec-route:` is the value the orchestrator derives from them.

**Definitions**

- **FR-27** In installed primitives, the subsystem definition and the complexity rules appear only in the definitions file; a grep test fails when `refs/claim.md`, `refs/create.md`, either worker or the estimate agent restates them.
- **FR-28** Count fixtures pass: one folder under one entry counts 1; a source, its test, its sync copy and its mirror count 1; two entries in one folder count 2; an unmatched path is listed as `unmapped:<top folder>`; a `restates` path counts 0 only when the change also touches a source whose relationship to it is recorded, and 1 otherwise.
- **FR-29** Every registry entry has a non-empty name, capability, boundary and at least one path prefix (a validation test). Subsystem ids come from longest-prefix matching in the lookup script; no worker output field supplies an id.
- **FR-30** With no registry at the fixed path, or an invalid one, a fixture claim produces exactly today's Complexity and Effort lines and the basis `no subsystem registry for <repo>`.
- **FR-31** A verified scope with zero predicted paths gives `not-complex` and the basis `no predicted paths`; a failed scope discovery never gives `not-complex`.
- **FR-32** (if O-4 (a) is chosen) Complex is computed from the entry count and the two flags only: a facts fixture that changes only hours never changes complex versus not complex.
- **FR-33** (if O-4 (a) is chosen) The class key is issue type plus `complex|not-complex`. In every case, no class key reads a recorded complexity label, and past records and new claims go through the same lookup function.
- **FR-34** A registry pull request prints, for every completed claim in the dataset, its entry count, complexity word, Level and chain row; a regression fixture lists the completed complex claims whose paths map to one entry.
- **FR-35** No file under the skill folder contains `src/superclaude/`; `tests/skills/test_issue_protocol.py:972-983` passes; the registry file is in the repository, not the skill folder.
- **FR-36** The definitions file states that hours mean active working time at the frozen T.

**Anchoring**

- **FR-37** No worker or estimate-agent definition body, and no file on the estimate agent's input list, contains `First guesses`, "sizes the issue", "complex claim" or the routing reason (grep test).
- **FR-38** The estimate agent's spawn prompt carries only the job, repository, issue number, run identifier and absolute input paths.
- **FR-39** Invariance fixture: changing only the scout guess, the Complexity field, the body's effort lines, earlier marked comments or the original hours leaves the filtered facts file byte-identical and the lookup result unchanged.
- **FR-40** Filter fixtures: the requirement lines of #721's body survive; `Complexity / size: Complex / L` is masked; the body's `Effort Estimate (hours)` line is masked; claim-marker and accuracy-marker comments are dropped whole. The filter's precision on the fixture set is reported.
- **FR-41** Tier routing of the accuracy job reads the routing file; the existing T1 fallback tests pass unchanged.
- **FR-42** The estimate agent's tools are Read, Grep, Glob and Write, with no Bash. Its `PreToolUse` hook refuses, in unit tests, a Read, Grep or Glob outside the allowlist (including a search with no path, an escaping pattern and a symlink) and a Write to any path but the current run's output; one real spawn shows an allowed read succeeding and a denied escape failing.
- **FR-43** Each run uses run-specific input and output paths and a run identifier; the allowlist contains no wildcard; output without the current run identifier is never published; no run deletes another run's files.
- **FR-44** Each shadow record stores the session mode names injected into the estimate agent.

**Launch and switch**

- **FR-45** `refs/claim.md` has exactly one Launch level rule label, at the start of Wave 5 step 3, between step 2 and the plan-boundary step; the order test at `tests/skills/test_issue_protocol.py:895-901` passes. #773's text cites the label. The rule takes a summary path; with no summary it gives `worktree`.
- **FR-46** Until the switch commit, `tests/skills/test_issue_protocol.py:895-927` passes without being edited, and a fixture that changes only shadow lines leaves Type, Complexity, Effort estimate, spec-route, tier line, chain row and Level unchanged.
- **FR-47** The switch is one commit, made after #772 merges, that contains the definitions as launch inputs, the script-written launch inputs, the removal of the guess from the accuracy worker, the cutoff decision, every restated copy of the rule and their tests.
- **FR-48** Before the switch commit, a before-and-after route table over the shadow records exists, listing per claim the complexity word, chain row, tier line and Level, and Clay's written approval of it is recorded.
- **FR-49** The rule names its time basis next to the cutoff.
- **FR-50** Routing fixtures cover an explicit override, an unreadable bug, an unreadable feature, a readable bug, and simple, medium and complex features below, at and above the cutoff, with the outcomes of section 9.
- **FR-51** A re-claim fixture keeps an existing agent's stored level and launch count, restarts nothing, and grants no new permission; the `launch` entry of `worktree.json` stores the estimate and basis behind its level.
- **FR-52** Nothing is inserted above the `Stage:`/`Level:` placeholder line of `templates/next-steps.md`.
- **FR-53** The both-sides table at 16 hours and at each candidate cutoff exists for every arm before any edit to the line.

**Back-test**

- **FR-54** The measurement script refuses to run when the pre-registration file is missing or any of its acceptance fields (margin M, confusion cap, minimum evaluable coverage, primary T) is empty.
- **FR-55** The pre-registration file is committed before any estimate exists; a later edit creates a new version with a reason and marks earlier runs invalid.
- **FR-56** A leakage test confirms that no estimator input of a tested issue is dated after its claim time. A replay fixture runs only in an export with an export-rooted allowlist, `--until=<claim time>`, a pull request search bounded at the claim time, and commit facts built outside the estimator.
- **FR-57** An item counts as reconstructible only when `lastEditedAt` is null, or `includesCreatedEdit` is true and every edit page was read; its title comes from rename events. Other items are excluded from the primary replay and counted.
- **FR-58** The report gives every measure per arm, class and threshold with n, and a verdict of pass, fail or `not evaluable` against the pre-registered rule; a decision that flips between thresholds is marked `threshold-sensitive`.
- **FR-59** Only an arm that passes every acceptance condition of section 10 is adopted; the adopted arm is the whole shipping rule, for all classes or none; when none passes, the launch rule is unchanged by the back-test.
- **FR-60** Each tested issue is scored under the key the shipped rule picks from its own training set; a shipped key that was never evaluated is shipped as thin.
- **FR-61** The predicted-versus-actual confusion table on `complex|not-complex` is computed on prospective records; when its disagreement share exceeds the cap, the class arm fails.
- **FR-62** Neither the dataset build nor the back-test calls Jev or any external model service.
- **FR-63** In the replay, each tested issue's table comes only from issues that ended before its claim time; leave-one-out results appear as a separate sensitivity row.

**Operations and safety**

- **FR-64** The table is read only from `<skill base>/data/`; no claim reads the per-record dataset; no claim rebuilds the table.
- **FR-65** The table header contains every field listed in section 5; a table missing one fails validation and counts as no table.
- **FR-66** Nothing under `src/` changes before Clay approves the dataset snapshot and this proposal in writing; the approval names the snapshot and the proposal version.
- **FR-67** A test fails when the hash of the IronClaude registry differs from the shipped table's `registry_sha256`.
- **FR-68** The lookup reads and validates the table once per claim. A missing, invalid, unsupported or hash-mismatched table, or an origin repository not in `repositories_covered` (compared case-insensitively), gives no class, and the basis names the cause.
- **FR-69** A rebuilt table has an empty `adopted_arm` until it passes the acceptance rule again; its pull request prints every changed class key and p50 value.
- **FR-70** All edits land in `src/superclaude/`; `make sync-dev` and `make verify-sync` pass; no installed primitive gains a `src/superclaude/` path.
- **FR-71** No record contains a transcript body or a credential; raw transcripts stay on the local host.

<!-- Source: Base section 10 decisions D-1..D-11 (original, rebuilt); Variant B D1..D13; Variant C closing paragraph; round2-advocate-{A,B}.md D3, D7; round3-advocate-A.md owner decisions (INV-014, INV-036, INV-039); round3-advocate-B.md INV-014, INV-038; round3-advocate-C.md INV-007, INV-014, INV-039; invariant-probe.md Resolution Log; story file "Decided for this work" — rebuilt per Change 12 -->
## 13. Decisions for Clay

Each decision gives the question, the options, the advocates' recommendation where they made one, and what it changes. A recommendation is not a decision. No value is proposed where the sources proposed none.

| ID | Question | Options | Recommendation in the debate | What it changes |
|---|---|---|---|---|
| O-1 | Which idle threshold T is primary, and which thresholds are reported? | any list; the research example is 5, 15 and 30 minutes (research F9) | none on the value | active hours, the acceptance check (made at the primary T), the time basis of the cutoff |
| O-2 | Which clock end is primary? | the merge of the last linked pull request, or `closedAt` | merge primary, with `closedAt` beside it and close-only issues as their own population (`round2-advocate-B.md` changed verdict C-005; scoring matrix) | every elapsed and active figure, and which population is used |
| O-3 | What is the thin-evidence floor? | one named constant; research F1 says 10 to 15 items give an order of magnitude, not a precise percentile | none; an earlier fixed value of 10 was withdrawn as hard-coded | which classes are thin; with the floor unset every class is thin |
| O-4 | Does complexity lose its hour bands, with Complex becoming structural? | (a) yes: Complex is two or more entries or a flag; (b) a structural size fact split at a fitted cut; (c) two words with every consumer remapped | (a), by all three advocates (`round3-advocate-A.md`, `round3-advocate-B.md` and `round3-advocate-C.md`, INV-014) | the meaning of Complexity at the switch, routes of single-entry work, the class key |
| O-5 | Where is the simple-medium band on the breakdown Total, on the active-time basis? | any band; one advocate recommends 4 hours | 4 hours (`round3-advocate-A.md` INV-014); another advocate says decide it with the 16-hour line, since 4 hours only restates past labelling (`round3-advocate-B.md` INV-014) | the chain row, the tier line and spec-route for not-complex work |
| O-6 | Which range quantiles does the class line show? | p25-p75; a higher quantile (the research cites 85th-percentile practice, F2) | none | the class range, the `Estimate check:` trigger, the coverage measure |
| O-7 | Do claims with no adopted class, or a thin class, get their own launch clause? | (a) none: the breakdown Total routes like any number; (b) an explicit conservative clause, with its own case for bugs | the debate requires (b), if wanted, to be its own Launch level rule clause approved by Clay (`round2-advocate-A.md` D3, `round2-advocate-B.md` D3) | whether `Estimate basis` becomes a launch input |
| O-8 | Which evaluation is primary? | (a) prospective shadow records; (b) rolling-origin replay | (a) primary, (b) as a sensitivity row (all three advocates) | how long until an arm can pass; leakage exposure |
| O-9 | What are the acceptance values: margin M, the confusion cap (maximum predicted-versus-actual disagreement share), and the minimum evaluable coverage? | any values, fixed before the first run | none | whether any arm can pass; `not evaluable` outcomes |
| O-10 | After #772 says what Full means: does the 16-hour line stay or move, on which time basis, and which candidate cutoffs are pre-listed? | stay; move to a tested value; the probability form is a reported arm only | decide in the same approval as O-5 (`round3-advocate-B.md` INV-014) | the cutoff in the switch commit and every restated copy |
| O-11 | How is the estimate agent's path ban enforced? | (a) instruction plus an audit of the job's tool calls in transcripts (transcript retention UNVERIFIED), the rest an accepted risk; (b) the per-agent `PreToolUse` hook | (b), adopted by two advocates (`round3-advocate-B.md`, `round3-advocate-C.md` INV-036); one preferred (a) while shadow-only and (b) before the switch if the audit finds a `.dev/` read (`round3-advocate-A.md` INV-036) | whether isolation is mechanical; build cost of one hook script |
| O-12 | Which tier runs the estimate agent? | the tier served to Member users (that of `issue-worker-t2`); another tier with a fallback | the Member-user tier, so no fallback is needed and one model's output is back-tested (`round3-advocate-A.md` INV-029) | estimate quality and which output the back-test validates |
| O-13 | After the switch, what happens on an invalid breakdown? | retry once, then STOP `E-WORKER-NO-OUTPUT` (`refs/claim.md:64`); another policy | retry once then STOP (`round3-advocate-A.md`, `round3-advocate-B.md` INV-007); a separately approved policy (`round3-advocate-C.md` INV-007) | whether a bad estimate can stop a claim |
| O-14 | Does create mode's depth-to-Complexity map change? | point it at the same definition; relabel its value "filing depth" or "documentation depth" | none | `refs/create.md:36` and the Complexity issue field |
| O-15 | Which IronbellyOrg repositories are in scope? | IronClaude only; others named by Clay (none queried) | none | the population, `repositories_covered`, which repositories need a registry |
| O-16 | Is a later, audited Jev yes-or-no question (for example "more than one subsystem?") worth running under a #611 grant? | yes later; no | none; no live call in this work | nothing in this work |
| O-17 | Does the claim keep a separate hours number, or adopt #923's band? | keep; adopt the band | none | #930's source and the summary format |
| O-18 | Who rebuilds the table and the registry, how often, and with which retry bound for acquisition? | any cadence and owner; any bound | none | staleness, the registry-hash test, publication failures |
| O-19 | Is a `git archive` export in a temporary directory outside the project worktree rule? | confirm; refuse (then replay reads only through `git show`) | confirm requested (`round3-advocate-A.md` INV-039) | how the replay reads historical code |
| O-20 | Which issue was the original "one folder rated complex" case? | name it; leave the fixture to the identified cases of E-18 | Clay names it if he knows it (`round3-advocate-B.md` INV-038) | the regression fixture |
| O-21 | Which residual risks are accepted? | each risk marked "accepted residual" in section 14 | the advocates accept them with the detection stated there | what the spec does not claim to prevent |

**Approvals at gates** (each is a recorded written approval, not a choice among options):

- the evidence and this proposal, before any `src/` change (FR-66);
- each registry, with its per-claim table (FR-34);
- the before-and-after route table, before the switch commit (FR-48);
- the cost of re-running estimates on past issues (section 10).

**Already decided by the story** (read only; from `.dev/iterations/iteration-3/stories/721.md`, "Decided for this work" and "What other issues decide"):

- The Pipeline default is computed in one named place in `claim.md` that #773 calls.
- The 16-hour line is edited last, after #772 says what Full means.
- Merge order for `claim.md`: #774, then #721, then #773 and #891; this is recorded in the pull request.
- Effort is measured as active working time, not wall-clock time; a per-piece hours breakdown is required; the detail worker is no longer told the first complexity guess; "subsystem" is defined.
- #923 shares one definition of complexity, "subsystem" and time; #721's owner reads #923's factor list first, and if #923 has none, #721 defines and #923 adopts.
- #899's follow-up keeps #721's per-piece breakdown field and the other way round; builds are sequenced.
- #572 records "keep" for the three issue workers; #721 edits them freely; they run in sequence.
- #918's `Stage:` and `Level:` lines keep their position.
- #930 does not parse the hours line; until O-17 is decided it uses the plan task count.
- #921 does not edit the rubric.
- #602 owns the confidence-score vocabulary; Jev experiments are precedent only, with the data-sharing permission and cost approval decided once.
- Plan approval: the agent stops after its plan and after its findings or proposal.

<!-- Source: Base section 10 risks (original, rebuilt); Variant B "Risks, failure modes"; Variant C "Risks and open decisions"; invariant-probe.md INV-001..INV-040 and Resolution Log (accepted risks); diff-analysis.md A-001, A-003 — rebuilt per Change 13; likelihood ratings are the merge's judgement -->
## 14. Risks

Likelihood is the merge's judgement (High, Medium or Low), not a measured value. "Accepted residual" marks a risk that the debate accepted rather than removed; Clay confirms it under O-21.

| ID | Risk | Likelihood (merge's judgement) | Impact | Mitigation | Owner decision |
|---|---|---|---|---|---|
| R-1 | Complex and Bug classes are thin by construction (E-1, E-4) | High | no class is adopted for them; the breakdown Total stays their headline | coarser keys, thin-class output, minimum evaluable coverage and `not evaluable` (sections 6, 10) | O-3, O-9 |
| R-2 | Old transcripts and Orca history are gone or never existed, so active time exists only for recent work (E-13: transcripts from 2026-11-16) | High | few records with active hours; the back-test leans on prospective records | null on partial coverage, per-source coverage counts, prospective records as the primary evaluation (sections 4, 10) | O-8 |
| R-3 | Sessions cannot be attributed to one issue reliably (UNVERIFIED) | Medium | wrong or missing active hours | attribution is a coverage field; null when absent (section 4) | none |
| R-4 | The sample is small and young, and the process changed within its 24 days (E-3; `diff-analysis.md` A-001) | High | a distribution that describes a process that no longer exists | rolling origin, results reported by date, prospective records (section 10) | O-8 |
| R-5 | Classes keyed on old labels inherit their upward bias (E-7, E-10) | Low after mitigation | inflated class figures | no class key uses a recorded label (section 7) | none |
| R-6 | Parallel agents push summed agent-hours above wall clock | Medium | a void upper-bound check for that record | union for active time; summed hours reported apart; records flagged (section 4) | none |
| R-7 | A table from one repository misleads in another | Medium | wrong class figures elsewhere | `repositories_covered` refusal; no registry means today's behaviour (sections 5, 7) | O-15 |
| R-8 | The registry's granularity decides routes more than the work does (E-18) | High | one-folder work rated complex, or the reverse | registry review with the per-claim table and Clay's approval; the regression fixture (section 7) | O-20 |
| R-9 | Accepted residual: allowed source prose and injected session context still anchor estimates | Medium | biased estimates that pass every filter test | mode names on each shadow record; split by mode; invariance fixture (section 8) | O-21 |
| R-10 | The filter masks requirement lines, or misses free prose such as "about two days" (the latter an accepted residual) | Medium | lost requirements, or a leaked anchor | closed pattern list, fixtures, precision check (section 8) | O-21 |
| R-11 | The tool guard does not hold in practice | Low | the estimate agent reads `.dev/` or other claims' summaries | unit tests and a real-spawn test (section 8) | O-11 |
| R-12 | Accepted residual: the installed table is stale or missing (no `--force`, delete-then-copy, files left by sync-dev) | Medium | a claim reads an old table or none | date and commit on the basis line; validation and pinning; `make verify-sync` (section 5) | O-21 |
| R-13 | Restated copies of the launch rule drift until the switch | Medium | contradictory documentation | one switch commit with every copy (section 9) | none |
| R-14 | Once the table drives the level, plan-only launches stretch elapsed time | Medium | elapsed-time classes drift upward | active time, which is immune, is the basis (section 4) | O-1 |
| R-15 | File conflicts on the shared claim files with #774, #899, #572, #773, #918, #923 and #930 | Medium | merge conflicts or a lost field | merge order and the interactions table (section 11) | none |
| R-16 | The active-time basis lowers estimates and moves routes and chains at the switch | High | features move from `worktree` to `full`; medium work moves to the quick chain | shadow until the switch; Clay approves the route table; band and cutoff decided together (section 9) | O-5, O-10 |
| R-17 | Accepted residual: replay uses a registry and definitions written today | Medium | replay results look better than reality | prospective records primary; issues whose entries were added after their claim reported separately (section 10) | O-8, O-21 |
| R-18 | Accepted residual: capability splits and the two flags still make some one-folder work complex | Medium | the original failure recurs in reviewed cases | flag rate per class reported (section 7) | O-21 |
| R-19 | The recorded-estimate arm is small because the claim flow is recent | High | a weak baseline for the acceptance rule | the wall-clock bound measure on all 51 completed claims (section 10) | none |
| R-20 | Prospective records accumulate slowly | High | no arm can pass for a long time | replay as a sensitivity row; `not evaluable` instead of a forced verdict (section 10) | O-8, O-9 |
| R-21 | Estimates come from a different model for some users | Low after mitigation | the back-test validates output that some users never get | the estimate agent pinned to one tier (section 8) | O-12 |
| R-22 | A shadow-path failure changes claim outcomes | Low after mitigation | the shadow phase alters behaviour it must not alter | failures record an observation and never stop a claim (section 6) | O-13 |

<!-- Source: new section per Change 14 (pass-2 clarity finding L4 in base-selection.md: terms used without definition); definitions drawn from seed-brief.md, enrichment/research-deep.md, the story file and the sections above -->
## 15. Glossary

- **Active time**: working time rebuilt from event gaps, where each gap counts up to the idle threshold T and the rest is idle (section 4).
- **Arm**: one estimating rule compared in the back-test (section 10).
- **Clay**: the owner of #721, who approves the evidence, the proposal and every owner decision.
- **Class key**: the label that picks a reference class in the table; here, issue type plus `complex|not-complex`.
- **Floor**: the thin-evidence floor, the smallest n at which a class figure is used (O-3).
- **Full, `full`, `worktree`, `none`**: launch levels of the claimed agent. Under today's rule a feature at or under the 16-hour line gets `full` (it also builds) and one over it gets `worktree` (it only plans); #772 settles what Full means.
- **Jev**: an external typed decision service that answers yes-or-no and choice questions with a probability per option (research F8); not used in this work.
- **Launch level rule**: the one named place in Wave 5 step 3 of `refs/claim.md` that picks the default launch level.
- **Leave-one-out**: building each tested issue's table from every other issue; a sensitivity row here.
- **Member users**: users whose role receives an error for the higher tier and are served the `issue-worker-t2` tier (`refs/tiers.md:36`).
- **METR**: an outside research group whose "time horizon" measures human task time, not agent time (research F5).
- **p25, p50, p75**: the 25th, 50th (median) and 75th percentiles of a class.
- **Prospective shadow record**: the shadow lines of one claim, kept with the paths actually merged later; the primary evaluation data.
- **Registry**: the repository's subsystem registry of entries and path prefixes (section 7).
- **Rolling origin**: building each tested issue's table only from issues that ended before its claim.
- **Scout**: the first lookup worker of a claim, which writes `scout.md` and today a first complexity guess.
- **Shadow**: the phase in which new estimate lines are written on every claim but no rule reads them (section 9).
- **Switch**: the one reviewed commit, after #772, that makes the new lines launch inputs (section 9).
- **T**: the idle threshold of the active-time rule.
- **T1 and T2**: the claim's worker tiers, `issue-worker-t1` (complex claims today) and `issue-worker-t2` (simple and medium claims); the T1 to T2 fallback sends Member users' tier-1 work to `issue-worker-t2`.
- **Wave 4**: the claim step in which a worker checks the issue's accuracy and writes the summary with complexity and effort.
- **Wave 5**: the claim step that writes the next steps and, in step 3, picks the launch level.

<!-- Source: invariant-probe.md (findings table and Resolution Log); round3-advocate-C.md section 3 (NEW-001..NEW-005); base-selection.md; refactor-plan.md "Changes NOT Being Made" — new appendix per Change 15 -->
## Appendix A. Traceability

### Findings to sections

Every HIGH finding of the invariant probe and every new item raised in Round 3, with the rule it produced. MEDIUM and LOW findings are cited inline at the rule they produced.

| Finding | Severity | Resolution type (Resolution Log) | Section | Requirements |
|---|---|---|---|---|
| INV-001 registry version against table keys | HIGH | ADOPT | 5 | FR-65, FR-67, FR-68 |
| INV-006 repository with no registry | HIGH | ADOPT | 7 | FR-30 |
| INV-013 headline never non-numeric | HIGH (addressed in Round 2) | — | 6 | FR-15 |
| INV-014 three words from a structural count | HIGH | ADOPT + OWNER-DECISION | 7, 13 | FR-32, FR-33; O-4, O-5 |
| INV-018 predicted and actual paths from different sets | HIGH | ADOPT | 4, 7, 10 | FR-11, FR-61 |
| INV-026 new definitions change routes before the edit-last step | HIGH | ADOPT | 6, 9 | FR-20, FR-46, FR-47, FR-48 |
| INV-028 an estimate job limited to two files cannot predict paths | HIGH | ADOPT | 8 | FR-19, FR-29, FR-42, FR-43 |
| INV-036 the job and the filter remove anchoring | HIGH | ADOPT + ACCEPTED-RISK | 8, 14 | FR-37 to FR-44; O-11, O-21 |
| INV-037 the interim headline changes no launch route | HIGH | ADOPT | 6, 9 | FR-20, FR-46 |
| INV-038 structural count prevents the one-folder failure | HIGH | ADOPT + ACCEPTED-RISK | 7, 14 | FR-28, FR-34; O-20, O-21 |
| INV-039 replay with edit history avoids leakage | HIGH | ADOPT + OWNER-DECISION + ACCEPTED-RISK | 10, 13 | FR-56, FR-57, FR-63; O-8, O-19 |
| NEW-001 Write left unrestricted by a read-only guard | HIGH | carried as a requirement | 8 | FR-42 |
| NEW-002 shared deletion can remove a concurrent claim's files | HIGH | carried as a requirement | 8 | FR-43 |
| NEW-003 unconditional `restates` suppression | MEDIUM | carried as a requirement | 7 | FR-28 |
| NEW-004 export isolation plus repository-dependent scouting | HIGH | carried as a requirement | 10 | FR-56 |
| NEW-005 one-decimal validator rejects valid estimates | MEDIUM | carried as a requirement | 6 | FR-18 |

### Positions withdrawn in the debate

These positions appeared in a variant or an earlier round and were withdrawn, conceded or superseded. They are not part of this specification.

- Pieces written `not separately measured`, and `Effort estimate: unavailable hours` when no data exists (withdrawn in Round 2: bugs would lose `full`, and the issue requires a per-piece hours breakdown).
- The class median always as the total, before any back-test (withdrawn; the whole rule must pass the acceptance gate first).
- A class p50 headline fixed before any back-test (conceded; replaced by the three-phase headline).
- A project-relative snapshot with an atomic `current.json` pointer, read at claim time (withdrawn; claims in other projects would find no table).
- Runtime pointer and concurrent-refresh machinery (not needed for a git-versioned table; install atomicity kept as an accepted risk).
- A descriptive median for a thin class (withdrawn; it exposes the point statistic barred from routing).
- Replay on a checkout of `origin/integration` (conceded).
- An estimator that reads the issue body and comments unfiltered (conceded; replaced by the filtered channel table).
- The probability form as a launch input (conceded; a reported arm only).
- Masking the body's effort lines as optional (withdrawn; always masked).
- A hard-coded floor of 10 (conceded; one named constant set by Clay).
- "The interim headline changes no launch route" (withdrawn in Round 3).
- Labelling the breakdown-Total fallback `thin evidence` (conceded; the basis reads `no adopted reference class: worker breakdown total`).
- "Hours never change the complexity word" for all three words (narrowed in Round 3 to complex versus not complex).
- A one-decimal limit on pieces (superseded by NEW-005).
- Unconditional `restates` suppression (superseded by NEW-003).
- Deleting shared `estimate-input.md` and output filenames before a spawn, and a wildcard allowlist over all issues' inputs (superseded by NEW-002 and run-specific paths).
- A STOP on an invalid breakdown during the shadow phase (rejected in Round 3).
- Treating an item as unreconstructible when its oldest `editedAt` differs from `createdAt` (replaced by the `includesCreatedEdit` rule).
- Masking analysis depth markers or fixing the accuracy job's depth (superseded in Round 3: no analysis report is on the estimate agent's input list).
- "Labels need no rule" (rejected in Round 2: size or complexity metadata is excluded even though no size labels exist today).
- "Git is the atomic publish" as a guarantee about the installed files (rejected; delete-then-copy is an accepted risk).
- The injected session context being "the same on every spawn" (refuted in Round 3; it varies with the session mode).

