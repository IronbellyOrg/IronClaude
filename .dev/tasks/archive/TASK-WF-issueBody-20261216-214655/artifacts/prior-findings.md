```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.74
citations_total: 87
citations_revalidated: 84
citations_dropped: 3
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, pre-execution): TASK-WF-issueBody-20261216-203255

Verdict: FAIL (2 blocking findings: reviewer-1:F2, reviewer-2:F1). Status partial: 3 text citations were dropped by the evidence gate and the invariant probe left INV-006 unaddressed.

## Evidence gate (Wave 5)

87 citations re-read, 84 held, 3 dropped. None of the 3 is in the findings-v2 block, so no grade changes. Dropped: tests/pr_submit/test_static_grep.py:384 (a behaviour test, not a substring check; affects the wording of reviewer-1:F7), sc-workflow-protocol refs/00_mdtm_template_simple_task.md:13 (supports the finding but not as quoted; reviewer-2:F1 stands on its other citations), .pre-commit-config.yaml:9 (trailing-whitespace hook excludes .md files, so the reason for downgrading reviewer-2:F3 to a Note is weaker than stated; git diff --check is unmentioned for rehearsal.md).

## Inferred requirements (Pass 2)

17 inferred rows (no labelled ids), each quote-pinned to source.md: see artifacts/coverage-matrix.json. Union coverage by word containment 0.5882; by meaning the plan covers 16 of 17 (INF-011, lint and the full suite, is the gap that reviewer-2:F1 reports).

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (sonnet:analyzer) -->
<!-- Merge date: 2026-12-16T21:31:23Z -->

# Merged reviewer card: pre-execution audit of TASK-WF-issueBody-20261216-203255

- Cards merged: reviewer-1 (analyzer persona, sonnet class, Tasks 1 to 5) and reviewer-2 (qa persona, haiku class, coverage, acceptance and Task 8).
- Base: Variant 1 (sonnet:analyzer), file variant-1-original.md; Variant 2 (haiku:qa) contributes reviewer-2:F1, F2 and F3.
- Depth: standard. Debate convergence: 88.5% (23 of 26 points, threshold 80%), status BLOCKED_BY_INVARIANTS.
- Artifacts folder: /home/coder/workspaces/worktrees/IronClaude/fix-record-sh-rehearsal-gaps/.dev/reflect/pre-issueBody-20261216203643/adversarial/adversarial/

## Summary

<!-- Source: Variant 1 (sonnet:analyzer), Summary + Variant 2 (haiku:qa), Summary -> Target Summary sentences 1 and 2, Change #1, Disposition: merged-from-multiple, Decision basis: A-003, A-004 -->
Two cards were merged: reviewer-1 checked Tasks 1 to 5 of the plan against the real scripts and tests, and reviewer-2 checked coverage, acceptance and Task 8. In plain words, the operating system caps one command-line argument at 131,072 bytes, so a catalogue-sized JSON value handed to `jq` (the JSON command-line tool) as an argument makes it fail.

<!-- Source: Variant 1 (sonnet:analyzer), Summary sentences 2 and 3 -> Target Summary sentences 3 and 4, Change #1, Disposition: preserved-exact -->
The diagnosis holds: `build_rows` passes the whole `SUBS` JSON as one `--argjson subs` argument (record.sh:656) and the same pattern sits at record.sh:812, file-tests.sh:407 and common.sh:378. The fix pattern already exists in the repo (tests/pr_submit/test_static_grep.py:335-338).

<!-- Source: Debate (Round 2 verdict table / orchestrator), "Finding Verdicts Reached by the Debate" -> Target Summary sentences 5 to 8, Change #1, Disposition: modified, Decision basis: A-003, Convergence Assessment -->
After the debate the ten card findings stand as 2 blocking (reviewer-1:F2, reviewer-2:F1), 3 Medium (reviewer-1:F1, reviewer-1:F3, reviewer-2:F2), 3 Notes kept as Notes (reviewer-1:F5, reviewer-1:F6, reviewer-1:F7), 1 Note downgraded from blocking (reviewer-2:F3) and 1 rejected (reviewer-1:F4). Three card grades were lowered by the debate: reviewer-1:F1 and reviewer-2:F2 from blocking to Medium, and reviewer-2:F3 from blocking to Note. The overall verdict is FAIL, and it rests on two near-even calls: reviewer-2:F1 at 55% and reviewer-1:F2 at 52%. The debate also surfaced observations that neither card raised, listed apart from the findings, and one of them (INV-006, HIGH severity) was left unaddressed and blocked convergence.

## Findings

### reviewer-1:F1

<!-- Source: Variant 1 (sonnet:analyzer), Finding F1 -> Target reviewer-1:F1 grade lines, Change #2, Disposition: modified, Decision basis: C-001, X-001, X-002 -->
Card grade: severity MAJOR, blocking true, category unpassable-check, refs [], calibration 0.6
Merged grade: MAJOR, blocking false (Medium)

<!-- Source: Variant 1 (sonnet:analyzer), Finding F1 claim -> Target reviewer-1:F1 Claim, Change #2, Disposition: preserved-exact -->
Claim: Task 3's example prefix before $FINAL_JQ removes the exact string "$FINAL_JQ" that test_release_testing_record.py:3041 counts once, so the 'existing tests pass without edits' criterion fails if the example is followed.

<!-- Source: Variant 1 (sonnet:analyzer), Finding F1 citations -> Target reviewer-1:F1 Citations, Change #2, Disposition: preserved-exact -->
Citations:
- role: plan, path: .dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md, lines 57-57
- role: plan, path: tests/skills/test_release_testing_record.py, lines 3041-3041
- role: plan, path: src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh, lines 812-813

<!-- Source: Debate (Round 1 and Round 2 / Round 2.5), C-001, X-001, X-002, INV-010, INV-013 -> Target reviewer-1:F1 debate evidence, Change #2, Disposition: modified, Decision basis: C-001 -->
Debate evidence:
- The pin is at tests/skills/test_release_testing_record.py:3041 (`text.count('"$FINAL_JQ"') == 1 and text.count("compute_build\n") == 2`).
- The single use of `"$FINAL_JQ"` is at record.sh:813 (the card cites record.sh:812-813); plan line 51 names only the `compute_build\n` half of that assertion.
- Task 3 also requires every existing test to pass unedited and `FINAL_JQ` unchanged (card prose, finding 1), so the collision cannot be settled by editing the pin. <!-- Source: Variant 1 (sonnet:analyzer), card prose finding 1 -> Target reviewer-1:F1 debate evidence, Change #2, Disposition: preserved-exact, restored by the orchestrator after merge-log dropped-anchor row 5 -->
- The prefix must end with `|` because `def lastw` is the first token of the heredoc (record.sh:502-503).
- Workable route: keep one `"$FINAL_JQ"` token as the whole program argument and put the rebinding in a variable (INV-013, INV-010: a `def` after the rebinding is valid in jq 1.7).
- Both advocates verified the collision and both graded it Medium (58% and 57%); plan line 57 says "for example", and the reviewer-1 brief rated it Medium (reviewer-1 brief line 9).

VERDICT reviewer-1:F1: KEPT AS MEDIUM (downgraded from blocking). Reason: the collision with the pin at tests/skills/test_release_testing_record.py:3041 is real and plan line 51 names only the other half of that assertion, but plan line 57 says "for example", the criterion at plan line 64 stays passable by keeping one "$FINAL_JQ" token, the first run of the existing test exposes it, and the reviewer-1 brief itself rated it Medium (reviewer-briefs/reviewer-1.md:9). Debate confidence 58% and 57%.

<!-- Source: Debate (verdict table), row reviewer-1:F1 -> Target reviewer-1:F1 VERDICT line, Change #2, Disposition: modified, Decision basis: C-001, X-001, X-002 -->
<!-- Source: Variant 1 (sonnet:analyzer), calibration_per_finding F1 0.6 -> Target reviewer-1:F1 card grade line, Change #2, Disposition: preserved-exact -->
### reviewer-1:F2

<!-- Source: Variant 1 (sonnet:analyzer), Finding F2 -> Target reviewer-1:F2 grade lines, Change #3, Disposition: preserved-exact, Decision basis: C-002 -->
Card grade: severity MAJOR, blocking true, category unpassable-check, refs [], calibration 0.78
Merged grade: MAJOR, blocking true

<!-- Source: Variant 1 (sonnet:analyzer), Finding F2 claim -> Target reviewer-1:F2 Claim, Change #3, Disposition: preserved-exact -->
Claim: Task 2 criterion 2 proves the 'matching the rows' refusal with a non-JSON sub-issue list, but read_subs refuses first with a different message, and no existing test covers that refusal; only a jq stub can reach it.

<!-- Source: Variant 1 (sonnet:analyzer), Finding F2 citations -> Target reviewer-1:F2 Citations, Change #3, Disposition: preserved-exact -->
Citations:
- role: plan, path: .dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md, lines 50-50
- role: plan, path: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh, lines 259-264
- role: plan, path: src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh, lines 656-670

<!-- Source: Debate (Round 2 / Round 2.5), C-002, INV-005 -> Target reviewer-1:F2 debate evidence (repair route), Change #3, Disposition: modified, Decision basis: C-002 -->
Debate evidence (repair route):
- Repair text proposed in Round 2 for plan line 50: "The refusal ... is still reachable: a new test puts a `jq` wrapper in `repo.bin_dir` that fails only the call that binds `subs` and asserts that line and exit 1 (a non-JSON sub-issue list is refused earlier by `read_subs` with `the sub-issue list of #P is not JSON`, so it does not reach this line)."
- Task 3's last criterion (plan line 65) needs the same route for `computing the statuses`, keyed on the `rows` binding because `read_results` also uses `--slurpfile` (record.sh:682).
- Feasibility: `ScratchRepo.env()` puts `bin_dir` first on PATH (tests/skills/release_testing_fakes.py:437); precedent is tests/skills/test_release_testing_file_tests.py:553-559 (the reviewer-1 card cites the stub at tests/skills/test_release_testing_file_tests.py:555).
- INV-005 confirmed that `read_subs` refuses a non-JSON sub-issue list first with a different message (common.sh:259-264), so the plan's stated condition cannot reach record.sh:670.
- The two refusal lines in question are `jq failed while matching the rows to their issues` (record.sh:670, Task 2 criterion 2) and `jq failed while computing the statuses` (Task 3's last criterion); no existing test contains either text.

VERDICT reviewer-1:F2: KEPT AS BLOCKING (borderline, 52% from each advocate). Reason: plan line 50 names a non-JSON sub-issue list as the route, but read_subs (src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:259-264) refuses that input first with a different message, so record.sh:670 cannot be reached that way, and no existing test contains either refusal text; the criterion is meetable only by a new jq-wrapper test. It drops to Medium if the clause "for a sub-issue list that is not valid JSON" is read as an example.

<!-- Source: Debate (verdict table), row reviewer-1:F2 -> Target reviewer-1:F2 VERDICT line, Change #3, Disposition: modified, Decision basis: C-002 -->
<!-- Source: Variant 1 (sonnet:analyzer), calibration_per_finding F2 0.78 -> Target reviewer-1:F2 card grade line, Change #3, Disposition: preserved-exact -->

### reviewer-1:F3

<!-- Source: Variant 1 (sonnet:analyzer), Finding F3 -> Target reviewer-1:F3 grade lines, Change #4, Disposition: preserved-exact, Decision basis: C-003 -->
Card grade: severity MAJOR, blocking false, category contradiction, refs [], calibration 0.8
Merged grade: MAJOR, blocking false (Medium)

<!-- Source: Variant 1 (sonnet:analyzer), Finding F3 claim -> Target reviewer-1:F3 Claim, Change #4, Disposition: preserved-exact -->
Claim: Task 4 keeps PROPOSE_JQ unchanged but --slurpfile wraps rows and humans in an array; the program iterates $rows[] and indexes $humans, so a rebinding prefix is needed and Task 4 does not say so.

<!-- Source: Variant 1 (sonnet:analyzer), Finding F3 citations -> Target reviewer-1:F3 Citations, Change #4, Disposition: preserved-exact -->
Citations:
- role: plan, path: .dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md, lines 73-73
- role: plan, path: src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh, lines 316-326
- role: plan, path: src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh, lines 407-407

<!-- Source: Debate (Round 2 / Round 2.5), C-003, INV-019 -> Target reviewer-1:F3 debate evidence, Change #4, Disposition: modified, Decision basis: C-003 -->
Debate evidence:
- file-tests.sh:316 already binds `$team[0] as $t`, so the rebinding form is already used in that program.
- No `--argfile` appears in the jq used by the reviewer-1 advocate (`jq-1.7`, reviewer-1 advocate Round 2; UNVERIFIED by the reviewer-2 advocate), so a call-site rebinding prefix fixes it without editing `PROPOSE_JQ`.
- `cmd_propose` has no `make_work` call, so only the process-substitution branch applies.
- INV-019: the Task 4 proposal test needs a copy of the skill with its own catalogue, because the real one has 31 rows.

VERDICT reviewer-1:F3: KEPT AS MEDIUM. Reason: file-tests.sh:324-326 iterates $rows[] and indexes $humans, --slurpfile wraps each value in a one-element array, file-tests.sh:316 already shows the $team[0] rebinding, and plan line 73 says to keep PROPOSE_JQ without naming the rebinding; the new Task 4 test would expose it, so it is not blocking. Debate confidence 82% and 72%.

<!-- Source: Debate (verdict table), row reviewer-1:F3 -> Target reviewer-1:F3 VERDICT line, Change #4, Disposition: modified, Decision basis: C-003 -->
<!-- Source: Variant 1 (sonnet:analyzer), calibration_per_finding F3 0.8 -> Target reviewer-1:F3 card grade line, Change #4, Disposition: preserved-exact -->

### reviewer-1:F4

<!-- Source: Variant 1 (sonnet:analyzer), Finding F4 -> Target reviewer-1:F4 grade lines, Change #5, Disposition: modified, Decision basis: C-004 -->
Card grade: severity MAJOR, blocking false, category contradiction, refs [], calibration 0.35
Merged grade: REJECTED (not graded; excluded from the findings-v2 block)

<!-- Source: Variant 1 (sonnet:analyzer), Finding F4 claim -> Target reviewer-1:F4 Claim, Change #5, Disposition: preserved-exact -->
Claim: Task 3 leaves WARNS optional, but WARNS grows per merged PR and Task 5 forbids 'grows' next to 'kept'; the Task 5 static-test variable list omits WARNS, so the two tasks disagree on --arg warns.

<!-- Source: Variant 1 (sonnet:analyzer), Finding F4 citations -> Target reviewer-1:F4 Citations, Change #5, Disposition: preserved-exact -->
Citations:
- role: plan, path: .dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md, lines 57-57
- role: plan, path: .dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md, lines 91-94
- role: plan, path: src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh, lines 821-821

<!-- Source: Debate (Round 1 and Round 2), C-004 -> Target reviewer-1:F4 refuting evidence, Change #5, Disposition: modified, Decision basis: C-004 -->
Debate evidence (refutation):
- record.sh:624 reads at most 500 commits (`git log --first-parent -n 500`), and record.sh:622 appends 8 bytes per odd commit.
- The writers of `WARNS` are at record.sh:631-634 (record.sh:631 and record.sh:634); the single reader is record.sh:821; the single caller is record.sh:806.
- The most `WARNS` can hold is about 4,000 bytes, far below 131,072.
- Plan line 57 ("if it can reach the limit") and plan line 91 (WARNS is not in the list) are consistent with that bound.
- Optional Note: the Task 5 audit row for warns can say "bounded by -n 500".

VERDICT reviewer-1:F4: REJECTED. Reason: WARNS cannot reach 131,072 bytes: read_fixes reads at most 500 commits (record.sh:624), appends 8 bytes per odd commit (record.sh:622) or fixed text (record.sh:631, 634), and WARNS has one reader (record.sh:821); plan line 57 already conditions the move on "if it can reach the limit" and plan line 91 is consistent. Rejected by both advocates (82% and 80%) and the card's own calibration was the lowest (0.35). Optional Note: the Task 5 audit row for warns can say "bounded by -n 500".

<!-- Source: Debate (verdict table), row reviewer-1:F4 -> Target reviewer-1:F4 VERDICT line, Change #5, Disposition: modified, Decision basis: C-004 -->
<!-- Source: Variant 1 (sonnet:analyzer), calibration_per_finding F4 0.35 -> Target reviewer-1:F4 card grade line, Change #5, Disposition: preserved-exact -->

### reviewer-1:F5

<!-- Source: Variant 1 (sonnet:analyzer), Finding F5 -> Target reviewer-1:F5 grade lines, Change #6, Disposition: preserved-exact, Decision basis: C-005, X-006 -->
Card grade: severity MINOR, blocking false, category other, refs [], calibration 0.65
Merged grade: MINOR, blocking false (Note)

<!-- Source: Variant 1 (sonnet:analyzer), Finding F5 claim -> Target reviewer-1:F5 Claim, Change #6, Disposition: preserved-exact -->
Claim: Size estimates are off: criteria entries are clipped to 200+300 characters, so about 250-300 entries reach 131,072 bytes, not thousands; waivers need about 300 comments. Cost note only; GitHub-side limits not verified.

<!-- Source: Variant 1 (sonnet:analyzer), Finding F5 citations -> Target reviewer-1:F5 Citations, Change #6, Disposition: preserved-exact -->
Citations:
- role: plan, path: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh, lines 333-347
- role: plan, path: src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh, lines 643-648

<!-- Source: Debate (Round 2), C-005, X-006, INV-017 -> Target reviewer-1:F5 debate evidence, Change #6, Disposition: modified, Decision basis: C-005 -->
Debate evidence:
- Clips are at common.sh:338 (200) and common.sh:341 (300), and at record.sh:483 (200); about 250 to 300 criteria entries reach the limit. Waiver sizing: see observation INV-017.

VERDICT reviewer-1:F5: KEPT AS NOTE. Reason: criteria entries are clipped at common.sh:338 (200 characters), common.sh:341 (300) and record.sh:483 (200), so about 250 to 300 entries reach 131,072 bytes and "thousands" is oversized but harmless, with waiver sizing covered by observation INV-017. Debate confidence 70% and 70%.

<!-- Source: Debate (verdict table), row reviewer-1:F5 -> Target reviewer-1:F5 VERDICT line, Change #6, Disposition: modified, Decision basis: C-005 -->
<!-- Source: Variant 1 (sonnet:analyzer), calibration_per_finding F5 0.65 -> Target reviewer-1:F5 card grade line, Change #6, Disposition: preserved-exact -->

### reviewer-1:F6

<!-- Source: Variant 1 (sonnet:analyzer), Finding F6 -> Target reviewer-1:F6 grade lines, Change #6, Disposition: preserved-exact, Decision basis: C-006 -->
Card grade: severity MINOR, blocking false, category other, refs [], calibration 0.75
Merged grade: MINOR, blocking false (Note)

<!-- Source: Variant 1 (sonnet:analyzer), Finding F6 claim -> Target reviewer-1:F6 Claim, Change #6, Disposition: preserved-exact -->
Claim: The failing-first tests of Tasks 1, 3 and 4 depend on the 131,072-byte per-argument cap, which holds on 4 KiB-page Linux; other platforms may not fail before the fix, so the before-artifacts are host-specific.

<!-- Source: Variant 1 (sonnet:analyzer), Finding F6 citations -> Target reviewer-1:F6 Citations, Change #6, Disposition: preserved-exact -->
Citations:
- role: plan, path: .dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md, lines 30-32

<!-- Source: Debate (Round 2.5), C-006, INV-007 -> Target reviewer-1:F6 debate evidence, Change #6, Disposition: modified, Decision basis: C-006 -->
Debate evidence:
- INV-007 measured on this host that a 131,071-character `--arg` runs and a 131,072-character one fails with `Argument list too long`; behaviour at other page sizes is UNVERIFIED.

VERDICT reviewer-1:F6: KEPT AS NOTE. Reason: INV-007 measured on this host that a 131,071-character --arg runs and a 131,072-character one fails with "Argument list too long", while the behaviour at other page sizes is UNVERIFIED. Debate confidence 60% and 62%.

<!-- Source: Debate (verdict table), row reviewer-1:F6 -> Target reviewer-1:F6 VERDICT line, Change #6, Disposition: modified, Decision basis: C-006 -->
<!-- Source: Variant 1 (sonnet:analyzer), calibration_per_finding F6 0.75 -> Target reviewer-1:F6 card grade line, Change #6, Disposition: preserved-exact -->

### reviewer-1:F7

<!-- Source: Variant 1 (sonnet:analyzer), Finding F7 -> Target reviewer-1:F7 grade lines, Change #6, Disposition: preserved-exact, Decision basis: C-007 -->
Card grade: severity MINOR, blocking false, category other, refs [], calibration 0.75
Merged grade: MINOR, blocking false (Note)

<!-- Source: Variant 1 (sonnet:analyzer), Finding F7 claim -> Target reviewer-1:F7 Claim, Change #6, Disposition: preserved-exact -->
Claim: Task 5's static test must match the option's own value; several jq statements pair a short --arg with a growing variable on stdin (record.sh:643-648, common.sh:399), so a line-based check would give false positives.

<!-- Source: Variant 1 (sonnet:analyzer), Finding F7 citations -> Target reviewer-1:F7 Citations, Change #6, Disposition: preserved-exact -->
Citations:
- role: plan, path: .dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md, lines 91-91
- role: plan, path: src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh, lines 643-648
- role: plan, path: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh, lines 399-399

<!-- Source: Debate (Round 2), C-007 -> Target reviewer-1:F7 debate evidence, Change #6, Disposition: modified, Decision basis: C-007 -->
Debate evidence:
- Only common.sh:399 pairs `--arg id` and `<<<"$humans"` on one line; record.sh:643 and record.sh:648 are separate lines. The precedent at tests/pr_submit/test_static_grep.py:335-338 and :384 is a substring check.
- The reviewer-1 card prose also lists common.sh:269-270 beside record.sh:643-648 and common.sh:399 as statements of this kind.

VERDICT reviewer-1:F7: KEPT AS NOTE. Reason: only common.sh:399 pairs --arg id and <<<"$humans" on one line while record.sh:643 and record.sh:648 are separate lines, and the precedent test at tests/pr_submit/test_static_grep.py:335-338 and :384 is a substring check. Debate confidence 55% and 62%.

<!-- Source: Debate (verdict table), row reviewer-1:F7 -> Target reviewer-1:F7 VERDICT line, Change #6, Disposition: modified, Decision basis: C-007 -->
<!-- Source: Variant 1 (sonnet:analyzer), calibration_per_finding F7 0.75 -> Target reviewer-1:F7 card grade line, Change #6, Disposition: preserved-exact -->

### reviewer-2:F1

<!-- Source: Variant 2 (haiku:qa), Finding F1 -> Target reviewer-2:F1 grade lines, Change #7, Disposition: preserved-exact, Decision basis: C-008, X-003 -->
Card grade: severity MAJOR, blocking true, category missing-requirement, refs [INF-011], calibration 0.85
Merged grade: MAJOR, blocking true

<!-- Source: Variant 2 (haiku:qa), Finding F1 claim -> Target reviewer-2:F1 Claim, Change #7, Disposition: preserved-exact -->
Claim: Blocking (Missing): The plan never requires lint, the full suite, development-copy regeneration and verify-sync to pass. Executor extras are advisory, so they do not satisfy the source's required acceptance gate.

<!-- Source: Variant 2 (haiku:qa), Finding F1 citations and refs INF-011 -> Target reviewer-2:F1 Citations, Change #7, Disposition: preserved-exact -->
Citations:
- role: plan, path: .dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md, lines 93-96
- role: spec, path: .dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/source.md, lines 114-119

<!-- Source: Debate (Round 1, Round 2), C-008, X-003 -> Target reviewer-2:F1 debate evidence, Change #7, Disposition: modified, Decision basis: C-008, X-003 -->
Debate evidence:
- source.md:29 is the acceptance criterion; source.md:106, :114 and :119 repeat the required checks. The plan has no mention of them (a package grep hits only source.md). In plain words: lint (the style check), the full test suite, regeneration of the development copies (`make sync-dev`) and the source-to-copy comparison (`make verify-sync`).
- Executor extras are "never the gate" (sc-implement-protocol SKILL.md:178-190, :13) and omit sync-dev and verify-sync; the reviewer-2 card cites the executor behaviour at src/superclaude/skills/sc-implement-protocol/SKILL.md:178-192.
- The workflow template refs/00_mdtm_template_simple_task.md:13 and :18 and refs/quality-gates.md:22 make the final whole-plan verification executor-owned, but a check may still sit in a task's acceptance criteria.
- Mitigation of harm: .github/workflows/test.yml:6-7, :38, :47, :102, :131 run the gates on the PR, and .pre-commit-config.yaml:138, :153 say pre-commit does not run verify-sync.
- Fix: one acceptance bullet in Task 5 naming `make lint`, `uv run pytest -q`, `make sync-dev` and `make verify-sync`.

VERDICT reviewer-2:F1: KEPT AS BLOCKING (55% from each advocate). Reason: source.md:29 names lint, the full suite and verify-sync after sync-dev as an acceptance criterion; the plan never names them (Task 5 runs three test files only, plan lines 93-96) and the executor treats lint and tests as advisory extras that never include sync-dev or verify-sync (sc-implement-protocol SKILL.md:178-190). CI (.github/workflows/test.yml) catches the gap after the push, which lowers the harm but does not give the criterion an owner.

<!-- Source: Debate (verdict table), row reviewer-2:F1 -> Target reviewer-2:F1 VERDICT line, Change #7, Disposition: modified, Decision basis: C-008, X-003 -->
<!-- Source: Variant 2 (haiku:qa), calibration_per_finding F1 0.85 -> Target reviewer-2:F1 card grade line, Change #7, Disposition: preserved-exact -->

### reviewer-2:F2

<!-- Source: Variant 2 (haiku:qa), Finding F2 -> Target reviewer-2:F2 grade lines, Change #8, Disposition: modified, Decision basis: C-009, X-005 -->
Card grade: severity MAJOR, blocking true, category contradiction, refs [INF-015], calibration 0.55
Merged grade: MAJOR, blocking false (Medium)

<!-- Source: Variant 2 (haiku:qa), Finding F2 claim -> Target reviewer-2:F2 Claim, Change #8, Disposition: preserved-exact -->
Claim: Blocking (Decision): Adding a URL alternative to the shared repository check accepts unrelated untargeted GitHub commands containing that URL. This contradicts the required exception limited to the Project command's explicit issue target.

<!-- Source: Variant 2 (haiku:qa), Finding F2 citations and refs INF-015 -> Target reviewer-2:F2 Citations, Change #8, Disposition: preserved-exact -->
Citations:
- role: plan, path: .dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md, lines 137-143
- role: spec, path: .dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/source.md, lines 105-105

<!-- Source: Debate (Round 1, Round 2), C-009, X-005 -> Target reviewer-2:F2 debate evidence, Change #8, Disposition: modified, Decision basis: C-009, X-005 -->
Debate evidence:
- `REPO_NAMED.search(line)` at tests/skills/test_release_testing_step_files.py:641 is search-anywhere (see also tests/skills/test_release_testing_step_files.py:593-595 and tests/skills/test_release_testing_step_files.py:636-642).
- The plan's sentence "any other `gh` line without a repository is still rejected" is not literally true for a line that merely contains the URL.
- No existing fenced `gh` line of docs/testing/release/rehearsal.md contains `github.com/` (the gh lines are at 50-52, 60-61, 67-69, 114-117, 160-162, 174-176, 184 and 211), and the existing `--repo\s` alternative is equally loose.
- The planned damage test only removes the Project URL and does not detect the broader bypass (card prose, finding 2): it proves the new alternative is the only thing that lets the item-add line pass, not that another `gh` line carrying the URL is rejected. <!-- Source: Variant 2 (haiku:qa), card prose finding 2 -> Target reviewer-2:F2 debate evidence, Change #8, Disposition: preserved-exact, restored by the orchestrator after merge-log dropped-anchor row 7 -->
- A tighter route that satisfies the plan: an anchored `re.match` allowance for the `gh project item-add ... --url https://github.com/<scratch-owner>/<scratch-repo>/issues/` line, beside the existing anchored match at step_files.py:638-640.

VERDICT reviewer-2:F2: KEPT AS MEDIUM (downgraded from blocking). Reason: the mechanism is real (REPO_NAMED is searched anywhere on the line, tests/skills/test_release_testing_step_files.py:641, so a gh line that only mentions the scratch URL would pass after plan line 137), but no existing runbook gh line is affected, the existing --repo alternative is equally loose, nothing a user runs changes, and a one-line anchored allowance satisfies the plan; source.md:105 asks for a narrow exception, so the finding is a defect to fix, not a blocker. Debate confidence 62% and 62%; the card's own calibration was 0.55.

<!-- Source: Debate (verdict table), row reviewer-2:F2 -> Target reviewer-2:F2 VERDICT line, Change #8, Disposition: modified, Decision basis: C-009, X-005 -->
<!-- Source: Variant 2 (haiku:qa), calibration_per_finding F2 0.55 -> Target reviewer-2:F2 card grade line, Change #8, Disposition: preserved-exact -->

### reviewer-2:F3

<!-- Source: Variant 2 (haiku:qa), Finding F3 -> Target reviewer-2:F3 grade lines, Change #9, Disposition: modified, Decision basis: C-010, A-002 -->
Card grade: severity MAJOR, blocking true, category missing-requirement, refs [], calibration 0.65
Merged grade: MINOR, blocking false (Note)

<!-- Source: Variant 2 (haiku:qa), Finding F3 claim -> Target reviewer-2:F3 Claim, Change #9, Disposition: preserved-exact -->
Claim: Blocking (Missing): The source's staged-file allowlist, exclusion of development copies and issue drafts, and whitespace check are absent from both the coverage matrix and the plan's acceptance criteria.

<!-- Source: Variant 2 (haiku:qa), Finding F3 citations -> Target reviewer-2:F3 Citations, Change #9, Disposition: preserved-exact -->
Citations:
- role: spec, path: .dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/source.md, lines 120-120
- role: plan, path: .dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md, lines 17-24
- role: plan, path: .dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md, lines 141-144

<!-- Source: Debate (Round 1, Round 2), C-010, A-001, A-002 -> Target reviewer-2:F3 debate evidence, Change #9, Disposition: modified, Decision basis: C-010, A-002 -->
Debate evidence:
- source.md:120 sits under "How a reviewer verifies" (source.md:115), not under the Acceptance Criteria (source.md:22-29).
- The allowed-files list is plan line 19, and sc-implement refs/qa.md:52 and :61 enforce plan Constraints per task as blocking.
- `.claude/` mirrors are rejected at commit by .pre-commit-config.yaml:140-147, and trailing whitespace by .pre-commit-config.yaml:9.
- Unmentioned in the plan: the `.dev/issues/` drafts exclusion and a reviewer-side `git diff --check`.
- The card's citation of plan lines 17-24 and 141-144 points to Constraints and Task 8 criteria, not a coverage matrix (the matrix is artifacts/coverage-matrix.json); this dispute (A-001) is unresolved.

VERDICT reviewer-2:F3: DOWNGRADED TO NOTE. Reason: the source line it rests on (source.md:120) is a reviewer-side verification bullet (source.md:115), not an acceptance criterion (source.md:22-29); the allowed-files list is plan line 19 and is enforced per task, .claude/ copies and trailing whitespace are blocked at commit by .pre-commit-config.yaml, and only the .dev/issues/ drafts exclusion and git diff --check are unmentioned. Debate confidence 60% and 60%; the card graded it blocking.

<!-- Source: Debate (verdict table), row reviewer-2:F3 -> Target reviewer-2:F3 VERDICT line, Change #9, Disposition: modified, Decision basis: C-010, A-002 -->
<!-- Source: Variant 2 (haiku:qa), calibration_per_finding F3 0.65 -> Target reviewer-2:F3 card grade line, Change #9, Disposition: preserved-exact -->

## Debate-surfaced observations (not card findings)

<!-- Source: Debate (Round 2.5 / orchestrator), invariant-probe.md summary + Invariant Probe Gate (AD-1) -> Target Debate-surfaced observations intro, Change #10, Disposition: modified, Decision basis: A-005, INV-006 -->
These rows are not findings of either card. The finding-level debate did not grade them, and none of them is in the findings-v2 block. They come from the invariant probe (an independent check run after Round 2) and from two notes raised by the advocates, and they concern plan text that neither card examined (Tasks 1, 3, 6 and 7). INV-006 is the HIGH-severity unaddressed item that blocked convergence.

| Id | Severity | Status | Observation | Plain-words fix |
|----|----------|--------|-------------|-----------------|
| INV-006 (Debate-sourced) | HIGH | UNADDRESSED | Plan line 108 says "only the parent needs this step because the script adds each row itself", but no release-testing script adds an issue to the Project: rows are made with `gh issue create ... --parent` (file-tests.sh:810-811), and the helper only waits for the item to appear (`--membership-reads 3`, file-tests.sh:479, sc-issue-protocol refs/prepare.md:23). The orchestrator grep for addProjectV2ItemById and item-add found none in src/superclaude/skills. Whether GitHub adds sub-issues to the parent's Project itself is UNVERIFIED. | Reword the sentence so it does not assert that the script adds rows. <!-- Source: Debate (Round 2.5 / orchestrator), INV-006 -> Target observations row INV-006, Change #10, Disposition: modified, Decision basis: Invariant Probe Gate (AD-1), HIGH UNADDRESSED --> |
| INV-008 (Debate-sourced) | MEDIUM | UNADDRESSED | Plan lines 119 and 124 name `G01C` to `G17C`, but `G16C` has no Tier C section (16 step files have one: G01 to G15 and G17), and no planned test ties the Tier C list to the step files. 31 catalogue ids plus 16 Tier C rows give the 47 filed rows of source.md:16. | Replace `G01C` to `G17C` with the 16 real ids (G16C does not exist), or read the Tier C set from the step files in a test. <!-- Source: Debate (Round 2.5 / orchestrator), INV-008 -> Target observations row INV-008, Change #10, Disposition: modified, Decision basis: Invariant Probe Gate (AD-1), MEDIUM UNADDRESSED --> |
| INV-011 (Debate-sourced) | MEDIUM | UNADDRESSED | Task 1 `extra_subs` with an unknown id become owner-extra rows that need results (`MISSING`, exit 10), so a test that adds extra sub-issues can fail for the wrong reason. | Pad the six `ROW_NUMS` bodies, or give extras another parent's marker. <!-- Source: Debate (Round 2.5 / orchestrator), INV-011 -> Target observations row INV-011, Change #10, Disposition: modified, Decision basis: Invariant Probe Gate (AD-1), MEDIUM UNADDRESSED --> |
| INV-017 (Debate-sourced) | MEDIUM | UNADDRESSED | `lastw` makes the waiver computation quadratic: 1,000 waivers took 23.4 s in the probe, and the harness stops a script after 120 s (tests/skills/release_testing_fakes.py:489), so Task 3's "several thousand" waivers can time out. | Size the waiver test by bytes: about 300 to 400 waivers with 200-character fields. <!-- Source: Debate (Round 2.5 / orchestrator), INV-017 -> Target observations row INV-017, Change #10, Disposition: modified, Decision basis: Invariant Probe Gate (AD-1), MEDIUM UNADDRESSED --> |
| INV-004 (Debate-sourced) | LOW | UNADDRESSED | An empty carry file silently gives `false`. | Guard the write. <!-- Source: Debate (Round 2.5 / orchestrator), INV-004 -> Target observations row INV-004, Change #10, Disposition: modified, Decision basis: Invariant Probe Gate (AD-1), LOW UNADDRESSED --> |
| INV-012 (Debate-sourced) | LOW | UNADDRESSED | `CARRY_JSON` and humans cannot reach the limit, so the heading "tests that enlarge each" overstates. | Reword the heading so it does not claim every moved value can be enlarged. <!-- Source: Debate (Round 2.5 / orchestrator), INV-012 -> Target observations row INV-012, Change #10, Disposition: modified, Decision basis: Invariant Probe Gate (AD-1), LOW UNADDRESSED --> |
| INV-014 (Debate-sourced) | LOW | UNADDRESSED | Whole-file text tests on record.sh and file-tests.sh and the one-definition helper test can trip on new code or comments: test_release_testing_record.py:781-785, :790-794, :802-812, :815-828; test_release_testing_file_tests.py:949-958; test_release_testing_protocol.py:500-512. | Not stated; the listed tests are the ones to check new code against. <!-- Source: Debate (Round 2.5 / orchestrator), INV-014 -> Target observations row INV-014, Change #10, Disposition: modified, Decision basis: Invariant Probe Gate (AD-1), LOW UNADDRESSED --> |
| INV-019 (Debate-sourced) | LOW | UNADDRESSED | The Task 4 proposal test needs a copy of the skill with its own catalogue, because the real one has 31 rows. | Run the proposal test from a copy of the skill with its own catalogue. <!-- Source: Debate (Round 2.5 / orchestrator), INV-019 -> Target observations row INV-019, Change #10, Disposition: modified, Decision basis: Invariant Probe Gate (AD-1), LOW UNADDRESSED --> |
| Advocate Note A (Debate-sourced) | Note | Advocate-surfaced | Task 5 audits promote.sh and says to fix growing values "in the file that holds it" (plan line 89), but promote.sh is not an allowed file (plan line 19) and has only `--argjson n "$PR"` (promote.sh:266-267). | Not stated. <!-- Source: Debate (advocate observation, consensus-summary.md), plan line 89 and promote.sh:266-267 -> Target observations row Advocate Note A, Change #10, Disposition: modified, Decision basis: A-005 --> |
| Advocate Note B (Debate-sourced) | Note | Advocate-surfaced | The allowed-files bullet (plan line 19) does not list the `./artifacts/` files of Tasks 1, 3 and 5. | Not stated. <!-- Source: Debate (advocate observation, consensus-summary.md), plan line 19 -> Target observations row Advocate Note B, Change #10, Disposition: modified, Decision basis: A-005 --> |

## Verdict

OVERALL VERDICT: FAIL

<!-- Source: Debate (Round 2.5 / orchestrator), Convergence Assessment "Overall audit verdict implied by the debate: FAIL" -> Target overall-verdict line above, Change #11, Disposition: modified, Decision basis: A-003 -->

The sets after the debate (the grade rule: FAIL if and only if a blocking finding is open):

- Blocking set: reviewer-1:F2, reviewer-2:F1.
- Medium set: reviewer-1:F1, reviewer-1:F3, reviewer-2:F2.
- Note set: reviewer-1:F5, reviewer-1:F6, reviewer-1:F7, reviewer-2:F3.
- Rejected set: reviewer-1:F4.

<!-- Source: Debate (verdict table "Finding Verdicts Reached by the Debate") -> Target Verdict sets, Change #11, Disposition: modified, Decision basis: A-003 -->

The verdict rests on two close calls, reviewer-2:F1 at 55% and reviewer-1:F2 at 52%, and it would flip only if both were downgraded (A-003).

The debate did not converge cleanly: alignment is 88.5% against the 80% threshold, but convergence is BLOCKED_BY_INVARIANTS because of the HIGH-severity unaddressed item INV-006, so this merged output is a partial result. Three diff points stay unresolved: X-001 (whether reviewer-1:F1 is blocking; both advocates agree its right grade is Medium), A-001 (whether reviewer-2:F3's "coverage matrix" label is right) and A-005 (whether the Task 6 and Task 7 text is sound as written).

<!-- Source: Debate (Round 2.5 / orchestrator), Convergence Assessment, INV-006, X-001, A-001, A-005 -> Target Verdict convergence sentences, Change #11, Disposition: modified, Decision basis: Convergence Assessment -->

Card verdicts (quoted from the cards):

- Variant 1 (sonnet:analyzer), reviewer-1: "FAIL. Two blocking findings (F1, F2); Medium findings F3 and F4 should be repaired in the same revision."
- Variant 2 (haiku:qa), reviewer-2: "FAIL. Three blocking findings remain."

<!-- Source: Variant 1 (sonnet:analyzer), Verdict + Variant 2 (haiku:qa), Verdict -> Target Card verdicts, Change #11, Disposition: preserved-exact -->

## Findings block

<!-- Source: Variant 1 (sonnet:analyzer) and Variant 2 (haiku:qa), Findings block -> Target findings-v2 block, Change #12, Disposition: merged-from-multiple; claim, refs and citations preserved-exact; severity and blocking modified per the debate; card_grade and debate_verdict added -->
Nine objects, one per surviving finding (reviewer-1:F4 is rejected and appears only in the Findings section with its VERDICT line). `severity` and `blocking` are the merged grade; `card_grade` is the original grade of the card.

```findings-v2
{"id":"reviewer-1:F1","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 3's example prefix before $FINAL_JQ removes the exact string \"$FINAL_JQ\" that test_release_testing_record.py:3041 counts once, so the 'existing tests pass without edits' criterion fails if the example is followed.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md","line_start":57,"line_end":57},{"role":"plan","path":"tests/skills/test_release_testing_record.py","line_start":3041,"line_end":3041},{"role":"plan","path":"src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh","line_start":812,"line_end":813}],"card_grade":{"severity":"MAJOR","blocking":true},"debate_verdict":"KEPT AS MEDIUM"}
{"id":"reviewer-1:F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 2 criterion 2 proves the 'matching the rows' refusal with a non-JSON sub-issue list, but read_subs refuses first with a different message, and no existing test covers that refusal; only a jq stub can reach it.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md","line_start":50,"line_end":50},{"role":"plan","path":"src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh","line_start":259,"line_end":264},{"role":"plan","path":"src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh","line_start":656,"line_end":670}],"card_grade":{"severity":"MAJOR","blocking":true},"debate_verdict":"KEPT AS BLOCKING"}
{"id":"reviewer-1:F3","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 4 keeps PROPOSE_JQ unchanged but --slurpfile wraps rows and humans in an array; the program iterates $rows[] and indexes $humans, so a rebinding prefix is needed and Task 4 does not say so.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md","line_start":73,"line_end":73},{"role":"plan","path":"src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh","line_start":316,"line_end":326},{"role":"plan","path":"src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh","line_start":407,"line_end":407}],"card_grade":{"severity":"MAJOR","blocking":false},"debate_verdict":"KEPT AS MEDIUM"}
{"id":"reviewer-1:F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Size estimates are off: criteria entries are clipped to 200+300 characters, so about 250-300 entries reach 131,072 bytes, not thousands; waivers need about 300 comments. Cost note only; GitHub-side limits not verified.","refs":[],"citations":[{"role":"plan","path":"src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh","line_start":333,"line_end":347},{"role":"plan","path":"src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh","line_start":643,"line_end":648}],"card_grade":{"severity":"MINOR","blocking":false},"debate_verdict":"KEPT AS NOTE"}
{"id":"reviewer-1:F6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The failing-first tests of Tasks 1, 3 and 4 depend on the 131,072-byte per-argument cap, which holds on 4 KiB-page Linux; other platforms may not fail before the fix, so the before-artifacts are host-specific.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md","line_start":30,"line_end":32}],"card_grade":{"severity":"MINOR","blocking":false},"debate_verdict":"KEPT AS NOTE"}
{"id":"reviewer-1:F7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 5's static test must match the option's own value; several jq statements pair a short --arg with a growing variable on stdin (record.sh:643-648, common.sh:399), so a line-based check would give false positives.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md","line_start":91,"line_end":91},{"role":"plan","path":"src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh","line_start":643,"line_end":648},{"role":"plan","path":"src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh","line_start":399,"line_end":399}],"card_grade":{"severity":"MINOR","blocking":false},"debate_verdict":"KEPT AS NOTE"}
{"id":"reviewer-2:F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): The plan never requires lint, the full suite, development-copy regeneration and verify-sync to pass. Executor extras are advisory, so they do not satisfy the source's required acceptance gate.","refs":["INF-011"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md","line_start":93,"line_end":96},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/source.md","line_start":114,"line_end":119}],"card_grade":{"severity":"MAJOR","blocking":true},"debate_verdict":"KEPT AS BLOCKING"}
{"id":"reviewer-2:F2","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Blocking (Decision): Adding a URL alternative to the shared repository check accepts unrelated untargeted GitHub commands containing that URL. This contradicts the required exception limited to the Project command's explicit issue target.","refs":["INF-015"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md","line_start":137,"line_end":143},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/source.md","line_start":105,"line_end":105}],"card_grade":{"severity":"MAJOR","blocking":true},"debate_verdict":"KEPT AS MEDIUM"}
{"id":"reviewer-2:F3","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): The source's staged-file allowlist, exclusion of development copies and issue drafts, and whitespace check are absent from both the coverage matrix and the plan's acceptance criteria.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/source.md","line_start":120,"line_end":120},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md","line_start":17,"line_end":24},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-203255/TASK-WF-issueBody-20261216-203255.md","line_start":141,"line_end":144}],"card_grade":{"severity":"MAJOR","blocking":true},"debate_verdict":"DOWNGRADED TO NOTE"}
```

## Card metadata

<!-- Source: Variant 1 (sonnet:analyzer) and Variant 2 (haiku:qa), card header fields and calibration blocks -> Target Card metadata table, Change #13, Disposition: preserved-exact -->

| Field | reviewer-1 (Variant 1) | reviewer-2 (Variant 2) |
|-------|------------------------|------------------------|
| Persona | analyzer | qa |
| Model class | sonnet | haiku |
| Declared model | claude-sonnet-5-5 | claude-haiku-5-5 |
| Observed model | claude-gw-tier1b[1m] | unreported (self-report below names an OpenAI GPT model) |
| Calibrator | opus (diversity: full) | opus (diversity: full) |
| Calibrated confidence | 0.74 | 0.67 |
| citation_grounding | 0.88 | 0.85 |
| coverage_completeness | 0.7 | 0.65 |
| deviation_classification_clarity | 0.6 | 0.7 |
| risk_surface_coverage | 0.78 | 0.65 |
| recommendation_actionability | 0.72 | 0.5 |
| Per-finding calibration | F1 0.6, F2 0.78, F3 0.8, F4 0.35, F5 0.65, F6 0.75, F7 0.75 | F1 0.85, F2 0.55, F3 0.65 |
| Card verdict | FAIL | FAIL |

<!-- Source: Debate (Round 2 / diff-analysis), X-004 -> Target Card metadata provenance note, Change #13, Disposition: modified, Decision basis: X-004 -->
Provenance note (X-004): reviewer-2's header says `claude-haiku-5-5`, while its observed-model line says "unreported (self-report below names an OpenAI GPT model)"; reviewer-1's observed model is `claude-gw-tier1b[1m]` while its header says `claude-sonnet-5-5`. These fields are metadata only and were not used for grading.
