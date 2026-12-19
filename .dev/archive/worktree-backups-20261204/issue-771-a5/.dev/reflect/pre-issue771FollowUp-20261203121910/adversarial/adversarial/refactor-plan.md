# Refactoring Plan: Merge into Base (Variant 1)

## Overview

- Base: Variant 1 (reviewer 1 card, opus:analyzer), selected in base-selection.md (0.915 vs 0.704)
- Incorporating strengths from: Variant 2 (reviewer 2 card, haiku:qa), plus the invariant-probe findings INV-001..INV-012 and the debate's final grades (debate-transcript.md, Scoring Matrix and Convergence Assessment)
- Merged artifact: ONE pre-execution reviewer verdict for the issue 771 follow-up plan, with one unified findings list (ids M1..M18) and an "Accepted residual limits" section (R1, R2)
- Planned changes: 17
- Risk level: Medium overall (grade changes on contested points C-007/X-001 rest on a ruling at 55% confidence; everything else is additive or a regrade both advocates accepted)
- Citation rule for Step 5: every file:line below is copied from V1, V2, invariant-probe.md or debate-transcript.md. The merge-executor must not add citations that are not in those four files.

## Target state: unified findings list

Verdict line of the merged card: `Verdict: FAIL (seven Blocking findings: M1-M7; nine Medium: M8-M16; two Notes: M17-M18; two accepted residual limits R1-R2 listed as unaddressed HIGH invariants)`.

