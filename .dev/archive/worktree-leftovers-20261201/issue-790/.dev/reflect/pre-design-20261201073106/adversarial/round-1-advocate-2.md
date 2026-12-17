# Round 1 statement, advocate for Variant 2 (reviewer card 2, qa lens)

Path key, all under /home/coder/workspaces/worktrees/IronClaude/issue-790/: PLAN = .dev/tasks/to-do/TASK-WF-design-20261201-072839/TASK-WF-design-20261201-072839.md; SRC = source.md beside it; SPEC = .dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md; LP = src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md; ORCA = src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py; TIP = tests/skills/test_issue_protocol.py; TOW = tests/skills/test_issue_orca_worktree.py; TWC = tests/skills/test_worker_contract.py; WC = src/superclaude/core/WORKER-CONTRACT.md; V1 / V2 = the two cards in this folder. Every citation below was re-read in this round; I ran no command.

## Position summary

Both cards reach PASS and agree on every earlier finding (F1 to F5, N1 to N12) and on coverage. V2 is the better card because it found two real gaps in how the plan's own acceptance checks connect to the tests it asks for (M1, M2) and one real weakness in the final check (M3). V1 reports zero findings, so it cannot warn the executor about any of them. After re-checking my own card, I keep M1, M2 and M3 as Medium, downgrade M4 to the border between Medium and Note, and keep N1 to N5 as Notes, with N4 weakened. None of this turns PASS into FAIL; V2's own verdict already says so (V2:7).

## Steelman of the other card

The strongest case for V1: the plan was regenerated to fix a prior Blocking round, and V1 verifies that every fix landed, with correct plan lines (V1:21-36). Its task-by-task walk (V1:42) is accurate: I confirmed that the renderer builds an explicit `wanted` list (ORCA:882-884), so a `round` block added to the template at Task 7 is ignored until Task 8 selects it, which is why Task 7's byte-identical check (PLAN:117) can pass. V1 also maps all 48 labelled units (V1:40). A reviewer could argue that V2's Mediums are things a competent executor resolves by reading the spec, and that the plan already has a stop-and-report rule for an unmeetable check (PLAN:29), so listing them adds noise. V1's citations are clean (calibration 0.95 at V1:65) and its verdict is right.

Where that falls short: V1's own N1 line says the plan "identifies validation refusals and T14 as evidence that the flags exist" (V1:26, citing PLAN:102, :140-141). That is true of the acceptance bullet, but V1 did not check whether any task writes the validation-refusal test. None does (see M1). A stop-and-report rule is a backstop for a stall, not a reason to leave a predictable stall in the plan. And V1 has no finding at all about T13's level or Task 10's scope, both of which I re-verified below.

## Strengths claimed

