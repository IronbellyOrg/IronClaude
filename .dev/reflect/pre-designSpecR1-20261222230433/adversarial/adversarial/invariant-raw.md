Probe results, one entry per finding. The plan on disk is unchanged since the cards read it (modified 23:03; cards written 23:26). I opened every file cited below and ran no tests.

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: The plan on disk equals what both cards read, and a repair does not invalidate their citations.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Plan lines 69, 92, 97, 156, 161, 162, 189, 196, 203, 218, 225 and `source.md` lines 188, 205, 248, 312, 401, 402, 414 all match the cards' quotes. The reviser edits by exact string, one finding per Edit (`/home/coder/.claude/agents/workflow-reviser.md:29`), so line shifts only matter to later reviews. Remaining risk: Task 9 line 156 is one very long paragraph, so each Edit needs a unique string.

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: `revision` ("content identity") stays valid after the size fit.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan line 76 says `build_document` computes `revision` from the document without the two times. Plan line 92 says `fit_budget` then drops rows, removes their tasks from the sums and sets coverage `partial`. Nothing says `revision` is recomputed. Two documents with different row sets (one cut, one not) would carry the same `revision`. Test T34 (`source.md:290`) passes either way.

ID: INV-003
CATEGORY: state_variables
ASSUMPTION: `generatedAt` is the publication time and `observedAt` the end of collection, so `generatedAt` is never earlier.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan line 156 sets `generatedAt` to the scan's `observed_at`, which is `_iso(ctx.now)`. `commands.py:606` builds `SweepContext(now, ...)` before collection. `probes.py:2185-2186` sets `collected_end` after the reads. So `generatedAt` is the START time and can be about 90 s earlier than `observedAt`. This contradicts `merged-requirements.md:129` ("generatedAt (UTC publication time)"). `source.md:379` claims "one clock per document". Task 11's 30 s rule and the older-`observedAt` rule are unaffected, but any consumer that assumes the order is wrong.

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: A repair of C-010 (live check) can satisfy quality-gates lines 22 and 30.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `quality-gates.md:22` bars a verification-only task. The only allowed final task needs a Launch contexts block, which `source.md` lacks. Line 30 bars REQ ids off `Covers:` lines. A bullet inside Task 15 satisfies both, and Task 15 does not trigger the Start-state clause (it changes no command or flag). Residual: V1's wording `--sweep-dir` is ignored under `--fixture` (`collector.py:119`, `:250-260`; V2's measurement). Task 15's Covers line names only REQ-1099001, while the counts check is REQ-1099004. The gate only needs each id on some Covers line, and all six are present (plan lines 33-266).

ID: INV-005
CATEGORY: guard_conditions
ASSUMPTION: C-004 can be repaired in Task 13 alone ("progress document as read, unknown fields kept").
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Three guard problems.
(a) `snapshot_dict(view)` and `snapshot_json` (`export.py:192-248`) see only the `View`. Task 13 gives the `View` only a `ProgressBand` (plan line 218): project row, rows, age, stale, coverage. The consumed document is not carried to the export, so the repair needs a new carrier field. It also needs `ConsumedProgress` to keep unknown fields (plan line 92 gives it no field list), so the repair touches Tasks 5, 11 and 13.
(b) `json.dumps(..., default=_unknown_in_json)` (`export.py:234-248`) raises TypeError on any dataclass, so the export needs a dict conversion.
(c) The snapshot root is closed (`snapshot.schema.json:6`), but its description says consumers ignore unknown fields. If the declared `progress` copies the closed producer schema, "unknown optional field survives" fails. `test_snapshot_schema.py:283-293, 324` also bans the word "worktree" in any snapshot text. The progress document is full of `worktrees` and `worktreeKey`, so any fixture snapshot that carries progress trips that guard.
Process risk: the reviser "prefers deleting or narrowing" and edits one finding per Edit (`workflow-reviser.md:29-30`). A narrowing repair would reword the plan to "fields parse_consumer keeps", which contradicts `source.md:248`.

ID: INV-006
CATEGORY: guard_conditions
ASSUMPTION: The plan's own checks are passable as written (the "broken plan check" rule in `reflect-reviewer.md`).
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Plan line 99 (Task 5) says an AST test asserts that `SCHEMA_VERSION` is "assigned in `src/superclaude/contracts/progress.py` only (no other module under `src/superclaude/` assigns those names)". Grep shows 10 other modules assign `SCHEMA_VERSION`: `observe/export.py:20`, `engine/cli.py:24`, `coord_watch/state.py:27`, `estimate/estimate_table.py:37`, `estimate/records.py:29`, `issue_watch/cycle.py:54`, `issue_watch/record.py:33`, `recommend/cache.py:28`, `review/decide/contract.py:26` and `review/telemetry.py:18`. The test fails on day one. The plan also says `cli/observe` "imports, not redefines" the constant, but `export.py:20` is the snapshot's own, unrelated version. The spec (`source.md:79`, D-011 at `:413`) asks for exactly this test, so the plan inherited the defect. The repair needs a rename (for example a progress-specific name) or a narrower assertion.

