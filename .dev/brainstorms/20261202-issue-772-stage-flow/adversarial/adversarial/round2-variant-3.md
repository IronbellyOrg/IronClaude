# Round 2 — Variant 3 (haiku:backend), final advocate

## Final position

Use V1's merged design as the base, with the amendments below. V3 wins the distinction between a new watcher claim and a conditional instruction to an existing worker, not the original checker implementation. I concede the missing mechanism, loose test citations, missing Full Submit definition, stale command description and missing exact Plan text. I withdraw the mandatory watcher-test expansion and the demand for an unconditional extra check at governed adoption.

The remaining backend risks are substantive: checking and hashing different reads of a file, treating a blocked handoff as a harmless warning, accidentally validating the blocked-record path itself, deriving the expected stage from the same header being checked, and describing a re-arm as an assured launch.

All source facts cited below were read in this round. This is source inspection and a proposed requirements contract, not an observed test pass or live-claim result. All new verbs, flags and checker behavior below are proposals.

## 1. Replies to criticisms of V3

| Criticism | Final response |
|---|---|
| **No mechanism for a shared checker — C-003, X-002, C-011, C-013, U-011** | **Concede.** Naming several call sites did not establish one implementation or an authoritative boundary. Accept V1's proposed package module, pure `check_next_steps(text, stage, level)` function, maintained chain table, closed hyphenated reasons, and read-only `steps-check` CLI. The claim calls the CLI; package handoff code calls the pure function. Do not add an import from the standalone prompt script or another copy of the table. Accept claim-time coverage of None and kept prompts, but replace my governed-adoption demand with §2's conditional hash argument. |
| **Watcher test expansion exceeds the issue — C-001** | **Concede the mandatory scope, counter the suggestion that these failure cases lack value.** Existing tests already cover a repeated In review → Implement cycle, launch accounting and day-cap rollback: `/home/coder/workspaces/worktrees/IronClaude/issue-772/tests/issue_watch/test_cycle.py:5542-5588`. The existing parameterized test already covers claimed Research, Spec, Plan and Debug returning `already_dispatched`: `/home/coder/workspaces/worktrees/IronClaude/issue-772/tests/issue_watch/test_cycle.py:5752-5760`. Thus U-007 is useful as a retained pin, not necessarily a new duplicate Plan test. The None-before-rearm test also exists at `/home/coder/workspaces/worktrees/IronClaude/issue-772/tests/issue_watch/test_cycle.py:6029-6040`. Require no broad expansion while watcher behavior stays unchanged. |
| **Loose test citations — C-005 and V1 Round 1 weakness 8** | **Concede.** A file header is not test evidence. Replace that citation with the actual chain-equality test at `/home/coder/workspaces/worktrees/IronClaude/issue-772/tests/skills/test_issue_protocol.py:1365-1386`, the actual token-placement test at `.../tests/skills/test_issue_protocol.py:405-422`, and the actual level-wording test at `.../tests/skills/test_issue_protocol.py:1024-1039` (the latter two complete paths are repeated in §3(e)). Checker fixtures remain proposed tests; no existing fixture proves runtime validation of a generated claim. |
| **No Full Submit definition — C-004** | **Concede.** Add the definition in M5 below, including the regression gate and the commit/push/PR boundary. Do not put publication instructions in the plain Full launch block. |
| **Missed stale command text — C-008** | **Concede.** `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/commands/issue.md:49` still says the watcher always passes None. Actual prompt construction forwards `PIPELINE_ARGS[pipeline]` at `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/launch.py:139-142`. Accept the correction: “The issue watcher always passes an explicit `--pipeline` derived from the Project Pipeline value; an empty or `None` Pipeline maps to `none`.” |
| **No exact Plan-clash text — C-009, U-002** | **Concede.** Adopt the exact replacement in §4, rather than my former goal-only requirement. V1's original final clause also needs qualification: a Status move alone does not guarantee an Implement instruction. |
| **No per-claim fact table — S-002** | **Concede presentation weakness.** This response supplies dispositions and verified counterexamples per claim. The merge should retain V2's fact/root-cause table rather than replace it with V3 prose. |
| **Continuation stated without level qualification — A-003** | **Clarify, not a new level promise.** The contract's continuation clause names no level; it requires the recorded In review transition, a fresh eligibility read and an idle empty prompt. Its Never clause forbids resurrecting a dead worker: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:361-366`. Use these conditions, not an invented worktree/full restriction. Whether a None worker survives completion is still unobserved. |

