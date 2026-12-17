<!-- Provenance: merged by merge-executor (sc-adversarial-protocol Step 5) -->
<!-- Base: Variant 2 (opus alias, reviewer-2 card, claude-gw-tier1a) -->
<!-- Merged variant: Variant 1 (haiku alias, reviewer-1 card, claude-gw-tier2), the debate (2 rounds), and the invariant probe (Round 2.5) -->
<!-- Merge date: 2026-12-04 -->
<!-- Plan: adversarial/refactor-plan.md (9 changes, auto-approved 2026-12-04T00:10:00Z) -->
<!-- Source tags used below: [Base V2], [V1], [V1+V2], [Probe], [Debate], [Orchestrator] -->

# Merged review card: plan TASK-WF-issueSummary-20261203-223214 vs its source

<!-- Source: Base V2 header, extended by Change 9 (debate depth, rounds, convergence, author classes, run notes) -->

- Plan under review: TASK-WF-issueSummary-20261203-223214 (alias `plan`, path in the legend)
- Grounding root: /home/coder/workspaces/worktrees/IronClaude/issue-787
- Base variant: Variant 2 (opus alias, reviewer-2 card)
- Debate depth: standard
- Rounds: 2, plus the Round 2.5 invariant probe
- Convergence: 0.88 (threshold 0.80, CONVERGED)
- Author classes: reviewer 1 = analyzer persona, haiku alias; reviewer 2 = qa persona, opus alias; invariant probe = independent fault-finder, sonnet; plus one independent blind calibrator that confirmed B1
- Run notes: reviewer 2 states the code index was stale and only Read, Grep and Glob were used; the probe reported no HIGH UNADDRESSED entry; every line citation below was re-read in this merge

## Legend (citation aliases)

<!-- Source: Orchestrator, per refactor-plan Overview (citation format) -->

Roots (full absolute paths, given once):

- `plan` = /home/coder/workspaces/worktrees/IronClaude/issue-787/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-223214/TASK-WF-issueSummary-20261203-223214.md
- `skill` = /home/coder/workspaces/worktrees/IronClaude/issue-787/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
- `tests` = /home/coder/workspaces/worktrees/IronClaude/issue-787/tests/skills/test_coordinator_protocol.py

Other files cited (full absolute paths, given once):

- `cmdtests` = /home/coder/workspaces/worktrees/IronClaude/issue-787/tests/commands/test_coordinator_command.py
- `startup` = /home/coder/workspaces/worktrees/IronClaude/issue-787/tests/skills/test_coordinator_startup_contract.py
- `guideload` = /home/coder/workspaces/worktrees/IronClaude/issue-787/tests/skills/test_coordinator_guide_load.py
- `dual` = /home/coder/workspaces/worktrees/IronClaude/issue-787/tests/skills/test_primitive_dual_surface_lookup.py
- `wctest` = /home/coder/workspaces/worktrees/IronClaude/issue-787/tests/skills/test_worker_contract.py
- `startw` = /home/coder/workspaces/worktrees/IronClaude/issue-787/src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md
- `watch` = /home/coder/workspaces/worktrees/IronClaude/issue-787/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
- `loader` = /home/coder/workspaces/worktrees/IronClaude/issue-787/src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh
- `source` = /home/coder/workspaces/worktrees/IronClaude/issue-787/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-223214/source.md
- `contract` = /home/coder/workspaces/worktrees/IronClaude/issue-787/src/superclaude/core/WORKER-CONTRACT.md

## Findings

<!-- Source: Base V2 table shape; rows B1 from V1 (F1), B2 merged V1 (F2) + V2 (R2-2), B3 from V2 (R2-1), M1 from V2 (R2-5) re-graded by the debate, N1 from V1+V2, N2 to N5 from the probe -->

