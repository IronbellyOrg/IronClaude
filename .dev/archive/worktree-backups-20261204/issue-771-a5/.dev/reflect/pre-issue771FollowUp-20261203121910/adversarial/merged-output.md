<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (opus:analyzer, reviewer 1 card) -->
<!-- Merge date: 2026-12-03T12:45:00Z -->

# Reviewer verdict (merged), pre-execution, issue 771 follow-up plan

<!-- Source: Base (original, modified) — verdict line replaced per Change #1 -->
Verdict: FAIL (seven Blocking findings: M1-M7; nine Medium: M8-M16; two Notes: M17-M18; two accepted residual limits R1-R2 listed as unaddressed HIGH invariants)

Merged from two reviewer cards (V1 = opus:analyzer, V2 = haiku:qa) after a two-round debate and an invariant probe. Final grades follow debate-transcript.md (Scoring Matrix and Convergence Assessment). Citations are copied from the cards, the probe and the transcript; "plan line N" refers to the plan under review.

## Findings

<!-- Source: Base (original, modified) — findings renumbered M1..M18, ordered Blocking, Medium, Note, per Change #2 -->

### Blocking

<!-- Source: Base N1 (original, new id M1) -->
**M1. Blocking (Missing), Task 3.** [V1 N1; C-004, U-002]
- Claim: `uv run pytest tests/hooks` cannot pass in Task 3. The guard tests take every block message text from the design doc's section 9 table, and the plan adds the two new messages there only in Task 4, which runs after Task 3 and which Task 3 does not depend on.
- Evidence: tests/hooks/test_launch_level_guard.py:36, :89-99, :891-903; id list :50-70, :1715-1716; plan lines 68, 70.
- Fix: Task 3 adds the section-9 rows LL-PUSH-BRANCH and LL-FORCE-ADD, adds both ids to the test's id list and renames `test_design_table_holds_all_eighteen_ids`; Task 4 no longer adds them.

<!-- Source: Base N2 (original, modified) plus Variant 2 QA-1 first half — merged per Change #3 -->
**M2. Blocking (Missing), Tasks 2 and 3.** [V1 N2 + V2 QA-1 first half; C-001, A-003 (REJECT)]
- Claim: The tracked plugin copies of the guard and the identity hook must stay byte-identical to src/ and executable; the plan never updates them, and its scope rule ("edit src/, tests/ and docs/ only") forbids it. tests/cli is in no acceptance command, so a drifted identity hook copy passes every check Task 2 names.
- Evidence: tests/hooks/test_launch_level_guard.py:4753-4758; tests/hooks/test_launch_level_guard_l2_tokens.py:149-151; tests/cli/test_install_hooks.py:977-980 (identity hook copy incl. executable bit), :1142-1145; plan line 23.
- Fix: Tasks 2 and 3 each copy their hook to plugins/superclaude/hooks/scripts/ and keep it executable; add tests/cli/test_install_hooks.py to the acceptance commands; rename the "stamp_three" test; plan line 23 states that the mirror copies under plugins/superclaude/hooks/scripts/ are allowed.

<!-- Source: Base N3 (original, modified) — regraded to Blocking (Safety) with Variant 2 QA-4 evidence, per Change #4 -->
**M3. Blocking (Safety), Task 3(c).** [V1 N3 + V2 QA-4; C-002]
- Claim: The forced-staging check lists only -f, --force and short clusters. Git accepts any unique prefix of a long option, so `git add --f .env` and `git add --forc .env` stage ignored files (first-pass scratch run showed this; neither reviewer ran git). Ignored files such as `.env` can hold secrets.
- Evidence: plan line 55(c); launch-level-guard.sh:576 (letter-cluster handling already used for `gh api`).
- Fix: Task 3(c) treats any non-empty prefix of --force (--f through --force) as forced; add acceptance rows denying --f and --forc.