| Id | Final grade | Provenance | Final wording (summary the merge-executor expands from the source text) | Evidence (file:line) | Fix (plan task) |
|----|-------------|------------|-------------------------------------------------------------------------|----------------------|-----------------|
| M1 | Blocking (Missing) | V1 N1; C-004, U-002 | `uv run pytest tests/hooks` cannot pass in Task 3: the guard tests take every block message text from the design doc's section 9 table, and the plan adds the two new messages there only in Task 4, which runs after Task 3 and which Task 3 does not depend on. | tests/hooks/test_launch_level_guard.py:36, :89-99, :891-903; id list :50-70, :1715-1716; plan lines 68, 70 | Task 3 adds the section-9 rows LL-PUSH-BRANCH and LL-FORCE-ADD, adds both ids to the test's id list and renames `test_design_table_holds_all_eighteen_ids`; Task 4 no longer adds them. |
| M2 | Blocking (Missing) | V1 N2 + V2 QA-1 (first half); C-001, A-003 (REJECT) | The tracked plugin copies of the guard and the identity hook must stay byte-identical to src/ and executable; the plan never updates them, and its scope rule ("edit src/, tests/ and docs/ only") forbids it. tests/cli is in no acceptance command, so a drifted identity hook copy passes every check Task 2 names. | tests/hooks/test_launch_level_guard.py:4753-4758; tests/hooks/test_launch_level_guard_l2_tokens.py:149-151; tests/cli/test_install_hooks.py:977-980 (identity hook copy incl. executable bit), :1142-1145; plan line 23 | Tasks 2 and 3 each copy their hook to plugins/superclaude/hooks/scripts/ and keep it executable; add tests/cli/test_install_hooks.py to the acceptance commands; rename the "stamp_three" test; plan line 23 states that the mirror copies under plugins/superclaude/hooks/scripts/ are allowed. |
| M3 | Blocking (Safety) | V1 N3 + V2 QA-4; C-002 | The forced-staging check lists only -f, --force and short clusters. Git accepts any unique prefix of a long option, so `git add --f .env` and `git add --forc .env` stage ignored files (first-pass scratch run; neither reviewer ran git). Ignored files such as `.env` can hold secrets. | plan line 55(c); launch-level-guard.sh:576 (letter-cluster handling already used for `gh api`) | Task 3(c): treat any non-empty prefix of --force (--f through --force) as forced; add acceptance rows denying --f and --forc. |
| M4 | Blocking (Safety) | V1 N4; C-003, U-001; INV-003 | The G3 subcommand table only sees a git word in command position, so a table-only check misses `find . -name .env -exec git add -f {} +` and `git rebase -x "git add -f .env" HEAD~1`, forms the guard already catches for commit and push. | launch-level-guard.sh:715 (non-command-position git word skips the table), :601-607 (commit, push, merge also get a whole-text scan), :727 (add, rebase, stash are no-ops), :809 (class loop), :828 (catch-all LL-BROKEN); INV-003 also :625-630 | Task 3(c): detect in two places, the table under `add` and the whole-text scan next to :602-607; add the class to the loop (:809) and a FORCEADD:FS row before LL-BROKEN (:828); add acceptance rows for the find -exec and rebase -x forms. |
| M5 | Blocking (Missing) | V2 QA-1 (second half); C-005 worker part; U-008 merged here; X-002 | Task 1 makes `--branch` mandatory for full-submit, but an existing worker integration test runs branchless `pending --level full-submit` and asserts a one-word bound record; Task 3's required `uv run pytest tests/hooks` runs it and no task migrates it. | tests/hooks/test_launch_level_guard_worker.py:369-395 (:385 runs `pending --level full-submit` with no branch; :395 asserts `bound == level`); plan line 30; plan line 62; plan line 55(d) (pin list presented as complete) | Task 3(d) pin list adds the worker test migration: keep the full-level case, pass `--branch` for full-submit and assert the two-line full-submit binding. |
| M6 | Blocking (Decision) | V2 QA-2 + V1 N5 (class-loop placement); C-006, X-003; INV-011 | Plan line 59 ("every push ... by LL-PUSH-BRANCH") cannot hold: 55(b) adds the new class only inside the canonical-push check, non-canonical pushes still get LL-PUSH-FORM and protected destinations keep LL-PROTECTED, because the class loop checks PROTECTED before PUSH and PUSHFORM. If the new class is placed before PUSHFORM, `git push origin HEAD` changes from LL-PUSH-FORM to LL-PUSH-BRANCH. | plan lines 55(b), 58, 59; launch-level-guard.sh:739-745 (:743 PUSHFORM inside the canonical branch, :745 other forms), :807-819 (:809 class loop); tests/hooks/test_launch_level_guard.py:2244-2245, :2317 | Task 3: rewrite the line-59 acceptance bullet: every FS push without the recorded branch is denied; LL-PUSH-BRANCH only for canonical pushes that would otherwise be allowed; protected destinations keep LL-PROTECTED and non-canonical forms keep LL-PUSH-FORM; place the new class after PROTECTED and PUSHFORM in the loop at :809; add acceptance cases `git push origin main`, plain `git push` and `git push origin HEAD` with their existing diagnostics. |
| M7 | Blocking (Decision), by ruling | V2 QA-3 + V1 N9 (first half); C-007, X-001; INV-012 | The Constraints branch rule (characters, first character, length, reserved names) accepts `issue..9`, Task 1's acceptance refuses it, and `pending --level full-submit --branch ...` is told to validate against the Constraints rule, which Tasks 2 and 3 reuse for the readers. Correcting the rule changes required writer and reader validation and reconciles a named acceptance check. No safety breach follows (both advocates agree). Ruling recorded: final grade by the convergence assessment at 55% confidence; reviewer 1 held Medium (git rejects `..` in ref names; a forged record needs write access to the store, which the guard treats as tampering at launch-level-guard.sh:784). | plan lines 22, 30, 34, 43, 55; launch-level-guard.sh:784 | Constraints rule (plan line 22) adds "no `..`"; Task 1 writer and the Task 2 and Task 3 readers use `issue..9` as the concrete negative case. |
| M8 | Medium | V1 N5 (first part); C-005 grid-oracle part | The policy-grid test binds FS with the bare word `full-submit`; after the change every FS push is denied, so the allowed-push rows fail. Mechanical fixture update. | tests/hooks/test_launch_level_guard.py:783, :2243 (PUSH_OK), :2303-2310 | Task 3(d): change the test's FS binding to a two-line record naming branch `feature`; keep the oracle hand-written. |
| M9 | Medium | V2 QA-5 widened by INV-009; C-008, U-006 | The older-hook compatibility requirement has no acceptance test, and it must cover both older hooks: an older guard degrades a two-line record to worktree level (safe), an older identity hook raises "invalid level" (availability break, see M10). | plan line 21; launch-level-guard.sh:266-272, :306-311; launch-job-identity.sh:183 | Task 3 adds a compatibility case running the pre-change guard against a two-line full-submit record and asserting worktree-level enforcement; Task 2 adds the matching case for the pre-change identity hook asserting the outcome M10 settles; keep the bare worktree and full compatibility cases. |
| M10 | Medium | V1 N7; C-009, U-004; INV-009 | Older identity hook copies reject the two-line record: the launch check reads the guard's version stamp but only checks that the identity hook is registered; the old hook rejects the new form and exits 2, so every Bash call of that FS session is blocked with an unclear message. Fails closed. | orca_worktree.py:1015, :1158-1164, :1213-1216; launch-job-identity.sh:183-184, :500-502 | Task 2: add a version line to the identity hook and check it at launch, or state that `superclaude install` refreshes both hooks together; M9's identity-hook case pins the chosen outcome. |
| M11 | Medium (named residual limits) | V1 N6 + INV-010 + INV-005 + A-002 (QUALIFY/ACCEPT); C-010, U-003 | The branch binding has three limits the plan does not state: (a) pushing from a script file still reaches any branch; (b) the L2 pre-push hook never reads the session record and refuses only main, master and integration, so it gives no backstop; (c) only the destination name is bound, so any local source ref, or a tag source creating `refs/tags/<recorded>`, passes. The plan's freeze on the pre-push hook (plan line 24) is not in source.md. | tests/hooks/test_launch_level_guard_l2_tokens.py:103 (`bash ./push.sh` allowed at every level); launch-level-pre-push.sh:17, :156-160, :37-39, :164-171; launch-level-guard.sh:739-743; plan line 24 | Task 4: the design doc records limits (a), (b) and (c) as named limits. Lifting the pre-push freeze stays an owner option outside this verdict's fix. |
| M12 | Medium | V1 N8; C-012, U-005 | More places say the session record is one word: a docstring, the launch result that says the session file "holds only the level word" (false at FS), and the design doc. The brief.py:161 item from the first pass is refuted (it only mentions `pending`). | orca_worktree.py:61, :1649 (V2 advocate cites :1648-1649); docs/designs/sc-issue-launch-level-hook.md:73-74 | Task 1 updates orca_worktree.py:61 and :1649; Task 4 updates the design doc lines 73-74. |
| M13 | Medium | V1 status F3 + INV-008; C-014 | Task 2's read-limit instruction cannot lower LIMIT to the record length: LIMIT = 65536 is shared by job-state reads and caps hook events. | launch-job-identity.sh:71, :142, :182, :227, :462 | Task 2: keep the shared LIMIT; change only the exact-form record check at :183 (bound the record read locally). |
| M14 | Medium | INV-006 + V1 N10 (read-bound part); C-013 | The record read bound must exceed the longest valid record by one byte: 12 + 7 + 200 + 1 = 220 characters, so the guard reads 221; a read capped at exactly 220 accepts a valid record plus a third line. | launch-level-guard.sh:266, :306; plan line 55(a) | Task 3(a): read at least 221 bytes and reject anything beyond the valid record; acceptance case with a valid record plus a third line. |
| M15 | Medium | INV-007 + V1 N10 (format part); C-013; A-001 (QUALIFY) | The guard and the identity hook must accept exactly the same set of two-line records; the identity hook accepts exactly `full-submit\nbranch=<b>\n`, while the plan does not say whether the final newline is required or how NUL and CRLF are treated. The two-line format depends on every reader rejecting extra content. | launch-job-identity.sh:74, :183; launch-level-guard.sh:266-271 | Tasks 2 and 3: state one exact format (final newline required) and share one fixture set (missing final newline, NUL, CRLF, third line) that both hooks reject identically. |
| M16 | Medium | INV-004 + INV-012 | The guard compares the recorded branch to the push destination exactly, but the branch rule does not forbid a leading `refs/` or `heads/`, so a recorded `heads/foo` never matches; the rule change must reach the writer, both parsers and the identity case list. | launch-level-guard.sh:739-745 (:742-743); plan lines 22, 46, 61 | Constraints rule (plan line 22) forbids a leading `refs/` or `heads/`; Task 1 writer, Task 2 and Task 3 parsers and the identity case list apply it; add one negative acceptance case per task. |
| M17 | Note | V1 N9 (second half) | The handoff allows 255 characters, the plan caps the branch at 200; a longer branch fails closed at H7. | handoff.py:170; plan line 22 | Constraints rule (plan line 22) states the 200-character cap as intended. |
| M18 | Note | V2 QA-6; C-011, U-007 | The matrix omits two instruction-bearing source spans: verify each known fact in the code before a task names it, and the owner's execution branch/worktree. Traceability omission, not a violation. | source.md:7, source.md:14 | Add both rows to the plan's matrix with verification evidence or an explicit execution precondition. |