| id | final grade | claim | citation | raised by | one-line fix |
|---|---|---|---|---|---|
| B1 | Blocking (Decision) | Task 1 acceptance says SKILL.md has no word "interrupt". `check_text_rules` requires the Will Not Do bullet "Interrupt a worker" (`skill:105`) and bans the word only outside that section, and `check_boundaries` makes the skill's Will Not Do bullets equal the command's. The ordinary (case-insensitive) reading therefore rejects a required bullet. A case-sensitive reading passes but tests nothing. The planned edit itself is fine; the acceptance sentence is wrong. | plan:35, plan:24, plan:37, skill:105, tests:234-244, cmdtests:83-90 | reviewer 1 (F1); the independent blind calibrator; reviewer 2 said the planned edit passes the checks but did not read plan:35 | Replace `no word "interrupt"` with `no occurrence of "interrupt" (case-insensitive) outside ## Will Not Do; retain the existing Will Not Do bullets`. |
| B2 | Blocking (Decision) | The last acceptance check of Task 5 cannot pass as written. `.dev/issues/787/` (9 files, including `analysis/`), `.dev/reflect/pre-issueSummary-20261203224736/` and the plan package are untracked and appear in `git status --short`. A wrong acceptance check blocks whatever its cause. | plan:87 | reviewer 1 (F2, inferred); reviewer 2 (R2-2, inferred); confirmed by the session git status | Reword plan:87 to: `git status --short -- . ':(exclude).dev'` (run from the worktree root) lists only `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` and `tests/skills/test_coordinator_protocol.py`, nothing staged under `.claude`; drop "and the plan package" from the sentence. |
| B3 | Blocking (Decision) | The Task 5 negative tests for `worker-stop`, `terminal send` and `run-create` with no table row cannot prove the deny list. Those copies have no table row, so the allowed-table check of Task 2 alone rejects them and they pass even if `check_orca_deny` has no such branch. The order of the two checks is not fixed by plan:59. Task 4 has a discriminating acceptance check (plan:75); Task 5 has none; plan:62 covers only the unbroken skill. | plan:46, plan:59, plan:62, plan:75, plan:82, plan:85 | reviewer 2 only (R2-1); reviewer 1 conceded it in Round 2 | In plan:82 also assert that `check_orca_deny(copy)` raises AssertionError when called directly for those three copies (or add a matching table row to each). |
| M1 | Medium | The rule at plan:46 for where the command words stop ("stop at the first token that starts with `-`, `<`, `$`, a quote, a backtick or a redirect") yields the word "worker-start" with its closing backtick and comma attached, for the Commands line of `startw:6` and the table row at `skill:61`. The new table rows of SKILL.md are scanned too, so the closing backtick is followed by a pipe that is not a stop token. The exact tuples at plan:49 force the right outcome, so nothing named rests on it: Medium, not Blocking. | plan:46, plan:49, startw:6, skill:61, loader:17 | reviewer 2 (R2-5, as a Note); the grade was set by the debate with the probe's INV-009 | In plan:46: strip surrounding backticks and trailing punctuation from each word and stop at the first token that starts with `-`, `<`, `$`, a quote, a backtick or `>`, is `\|`, or is a file-descriptor redirect such as `2>/dev/null`. |
| N1 | Note | Task 4 "a thirteenth table row added" means 13 rows in total. The real table has 2 rows and the cap fails above 12 (plan:46), so the test must add 11 rows, and they must be distinct (rows are keyed by their words) and not on the deny list. | plan:72, plan:46, plan:30 | reviewer 1 (C1, as sound with a wording note); reviewer 2 (R2-3); the probe adds "distinct" (INV-005) | State that the test adds 11 distinct rows that are not on the deny list, for 13 rows in total. |
| N2 | Note | A missing `## Allowed Orca commands` heading raises ValueError from `_section` (it uses `text.index`), not AssertionError, so the Task 4 missing-section test cannot rely on `_section` to raise AssertionError. | tests:51-54, plan:72 | raised by the probe (INV-004) | Add an explicit presence assert for the heading before `_section` is called in `check_orca_commands`. |
| N3 | Note | Two other suites read skill text and are in neither pytest list: `dual` scans SKILL.md text for installed-path lines and `wctest` audits every file under `src/superclaude/skills` for write verbs. | plan:37, plan:85, dual:50-63, wctest:2801-2805 | raised by the probe (INV-008) | Add `tests/skills/test_primitive_dual_surface_lookup.py` and `tests/skills/test_worker_contract.py` to the pytest lists at plan:37 and plan:85. |
| N4 | Note | `WORKER_ACTOR_RE` examples are lowercase (plan:59) but the Task 5 fixtures start with a capital ("A worker runs", "The worker calls", plan:82). Also plan:46 returns the file name while plan:49 asserts the relative path `scripts/load-guide.sh`. | plan:59, plan:82, plan:46, plan:49 | raised by the probe (INV-011) | State that `WORKER_ACTOR_RE` is case-insensitive, and say that the extraction returns the relative path. |
| N5 | Note | plan:87 mentions the plan package, which sits under `.dev` and is excluded by the B2 fix, so the sentence must be reworded with it. | plan:87 | raised by the probe (INV-002) | Reword plan:87 to drop "and the plan package" (covered by the B2 fix). |

## Dropped as not real

<!-- Source: Base V2 findings R2-4, R2-6, R2-7 and V1 labels, dropped per Change 7 and the debate (C-005, C-007, C-008) -->

