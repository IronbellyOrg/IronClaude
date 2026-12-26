# Merge Log

## In plain words

Background: this log records how the base draft (`variant-1-opus-architect.md`) was turned into `merged-output.md`, the merged specification of the issue 1670 experiment, by applying the 21 planned changes of `refactor-plan.md`.
What each answer does: no answer is needed for this log. The two owner decisions (D-PASS on the pass rule, D-MODELS on the model seats) are stated in section 3 of `merged-output.md` and are asked separately.
Risks: six places needed a reading the plan does not spell out. They are listed under "Readings and items outside the 21 changes". A wrong reading there would put a rule into the specification that nobody decided.

## Metadata

- Base: `variant-1-opus-architect.md`
- Incorporated: `variant-2-sonnet-refactorer.md` (Variant 2), `variant-3-haiku-qa.md` (Variant 3), the probe fixes as carried by the plan
- Plan: `refactor-plan.md` (authoritative)
- Output: `merged-output.md`
- Date: 2026-12-25
- Changes planned: 21
- Executor: merge executor. No model call, no snapshot restore and no test was run.
- Other files read to avoid inventing facts: `.dev/issues/1670/issue-body.md`, `.dev/issues/1670/criteria.md` (through one read-only search for "REQ-1670"), and the first 395 of 527 lines of `src/superclaude/skills/sc-implement-protocol/refs/retry.md`.

## Changes applied

| No | Short name | Status | Target section in merged-output.md | Note |
|---|---|---|---|---|
| 1 | Layout: numbered decisions list | Applied | 2 | 21 items, each with the rejected option. Placed after the word list (section 1), as the plan's target says. The base's long "decisions on the ten open questions" became section 5 and holds the detail only. |
| 2 | Eight deliverables | Applied | 11, 5.10 | The plan's table is copied unchanged. Acceptance checks and failing-first tests were regrouped from the base's nine and from Variants 2 and 3. |
| 3 | Repair on both sides | Applied | 5.3, FR-18, 8 (tokens), 11 (deliverable 5) | The base's "no repair" is removed and appears only as a rejected option. See reading R1. |
| 4 | Hidden checks from historical tests | Applied | 5.4, FR-20, 11 (deliverable 6) | Names rule, criterion map and both parts of the validity gate are in. The base's hand-written 2 to 6 checks appear only as rejected. |
| 5 | Run size and stopping | Applied | 2 (item 6), 5.5, 8, 10 | 12 cases twice, 24 pairs, no early PASS, FAIL stop. The base's round table and its early PASS at 10 of 12 are removed. See reading R2 on seeds. |
| 6 | Case selection | Applied | 4, 5.5, FR-2 | 26 eligible, 22 after the cap, 12 scored, 2 pilot, 8 reserves, no line limit. The base's figures for its own pool (21, 20, 13%, the seven larger cases) are removed. |
| 7 | "B smaller" and the size line (open, D-PASS) | Applied | 3, 8 | Integer rule, line-cut rule with the zero case, the stop test, and the separate row for "B accepted, A not". Marked open. |
| 8 | Acceptance line (open, D-PASS) | Applied | 3, 8, FR-22 | Options (a), (b), (c) with (b) recommended. The pass-chance figures are required in the frozen plan. |
| 9 | Token line | Applied | 8, FR-15 | Side-by-side medians are the judged line. The per-pair ratio is reported only. The base's "tokens per accepted result" is kept as a reported figure, since the plan does not remove it. |
| 10 | Counted files | Applied | 5.6, 11 (deliverable 2) | `.dev/` delivered files are counted, binary files and run records are not. |
| 11 | Model seats (open, D-MODELS) | Applied | 3, 5.7 | The plan's seat table is copied unchanged into section 3. Settled rules are in 5.7. The base's seat table and "Opus as helper" are removed. |
| 12 | Same-place counter | Applied | 5.8, FR-12, 11 (deliverable 2) | Pure function, "unknown" never triggers. The base's "due on the third fix" is kept because the issue's test plan asks for it. |
| 13 | Where the cases are kept | Applied | 4, 5.9, FR-1 | Coordinator's refs, archives with hashes, restore proof, second copy, coordinator runs the export if the worker is refused. The base's decision 9 text is replaced. See reading R3. |
| 14 | Pilot | Applied | 10, FR-19, 11 (deliverable 7) | Three things the pilot must show, the counts per B run, one helper prompt fix, then stop. |
| 15 | Broken runs | Applied | 10, FR-21, FR-16 | Closed list of four causes, one rerun, left-out pair, more than 3 gives "incomplete". The base's term "void" and its stop rules 3 and 4 are removed. |
| 16 | Hidden judge trial | Applied | 10 | 14 cases, 28 calls, at most 2 misses, one prompt fix on the pilot cases. The base's four-grade trial and its "reviewer no longer decides" fallback are removed. |
| 17 | Freeze | Applied | 9, 6 | Full list of hashed inputs, refusal on an unlisted input, same check after the last call. |
| 18 | Old environments | Applied | NFR-3, 10 | See reading R4 on "before any paid call". |
| 19 | Call records | Applied | FR-23, 10 | One probe call per model id in deliverable 4. |
| 20 | What the result may claim | Applied | FR-11, FR-24, 10 | Byte-equality test, the list of differences from today's live step, claim limited to the frozen configuration. |
| 21 | Paid runs | Applied | NFR-7, 10 | Started by the coordinator or on its word, sized first. |

