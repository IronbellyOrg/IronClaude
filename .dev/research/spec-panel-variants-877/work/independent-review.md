# Independent review of findings.md against requirements

Reviewer: a read-only reflect-reviewer with fresh context (no earlier view of this work), on 2026-11-29. Scope: `findings.md` against sections 5 to 8 of `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md` and section 9 of `.dev/tasks/to-do/TASK-WF-designSpec-20261129-000611/source.md`. The reviewer had no Write tool; the findings author saved its result here. The reviewer's text is summarized line by line below: every UNMET line is kept with its id, grade and the evidence it gave; the "Disposition" column is the findings author's, written after the fix.

Reviewer's checked set: FR-1 to FR-17, C-1 to C-9, section 7 fields 1 to 12 for all five records, section 8 order and content, V-1, V-2, V-3, the section 9 limits, and table rendering for every table (result: no rendering defect found, every unescaped-pipe count matches its header; the three cells that did break earlier, with `changed|unchanged`, were already escaped before this review).

Reviewer's not-checked set (stated by the reviewer): the byte sizes 40,197 and 38,258 (no shell; they are recorded in `work/verification.txt`), the recomputation of sha256 and line counts of the archive files (compared with `work/anchors.txt` only), the contents of `work/diff-*.diff`, line citations into the archived skill and script files and the issue quotes (only file existence), `work/ledger-field-map.md`, and the Risks section against section 10.

| # | Requirement | Grade | What the reviewer found | Disposition |
|---|---|---|---|---|
| 1 | FR-8 (Stoprule hunk 7 and manifest row 4) | medium | "Do not adopt" for the two `sc:roadmap` rows was ambiguous, and row 4's list of hunks to adopt left out hunk 7, so no allowed edit removed the rows | Fixed: hunk 7 now says adopt today's text (remove the two rows) and row 4 lists hunk 7 as the removal |
| 2 | FR-13, FR-16, C-8 (plugin mirror targets) | medium | The Stoprule mirror targets were named only in prose, not as manifest rows; the summary counted 16 rows | Fixed: six NEW mirror rows M1 to M6 added to the Stoprule manifest in "Promotion manifests"; the summary says "plus 6 plugin-mirror rows" |
| 3 | C-8, FR-16 (never stage the sync-dev output) | medium | The promotion steps stopped at `make verify-sync` | Fixed: the common steps now say nothing that `make sync-dev` writes is staged and that reverting restores every touched file |
| 4 | FR-13, C-8 (primitive lookups to rewrite) | medium | The manifest said none needed, yet the archived command holds a hardcoded `src/superclaude/examples/` path that the promoted command would carry again; the sentence was garbled | Fixed: sentence rewritten; new entry "Stoprule command: the inherited `src/superclaude/examples/` path" in "Decisions asked of the owner" |
| 5 | FR-17 (case coverage, hard-gate survival cases) | medium | Stoprule and Diffgate case tables lacked malformed, duplicated and out-of-order evidence, and no stoprule row said the hard-gate and unattended cases follow OQ-1 | Fixed: rows added to both tables, all marked proposed; where the archived behaviour was not read the row says UNVERIFIED |
| 6 | FR-10, section 8 item 12 (evidence index completeness) | medium | Index lacked cited lines of the archived stoprule test and design document and the four mirror copies | Fixed: lines added to those rows and four mirror-copy rows added; the index now has 95 rows |
| 7 | Section 7 field 2 (at most five sentences) | note | Field 2 of four records had a sixth, grade sentence | Fixed: the grade sentence removed from field 2 of all five records (each record's header already states the grades) |
| 8 | FR-8 (class names) | note | Three records add a third class, "bound to the script contract" | Fixed: a paragraph "Classes in the hunk tables" in "Evidence base and limits" states the wording deviation |
| 9 | FR-8 (cited range) | note | Manifest row 15 says lines 54-61, the record says 54-60 | Fixed: row 15 now says what lines 54 to 61 hold (the bullet, precedence and FR-8/FR-9 position constants) |
| 10 | FR-14 (date) | note | The date did not say who fixed it | Fixed: "the date the work's plan fixes for the pending status" |
| 11 | Section 8 (stale process text) | note | "Task 17 copies these into that section" left in the owner-facing text | Fixed: removed |
| 12 | FR-9 (reading note) | note | The note said the loss of the fix audit is "recorded in the Ponytail record" but that record does not say so | Fixed: the note now points to the table and port list entry 12 |
| 13 | FR-13 (promotion steps) | note | Missing: the source hash is compared before the copy; the edit scope names `docs/` for design-document rows only | Fixed: both added to the common promotion steps |
| 14 | Summary accuracy (Armb row) | note | "base text of today's command under another name" overstated: armb differs from today's command in eight hunks | Fixed: "older base text ... differs from today's command in eight hunks" |

No requirement is left unmet and none is deferred to "Decisions asked of the owner" except the inherited-path choice named in row 4, which is asked there as its own entry.
