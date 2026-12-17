# Reflect report: pre-design review of the regenerated story 761 build plan (Revision 1)

- Plan under review: `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md` (cited `plan:N`). It replaces the first plan `TASK-WF-design-20261128-224722`, whose review (`.dev/reflect/pre-design-20261128225158/REPORT.md`) found 8 Blocking findings.
- Spec under review: `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/source.md` (the design plus section 9 "Revision 1", cited `source.md:N`).
- Governing card for every finding: `adversarial/merged-review-card.md` (ids M2-01 to M2-21). This report renders it; the card holds the full recommendation detail for M2-01, M2-02 and M2-05.

```yaml
contract_version: 1.9.0
status: partial
verdict: FAIL
mode: pre
tier_reached: 2
confidence_calibrated: 0.81
citations_total: 117
citations_revalidated: 117
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
finding_counts: {blocking: 2, label_high: 0, medium: 10, note: 9}
```

## Verdict

FAIL. Six of the eight earlier blocking findings are resolved (M-01, M-02, M-03, M-05, M-07, M-08). M-04 and M-06 are still open, each on one clause, and none regressed. Two findings are Blocking now. Convergence between the two reviewers after the debate was 0.95 (36 of 38 points agreed). The advocates, the fault-finder and the reviewers share a model class, so agreement was not counted as proof without a line read in the files.

Evidence tags in brackets (`[E-nn]`) point to the Evidence table below.

## Blocking findings

| id | grade | what is wrong | evidence | what changes if fixed |
|---|---|---|---|---|
| M2-01 | Blocking (Decision) | Task 4 makes story step 9 wait for a P2 block in "the end section of the draft". P2 is written into the final file, and the draft must stay identical to the hash Clay approved. The source says only "the end section"; the plan added "of the draft", so the plan introduced the error. | [E-03, E-04, E-11]; source.md:34, 40, 97, 101-102 | The step 9 precondition that Task 4 writes into `next-steps.md` can be true. Edits: plan:88 and plan:91 (card detail M2-01). |
| M2-02 | Blocking (Decision) | The resume rule appends the hash line at the end of a task (plan:28), but the executor reviews the task and then runs a fix pass that can edit the same sections. At the next task's start the sections differ from the last hash line and lie outside its write set, so the run stops for Clay without any crash. Found by the independent fault-finder; neither reviewer raised it. Confidence 60: it falls to Medium if the executor's fixer re-appends the hash line, which was not checked. | [E-01, E-13]; plan:44, 51, 421; `SKILL.md:135, 137, 146, 151` and `retry.md:135` of the implement protocol (cited in the card) | The build no longer halts on an ordinary fix pass. Edits: two on plan:28 (card detail M2-02). |

## Medium findings (warnings, never repaired by Wave 4R)