<!-- Source: Base N4 (original, modified) — regraded to Blocking (Safety), INV-003 provenance, per Change #5 -->
**M4. Blocking (Safety), Task 3(c).** [V1 N4; C-003, U-001; INV-003]
- Claim: The G3 subcommand table only sees a git word in command position, so a table-only check misses `find . -name .env -exec git add -f {} +` and `git rebase -x "git add -f .env" HEAD~1`, forms the guard already catches for commit and push.
- Evidence: launch-level-guard.sh:715 (non-command-position git word skips the table), :601-607 (commit, push, merge also get a whole-text scan), :727 (add, rebase, stash are no-ops), :809 (class loop), :828 (catch-all LL-BROKEN); INV-003 also :625-630.
- Fix: Task 3(c) detects in two places, the table under `add` and the whole-text scan next to :602-607; add the class to the loop (:809) and a FORCEADD:FS row before LL-BROKEN (:828); add acceptance rows for the find -exec and rebase -x forms.

<!-- Source: Variant 2 QA-1 second half; U-008 — inserted per Change #6 -->
**M5. Blocking (Missing), Task 3.** [V2 QA-1 second half; C-005 worker part; U-008 merged here; X-002]
- Claim: Task 1 makes `--branch` mandatory for full-submit, but an existing worker integration test runs branchless `pending --level full-submit` and asserts a one-word bound record; Task 3's required `uv run pytest tests/hooks` runs it and no task migrates it.
- Evidence: tests/hooks/test_launch_level_guard_worker.py:369-395 (:385 runs `pending --level full-submit` with no branch; :395 asserts `bound == level`); plan line 30; plan line 62; plan line 55(d) (pin list presented as complete).
- Fix: Task 3(d) pin list adds the worker test migration: keep the full-level case, pass `--branch` for full-submit and assert the two-line full-submit binding.

<!-- Source: Variant 2 QA-2 merged with Base N5 class-loop placement — per Change #7 -->
**M6. Blocking (Decision), Task 3 acceptance.** [V2 QA-2 + V1 N5 (class-loop placement); C-006, X-003; INV-011]
- Claim: Plan line 59 ("every push ... by LL-PUSH-BRANCH") cannot hold: 55(b) adds the new class only inside the canonical-push check, non-canonical pushes still get LL-PUSH-FORM and protected destinations keep LL-PROTECTED, because the class loop checks PROTECTED before PUSH and PUSHFORM. If the new class is placed before PUSHFORM, `git push origin HEAD` changes from LL-PUSH-FORM to LL-PUSH-BRANCH.
- Evidence: plan lines 55(b), 58, 59; launch-level-guard.sh:739-745 (:743 PUSHFORM inside the canonical branch, :745 other forms), :807-819 (:809 class loop); tests/hooks/test_launch_level_guard.py:2244-2245, :2317.
- Fix: Task 3 rewrites the line-59 acceptance bullet: every FS push without the recorded branch is denied; LL-PUSH-BRANCH only for canonical pushes that would otherwise be allowed; protected destinations keep LL-PROTECTED and non-canonical forms keep LL-PUSH-FORM. Place the new class after PROTECTED and PUSHFORM in the loop at :809. Add acceptance cases `git push origin main`, plain `git push` and `git push origin HEAD` with their existing diagnostics.

<!-- Source: Variant 2 QA-3 + Base N9 first half; ruling from debate-transcript.md Convergence Assessment — per Change #9 -->
**M7. Blocking (Decision), by ruling (55% confidence).** [V2 QA-3 + V1 N9 first half; C-007, X-001; INV-012]
- Claim: The Constraints branch rule (characters, first character, length, reserved names) accepts `issue..9`, Task 1's acceptance refuses it, and `pending --level full-submit --branch ...` is told to validate against the Constraints rule, which Tasks 2 and 3 reuse for the readers. Correcting the rule changes required writer and reader validation and reconciles a named acceptance check. No safety breach follows (both advocates agree).
- Ruling: final grade by the convergence assessment at 55% confidence, the lowest in the matrix. Dissent kept visible: reviewer 1 held Medium (git rejects `..` in ref names; a forged record needs write access to the store, which the guard treats as tampering at launch-level-guard.sh:784). See "Unresolved conflicts".
- Evidence: plan lines 22, 30, 34, 43, 55; launch-level-guard.sh:784.
- Fix: the Constraints rule (plan line 22) adds "no `..`"; the Task 1 writer and the Task 2 and Task 3 readers use `issue..9` as the concrete negative case.

