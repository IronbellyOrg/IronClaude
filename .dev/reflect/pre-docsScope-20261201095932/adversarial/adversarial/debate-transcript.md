# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3 (V1 sonnet, V2 haiku, V3 opus)

## Round 1: Advocate Statements

### Variant 1 Advocate (sonnet:analyzer)

**Position summary.** V1 is the most accurate card and the only one to catch the Task 5 UNVERIFIED overstatement (U-003). It shares F1/F2 (Task 4's forbidden picker ID, Task 1's 12-vs-14 count) with the other two cards, and it correctly grades the commit and "enforces" gaps as Medium. Its weaknesses are that it misses V3's test-search findings (U-001, U-002), omits matrix-gap notes, and does not cite the existing `claude-gw-tier3` example as false.

**Steelman**
- **V2.** Its strongest argument is that the spec says "Commit locally" (`source.md:24`) and the plan has no step that does it. A plan that ends with uncommitted work cannot be called complete. V2 also correctly notes that Task 1's `uniq -c` command strips filenames, so it cannot verify the "12 plus 6" split by name. The F2 point is broader than just a wrong number. V2's F4 matrix-gap note (`source.md:12,14,19,20`) is also accurate.
- **V3.** It is the deepest card. U-001 is real: `tests/skills/test_issue_protocol.py` has 6 hits for `sc-issue-protocol|tiers.md`, and Task 1's grep does not list it. U-002 is a plausible pytest breakage, because an unfiltered `grep -rln` returns `.json` and `.pyc` paths. F3 is a fair reading of `source.md:11`, "state only what it enforces". V3 also catches that the `claude-gw-tier3` example at guide line 414 is false.

**Strengths claimed**
1. The count is verified and exact: 14 tier1b (12 moved agents plus `issue-worker-t1:6` and `issue-judge-t1:6`), 2 tier2, 2 tier2b, 2 opus, 32 inherit. It also notes the plan double-counts the issue pins. V3 matches the numbers; V2 gives them but not the double-count.
2. F2 cites plan line 66 against Constraints line 21 and `source.md:20`. It also notes that the policy test scans only `src/` (`test_model_alias_policy.py:110`, `:251-266`), so nothing mechanical catches the violation. The same point appears in V2 and V3.
3. F5/U-003 is unique to V1. The plan's Task 5 note states a per-call model override as fact, while `.dev/issues/916/caller-override-inventory-tiers.md:17` says "UNVERIFIED". V1 also notes the `/sc:workflow` re-review path starts `reflect-reviewer` with no model, so tier1b still applies there. That is a correctness trap in text the PR will quote.
4. V1 grades by consequence and gives no deviation labels. V2's "Drift" labels and MEDIUM table rows contradict its own Blocking headings (S-001).
5. V1's "checked and sound" section verifies the eight Sonnet lines, the red-then-green order of Tasks 2 and 3, and the absence of plugin copies.

**Weaknesses in the others**
1. V2 gives every finding the "Drift" label. A missing step is not drift from the spec, and the Blocking headings conflict with the MEDIUM severity column.
2. V2 raises F3 (commit) to Blocking at confidence 1.00. The run still produces correct, reviewable content, and the spec places the post-run rebase and PR with the agent afterwards (`source.md:26-28`). The gap is real but cannot corrupt the content.
3. V2 never raises the "enforces" narrowness, so it misses F3 and F6 equivalents.
4. V3's F5 depends on pytest exit-code behaviour that V3 says it did not run. The `.json` match at `routing_refresh_cases.json:485` is real, but the Blocking grade rests on memory.
5. V3's F3 as Blocking (Missing) overreaches. Task 1's "says only what is true" is a weaker wording than the spec's "state only what it enforces", but the plan still points the executor to the test's allow-lists.
6. V3's X-003 basis is wrong, as shown below.

**Concessions**
- V1 missed U-001 and U-002. U-001 is a real gap, because `test_issue_protocol.py` has 6 hits and Task 1's grep does not list it.
- V1 did not note that the `claude-gw-tier3` example in the guide is false. It only says to drop it.
- V1 found no gap in the matrix coverage of `source.md:12,19,20`.
- V1 admits the Makefile recipes were not re-read.

