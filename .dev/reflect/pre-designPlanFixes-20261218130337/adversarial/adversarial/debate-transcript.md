# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (plus Round 2.5 invariant probe, see invariant-probe.md)
- Convergence achieved: 80.0% (12 of 15 diff points agreed)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (Variant 1 advocate: sonnet; Variant 2 advocate: haiku)
- Orchestrator note: the debate-orchestrator did not take part in any debate; advocates only read files and wrote nothing.
- Grading rule applied (from the invocation): Blocking (Decision) when correcting the text would change a named decision, behavior, required output or acceptance check, or its stated reason is false; Blocking (Missing) when a required deliverable or behavior named by the spec is absent in substance; Blocking (Safety) when following the plan would lose or expose data or a secret, break a safety boundary or act outside the declared scope; Medium: a real weakness that blocks nothing above; Note: form only.
- Advocate raw outputs below are verbatim (Round 1: adv1-r1 sonnet for Variant 1, adv2-r1 haiku for Variant 2).

## Round 1: Advocate Statements

### Variant 1 Advocate (sonnet, reviewer-1 card)

**Position summary.** Variant 1 found the most serious defect: Task 8 breaks a write-verb audit test that no task covers (C-001). Variant 2 found two real defects that Variant 1 missed: the interim-body tests (C-005) and the loose "or" clause in Task 11 (C-006, only partly real). Variant 1's Task 11 baseline-method finding is over-graded, and Variant 2's coverage-records finding is not a defect of the plan.

## Evidence I verified

- **Task 8 and the audit test (C-001).**
  - `SKILL.md:44` is the `<R>` / `gh api` rule. Its full stripped text is a key of `WRITE_VERB_CLASSIFICATION` at `tests/skills/test_worker_contract.py:4824-4831` (a `grep -F` of the live line finds it).
  - `WRITE_VERB_RE` is at `:3242`. It matches `git add|commit|push|merge|stash|update-ref|worktree add|remove` and `gh pr|api`. It does not match `gh workflow run`, so the new script adds no hits.
  - `_scan_write_verbs` (`:3275`) keys each hit on (path, verbs, `line.strip()`). `_check_all_classified` (`:3299`) is a set difference. The two tests at `:5221` and `:5225` have no skip or xfail marks. I also searched the module for `pytestmark|skip|xfail` and found only unrelated strings.
  - Plan line 141 (Task 8) adds a sentence at `SKILL.md` line 44, so the new line is unclassified and the old entry is stale. Only `SKILL.md:44` among the lines Task 8 edits is keyed. Lines 48, 64, 78-80 and 100 hold no matching verb.
  - Task 8's acceptance (plan 146) runs three other files. Only Task 11's full suite (plan 186) reaches `test_worker_contract.py`. The file is not in the spec section 8 allowed set (`source.md:202`) or in any task.
- **Task 11 baseline method (C-002).** Plan 186 says "made with `git worktree add` under a `mktemp -d` path". `source.md:198` says only "a clean checkout of `origin/integration`", and the design folder says the same. The precedent is `.dev/issues/1385/progress.md:49` (a throwaway worktree under `mktemp -d`). Project `CLAUDE.md` lists four internal-checkout cases, and this is not one of them. The plan has no `git worktree remove` step. I could not verify the owner's brief from any file.
- **Task 3 to Task 10 install test (C-003).** `tests/skills/test_release_testing_e2e_install.py:817-832` asserts the exact script list `[common.sh, file-tests.sh, promote.sh, record.sh]`. Its only skip condition (`:30-33`) is a missing git, bash or jq. No acceptance of Tasks 3-9 runs it.
- **Task 4 PATH list (C-004).** `promote.sh:54` and the plan's layout use `dirname`. `common.sh:190` (`clip`) uses `cut`. `common.sh` also calls `grep`, `head`, `cat` and `mktemp`. The plan sentence is "the tools the script needs (list)", so the list is an example under a correct governing clause. A missing tool shows up when Task 4's own required test fails.
- **Task 4/5 interim tests (C-005).**
  - Plan 83 pins the "skip a non-proof log, then reach the dispatch step" case as "the interim line, and no `workflow run` call yet".
  - Plan 97 says Task 5 replaces the interim line, and plan 105 says it is gone.
  - Plan 102 requires the whole test file to pass in Task 5.
  - Task 5's test paragraph (plan 99) only adds tests. It never revises the Task 4 ones.
- **Task 11 "or" clause (C-006).** Plan 186 reads "A, then B, C and D all pass, or every full-suite failure is also present on a clean checkout". The second alternative says nothing about lint or `verify-sync`. `source.md:198` and `:217` limit the base comparison to full-suite failures.
- **Coverage records (C-007).** The plan covers the items Variant 2 says are missing: mode 755 and layout (plan 64, `source.md:38`), the `gh` subcommand limits (plan 76, Task 6), and the not-edited files (plan 24). The omission is in `artifacts/inferred-rows.json`, which is an input to the review, not part of the plan.
- **Form items (C-008).** The `NOT_OUTPUT` set runs 81-103. The spec itself says 81-93 (`source.md:221`). `SKILL.md:40` says "the three scripts", and Task 7 rewords lines 17 and 71 but not 40.
- **Variant 1's citation offset.** Its "170" is real line 141 and its "215" is real line 186.