Accepted residual limits (unaddressed HIGH invariants; they stay listed in `unaddressed_invariants` and are reported to the owner; recorded acceptance of risk, not a resolution):

| Id | Severity | Provenance | Wording | Evidence (file:line) | Disposition (plan task) |
|----|----------|------------|---------|----------------------|-------------------------|
| R1 | HIGH, UNADDRESSED | INV-001 | Blocking `git add -f` does not block staging ignored files: the ignore rules are not tamper-protected, so an agent can edit `.gitignore` or `.git/info/exclude` (or core.excludesFile) and then run plain `git add .env`. | launch-level-guard.sh:783-785, :792-794, :799-801 (tamper lists omit them), :750-758, :727 | Task 4: name it as a residual limit in the design doc. A staged-path allowlist is out of scope (source.md:12). |
| R2 | HIGH, UNADDRESSED | INV-002 | Other ways to stage an ignored file stay allowed no-ops: `git apply --index`, `git checkout <commit> -- path`, `git read-tree`, `git restore --staged --source`, while `update-index` and `checkout-index` are UNKNOWN (denied). | launch-level-guard.sh:727, :731 | Task 4: name it as a residual limit in the design doc. Same scope reason (source.md:12). |

## Planned Changes

### Change 1: Replace the verdict line (from both variants and the debate)
- **Source**: debate-transcript.md Scoring Matrix and Convergence Assessment; V2 verdict line
- **Target**: Base, line "Verdict: FAIL (four Blocking findings: N1, N2, N3, N4)" (replace)
- **Rationale**: the final findings count changed (seven Blocking, nine Medium, two Notes, two residual limits); V1's id-listing form is kept because it scored the navigation criterion (base-selection 3.4)
- **Integration point**: replace with the verdict line given under "Target state"
- **Risk**: Low — one line

