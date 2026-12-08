# Merge Log

## Metadata
- **Base:** V3 (`variant-3-original.md`, reviewer 3, refactorer, opus)
- **Plan:** `refactor-plan.md` (10 planned changes producing findings M1 to M13; 3 changes not made)
- **Other inputs read:** `variant-1-original.md`, `variant-2-original.md`, `invariant-probe.md`, `debate-transcript.md` (Rounds 1, 2, 2.5 and the scoring matrix), `base-selection.md`, `diff-analysis.md` (topic ids only)
- **Executor:** merge-executor agent
- **Output:** `../merged-card.md` (`.dev/reflect/pre-docsScope-20261201095932/adversarial/merged-card.md`)
- **Changes applied:** 10 of 10 planned changes (13 findings); 0 failed; 0 skipped
- **Status:** success
- **Timestamp:** 2026-12-01T10:31:07Z

## Planned changes

| # | Merged finding | Plan grade | Card grade | Status | Source |
|---|----------------|-----------|-----------|--------|--------|
| 1 | M1 | Blocking (Decision) | Blocking (Decision) | applied | V3 F1 (base); V1 F2; V2 F1; INV-007 |
| 2 | M2 | Blocking (Decision) | Blocking (Decision) | applied | V3 F2 (base); V1 F1; V2 F2; INV-010 |
| 3 | M3 | Blocking (Missing) | Blocking (Missing) | applied | V3 F3 (base, Task 1 only); INV-005 |
| 4 | M4 | Blocking (Decision) | Blocking (Decision) | applied | V3 F5 (base); Round 2 pytest source reading; INV-012 |
| 5 | M5 | Medium | Medium | applied | V3 F7 (base, remedy replaced); V1 F4; V2 F3 (evidence only); INV-001; INV-002 |
| 6 | M6 | Medium | Medium | applied | V3 F4 (base, re-graded); INV-004 |
| 7 | M7 | Medium | Medium | applied | V1 F5 / U-003 (after the Round 2 concession); INV-008 |
| 8 | M8 | Medium | Medium | applied | INV-006 |
| 9 | M9 | Medium | Medium | applied | V1 F3; V3 F6 |
| 10 | M10, M11, M12, M13 | Note | Note | applied | V3 F8 + V2 F4 (C-006); V3 F9; INV-009; X-003 |

### Change 1, M1 (applied)
- **Before:** V3 F1, Blocking (Decision): the picker id in Task 4, the uncovered `source.md:20`, the missing check, and the false `claude-gw-tier3` example.
- **After:** V3 F1 kept. Added V1 F2's full quote of `source.md:20` and its "drop the example" remedy; the test-scan evidence (`test_model_alias_policy.py:110`, `:251-266`), present in V1 F2 and V3 F1 and named in the plan; and INV-007: a whole-file search works today, the new check searches the paragraph for `claude-gw-`, and the rule says whether a bare `claude-gw-` prefix counts.
- **Notes:** V2 F1 cites the scan as `:254-265`. The card keeps `:110` and `:251-266`, as the plan row gives them. Confidence stays at the base 0.8: the plan sets no new value (the debate scoring matrix gives C-001 98%).

### Change 2, M2 (applied)
- **Before:** V3 F2, confidence 0.6, exact counts only.
- **After:** confidence 0.95 (plan). Added V2 F2's point that `uniq -c` strips file names, so the check must compare the named agents. Added INV-010: the check derives 14 as 12 + worker-t1 + judge-t1, does not freeze the totals, and is recomputed after the rebase. Also added: grep counts any `model:` line, the test reads only the frontmatter (`:122-135`).

### Change 3, M3 (applied)
- **Before:** V3 F3, Blocking (Missing), covering Task 1 and (through its wording) Task 4.
- **After:** scoped to Task 1. One line says Task 4's wording is M9. INV-005 added: `:348` pins `audit-scanner`, so the "Enforced" list includes it and "True today" says "the other 11 moved agents".
- **Consequential edit:** V3's sentence "The only exact pins it enforces are `ISSUE_WORKER_PINS` and `OWNER_MODEL_PINS`" would contradict INV-005. It now reads "The exact pins it enforces are ... plus one of the 12 moved agents: `:348` ...".

### Change 4, M4 (applied)
- **Before:** V3 F5, confidence 0.6, "the pytest exit code comes from my knowledge of pytest, not a run".
- **After:** added the Round 2 pytest source reading (`.venv/lib/python3.10/site-packages/_pytest/main.py:855-866`, `.venv/lib/python3.10/site-packages/_pytest/config/__init__.py:125`). The `.venv/...` prefix comes from V2's Round 2 absolute path, and the ranges come from the plan row. The remedy `--include='*.py'` is kept, with INV-012's confirmation.
- **Consequential edit:** the base confidence note said the exit code was not verified, which the added evidence contradicts. Confidence is raised to 0.9, the value the V3 advocate (Round 1) and the V1 advocate (Round 2) gave once the pytest source had been read; base-selection.md also says F5's confidence should rise. The note now says the exit code comes from reading pytest's source, not a run. The title says "can return", because Task 4's search hits a non-test file only if a `.pyc` matches (base text kept).
- **Citation note:** these two pytest citations come from the debate transcript (Round 2) and the plan row, not from a card or the probe. They are included because the plan row names them.

