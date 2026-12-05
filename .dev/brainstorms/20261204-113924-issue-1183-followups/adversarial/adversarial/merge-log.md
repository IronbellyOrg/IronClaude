# Merge Execution Log

## Metadata
- Base: Variant A (architect persona)
- Executor: merge-executor agent
- Changes applied: 30 of 30
- Status: success
- Timestamp: 2026-12-04T13:12:48Z
- Merged document: `/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/brainstorms/20261204-113924-issue-1183-followups/adversarial/merged-output.md` (created by a byte copy of `blind/variant-A.md`, then edited in place)
- Plan: `refactor-plan.md` (30 changes, applied in order)

## Changes Applied

### Change 1: Provenance header, title and persona line
- **Status**: Applied
- **Source**: artifact-templates Section 6; base-selection.md "Strengths to preserve"
- **Target**: Base lines 1-3
- **Before**: title "(variant 1, architect persona)"; persona line naming "an output key" as a seam; no provenance header
- **After**: three provenance comment lines (merge date 2026-12-04T13:12:48Z), title "(merged)", the plan's merged-from line
- **Provenance tag**: header comments only; the tag rule (one Source line under every `##` and `###` heading) is applied by each change and, for untouched sections, by the final tagging pass recorded under Change 30
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 2: Repair the broken code fence
- **Status**: Applied
- **Source**: base-selection.md, "Criteria not met", A: S2
- **Target**: Base line 239; blank lines before the headings at base lines 30, 75, 164, 223
- **Before**: the closing fence of `## Item 1 text` and `## Files touched` on one line; four `##` headings directly after a list or table line
- **After**: fence closed on its own line, then an empty line, then `## Files touched`; an empty line before `## Decisions`, `## Item 2 design in detail`, `## Tests` and `## Item 1 text`
- **Provenance tag**: none of its own (structure only; the affected sections keep the tags of later changes)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 3: Path shorthand gains `LK` and `ET`; console script line spelled out
- **Status**: Applied
- **Source**: round files (shorthand `SK`, `LK`, `ET`); plan's read-only check of `pyproject.toml:71`
- **Target**: Base lines 5-11
- **Before**: `<cli>` bullet "run as `uv run <cli> ...`"; no `LK` or `ET`
- **After**: `<cli>` bullet names `superclaude` and `uv run superclaude ...`; two bullets added (`LK`/`ET`; full paths in pasted commands); `pyproject.toml:71` citation kept as the plan says
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 3: shorthand LK and ET, console script spelled out -->` (placed above the shorthand paragraph, which has no heading of its own)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 4: Scope and non-goals updated to the debate outcome
- **Status**: Applied
- **Source**: consensus-after-round2.md; round2-advocate-A.md "Final positions" (X-004); round3-advocate-A.md finding 7 (INV-032); exact text from the plan
- **Target**: Base lines 19-29, `## Scope and non-goals`
- **Before**: NG-3 pointed at FR-002; NG-9 cited FR-013 for the stale path; NG-1 to NG-9 only
- **After**: NG-3 cites FR-005; NG-9 cites FR-017 and the dated-record note of FR-009; NG-10, NG-11, NG-12 appended with the plan's text
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 4: NG-3 and NG-9 corrected, NG-10 to NG-12 added -->`
- **Validation**: Structural integrity ✅ | References ✅ (Q-7, FR-003, FR-005, FR-009, FR-017 resolve after Changes 7-27) | Contradictions ✅

### Change 5: Item 1, FR-001 carrier heading and verified facts
- **Status**: Applied
- **Source**: consensus-after-round2.md, Item 1; round2-advocate-B.md "Final positions", C-012; plan's read-only `gh` checks
- **Target**: Base line 36, FR-001
- **Before**: carrier "under a heading `Coordinator action: comment on issue 721`"
- **After**: carrier "under the fixed heading `## Comment for issue 721 (posted by the coordinator)`"; `<R>` and the `gh issue comment` form kept; sentence on the 2026-12-04 fact check appended
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 5: carrier heading of the debate, facts verified -->` (under `### Item 1: ...`)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 6: Item 1 text, correct the phase 3 bullet
- **Status**: Applied
- **Source**: `SK/refs/estimate.md:63`, `EV/estimator-status.md:7` (as read by the plan); exact text from the plan
- **Target**: Base `## Item 1 text`, lines 225 and 234
- **Before**: phase 3 bullet named only the class median, else the breakdown total; intro sentence named no pull request carrier
- **After**: phase 3 bullet names the exact class, then the coarser key (same structural word), then the total; intro's first sentence names the pull request description carrier under `## Comment for issue 721 (posted by the coordinator)`; ", and from issue 721 and pull request 1181 on `<R>` (checked 2026-12-04)" inserted before the final period. All other lines of the fenced block left byte-equal
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 6: phase 3 bullet names the coarser key -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 7: Item 2, FR-002 replaced by the agreed raise rule
- **Status**: Applied
- **Source**: round2-advocate-B.md "The raise, exactly" (c) and (d); consensus-after-round2.md Item 2; round3-advocate-A.md amendment 5; exact text from the plan
- **Target**: Base line 40, FR-002
- **Before**: `_raise_route(text, written_complexity) -> tuple[str, dict | None]`, fires only on route word `design`, `_headline` "keeps its signature"
- **After**: `_ROUTE_LINE` constant plus `_raise_route(text, written) -> str`, call line `text = _raise_route(text, headline["complexity"])`, fires on any first word other than exactly `brainstorm` when this call wrote `complex`; item 2 does not touch `_headline` (item 4 changes its class-p50 branch). Base rationale sentences kept verbatim from "the lookup script is already the only writer" to the end; FR-005 and FR-006 untouched
- **Provenance tag**: combined heading tag under `### Item 2: ...`: `<!-- Source: Base (original, modified) — Changes 7, 8, 9: fire rule from the debate; FR-003 from debate, round2-advocate-A.md and round3 amendments 8 and B5; FR-004 inventory rows 1 to 8 -->` (one Source line per heading; Changes 7, 8 and 9 all edit this section, so their three tags are joined into one line)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 8: Item 2, FR-003 becomes "no output key"
- **Status**: Applied
- **Source**: round2-advocate-A.md "From B" point 2; round3-advocate-A.md amendment 8 with round3-advocate-B.md B5; exact text from the plan
- **Target**: Base line 41, FR-003
- **Before**: apply output gains a top-level `spec_route` key
- **After**: no output key, no record field, no refusal; the raised line is the only, non-durable mark of the raise
- **Provenance tag**: the plan's tag `debate, round2-advocate-A.md and round3 amendments 8 and B5 — merged per Change 8` is carried inside the combined `### Item 2` heading tag (see Change 7)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 9: Item 2, FR-004 lists the eight text edits
- **Status**: Applied
- **Source**: round2-advocate-A.md "Route-rule inventory", CHANGE rows 1 to 8; round2-advocate-B.md "Inventory check"; exact text from the plan
- **Target**: Base line 42, FR-004
- **Before**: six places to edit; five "unchanged on purpose" places
- **After**: eight places (adds `docs/designs/issue-watcher-status-pipelines.md:77` and `EV/estimator-status.md:7`); unchanged list adds the pins of `:61`, `:86`, `:103` and `brief.py`
- **Provenance tag**: inside the combined `### Item 2` heading tag (see Change 7)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 10: Item 2 design, the rule: regex, raised line, truth table, call site
- **Status**: Applied
- **Source**: round2-advocate-B.md "The raise, exactly", parts (a) to (d), copied from the file; round3-advocate-A.md amendment 10 (CRLF)
- **Target**: Base subsections "The mapping" (lines 77-92) and "The raised line" (lines 102-110)
- **Before**: a mapping table with a `spec_route` output column that fires only on `design`; a raised line of the form "...; the accuracy worker wrote design: <reason>"
- **After**: one `### The rule` subsection where "The mapping" was, holding `#### (a)` to `#### (d)` copied verbatim with the four listed edits: (1) pattern ends `[ \t\r]*$` and a CRLF bullet added; (2) heading `#### (b) The raised line`, the two sentences from "B's tail wins over A's" to "since the script only raises." replaced by the plan's sentence, "B's T-06" became "T-08"; (3) residual sentence under the table became "R-dup (case 5) and R-failed-job (case 9), see `## Risks and rollback`"; (4) "A's placement, confirmed:" deleted and the `_headline` clause replaced by ". Item 2 does not touch `_headline` (item 4 changes its class-p50 branch, FR-009)". Order: (a), (b), (c), the kept base line 90 paragraph, the new line 92 text, (d). The base "The raised line" heading and its content up to the example line were removed; its "Properties the tests pin" paragraph stays for Change 12
- **Provenance tag**: `<!-- Source: Variant B, round2-advocate-B.md "The raise, exactly" — merged per Change 10, CRLF ending per Round 3 -->`
- **Validation**: Structural integrity ✅ | References ✅ (T-08 and R-failed-job resolve after Changes 24 and 26) | Contradictions ✅
- **Doubt recorded**: after "A's placement, confirmed:" was deleted, the sentence began with a lower-case "a pure function"; the first letter was capitalised ("A pure function") so the sentence reads as one. No other wording changed.

