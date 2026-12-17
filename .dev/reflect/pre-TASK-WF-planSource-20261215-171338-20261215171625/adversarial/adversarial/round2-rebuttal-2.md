# Round 2 rebuttal, variant-2 advocate (reviewer 2, qa persona)

Paths: "plan" is /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md and "spec" is source.md in the same folder. Code paths are under /home/coder/workspaces/worktrees/IronClaude/issue-1399/.

Verification note: this round I re-read plan lines 28-261, spec lines 60-104 and 340-358, src/superclaude/cli/asks/net.py:20-120, src/superclaude/cli/asks/policy.py:1-69, src/superclaude/cli/asks/relay.py:236-267, src/superclaude/cli/sweep/probes.py:476-495, src/superclaude/skills/sc-implement-protocol/SKILL.md:92-103, tests/engine/test_allowlist_asks.py:100-135, tests/engine/test_callsite_inventory.py:480-503, and the plan's grounding file artifacts/codegraph-grounding.md (lines 30 and 44). I tried to read `orca automations create --help` to settle the create-disabled question, but the launch guard blocks any Orca call in this session, so whether Orca has a create-disabled option is [UNVERIFIED]. Anything else I did not open is marked [UNVERIFIED].

## Response to criticisms

Criticisms from round1-advocate-1.md and round2-rebuttal-1.md, one by one.

1. Severity labels disagree inside my card (table says HIGH, MEDIUM, HIGH, MEDIUM; block says CRITICAL, MAJOR, MAJOR, MAJOR). CONCEDED. It is a real clarity defect. I also concede CRITICAL on F1 is too high: spec line 349 labels the same repair "Medium". What survives is that F1 is still blocking, for a reason that does not depend on the label: fixing it changes a named decision (remove, then create) and an acceptance check (plan line 203 accepts a lost job). MAJOR blocking is the right label.

2. F3 (first-seen record written before a corrupt state file is read) is overstated as blocking. CONCEDED. Three facts decide it:
   - Spec line 350 (repair F5) says the answer function is write-free except the first-seen record, and the waiting state is written by a separate step afterwards. The plan follows that (plan lines 73, 106, 115). So the plan did not depart from the spec. The tension is inside the spec (line 85 lists "state files" as unreadable input giving `unknown`, line 350 forbids the answer step from reading them).
   - The record written is correct (matched, identity-passing terminal), and the outcome fails closed: a corrupt state file makes the alert step raise the typed error of Task 1 (plan line 32), so no launch happens.
   - The fix is one stated sentence ("the first-seen record may already exist when the alert step reports `unknown`; that is accepted") plus one test. It changes no decision and no existing acceptance check. By the test I was given (blocking only if the fix changes a named decision, required behaviour, acceptance check, or is a safety risk), that is Medium.
   What I keep: the seam is real and nobody tests it. Task 6 (plan lines 106-115) never says what the alert step does with a corrupt state file or a failed write, and Task 7 says an unwritable state directory exits 3 with no answer (plan line 123). My F3 and variant-1's F6 are two views of that one gap.

3. Narrow coverage (four findings over sixteen tasks, no repo citations checked). CONCEDED. My notes list only the brief, plan, spec and matrix. Variant-1 read the code and says what it did not read; that is the better practice.

4. F4 audits the coverage matrix, not the plan, and contradicts itself (says two of four items are covered by the plan). CONCEDED as a plan finding. Its fact is right (variant-1 searched the matrix and found no rows for the migration repairs or the catalogue update), and it does explain why the two contradictions hid. It belongs in the card as a Note about the review process, not as a MAJOR finding with a plan citation.

5. Identity mismatch (the card calls itself GPT-5.5 against a haiku pin). PARTLY CONTESTED. It is a provenance flag for the orchestrator, and I do not defend it. But it says nothing about whether F1 and F2 are true, and both are checked against files: I verified them in round 1, variant-1's advocate re-verified them in round 2, and variant-1 independently reached the same two. Judge the findings on the files, not on who wrote them.

6. "44 of 48 spec units adherent" is unverifiable. CONCEDED. No per-unit evidence is in the card. Drop the number.

7. My F2 is less complete than variant-1's F1 (the plan says `install_net` should "report the existing job's `reuseSession` value" at line 194, while the `exists` dict stays unchanged at line 201). CONCEDED that variant-1 said more. Verified: net.py:88 returns only `{"status": "exists", "enabled": ...}`, and spec line 347 asks that the whole-dict assertions "be updated for the new key". It is the same contradiction seen from a second side, so the merged finding should carry both.

8. "Eleven findings dilute the two blockers" was variant-1's own concession target against me, not a criticism of me. No reply needed.

9. In round 2 variant-1 says my F1 is the best single finding and that the merge should take its re-enable text and my F3. Accepted for F1. For F3 I accept the inclusion but as Medium (point 2).

## Updated assessment