## 2. Direct answer to V1: is a governed-adoption check redundant?

**Yes for a new handoff whose exact recorded bytes passed the checker; not merely because H2 has a hash comparison.** I withdraw the unconditional third invocation.

H2 compares stored input hashes with the claim's current files and explicitly limits those hashes to the claim copy. H6 separately compares the launch prompt with its worktree copy: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:337,341`. This is a check that the recorded bytes have not changed, not proof that a checker ever approved those bytes.

The merge must close a gap in the proposed implementation. Today `_input_entry` reads bytes and computes SHA-256 itself, and `handoff_create_command` calls it while building `inputs`: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_pipeline/cli.py:150-163,225-251`. If the new checker first reads valid file A and `_input_entry` then rereads changed, invalid file B, H2 can accept B's hash. Rechecking at adoption is not the smallest cure; bind the initial check and hash to one read.

**Exact additional requirement:**

> “For a checked ready handoff, read the next-steps bytes once. Decode and validate that snapshot, and calculate the stored SHA-256 from those same bytes. Do not reread the path to obtain the next-steps hash after validation. Refuse before publishing a ready record when validation fails. Retain H2's later comparison with disk.”

This supports removing the duplicate adoption check for that path. It does **not** claim validation of pre-existing ready records, callers omitting the opt-in flag, manual no-stage chains, the open-handoff Implement continuation, or the worktree's next-steps copy. None still needs an adoption-time check because its source path has no handoff/hash in the contract: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:330`. No schema migration or second validator is required by this proposal; state the coverage limit honestly.

## 3. Backend/operations test of M1–M5

### (a) M1 — one repair, then blocked handoff: AMEND

Accept the bounded repair, skipping Wave 7, the no-worktree blocked-record form, the warning remedy and the corrected Final output. Reject any implication that this restores automatic retry.

Three distinct outcomes must remain distinct:

1. A **written record with `outcome: blocked`** is durable and prevents another attempt until settlement. A record-creation result **`status: blocked`, reason `handoff-open`** writes no new record. These are not the same state. The distinction is explicit in `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_pipeline/handoff.py:413-443`.
2. An identical replay of the same handoff setup returns `already`; changing the setup under the same ID returns `handoff-id-collision` before the open-record check. This remains true even if that old record was settled: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_pipeline/handoff.py:392-435`. Handoff identity includes the claim start time: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_pipeline/handoff.py:113-118`.
3. A non-ready handed-off record may be moved directly to settled, but a ready one may not: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_pipeline/handoff.py:475-486`. The coordinator contract reserves the failed/blocked settlement decision to a person: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:337,347`.

Thus a second checker refusal is a deliberate hold requiring a person, not merely a warning followed by an ordinary re-run. That is safe against duplicate starts, at an explicit availability cost.

**Exact additions to M1:**

> “The one repair is allowed only before publishing this attempt's handoff and must not rewrite input files already bound to an existing handoff or being used by an existing worker. A second refusal skips worktree creation and dependent starts, never creates `continue.md`, and attempts the blocked no-worktree handoff. Interpret the actual creation result: print the new blocked-outcome message only for a record actually written, or an identical stored blocked record; report an existing open record or ID collision without claiming a new blocked record was written. Preserve the claim start time and setup for an identical retry. After a person settles a blocked record, a repaired ready claim is a new attempt with a new claim start time, not a rewrite of that record.”

The `continue.md` exclusion matters because the existing claim separately instructs an open-handoff Implement re-claim to write it: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/refs/claim.md:172`. Invalid input must not fall through that branch. The safety condition also means this issue should not silently redesign existing live-reclaim behavior; report the existing record rather than repair its evidence in place.

Retain M1's Final-output change and remedy. Today the `written` branch promises a coordinator start while the no-level exception covers only failed outcomes: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/refs/claim.md:183-188`. When Wave 7 was skipped, print no invented worktree path or tracked-files facts either.

### (b) M2 — explicit `--check-steps` versus inference: AMEND