- M1 holds. Task 6 tells the executor that in T10 "direct calls raise `ValueError`, flag values go through `module.main([...])` and exit 2" (PLAN:98). Task 9 then requires that "a validation refusal prints `{"status": "failed", ...}` and writes no file" (PLAN:140). A refusal through the command line does not exit 2: `cmd_prompt` catches `ValueError` and emits `failed` (ORCA:912-913), with return code 0 (TOW:1208 asserts `proc.returncode == 0 and data["status"] == "failed"`). Both SPEC:254 ("Each exits 2 or reports `failed`; no file written") and SRC:185 ask for that case. No task in PLAN adds it, and Task 9 edits no test (PLAN:137). So Task 9's refusal check has no test behind it.
- M2 holds. SPEC:257 and SRC:188 define T13 as "`--round 2` ... without `--submit`: none of `PR_TOKENS`". `PR_TOKENS` includes `git push`, `git commit` and `/sc:pr-submit` (TOW:1119). The `worktree` block holds all three (LP:27). Task 6 gives T13 only a name (PLAN:98) and no level. If the executor renders level `worktree`, Task 8's "T13 passes" (PLAN:128) can never be met, and PLAN:29 forbids weakening the test, so the run stops. Level `full` passes, as `test_pr4` does for `full` (TOW:1185-1188).
- M3 holds. The Goal says "every existing pinned test still passes" (PLAN:15); Task 10 runs only six files (PLAN:150, :155). A grep of tests/ finds 18 files that name `launch-prompt.md` or `sc-issue-protocol`, among them tests/commands/test_issue_command.py:235, tests/hooks/test_launch_level_observations.py:260, tests/skills/test_issue_worker_agents.py and tests/skills/test_model_alias_policy.py; tests/skills/test_implement_commit_rules.py:59 and :277 read WC, which Task 2 edits (PLAN:52). I checked the last one: it scans only for `--commit-tasks` (test_implement_commit_rules.py:46, :108-113), so it is not broken. My card already said no actual break was found (V2:17). The second half also holds: PLAN:155 rejects passed-to-failed and passed-to-skipped, but a test id that disappears is neither, and Task 7 may rename one (PLAN:111).
- Checks V1 does not have: the write-verb scan covers only skills, commands and agents (TWC:2203-2207), and the pattern matches `git commit`/`git push`/`gh pr` (TWC:2211-2214), so only the two keys in Task 4 change (V2:39). The section 5 template block of WC is at WC:341-350 with `Outward actions:` at WC:348, as PLAN:52 says.

## Weaknesses identified (in V1)

- V1 marks N1 "resolved" (V1:26) but misses that the refusal half of T10 is never assigned to any task (M1 above). Its N1 line cites PLAN:140-141 as evidence the flags are proven, which is the very bullet that has no test behind it.
- V1 says "Task 9 completes the command-line tests and T14" (V1:42). Task 9 edits no test (PLAN:137-142), so it completes nothing; the tests it relies on come from Task 6.
- V1's "Fully adherent in the plan: 48" (V1:49) is a coverage claim, not a testability claim. T13 and T10 are covered as names, but their behaviour is under-specified (M1, M2). The calibrator already marked V1 down for an unverifiable zero (V1:68).
- V1 does not mention that Task 10 is narrower than the Goal (M3).

## Concessions

- M2: a careful executor who reads SPEC:271 ("`test_pr4` renders only `full` and `worktree` ... test T13 checks the same tokens on rendered round output") might still pick `worktree`, so the risk is real, but most executors will mirror `test_pr4`'s `full` render. I keep Medium at moderate confidence.
- M4: PLAN:161 itself says the closeout audit is "a new issue ... pending ruling R4", so a sensible checker reads PLAN:165 against it. The contradiction is real (an issue number that does not exist), but it is closer to a Note than to M1 to M3. I would accept a Note grade.
- M1, second clause: if the executor follows Task 6 literally (direct calls plus exit-2 cases only), T10 passes as a whole at Task 8, so Task 8's "direct-call part" bullet is observable. The unobservable case arises only if the executor adds the CLI refusal case on their own. The core of M1 (no test for Task 9's refusal check) stands.
- N4 weakens: Task 1 tells the executor to write expected strings "from spec sections 5.1, 5.2, 5.2a and 5.3" (PLAN:37), and SPEC:164, in 5.2a, says "test T2 says so". The duty is reachable by reference, just not stated in T2's own line. It stays a Note.
- N1, N2, N3, N5 are wording issues, as my card already graded them. N1 re-checked: "full" is TIP:298, so inserting after it shifts lines from 299 on, not "below 309" (PLAN:28); no later task cites TIP:299-309, so no harm.
- V1's U-001 walk and its renderer-selection point (ORCA:877-889) are correct and useful; my card says the same more briefly (V2:40).
- V1's citation grounding is at least as good as mine.

## Shared assumptions responses