### Change 2: Renumber and reorder the findings list with provenance tags
- **Source**: base N1-N10, V2 QA-1..QA-6, invariant-probe.md
- **Target**: Base, section "## Findings" (restructure)
- **Rationale**: one verdict needs one list; ordering Blocking, Medium, Note matches the base (Structure 3.1 MET)
- **Integration point**: ids M1..M18 in the order of the target table; each finding starts with its grade and task and ends with a provenance tag, e.g. `[V1 N1; C-004, U-002]`
- **Risk**: Low — ids change, the status section's N-references must be updated in the same pass (Change 13)

### Change 3: Widen N2 into M2 with the plan scope rule (from Variant 2)
- **Source**: V2 QA-1 first half ("reconcile the source-only scope rule with the plugin-mirror update"); debate A-003 REJECT (95%)
- **Target**: Base N2 (append)
- **Rationale**: C-001 won by V1 at 90% for its wider evidence; A-003 rejected by both advocates: plan line 23 contradicts the identity tests at :4753-4758
- **Integration point**: append "plan line 23 states that the mirror copies under plugins/superclaude/hooks/scripts/ are allowed" to N2's Fix; keep all four test citations
- **Risk**: Low — additive

### Change 4: Regrade N3 to Blocking (Safety) as M3 (from Variant 2)
- **Source**: V2 QA-4
- **Target**: Base N3 (replace grade, append evidence sentence)
- **Rationale**: C-002 won by V2 at 85%; V1 conceded in round 1 ("N3 should be Safety")
- **Integration point**: grade "Blocking (Safety)"; add "the scratch run showed `--f` and `--forc` stage ignored files; ignored files such as `.env` can hold secrets"; keep "Reviewer did not run git"
- **Risk**: Low — grade change agreed by both advocates