### Change 11: Item 2 design, "Where the derivation lives" adjusted
- **Status**: Applied
- **Source**: base lines 94-100; consensus-after-round2.md (no output key)
- **Target**: Base lines 94-100
- **Before**: "`_raise_route` takes text and returns text plus the output value"
- **After**: "`_raise_route` takes the summary text and the written word and returns the text"; line 96 and lines 98-99 unchanged
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 11: no output value -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 12: Item 2 design, properties and failure behaviour
- **Status**: Applied
- **Source**: base lines 112-125; round3-advocate-A.md amendment 5; round2-advocate-B.md "Inventory check" last paragraph; invariant-probe.md INV-010, INV-035; exact text from the plan
- **Target**: Base "Properties the tests pin" (lines 112-117) and "When the estimate job fails or Complexity cannot be read" (lines 119-125)
- **Before**: "never contains the text `spec-route: design`"; reason kept "after `wrote design: `"; no phase 3 idempotence note; `spec_route` null on the failure path; known gap pointing at Q-2
- **After**: line 114 and 115 replaced with the plan's text; idempotence bullet extended (T-08, phase 1 default); `_headline` bullet appended; failure bullet drops "`spec_route` is `null`;"; known gap names residual R-failed-job; already-complex (T-07) and refused-table bullets appended
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 12: properties match the agreed raised line; idempotence at phase 3 -->` and `<!-- Source: Base (original, modified) — Change 12: no output key on the failure path; already-complex input and refused table added -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅
- **Doubt recorded**: in the base, "Properties the tests pin:" was a bold-less paragraph inside `### The raised line`, which Change 10 removes; left as a paragraph it would sit under `### Where the derivation lives`. The plan calls it a subsection ("Base subsections 'Properties the tests pin'"), so the label line was turned into the heading `### Properties the tests pin`. No words were added beyond dropping the colon.

