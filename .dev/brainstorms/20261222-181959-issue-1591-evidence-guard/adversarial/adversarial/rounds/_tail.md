## Scoring Matrix

Winner and confidence per diff point (orchestrator tally of each advocate's final calibrated line: Round 2 for points resolved in Round 2, Round 1 otherwise; "hybrid" means the merged text in the Evidence column; confidence is the mean of the three advocates' stated confidences, rounded).

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | B with A's decision table (hybrid) | 62% | Cause first, then the decision table; presentation only (r1-B, r1-C) |
| S-002 | hybrid | 79% | A's layers (kernel, guard, producers, backup) with B's cause link per FR, numbered ACs and C's one-line outcome per group (r2-A, r2-B, r2-C) |
| S-003 | A | 62% | V / PS / UNVERIFIED legend separates read from inherited facts (r1-A, r1-B) |
| C-001 | hybrid | 80% | Plain-text `.md` header, `result` enum and `complete:` flag from C, no JSON block, `@@ raw a-b sha256=` blocks (r2-A, r2-B, r2-C) |
| C-002 | hybrid | 67% | A's kind registry, B's extra kinds, C's typed results; caps set by S0 calibration |
| C-003 | B | 74% | New `.md` summaries, cite summary lines, no citation map; LC name pattern already allows `.md` (`00_mdtm_template_simple_task.md:20`) |
| C-004 | hybrid | 79% | One elision line per non-empty slot, length-bound guard instead of a label, resend from the hash-checked unredacted spool copy else a new review identity (`qa.md:372-375`) |
| C-005 | hybrid | 70% | CLI `superclaude evidence capture`; policy module beside `vcs_plan.py` (stdlib only, `--no-project`) |
| C-006 | hybrid | 76% | Primary guard in `vcs stage-plan` over `commit_paths` (not `REFUSING_WHYS`), plus pre-commit hook, `/sc:pr-submit` range check and CI |
| C-007 | hybrid | 70% | A's rule table, B's exact-name kinds, C's kinds and range budget; no stream-shape heuristic |
| C-008 | A and B | 81% | Offline CI range job, no archive credentials (C conceded in r2-C) |
| C-009 | C | 72% | C's 28-row table becomes the inspection inventory; a row changes only after bulk and readers are confirmed |
| C-010 | hybrid | 78% | A failed backup blocks retire, not commit; raw detail missing returns `unavailable`, never `pass` |
| C-011 | hybrid | 66% | Existing archive at retire; the coordinator owns a failed or pending archive (r3-C item d) |
| C-012 | A | 70% | S0 calibration first, archive safety before producers write to the spool |
| C-013 | hybrid | 77% | Behavioral red test: old wiring accepts a sub-1000 KB raw log and an unelided prompt, new wiring refuses |
| X-001 | A and B (hybrid) | 82% | Ignored in-worktree spool; self-ignoring folder, one-per-owner weight in the archive (r3-A, r3-B, r3-C) |
| X-002 | A and B (hybrid) | 77% | Backup after commit by the existing fail-closed archive; no network on the commit path (`commit-step.md:145`) |
| X-003 | A and B | 85% | Launch-level pre-push hook unchanged (not installed when `core.hooksPath` is set, `orca_worktree.py:1271-1273`) |
| X-004 | A, with labelled redaction | 72% | One token-shaped value fails the whole archive (`worktree_cleanup.py:4389-4406`); spool copy redacted and labelled |
| X-005 | hybrid | 74% | Whole-package moves of unchanged bytes are exempt; reuse of an old blob as new evidence is checked |
| X-006 | A and B | 78% | Never-drop plus weight 1 per owner folder; explicit skips may not discard protected spool files (r2-C) |
| A-001 | QUALIFY (all) | 80% | Helper bypass is possible; the guard, not the helper, is the control |
| A-002 | QUALIFY (A, B), REJECT then accept as disclosed risk (C) | 70% | Machine loss before archive loses only uncited raw lines |
| A-003 | QUALIFY (all) | 85% | CLI and skill text ship by different routes; STOP with a clear code, never fall back to raw output |
| A-004 | ACCEPT (A, B), QUALIFY (C) | 85% | Old files never rewritten; old citations stay valid |

## Convergence Assessment
- Points resolved: 26 of 26 diff points (S 3, C 13, X 6, A 4)
- Alignment: 100%
- Threshold: 75%
- Status: CONVERGED (after Round 3)
- Unresolved points: none at the diff-point level. Gate history: after Round 2 the convergence score was already 100%, but the invariant probe gate BLOCKED convergence (2 HIGH UNADDRESSED: INV-016, INV-022); Round 3 resolved both with explicit spec text (R8, R9, R11, R12 to R15 in `rounds/r3-C.md`) and the HIGH-UNADDRESSED count is now 0.
- Remaining sub-disagreements (invariant level, settled 2 of 3 for B and C over A): INV-016 scope (check before every citing write, not only Q1 and Q6), INV-011 (no capture-time file-count cap), INV-022 (exact-name kinds with a limit per kind)
- Accepted risks (named by C in Round 3): machine loss before the archive, unbounded spool growth, private unsanitized staging bytes after a crash
