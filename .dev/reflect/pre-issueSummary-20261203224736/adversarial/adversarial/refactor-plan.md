# Refactoring Plan: Merge into Base (Variant 2)

## Overview
- Base: Variant 2 (opus alias, reviewer-2 card, /home/coder/workspaces/worktrees/IronClaude/issue-787/.dev/reflect/pre-issueSummary-20261203224736/adversarial/adversarial/variant-2-original.md)
- Incorporating strengths from: Variant 1 (/home/coder/workspaces/worktrees/IronClaude/issue-787/.dev/reflect/pre-issueSummary-20261203224736/adversarial/adversarial/variant-1-original.md), the debate and the invariant probe
- Output: ONE merged review card `merged-output.md` (findings table with id, final grade, claim, citation path:line, which cards raised it; dropped list; notes; verdict) and `merge-log.md`
- Planned changes: 9
- Risk level: Low (document merge, no code touched)
- Citations in the merged card: path:line, with the three roots written once as absolute paths (plan = /home/coder/workspaces/worktrees/IronClaude/issue-787/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-223214/TASK-WF-issueSummary-20261203-223214.md; skill = /home/coder/workspaces/worktrees/IronClaude/issue-787/src/superclaude/skills/sc-coordinator-protocol/SKILL.md; tests = /home/coder/workspaces/worktrees/IronClaude/issue-787/tests/skills/test_coordinator_protocol.py)
- Every finding keeps its one-line fix. Do not add findings beyond those listed here; do not drop B1 to B3.

## Planned Changes

### Change 1: Add finding B1 (from Variant 1, F1; confirmed by the blind calibrator)
- **Source**: Variant 1, F1
- **Target**: Base findings table, new row, grade Blocking (Decision)
- **Rationale**: debate C-001, X-001; verified by Read: skill SKILL.md:105 "Interrupt a worker ...", test_coordinator_protocol.py:234-244, tests/commands/test_coordinator_command.py:83-90; plan:35-37 and plan:24
- **Claim text**: Task 1 acceptance says SKILL.md has no word "interrupt"; the ordinary (case-insensitive) reading rejects the required Will Not Do bullet at SKILL.md:105, which check_text_rules requires (test:235-240) and check_boundaries makes equal to the command's bullets; the planned edit itself is fine, the acceptance sentence is wrong. A case-sensitive reading passes but tests nothing.
- **Cited**: plan:35 (also plan:24, plan:37); skill SKILL.md:105; tests test_coordinator_protocol.py:234-244
- **Raised by**: reviewer 1 (F1); independent blind calibrator; reviewer 2 said the planned edit passes the checks but did not read plan:35
- **Fix**: replace `no word "interrupt"` with `no occurrence of "interrupt" (case-insensitive) outside ## Will Not Do; retain the existing Will Not Do bullets`
- **Risk**: Low

### Change 2: Merge finding B2 (both cards, F2 and R2-2)
- **Source**: Variant 2 R2-2 (base) with Variant 1 F2
- **Target**: Base finding R2-2, grade Blocking (Decision); one merged row
- **Rationale**: C-002, A-001; plan:87 cannot pass: `.dev/issues/787/` (9 files incl. analysis/), `.dev/reflect/pre-issueSummary-20261203224736/` and the plan package are untracked and appear in `git status --short`; a wrong acceptance check blocks. Correct "8 files" to 9.
- **Fix (orchestrator decision)**: plan:87 reads `git status --short -- . ':(exclude).dev'` (run from the worktree root) lists only the three planned files `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` and `tests/skills/test_coordinator_protocol.py`, nothing staged under `.claude`; drop "and the plan package" from the sentence. Alternative kept in the card: record `git status --short --untracked-files=all` before Task 1 and compare after. Reason for the choice: the baseline breaks again whenever a new .dev folder appears and adds a step the plan does not have; the exclude form still catches an edit anywhere outside .dev.
- **Raised by**: reviewer 1 (F2, inferred), reviewer 2 (R2-2, inferred); confirmed by the session git status
- **Risk**: Low

### Change 3: Keep finding B3 (Variant 2, R2-1)
- **Target**: Base finding R2-1, grade Blocking (Decision); remove the `pytest.raises(..., match=...)` option (both messages name the file and command, plan:46 and plan:59, so it proves nothing); correct "raises first" to "the table check alone rejects these copies"
- **Rationale**: C-003, X-002; plan:82 fixtures for worker-stop, terminal send and run-create-without-row pass with no deny branch; the order is not fixed by plan:59; Task 4 has a discriminating AC (plan:75), Task 5 has none; plan:62 covers only the unbroken skill
- **Fix**: in plan:82 also assert that `check_orca_deny(copy)` raises AssertionError when called directly for those three copies (or add a matching table row to each)
- **Cited**: plan:46, plan:59, plan:82
- **Raised by**: reviewer 2 only
- **Risk**: Low