Variant-1 (reviewer 1) after its own round 2: it conceded F3's mechanism, the Task 16 claim, F9, and demoted F6 and F7. What is left of it is solid: F1 and F2 (the two blockers, correct), F4 (no outcome when Orca has no create-disabled option), F5 (Task 9 and 10 dependency text), F7, F8, F10, F11, plus the Task 10 policy contradiction that variant-1 found only in round 2. It is the better base card, by about 0.65 to 0.35, because of breadth, an honest read list, one severity vocabulary, and a good track record of conceding errors. Its card still carries three wrong or weak items that a merge must not copy: F3 (mechanism wrong), F5's "Task 16 inherits" (plan line 250 lists Task 8), and F9 (the quoted paths are `${HOME}/...` and `~/...`, not absolute). It also cites harness.py:618 for `--json`, which that line does not show.

Variant-2 (mine) adds two things variant-1 lacked in its card: the recovery path that recreates a job switched on (F1 extra), and the first-seen-write seam (F3, Medium). Everything else in my card duplicates variant-1 or is a process note.

## New evidence (not in round 1)

1. The re-enable path, restated with the exact code. After a failed recreate the plan says "the next `install-net` run defines the job again" (plan line 196, acceptance line 203). `install_net` creates a missing job with `create_args(workspace)` and no `enabled` argument (net.py:89), and the default argv ends with `--enabled` (net.py:52). Plan line 180 keeps that default. Spec line 183 says "the migration never switches a job on". Mitigation I owe the reader: plan line 194 puts `--migrate` behind the owner's go in chat and says first creation is also gated that way, so the re-enable is not silent. It is still outside the spec's rule, and the printed hand-run argv at plan line 196 does not say which `enabled` value it carries. A compliant fix needs one of: create or verify before removing (spec line 349), stop with the old job intact, or carry the old `enabled` value in the failure report and in the recovery path.

2. I verified variant-1's round 2 Task 10 finding and it is real. Plan line 165 says "Every Orca call goes through a checked runner built with `checked_runner` ... and its own `Policy` listing exactly the argv it uses", and acceptance line 173 says the command "issues only the Orca argv listed in its policy". But `bind_run(budget)` calls `_call(budget, "orchestration", "run-current")` (probes.py:482-485), which the sweep's own allowlist checks, and policy.py:21-24 says outright that `run-current` is not in the ask policies for that reason. `discover_project_run()` takes no runner and reads `orchestration run-list --json` through `read_runner` (relay.py:244-260). So two of the commands' Orca calls run under other policies, and the plan's sentence is false as written. I missed this; it is a Medium finding, not blocking, because an implementer can satisfy the test (an unlisted argv is refused) while documenting which calls the reused helpers make.

3. `/sc:implement` ignores `depends-on` and enumerates `## Task N` headings in document order (SKILL.md:96-100). That settles the Task 9 and Task 10 dependency point (C-005) as a real text defect with no effect in the executor the plan names.

4. The plan's own grounding file lists "which option creates one disabled" as an open lookup left to the implementer (codegraph-grounding.md line 44). So Task 11's missing-option gap is acknowledged as unknown by the plan's author, and Task 12 spells out a stop clause for the removal verb (plan line 194) that Task 11 does not have (plan line 180).

5. The harness-inventory check (tests/engine/test_callsite_inventory.py:498-502) accepts an admitted argv only when the admitted policy is `control` and the argv is exactly `("automations","list","--json")`. That makes variant-1's F3 worry a real trap only if the new removal template's id pattern accepts the literal `<arg>`. The existing create pattern `[^-].*` (policy.py:31) would; a strict id pattern would not. The plan already tells the implementer to use "a different argv shape or update that test's expectation" (plan line 196), and test_allowlist_asks.py:123 shows the refused shape the plan intends to keep refusing. So it is a risk hint, not a defect.

6. A consistency test I used for the blocking line, which also settles my own F3: a finding is blocking when its fix changes an acceptance check or a named decision that already exists in the plan. F1's fix rewrites plan lines 196 and 203. F2's fix rewrites plan lines 194 and 201. The other items need only a new sentence or a new test.

## Contested points