**Shared assumptions**
- **A-001: QUALIFY.** The counts are live-checked, but they change if 1020 changes the agent set before the rebase. The criterion should state which agent set it describes, or the Task 1 check should compare named agents rather than totals.
- **A-002: QUALIFY.** The fixes are plan edits. The commit step is the exception. The spec already contains "Commit locally" (`source.md:24`), so a plan step satisfies it and no spec change is needed. If the fix were to add `--commit-tasks`, that is a typed command-line flag and not a plan field.

**Contradictions**
- **X-001 (commit severity).** V1 and V3 say Medium, and V2 says Blocking. Medium is right. `source.md:24` does require the commit and the matrix row INF-013 misreads `:26-28`, so the omission is real. The content of the edits is not affected, which does not support Blocking.
- **X-002 (enforcement gap).** V1 says Medium and V3 says Blocking. Medium is right. The test accepts any alias, `inherit`, tier ID or gateway picker ID for ordinary agents (`test_model_alias_policy.py:3-6`, `:152-161`). The plan's wording is narrower than that but not false.
- **X-003 (V3's `--commit-tasks` basis).** The diff analysis's claim that the grep finds neither string is wrong. `sc-implement-protocol/SKILL.md:18` says "Also load `refs/commit-step.md` when `--commit-tasks` is present or a `commits.md` exists", and `commands/implement.md:61,101` forbids committing without the flag typed by the person. V3's fact holds. The basis supports the commit finding, but it does not raise the severity above Medium.

I used Read and Grep only and wrote no file.

### Variant 2 Advocate (haiku:qa)

## Position summary

V2 provides the clearest separation between execution-blocking omissions and reporting-only gaps. Its FAIL verdict stands, but its coverage is incomplete: V3 contributes genuine test-selection defects, and V2’s severity labels need consistency.

Citation keys below denote absolute paths:

- **P** = `/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md`
- **S** = `/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md`
- **T** = `/home/coder/workspaces/worktrees/IronClaude/issue-916/tests/skills/test_model_alias_policy.py`

## Steelman

**V1:** Its strongest contribution is distinguishing what the policy permits from today’s agent settings. The test permits non-image gateway model IDs beyond tier IDs (**T:95–103,152–161**). Its caution about unverified caller behaviour also protects the eventual report from overstating evidence.

**V3:** Its strongest contribution is checking whether the planned verification actually covers the edited files. `/home/coder/workspaces/worktrees/IronClaude/issue-916/tests/skills/test_issue_protocol.py:952–957,992–1003` checks reference files collectively and scans the entire skill folder. V3 correctly identifies a coverage route that the narrow search can miss.

## Strengths claimed

1. **V2 identifies an explicit instruction conflict, not merely imperfect wording.** Task 4 requests a literal picker ID (**P:66**); the specification forbids adding one to the guide (**S:20**). Fixing the instruction is necessary regardless of whether a test catches it.

2. **V2 explains why aggregate counts cannot verify named groups.** The command removes filenames and groups identical values (**P:34**). Even correcting twelve to fourteen does not prove that the intended twelve agents and six issue agents have their required settings. This is a stronger verification critique than correcting the number alone.

3. **V2 correctly treats the commit as an in-scope missing outcome.** The local commit is required before the “Outside the plan” heading (**S:24–28**), while execution ends with the note and unchanged-file checks (**P:75–81**). Excluding it cannot establish full coverage.

4. **Its deviation classification is appropriately conservative.** These are proposed-plan departures from requirements—Drift—not demonstrated implementation regressions. Reporting omissions should remain reporting findings rather than inflate the implementation-defect count.

## Weaknesses identified in the others

1. **V1’s caller finding needs an inherited-spec qualifier.** Task 5 repeats the source’s assertion about both reflect paths (**P:77; S:15**). Qualifying the evidence is sensible, but this is an uncertainty already present in the specification, not independently introduced plan drift.

2. **V3 overstates inevitable pytest failure.** A non-test match is real: `/home/coder/workspaces/worktrees/IronClaude/issue-916/tests/recommend/fixtures/routing_refresh_cases.json:485`. However, **P:58** requests “tests” found through the search; it does not prescribe blindly passing every result to pytest. The unsafe selection procedure is established; an inevitable usage error is not.

## Concessions

V2 missed V3’s test-selection defects and the broader permitted-model rule. Its Blocking headings and MEDIUM table entries also need one clear severity convention. Its adherence totals lack a transparent requirement-to-finding mapping.

## Shared assumptions

- **A-001 — REJECT:** Current counts cannot be guaranteed after rebase; the specification explicitly requires rerunning checks afterwards (**S:28**).
- **A-002 — QUALIFY:** The principal defects need plan corrections, not weakened requirements; inherited uncertainty should be labelled rather than silently changing the pinned source.

## Contradictions

- **X-001:** V2 is right: **Blocking (Missing)**. The explicit commit requirement remains uncovered (**S:24; P:75–81**).
- **X-002:** V1’s Medium is better supported than V3’s Blocking. The source itself requests today’s settings alongside enforced rules (**S:11**); the plan can separate those statements without redesigning the task.
- **X-003:** V3’s citation is factually correct for the repository: `/home/coder/workspaces/worktrees/IronClaude/issue-916/src/superclaude/skills/sc-implement-protocol/SKILL.md:18` names both commit mechanisms. `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md:17–19` does not. The disagreement reflects different copies, not a fabricated source citation.

| DONE | NEXT |
|---|---|
| Read-only comparison completed. | Retain V2’s blockers; incorporate verified coverage gaps. |

No files changed or tests run; runtime outcomes remain unchecked.

### Variant 3 Advocate (opus:refactorer)

**Position summary.** V3 is the most complete card. It is the only one to find two plan checks that fail as written (F4, F5), the spec's "state only what it enforces" rule that the plan drops (F3), and the false `claude-gw-tier3` example (F1). I concede that it under-grades the missing commit (F7) and cites a copy of `/sc:implement` that will not run.

## Steelman

**V1.** Its strongest point is the count finding. It gives evidence file by file for the 14 tier1b lines and shows the criterion counts the two t1 pins twice. Its unique F5 is real: Task 5's note states as fact a calibrator claim the inventory marks UNVERIFIED (`caller-override-inventory-tiers.md:17`). Its confidence scores are the best calibrated.

**Critique of V1.** It says no test pins the paragraph text, but it misses `test_issue_protocol.py`. That file reads every ref through a glob (`:163`, `:174`, `:522`, `:952`), lists `"tiers.md"` at `:232`, and checks for source paths at `:992-1003`. Half of its F5 goes too far. The per-call aliases in section 7.1 are written into the reflect skill (`inventory:23`); only the calibrator's argument is unverified. The spec itself states the claim (`source.md:15`).

**V2.** It grades the commit correctly. It also makes a sharper point than mine on the count: `uniq -c` strips file names, so the criterion's name check can never be proved.

**Critique of V2.** Its table says MEDIUM while its headings say Blocking (diff point S-001). It misses the test-search defects, the "enforces" gap, the narrow wording and the `tier3` example. It labels every finding Drift, including a note about the coverage report.

## Strengths claimed

1. **F5 is now verified, not inferred.** pytest raises `UsageError` with "found no collectors" (`.venv/.../_pytest/main.py:863`), and `USAGE_ERROR = 4` (`_pytest/config/__init__.py:125`). Task 3's search matches `routing_refresh_cases.json:485`. The cached `tests/skills/__pycache__/test_model_alias_policy.cpython-310.pyc` contains `sc-issue-protocol/refs/tiers` (a byte grep finds one hit), so Task 1's search returns it today. Both pytest runs fail on non-test files. Confidence should be 0.9.
2. **F4 is verified.** The plan's search pattern (`TASK-WF:35`) misses `test_issue_protocol.py`. That file's source-path check (`:1001`) would catch a `src/superclaude/agents/...` key copied from the allow-lists (`test_model_alias_policy.py:29-44`).
3. **F3 is the only fix that satisfies all of `source.md:11`.** That line asks both for "the rest say `inherit`" and for "state only what it enforces". The test accepts any alias, tier ID or gateway ID for an ordinary agent (`test_model_alias_policy.py:152-161`), so `inherit` is true today but is not a rule the test enforces. Splitting the paragraph into "enforced" and "true today" reconciles both demands.
4. **F1 adds a falsehood the others miss.** The guide gives `claude-gw-tier3` as the example worker pin (`Agents.md:414`), but the workers pin tier2b, tier2 and tier1b (`test_model_alias_policy.py:29-38`).

## Weaknesses identified in the others

1. V1 and V2 miss both failing pytest runs (point 1 above).
2. V2's severity table contradicts its own headings.
3. V1 F5 treats section 7.1 as unverified when the reflect skill documents it.

## Concessions

- F7 should be **Blocking (Missing)**. The grading rule says a required step "named by the task ... is absent in substance" (`src/superclaude/agents/reflect-reviewer.md:118`).
- F2's confidence of 0.6 was too low; 0.95 fits. I adopt V2's point about the names.
- I missed V1's Task 5 point.
- V3 has no deviation-class labels. F9 is a Necessary deviation: the test requires a `model:` line in every agent file (`:186-198`), so the word "optional" becomes questionable.

## Shared assumptions

- **A-001: QUALIFY.** It holds for this plan's run. The local `origin/integration` is an ancestor of HEAD, and the agent folders differ only in the 12 model lines. The gate re-run after the rebase (`source.md:28`) could see new agents, so the check should state how the numbers are derived (12 plus worker-t1 plus judge-t1 equals 14) rather than freezing 32 `inherit`.
- **A-002: ACCEPT.** The spec already states every requirement at issue: the commit (`:24`), the "enforces" rule (`:11`) and the picker-ID ban (`:20`). The narrow wording at `:14` gives way to its own instruction: "read the test ... make the sentence true".

## Contradictions

- **X-001 (commit severity): V2 is right.** Blocking (Missing), under the grading rule above.
- **X-002 ("enforces" gap): I hold Blocking (Missing).** Task 1, followed as written, passes every check, because those checks compare only against the live agent files (`TASK-WF:33-34`). Yet the spec's rule is absent. That is the grading rule's test for "not Medium" (`reflect-reviewer.md:120`). AC1 even requires naming the `inherit` agents, which the test does not enforce.
- **X-003 (the `--commit-tasks` basis): confirmed.** The installed `~/.claude/skills/sc-implement-protocol` contains neither `--commit-tasks` nor `commits.md`. The repo source has both (`src/superclaude/skills/sc-implement-protocol/SKILL.md:18`), and so does the `.claude/` mirror. Skills are read from `~/.claude/skills/` first (CLAUDE.md dual-surface rule), and the installed `refs/managed-workspace.md:72` and `:76` say a final pass is no commit and acceptance never authorizes one. F7 should say: "The plan has no commit step, and the installed `/sc:implement` never commits. `--commit-tasks` exists only in the repo source, not in the installed skill. Add a closing step: commit locally on `clayphi/issue-916-docs`, `git add .dev/tasks`, stage nothing under `.claude/` except `settings.json`, do not push. Grade: Blocking (Missing)."

| DONE | NEXT |
|---|---|
| Read all three cards and the diff analysis; checked the facts against the repo read-only. | The judge rules X-001 for V2, and F7 is re-graded and rewritten as above. |

I did not run pytest; the exit code 4 comes from reading pytest's own source. The claim that the user's skill copy wins over the project copy relies on the CLAUDE.md rule; I did not test it in Claude Code.

## Round 2: Rebuttals

### Variant 1 Advocate (sonnet:analyzer)

**Response to criticisms**
- **X-001, commit step.** I concede. The grading rule at `src/superclaude/agents/reflect-reviewer.md:119` says Blocking (Missing) applies when "a required … step, named by the task … is absent in substance". `source.md:24` names the commit as a Constraint. `source.md:26-28` lists only the rebase, gate re-run and PR as outside the plan. Plan lines 75-81 have no commit step. My "content is unaffected" argument is not a criterion in the rule. I now grade it Blocking (Missing).
- **X-002, "state only what it enforces".** I partly concede. Plan line 30 says "says only what is true". It lists "the other agent files say `inherit`", and AC line 33 requires naming the `inherit` agents. Line 34 compares only against live agent files. So the plan can pass every check while dropping `source.md:11`'s "state only what it enforces". Under the rule's own test at `:122` ("pass a named acceptance check while a behaviour the spec states is absent"), the Task 1 half is Blocking (Missing). The Task 4 half stays Medium. Plan line 66 copies the spec's own wording at `source.md:14`, and AC line 69 ("matching the test file as on disk") points the executor at the test.
- **U-001/U-002, test searches.** I concede both.
  - U-001: `test_issue_protocol.py` builds its paths from `SKILL_DIR` (`:31`) and names the file only as `"tiers.md"` (`:232`). Plan line 35's pattern needs `refs/tiers`, so it misses this file. Its source-path check at `:992-1003` also matters. I hold this at Medium. The omission leaves a test unrun, but the plan names no step that fails.
  - U-002: the orchestrator's pytest-source fact makes it a verified broken plan check under `:124`. Plan lines 35, 58 and 71 run what the grep returns, and `routing_refresh_cases.json:485` is a `.json` hit. I grade it Blocking (Decision), and V2's "an agent could filter" does not change the as-written reading.
- **C-007, Task 5.** I concede half. The §7.1 per-call aliases are documented (inventory `:23`, rotation lines 641-643), and `source.md:15` itself asserts both paths. I still hold the calibrator half. Inventory `:17` says the Agent-call argument is "UNVERIFIED". Plan line 77 tells the note to state it as fact, and the note is written for the PR to quote.
- **A-001.** I keep QUALIFY. V3's ancestry check shows the counts hold for this run. V2's REJECT is right that `source.md:28` re-runs the gates after the rebase. The fix is the same under both views: derive the numbers (12 + worker-t1 + judge-t1 = 14) and do not freeze "32 inherit".

**Updated assessment of the other variants**
- V2 is right on X-001 and on the `uniq -c` name-stripping point. Its Drift labels and severity table remain inconsistent.
- V3 is right on X-001, U-001 and U-002, and on the Task 1 half of X-002. Its confidence on F5 can now be 0.9.
- V3's Task 5 critique is half right, as above.

**New evidence**
- Plan line 30 and AC lines 33-34 were read directly. The spec rule is dropped, and the checks cannot catch it.
- `test_issue_protocol.py:31,232,1001` confirm that the plan's grep pattern cannot match it.
- The rule text at `reflect-reviewer.md:119` says "A wrong number used in an acceptance check blocks". That settles C-002.
- Task 4 (plan line 66) says "such as `claude-gw-tier1b`". It does not say to remove the false `claude-gw-tier3` example at guide line 414, which V3 found.

**Final severity position**
| Point | Grade |
|---|---|
| C-001 (picker ID in the guide) | Blocking (Decision) |
| C-002 (12 vs 14 count) | Blocking (Decision) |
| C-003 (commit step) | Blocking (Missing) |
| C-004 (Task 1 "enforces") | Blocking (Missing) |
| C-004 (Task 4 wording) | Medium |
| C-005 / U-001 (missed `test_issue_protocol.py`) | Medium |
| U-002 (non-test files passed to pytest) | Blocking (Decision) |
| C-007 (Task 5, calibrator half) | Medium |

I used Read and Grep only and wrote no file.

### Variant 2 Advocate (haiku:qa)

## Response to criticisms

**S-001:** I retract my concession that Blocking headings contradict MEDIUM labels. `/home/coder/workspaces/worktrees/IronClaude/issue-916/src/superclaude/agents/reflect-reviewer.md:71,122` explicitly separates severity labels from blocking grades. Drift remains appropriate for unsupported departures and omissions; “Missing” is a grade condition, not a replacement deviation category. Reporting-only gaps must remain separate from implementation counts.

**U-002:** I concede Blocking (Decision). My “the executor could filter” defence supplies an unstated repair. The documented selection procedure can produce unusable pytest inputs; the broken-plan-check rule covers that consequence.

## Updated assessment

**C-004:** I now accept Blocking (Missing) for Task 1, retaining Medium for Task 4’s narrower wording. The source’s “state only what it enforces” requirement is replaced by present-state truth, while Task 1’s checks compare against agent files. Passing those checks does not establish the required distinction.

**C-007:** Retain the calibrator concern as an inherited-spec correctness advisory, not independent plan Drift. The inventory distinguishes an unverified literal argument from a documented selection rule and records an explicit override in this particular run. That supports qualification, not rejecting the design claim altogether.

**A-001:** QUALIFY is clearer than my earlier REJECT: counts are current evidence, not a post-rebase guarantee. Derive totals from named groups and repeat verification after rebasing.

## New evidence

- `/home/coder/workspaces/worktrees/IronClaude/issue-916/.venv/lib/python3.10/site-packages/_pytest/main.py:855–865` raises `UsageError` for arguments without collectors; `/home/coder/workspaces/worktrees/IronClaude/issue-916/.venv/lib/python3.10/site-packages/_pytest/config/__init__.py:125` assigns exit code 4.
- `/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/issues/916/caller-override-inventory-tiers.md:17,23` separates calibrator uncertainty from documented reviewer overrides.
- The reviewer rule above, at lines 119–124, makes missing required behaviour and broken plan checks blocking.

## Final severity position per point

| Point | Position |
|---|---|
| C-001 | Blocking (Decision) |
| C-002 | Blocking (Decision) |
| C-003 | Blocking (Missing) |
| C-004 | Task 1: Blocking (Missing); Task 4 wording: Medium |
| C-005 | Medium |
| U-002 | Blocking (Decision) |
| C-006 | Note |
| C-007 | Medium advisory; calibrator qualification only |

| DONE | NEXT |
|---|---|
| Rebuttal verified read-only. | Merge these corrected grades. |

No files changed or tests run; pytest behaviour was verified from source.

### Variant 3 Advocate (opus:refactorer)

## Response to criticisms

1. **U-001 should be Blocking (Decision), not Medium.** The spec names this gate: "the tests that cover the ... issue-protocol text (find them with grep on the file names)" (`source.md:23`). `test_issue_protocol.py` names the file `"tiers.md"` (`:232`), so a grep on that file name finds it. Followed as written, Task 1 would wrongly record `t1-tests.log` as green and mark the task done without running that file. Neither the Task 3 search nor the Task 4 search reaches it (see New evidence), and the plan has no full `make test`. The plan's own instruction (`TASK-WF:30`) points the editor at allow-list keys that are `src/superclaude/agents/...` paths. If one were copied into `tiers.md`, the check at `:1001` would fail, and only CI would notice. Fixing the search changes a named acceptance check, Task 1 AC3. The grading rule calls that a Decision (`reflect-reviewer.md:118`), and its "not Medium" test fits too (`:120`): a named check passes while a gate the spec requires is skipped. I agree it is not a broken plan check under `:124`.
2. **F9 and C-006 stay Notes.** F9 (U-004) is a Necessary deviation: the test requires a `model:` line in every agent file (`:186-198`). The matrix gaps in C-006 are reporting only. The real problem behind them is already carried by F1.
3. **The `.pyc` match does reach pytest.** I ran the plan's exact searches, and both pass a non-test file to pytest. Plain `grep -rl` lists matching binary files. The plan says "the tests found with `grep -rln ...`", with no filter.

## Updated assessment

- I accept the split on C-004: Task 1 is Blocking (Missing) and Task 4's wording is Medium.
- I concede the calibrator half of C-007 at Medium. Inventory `:17` marks the Agent-call argument UNVERIFIED, yet `TASK-WF:77` has the note state it as fact.
- **A-001: QUALIFY.** The counts hold for this run, but they must be recomputed (12 + worker-t1 + judge-t1) after the rebase (`source.md:28`).
- **A-002: ACCEPT.** Every fix is a plan edit, and the spec already carries each requirement.

## New evidence

- The Task 1 search returns `tests/skills/__pycache__/test_model_alias_policy.cpython-310.pyc` and misses `test_issue_protocol.py`.
- The Task 3 search returns `routing_refresh_cases.json` and the same `.pyc`.
- The Task 4 search returns only `test_closeout_protocol.py` and `test_retired_docs_absent.py`.
- pytest 9.2.0 raises `UsageError` ("found no collectors" or "not found") for such paths (`_pytest/main.py:856-866`), which exits with code 4.

## Final severity position

| Point | Grade |
|---|---|
| C-001 | Blocking (Decision) |
| C-002 | Blocking (Decision) |
| C-003 | Blocking (Missing) |
| C-004 | Task 1: Blocking (Missing); Task 4: Medium |
| C-005 | Blocking (by U-001 and U-002) |
| U-001 | Blocking (Decision) |
| U-002 | Blocking (Decision) |
| C-006 | Note |
| C-007 | Medium (calibrator half) |
| U-004 | Note (Necessary deviation) |

Read-only. I ran no pytest and wrote no file.

## Round 2.5: Invariant Probe (fault-finder, opus)

## Invariant probe of the consensus fixes

The consensus fixes alone would not get the plan through its own gates. The two commit findings (INV-001, INV-002) prove it: a commit step inside the plan either leaves the branch with uncommitted changes or is refused by the executor.

**INV-001** | interaction_effects | Assumption: a closing commit task captures the finished package. | UNADDRESSED | HIGH | The final review and the archive run only after every task is complete (`~/.claude/skills/sc-implement-protocol/refs/managed-workspace.md:46-70`). The move to `done/` needs a new `git add` (`:36`). So a commit task runs before the final review, the archive ledger lines and the move. The branch ends with uncommitted changes, `source.md:24` ("Commit locally") is not met, and the later rebase (`source.md:28`) refuses a working tree with uncommitted changes. Even `--commit-tasks` leaves the last line for "the next boundary commit" (`src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:139`).

**INV-002** | guard_conditions | Assumption: the executor will carry out a plan step that commits. | UNADDRESSED | HIGH | Three sources forbid it:
- The project copy `.claude/commands/sc/implement.md:101` forbids "Commit without `--commit-tasks` on the invocation line".
- The installed `~/.claude/commands/sc/implement.md:100` lists "Auto-commit" under Will Not, and `managed-workspace.md:72,76` agrees.
- The installed skill has no `refs/commit-step.md` at all.

If the plan runs in a session started by `/sc:issue --claim` below `full --submit`, `~/.claude/hooks/launch-level-guard.sh:47-48` also blocks `git commit`.

**INV-003** | interaction_effects | Assumption: the `git diff` checks still mean something after a commit. | UNADDRESSED | HIGH | Plan lines 56, 70 and 81 use a bare `git diff`. After a commit it prints nothing, so the checks pass with nothing to show, and the final review treats evidence it cannot check as `issues` (`managed-workspace.md:55`). A bare `git diff` also hides staged edits. Each check needs a fixed base, for example `git diff 1f7b28486 -- <paths>`.

**INV-004** | collection_boundaries | Assumption: adding `test_issue_protocol.py` by name completes Task 1's test set. | UNADDRESSED | MEDIUM | `tests/skills/test_issue_worker_agents.py:420` also reads every ref file through a glob, and no search on file names can find it. 25 `*.py` test files name `sc-issue-protocol`. Run all of them, or `tests/skills/test_issue_*.py`.

**INV-005** | state_variables | Assumption: the test enforces none of the 12 tier1b lines. | UNADDRESSED | MEDIUM | `test_model_alias_policy.py:348` asserts that `audit-scanner` is `claude-gw-tier1b`. The split between "enforced" and "true today" must list that agent as enforced. The other 11 are only checked for an allowed form (`:152-161`).

**INV-006** | guard_conditions | Assumption: `make lint` and `uv run ruff` either fail here or match CI. | UNADDRESSED | MEDIUM | `.venv/bin` has no ruff, so `uv run ruff` falls back to `/usr/local/bin/ruff` version 0.17.3. `pyproject.toml:50-54` pins `ruff==0.15.20` because format output changes between versions. So nothing fails for lack of ruff, but plan line 47 and `Makefile:50` check with the wrong version. The Constraints' `--with ruff` (plan line 23) is not pinned either. The fix is `uv run --with ruff==0.15.20`.

**INV-007** | guard_conditions | Assumption: the no-picker-ID rule needs no check. | UNADDRESSED | MEDIUM | The policy test does not scan `docs/` (`test_model_alias_policy.py:110,251-266`). A whole-file search works today: the guide's only `claude-gw-` is at line 414 and it has no dated model ID. `cleanup-audit.md` has neither. The rule must also say whether a bare `claude-gw-` prefix counts, since a writer may use it to describe what a picker ID looks like.

**INV-008** | sufficiency_challenge | Assumption: the Task 5 fix makes the note accurate. | UNADDRESSED | MEDIUM | `sc-workflow-protocol/refs/remediation.md:71` names `reflect-reviewer` but says nothing about a model. "The /sc:workflow path is unaffected" therefore rests on the same missing evidence the inventory marks UNVERIFIED for the calibrator (`caller-override-inventory-tiers.md:17,24`). The fix also leaves out the `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` caveat (`:34`). Plan line 77 still requires the note to state as fact that "a per-call model beats" the agent file, so line 77 and the acceptance check at line 80 must change together.

**INV-009** | collection_boundaries | Assumption: it is clear which paths the commit includes. | UNADDRESSED | LOW | `.dev/reflect/pre-docsScope-20261201095932/`, `.dev/issues/916/docs-scope.md` and `result.md` are untracked right now. The fix names only `.dev/tasks` and `.claude/`, while `source.md:19` limits evidence to `.dev/issues/916/`.

**INV-010** | count_divergence | Assumption: `grep -h "^model:"` gives the same result as the test's reading of the file header. | UNADDRESSED | LOW | The grep counts any `model:` line at the start of a line, anywhere in the file. Today the 53 files give 52 lines (`README.md` has none). The test reads only the frontmatter header (`:122-135`). No test checks the paragraph's "true today" claims, so they can go stale after the rebase without anyone noticing.

**INV-011** | count_divergence | Assumption: the exact counts 14/2/2/2/32 hold. | ADDRESSED | — | The live files give 14 tier1b (including `issue-worker-t1:6` and `issue-judge-t1:6`), 2 tier2, 2 tier2b, 2 opus and 32 inherit.

**INV-012** | collection_boundaries | Assumption: limiting the searches to `*.py` removes the non-test files. | ADDRESSED | — | On `*.py`, Task 3's search returns only test files: `test_codegraph_adoption.py`, `test_repo_inventory_nongit.py`, `test_worker_contract.py`, `test_cli_install.py` and `test_model_alias_policy.py`. None of them calls `python -m ruff`.

**Summary:** 12 findings. 10 are not handled by the consensus (3 HIGH, 5 MEDIUM, 2 LOW) and 2 are.

**My recommendation:** take the commit out of the plan and put it under "Outside the plan", after the archive: `git add` the code files, `.dev/issues/916/` and `.dev/tasks`, then commit. In the same revision, pin the `git diff` checks to a fixed base and pin ruff to 0.15.20.

| DONE | NEXT |
|---|---|
| Read the debate, diff analysis, plan and spec, and checked the 12 findings above against the repo. I wrote no file. | Send INV-001 to INV-003 to the reviser as blocking. |

I did not run pytest, ruff or make, because they write cache files. INV-002's launch-guard point applies only if the executor runs in a session started by `/sc:issue --claim`. The current session is not bound to the launch store.


## Scoring Matrix

Winner = the position the three advocates reached after Round 2 (unanimous = 90-100%, majority = 60-89%).

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | No finding (label style only) | 85% | V2 retracted its S-001 concession (`reflect-reviewer.md:71,122`: labels are not grades); all agree it changes nothing |
| S-002 | No finding | 90% | Card length differs; no consequence |
| C-001 | All: Blocking (Decision) | 98% | Plan line 66 vs line 21 and `source.md:20`; guide line 414 `claude-gw-tier3` is false; no check scans `docs/` |
| C-002 | All: Blocking (Decision) | 98% | Live count 14/2/2/2/32; `uniq -c` strips names |
| C-003 | Blocking (Missing) per advocates; **overridden at Round 2.5** (INV-001/002): a commit task cannot run inside the plan | 70% | Executor archives after the last task and refuses to commit without `--commit-tasks` (installed copy has none) |
| C-004 | Task 1 Blocking (Missing); Task 4 wording Medium | 90% | Unanimous after V1 and V2 conceded |
| C-005 / U-001 | Medium (V1, V2) vs Blocking (V3); Medium wins | 67% | Omission leaves a test unrun; INV-004 adds a second glob-reading test |
| U-002 | Blocking (Decision) | 92% | pytest UsageError, exit code 4, for a `.json` path (`_pytest/main.py:855-866`) |
| C-006 | Note | 95% | Reporting only |
| C-007 / U-003 | Medium | 85% | Calibrator argument UNVERIFIED (`inventory:17`); section 7.1 aliases documented |
| U-004 | Note | 85% | Two-sentence widening is defensible (`test:186-198`) |
| X-001 | Resolved: the gap is real; the remedy is not a plan task | 75% | INV-001, INV-002 |
| X-002 | Resolved: Task 1 Blocking, Task 4 Medium | 90% | All three agree |
| X-003 | V3's fact is right for the repo copy (`src/.../sc-implement-protocol/SKILL.md:18`); the installed copy lacks it | 95% | Orchestrator grep of both copies |
| A-001 | QUALIFY: derive counts from named groups, recheck after rebase | 90% | All three |
| A-002 | ACCEPT: plan edits only | 80% | V3 accept, V1 and V2 qualify |

## Convergence Assessment

- Points resolved: 14 of 14 (S-001, S-002, C-001 to C-007, X-001 to X-003, A-001, A-002)
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 (S-001, S-002), L2 (C-001 to C-007), L3 (U-002 guard, A-003 scan boundary, INV-001 to INV-003) all covered
- Invariant gate: BLOCKED_BY_INVARIANTS at Round 2.5 (3 HIGH UNADDRESSED: INV-001, INV-002, INV-003). The three share one cause, the consensus remedy "add a commit task". The refactor plan rejects that remedy (C-003 becomes a Medium plan-text fix, no task), which removes all three; see refactor-plan.md and invariant-probe.md "Status after merge".
- Status: CONVERGED after the invariant resolution in Step 4