### Change 4: Re-grade R2-5 to Medium (finding M1)
- **Target**: Base R2-5, Note to Medium
- **Rationale**: C-006, INV-009; the literal rule at plan:46 ("stop at the first token that starts with ... a backtick") yields "worker-start`," for refs/start-worker.md:6 and SKILL.md:61, and the new table rows of SKILL.md are scanned too (closing backtick then `|`); plan:49's exact tuple forces the right outcome, so nothing named rests on it: Medium, not Blocking. V1 would keep Note (not adopted: the literal text is wrong, not just loose)
- **Fix**: plan:46: strip surrounding backticks and trailing punctuation from each word and stop at the first token that starts with `-`, `<`, `$`, a quote, a backtick or `>`, is `|`, or is a file-descriptor redirect such as `2>/dev/null`
- **Cited**: plan:46, plan:49; refs/start-worker.md:6; SKILL.md:61; scripts/load-guide.sh:17
- **Raised by**: reviewer 2 (R2-5 as Note); grade set by the debate
- **Risk**: Low

### Change 5: Keep R2-3 as Note N1 (both cards)
- **Target**: Note: plan:72 "a thirteenth table row added" means 13 total rows, so add 11 distinct rows (INV-005) that are not on the deny list; the cap fails above 12 (plan:46). Reviewer 1 C1 and reviewer 2 R2-3
- **Risk**: Low

### Change 6: Add probe notes N2 to N5 (from the invariant probe, not raised by either card)
- **Target**: Notes section, labelled "raised by the probe"
- N2 (INV-004): a missing `## Allowed Orca commands` heading raises ValueError from `_section` (tests/skills/test_coordinator_protocol.py:51-54), not AssertionError; the Task 4 missing-section test (plan:72) needs an explicit presence assert first
- N3 (INV-008): add tests/skills/test_primitive_dual_surface_lookup.py and tests/skills/test_worker_contract.py to the pytest lists at plan:37 and plan:85 (both read skill text)
- N4 (INV-011): WORKER_ACTOR_RE examples are lowercase (plan:59) but the Task 5 fixtures start with a capital (plan:82), so state case-insensitive; plan:46 returns the file name while plan:49 asserts a relative path `scripts/load-guide.sh`, so say the relative path
- N5 (INV-002): plan:87 mentions the plan package, which sits under .dev and is excluded by the B2 fix; reword accordingly (covered in B2 fix)
- **Risk**: Low

### Change 7: Dropped-findings section
- **Target**: new section "Dropped as not real"
- R2-4 / C3 (WORKER_ACTOR_RE by example): a loose regex is caught by Task 3's pass-on-real-skill check (plan:62); both advocates agreed
- R2-6 (coverage matrix omits 3 parts): the plan has no coverage matrix and the card itself says the plan covers all three (source.md:21, 28, 31 are covered at plan:19, 30-32)
- R2-7 (blanket terminal send stricter than the source): a stated design choice (plan:22), WORKER-CONTRACT.md:177 allows one typed copy but no built wave uses it
- Drift and Regression labels on F1 and F2: labels of a post-execution audit; they are information only, not grades
- **Risk**: Low

### Change 8: "Checked and found sound" list
- **Target**: merge the two sound-check lists into one list; keep the line numbers of Variant 2; add Variant 1's: reduced scope preserved (plan:19), `_files` includes the loader, the table sits after the Wave 0 heading, the watch.md reword; add the debate-verified list (check_ordering, `_waves`, check_file_table, guide_load count)
- **Risk**: Low

### Change 9: Verdict and header
- **Target**: header lines (author classes, debate depth, run notes); verdict FAIL (three Blocking stay); list of unresolved conflicts: C-002 fix choice and C-006 grade, both settled by the orchestrator with reasons given above
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-002 | Variant 1's Deviations section with class and severity labels | Pre-execution plan review; both advocates agreed labels should not be shown; grades alone are used |
| C-002 | Variant 1's recorded-baseline fix as the main fix | Breaks when new .dev folders appear; kept as the stated alternative |
| C-006 | Variant 1's Note grade | The literal rule text is wrong against plan:49 and the SKILL.md table rows (INV-009) |
| C-005, C-007, C-008 | Raised as findings | Not real (see Change 7) |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | A blocking finding is lost | Re-insert from variant-1-original.md F1 |
| 2 | Low | Wrong fix text | Use the baseline alternative |
| 3 | Low | A blocking finding is lost | Re-insert from variant-2-original.md R2-1 |
| 4 | Low | Wrong grade | Revert to Note |
| 5 to 9 | Low | Cosmetic | Edit the section |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-04T00:10:00Z