| item | reason | citation |
|---|---|---|
| R2-4 / C3 (debate C-005): `WORKER_ACTOR_RE` is defined only by example phrases | A loose regex would reject the Wave 2 row, and Task 3's "passes on the real skill" check catches that first. Both advocates agreed. (The case and path points of N4 are a different matter and stay in the table.) | plan:59, plan:62, skill:61 |
| R2-6 (debate C-007): the "coverage matrix" omits three parts of the source | The plan has no coverage matrix, and the card itself says the plan covers all three: preserve scaffolding (source line 21), do not copy the observer and sweep restrictions (source line 28) and the later Run verbs of issue 786 (source line 31) are covered at plan:19 and plan:30-32. | source:21, source:28, source:31, plan:19, plan:30-32 |
| R2-7 (debate C-008): rejecting every `terminal send` is stricter than the source's "terminal send to a worker" | A stated design choice in the plan's Constraints. The contract allows one typed copy, but no built wave uses it, and the deny entry is kept until a wave builds a narrower form. | plan:22, contract:175, contract:177 |
| Drift and Regression labels on F1 and F2 (Variant 1's Deviations section) | These are labels of a post-execution audit; this is a pre-execution plan review, so they are information only and not grades. Both advocates agreed that grades alone are shown. | variant-1-original.md Deviations section (not a line citation; not a finding) |

## Checked and found sound

<!-- Source: Base V2 list with its line numbers, plus V1 items and the debate-verified list, merged per Change 8 -->

From the base card (reviewer 2):

- Coverage: source.md was re-read in full; INF-001, 002, 004 to 008, 010 and 011 map to tasks; INF-003 and INF-009 are handled by the Constraints (plan:17-24).
- The only lowercase `orca ` hits in the skill folder are `skill:61`, `startw:6`, `watch:6` and `loader:17`; the templates have none (re-checked in this merge). The watch.md reword is needed (plan:32).
- Excluded correctly: `refs/orca-guide.md` paths and capitalised "Orca" (plan:46; `skill:23`).
- Task 1 against the existing checks: `check_ordering` (startup:50-76), `_waves` and `_section` (tests:51-54, tests:74-86), `check_file_table` (tests:96-105), `check_codes` (tests:195-205), `check_skill_md` (tests:208-226; SKILL.md has 108 lines against the cap of 200 at tests:30), `check_text_rules` (tests:229-244) and the loader test (guideload:78-82) all remain satisfied by the planned edit.
- Task 2 reuse: `_files` (tests:57-62), `_section` (tests:51-54), the `check_codes` reading pattern (tests:195-205), the `copy` fixture (tests:287-291) and `_edit_skill` (tests:294) all exist.
- The deny entries named in source.md line 12 are each covered in Task 3 (plan:59); the coordinator's own `worker-start` is protected by Task 3's pass check (plan:62) and Task 5's positive fixture (plan:82).
- Order and conflicts: the dependencies are in the right order (plan:44, plan:57, plan:70, plan:80); no task contradicts a Constraint.

From the other card (reviewer 1):

- Reduced scope preserved: one table and one shared scan, no new runtime refusal function (plan:19).
- The existing `_files` reader includes the loader script (tests:57-62 excludes only SKILL.md), so the loader assertion is meaningful.
- The table location is after the Wave 0 heading (plan:30; `skill:38`, `skill:53`), so no dispatch verb appears before it (startup:59-62).
- The watch.md reword avoids an incomplete extracted command (plan:32; `watch:6`).

Verified in the debate (Round 2 rebuttal of Variant 2, and the orchestrator's reads):

- `check_ordering` (startup:50-76), `_waves` (tests:74-86), `check_file_table` (tests:96-105) and the guide-load count (guideload:78-82, which counts the loader script only, so a SKILL.md table row does not change it) hold with the planned edit.
- No other acceptance check in Tasks 1 to 5 fails as written apart from B1, B2 and the wording points above.

## Unresolved conflicts

<!-- Source: Orchestrator and Debate; both settled by the orchestrator in refactor-plan Changes 2 and 4 -->

Both points were left open at the end of the debate (15 of 17 points resolved, convergence 0.88) and are settled by the orchestrator with the reasons below.

1. C-002, the fix choice for B2. Both cards agree on the grade (Blocking (Decision)); only the fix differs. Variant 1 proposed recording `git status --short` before Task 1 and comparing after. Variant 2 first proposed `git status --short -- src tests`, then replaced it with the exclude form. Settled: the exclude form `git status --short -- . ':(exclude).dev'`. Reason: the baseline breaks again whenever a new `.dev` folder appears and adds a step the plan does not have, while the exclude form still catches an edit anywhere outside `.dev`. The alternative is kept here as an option: record `git status --short --untracked-files=all` before Task 1 and compare after Task 5.
2. C-006, the grade of M1. Variant 2 raised it to Medium in Round 2; Variant 1 would keep a Note. Settled: Medium. Reason: the literal rule text at plan:46 is wrong, not just loose, against the exact tuples at plan:49 and against the new table rows of SKILL.md that are scanned too (INV-009). It is not Blocking because plan:49 forces the right outcome and nothing named rests on the rule.

## Verdict

<!-- Source: Base V2 verdict, count updated per Change 9 -->

Verdict: FAIL (3 Blocking findings: B1, B2, B3; 1 Medium: M1; 5 Notes: N1 to N5)
