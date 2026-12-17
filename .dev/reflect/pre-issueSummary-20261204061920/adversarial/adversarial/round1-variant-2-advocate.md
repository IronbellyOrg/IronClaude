# Round 1 — Variant 2 advocate

I retain Variant 2's brief-only trust finding and its fallback finding, but narrow the latter to a failure the present code proves. I also accept several findings Variant 2 missed. A variant's silence is not evidence that it endorsed a particular design.

Grading follows the supplied rule, not the reviewers' HIGH/MEDIUM labels: Blocking requires an identified Decision, Missing deliverable, or Safety consequence; Medium requires a substantive defect without such a dependency; Note is form only. Each citation below was read directly in this review. No implementation, tests, Orca operations, or repository mutations were performed beyond this report.

## Grades and evidence

| DP id | Your grade | Real/not real | Evidence |
|---|---|---|---|
| DP-1 | **Blocking — Decision** | Real | Task 5 requires the exact accepted label, while Task 6 requires a different exact label for accepted observations without an end time: `/home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md:98-104,112-119`. The existing helper supplies neither dispatch time: `/home/coder/workspaces/worktrees/IronClaude/issue-954/tests/sweep/test_probes_allowlist.py:2540-2548`. |
| DP-2 | **Blocking — Decision** | Real, as an unresolved authorization prerequisite; not proof the executor will create an unauthorized Run | The live check requires a Run created after Tasks 1–9: `/home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md:167-175`. Project Run reuse and owner-only exceptions are explicit: `/home/coder/workspaces/worktrees/IronClaude/issue-954/src/superclaude/core/WORKER-CONTRACT.md:93-103`. |
| DP-3 | **Blocking — Decision** | Real for a removed worktree inside an allowed root; the separate missing-Orca-path case remains conditional | Activation is limited to `WORKTREE_GONE_REASON`, despite acceptance promising recovery with a valid copy and the worktree gone: `/home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md:94-101`. An absent candidate inside an allowed root receives `absent`, bypassing `_outside_reason`, and is skipped: `/home/coder/workspaces/worktrees/IronClaude/issue-954/src/superclaude/cli/sweep/probes.py:2004-2012,2026-2041`. |
| DP-4 | **Blocking — Decision** | Real | The required check is “source path not named in the brief,” implemented through all `_contract_candidates(obs)`: `/home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md:96,98`. That helper scans both `task_spec_text` and `body_text`: `/home/coder/workspaces/worktrees/IronClaude/issue-954/src/superclaude/cli/sweep/probes.py:1251-1266`. |
| DP-5 | **Blocking — Decision** | Real under the stated literal acceptance check | Several enumerated cases share a mandated reason, but acceptance demands each refusal above have its own distinct reason: `/home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md:96-102`. |
| DP-6 | **Blocking — Decision** | Real for supported relative-path/report-folder briefs | The writer refuses relative paths and requires the contract filename, while the coordinator command demands the path exactly as the brief names it: `/home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md:50-52,155`. Relative folders and relative contract filenames are supported input forms: `/home/coder/workspaces/worktrees/IronClaude/issue-954/src/superclaude/cli/sweep/models.py:42-55,75-91`. |
| DP-7 | **Blocking — Decision** | Real | The plan preserves guard-refused completion but also requires a later conflict override without an exception, and requires a blocked-copy/guard case to finish: `/home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md:24,127-134`. Guard completion and later overrides occupy different stages: `/home/coder/workspaces/worktrees/IronClaude/issue-954/src/superclaude/cli/sweep/classify.py:359-378,446-479`. |
| DP-8 | **No finding** | Not real as a demonstrated incompatibility; useful test-setup caution | The writer uses current UTC, but neither writer round-trip nor accepted-copy integration instructions mandate a conflicting fixed dispatch window: `/home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md:52,98,112,142`. The fixed clock is a fixture, not a prohibition on patching the writer clock: `/home/coder/workspaces/worktrees/IronClaude/issue-954/tests/sweep/conftest.py:169-172`. Existing canned worker observations do not even supply dispatch times: `/home/coder/workspaces/worktrees/IronClaude/issue-954/tests/sweep/test_readonly.py:113-142`. |
| DP-9 | **No finding** | Not real as a circular dependency | Task 6 explicitly stops for the owner when evidence is absent, exactly as the source requires: `/home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md:110,117`; `/home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/source.md:36`. Task 10's later measurement validates the chosen value rather than necessarily supplying its first value: `/home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md:169-176`. |
| DP-10 | **Note** | Real wording/list omissions; no demonstrated substantive failure | Mapping wording: `/home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md:35` and `/home/coder/workspaces/worktrees/IronClaude/issue-954/src/superclaude/cli/sweep/probes.py:824-836`. Artifact edit-list omission and explicit artifact permission: the same plan at `23,26,117,174`. Missing dependent: that plan at `159-163` and `/home/coder/workspaces/worktrees/IronClaude/issue-954/tests/skills/test_run_use_procedure.py:15-18`. |
| NEW-1 | **Blocking — Safety** | Real plan-level omission, missed by all three variants | Writer destination handling is specified without containment/symlink checks, and the removal gate checks the dispatch folder itself but not containment through its ancestors: `/home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md:50-54,65-70`. The reused root validator checks the checkout, not its destination descendants: `/home/coder/workspaces/worktrees/IronClaude/issue-954/src/superclaude/cli/sweep/commands.py:91-102`. The sweep alone later checks destination containment: the plan at `96`. |