| id | what is wrong | evidence |
|---|---|---|
| M2-03 | The `Writes` lists omit sections that tasks fill (Task 2 and Task 27 `search-scope`, Task 3 `register`, Task 18 `search-scope`, Task 22 the `simplification` field of 14 gaps, Task 27 cannot write `conflicts`, `story-lines`, `simplification`). The stop on resume is fail-closed and loses nothing. | [E-05, E-06, E-07] |
| M2-04 | B-5 puts "the search-scope checks" on the last task; Task 28 has none, and Task 27 lacks the "none relies on a `truncated` or `denied` result" clause. | [E-09, E-12] |
| M2-05 | Task 4's acceptance accepts the weak path `artifacts/g2-summary.txt`; the `<package id>` placeholder is kept although the slug is known. | [E-04]; plan:6, 88, 91, 421 |
| M2-06 | "Rows hashed earlier must be unchanged" cannot be checked with one sha256 for the whole register, and Task 27 must change existing rows. | [E-01, E-13]; plan:28, 408, 411 |
| M2-07 | Several checks fix a verdict or a slot in advance. | plan:33, 122, 178, 191, 219, 220, 274, 288, 300, 315 (card M2-07) |
| M2-08 | plan:24 allows `--repo IronbellyOrg/...`, `--owner IronbellyOrg` and the one list `gh repo list IronbellyGroup`, but Tasks 18 and 26 also search IronbellyGroup repositories, and no allowed form covers that search. | [E-22]; plan:283, 395 |
| M2-09 | Tasks 9, 12 and 21 do not check that each story-named issue carries a mark and a quote; Task 28 has no sweep. | plan:32, 163, 204-206, 327 (card M2-09) |
| M2-10 | Task 28's final checks are only in its body, not in its acceptance; the change-log line may be written after the hash; slot numbers can leave a hole. | plan:33, 421, 424-428 (card M2-10) |
| M2-11 | Task 4's copy step is not safe to repeat: a retry overwrites the saved copy with the edited file. | [E-02] |
| M2-12 | Other cited issues with an Iteration 3 story (#755, #792) have no Decided-line read. | [E-20]; plan:144, 158 |

## Notes

| id | what is wrong |
|---|---|
| M2-13 | Task 27's check compares read times with "the start of Task 27", which is not recorded (plan:408, 411); graded a Note because the check has an obvious test form, as the first review graded M-22. |
| M2-14 | Task 3 requires "exactly" K-1 to K-7; the spec says "at least" (plan:77). |
| M2-15 | The O-8 default is named without "unless the Decided block holds Clay's answer" at plan:74 and plan:314. |
| M2-16 | The register has no board Status, iteration or owner columns (plan:59, 106). |
| M2-17 | `git status --short` shows the untracked folder, not the draft file (plan:49). |
| M2-18 | A moved retry artifact could take the hash file with it (plan:28, 51). |
| M2-19 | "Check each id" is a prefix match for `gap-1` and `gap-10` to `gap-18`; no byte range is given for a section body (plan:27, 48). |
| M2-20 | O-6 has no default, but the printed label is `default` (plan:23, 44, 421). |
| M2-21 | `./artifacts/` in literal shell commands resolves to the project-root `artifacts/` folder from the checkout root (plan:20, 28, 91, 421). |

## Coverage

The design has no requirement IDs the reflect parser reads, so Pass 1 found 0 and Pass 2 inferred 36 rows (INF-001 to INF-036): the 28 rows of the first run (source lines 1 to 157 are unchanged) and 8 rows for section 9.1. The deterministic match found 21 of 36 in a single task (`coverage_pct_union` 0.5833), so the run is `coverage_degraded: parsed-sparse` and a Tier 1 stop was forbidden. Ten of the 15 unmatched rows have a Constraints ratio of 0.75 or more, so they are covered there in substance.

Review verdict on the rows (merged from both reviewers, details in the card's "Coverage verdict"):

- Covered (21 rows) and covered with a defect (5 rows: INF-009, 023, 032, 033, 034, with findings M2-01, M2-04, M2-02, M2-03, M2-06, M2-10, M2-05).
- Partly covered: INF-011 (the P2 precondition names the draft, M2-01) and INF-016 (the part before G2 is covered).
- Outside this plan by design (the publish steps and the pull request, `plan:34`): INF-013, 014, 015, 017, 018, 019, 020, 021. The script's task matches for INF-013, 014, 019, 020, 021 are word overlap only.
- Rows with no coverage: none. The matrix has no rows for source section 9.2; that is a gap in the review, not in the plan.

## Inferred requirements (Pass 2)

All quotes are verbatim from the design snapshot (`.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/source.md`) at the cited line. "Match" is the deterministic containment result against the 28 tasks (ratio 0.6 or more in one task).

| INF id | Verbatim quote | Citation | Match |
|---|---|---|---|
| INF-001 | So the plan must end at the printed summary and must contain no publish action | source.md:68 | none |
| INF-002 | writes ONLY  .dev/issues/761/gap-coverage-761.draft.md   (never staged) | source.md:20 | matched |
| INF-003 | Plan steps, in this order (FR-8.2): | source.md:68 | none (Constraints 1.0) |
| INF-004 | Every `gh` call names `--repo IronbellyOrg/<repo>` (FR-2.8). | source.md:56 | none (Constraints 0.83) |
| INF-005 | a count equal to the limit is `truncated` | source.md:56 | matched |
| INF-006 | Each step names the draft in its `files=` | source.md:80 | matched |
| INF-007 | replaces its sections by stable ID and never appends | source.md:80 | none (Constraints 0.83) |
| INF-008 | STOP at G2: no git add, commit, push, comment or filing until Clay types go in this session | source.md:87 | matched |
| INF-009 | Plan step 7 print \| after `/sc:implement`, and again after story step 8 | source.md:88 | matched |
| INF-010 | line 16 names the second stop after `/sc:implement` and story step 8 | source.md:89 | matched |
| INF-011 | P2 exists and quotes a go Clay typed after the G2 print | source.md:90 | matched |
| INF-012 | A go is Clay's own words typed in this session and approves one printed draft hash | source.md:93 | none (Constraints 0.82) |
| INF-013 | byte copy of the approved draft to the final path | source.md:101 | matched |
| INF-014 | Resume order: read durable state | source.md:107 | matched |
| INF-015 | three discretionary edits in total plus two for publication | source.md:107 | none |
| INF-016 | staging named paths only: the final file and `.dev/tasks`, never `.claude/` or `.dev/issues/` | source.md:111 | none (Constraints 0.78) |
| INF-017 | frozen lines (verdict, state, owner, slot, decision) are compared with the commit that added the final file | source.md:111 | none (Constraints 0.83) |
| INF-018 | it stops before the fix commit, leaves the edit uncommitted | source.md:111 | none |
| INF-019 | One comment on #761 after the pull request is open | source.md:113 | matched |
| INF-020 | `Approved` is read before every create or edit of any issue or comment | source.md:113 | matched |
| INF-021 | re-read of every register row before story step 9 | source.md:121 | matched |
| INF-022 | Per-gap research procedure (the plan's steps 3, 4 and 6 follow it): | source.md:58 | none |
| INF-023 | For a `not at all` claim, write the search-scope record (FR-4.6) | source.md:64 | matched |
| INF-024 | Verdict logic is a pure function of data in the entry | source.md:52 | none |
| INF-025 | the saved "E2 stories: no-stop" does not govern story 761 | source.md:91 | none (Constraints 1.0) |
| INF-026 | mark `UNVERIFIED`; never `not at all` on a truncated or denied search | source.md:120 | matched |
| INF-027 | Each answer is recorded in the Decided block and in the pull request body (FR-7.1) | source.md:153 | matched |
| INF-028 | O-1 final path (default | source.md:153 | matched |
| INF-029 | the saved memory "E2 stories: no-stop" does not govern story 761 | source.md:165 | none (Constraints 1.0) |
| INF-030 | The plan must not say that nothing is staged. | source.md:166 | none (Constraints 0.75) |
| INF-031 | An answer to O-1 to O-8 replaces its default only when the entry is attributed to Clay in his own words | source.md:167 | none (Constraints 1.0) |
| INF-032 | After each task that writes the draft, the task appends one line to `./artifacts/draft-hashes.txt` | source.md:168 | matched |
| INF-033 | The first of the two re-checks every register row and cited line and writes its edits and one change-log line per change | source.md:169 | matched |
| INF-034 | story step 9 starts only when the end section holds a P2 block quoting a go Clay typed after that print | source.md:170 | matched |
| INF-035 | The register task adds `.dev/iterations/iteration-3/epics/E1-ryan.md` | source.md:171 | matched |
| INF-036 | The first line inside each `section:gap-N` is an HTML anchor with the id `gap-N` | source.md:172 | matched |

## Evidence

Paths are relative to the worktree root. `plan` is `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md`; `source.md` is `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/source.md`. Every quote was read in this run before it was written here.

| id | Location | Quoted text |
|---|---|---|
| E-01 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:28` | every task that writes the draft ends by appending one line to `./artifacts/draft-hashes.txt` |
| E-02 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:88` | First save a copy of `.dev/issues/761/next-steps.md` as `./artifacts/next-steps.before.md`. |
| E-03 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:88` | the end section of the draft holds a P2 block |
| E-04 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:91` | `print again`, `P2`, `typed after` and the path `artifacts/g2-summary.txt` |
| E-05 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:57` | Writes: `header` (baseline details), `register`. |
| E-06 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:59` | Add an inventory block to `search-scope` |
| E-07 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:406` | Writes: `register`, `end` (change log), and every `gap-N` section an edit touches. |
| E-08 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:411` | Every register row shows a read time after the start of Task 27 |
| E-09 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:413` | Any claim that moved to `not at all` or uncovered has a search-scope record with command, limit, count, total and date. |
| E-10 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:395` | Fill the section `search-scope` |
| E-11 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/source.md:170` | story step 9 starts only when the end section holds a P2 block |
| E-12 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/source.md:169` | the search-scope checks |
| E-13 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/source.md:168` | After each task that writes the draft, the task appends one line to `./artifacts/draft-hashes.txt` |
| E-14 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:15` | `.dev/tasks` is staged as the repository rule requires. |
| E-15 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:19` | does not govern story 761 |
| E-16 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:24` | The only `git add` is `git add .dev/tasks` |
| E-17 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:421` | snapshot for draft hash |
| E-18 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:44` | `<a id="gap-N"></a>` |
| E-19 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:77` | The register holds exactly the rows K-1 to K-7 |
| E-20 | `.dev/iterations/iteration-3/epics/E1-ryan.md:388` | May the coordinator restart a dead worker by itself |
| E-21 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:33` | The next free slot number is the highest `S<n>` already in the draft plus one. |
| E-22 | `.dev/tasks/to-do/TASK-WF-designRev1-20261128-235657/TASK-WF-designRev1-20261128-235657.md:24` | Every `gh` call names its repository explicitly |

## Grounding Gaps

One citation was dropped by the evidence-validator. It is removed from the report and listed here with its original claim; it never counted as evidence.

- **Dropped:** `plan:172`, cited under M2-12 ("Other cited issues with an Iteration 3 story (#755, #792) have no Decided-line read"). Line 172 is Task 10 (gap 6) and names neither #755 nor #792; those appear in the plan only at lines 144 and 158, which the row still cites. The claim of M2-12 stands on those two lines.
- **Re-pointed after the validator's note:** the M2-08 row first cited E-16 (the `git add` quote of plan:24), which says nothing about `--repo`; it now cites E-22 (the `gh` naming clause of the same line) and the claim is narrowed to what plan:24 actually allows. The validator also noted that the M2-15 pointers (plan:74, 314) concern the gap 16 owners and do not name O-8 literally (only plan:19, 23, 44, 309, 421 and 424 do), and that E-20 is a contrast quote for M2-12; neither was dropped.

## Inferred-claim audit

- `citations_inferred: 0`. Inferred fraction: 0 / 117 = 0.00. No claim in this report is tagged `[INFERRED]`; the 36 inferred-requirement rows are spec-extraction rows with quotes, not inference chains.
- Citation count: 117 = 21 evidence rows (22 after the re-point) + 36 inferred-requirement rows (quoted) + 60 line pointers without a quote. The protocol permits sampling above 20 citations; the validator re-read all of them, so the policy is recorded as `full_reread`.
- 1 of 117 citations was dropped (a pointer in a Medium row), so the status is `partial`. The audit log carries no `zero-drop-flag`.
- `confidence_calibrated: 0.81` is the blind-calibrated score of the base card (reviewer 2). The other card scored 0.71. Self-reported scores were not used.
- Merge: `merge_method: adversarial`, convergence 0.95. Vendor diversity is `single` (all reviewers are gateway Anthropic-class models), the calibrator class equals the executor class, and reviewer 1's self-report named an unexpected model class, so the haiku slot identity is unverified.

## Recommendations

Only the Blocking findings are recommended for repair. The exact edit strings are in the card's "Recommendation detail" blocks (`adversarial/merged-review-card.md`); each old string occurs once in the plan.

### Recommendation R-001: Put the P2 check on the final file, not the draft

- **File:** the plan, lines 88 and 91 (Task 4)
- **Change:** replace "the end section of the draft holds a P2 block" with "the end section of the final file (the answered O-1 path; never the draft, which stays byte-identical to the approved hash) holds a P2 block quoting a go Clay typed after that print and naming the approved draft hash", and add `final file` to the acceptance phrases.
- **Verifier:** `.dev/issues/761/next-steps.md` contains `final file` and not `end section of the draft`.
- **Linked finding:** M2-01
- **Priority:** P0

### Recommendation R-002: Append the hash line again after any fix pass

- **File:** the plan, line 28 (Constraints)
- **Change:** the task appends its hash line as its last action and appends one further line with the same `T<n>` after any review fix pass, repair or retry that changes a section of the draft; the review of every task that writes the draft recomputes the hashes and compares them with the last line.
- **Verifier:** plan line 28 contains the sentence about the fix pass; the next task's start check no longer stops on a fix pass.
- **Linked finding:** M2-02
- **Priority:** P0

## Follow-up candidates

The 10 Medium findings and 9 Notes above are warnings. They are not repaired and not recorded as issues. The top-level session asks the owner once whether to open an issue for them, and again if a repair stops for the owner.