### Medium

<!-- Source: Base N5 first part (original, modified) — reduced to the grid-oracle fixture per Change #8 -->
**M8. Medium, Task 3(d).** [V1 N5 first part; C-005 grid-oracle part]
- Claim: The policy-grid test binds FS with the bare word `full-submit`; after the change every FS push is denied, so the allowed-push rows fail. Mechanical fixture update.
- Evidence: tests/hooks/test_launch_level_guard.py:783, :2243 (PUSH_OK), :2303-2310.
- Fix: Task 3(d) changes the test's FS binding to a two-line record naming branch `feature`; keep the oracle hand-written.

<!-- Source: Variant 2 QA-5 widened by invariant-probe INV-009 — per Change #10 -->
**M9. Medium, Tasks 2 and 3.** [V2 QA-5 widened by INV-009; C-008, U-006]
- Claim: The older-hook compatibility requirement has no acceptance test, and it must cover both older hooks: an older guard degrades a two-line record to worktree level (safe); an older identity hook raises "invalid level" (availability break, see M10).
- Evidence: plan line 21; launch-level-guard.sh:266-272, :306-311; launch-job-identity.sh:183.
- Fix: Task 3 adds a compatibility case running the pre-change guard against a two-line full-submit record and asserting worktree-level enforcement; Task 2 adds the matching case for the pre-change identity hook asserting the outcome M10 settles; keep the bare worktree and full compatibility cases.

<!-- Source: Base N7 (original, modified) — pointer to M9 added per Change #10 -->
**M10. Medium, Task 2.** [V1 N7; C-009, U-004; INV-009]
- Claim: Older identity hook copies reject the two-line record: the launch check reads the guard's version stamp but only checks that the identity hook is registered; the old hook rejects the new form and exits 2, so every Bash call of that FS session is blocked with an unclear message. Fails closed.
- Evidence: orca_worktree.py:1015, :1158-1164, :1213-1216; launch-job-identity.sh:183-184, :500-502.
- Fix: Task 2 adds a version line to the identity hook and checks it at launch, or states that `superclaude install` refreshes both hooks together; M9's identity-hook case pins the chosen outcome.

<!-- Source: Base N6 (original, modified) extended with INV-010, INV-005, A-002 — per Change #11 -->
**M11. Medium (named residual limits), Task 4.** [V1 N6 + INV-010 + INV-005 + A-002 (QUALIFY/ACCEPT); C-010, U-003]
- Claim: The branch binding has three limits the plan does not state: (a) pushing from a script file still reaches any branch; (b) the L2 pre-push hook never reads the session record and refuses only main, master and integration, so it gives no backstop; (c) only the destination name is bound, so any local source ref, or a tag source creating `refs/tags/<recorded>`, passes. The plan's freeze on the pre-push hook (plan line 24) is not in source.md.
- Evidence: tests/hooks/test_launch_level_guard_l2_tokens.py:103 (`bash ./push.sh` allowed at every level); launch-level-pre-push.sh:17, :19, :29-44, :156-160 ([INFERRED] for "never reads the session record": an absence claim; the validator dropped the earlier refs :37-39 and :164-171); launch-level-guard.sh:739-743; plan line 24.
- Fix: Task 4's design doc records limits (a), (b) and (c) as named limits. Lifting the pre-push freeze stays an owner option outside this verdict's fix.

<!-- Source: Base N8 (original, new id M12) -->
**M12. Medium, Tasks 1 and 4.** [V1 N8; C-012, U-005]
- Claim: More places say the session record is one word: a docstring, the launch result that says the session file "holds only the level word" (false at FS), and the design doc. The brief.py:161 item from the first pass is refuted (it only mentions `pending`).
- Evidence: orca_worktree.py:61, :1649 (V2 advocate cites :1648-1649); docs/designs/sc-issue-launch-level-hook.md:73-74.
- Fix: Task 1 updates orca_worktree.py:61 and :1649; Task 4 updates the design doc lines 73-74.