ID: INV-007
CATEGORY: guard_conditions
ASSUMPTION: The closed schema can carry every reason the plan emits, and the Task 4 check "document validates against the schema" is passable.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Task 1 (plan line 31) and `source.md:118` close the `reason` enum to 11 package-level values. The plan emits values outside it:
- `unread` (plan lines 76, 84, 108, 116)
- `no-evidence` (lines 123, 131)
- the free text of the existing unscanned reason (line 108; for example `git filter could run a program`, `probes.py:1421`)
- `conflict` as a reason (Task 4, line 81 area); `conflict` is only a `state` value
`worktrees[]` has no `reason` field at all (`source.md:116`, `:87-89`; example at `merged-requirements.md:168-186`). `unknown_worktree(reason)` also builds a `WorktreeFacts` that has no reason field. So an unknown worktree row cannot hold its reason in the closed schema, and Task 4's last bullet (plan line 86) conflicts with plan lines 84 and 116. Revision 1 (D-004, D-005, `source.md:403-404`) demands the reasons, and section 3.2 closes the enum without them. The fix changes the data model across Tasks 1, 4, 6 and 7, so it meets the Blocking (Decision) test.

ID: INV-008
CATEGORY: count_divergence
ASSUMPTION: The size arithmetic (A-002) holds, so C-001 stands.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: 1.75 MiB = 1,835,008. 100 x 235 x 86 = 2,021,000, and break-even is 78.08 bytes per entry. V2's measured 90.94 bytes (with the file's own separators) gives about 2.14 MB. Serialization is `json.dumps` with default separators at `module.py:120` and `:228`, not inside `to_json`. Plan line 162's "as serialized by `to_json`" is therefore imprecise. Plan line 97's "1.7 MB" is ambiguous (decimal versus MiB). Both readings still lose rows, but roughly 65 versus 25 rows are kept, so the repair should pick one.

ID: INV-009
CATEGORY: count_divergence
ASSUMPTION: Finding counts and routing hold after the repair (5 Blocking, 6 Medium or 5 if C-013 is a Note, 2 Note or 3, total 13).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The totals reconcile. But the plan's contract already carries `remediation_route: regenerate` (`return-contract.yaml`), so this is a later review. `remediation.md:21-30` then gives R9 surgical for B at most 6 (R5 and R8 are first-review only). The cap is R1: 3 fix cycles, then escalate. R0 escalates when a blocker repeats. A repair that only half fixes C-001 or C-004 therefore escalates, not loops. INV-005, INV-006 and INV-007 would raise B to 8 at the next review. That is still surgical, but each costs a cycle.

ID: INV-010
CATEGORY: count_divergence
ASSUMPTION: The "Known" KPI (C-011) is computable from the document after the size fit.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The requirements define Known as "fully measurable active worktrees over active plus unknown", with data source "package `state` and null `tasks` in `worktrees[]`" (`merged-requirements.md:275`). That source is the rows. Plan line 92 says `fit_budget` drops rows and "removes their tasks from the sums". It does not say whether `activeWorktrees`, `unknownWorktrees` and `finishedOrIdleWorktrees` are decremented. After an omission, the row-derived numerator and the project-count denominator can disagree. Also, `discovered` is only a `build_document` argument (`source.md:98`), not a project field (`source.md:115`), so Task 13's "discovered" has no source. Plan line 84's "the discovered count" has no source either.

ID: INV-011
CATEGORY: count_divergence
ASSUMPTION: "109 callers, mostly tests" (plan line 218) is accurate.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Grep for `build_view(` gives 122 occurrences in 25 files, 8 of them under `.dev/`. That includes the non-test callers `src/superclaude/cli/asks/decision_commands.py` and `decision_view.py` and the `tests/asks` files. Task 13's dependents list names only observe tests. A trailing defaulted `View` field stays compatible, so this is a wording and check-coverage gap.