## Steelman and response, point by point

### DP-1 — accepted-copy labels

**Steelman of V1/V3:** They identify a concrete incompatibility, not a preference about wording: the same accepted observation must satisfy two different exact labels, and both tasks require the same test file to pass. The existing no-time helper makes the collision likely in the first implementation.

**Response:** Accept their finding; Variant 2's statement that Task 6 is intentional does not answer it. “Helper style” need not mean reusing that helper unchanged, so the helper alone is not proof that every implementation fails. The stronger proof is Task 5's unconditional accepted-label criterion versus Task 6's explicit exceptions. Qualify the earlier acceptance/test expectations for the later window cases, while keeping a full-window case for the base label. That changes a named acceptance check, hence Blocking (Decision), not a form-only Note. Evidence is in the DP-1 row.

### DP-2 — a newly created Run

**Steelman of V3:** A successful live check on a newly created Run is an explicit deliverable. On this project, creating another Run is a restricted owner decision with prerequisites, not ordinary test setup. No task obtains that exception, so the advertised live path is not ready to execute as written.

**Response:** Accept the prerequisite gap, but reject the stronger suggestion that Task 10 commands an unauthorized rollover. It expressly permits only authorized operations and stopping blocked. The correction must retain that safety stop and explicitly obtain the required owner decision and prerequisites, or seek approval to change the “new Run” requirement. Either route touches a named authorization decision or required live-check behavior. Grade Blocking (Decision), not an allegation of an actual safety breach. A blocked report must not be presented as a successful recovery demonstration. Evidence is in the DP-2 row.

### DP-3 — activation only on the worktree-gone reason

**Steelman of V1/V3:** Ordinary Orca child worktrees live outside the Coordinator checkout; `_outside_reason` already identifies their disappearance. If Orca retains their path, the intended production case works. Nobody has established that Orca drops that path after removal, and the live check deliberately catches that uncertainty, so an inferred integration risk deserves at most Medium.

**Response:** That is a fair treatment of the missing-Orca-path hypothesis, but not of the whole finding. The current code proves a separate case without knowing Orca's removal behavior: put a removed worker worktree beneath an allowed root and retain its known path. Its missing contract receives `absent`, not `WORKTREE_GONE_REASON`; a valid kept copy is never considered. The plan neither limits its recovery acceptance to out-of-root worktrees nor excludes this layout. Reconciling activation with Task 5's recovery criterion changes required fallback behavior, so Blocking (Decision) is warranted. Do not claim that Orca actually drops its path; that part remains unverified. Evidence is in the DP-3 row.

### DP-4 — worker body treated as brief authority

**Steelman of the alternative implied by V1/V3's omission:** Reusing `_contract_candidates` preserves existing path parsing, including quoted paths, relative paths and report folders. Other independent checks still tie the receipt to an Orca dispatch and Run, hash the bytes, compare status and constrain the window. A worker-body path is not automatically a forged contract.

**Response:** Those checks do not establish that the coordinator's brief authorized the source path. The proposed predicate explicitly scans worker output as well. A path supplied only by `body_text` can satisfy membership while violating the promised brief-only check. Keep the existing helper for original discovery if needed, but use brief-only candidates for this authority check and test a path present only in the worker body. This changes a named trust decision, so retain V2's Blocking (Decision). No claim of an observed exploit is necessary. Evidence is in the DP-4 row.

### DP-5 — distinct refusal reasons

**Steelman of V3's Medium position:** Invalid YAML, a non-mapping and a missing status are all legitimately the same failed usability check. A previous dispatch's copy with the wrong id is the same identity mismatch as any other wrong id. Grouping them is reasonable product behavior, with no difference in safe rejection.

**Response:** Agree about the sensible grouping, but not the grade under this review's rule. The plan lists those as separate refusal cases and explicitly requires each to have its own distinct reason. An executor following the reason table cannot also satisfy that literal check. The minimal repair is to say “distinct per failed validation category” and let equivalent cases share a reason, rather than inventing unnecessary messages. That repairs a named acceptance check, which this rubric explicitly makes Blocking (Decision). Without that exact acceptance sentence, this would be a Note, not a safety issue. Evidence is in the DP-5 row.

### DP-6 — exact spelling versus absolute file input

**Steelman of V1/V3's Medium position:** The goal is to preserve the brief's path identity, not to feed a directory into a file option. A competent coordinator can expand a report folder to its contract filename or resolve a relative brief path against the worktree. This looks like a local documentation clarification rather than a redesign.