## Steelman of Variant 2

The spec's regression-gate rule requires every task to have acceptance that can pass using only the tasks before it. Variant 2 tests that rule by reading the acceptance bullets literally, and in two places the literal reading fails.

- **Task 5.** It demands a fully passing file while Task 4 tests pin the interim line and "no `workflow run` yet". That is a contradiction inside the plan, not a stray list. The spec's own first-review list treated interim-body problems as blocking (`source.md:218`).
- **Task 11.** Under the literal grammar, a pre-existing base failure (exactly the situation in the 1385 precedent) triggers the second alternative, and a lint failure then passes.
- **Process.** Variant 2 read the plan's own line numbers correctly.

## Strengths claimed (Variant 1)

- **Unique evidence.** F1 is the one finding that needs facts outside the plan: the exact-text mechanism, the stale-entry twin test, and the allowed-set gap.
- **Not rescued by Task 11.** The base comparison cannot rescue this failure, because the base passes it. It would be blamed on the change.
- **F3 and F5.** F3 is true. F5's `NOT_OUTPUT` range is right.
- **F4.** F4 correctly stops short of blocking.

## Weaknesses in Variant 2

- **F1 is real** (C-005). I grade it Blocking (Decision).
- **F2 is over-graded** (C-004). The list is an example under "the tools the script needs", and Task 4's required test exposes the gap. This is Medium.
- **F3 is half real** (C-006). Only lint and `verify-sync` can escape the "or". A focused-test failure is also a full-suite failure, and it is not on the base, so it cannot escape.
- **F4 is not a plan defect** (C-007). It also cites no plan line.

## Concessions (Variant 1)

- It missed C-005 and C-006. Its summary also misreads Task 11 as requiring the full suite to pass outright, and "every task depends only on lower numbers" skips the test-pinning problem.
- F2 is over-graded.
- It uses "Minor", which is not a grade in the rule. Its F3 and F4 are Medium.
- Its plan line citations are off by 29.

## Per-point positions

| Point | Right reading | Proposed grade | Conf. | Evidence |
|---|---|---|---|---|
| S-001 | Neither | Note (form) | 85% | Vocabulary differs only. Use the rule's grades. |
| S-002 | Variant 2 on lines | Note (offset); Variant 2's F4 citation basis NOT REAL | 80% | Offset is +29. `inferred-rows.json` is not the plan. |
| C-001 | Variant 1 | Blocking (Decision; also Missing) | 85% | `SKILL.md:44` is keyed exactly. Only Task 11 runs it. The file is outside `source.md:202`. |
| C-002 | Neither fully | Medium (cleanup and exception unstated) | 60% | The spec does not name the method. CLAUDE.md lists four cases, and this is not one. The 1385 precedent exists. There is no `git worktree remove`. NOT REAL if the owner brief is confirmed. |
| C-003 | Variant 1 | Medium | 75% | `:817-832` is red from Task 3. No acceptance in Tasks 3-9 runs it. The plan's own "fix where caused" principle is broken. |
| C-004 / X-001 | Variant 1 on direction | Medium | 70% | Same defect in both cards. The governing clause is correct and the test self-corrects. |
| C-005 | Variant 2 | Blocking (Decision) | 70% | Plan 83 vs 97, 102 and 105. `source.md:213` and `:218`. |
| C-006 / X-002 | Variant 2's literal grammar; Variant 1 reads intent | Blocking (Decision), lint and sync only; Medium fallback | 55% | `source.md:198` and `:217` limit the base comparison to full-suite failures. The plan's "or" is looser. |
| C-007 | Neither | NOT REAL as a plan defect (Note on the extraction) | 80% | Mode 755, subcommand limits and the not-edited list are in the plan. |
| C-008 | Variant 1 | `NOT_OUTPUT` range: Note. `SKILL.md:40` "three scripts": Medium | 60% | The spec gives the same range. Line 40 becomes false after Task 3. |

## Shared assumptions

- **A-001: ACCEPT.** Section 10 grades by effect on acceptance, not by who caused it. For C-001 the fix must also record an extension of the section 8 allowed set, which is a decision for the owner.
- **A-002: QUALIFY.** Literal reading is right for acceptance bullets and test pins (C-005, C-006). It is not right for a parenthetical list under a correct governing clause (C-004), where the red run self-corrects. That is why the grades split.
- **A-003: QUALIFY.** Accepted for C-001: the two audit tests are plain functions with no skip marks. For C-003, the e2e install test is skipped only if git, bash or jq is missing, and all three exist here. A skipped run would hide the red window.


