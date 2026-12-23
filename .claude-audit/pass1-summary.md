# Pass 1 Summary: Surface Scan

**Date Range**: 2026-12-23 to 2026-12-23
**Total Batches**: 67
**Total Files Audited**: 3310 / 3310 in scope
**Coverage**: 100%

Repository audited at commit 7e11ea76a, branch `ironbelly/cleanup-audit`. Only Pass 1 (the quick "is this junk?" scan) was run. Passes 2 (deeper file review) and 3 (file-to-file comparison) were not. Everything here is a recommendation; this audit deleted and moved nothing. No tests or builds were run.

**Read with care:** most scanning agents read only the opening lines of each file, and in many batches fewer than the 20-30 lines the audit rule asks for.

---

## Aggregate Summary

Pass 1 has no CONSOLIDATE, MOVE or FLAG categories of its own. It sorts files into DELETE, REVIEW (a person decides) or KEEP.

| Category | Count | % of Total |
|----------|-------|-----------|
| DELETE | 9 | 0.3% |
| CONSOLIDATE | 0 (not a Pass 1 category) | 0% |
| MOVE | 0 (not a Pass 1 category) | 0% |
| FLAG | 0 (not a Pass 1 category) | 0% |
| REVIEW: files to look at | 225 | 6.8% |
| REVIEW: code "wiring" note only, not a cleanup finding | 44 | 1.3% |
| KEEP | 3032 | 91.6% |
| BROKEN REF | not counted in this pass | n/a |
| **Total** | **3310** | **100%** |

A "wiring" note means the code has an optional plug-in point or a lookup table that Pass 2 should check. Almost all of those files are in use.

### Finding lists

| List | Files | What is in it |
|------|-------|---------------|
| [Delete candidates](pass1/delete.md) | 9 | Each with the agent's evidence |
| [Merge leads](pass1/merge.md) | see below | Byte-identical files |
| [Move candidates](pass1/move.md) | 0 | Pass 1 does not judge placement, so wrongly placed files may still exist |
| [Source code](pass1/look-at/source-code.md) | 27 | Mostly code with no production caller |
| [Other source files](pass1/look-at/source-other.md) | 28 | Guides, mode files, review settings, rules |
| [Source templates](pass1/look-at/source-templates.md) | 45 | Document and report layouts |
| [Old top-level copies](pass1/look-at/old-root-copies.md) | 39 | Root `agents/`, `commands/`, `skills/` |
| [Plugin folder copy](pass1/look-at/plugin-copy.md) | 17 | `plugins/superclaude/` |
| [Docs](pass1/look-at/docs.md) | 37 | Stale, historical or unlinked documents |
| [Tests](pass1/look-at/tests.md) | 22 | Unused sample data and helpers |
| [Root and scripts](pass1/look-at/root-and-scripts.md) | 10 | Stray or stale top-level files and scripts |
| [Wiring notes](pass1/look-at/wiring-signal.md) | 44 | Notes for Pass 2 |
| [Tracked but ignored](pass1/look-at/tracked-but-ignored.md) | 7 | In git although `.gitignore` ignores them |

The eight "look at" lists from source code through root and scripts add up to the 225. The tracked-but-ignored list is a separate check and is not added to the totals.

**Merge leads** (found by comparing file contents exactly, not by Pass 3): 5 groups of identical files outside the plugin folder copy, plus 88 plugin-copy files identical to their source. Files that are only similar are not listed. Some copies are deliberate, so check before merging.

---

## Coverage Metrics

- **Files in scope**: 3310 (of 58613 tracked files)
- **Files audited**: 3310, each listed once
- **Coverage percentage**: 100%
- **Files not reached**: none
- **Default exclusions applied**: hidden paths (`.claude/`, `.dev/`, `.github/` and others), BMAD planning folders, audit output (`.claude-audit/`)
- **Find-fallback exclusions**: not recorded as used; these apply only when files are listed without git
- **Project exclusions applied**: (none); there is no `.claude-audit/SCOPE.md`

---

## Strongest Cases to Look At

Checked by the orchestrator (the session that ran the audit).

1. **`src/superclaude/cli/audit/` (43 files):** no code outside the package and its tests imports it. Batches marked 39 of them KEEP because a test imports them. This conflicts with how case 2 was labelled. The counts above keep the labels the batches gave.
2. **22 modules in `src/superclaude/cli/pipeline/`** have no production caller and are marked REVIEW (batch 22).
3. **45 files under `src/superclaude/templates/`** are listed for review, mostly because no reader was found. Some are named by a rules file, another template or a test.
4. **39 old files under root `agents/`, `commands/` and `skills/`** (`sc-` prefixed copies and skill copies). The root `.claude-plugin/plugin.json` may load them automatically, so decide that first.
5. **`src/superclaude/rules/core/anti_sycophancy.md`** is byte-identical to `anti_hallucination_task_completion_rules.md` in the same folder. Its content is likely wrong.
6. **`package.json`** runs `bin/install.js` after installing, and `bin/` does not exist.
7. **`src/superclaude/commands/spec-panel.md:220`** tells the agent to read a file by its source checkout path. This breaks the project rule, because that path does not exist in other projects.

---

## Cross-Agent Patterns

### Pattern 1: Code kept alive only by tests, labelled unevenly

- **Observed in**: Batch 22 (pipeline), and the batches covering `cli/audit/` (18 and 19 among them)
- **Description**: Modules that only tests or package re-exports use. Some batches marked such code REVIEW, others KEEP.
- **Impact**: 22 pipeline modules and the 43-file audit package.
- **Recommendation**: Apply one rule to both in Pass 2, then decide each package as a whole.

### Pattern 2: Templates with no reader