V2 is right about the manual-claim ambiguity. The shared stage option defaults to `plan`: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_pipeline/cli.py:53-55`. The next-steps template adds the Stage/Level pair only with a stage claim: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/templates/next-steps.md:6`. A manual recommended chain must not be checked against an accidentally defaulted Plan row.

However, “runs only when the flag is given” must not also run on M1's blocked outcome: M1 intentionally omits the input paths. Today absent inputs are permitted only for non-ready records, via the empty-byte placeholder entry: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_pipeline/cli.py:150-155,217,249-251`.

**Exact replacement for M2's gate:**

> “Wave 8 passes the proposed `--check-steps` flag for every stage claim. `handoff-create` performs structural validation only when `--check-steps` is present **and** the outcome is `ready`. For that checked-ready path, the next-steps input must be present; absence is `next-steps-missing`, not permission to skip validation. Use the normalized effective level and the single validated/hashed snapshot of §2. Non-ready outcomes retain the existing optional-input behavior so a blocked record can be written. Without the flag, retain current manual-claim compatibility and document that this path is outside structural-check coverage.”

Accept the explicit flag over V1's inferred gate. Reject the stronger claim that an optional flag enforces validation on every possible package caller: a caller can omit it. Pin its presence in the stage-claim protocol and test the flagged API boundary. Do not market this as a security boundary or proof of Skill invocation.

### (c) M3 — split refusing reasons at None: AMEND

Accept the principle: a wrong chain in a file the None worker does not execute is not the same as a wrong header selecting its start. The contract reads the headers and builds the worker from its own live-Status table: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:330-331`; fixed command rows are in `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:35-45`.

But V1's proposal to take the expected stage from the file's own Stage line makes equality self-confirming. M3 omits an explicit stage operand. Also, a checker returning just one reason must not return an ignorable chain error before discovering a fatal duplicate/missing header.

**Exact replacement for the None adoption sentence:**

> “Before None adoption, use the fresh `claim-status` live Status to select the expected stage by the existing None Status-to-command table, and pass that stage and the literal level `none` to `steps-check`. If the live Status has no startable None row, start nothing under the existing rule. Validate existence and exactly one valid Stage and Level header before chain, fix or boundary checks; malformed or duplicate headers use the respective header-mismatch reason. Missing input or any header mismatch is reported and starts nothing. A chain, fix or boundary refusal after valid headers is reported but does not prevent the fixed-command None worker from starting. It does not authorize a person to run the invalid next-steps file.”

Wave 5 still validates the entire stage file against its explicit stage and resolved level and emits the warning at None. When it is invalid, amend the None Final output to report the invalid file instead of unconditionally saying to run its commands; that unconditional instruction currently exists at `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/refs/claim.md:187`.

The repair/start distinction is intentional: a valid fixed-command start can coexist with an invalid hand-run file. Without header-first ordering and an independent expected stage, reject M3.

### (d) M4 — relaunch line, clause by clause: AMEND

| M4 clause | Source verdict |
|---|---|
| In review starts nothing for an already claimed entry | Correct result, but the direct code reason is `already_dispatched`, not a new claim's project check. Every non-Implement observed Status takes that branch: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/cycle.py:1101-1112`. |
| An approver's move to Implement “from a Status the watcher saw” re-arms it | **Too broad.** The last observed source must be Backlog, Ready or In review, not any observed Status: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/predicates.py:337-355`. A newer own advance marker refuses before the mover check and re-arm: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/cycle.py:1035-1062`. |
| At None nothing is re-armed | Correct. The None gate raises before `_rearm`: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/cycle.py:1020-1025,1113-1114`. V2 J4 is right. |
| Research/Spec/Plan/Debug start no new worker and may continue a live idle session | Correct only with the recorded In review transition and fresh approval/assignment/label gates, not just liveness and an empty prompt: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:361-366`. |
| Ready/Backlog/In progress/Done start nothing | Correct in this existing-claim relaunch context, not a universal statement about initial eligibility. See the claimed-entry branch above and the contract's None table/continuation rules: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:331,364-365`. |

**Exact one-line replacement:**