**Response:** The intended expansion is reasonable but is not what the installed rule says: “exactly as the brief names it” forbids the transformation that the writer requires for supported relative inputs. Following that command literally fails before the keep/removal workflow can proceed. Specify the normalization explicitly: derive the absolute contract filename from the brief using the worker worktree, retaining non-resolved spelling and never taking it from worker-claimed `reportPath`. This repairs required coordinator command behavior, so under the supplied rubric the grade is Blocking (Decision), not merely Medium. The ambiguity also exists in source M13; the plan should flag that reconciliation rather than silently assert full compliance. Evidence is in the DP-6 row.

### DP-7 — guard completion versus conflict override

**Steelman of V1's Medium position:** The rules are individually clear: preserve the old guard branch, and apply stricter conflict handling to kept contracts. A test with an agreeing Orca outcome can prove the unchanged guard branch. An executor might naturally infer which rule should win in a disagreement.

**Response:** Inferring priority is precisely the missing decision. For a settled successful Orca outcome, a blocked kept copy and a guard-refused first line, the preserved branch returns finished, while the new post-rule conflict instruction forces unknown. Task 7 also explicitly requires the blocked-copy/guard case to be finished without restricting its outcome. Preserving the branch's code is not enough if later code reverses its result. State the intended priority and test that disagreement. Because the unchanged guard behavior is a named constraint and a required test, grade Blocking (Decision). Evidence is in the DP-7 row.

### DP-8 — real writer clock versus fixed sweep clock

**Steelman of V3:** Reusing the real writer with an old fixed dispatch window will reject a newly stamped receipt. It is easy to accidentally write tests that pass before Task 6 and fail afterwards, especially when a canned worker contains old timestamps.

**Response:** Useful warning, but not a proved plan defect. The proposed tests do not require their writer clock to remain unpatched or their dispatch window to use incompatible fixture dates. The fixed-clock fixture does not impose either constraint. A test can patch the writer clock to the scenario time before taking the snapshot; alternatively, a no-end-time scenario legitimately takes the skip path. Test setup does not require a new public clock option or a change to product behavior. Reject DP-8 as a finding unless a mandatory incompatible setup is identified. DP-1's unconditional label conflict remains independently real. Evidence is in the DP-8 row.

### DP-9 — slack evidence before the live check

**Steelman of V3:** The only measurement-producing task is Task 10, and it depends on Task 6. With no earlier evidence supplied, the measurement route cannot bootstrap the first slack value, so the apparent two-route choice usually reduces to asking the owner.

**Response:** That observation is accurate but is the specified fallback, not a dependency defect. Source B1 expressly requires stopping and asking the owner when no recorded admit time exists. Task 6 permits already recorded coordinator evidence; it does not require that evidence to originate in Task 10. The owner answer supplies the initial value when evidence is absent; Task 10 subsequently checks it and stops on disagreement. No task waits for its own future result. Reject the circular-dependency finding and preserve the intentional owner gate. Evidence is in the DP-9 row.

### DP-10 — wording and incomplete lists

**Steelman of V1/V3:** A precise plan should not pretend `_yaml_top` exposes the original document type, prohibit an artifact directory it later requires, or present an incomplete list of file readers. These are worthwhile corrections because they remove avoidable executor uncertainty.

**Response:** Accept all three as Notes, with limits. `_yaml_top` always returns a mapping, but the nonempty-string check still correctly rejects malformed input. The artifact exclusion is a general edit-list omission beside an explicit artifact permission, not an absent deliverable. The omitted test reader warrants a fuller dependent list, but no affected assertion has been shown to fail. None needs a new product decision or acceptance behavior. Evidence is in the DP-10 row.

## Additional defect missed by all three variants

### NEW-1 — destination ancestors can redirect writes outside the checkout

The strongest defense is that the writer validates its checkout root, uses safe dispatch ids, creates private directories and replaces files atomically; the later check rejects a symlinked dispatch folder, and the sweep checks containment.

Those controls cover different points in the path. Consider an existing symlink at the storage parent `.dev/run-contracts` leading outside the validated checkout, with a fresh dispatch name. Task 2 says to create the dispatch directory and write the two files, but never requires checking the storage ancestors or resolved destination containment first. Atomic replacement does not prevent following a parent directory symlink. The resulting dispatch directory can itself be a real directory, so Task 3's leaf-folder symlink test does not detect the escape. Its hashes and original-source check can all pass.

Task 9 then permits removal after that gate. Task 5 later rejects the kept folder because its resolved location is outside the root. Thus a literal implementation can write outside its intended storage boundary and authorize source removal while its kept copy is unusable to the sweep. This is a **Blocking (Safety)** plan omission, not a claim about code that has already been implemented.

Require containment and directory-safety validation before any writer mutation, including storage ancestors, and apply the corresponding containment check in the removal gate. Add an ancestor-symlink case proving refusal with no outside writes and no successful removal gate. This does not require redesigning the feature or adding a command option. Evidence is in the NEW-1 row.

## Recommendation and review limits

Reconcile the named acceptance/behavior conflicts and add the destination-boundary checks before execution. Keep the intentional owner slack gate; do not create a new Run merely to satisfy a test.

Skipped: no implementation was changed or executed, and actual Orca metadata after removal was not verified. The principal remaining runtime uncertainty is whether the authorized live scenario retains the metadata needed for recovery.