### Change 5, M5 (applied)
- **Before:** V3 F7, Medium, remedy "add a closing commit step or run with `--commit-tasks`", union coverage 12/13 or 13/13.
- **After:** Medium (the advocates' Blocking consensus is overruled, as the plan says). The remedy is replaced by plan text only: the Constraints say the commit is made after `/sc:implement` archives the package, and row INF-013 is corrected. The INV-001 evidence (archive after the last task, `managed-workspace.md:46-70`, `:36`, `commit-step.md:139`) and the INV-002 evidence (`.claude/commands/sc/implement.md:101`, `~/.claude/commands/sc/implement.md:100`, `managed-workspace.md:72`, `:76`, no installed `commit-step.md`) are added. V1 F4's spec quote and V2 F3's `:75-81` citation are added.
- **Removed with the old remedy:** V3's "the union coverage becomes 12/13 or 13/13" sentence, which belonged to the commit-step remedy.
- **Kept:** V3's `SKILL.md:18` bullet, now qualified as the repo copy, with a pointer to M13.
- **Not added:** INV-002's launch-guard caveat (`launch-level-guard.sh:47-48`), which the plan row does not name. INV-003 has no card text: the probe marks it resolved by the same choice (no commit inside the run).

### Change 6, M6 (applied)
- **Before:** V3 F4, Blocking (Decision), confidence 0.65.
- **After:** Medium (V1 and V2 majority). One line gives the plan's reason (C-005 row of "Changes NOT Being Made"). INV-004 added: `test_issue_worker_agents.py:420`, 25 test files. The remedy is now to run `tests/skills/test_issue_*.py` together with the `*.py`-only search. The confidence stays at 0.65, as the plan sets no new value.

### Change 7, M7 (applied)
- **Before:** V1 F5, Medium, 0.55. It cited sections 11.3 and 7.1 as showing no `model` argument, and its remedy said the `/sc:workflow` path is unaffected.
- **After:** narrowed to the calibrator after the Round 2 concession. The section 7.1 clause is attributed to V1 and marked conceded, with no new citation added. INV-008 added: `remediation.md:71` says nothing about a model, so the `/sc:workflow` claim gets the same UNVERIFIED qualifier instead of being stated as fact; the `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` caveat (`inventory:34`) is added; and plan line 77 and line 80 change together.
- **Consequential edit:** V1's remedy "say the `/sc:workflow` path is unaffected" would contradict INV-008, so it is replaced by the qualifier.

### Change 8, M8 (applied)
- **Before:** not in any card (probe INV-006 only).
- **After:** new Medium finding from INV-006 (`pyproject.toml:50-54`, plan lines 47 and 23, `Makefile:50`). Remedy: `uv run --with ruff==0.15.20`.
- **Confidence:** 0.8, set at merge (the probe gives a severity only), and flagged as such in the card.

### Change 9, M9 (applied)
- **Before:** V3 F6 (Medium, 0.6) and V1 F3 (Medium, 0.6).
- **After:** combined and scoped to Task 4. V1 F3's effort-rule evidence (`:92`, `:224-232`), the owner-decision date and the "true but incomplete" point are added. The Task 1 half points to M3.

### Change 10, M10 to M13 (applied, in the order the plan's row 10 lists them)
- **M10:** V3 F8 (base), plus V2 F4's `source.md:14` span and its `coverage-matrix.md:11-23` / lines 27-28 evidence. Confidence is the base 0.7.
- **M11:** V3 F9 unchanged, with the F-number renumbered. Confidence 0.5.
- **M12:** INV-009. The probe's recommended staging list (code files, `.dev/issues/916/`, `.dev/tasks`) is given as the remedy. Confidence 0.7, set at merge.
- **M13:** debate X-003, plus V3 F7's `SKILL.md:18` and INV-002's command-copy lines. Confidence 0.95, from the scoring matrix row for X-003. The installed-copy line range `~/.claude/skills/sc-implement-protocol/SKILL.md:17-19`, which V2's advocate gave in the debate, is not cited, because it is in no card and not in the probe.

### Changes NOT made (checked absent from the card)
| Diff point | Rejected approach | Check |
|------------|-------------------|-------|
| C-003 / X-001 | Add a commit task (Blocking (Missing)) | M5 is Medium, and its remedy adds no task |
| S-001 | V2's Drift labels and MEDIUM table | The card has no deviation labels or severity table; it uses grades only |
| C-005 | Blocking grade for the omitted `test_issue_protocol.py` | M6 is Medium |

### Base content kept (not a planned change)
- V3's "Checked and found sound" section is kept between `## Findings` and `## Grounded vs inferred`, because base-selection.md lists it as a strength to keep and the plan does not remove it. Its citations are kept verbatim in V3's short form, except the Task 3 dependency line, which uses the full plan path. Finding numbers are renumbered (F5 → M4). The last bullet is rewritten from first person ("I did not run pytest, grep or `make`") into a statement that is true of every input: no reviewer and not the probe ran pytest, ruff or `make`. It now says the M4 exit code comes from the pytest source reading. The orchestrator may drop this section if the card must follow the requested shape exactly.

### Path form
- Abbreviated plan citations (`TASK-WF-...md:N`, "plan line N", `P:N`) are written as the full repo-relative path `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:N`, and `source.md:N` as `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:N`. No line number changed.
- These citations are kept in the form their source gives, because they are outside the repo or their source gives no prefix: `~/.claude/...` (installed copies), `sc-workflow-protocol/refs/remediation.md:71` (probe), and the short paths in the kept "Checked and found sound" section.

## Post-merge validation

### Heading structure: PASS
- One H1: `# Merged reviewer card (UC-1 pre-execution review of the issue 916 docs follow-up plan)`, followed by the header provenance comment and the `**Verdict: FAIL.**` line with one sentence.
- H2: `## Findings`, `## Checked and found sound`, `## Grounded vs inferred`. `## Grounded vs inferred` is last and ends with `reviewer_model_self_report: merged by the merge-executor agent`. No `## Deviations` section.
- H3: `### M1` to `### M13`, in the plan's order, with no gaps and no skipped levels. Each has **Evidence:**, **What changes if corrected:**, **Confidence:** (a value from 0 to 1) and **Sources:**, plus at least one `<!-- Source: ... -->` comment.

### Grades match the plan: PASS
- M1 Blocking (Decision), M2 Blocking (Decision), M3 Blocking (Missing), M4 Blocking (Decision), M5 to M9 Medium, M10 to M13 Note. Every heading uses one of the four allowed grade strings. The verdict sentence names exactly M1 to M4 as blocking, which matches the plan's "FAIL (4 Blocking findings)".

### No citation absent from the inputs: PASS
- Method: every backticked `file:line` token in the card (93 distinct tokens) was extracted mechanically. Each one's basename and line part was searched in the input files. Plan citations were also matched against the inputs' aliases (`TASK-WF-...md:N`, "plan line N", `P:N`, `TASK-WF:N`).
- Result: 88 matched literally. 5 matched only in combined form, and each was checked by hand against its source: `caller-override-inventory-tiers.md:24` (V1 F5 `:24`, probe `17,24`), `:34` (probe INV-008), plan `:80` (probe INV-008, "line 80"), `test_model_alias_policy.py:122-135` (probe INV-010 `:122-135`), and `:92` (V1 F3 `:92`).
- The two pytest citations in M4 come from the debate transcript and the plan, not from a card or the probe (see Change 4).
- No line number was renumbered or invented.

### No new contradiction: PASS
- M3's enforced pins now include `audit-scanner` (INV-005), which agrees with M2's 14 tier1b total and the "other 11" true-today wording.
- M4's confidence note and the "Checked and found sound" last bullet both say the exit code comes from pytest's source, not a run. The base's "known behaviour" wording is removed from both.
- M5, M12 and M13 agree. The commit stays outside the run, M12 adds the staging list to M5's Constraints statement, and M13 explains why a commit flag cannot be relied on. No finding still asks for a commit task.
- M6 (Medium) and M4 (Blocking) agree on which part blocks.
- M7 no longer states that the `/sc:workflow` path is unaffected, which agrees with INV-008.
- M9 and M3 split Task 4 and Task 1 without overlap.
- Remaining tension, carried over from the inputs: M1's confidence (0.8, base) is lower than the debate's 98% agreement. It is kept because the plan sets no new value.

## Summary
All 10 planned changes are applied, and the merged card has 13 findings: 4 Blocking (3 Blocking (Decision), 1 Blocking (Missing)), 5 Medium and 4 Note, with verdict FAIL. The executor made these edits beyond the plan's literal rows, each needed so the card does not contradict itself, and all are logged above:
- M3's pin sentence was updated with INV-005.
- M4's confidence was raised and its note rewritten.
- M7's `/sc:workflow` remedy was qualified.
- The union-coverage sentence was removed with V3 F7's replaced remedy.
- Confidence values were set at merge for M8 and M12.

V3's "Checked and found sound" section is kept as base content. Structure, grade, citation and contradiction checks all pass.