### Change 13: Item 2 design, effect on `--stage spec` and no-stage claims: the scoped guarantee
- **Status**: Applied
- **Source**: round3-advocate-B.md amendment B4 (the quoted paragraph), copied from the file
- **Target**: Base subsection "Effect on `--stage spec` claims versus claims without a stage" (lines 129-130 replaced; line 131 kept)
- **Before**: two bullets, including "After FR-002 an issue that the estimate calls complex starts at `/sc:brainstorm`"
- **After**: the B4 paragraph, verbatim from "Scope of the guarantee:" to "and a complex bug is covered by neither.", then the base's Wave 8 ordering bullet verbatim
- **Provenance tag**: `<!-- Source: debate, round3-advocate-B.md amendment B4 — merged per Change 13; the Wave 8 ordering bullet is Base (original) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 14: Item 2 design, "Docs that change": eight edits with exact wording
- **Status**: Applied
- **Source**: base lines 133-142; Variant B "Text for the other files"; round2-advocate-A.md inventory rows 6 and 7; exact text from the plan
- **Target**: Base subsection "Docs that change (exact new wording)" (lines 133-142)
- **Before**: six edits naming the output key `spec_route` and raising only `design`
- **After**: eight edits with the plan's exact text (`\"` in the plan written as `"`); closing sentence names FR-010 and says edits 4 to 8 are outside the hashed file. The plan's "Verified on 2026-12-04 ..." sentence is a note to the executor (outside the quoted text) and was not written into the document
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 14: no output key; rows 6 and 7 from Variant B and Variant C -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (needle equality with T-13 and T-14 checked in post-merge validation)

### Change 15: Item 5 paragraph replaces "Item 5 sentences"
- **Status**: Applied
- **Source**: round3-advocate-B.md amendment B2, copied from the file
- **Target**: Base subsection "Item 5 sentences (FR-010)" (lines 144-148 replaced; line 150 kept)
- **Before**: two sentences including "Today only complex classes reach the floor"
- **After**: heading `### Item 5 paragraph (FR-010)`; the plan's lead-in sentence; the B2 paragraph verbatim in quotation marks; base line 150 ("No figure is written into the ref ...") kept verbatim
- **Provenance tag**: `<!-- Source: debate, round3-advocate-B.md amendment B2 — merged per Change 15 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 16: Item 2 design, "Existing tests and docs that must change"
- **Status**: Applied
- **Source**: base lines 152-163; round2-advocate-B.md "The end-to-end test after the raise"; round2-advocate-A.md inventory rows 19 to 24; exact rows from the plan
- **Target**: Base table at lines 154-163
- **Before**: eight rows, several adding `spec_route` assertions and a `RESULT_KEYS` row
- **After**: the plan's seven rows, three columns kept; the end-to-end row names round2-advocate-B.md's block by reference (T-12), as the plan's row text does (a fenced block cannot sit in a table cell)
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 16: no output key rows; end-to-end block from Variant B -->` (the plan's tag `Base (original, modified) — Change 16` with its reason filled in)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 17: Item 3, FR-007 fills the header from the constants block
- **Status**: Applied
- **Source**: Variant B FR-006; Variant C FR-006; round2-advocate-A.md and round2-advocate-B.md (X-001, C-008); round3-advocate-A.md amendment 8; exact text from the plan
- **Target**: Base line 48, FR-007
- **Before**: drop `primary_idle_s` and `clock_end`, rename `range_quantiles` to `stored_quantiles`
- **After**: shared block-finder helper; `build` fills the three keys from the `estimate_constants` object; explicit `null` copied; refusal list; docstring sentence; strictness sentence; no CI header-match test
- **Provenance tag**: combined heading tag under `### Item 3: ...`: `<!-- Source: Variant B and Variant C, FR-006 of each — merged per Change 17 as settled in Round 2; FR-008: Variant B, round2-advocate-B.md C-009 — merged per Change 18; acceptance per Round 3 amendment 4 -->` (Changes 17 and 18 both edit this section)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 18: Item 3, FR-008 regeneration, acceptance and stop rule
- **Status**: Applied
- **Source**: round2-advocate-B.md "Final positions", C-009 (first bash block; "**If the build refuses**" paragraph), copied from the file; round3-advocate-A.md amendment 4 (bash block and "Pass:" sentence), copied from the file
- **Target**: Base line 49, FR-008
- **Before**: inline `uv run <cli> estimate build-table ...` command, "Only `definitions_sha256` and the three `policies` keys may differ"
- **After**: the plan's WHAT sentence; B's `build-table` block verbatim; the plan's reproduction sentences; A amendment 4's merge-base `jq` block and its "Pass:" sentence verbatim (not B's `HEAD` form); B's refusal paragraph verbatim with "since evidence 1" changed to "since the reproduction check of 2026-12-04". The fenced blocks and the follow-on paragraphs are written at top level after the FR-008 bullet, unindented, so the copied blocks stay byte-equal to their sources
- **Provenance tag**: inside the combined `### Item 3` heading tag (see Change 17)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 19: Item 4, FR-009 kept, plus the dated-record note
- **Status**: Applied
- **Source**: base line 53; round3-advocate-B.md amendment B3, copied from the file
- **Target**: Base line 53, FR-009
- **Before**: FR-009 only
- **After**: FR-009 verbatim, then the plan's "Second WHERE ... (NG-9):" sentence and the B3 note in quotation marks, from "Dated record:" to "This file is not rerun."
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 19: dated-record note from round3-advocate-B.md B3 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 20: Item 5, FR-010 rewritten figure-free
- **Status**: Applied
- **Source**: base line 57; round3-advocate-B.md amendment B2; exact text from the plan
- **Target**: Base line 57, FR-010
- **Before**: "today only complex classes reach the floor" plus a list of dataset figures
- **After**: the plan's FR-010 text: a new Phases paragraph, no figure or dataset fact, document only
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 20: figure-free, per round3-advocate-B.md B2 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 21: Item 6, FR-011 kept and completed, FR-012 deleted
- **Status**: Applied
- **Source**: base lines 61-62; Variant B FR-010; consensus-after-round2.md, Item 6; exact text from the plan
- **Target**: Base lines 59-62
- **Before**: heading "Item 6: the dataset rebuild refused"; FR-012 adds the differing input names to `RebuildError`
- **After**: heading "... (decision record only)"; FR-011 statement (3) starts with "snapshot `941292874988` is the dataset of record;"; two sentences appended after the "Recommended default" sentence; FR-012 is the one withdrawn line pointing at Q-4
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 21: FR-012 dropped in Round 2 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 22: Item 7, FR-014 to FR-016 adjusted
- **Status**: Applied
- **Source**: base lines 66-70; Variant B FR-012 case A, FR-013, FR-014; Variant C FR-011; round2-advocate-B.md C-013; invariant-probe.md INV-024; exact text from the plan
- **Target**: Base lines 67, 68, 69 (FR-014, FR-015, FR-016); FR-013 and FR-017 verbatim
- **Before**: FR-014 one assertion; FR-015 adds a second run form; FR-016 uses a `<scratch folder>` placeholder
- **After**: FR-014 with the one-line invariant plus the hermetic thin-class test; FR-015 replaces the run line at `:3` with the `uv run superclaude estimate rebuild ...` form (options `cli.py:67-81`), rest of FR-015 kept; FR-016 uses `/tmp/band_simple_medium.py`
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 22: FR-014 hermetic case from Variants B and C; FR-015 run line from Variant B; FR-016 wording from Variant B -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅
- **Doubt recorded**: the plan's sentence after the quoted FR-016 text ("Chosen over the base's wording and C's here-document because ...") sits outside the quotation marks and speaks in variant labels, so it was read as the plan's rationale to the executor and not written into the document.

### Change 23: Delivery, FR-018 staging set
- **Status**: Applied
- **Source**: base line 74; Variant B FR-016; consensus-after-round2.md, Delivery; exact text from the plan
- **Target**: Base line 74, FR-018
- **Before**: "stage only files under `src/`, `tests/` and `.dev/` (FR-011, FR-016, FR-017 and the design artifacts)"
- **After**: the plan's replacement adding `docs/` and listing `.dev/estimation/`, the design artifacts and `.dev/tasks/`; "never the sync-dev mirror folder, and never `.dev/issues/`" and the test command unchanged
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 23: docs/ joins the staging set -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 24: Tests section renumbered to the final design
- **Status**: Applied
- **Source**: base lines 164-222 (structure); Variant B and Variant C "Tests"; round2-advocate-B.md; round3-advocate-A.md amendments 2, 7, 10; round3-advocate-B.md B1, B6; round3-advocate-C.md "Snippet verification"; invariant-probe.md INV-010, INV-025, INV-040; exact rows from the plan
- **Target**: Base `## Tests` (lines 164-222)
- **Before**: T-01 to T-31 across five subsections, including tests of the dropped output key, header rename and `RebuildError` message
- **After**: intro line kept; four subsections (Item 2, Item 3, Item 4, Item 7) with T-01 to T-28 in the four-column form. Each plan row "T-NN X `name`, details | assertion" was split into the four columns: the file column is `tests/skills/test_issue_estimate_apply.py` unless the row names another file (a bare `:NNN` line is a line of the apply file), the test column holds the name and its fixture details, the last column holds the text after the `|`. The two "Relied on, unchanged" bullets are written as one line after their table. The base's Item 6 subsection (T-26, T-27 of the withdrawn FR-012) is removed, as the plan's subsection list has no Item 6
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 24: renumbered; rows from Variants B and C and Round 3 -->` under `## Tests` and under each of its four `###` subsections
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅
- **Doubt recorded**: T-28 has no test file or test name; its plan text "evidence prose (not under `testpaths`, `pyproject.toml:108`); check by command in review: ..." was split as file = "evidence prose (...)", test = "none", assertion = the check commands.

### Change 25: Files touched updated to the final set
- **Status**: Applied
- **Source**: base lines 241-274; Variant B "Files touched"; exact lists from the plan
- **Target**: Base `## Files touched`
- **Before**: source table naming FR-003 and FR-012; old test IDs; three evidence rows; "Not touched" listing `EV/estimator-status.md`
- **After**: Source, a new Docs (staged) table, Tests, Evidence and records tables with the plan's entries; the plan's "Not touched" paragraph and estimate line. The section labels "Source ...", "Tests:" and "Evidence and records ..." kept from the base; the new table is labelled "Docs (staged):"
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 25: final file set; docs/ entry from Variant B -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 26: Risks and rollback updated, plus the twelve residuals
- **Status**: Applied
- **Source**: base lines 276-288; round3-advocate-B.md "Residuals" (copied from the file); round2-advocate-B.md C-009; invariant-probe.md INV-025, INV-040; exact cell texts from the plan
- **Target**: Base `## Risks and rollback`
- **Before**: R-4 (outside reader of dropped header keys), R-6 (output key), R-7 (`RebuildError` names); R-2 said the raised line "never contains" the literal
- **After**: R-1 Mitigation, R-2 Likelihood, R-3 Likelihood (appended) and R-5 Mitigation changed as planned; R-4, R-6, R-7 replaced by the plan's rows; the plan's rollback paragraph; new `### Residuals (named, not fixed by this change)` with the twelve items verbatim, one line each
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 26: rows of the final design; dropped-design rows replaced -->` and `<!-- Source: debate, round3-advocate-B.md "Residuals" — merged per Change 26 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 27: Open questions updated to the debate outcomes
- **Status**: Applied
- **Source**: base lines 290-297; round2-advocate-A.md "Final positions"; round3-advocate-A.md finding 7; round3-advocate-B.md residual 5; exact text from the plan
- **Target**: Base `## Open questions remaining`
- **Before**: Q-4 recommended FR-012; Q-5 offered a `.dev/issues/` file; Q-6 unverified; no Q-7
- **After**: Q-1 and Q-3 verbatim; Q-2 last clause names residual R-failed-job; Q-4, Q-5, Q-6 replaced with the plan's settled text; Q-7 appended
- **Provenance tag**: `<!-- Source: Base (original, modified) — Change 27: Q-4 to Q-6 settled in the debate, Q-7 added -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 28: New section `## Acceptance matrix`
- **Status**: Applied
- **Source**: invariant-probe.md "Acceptance checks the consensus lacks" items 1 to 9; round3-advocate-A.md amendments 2, 4, 5, 6, 10; round3-advocate-B.md B1 to B4; Variant C "Consumer and stage regression checks"; exact rows from the plan
- **Target**: Base, new section after `## Open questions remaining`
- **Before**: section did not exist
- **After**: heading, tag, the plan's one sentence and the 16-row table `| # | Check | How | Pass when |`
- **Provenance tag**: `<!-- Source: debate, invariant-probe.md and Round 3 amendments — merged per Change 28 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅
- **Doubt recorded**: row 6's `grep -rnE` pattern holds two `|` characters; inside a table cell they would split the row, so each is written as `\|` (GitHub table escape; it renders as `|`). A reader copying from the raw file must drop the two backslashes. No other character of the rows changed.

### Change 29: New section `## Glossary`
- **Status**: Applied
- **Source**: base-selection.md "Criteria not met", A: L4; exact entries from the plan
- **Target**: Base, new last section after `## Acceptance matrix`
- **Before**: section did not exist
- **After**: heading, tag and the twelve entries as a bullet list, verbatim
- **Provenance tag**: `<!-- Source: debate, base-selection.md L4 — merged per Change 29 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 30: Final scrub and provenance check
- **Status**: Applied
- **Source**: the task's provenance rule; artifact-templates Section 6, "Provenance Tag Rules"
- **Target**: the whole merged document
- **Before**: `## Decisions` and `## Item 2 design in detail` (sections no change edited) had no Source line
- **After**: `<!-- Source: Base (original) -->` added under both; every `##` and `###` heading now has exactly one Source line directly under it (the `#` title and the four `####` parts of `### The rule` are outside the rule). Name scrub found no model or company name; the only hits for the words of the label map are the persona names architect, refactorer and QA (provenance header line 2 and the merged-from line 7), which the plan names as the replacement form. The repository is named only as `<R>` in prose; no `--repo` argument spells it out. File pointers such as `round2-advocate-B.md` and `round3-advocate-B.md amendment B1` remain in three prose cells (Change 16 row 3, T-12, T-16) because the plan's exact row text names those files as the place to copy from; they are file names, not attributions
- **Provenance tag**: `<!-- Source: Base (original) -->` (two headings)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

## Post-Merge Validation

Run in memory over the merged file with `uv run python -I -` (read-only), after Change 30. No fix pass was needed.

### Structural Integrity
- Heading hierarchy: ✅ no level gaps (title `#`, then `##`, `###`, `####` only under `### The rule`); every `##` and `###` heading (34 in total) has exactly one `<!-- Source: ... -->` line directly under it; every heading follows a blank line or its own tag line
- Section ordering: ✅ base order kept; `### Properties the tests pin` sits where the base's "Properties" paragraph was; `## Acceptance matrix` and `## Glossary` appended after `## Open questions remaining`
- Document flow: ✅ code fences balanced (6 pairs); the fence of `## Item 1 text` opens at line 320 (```` ```text ````) and closes on its own line at 332, followed by an empty line and `## Files touched`

### Internal References
- Total references: 215 (FR 99, T 76, R-N 7, Q 12, NG 21), plus 12 distinct named residuals (R-failed-job to R-stale-copy)
- Resolved: 215 of 215; distinct IDs FR-001 to FR-018 (18; FR-012 as the withdrawn line), T-01 to T-28 (28), R-1 to R-7 (7), Q-1 to Q-7 (7), NG-1 to NG-12 (12), and all 12 named residuals resolve to one definition (a line or table row that begins with the ID)
- Broken: 0

### Contradiction Re-Scan
- New contradictions introduced: 0
- `spec_route`: 0 hits. `stored_quantiles`: 0. `never contains`: 0. `_headline` and its outside caller: 0. `pyproject.toml:70`: 0
- "only complex classes reach the floor": 1 hit, line 441, Acceptance matrix row 14, inside the `grep -c` command whose pass condition is that the phrase is absent from the ref (allowed: a check, not a claim)
- `FR-012`: 2 hits, line 99 (the withdrawn line, allowed) and line 96 (the Source comment of `### Item 6`, which records that FR-012 was dropped; a provenance comment, not a requirement)
- Needles: the T-14 needle "the lookup script raises it to `brainstorm` when it sets `Complexity:` to `complex`" is character-for-character inside Docs edit 2 and inside the T-14 row; the T-13 needle "when `apply` sets `Complexity:` to `complex` it also raises the `spec-route:` line to `brainstorm`" is character-for-character inside Docs edit 4 and inside the Change 16 table row
- Name scrub: the words of the label map (used only for this scrub) and AI vendor names searched case-insensitively; no model or company name; persona names only, as stated under Change 30

## Summary
- Total changes planned: 30
- Successfully applied: 30
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS (structure, references, contradiction re-scan, needle equality and name scrub; no fix pass used)
- Doubts recorded (plain reading applied, nothing invented): Change 10 (capital letter after a deleted attribution), Change 12 ("Properties the tests pin" turned into a `###` heading because Change 10 removed its parent heading), Change 22 (the "Chosen over ..." sentence read as the plan's rationale, not document text), Change 24 (how the T-28 row splits into four columns), Change 28 (two `|` in the row 6 command written as `\|` inside the table)