### Variant 2 Advocate (haiku, reviewer-2 card)

## Position summary

Variant 2 finds the stronger task-order and acceptance-rule defects. Its three blocking findings are supported, but it misses Variant 1’s exact-text audit dependency. My verdict is **FAIL** because the plan leaves required checks either contradictory or insufficiently protected.

| Status | Result |
|---|---|
| DONE | Checked both cards against the plan, specification and cited repository evidence. |
| NEXT | Merge the supported findings, with the qualifications below. |

## Evidence I verified

All paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/`.

- The plan, `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/TASK-WF-designPlanFixes-20261218-125911.md`, requires temporary-response tests at line 85, replaces that response at line 97, requires the whole test file to pass at line 102, changes the origin rule at line 141, and states the broad acceptance alternative at line 186.
- The specification, `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/source.md:198`, limits baseline comparison to full-suite failures. Lines 202 and 213 establish the allowed files and independently passable task checks.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/tests/skills/test_worker_contract.py:3275` scans matching physical lines; line 3299 compares their complete stripped text against classifications. Lines 4827-4831 classify the existing origin-rule text exactly. Lines 5221-5229 reject unclassified and stale entries.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/src/superclaude/skills/sc-release-testing-protocol/SKILL.md:44` contains that classified text, including `gh api`. Line 40 still says three scripts.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/tests/skills/test_release_testing_protocol.py:532` requires the startup expression using `dirname`. Its excluded output-word set actually ends at line 102.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:190` uses `cut` when clipping messages.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/tests/skills/test_release_testing_e2e_install.py:827` asserts exactly four installed entries. `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/src/superclaude/cli/install_skill.py:52` copies the entire skill folder.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/CLAUDE.md:149` bans raw project-worktree creation; line 152 distinguishes internal temporary checkouts. `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/issues/1385/progress.md:49` records the baseline-comparison precedent.
- I read all 58 coverage records in `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/reflect/pre-designPlanFixes-20261218130337/artifacts/inferred-rows.json:1`. They omit the specific layout, operation-limit and complete allowed-file requirements identified by Variant 2.

## Steelman of Variant 1

Variant 1 correctly looks beyond the specification’s named tests to repository-wide consumers. Its strongest discovery is that adding words to a line of prose can break two executable checks because those checks identify the line by its complete text, not its meaning.

It also correctly identifies the temporary install-test failure, missing tools in the isolated command-search folder, and two form-only inaccuracies. Its worktree objection has a serious textual basis: the project instruction enumerates four internal exceptions, and the baseline comparison is not named among them.

## Strengths claimed

Variant 2 checks transitions between tasks rather than merely checking whether each final feature appears somewhere.

Its temporary-test finding is concrete: Task 4 requires no dispatch and the temporary response for no-proof cases; Task 5 requires dispatch and removes that response, but never retires those earlier expectations. Both tasks require the entire test file to pass.

Its final-gate finding is equally concrete. “All pass, or every full-suite failure…” makes the baseline comparison an alternative to the entire collection of checks. The specification permits excusing existing full-suite failures, not failing lint, synchronization or focused checks.

Its missing-tool finding deserves blocking status because correcting the tool list changes the required test setup and makes a named acceptance check executable.

## Weaknesses identified in Variant 1

- **Exact-text audit finding:** The mechanism is verified, but “Task 11 cannot pass” is too absolute. Adding the exception as a separate physical line could preserve the existing classification. The plan should explicitly preserve that line or provide an authorized classification update; silently assuming either is unsafe.
- **Temporary checkout finding:** Reject it as a defect in the requested method. The assignment states that the owner explicitly requested this exact baseline method, and the repository records a matching precedent. Do not reinterpret that temporary comparison checkout as an independently staffed project worktree.
- **Install-test red window:** Real, but non-blocking. No earlier task requires this install test, and Task 10 repairs it before the final gate.
- **Missing tools:** Variant 1 understates the consequence. The listed folder lacks a tool needed before loading the shared library and another needed for messages. This blocks Task 4’s required check.
- **Form notes:** Correctly treated as notes. Neither the inaccurate line range nor the script-count wording changes the specified executable behavior.

Variant 1 also misses both of Variant 2’s distinct acceptance defects.

## Concessions

Variant 2 misses the exact-text audit dependency and the temporary install-test failure. Its coverage-record criticism is valid about review completeness, but it is not evidence that the plan omits those requirements: the plan covers layout in Task 3, operation restrictions in Tasks 3 and 6, and file boundaries in its constraints.

Both cards use “Drift” too freely if that means unauthorized departure. An inherited specification gap is not automatically a departure from the specification.

## Per-point positions

| Point and meaning | Position | Proposed grade | Confidence | Evidence |
|---|---|---|---:|---|
| Layout and grade vocabulary (S-001) | Neither layout is substantively superior. | Note | 99% | Grade consequences, not the cards’ label styles. |
| Citation basis (S-002) | Variant 2’s plan citations are better; its coverage target is outside the plan. | Note | 99% | Variant 1’s quoted Task 8 text is at real line 141, not 170. The offset does not falsify the quoted claim. |
| Exact-text audit dependency (C-001) | Variant 1 identifies a real missing accommodation. | Blocking (Missing) | 91% | Changing the classified physical line creates missing and stale entries. Task 8 names neither preservation nor classification maintenance; only the final full suite runs this audit. |
| Temporary baseline checkout (C-002) | Reject Variant 1’s finding under the supplied owner brief. | NOT REAL | 96% | The exact method is explicitly requested; the internal-checkout distinction and recorded precedent support its purpose. |
| Install-test failure window (C-003) | Variant 1 is correct. | Medium | 98% | The exact four-entry assertion fails once the fifth file exists, until Task 10. No intervening acceptance check requires it. |
| Missing tools (C-004) | Variant 2 has the correct grade. | Blocking (Decision) | 98% | The startup expression uses `dirname`; message clipping uses `cut`. Correcting the list changes Task 4’s required setup. |
| Temporary tests survive replacement (C-005) | Variant 2 is correct. | Blocking (Missing) | 98% | Plan lines 85 and 97 prescribe incompatible expectations without scheduling their replacement; line 102 requires the whole file to pass. |
| Broad acceptance alternative (C-006) | Variant 2 is correct. | Blocking (Decision) | 99% | Plan line 186 places “or” after all checks; specification lines 198 and 217 excuse only matching full-suite failures. |
| Incomplete coverage records (C-007) | Variant 2 identifies an auxiliary review weakness, not a plan defect. | NOT REAL | 98% | The records omit requirements that the plan nevertheless covers. Keep a Medium review-process warning separately. |
| Range and script-count wording (C-008) | Variant 1 is correct. | Note | 99% | The set ends at line 102; the Files table still says three scripts. Neither changes execution. |
| Missing-tool grade disagreement (X-001) | Same defect as C-004, not another finding. Variant 2 wins. | Blocking (Decision) | 98% | A named acceptance check needs the corrected command-search folder. |
| Final-gate interpretation (X-002) | Same defect as C-006. Variant 2 wins. | Blocking (Decision) | 99% | The literal alternative is broader than the specification’s permitted exception. |

## Shared assumptions A-001..A-003

- **A-001: QUALIFY.** Repository-wide dependencies can expose plan defects even when the specification omits them. They do not authorize edits outside the allowed set, and inherited gaps should not automatically be called unauthorized departures.
- **A-002: ACCEPT.** Required lists and acceptance bullets must be executable as written. Review cannot assume the executor silently repairs contradictory tests.
- **A-003: QUALIFY.** The audit tests have no local skip decorator. The install-test module explicitly skips when Git, Bash or jq is unavailable, so an unconditional “no skip” claim is false. Normal collection includes these files, but actual execution was not observed.

No files were changed and no tests were run. The exact-text audit failure is conditional on changing the existing physical line; that condition must remain explicit in the merged finding.


### Round 1 position tally (orchestrator, from the two statements only)

| Point | Advocate 1 (V1) grade | Advocate 2 (V2) grade | Agreed after Round 1? |
|---|---|---|---|
| S-001 | Note | Note | Yes (Note, form only) |
| S-002 | Note (offset +29); V2 F4 target is not the plan | Note; V2 coverage target outside plan | Yes |
| C-001 | Blocking (Decision, also Missing) 85% | Blocking (Missing) 91%, conditional on changing the physical line | Grade class yes (Blocking); subtype open |
| C-002 | Medium 60% (NOT REAL if the owner brief is confirmed) | NOT REAL 96% | No |
| C-003 | Medium | Medium | Yes |
| C-004 / X-001 | Medium 70% | Blocking (Decision) 98% | No |
| C-005 | Blocking (Decision) 70% | Blocking (Missing) 98% | Grade class yes; subtype open |
| C-006 / X-002 | Blocking (Decision) for lint and sync only 55%; focused-test failure cannot escape | Blocking (Decision) 99% | Grade yes; scope detail open |
| C-007 | NOT REAL as a plan defect | NOT REAL as a plan defect (keep as review-process warning) | Yes |
| C-008 | NOT_OUTPUT range Note; SKILL.md:40 "three scripts" Medium | Note | Partial (line 40 open) |
| A-001 | ACCEPT | QUALIFY | Both accept in substance |
| A-002 | QUALIFY | ACCEPT | Both accept in substance |
| A-003 | QUALIFY | QUALIFY | Yes |

Round 1 agreed points (grade class): S-001, S-002, C-001, C-003, C-005, C-006, C-007 = 7 of 15 clear agreements plus X-002 (same as C-006) = 8; open: C-002, C-004, X-001, C-008, A-001, A-002 as qualifications.

## Round 2: Rebuttals

### Variant 1 Rebuttal (adv1-r2, sonnet; goes first, sequential)

Disputes put to it (orchestrator): D1 baseline method (C-002); D2 PATH list grade (C-004, X-001); D3 subtype of C-005; D4 subtype and the "separate physical line" point of C-001; D5 scope of the "or" escape (C-006, X-002); D6 Files-table "three scripts" (C-008); D7 any new proven finding.

## Response to criticisms

**D1 (C-002, Task 11 baseline method).** I concede the method is not a defect. Two things stand behind that. The earlier fix in this repo used the same method, a throwaway worktree under `mktemp -d` (`.dev/issues/1385/progress.md:49`). The owner's request for that exact method comes only from your brief, and I found it in no file (`.dev` and `source.md:198` say only "a clean checkout of `origin/integration`"). The project `CLAUDE.md` rule bans raw `git worktree add` for project worktrees. Its exception list names four cases (the reflect snapshot, the troubleshoot replay, pytest fixtures, the post-release tag checkout), and none is an executor's one-off baseline. So the text is silent, not violated. A real but small gap remains in plan line 186: it has no `git worktree remove` step, no `git fetch` before using `origin/integration`, and no `--detach` wording. Nothing in the Constraints (plan line 24) covers it. A leftover entry in the shared git metadata loses nothing and exposes nothing. **Final: the method is NOT REAL. The missing cleanup is Medium.** Confidence 65%.

**D2 (C-004 and X-001, Task 4 PATH list).** I hold Medium. No existing test builds a `PATH` folder without `timeout`. The only `PATH` builders in `tests/skills/test_release_testing_*.py` are `release_testing_fakes.py:431-437` (`/usr/bin:/bin` always present) and `test_release_testing_e2e_install.py:120`. So the executor writes this pattern fresh.

What the script needs:
- **`dirname`.** `test_release_testing_protocol.py:532` pins `SELF_DIR=$(cd "$(dirname ...)"` for every script. Plan line 64 says build-template.sh follows that layout.
- **`tr` and `cut`.** `common.sh:190` (`clip`) uses both, and plan line 66 sends every printed free-text part through `clip`.
- **`jq`, `sed`, `awk`, `date`, `sleep`.** The plan names these. `sleep` is also needed by the fake `gh`, whose `run` list calls `subprocess.run` (`release_testing_fakes.py:121-122`).
- **Not needed:** loading `common.sh` runs no external command at source time. The fake `gh` has an absolute `#!sys.executable` shebang (`:202`), so it needs nothing on `PATH`.

The plan's parenthetical omits `dirname` and `cut`, but the sentence reads "the tools the script needs (list)". The list is an example the executor completes. Task 4's own required run (plan line 88, tests pass in full) fails visibly if the list is followed literally, and the fix is two names. Under the rule, correcting the text changes no named decision, behavior, required output or acceptance check, and the parenthetical states no reason that could be false. The words that decide it are "would change a named ...". **Final: Medium.** Confidence 70%.

**D3 (C-005, Task 4 tests against Task 5).** The subtype is Blocking (Decision). Plan line 85 pins the interim line and "no `workflow run` call yet" as a Task 4 test expectation. Task 5 removes that line (plan lines 97 and 105) and requires the whole file to pass (line 102). Line 99 only adds tests, so the Task 4 test cannot pass after Task 5.

Correcting the text changes a named test expectation and makes a named acceptance check satisfiable. Spec `source.md:213` requires acceptance that "can pass when that task and the tasks before it are done". Line 218 says the interim body is "replaced by the next task". No spec sentence names a deliverable that is absent. What is missing is a step, not a spec-named item, so Missing fits less well. The repair is the same under either subtype. **Final: Blocking (Decision).** Confidence 70% on the subtype, 90% on Blocking.

**D4 (C-001, the worker contract audit).**
- **Mechanism.** `WRITE_VERB_RE` (`test_worker_contract.py:3242-3245`) matches `gh api` on the current `SKILL.md:44`. `_scan_write_verbs` (`:3275-3296`) keys each hit on the stripped text of the physical line. The old text is classified at `:4827-4831`. Two tests, `:5221` and `:5225`, fail on any change to that line. A grep of the module for `pytestmark`, `skipif`, `xfail` and `skip(` returns 0.
- **Plan text.** Line 141 says "at the origin-only rule (line 44) add the one exception sentence". Spec `source.md:110` says "after the existing sentence". Both mean the same physical line. Neither says to use a separate line.
- **New text.** It contains no write verb, so a separate continuation line would leave the audit untouched. That is a valid repair, but the plan does not say it.
- **Acceptance.** Task 8's acceptance (plan line 146) runs three other files and not `test_worker_contract.py`. Only Task 11's full suite reaches it, and the base passes it, so the failure is not excused.
- **Scope.** The file is outside the allowed set (`source.md:202`, "any file outside this list" is not touched). The plan never says to edit it. Safety does not apply, because following the text does not itself act outside scope. The executor would have to improvise. The `mktemp` precedent shows the owner edited this file before.

Correcting the text changes Task 8's edit instruction and acceptance check. **Final: Blocking (Decision).** The merged finding must say that it holds only if the sentence stays on line 44, and that the fix is either a separate line or an owner decision to add the file to the allowed set. Confidence 80% on Blocking, 60% on Decision against Missing.

**D5 (C-006 and X-002, the "or" in plan line 186).** The text reads "A, then B, C and D all pass, or every full-suite failure is also present on a clean checkout". The second alternative is satisfied when the full suite has no failures or only base failures.
- **Can escape:** `make lint` and `make verify-sync` failures. They are not full-suite failures, so the "or" holds without them.
- **Cannot escape:** a new focused-test failure. It is also a full-suite failure and is absent on the base.
- **Excused on purpose:** a focused failure that the base also has.

Spec `source.md:198` and `:217` limit the base comparison to full-suite failures. **Final: Blocking (Decision).** Finding text: the "or" must attach only to the full-suite item. Confidence 65%.

**D6 (C-008, `SKILL.md:40`).** The Files-table row says "the three scripts". It becomes false once Task 3 adds a fourth script that sources `common.sh`. No test pins it (a grep of tests finds only the `e2e_install` docstring at `:820` and a comment at protocol test `:1290`). Spec section 10 does not list it. It is not form only: a reader uses it to learn which scripts load the library. Task 3 already edits that table, so the fix is one word. **Final: Medium.** The `NOT_OUTPUT` range 81-93 against 81-102 is a Note. Confidence 60%.

**D7 (new findings).** NONE proven. I checked these for new breakage and found none:
- **A6 scan.** `unscoped_gh_lines` skips comments in `.sh` files, so Task 3's header text is safe.
- **Post-release word scan.** `test_release_prep_runs_post_release.py:248-259` bans `/sc:post-release` in every ref and script, and the plan adds none.
- **Size and file-count detector.** It reads a fixed file list and does not cover the new test file.
- **Pins on the command-file and `SKILL.md` text.** Task 7 and Task 8 keep the opening-sentence pin at `test_release_testing_command.py:91`. I found no test pinning the `PROMOTED` row or the "Coder repo" sentence.

## Updated assessment of Variant 2

Variant 2 is right on C-005 and C-006 (Variant 1 missed both) and on the plan's line numbers. It over-grades C-004. Its C-007 finding is not a plan defect (the plan covers the items it calls missing). It misses C-001, C-003 and C-008. I no longer call Variant 2's C-006 "partly real". Lint and sync escape, which is the plain reading of the text.

## New evidence

- **D2:** no existing test builds a `PATH` folder without `timeout`. `dirname` is provably required by `test_release_testing_protocol.py:532`.
- **D4:** the audit key is the whole physical line, so the same-line against separate-line choice decides the outcome, and the plan does not choose.

## Final proposed grade per diff point

- S-001: Note.
- S-002: Note.
- C-001: Blocking (Decision), conditional on the same line.
- C-002: method NOT REAL, cleanup Medium.
- C-003: Medium.
- C-004: Medium.
- C-005: Blocking (Decision).
- C-006: Blocking (Decision), lint and sync only.
- C-007: NOT REAL as a plan defect.
- C-008: range Note, `SKILL.md:40` Medium.
- X-001: Medium.
- X-002: Blocking (Decision).

I ran no tests. The owner's request behind D1 is unverified on disk.


### Variant 2 Rebuttal (adv2-r2, haiku; second, saw the Variant 1 rebuttal)

Disputes put to it (orchestrator): D1 cleanup finding on the baseline method; D2 PATH list grade; D3 subtype of C-005; D4 subtype and condition of C-001; D5 scope of the "or" escape; D6 Files-table count; D7 its own coverage-extraction finding; D8 anything disprovable in the Variant 1 rebuttal.

| Status | Result |
|---|---|
| DONE | Settled all eight disputes against the plan, specification and repository files. |
| NEXT | Merge the supported findings with the grades and conditions below. |

## Response to criticisms

For the citations below, the **plan** is `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/TASK-WF-designPlanFixes-20261218-125911.md`. The **specification** is `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/source.md`.

**1. Temporary baseline checkout: reject the replacement finding. Final grade: NOT REAL. Confidence: 95%.** (D1, C-002)

Plan line 186 requires a clean baseline checkout and comparison evidence. Neither its Constraints at lines 17-25 nor specification lines 198 and 217 require cleanup, a fetch, or explicit detached-checkout wording. The absence of those instructions alone proves no incorrect result. A cleanup instruction could improve housekeeping, but the advocate has not established a substantive defect. Do not replace the conceded method finding with three invented requirements.

**2. Missing tools in the isolated command-search folder: hold Blocking (Decision). Confidence: 90%.** (D2, C-004, X-001)

The deciding words are “correcting the text would change a named … behavior … or acceptance check.” Plan line 85 names the test setup and requires normal output with `timeout` hidden. Its parenthetical is not introduced as an example. Adding `dirname` and `cut` changes that prescribed setup, which feeds the required full-file acceptance run at line 88.

The command-startup pattern requires `dirname`; the shared message-shortening helper requires `cut`, as shown in `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:190`. The condition “tests pass in full” stays unchanged, but the named check’s environment changes. Detecting the defect during execution does not downgrade it.

**3. Tests that retain the temporary response: concede the subtype. Final grade: Blocking (Decision). Confidence: 95%.** (D3, C-005)

Specification lines 213-225 require independently passable task checks, but do not name a separate deliverable consisting of replacement assertions. The plan already contains the tests and acceptance run. Their prescribed expectations conflict: line 85 requires the temporary response and no dispatch, while lines 97, 102 and 105 require dispatch implementation, a passing whole file and removal of that response. Correcting the expectations changes a named acceptance check. Decision is the more precise subtype.

**4. Exact-text audit: concede Decision and retain the condition. Final grade: Blocking (Decision), conditional. Confidence: 97% on mechanism, 85% on subtype.** (D4, C-001)

The finding must say: **if the exception is appended to the existing physical line, the audit fails**. The plan does not require that physical placement; “after the existing sentence” does not necessarily mean the same line.

The scanner records complete stripped physical lines at `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/tests/skills/test_worker_contract.py:3275`. The matching expression at line 3242 catches `gh api` in the old rule, but none of the added exception sentence in specification line 110. A separate continuation line therefore avoids this failure without changing the audit classifications. This is a conditional failure of the final acceptance check, not a spec-named deliverable absent in substance.

**5. Broad final acceptance alternative: agree to narrow the finding. Final grade: Blocking (Decision). Confidence: 96%.** (D5, C-006, X-002)

The supported finding should read:

> Plan line 186 makes the baseline comparison an alternative to the whole verification gate, allowing lint or synchronization failures when every full-suite failure also occurs on the baseline. Require the focused tests, lint and synchronization to pass, and attach the baseline exception only to the full-suite result.

Specification lines 198 and 217 support that correction. Withdraw the claim that a **new** focused-test failure independently escapes: when reproduced in the full suite and absent on the baseline, it defeats the alternative too. No contrary execution evidence was supplied.

**6. Incorrect script count: concede Medium. Final grades: count Medium; line range Note. Confidence: 95%.** (D6, C-008)

`/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/src/superclaude/skills/sc-release-testing-protocol/SKILL.md:40` states that three scripts share the helpers. Plan lines 64-68 add another script that loads that library without updating the count. This becomes a false factual description, not merely a formatting defect. No named acceptance decision depends on that count, so it is Medium. The inaccurate `NOT_OUTPUT` line range remains a Note.

**7. Incomplete coverage extraction: confirm withdrawal. Final disposition: dropped as not real against the plan. Confidence: 99%.** (D7, C-007)

Plan lines 64 and 73 cover executable layout, lines 76 and 111 cover operation restrictions, and line 24 covers the protected-file boundary. Missing extraction records do not establish missing plan requirements. Do not carry the review-input weakness into the plan’s repair brief.

**8. Additional disproven claim: one narrow correction. Final grade: Note on the rebuttal, not a plan finding. Confidence: 99%.** (D8)

The assertion that only two locations build `PATH` is false. `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/tests/skills/test_release_testing_step_files.py:496` also builds it. That example retains the inherited search path, so it does not disprove the narrower claim that no existing test supplies the isolated folder without `timeout`.

## Updated assessment of Variant 1

Variant 1 contributes the important exact-text audit dependency and the install-test failure window. Its rebuttal correctly narrows the final-gate finding and improves both blocking subtypes. It still under-grades the prescribed missing-tool setup and overreaches when turning optional baseline housekeeping into a finding.

My recommendation is to merge the supported findings, keep the audit condition explicit, and drop the baseline-method and coverage-extraction findings.

## New evidence

The additional command-search setup at `test_release_testing_step_files.py:496` corrects an exhaustive claim in the rebuttal. It establishes no additional plan defect.

## Final proposed grade per diff point

S-001 Note; S-002 Note; C-001 Blocking (Decision), same-line condition; C-002 NOT REAL; C-003 Medium; C-004 Blocking (Decision); C-005 Blocking (Decision); C-006 Blocking (Decision), lint and synchronization escape; C-007 NOT REAL; C-008 count Medium, range Note; X-001 Blocking (Decision); X-002 Blocking (Decision).

No files were changed and no tests were run. The audit failure remains conditional on physical-line placement.


## Round 2.5: Invariant probe

Run by one fault-finder agent (fault-finder-r25, sonnet, not an advocate) after Round 2. Full output and the gate result are in `invariant-probe.md`. Result: 11 findings, HIGH 0, so no HIGH UNADDRESSED item blocks convergence; 4 MEDIUM UNADDRESSED items are logged as warnings (INV-002, INV-007 and INV-010 are folded into the evidence of MR-1, MR-4 and MR-3 of the merged review; INV-011 is carried as an observation).

## Scoring Matrix

Orchestrator reading of the two rounds (the orchestrator took no side; the winner is the variant whose reading matches where the advocates ended).

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|-----------|-----------------|
| S-001 | L1 | No winner (agreed: Note) | 90% | Both advocates: label vocabulary differs only; grades are taken from the rule, not from card labels. |
| S-002 | L1 | Variant 2 | 85% | Variant 2 plan lines are real; Variant 1 lines are +29 (its 215 is real 186); Variant 1's advocate conceded. Variant 2's F4 aims at an input record, not the plan. |
| C-001 | L3 | Variant 1 | 90% | Unique to Variant 1. Exact-text key of SKILL.md:44 confirmed by both advocates and by the probe; both ended Blocking (Decision), conditional on the sentence staying on the same physical line; Variant 2's advocate conceded. |
| C-002 | L2 | Variant 2 | 85% | Variant 1's advocate conceded the method is not a defect (owner brief per the caller, precedent .dev/issues/1385/progress.md:49); the cleanup step it then proposed is not required by the spec or by CLAUDE.md. |
| C-003 | L2 | Variant 1 | 95% | Unique to Variant 1; both advocates Medium; test asserts exactly four scripts at test_release_testing_e2e_install.py:827-832; no acceptance of Tasks 3-9 runs it. |
| C-004 | L2 | Unresolved | 50% | Same defect in both cards (dirname and cut missing). Variant 1's advocate: Medium (governing clause "the tools the script needs" is right, list is an example, fix changes no named check). Variant 2's advocate: Blocking (Decision). Split, no majority. |
| C-005 | L3 | Variant 2 | 95% | Unique to Variant 2. Plan 85 pins "the interim line, and no workflow run call yet"; Task 5 (97, 102, 105) removes the interim line and requires the whole file to pass without revising those tests. Both ended Blocking (Decision) after Variant 2's advocate conceded the subtype. |
| C-006 | L3 | Variant 2 | 95% | Unique to Variant 2. Plan 186 puts the base comparison as an alternative to all checks; both ended Blocking (Decision); only lint and verify-sync can escape (a new focused-test failure also fails the full suite). |
| C-007 | L2 | Variant 1 | 95% | Variant 2's advocate withdrew its own F4: the records are an input of the review, and the plan covers layout (64), operations (76, 111) and file boundary (24). |
| C-008 | L1 | Variant 1 | 90% | Unique to Variant 1. Variant 2's advocate conceded the count wording (SKILL.md:40) is Medium; the NOT_OUTPUT range is a Note (the spec itself says 81-93 at source.md:221). |
| X-001 | L2 | Unresolved | 50% | Same as C-004: grade split Medium versus Blocking (Decision). |
| X-002 | L3 | Variant 2 | 90% | Both read plan 186 literally in Round 2; Variant 1's reading (gate must pass in full) was its summary's assumption, not a defence of the text. |
| A-001 | L2 | Agreed (accept with qualification) | 85% | Plan defects may come from repository consumers the spec omits; they do not authorize edits outside the allowed set. |
| A-002 | L3 | Unresolved | 55% | Variant 1's advocate: literal reading holds for acceptance bullets, not for a parenthetical list under a correct governing clause; Variant 2's advocate: literal reading holds for both. |
| A-003 | L3 | Agreed (qualify) | 90% | Audit tests have no skip marks; the install test skips only without git, bash or jq (all present here); no run was observed. |

## Convergence Assessment
- Points resolved: 12 of 15 (agreed: S-001, S-002, C-001, C-002, C-003, C-005, C-006, C-007, C-008, X-002, A-001, A-003)
- Alignment: 80.0%
- Threshold: 80%
- Taxonomy coverage gate: L1 (S-001, S-002, C-008), L2 (C-002, C-003, C-004, C-007, X-001, A-001), L3 (C-001, C-005, C-006, X-002, A-002, A-003) all addressed
- Invariant probe gate: count(HIGH and UNADDRESSED) = 0, not blocked; 4 MEDIUM UNADDRESSED logged as warnings
- Status: CONVERGED (exactly at the threshold)
- Unresolved points: C-004, X-001 (grade of the Task 4 PATH list: Medium or Blocking (Decision)), A-002 (same split on how literally a parenthetical list is read). The orchestrator settled the grade by the rule, see merged-review.md MR-4 and merge-log.md.