### Change 5: Regrade N4 to Blocking (Safety) as M4
- **Source**: debate round 2 (V1 accepted V2's Safety label for U-001); matrix U-001 95%
- **Target**: Base N4 (replace grade)
- **Rationale**: same harm as M3 (forced staging of ignored files)
- **Integration point**: grade only; keep evidence and Fix unchanged, add INV-003 provenance
- **Risk**: Low

### Change 6: Insert M5, the worker test migration (from Variant 2)
- **Source**: V2 QA-1 second half; U-008
- **Target**: Base, new finding after M4 (insert)
- **Rationale**: C-005 won by V2 at 85%; split accepted by V1 in round 2 ("Worker test ... Blocking (Missing)"); U-008 merged here without double counting
- **Integration point**: target-table row M5, citing test_launch_level_guard_worker.py:369-395 (:385, :395) and plan lines 30, 55(d), 62
- **Risk**: Low — additive

### Change 7: Insert M6 by merging V2 QA-2 with N5's class-loop placement
- **Source**: V2 QA-2; base N5 (placement sentence and the `git push origin HEAD` case)
- **Target**: Base, new finding after M5 (insert); the placement text moves out of N5
- **Rationale**: C-006 won by V2 at 90% (V1 conceded the bullet is false as written); X-003 resolved as Blocking (Decision) and QA-2's MEDIUM evidence label dropped; V1 adds the placement that keeps :2317 on LL-PUSH-FORM (INV-011)
- **Integration point**: target-table row M6; one Fix that both rewrites plan line 59 and fixes the class order at :809
- **Risk**: Medium — two sources' text combined into one finding; the merge-executor must keep both the precedence rule and the three explicit acceptance cases

### Change 8: Reduce N5 to M8, the grid-oracle fixture (Medium)
- **Source**: base N5 first part; debate round 2 split
- **Target**: Base N5 (replace)
- **Rationale**: X-002 split accepted by both advocates: worker test Blocking (M5), grid oracle Medium
- **Integration point**: keep :783, :2243, :2303-2310 and the "two-line record naming `feature`" fix; remove the placement text (now in M6)
- **Risk**: Low

### Change 9: Split N9 into M7 (Blocking (Decision), by ruling) and M17 (Note)
- **Source**: V2 QA-3; debate Convergence Assessment ruling on C-007/X-001; base N9
- **Target**: Base N9 (restructure into two findings)
- **Rationale**: the advocates did not converge (V1 Medium, V2 Blocking (Decision)); the orchestrator's ruling by the blocking rubric is Blocking (Decision) at 55%, the lowest confidence in the matrix; the 200 vs 255 cap stays a Note (V1 round 2, fails closed at H7)
- **Integration point**: M7 carries the ruling sentence and reviewer 1's dissent, with `issue..9` as the negative case for writer and readers; M17 carries handoff.py:170 and the cap statement
- **Risk**: Medium — contested grade; the dissent must stay visible so the owner can overrule it

### Change 10: Insert M9, the compatibility test for both older hooks, and cross-reference N7
- **Source**: V2 QA-5; invariant-probe INV-009; base N7
- **Target**: Base, new finding before N7 (insert); N7 (now M10) gains a pointer to M9
- **Rationale**: C-008 won by V2 at 80%; matrix note "probe INV-009 adds the identity hook to it"
- **Integration point**: M9 names a Task 3 case for the pre-change guard and a Task 2 case for the pre-change identity hook; M10's Fix ends "M9's identity-hook case pins the chosen outcome"
- **Risk**: Low — additive

### Change 11: Extend N6 into M11, named residual limits for the push binding
- **Source**: invariant-probe INV-010, INV-005; debate A-002 (QUALIFY/ACCEPT, "state destination-only limit, plus namespace"); base N6
- **Target**: Base N6 (replace Fix, append evidence)
- **Rationale**: C-010 won by V1 at 80% with "INV-010 adds that L2 gives no backstop"; A-002 both advocates agree the limit must be stated
- **Integration point**: Fix becomes "Task 4 records limits (a) script push, (b) no L2 backstop, (c) destination name only incl. tag source" in the design doc; append launch-level-pre-push.sh:37-39, :164-171 and launch-level-guard.sh:739-743; note that lifting the freeze is an owner option, not this verdict's fix
- **Risk**: Low

### Change 12: Replace N10 with M14 (read bound) and M15 (one exact format)
- **Source**: invariant-probe INV-006, INV-007; base N10
- **Target**: Base N10 (replace with two findings)
- **Rationale**: matrix C-013 "Record format: Note, with INV-006 and INV-007 raising the bound and shared fixtures to Medium"; A-001 QUALIFY depends on every reader rejecting extra content
- **Integration point**: M14 with the 220/221 arithmetic and launch-level-guard.sh:266, :306; M15 with launch-job-identity.sh:74, :183 and launch-level-guard.sh:266-271 and the shared fixture list
- **Risk**: Low

### Change 13: Promote status F3 to M13 and update the status section
- **Source**: base "## Status of T1 findings" (F3 line); invariant-probe INV-008
- **Target**: Base, new finding M13 (insert); status section (edit references)
- **Rationale**: matrix C-014 won by V1 at 85% ("INV-008 confirms"); the finding needs a task-level fix in the unified list
- **Integration point**: M13 cites launch-job-identity.sh:71, :142, :182, :227, :462; the status section's references change to the new ids: F1 -> M2, F2 -> M3, F3 -> M13, F4 -> M12, F5 -> M4, F6 unchanged (Note, WORKER-CONTRACT.md:405)
- **Risk**: Low — reference edit; a stale N-id left in the status section would be a dangling reference

### Change 14: Insert M16, the `refs/` / `heads/` prefix gap
- **Source**: invariant-probe INV-004, INV-012
- **Target**: Base, new finding after M15 (insert)
- **Rationale**: the task's ruling lists INV-004 as Medium; INV-012 requires the rule change to reach both parsers and the identity case list
- **Integration point**: target-table row M16
- **Risk**: Low — additive

### Change 15: Insert M18, the two missing source spans (Note)
- **Source**: V2 QA-6
- **Target**: Base, last finding (insert)
- **Rationale**: C-011 won by V2 at 70% as "Traceability only: Note"; U-007 Note at 75%; V2 conceded it overstated the grade
- **Integration point**: grade Note, not Medium
- **Risk**: Low

### Change 16: Append the "Accepted residual limits" section (R1, R2)
- **Source**: invariant-probe INV-001, INV-002 and its Gate disposition; debate Convergence Assessment ("accepted as named residual limits ... they remain in `unaddressed_invariants`")
- **Target**: Base, new H2 section after the findings (append)
- **Rationale**: convergence was BLOCKED_BY_INVARIANTS by the strict gate; the orchestrator recorded an acceptance of risk to be shown to the owner, not a resolution
- **Integration point**: target table R1, R2, each with its Task 4 design-doc disposition and the source.md:12 scope reason
- **Risk**: Medium — if the section is worded as "resolved", the owner loses the signal; it must say "accepted residual limit, unaddressed HIGH invariant"

### Change 17: Merge V2's coverage statements into "Not checked"
- **Source**: V2 "## Coverage audit"
- **Target**: Base, closing "Not checked" line (append)
- **Rationale**: both reviewers ran no commands or tests; M3 rests on the first-pass scratch run; V2 audited 12 spec units and found no further contradiction in Task 4's acceptance bullets
- **Integration point**: one sentence each for: no git or tests run by either reviewer; M3 relies on the scratch run; 12 spec units audited, two spans missing (M18); docs/designs/sc-issue-claim-pipeline-flag.md rows IR-1, LA-2, D5 not read
- **Risk**: Low

Base findings kept without content change (new id only): N1 -> M1, N2 -> M2 (plus Change 3), N7 -> M10 (plus the M9 pointer), N8 -> M12.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base / Alternative Approach | Rationale for Keeping Base or Not Adopting |
|------------|---------------------------------|---------------------------------------------|
| INV-001, INV-002 | Widen Task 3 to a staged-path allowlist or tamper-protect `.gitignore`, `.git/info/exclude` and core.excludesFile, and deny `git apply --index`, `git checkout <commit> -- path`, `git read-tree`, `git restore --staged --source` | source.md:12 puts "an allowlist of staged paths beyond denying `git add -f`/`--force`" out of scope; recorded as R1, R2 accepted residual limits instead (invariant-probe Gate disposition) |
| C-010 / N6 option (a) | Lift the pre-push freeze so the L2 hook refuses governed FS pushes to any branch but the recorded one | Owner decision; the plan's freeze (plan line 24) stays in this verdict and M11 takes the named-limit route (b). The option is mentioned, not prescribed |
| C-007 / X-001 | V1's Medium (or original Note) grade for the `..` inconsistency | Overruled by the convergence ruling (Blocking (Decision), 55%); V1's dissent is kept inside M7, not as a separate grade |
| X-003 | V2's MEDIUM label in QA-2's evidence column | Dropped; both advocates agreed the bullet is Blocking (Decision) (matrix X-003, 90%) |
| C-005 / X-002 | V1 round 1 proposal to merge the worker test and the grid oracle into one Blocking finding; V2's single combined QA-1 | Split accepted by both in round 2: worker test Blocking (Missing) M5, oracle Medium M8 |
| C-011 / U-007 | V2's Medium grade for the missing source spans | Note (matrix C-011 70%, U-007 75%; V2 conceded the overstatement) |
| U-001 | V1's original Blocking (Decision) grade for N4 | Blocking (Safety), accepted by V1 in round 2 |
| S-002 | V2's "Drift" category column and separate HIGH/MEDIUM severity column | Grade-only labels kept (matrix S-002, V1 70%); the post-execution deviation taxonomy does not apply to a pre-execution card |
| C-015 | Carry V2's header self-report ("OpenAI GPT model") into the merged card | Not a finding about the plan; reviewer identity telemetry stays in the variant files only |
| A-001 | Replace the two-line record with a sidecar file or separate field | Neither variant proposed it; A-001 QUALIFY keeps the two-line record and turns its dependence on strict readers into M15 |
| A-002 | Bind the local source ref as well as the destination name | Not required by source; A-002 QUALIFY/ACCEPT: state the destination-only limit (M11 (c)) |
| INV-008 | Lower the identity hook's LIMIT to the record length | LIMIT = 65536 is shared by job-state reads and caps hook events (launch-job-identity.sh:71, :142, :462); M13 changes only the exact-form check at :183 |
| C-012 (first-pass F4) | Keep the brief.py:161 item | Refuted by V1 (it only mentions `pending`); left out of M12 |
| S-001 | V2's "Coverage audit" as a separate section | Its content is merged into "Not checked" (Change 17); V1's status section is kept (matrix S-001 V1 60%) |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Verdict counts disagree with the list | Recount from the findings list |
| 2 | Low | Dangling N-ids in the status section | Revert to base numbering and apply Change 13 again |
| 3 | Low | Scope-rule fix missing, M2 incomplete | Remove the appended sentence |
| 4 | Low | Grade mismatch with debate | Revert to base N3 grade |
| 5 | Low | Grade mismatch with debate | Revert to base N4 grade |
| 6 | Low | Blocking finding missing | Remove inserted M5 |
| 7 | Medium | Precedence rule or explicit cases lost in the merge, M6 unactionable | Restore base N5 text and V2 QA-2 text as two findings |
| 8 | Low | Placement text duplicated or lost | Restore base N5 |
| 9 | Medium | Ruling or dissent lost; owner cannot overrule | Restore base N9 and add QA-3 verbatim |
| 10 | Low | Identity-hook case missing from compat test | Remove inserted M9 |
| 11 | Low | One limit missing from Task 4 | Restore base N6 |
| 12 | Low | Arithmetic or fixture list wrong | Restore base N10 |
| 13 | Low | Dangling status references | Restore base status section |
| 14 | Low | Additive only | Remove inserted M16 |
| 15 | Low | Additive only | Remove inserted M18 |
| 16 | Medium | Residual HIGH invariants read as resolved | Remove section and restate INV-001/002 from invariant-probe.md |
| 17 | Low | Additive only | Restore base "Not checked" line |

## Review Status

- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-03T12:38:17Z