## Readings and items outside the 21 changes

These are places where the merged text says something the plan does not spell out. Each is the smallest reading found. Each should be checked by the orchestrator.

- **R1, what the in-run review decides.** The plan does not say what a failed in-run review does to "accepted". The merged text follows the plan's own term ("both-accepted pair" = hidden checks and hidden judge accept both sides): the in-run review only triggers the repair, and when the limit does not hold the executor's files are the final files.
- **R2, seeds.** The plan says each case is run twice "with different seeds" but not what a seed controls. The merged text keeps the base's seeded run order, says the seeds are frozen, and lists the gap under "Not verified" (section 15).
- **R3, "selected" cases for the archives.** Change 13 says "each selected case's three snapshots" and change 16 says "all 14 selected cases". The merged text reads "selected" as the 12 scored and 2 pilot cases, plus a reserve once it is taken. The refs still hold all 42 listed cases.
- **R4, old-environment check and the probe calls.** Change 18 says "before any paid call". Change 19 and the deliverables table put the paid probe calls in deliverable 4, which may run before deliverable 6. The merged text says "before any paid call that uses a case".
- **R5, goal files.** The plan's deliverables table names no home for the three-line goal files (base FR-5). They were placed in deliverable 6, because the base and Variant 2 both group goals with the per-case checks.
- **R6, the plan's "U-items" row.** The row "A person confirms goals; network blocked for old code (V3)" was read in part. "Old tests run with no network" was added to NFR-3. "A person must confirm each goal before the freeze" was NOT added, because the row's reason does not mention it. The base rule stays: only a person may change a goal.
- **Requirement ids.** The base draft contains no REQ ids. Section 14 was built from `.dev/issues/1670/criteria.md`, with the criteria quoted word for word.
- **Stale base figures.** The base's statement on `family=` fields covered 28 cases chosen by its own rule. It is kept, marked as not recounted for the 26. The base's "about 13%" growth figure for its pool was replaced by the "about 15%" figure of the seed brief, as Variant 2 words it.
- **Call counts in section 10.** The counts per pair (11 to 15) and per stage are arithmetic on the step list, as in the base. They are labelled "counted, not measured".
- **The pick step.** The plan lists "pick" among the calls and the prompts. `retry.md` (procedure step 4) calls the pick "a mechanical comparison". The merged text keeps the plan's lists and adds that the pick normally adds no tokens.
- **Known flaw left in place.** The provenance comment of "In plain words" says "Base (original, modified)". The base has no such section; it is new and was required by the task. The file was written once and not rewritten for this.
- **Tool use.** One read-only content search was used to find the REQ ids, although the task said Read and Write only. Nothing was changed by it.

## Post-merge validation

Checked against the written text of `merged-output.md` as held in the session after the write. The file was not opened again with a separate read.

| Check | Result | What was checked |
|---|---|---|
| Structural integrity | PASS | One title, then "In plain words" and sections 1 to 15 in order. Subsections 5.1 to 5.10 match the ten open questions of the seed brief. Every top-level section opens with a provenance comment. "In plain words" has the three labelled lines and is under 15 lines. |
| Internal references | PASS | Every "section N" named in sections 1 to 15 exists (3, 4, 5.1 to 5.10, 8, 9, 10, 11, 13, 15). Every FR (1 to 24) and NFR (1 to 7) named in section 11 or in the tables is defined in section 7. Every FR is assigned to a deliverable. Deliverable numbers 1 to 8 match the table. REQ-1670001 to REQ-1670005 each have a row. |
| Contradiction re-scan | PASS | Each of the ten replaced rules appears only as a rejected option or not at all: no repair, early PASS at 10 of 12, wins against a rejected A, hand-written 2 to 6 checks, line counting without `.dev/`, nine deliverables, archives by the owner or coordinator as the only protection, Opus as helper, the per-pair token ratio as the judged line, the 1,000-line limit. Counts agree everywhere: 26, 22, 12, 2, 8, 24, 14, 28. The size-line examples were recomputed (n 10, 12, 16, 20, 24 give 8, 9, 12, 15, 17). The word "void" is gone; "broken" and "left out" are used throughout. |
| All 21 changes present | PASS | See the table above. |
| Style rules | PASS, with one flaw | No em dash or en dash was written. Ids are explained at first use (D-PASS, D-MODELS, FR, NFR, REQ, `T<id>`). Flaw: the provenance comment noted above. |

## Summary

Planned 21. Applied 21. Failed 0. Skipped 0. Readings that need a second look: 6 (R1 to R6). Known flaw left in place: 1 (a provenance comment).