- **Observed in**: Batches 9, 65, 66
- **Description**: Layouts that are installed and pinned by the install test, mostly with no command or skill found that uses them.
- **Impact**: 45 files.
- **Recommendation**: Decide them as sets, and update the install test with any removal.

### Pattern 3: Old top-level copies

- **Observed in**: Batches 5, 51, 52, 58, 67
- **Description**: Earlier versions of agents, commands and one skill still sit at the repository root.
- **Impact**: 39 files.
- **Recommendation**: First establish whether the root plugin manifest loads them.

### Pattern 4: Stale or never-built plugin copy

- **Observed in**: Batches 4, 8, 56, 57
- **Description**: `plugins/superclaude/` holds many copies that are out of date or that the plugin build skips.
- **Impact**: 17 files to look at. Some are on a list of known differences (`docs/testing/release/plugin-drift.md`) that a test checks.
- **Recommendation**: Decide per folder, and update that list and the affected tests together.

### Pattern 5: Old documents

- **Observed in**: Batches 5, 6, 7, 8, 52, 53, 54, 55
- **Description**: A stale generated knowledge base, old session notes, past design and release records, and procedures that little or nothing links to.
- **Impact**: 37 files.
- **Recommendation**: Separate history worth keeping from pages that are simply out of date.

### Pattern 6: Sample data that no test loads

- **Observed in**: Batches 11, 12, 13, 14
- **Description**: Saved test inputs that are never read, some planned for later use and some kept as captured evidence.
- **Impact**: 2 delete candidates and several REVIEW entries in the tests list.
- **Recommendation**: Check the planned-use comments and the source notes before removing any.

### Pattern 7: Source files that are never installed or read

- **Observed in**: Batch 60
- **Description**: Mode files and server guides that no installer or runtime reader uses; most are named only by the package file-list test.
- **Impact**: Entries in the other source files list.
- **Recommendation**: Decide whether they are meant to ship.

### Pattern 8: Dependencies that cleanup could break

- **Observed in**: The tracked-but-ignored check, and test entries including batches 4 and 45
- **Description**: 7 files are tracked although `.gitignore` ignores them, and tests need several. Some tests read data under `.dev/`, which this audit did not scan.
- **Impact**: Cleaning `.dev/` could break tests. A new copy of an ignored file would be silently left out of a commit.
- **Recommendation**: Add ignore exceptions for the needed files, and search tests for `.dev/` paths before cleaning it.

---

## Validation Results (Spot-Check)

- **Files spot-checked**: 331 (10% of total audited): all 9 DELETE, 66 REVIEW, 256 KEEP
- **Checkers**: six validator agents. They are AI agents using the same search tools as the scanners, not a person.
- **Result**: 323 confirmed, 8 discrepancies (2.4%). All 9 DELETE findings were confirmed.
- **Discrepancy details**:
  - Wrong label (1): `src/superclaude/commands/__init__.py` was marked REVIEW and should be KEEP. Corrected.
  - False detail (2), corrected in the lists; the REVIEW label stands:
    - `src/superclaude/cli/review/data/review-panel.decide-eval-small2.json`
    - `src/superclaude/cli/review/data/review-panel.reflect-enterprise.json`
  - Wrong or weak citation line (5); the labels stand:
    - `README.md`
    - `plugins/superclaude/hooks/scripts/freshness-pre-edit.sh`
    - `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh`
    - `plugins/superclaude/modes/MODE_Introspection.md`
    - `tests/troubleshoot/e2e-backtest-scenarios.md`
- **Validation status**: PASS (limit 20%)

Full results: [1](pass1/validation/result-1.md), [2](pass1/validation/result-2.md), [3](pass1/validation/result-3.md), [4](pass1/validation/result-4.md), [5](pass1/validation/result-5.md), [6](pass1/validation/result-6.md).

---

## Deduplication Notes

Each file was listed in exactly one batch, so no finding was reported twice and none needed merging. The identical-file groups come from a separate content check, not from repeated batch findings.

---

## Quality Gate Status

| Gate | Status | Evidence |
|------|--------|---------|
| All batches complete | PASS | 67/67 batches marked Complete |
| Required sections present | PASS | All 67 reports have the Delete, Need Decision, Keep and Summary headings (checked by script) |
| Mandatory profiles complete | Not applicable | Per-file profiles belong to Pass 2 |
| Spot-check validation | PASS | 8 discrepancies in 331 (2.4%), limit 20% |
| Coverage threshold met | PASS | 100% of in-scope files listed; no separate target was recorded |

**Overall Pass Status**: PASS, with the limit that many files were judged from their opening lines.

---

## Batch Reports Index

| Batch | Agent | Files | Status | Report Path |
|-------|-------|-------|--------|-------------|
| 1-66 | audit-scanner | 50 each | Complete | `.claude-audit/pass1/batch-01.md` to `batch-66.md` |
| 67 | audit-scanner | 10 | Complete | `.claude-audit/pass1/batch-67.md` |

---

## Notes for Next Pass

- Settle the uneven KEEP and REVIEW labels between `cli/audit/` and `cli/pipeline/`.
- Find out whether the root plugin manifest loads the old top-level copies.
- Read files in full before acting on any finding; Pass 1 mostly read openings.
- Two list entries still carry an old line number: in the tests list, the deferred-replay statement is at line 5 (not 6); in the plugin copy list, the folder scan is at `tests/core/test_codegraph_guide.py:233` (not 232).
- Check the files in the [wiring notes](pass1/look-at/wiring-signal.md).
- Tooling faults to fix:
  - `repo-inventory.sh` restarts batch numbers in each domain, so its batches overlap. The files were re-cut into groups of 50 for this run.
  - The scanner and validator agents have no write tool although their definitions say to write reports. The orchestrator saved their replies word for word.