| Point | Superior variant | Confidence | Reason |
|---|---|---|---|
| C-003 (policy pin versus harness inventory test) | Variant-2 (did not raise it as a defect) | 0.70 | The "cannot be done as written" mechanism is wrong (`shape_ok` only lets an unknown word match any placeholder, callsites.py:190-197); plan line 196 already names the trap. At most a Note about the id pattern. |
| C-004 (Task 11 no outcome without a create-disabled option) | Variant-1 | 0.75 | Plan lines 180 and 186 have no stop clause, line 194 does for the sibling; grounding file line 44 lists it as open. Medium, not blocking: the fix is one clause, I could not check Orca's help [UNVERIFIED]. |
| C-005 (Task 9 lacks Task 8 dependency) | Variant-1 | 0.60 | Real at plan lines 150, 155, 163, 174; executor ignores the field (SKILL.md:100). Task 16 is not affected (plan line 250). Medium at most. |
| C-006 (unreadable versus unwritable state directory) | Merged with C-012; variant-2 slightly | 0.55 | The mode-000 case is closed by Task 4 line 73 and Task 6 line 106; what is left is the alert step's behaviour on a corrupt or unwritable state file, which my F3 states more concretely. |
| C-007 (handle-less terminal) | Variant-1 | 0.55 | Task 3 flags it (line 66) but Task 4 neither consumes the flag nor tests it (lines 77, 84); with a record the plan answers `wait`, spec line 72 says `unknown`. Both safe. Medium-low. |
| C-012 (first-seen write before a corrupt state-file read) | Variant-2 on existence, not on severity | 0.60 | Unpinned order at plan lines 73, 106, 115, 123 against spec line 85. Not blocking (point 2 above). |
| C-013 (coverage matrix has no rows for the migration repairs) | Variant-2 as a Note only | 0.55 | Accurate (variant-1 searched too) but about the review artifact, not the plan; it explains why the contradictions hid. No plan decision depends on it. |
| X-001 (is the write-before-read order blocking?) | Variant-1 (not blocking) | 0.65 | Plan follows spec repair F5 (spec line 350); outcome fails closed; fix is one rule plus one test. |
| A-003 (create before remove needs a verify or rename step) | Tie | 0.70 | Not load-bearing. Spec line 349 also allows "stop with the old job intact", and Task 12 already uses a stop pattern for the missing verb (plan line 194). Whether Orca allows two jobs with one name is [UNVERIFIED]; net.py:73-74 `find_net` returns the first match, which only suggests duplicates would confuse the installer. |

## Proposed blocking set

My honest view of what the merged card should contain, using the rule: blocking only if the fix changes a named decision, required behaviour, acceptance check or quoted number, or it is a safety or data-loss risk.

Blocking (two):

1. Task 12 recreates the job by remove-then-create and accepts a lost job on a failed create (plan lines 196, 203), against spec repair F4 (source.md:349: create or verify the new job before removal, or stop with the old job intact). The merged text should add the recovery path: the next `install-net` run builds the job through `create_args(workspace)` with the default `--enabled` (net.py:87-89, :52), which can turn on a job that was off, against source.md:183. Why blocking: the fix changes a named decision (the order) and an acceptance check (line 203). Label MAJOR, not CRITICAL.
2. Task 12 treats a listed job with no `reuseSession` key as `exists` and keeps the `exists` dict unchanged, with an acceptance check pinning that (plan lines 194, 201), against spec repair F2 (source.md:347: a missing `reuseSession` counts as not reused; update the whole-dict assertions for the new key). Include variant-1's extra point that the plan promises to "report" the value (line 194) but the `exists` reply cannot carry it (net.py:88). If Orca leaves `reuseSession` out when it is false, the plan's rule makes the migration miss exactly the old jobs it exists for [UNVERIFIED, real reply shape not read]. Why blocking: the fix changes a required behaviour and acceptance check (line 201).

Medium (real, not blocking), in this order:

3. Task 11 gives no outcome when `orca automations create` has no create-disabled option, though Task 11 line 186 and Task 12 line 202 need one (plan lines 180, 186, 194; grounding file line 44).
4. Task 10 says every Orca call goes through its own checked policy (plan lines 165, 173), but `bind_run` and `discover_project_run` call Orca under other policies (probes.py:482, relay.py:244, policy.py:21-24). This also covers variant-1's old F11 about how a fake Orca drives those two helpers.
5. State-file failure behaviour of the alert step is unstated and untested, which includes the first-seen record having been written before a corrupt state file is found, and the exit-3 versus `unknown` seam (plan lines 32, 73, 106, 115, 123).
6. Task 9 and Task 10 omit the Task 8 dependency their `--help` checks need (plan lines 150, 155, 163, 174); low impact because the executor walks tasks in order.
7. A handle-less terminal list: Task 3 flags it, Task 4 neither consumes the flag nor tests `unknown` for it (plan lines 66, 77, 84; spec line 72).

Notes (wording or process):

8. When adding the removal template, its id pattern must reject the literal `<arg>` that the harness helper substitutes; `[^-].*` would not (policy.py:31, test_sentinel_pins.py:94-100, test_callsite_inventory.py:498-502).
9. Task 5 says "the function" writes no file while Task 4 says it writes the first-seen record (plan lines 73, 92, 100); scope the Task 5 sentence to its own branch.
10. Task 14 compares failures "with a run on the branch point" and gives no method (plan line 229).
11. The coverage matrix has no rows for the migration repairs or the catalogue and routing updates, which explains why the two blockers passed the first coverage pass (process note, not a plan defect).

Dropped from the merged card: variant-1's F3 as written, F5's claim that Task 16 inherits the gap, F9, and my own "44 of 48" count. The reviewer-identity mismatch stays as a provenance flag on the card, not as a plan finding.

Not checked: whether Orca has a create-disabled option, whether two Orca automations may share a name, the real shape of an `automations list` reply (whether `reuseSession` is present when false), tests/cli/test_cli_registration.py, and the ccsession tab-record writer. Each is [UNVERIFIED].