ID: INV-012
CATEGORY: collection_boundaries
ASSUMPTION: All rows dropped (the C-001 scenario) still renders sensibly.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: After step 1 drops all 100 rows, the project `tasks` sums are 0/0. Task 14 (plan line 234) fills "floor of width times complete over total", which is a zero division. `activeWorktrees` can still be above 0. The only zero-case rule is "a project with no active worktree shows `0 active` and no percent" (plan line 240; `merged-requirements.md:250`). No acceptance bullet covers total 0 with active above 0. The same case arises when every active worktree has null counts.

ID: INV-013
CATEGORY: collection_boundaries
ASSUMPTION: Step 2 always terminates in a file that fits.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Plan line 156 says step 2 empties lists "until the file fits". `source.md:205` step 3 forbids touching session rows. If the session rows alone exceed the budget, every list is emptied and the file is still over. There is no stop rule and no acceptance bullet. The file can then pass 2 MiB and the observer drops the whole sweep file.

ID: INV-014
CATEGORY: collection_boundaries
ASSUMPTION: Zero, one and all-unread worktrees behave consistently.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Plan line 156: no worktrees, or every `progress` None, gives no `progress` key. Real collects always have the root worktree, so the key is present. All unread gives a key with all-unknown rows, which is fine except for the identity gap (C-003) and the reason carrier (INV-007). Edge: a result where every `progress` is None gets no key, although plan line 76 says a None is an unknown row. That is consistent only because tests build states directly. `test_report.py:2036-2044` stays unchanged, as plan line 156 says.

ID: INV-015
CATEGORY: collection_boundaries
ASSUMPTION: A bound spec run reaches 4 of 4 and then stops counting as active, and stage index precedence is defined.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Task 10 (plan line 173) makes `enrichment/` one of four milestones. The brainstorm protocol writes enrichment "(if applicable)" (`sc-brainstorm-protocol/SKILL.md:57-58`). A brainstorm with no enrichment can never reach 4 of 4. Task 7 (plan line 123) keeps a worktree active while "a bound spec run's four milestones are not all present". It also evaluates that clause alongside package activity, so a finished package plus a 3-of-4 brainstorm folder (tracked in git, bound by the `issue-<N>-` name) stays active forever. Separately, Task 4 (plan line 76) gives index 1 for "a bound brainstorm run" and index 2 for "a bound valid plan has a task not done", with no precedence when both exist. That is this very worktree's case. Task 10's checks (plan lines 178-179) test only the no-package case.

ID: INV-016
CATEGORY: interaction_effects
ASSUMPTION: C-001's reworded Task 9 bullet and C-008's fix do not conflict with Task 5's second fixture or with "present only when at least one worktree carries facts".
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Task 5's second fixture (plan line 97: `rest_bytes` alone over the budget, every row dropped, positive `still_over_by`) is the unit-level twin of the reworded Task 9 bullet, and both agree. The two edits touch separate bullets (plan lines 161 and 162). The "only when at least one worktree carries facts" sentence (line 156) concerns the key, not the cut. One residue: step 2 never restores dropped rows. At about 100 worktrees the band is empty by design (`source.md:205`, `:401`); V1 already recorded this as a product point. The bound text "under 2 MiB" (line 162) is also too loose, which the repair covers.

ID: INV-017
CATEGORY: interaction_effects
ASSUMPTION: C-004's "unknown fields kept" fits Task 11's sanitize.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan line 189 says "every string passes `sanitize`", and Task 13 says "strings sanitized". Keeping unknown subtrees needs recursive sanitizing of keys and values of arbitrary JSON. It also re-emits up to about 1.8 MB of untrusted content into the snapshot (`sweepfile.py:26`: 2 MiB cap). Nothing bounds depth or size for that retained subtree, and no bullet tests it.

ID: INV-018
CATEGORY: interaction_effects
ASSUMPTION: C-005's "obvious fix" is an optional `now` argument on `parse_sweep` (V2) and it does not clash with C-006.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `Collector._read_sweep` returns the cached `SweepRead` while the file key is unchanged (`collector.py:276-277`). A 30 s verdict computed at read time freezes until the next rewrite (up to 300 s, `module.py:410`). V1 said this; V2's "obvious fix" ignores it. Moving the check into `build_view` moves the `invalid` verdict out of `SweepRead.progress_state`, so Task 11's bullet at plan line 196 and Task 13 must change as well. Separately, "keeps the first object, marked stale" has no carrier: Task 11 (plan line 189) adds only `progress` and `progress_state` with four closed values. C-006's new tests (future `generatedAt`, retained age) land in the same bullet, so one Medium pass has to settle both. The Medium pass is single-use (`remediation.md:28`).