> Relaunch: for this already claimed issue, In review and every Status other than Implement start no new watcher claim. At Implement, level none is skipped before re-arm; otherwise an approver's move can re-arm the claim only when the watcher's last observed Status was Backlog, Ready or In review and no newer coordinator advance marker blocks it; re-arm does not guarantee a worker start. After a person's recorded move out of In review to Research, Spec, Plan or Debug, the coordinator sends that stage's command into this existing session only after a fresh claim-status read confirms eligibility and the agent is live with an idle, empty prompt; a dead agent is not relaunched and a person decides. A move to Ready, Backlog, In progress or Done starts nothing for this claim.

Keep it on one physical line in the brief. Update the old textual pin at `/home/coder/workspaces/worktrees/IronClaude/issue-772/tests/issue_pipeline/test_brief.py:313-320` and contract pin at `/home/coder/workspaces/worktrees/IronClaude/issue-772/tests/skills/test_worker_contract.py:3992`, not the behavior to fit old wording.

### (e) M5 — Full sentence versus the cited tests: ACCEPT placement, AMEND definition

**M5 as written is compatible with the specifically cited assertions, by inspection.** It retains the exact literal required at `/home/coder/workspaces/worktrees/IronClaude/issue-772/tests/skills/test_issue_protocol.py:1026`. Leaving the launch template unchanged means it does not introduce publication tokens into forbidden blocks; those assertions are at `/home/coder/workspaces/worktrees/IronClaude/issue-772/tests/skills/test_issue_protocol.py:405-422`. This is not a claim that the suite ran or that every edited document would pass all tests.

V1's six-location insertion fails that placement rule if its Full Submit words go inside the plain Full block. V2's J1 and J2 are sound: keep publication tokens in the submit launch block, and keep the temporary A5 refusal out of the timeless identical definition. The current Full and Submit instructions are separate at `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:35-49`; A5's current coordinator refusal is at `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:338`.

M5 should still name the regression gate, one commit, no PR at plain Full, and command-owned stops. These distinguish authority levels, not optional detail.

**Exact replacement canonical sentence, outside the launch template:**