<!-- Source: Base status F3 + invariant-probe INV-008 — promoted per Change #13 -->
**M13. Medium, Task 2.** [V1 status F3 + INV-008; C-014]
- Claim: Task 2's read-limit instruction cannot lower LIMIT to the record length: LIMIT = 65536 is shared by job-state reads and caps hook events.
- Evidence: launch-job-identity.sh:71, :142, :182, :227, :462.
- Fix: Task 2 keeps the shared LIMIT; change only the exact-form record check at :183 (bound the record read locally).

<!-- Source: invariant-probe INV-006 + Base N10 read-bound part — per Change #12 -->
**M14. Medium, Task 3(a).** [INV-006 + V1 N10 read-bound part; C-013]
- Claim: The record read bound must exceed the longest valid record by one byte: 12 + 7 + 200 + 1 = 220 characters, so the guard reads 221; a read capped at exactly 220 accepts a valid record plus a third line.
- Evidence: launch-level-guard.sh:266, :306; plan line 55(a).
- Fix: Task 3(a) reads at least 221 bytes and rejects anything beyond the valid record; add an acceptance case with a valid record plus a third line.

<!-- Source: invariant-probe INV-007 + Base N10 format part; A-001 — per Change #12 -->
**M15. Medium, Tasks 2 and 3.** [INV-007 + V1 N10 format part; C-013; A-001 (QUALIFY)]
- Claim: The guard and the identity hook must accept exactly the same set of two-line records; the identity hook accepts exactly `full-submit\nbranch=<b>\n`, while the plan does not say whether the final newline is required or how NUL and CRLF are treated. The two-line format depends on every reader rejecting extra content.
- Evidence: launch-job-identity.sh:74, :183; launch-level-guard.sh:266-271.
- Fix: Tasks 2 and 3 state one exact format (final newline required) and share one fixture set (missing final newline, NUL, CRLF, third line) that both hooks reject identically.

<!-- Source: invariant-probe INV-004, INV-012 — inserted per Change #14 -->
**M16. Medium, Constraints rule and Tasks 1-3.** [INV-004 + INV-012]
- Claim: The guard compares the recorded branch to the push destination exactly, but the branch rule does not forbid a leading `refs/` or `heads/`, so a recorded `heads/foo` never matches; the rule change must reach the writer, both parsers and the identity case list.
- Evidence: launch-level-guard.sh:739-745 (:742-743); plan lines 22, 46, 61.
- Fix: the Constraints rule (plan line 22) forbids a leading `refs/` or `heads/`; the Task 1 writer, the Task 2 and Task 3 parsers and the identity case list apply it; add one negative acceptance case per task.

### Notes

<!-- Source: Base N9 second half (original, modified) — split from N9 per Change #9 -->
**M17. Note, Task 1.** [V1 N9 second half]
- Claim: The handoff allows 255 characters, the plan caps the branch at 200; a longer branch fails closed at H7.
- Evidence: handoff.py:170; plan line 22.
- Fix: the Constraints rule (plan line 22) states the 200-character cap as intended.

<!-- Source: Variant 2 QA-6 — inserted per Change #15 -->
**M18. Note, plan matrix.** [V2 QA-6; C-011, U-007]
- Claim: The matrix omits two instruction-bearing source spans: verify each known fact in the code before a task names it, and the owner's execution branch/worktree. Traceability omission, not a violation.
- Evidence: source.md:7, source.md:14.
- Fix: add both rows to the plan's matrix with verification evidence or an explicit execution precondition.

## Status of first-pass (T1) findings

<!-- Source: Base (original, modified) — N-references updated to M-ids per Change #13 -->
F1 confirmed, wider (M2). F2 confirmed (M3), git prefix matching not run by the reviewer. F3 confirmed, Medium (M13; LIMIT shared at launch-job-identity.sh:71, :142 and caps hook events at :462). F4 changed (M12; brief.py:161 part refuted). F5 changed, now Blocking (M4). F6 confirmed, Note (H6 `enforce` already refuses an old guard before H7, WORKER-CONTRACT.md:405).

## Accepted residual limits