- A-001 (baseline files and `make lint` green today): QUALIFY. Neither card ran anything (V1:51, V2:45). The plan does not rely on the assumption blindly: Task 1 records the baseline and requires zero failures (PLAN:39, :43), and PLAN:29 makes the executor stop and report a red baseline instead of fixing it. So the assumption is a risk to the run's progress, not to correctness. Both verdicts should have named it as a risk, not only as an unchecked item.
- A-002 (PLAN line numbers refer to the plan as it is on disk now): ACCEPT. I re-read PLAN in full this round; every PLAN line I cite (:15, :28, :29, :37, :44, :52, :98, :102, :111, :128, :137, :140, :150, :155, :161, :165) holds the text both cards attribute to it.

## Per-point positions

| ID | V1\|V2\|BOTH | confidence | evidence |
|---|---|---|---|
| S-001 | V2 | 60 | V2's findings table puts a fix next to each claim (V2:15-23); V1's empty table plus an adherence count (V1:14-17, :46-49) tells the executor nothing to act on, though V1's per-task walk (V1:42) is a fair layout. |
| C-001 | BOTH | 90 | Both cards cite PLAN:42, :70, :27, :68, :98 for F1, F2, F4, F5, and each line holds the fix they describe. |
| C-002 | V2 | 75 | V2 correctly notes that N1's wording fix (PLAN:102, :140) leaves a gap, since no task writes the CLI refusal case required by SPEC:254; V1:26 calls it simply resolved. |
| C-003 | V2 | 85 | PLAN:98 limits T10's flag cases to exit 2, while PLAN:140 needs a `failed` refusal, which `cmd_prompt` returns with exit 0 (ORCA:912-913, TOW:1208). |
| C-004 | V2 | 70 | SPEC:257 and SRC:188 render T13 without `--submit`, and the `worktree` block holds three `PR_TOKENS` (LP:27, TOW:1119), so a `worktree` render can never pass PLAN:128. |
| C-005 | V2 | 80 | PLAN:15 promises every pinned test, PLAN:150 runs six files, and 18 test files name the changed paths; PLAN:155 cannot see a vanished id. |
| C-006 | V2 | 60 | PLAN:165 asks for an issue number for each deferred item, but PLAN:161 gives the closeout audit none; real but Note-weight. |
| C-007 | V2 | 70 | "full" is at TIP:298, so lines from 299 move, not only those below 309 as PLAN:28 says; harmless. |
| C-008 | V2 | 60 | The naming bullet sits in Task 1 (PLAN:44), before any round test exists (PLAN:98); an empty check, low impact. |
| C-009 | V2 | 65 | PLAN:111 renames only if nothing cites the name, yet SPEC:270 and PLAN:111 cite it, so the rename never happens; V1's "safe" reading is also true, only less informative. |
| C-010 | V2 | 55 | SPEC:164 says T2 states the "fix" commit-type carve-out and PLAN:37's T2 line omits it, though PLAN:37 points at section 5.2a, which holds it. |
| C-011 | V2 | 60 | The Task 7 matrix includes `worktree` with `--submit` (PLAN:109), which `main` refuses (ORCA:2037-2038), so only a direct call can render it. |
| C-012 | V2 | 70 | Both PASS verdicts are right, but V2's four Mediums are backed by re-read lines, while V1's zero was marked down by its calibrator (V1:68). |
| C-013 | BOTH | 85 | Both map D1-D6, E1-E12, T1-T18, B1-B8 and C-1 to C-4 to tasks (V1:40, V2:44), and every T-number appears in PLAN:37 or :98. |
| X-001 | V2 | 75 | M1 to M3 are confirmed against PLAN:98/:140, SPEC:257 with LP:27, and PLAN:15/:150, so "no new findings" (V1:17) does not stand; M4 is softer. |
| A-001 | BOTH | 70 | Both cards leave baseline state unchecked (V1:51, V2:45), and PLAN:29 and :43 already handle a red baseline. |
| A-002 | BOTH | 85 | A full re-read of PLAN this round confirms the PLAN lines both cards cite. |