ID: INV-019
CATEGORY: interaction_effects
ASSUMPTION: C-011's repair is consistent with Task 14's KPI labels.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Task 14 (plan line 234) sends the implementer to `merged-requirements.md` sections 5 and 6, whose Known definition is line 275. Correcting Task 13 (plan line 225) removes the conflict. Row-derived caveat: see INV-010.

ID: INV-020
CATEGORY: interaction_effects
ASSUMPTION: C-002's repair (expected phase `blocked`) is enough for Task 3's phase definitions.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `source.md:188` defines `blocked` as "any blocked task and none running" but never defines `running`. Task 3 (plan line 61) lists the phases without defining it. Task 7's bullet (plan line 129, "last record is a start or a complete with tasks still open", stays bound and active) relies on a package phase that only `running`-by-elimination can give. It is also unstated whether a `retrying` task counts as running. Flipping the expected value fixes the contradiction but leaves V1's own point ("never defines `running`"), which a next reviewer can re-raise.

ID: INV-021
CATEGORY: interaction_effects
ASSUMPTION: Task 15's band-line arrangement is self-consistent.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan line 247 says the band lines are built in `_compose` and handed to `_framed_ledger`. It also says the project row shows `+k more`, and `k` depends on `allowed`. `allowed` is computed inside `_framed_ledger` from `capacity0` (`render.py:1222`), which does not exist until pass 1 runs. The project row text therefore cannot be final when `_compose` builds it. The implementer must pass a builder callback, or compute the budget outside. The same applies to the plain path (`render.py:1418`).

ID: INV-022
CATEGORY: sufficiency_challenge
ASSUMPTION: Repairing the five blocking findings makes the plan pass its next review.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Falsifiers, each citing plan or code:
1. INV-006: plan line 99 is an unpassable check (10 modules assign `SCHEMA_VERSION`). It is a "broken plan check" Blocking. It was in D-011 of the previous round, so a reviewer opening `contracts` will test it.
2. INV-007: the enum and reason carrier (plan lines 31, 76, 84, 86, 108, 116, 123) is a Task 1 data-model change.
3. INV-005(a): C-004 needs a `View` carrier field. A repair of Task 13 alone leaves Tasks 5 and 11 inconsistent with it.
4. The loop caps: a repeated blocker escalates (R0), and 3 fix cycles escalate (R1) (`remediation.md:21-22`). The one Medium pass cannot repair Medium repairs that introduce a defect (INV-018).
5. The reviser's "prefer narrowing" bias (`workflow-reviser.md:30`) pushes C-004 and C-011 toward wording that contradicts the spec.

Plan defects both cards missed: (1) Task 5's AST check on `SCHEMA_VERSION` cannot pass (plan line 99; `export.py:20` and 9 other modules; INV-006). (2) The closed `reason` enum lacks `unread`, `no-evidence`, the free unscanned text and `conflict`, and `worktrees[]` has no reason field (plan lines 31, 76, 84, 86, 108, 116, 123; `source.md:116, 118`; INV-007). (3) `revision` is not recomputed after `fit_budget` drops rows (Task 4 line 76, Task 5 line 92; INV-002). (4) `generatedAt` is the sweep START time and can precede `observedAt` (plan line 156; `commands.py:606`; `probes.py:2185-2186`; INV-003). (5) The brainstorm `enrichment/` milestone is optional in the protocol (`SKILL.md:57-58`), so a worktree can stay active forever, and stage 1 versus 2 precedence is undefined when a brainstorm and a plan are both bound (plan lines 76, 123, 173; INV-015). (6) Task 14 has no zero-total rule, which the all-rows-dropped case from C-001 hits (plan lines 234, 240; INV-012). (7) Task 15 builds the `+k more` row before the budget is known (plan line 247; INV-021). (8) Smaller items:
- The existing `test_probes_allowlist.py:563-574` bars string constants such as `check`, `ask`, `stop`, `send`, `reply`, `inbox` and `rm` in `probes.py`, so Tasks 6, 7 and 10 must avoid them.
- Task 8's wrapped `open` and `scandir` test cannot see the `os.open` stage-file read (plan lines 108 and 140).
- `read_progress_inputs` output is not stated to be sanitized on the sweep side, although the `to_json` docstring says "values sanitized".
- Task 13's caller list omits `cli/asks` (INV-011).

I did not check these: whether `make lint-architecture` flags `progress.py` by constant name (`arch_lint.py:4-16` says "name or literal value", so UNVERIFIED), whether hatch packages the new `.json`, `observe --once` rendering without Orca, and `coverage-matrix.yaml:159-165`.