<!-- Source: invariant-probe.md INV-001, INV-002, Gate disposition; debate-transcript.md Convergence Assessment — appended per Change #16 -->
These are accepted residual limits and unaddressed HIGH invariants. They are a recorded acceptance of risk by the orchestrator, shown to the owner for decision. They are not resolved. They stay listed in `unaddressed_invariants`. Source.md:12 puts "an allowlist of staged paths beyond denying `git add -f`/`--force`" out of scope.

**R1. HIGH, UNADDRESSED (INV-001).** Blocking `git add -f` does not block staging ignored files: the ignore rules are not tamper-protected, so an agent can edit `.gitignore` or `.git/info/exclude` (or core.excludesFile) and then run plain `git add .env`.
- Evidence: launch-level-guard.sh:783-785, :792-794, :799-801 (tamper lists omit them), :750-758, :727.
- Disposition: Task 4 names it as a residual limit in the design doc. A staged-path allowlist is out of scope (source.md:12).

**R2. HIGH, UNADDRESSED (INV-002).** Other ways to stage an ignored file stay allowed no-ops: `git apply --index`, `git checkout <commit> -- path`, `git read-tree`, `git restore --staged --source`, while `update-index` and `checkout-index` are UNKNOWN (denied).
- Evidence: launch-level-guard.sh:727, :731.
- Disposition: Task 4 names it as a residual limit in the design doc. Same scope reason (source.md:12).

Named limits carried by the findings above (not separate residuals):
- N6 / M11: (a) script-file push reaches any branch; (b) the L2 pre-push hook gives no backstop (INV-010, MEDIUM); the pre-push freeze (plan line 24) stays unless the owner lifts it.
- INV-005 / M11 (c): LOW; only the destination name is bound, so a tag source can create `refs/tags/<recorded>`.
- INV-010: MEDIUM; the L2 pre-push hook reads only its own data file (launch-level-pre-push.sh:19, :29-44), so it has no branch binding of its own ([INFERRED]: an absence claim).

## Unresolved conflicts

<!-- Source: debate-transcript.md Round 2 rebuttals and Convergence Assessment — C-007 / X-001 -->
1. **C-007 / X-001 (the `..` inconsistency, M7).** Advocates did not agree. V1 holds Medium: git check-ref-format forbids `..` in ref names, so no real branch `issue..9` exists; a forged record needs write access to the store, which the guard treats as tampering (launch-level-guard.sh:784); Tasks 2 and 3 have no `..` acceptance case. V2 holds Blocking (Decision): correcting the shared rule changes expressly required writer validation and reconciles a named acceptance check (plan line 34), and `pending --level full-submit --branch ...` validates against line 22's rule with no symbolic-ref lookup; V2 concedes no safety breach follows. Ruling: Blocking (Decision) by the blocking rubric, 55% confidence. The owner can overrule it; if V1's Medium is adopted the verdict still stays FAIL (M1-M6 remain Blocking).

## Invariants unaddressed

<!-- Source: invariant-probe.md Summary and Gate -->
- **INV-001: HIGH UNADDRESSED.** Plain `git add .env` after editing ignore rules (see R1).
- **INV-002: HIGH UNADDRESSED.** Other staging paths for ignored files stay allowed (see R2).

Convergence by the debate was 0.94 against a 0.80 threshold, with the invariant gate BLOCKED_BY_INVARIANTS by the strict gate; the two HIGH items are carried as accepted risk, not resolved. Other unaddressed probe items are graded in the findings: INV-006 (M14), INV-007 (M15), INV-008 (M13), INV-010 (M11), INV-005 (M11).

## Not checked

<!-- Source: Base "Not checked" line (original, modified) with Variant 2 Coverage audit — per Change #17 -->
Neither reviewer ran git or tests. M3 relies on the first-pass scratch run. V2 audited 12 spec units (the 10 inferred plus the two omitted spans) and found no further contradiction in Task 4's acceptance bullets; two spans are missing from the matrix (M18). git check-ref-format was not run; the `..` claim rests on git's documented ref-name rules. docs/designs/sc-issue-claim-pipeline-flag.md rows IR-1, LA-2, D5 were not read.