> `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line and leaves every change unstaged, with no pull request and without waiving command-owned safety stops; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges.

Accept a five-file identical-definition test, excluding the launch template, plus the chain-table equality test. This is a small explicit duplication guard, not a reason to force identical operational text into different authority blocks. Preserve A5 notices separately. The ready Final-output pin at `/home/coder/workspaces/worktrees/IronClaude/issue-772/tests/skills/test_issue_protocol.py:1034-1039` is independent; M1's blocked-result branch must not accidentally replace the ready branch it inspects.

## 4. Final disposition of V1's merged design and V2's rejections

- **ACCEPT:** the package pure function, maintained code table plus equality test, both Spec routes, closed hyphenated non-echoing reasons, read-only CLI, Wave 5 call after boundary generation for every stage claim, no-stage manual exception, and no prompt-script modification. This replaces V3's underspecified implementation.
- **AMEND:** ready-handoff validation to the same-byte rule in §2 and M2's explicit gate; failure handling to M1; None adoption to M3. Do not describe these conditional checks as universal enforcement.
- **AMEND:** the relaunch sentence to M4 above and the canonical Full definition to M5 above. Preserve ordinary command safety stops. Define Full Submit without implying the coordinator currently authorizes it.
- **ACCEPT:** keeping existing watcher behavior as the recommendation, not an owner ruling; no broader re-arm or ship-gate change. Retain existing relevant watcher tests, not mandatory broad expansion. Keep the operational and adoption-identity limitations as risks without expanding scope into a budget service or new retry identity scheme.
- **AMEND C-009 / U-002:** replace the generic wait paragraph's opening with **“For stages other than `plan` and `implement`, when the plan exists, print its path and the words `Waiting for approval`, then wait.”** Keep its remaining approval and post-approval restrictions. Replace the Plan exception with **“For the stage `plan`, the tasklist package is the last step: write `.dev/issues/<N>/result.md`, print no wait line and end your turn. Any later Implement instruction is handled only under the coordinator's Continuation of Implement rule.”** Keep the separate Implement exception. This removes both the generic instruction to wait for Plan and V1 R-W1's unqualified promise that a move continues the session.

The Plan change intentionally requires moving old wording pins at `/home/coder/workspaces/worktrees/IronClaude/issue-772/tests/skills/test_issue_orca_worktree.py:1294-1303` and `/home/coder/workspaces/worktrees/IronClaude/issue-772/tests/skills/test_worker_contract.py:4273-4278`. It need not change the plain Full prefix, submit ordering or publication-token rules checked at `/home/coder/workspaces/worktrees/IronClaude/issue-772/tests/skills/test_issue_orca_worktree.py:1177-1189`, `/home/coder/workspaces/worktrees/IronClaude/issue-772/tests/skills/test_launch_prompt_handoff.py:233-251`, and `/home/coder/workspaces/worktrees/IronClaude/issue-772/tests/skills/test_issue_protocol.py:405-422`. Do not claim the old Plan pins already pass this new requirement.

- **ACCEPT J1, J2, J4, J5:** no canonical publication sentence in the Full launch block; no A5 clause inside the identical definition; no claim that None re-arms; no inference of a stage claim from the default Plan option.
- **ACCEPT J3's objection, with M1 amended:** a bare “write blocked later” is incomplete. One repair is bounded recovery, not permission to edit durable evidence, settle records automatically, or bypass an open handoff.
- **REJECT:** my original unconditional governed-adoption recheck; fixture-only coverage of None; any guaranteed continuation/relaunch from a Status move alone; treating a record-creation refusal as a written blocked record.

One additional checker detail needs exact language before implementation: the existing boundary rule refers to the first implementation step but does not define `<K>` when there is no implementation step, although several stage rows have none. The relevant rule and rows are at `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/refs/claim.md:103-105`. Proposed amendment:

> “If the chain contains no `/sc:implement` or `/task` step, `Plan boundary` is after the final numbered step, including an allowed criteria append. Otherwise retain the existing first-implementation-step rule.”

Without a terminal-chain rule, the claimed passing fixtures for Research, Debug and single-stage planning are not fully specified.

## 5. Points still unresolved, with diff IDs

1. **A-001 / C-001:** the owner's answer on retaining full-level chains and Implement-only watcher re-arm. Existing behavior is evidence, not consent. My broad watcher-test requirement is withdrawn; retained existing pins are enough unless behavior changes.
2. **C-002 / U-010:** the owner's build-step decision. The zero/one/many locator rule already appears at `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/refs/claim.md:109-111`; whether to add dedicated tests for unchanged locator prose is optional scope, not a backend blocker.
3. **C-003 / X-002 / A-002:** acceptance of same-byte validation/hashing, explicit opt-in coverage limits and the terminal-chain boundary rule. Without them, “all adopted bytes passed the checker” is not established. Legacy, unflagged and manual no-stage paths remain documented gaps, not silently covered paths.
4. **C-013 / X-002:** acceptance of M1's durable human-settled hold after one repair and of the no-edit-existing-evidence restriction. No automatic settlement, replacement of an immutable record or retry loop is proposed. Repeated coordinator notices for an unsettled blocked record remain an existing reporting question, not a new-start permission.
5. **C-012 / A-002:** acceptance of M3's header-first, independent-live-stage check with chain-only errors nonblocking for the fixed-command None start. If the owner wants every invalid file to block even that start, choose fail-closed for all reasons explicitly.
6. **C-005 / A-003 / U-009:** None worker liveness after completion and a governed Implement re-arm after an earlier handoff settled remain unobserved. The issue-and-stage adoption key still prevents a universal “claim again” recovery promise: `/home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:341`. M4 deliberately promises neither resurrection nor a fresh worker start.
7. **C-009 / U-002:** acceptance of the exact Plan paragraph replacements above and the corresponding changed wording pins. Static inspection supports the unrelated Full/Submit block constraints, not a claim that the revised suite has passed.
8. **C-004 / C-007 / C-010:** acceptance of the five-file identical definition, amended M5 and keeping A5 outside it. I accept the limited brittleness instead of broadening a matrix test into a prose parser.
9. **C-014:** include operational limits as risks only. This round did not establish live worker-start behavior or transactional protection against concurrent external Status changes; no such guarantee belongs in the merged requirements.
10. **C-003 / stated assumption:** no real generated stage-claim file was examined in this round. The fixtures still need representative stage files, both Spec routes and the closed append exception before claiming real-file compatibility. No new live claim is authorized by this debate.

No tests, Git writes, GitHub calls, live worker probes or edits outside this requested report were performed. The remaining risk is confusing a proposed, narrowly covered validation path with already deployed end-to-end enforcement.
