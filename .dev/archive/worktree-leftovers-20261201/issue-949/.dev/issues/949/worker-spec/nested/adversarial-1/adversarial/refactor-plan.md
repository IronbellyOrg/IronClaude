# Refactoring Plan: Merge into Base (Variant C)

## Overview

- Base: Variant C (selected in `base-selection.md`: final score 0.8387, debate tiebreaker 13 points won against 7 for Variant B).
- Incorporating strengths from: Variant A and Variant B.
- Planned changes: 21. By origin: 9 from Variant A (Changes 2, 5, 6, 8, 9, 10, 11, 18, 20); 6 from Variant B (Changes 1, 7, 12, 13, 19, 21); 2 mandatory sections (Change 15 invariants, Change 17 owner decisions; Change 17 also carries B7 and B8 of `base-selection.md`); 4 other (Changes 3, 4, 14 fix base weaknesses that no variant fixes or that need only a style change, and Change 16 carries over the shared-assumption outcomes).
- Overall risk: Medium. Most changes are additive. Two restructures (Change 8, one handoff file; Change 9, one-line requirements) touch most of the base text. Part of the merged text depends on an unsettled owner decision (OD-1, whether an initial agent exists), so that text is marked provisional.
- Output: a requirements specification for issue 949. A later design step consumes it. It states what must be true, not how the code does it. Where a variant gave mechanism (the `retire` verb, the `--role` flag, the `handoff.py` module), the merged document keeps it as a proposed contract and says so.

### Structure of the merged document (sections in order)

| # | Section | Origin | Notes |
|---|---------|--------|-------|
| 0 | Header: title, status line "a proposed contract, not a description of implemented behavior", provenance comments | Base | Provenance tags per Section 6 of the artifact template |
| 1 | Root cause and what the issue gets wrong | Variant B (Change 1) | New opening |
| 2 | Scope, non-goals and constraints | Base "Scope and Grounding" + Variant A non-goals (Change 2) + owner-rule constraints (Change 3) | Keeps the base's source-grounded statement of the dedup gap |
| 3 | Terms | Merge-authored (Change 4) | Defines IR-4, L2, Dispatch, OB-H1, WC-13, adoption row |
| 4 | Roles and end-to-end sequence | Variant A, rewritten to the base's states (Changes 5, 6) | Steps that exist only because of an initial agent are tagged "applies if OD-1 = keep" |
| 5 | Notification channel and handoff document | Variant B comparison (Change 7) + Variant A single versioned file with base integrity fields (Change 8) | |
| 6 | Functional requirements | Base FR-1 to FR-8 content, split to one testable line each (Change 9), plus Changes 10 to 14 | Numbered FR-n.m; grouped by the base's eight topics |
| 7 | Invariants that the design must satisfy | Mandatory (Change 15) + assumption carry-over (Change 16) | Tags INV-nnn on each item |
| 8 | Open decisions for the owner | Mandatory (Change 17) | States that the merge settles none of them |
| 9 | Acceptance criteria and tests | Variant A labelled ACs on the base's criteria (Change 18) + Variant B tests (Change 19) | AC-1 reworded for INV-013 |
| 10 | Files to change | Base list, marked "applies if OD-1 = keep" | The smaller list from Variant B is shown under OD-1 |
| 11 | Open risks and not verifiable statically | Variant A risks with probability, impact, mitigation (Change 20) + Variant B list (Change 21) | |

Heading hierarchy: H1 title, H2 per section above, H3 for FR groups and decisions. Every H2 and every FR carries a numbered label so that cross-references (for example "see FR-5.2", "see INV-003") resolve. This answers the base's weaknesses Structure 3 and Structure 4.

## Planned Changes

Changes are listed in the order of their target section in the merged document.

### Change 1: Root-cause opening and corrections of the issue's premises (from Variant B)
- **Source**: Variant B, Section 1 (1.1 "Why a second owner exists", 1.2 "What the issue gets wrong").
- **Target**: Merged Section 1, new (insert before the base's "Scope and Grounding").
- **Rationale**: S-002 won by B at 95 (unanimous, round 2: A 80, B 85, C 90). C-014 won by B at 99 (A conceded; round 2 confidence A 85, B 90, C 95). U-006 and U-007 rated High. Base-selection item B1.
- **Integration point**: Insert B's three findings as a short numbered list: the watcher launches the claim agent itself and sends no coordinator message (`launch.py:121-166`); the Pipeline value is not always `none` (`launch.py:135-142`); Wave 8 is "split by level, not by actor". Drop B's "Decision: no initial agent" paragraph from this section (it moves to OD-1 as an option). The base's sentence on the dedup gap stays in Section 2.
- **Risk**: Low. Additive; B's claims match the lines the probe read.

### Change 2: Non-goals list (from Variant A)
- **Source**: Variant A, Section 2 "Non-goals".
- **Target**: Merged Section 2, replaces the base's one-sentence "Preserve `none` and `full --submit`" (replace and extend).
- **Rationale**: S-009 won by A at 99 (C conceded). Base-selection item A4.
- **Integration point**: Keep `none` unchanged, watcher launch, `PROMPT_PATTERN` and `GOVERNED_LEVELS_ALLOWED` unchanged (these back A-005, ACCEPT at 70). For `full --submit`, keep the base's preserve position but add the pointer "decision pending, see OD-3"; do not copy A's rationale as settled.
- **Risk**: Low. The `full --submit` line must not read as a decision (see Change 17).

### Change 3: Owner-rule constraints (no variant source)
- **Source**: None. Seed brief constraints K3 and K4 as scored in `base-selection.md`. Variant C meets K3 (installed paths) but not K4; A and B meet neither.
- **Target**: Merged Section 2, new subsection "Constraints" (insert); keeps the base's closing installed-path paragraph (U-018) here.
- **Rationale**: Base-selection Completeness 1 final verdict NOT MET for C: "no rule on approvals only through chat or dashboard and no Orca link-flag ban". Requirement coverage 15/16; the missing item is K4.
- **Integration point**: State as requirements: approvals only through chat or a dashboard response; no worker pushes, opens a PR or comments; worktrees only through Orca at its default location; no Orca link flags for this repo; edit `src/`, then sync, never stage `.claude/` mirrors.
- **Risk**: Low. The text restates owner rules already in the repository instructions. The merge must not invent new rules.

### Change 4: Terms (no variant source)
- **Source**: None. All three variants fail Clarity 4 ("terms defined on first use": IR-4, L2, OB-H1, WC-13, WC-16, W-01, Dispatch).
- **Target**: Merged Section 3, new (insert).
- **Rationale**: Base-selection Clarity 4 NOT MET for A, B and C. The consumer is a design step that has not read the debate.
- **Integration point**: One line per term, each defined from the file the variants cite (`WORKER-CONTRACT.md`, `refs/claim.md`, `orca_worktree.py`). Terms: IR-4 preflight, L2 hook install, launch-level guard, OB-H1 observations, WC-13, adoption row, Dispatch, nonce, governed path.
- **Risk**: Low. If a definition cannot be sourced, mark it "to confirm" rather than guess.

### Change 5: Roles table and end-to-end sequence (from Variant A)
- **Source**: Variant A, Section 3 "Roles" and Section 4 "End-to-end sequence" (nine steps).
- **Target**: Merged Section 4, new (insert); the base has no equivalent.
- **Rationale**: S-001 and S-005 won by A at 99 (round 2: all three named A; B conceded). U-003 rated Medium. Base-selection item A1. The base carries actors only inside state names, which is its Structure weakness.
- **Integration point**: Rewrite step wording to the base's states (claimed, worktree-ready, handed-off, coordinator-agent-started, cleaned-up). Add a column "state after this step". Add the base's coordinator availability check (C-011, won by C at 62) as a step before the initial agent starts, not as a note. Steps 3, 4 and 6 (initial agent, retire) are tagged "applies if OD-1 = keep". Remove A's claim that a failed launch lets the claim re-run (see Changes NOT Being Made).
- **Risk**: Medium. The sequence is the first thing the design step reads. If OD-1 resolves to "drop", steps 3, 4 and the initial row of the table are deleted and the document stays coherent only if the tags are exact.

### Change 6: Concrete start command and brief contract (from Variant A)
- **Source**: Variant A, Section 4 step 7 and FR-5 (`brief.build` with `level`, `launch` row, stage `implement`, required `nonce`; level `none` byte-identical).
- **Target**: Merged Section 6 group FR-6/FR-7 (replaces the base's "Extend the brief builder with validated level-aware stage rows" sentence); step mirrored in Section 4.
- **Rationale**: C-002 won by A at 80 (round 2: A 65, B 55 for B, C 75 for A; C conceded). X-003 won by A at 80. C-012 won by A at 75 and X-008 at 72 (round 2: C 85 for A on both). Base-selection item A6.
- **Integration point**: Requirement text: the coordinator reserves through `adopt-create`, publishes the execution nonce once through `pending`, writes the nonce and start intent into the handoff, builds the brief with `level`, `launch` row, `implement` stage and that nonce, then starts the worker with `worker-start` on the exact worktree. Keep the base rule that `pending` is not idempotent, so a retry reuses the saved intent (C-007, won by C at 90). State that level `none` output stays byte-identical (A-006, ACCEPT at 90).
- **Risk**: Medium. This path depends on the launch-level guard accepting a coordinator-started governed agent (INV-006, UNADDRESSED, HIGH). The risk is carried into Section 7 and Section 11, not hidden here.

### Change 7: Channel comparison for the notification (from Variant B)
- **Source**: Variant B, Section 4 (Orca message, file in the issue folder, watcher store entry, each with for and against).
- **Target**: Merged Section 5, new first subsection "Channel choice" (insert); the base's FR-3 text follows it.
- **Rationale**: S-008 won by B at 99 (C conceded). C-004 won by B at 90 (unanimous). U-008 rated Medium. Base-selection item B2.
- **Integration point**: Keep B's for/against, including "the claim agent has no known coordinator address" (`launch.py:121-166`) and "a stale file must be ignored once `worktree.json` holds a `launch` entry". Conclusion matches the base: the file is the notification, messages only speed up discovery.
- **Risk**: Low. No conflict: all three chose the file.

### Change 8: One versioned handoff file with the base's integrity rules (from Variant A, merged with base)
- **Source**: Variant A, Section 5 (`handoff.json`, `sc-handoff/v1`, reader refuses unknown versions, no backward state move); keeps base FR-2, FR-3, FR-4 integrity fields.
- **Target**: Merged Section 5, replaces the base's two-file split (`handoff.json` plus `coordinator-handoff.json`) (restructure).
- **Rationale**: C-003 won by A at 99 (unanimous in round 2; C conceded the split, "prefer A's smaller schema"). Base-selection item A8, with the instruction "keep C's integrity fields inside it (U-002)". C-008, U-012 and U-013 won by C (99) and are preserved.
- **Integration point**: One file with two parts. Setup part: immutable once published (identities, SHA-256 `inputs`, `preflight`, `outcome`). Progress part: mutable under the `revision` check (`state`, `claim`, `initial`, `execution`, `cleanup`, `error_code`). Keep `schema`/`sc-handoff/v1` with unknown-version refusal, deterministic `handoff_id`, issue lock across claim checkouts, `conflict` on a stale `revision`, temp file plus fsync of file and directory, mode 0600. Add the exclusive-create rule A raised in round 2: the first write uses exclusive create on the final name (see INV-003).
- **Risk**: Medium. The base's immutability rule and a mutable progress part now share a file; the field partition must be exact or an updater could overwrite setup evidence. C's own round 2 says FR-4's non-atomic recovery is "not a complete recovery algorithm"; the merge keeps that as a named open risk (Change 20), not a closed point.

### Change 9: One-line requirements, numbered sections, labelled cross-references (from Variant A)
- **Source**: Variant A, Section 9 (nine one-line FRs) and its numbered-section layout.
- **Target**: Merged Section 6, restructures the base's eight paragraph-sized FRs.
- **Rationale**: S-003 won by A at 99 (unanimous; C conceded "split C's paragraphs into independently testable obligations"). Structure 3 and Structure 4 NOT MET for C. Base-selection item A2.
- **Integration point**: Keep the base's eight topics as groups FR-1 to FR-8 (roles, handoff record, notification, atomicity, transitions, adoption and launch binding, execution semantics, failure and cleanup). Within each, one requirement per line labelled FR-n.m. Do not drop any rule: a pre-merge check lists each base clause and the FR-n.m that carries it. Cross-references use these labels.
- **Risk**: Medium. Splitting can drop a clause or break a conditional ("only when X and Y"). Mitigation: the clause check above; the merge log reports unmatched clauses.

### Change 10: `--role {setup,work}` seam on `cmd_launch` (from Variant A)
- **Source**: Variant A, FR-2 and FR-3.
- **Target**: Merged Section 6 group FR-6 (replaces the base's "setup launch must not occupy the execution launch entry" prose, keeping its meaning).
- **Rationale**: C-013 won by A at 70 (C moved to A and conceded; B dissents). Base-selection item A7.
- **Integration point**: Requirement: `cmd_launch` accepts one `--role` argument, default `work`; with `setup` it renders the setup block of `launch-prompt.md` and publishes the nonce at level `worktree`. Keep the base's separation: the setup identity is kept apart from the execution `launch` entry, and legacy entries block automatic conversion (U-017). Drop A's "removes the file on a failed launch" (the unsafe path, X-005).
- **Risk**: Medium. Needed only if OD-1 = keep. Tag "applies if OD-1 = keep".

### Change 11: `retire` rules, without automated session release (from Variant A, constrained by base)
- **Source**: Variant A, Section 6 and FR-6: closes only recorded handles, idempotent (`already_retired`); `retire` must finish before the execution nonce is published.
- **Target**: Merged Section 6 group FR-8, merged into the base's cleanup requirements (append).
- **Rationale**: U-001 rated High. Base-selection item A9 ("without A's automated session-record release", because C-006 won by C at 89 and X-007 at 99). A's round 2: "retire should return cleanup-blocked until the owner rules".
- **Integration point**: Requirements: cleanup acts only on identities recorded in the handoff; a second run reports `already_retired` and changes nothing; no execution nonce is published until cleanup has finished or been recorded as `cleanup-blocked` (the choice between them is OD-2); releasing a dead session's record stays a person's step. Drop A's fallback "resolve the handle from `operation_id`" (unverified, R-2; part of contradiction A-1).
- **Risk**: Medium. "Cleanup finishes first" and "`cleanup-blocked` is the usual outcome" pull in opposite directions (INV-009). The merge records the tension under OD-2 and does not resolve it.

### Change 12: Enforcement-absent and launch-failed handling (from Variant B)
- **Source**: Variant B, FR-5.
- **Target**: Merged Section 6 group FR-6 (append).
- **Rationale**: U-010 rated Medium. Base-selection item B4. It is the testable fail-closed behavior needed for INV-006.
- **Integration point**: Requirement: a `W-ENFORCEMENT-ABSENT` or `W-LAUNCH-FAILED` result leaves the handoff unchanged and the coordinator reports to the person; no one starts an agent by hand, because a hand-started agent is ungoverned (`claim.md:134`).
- **Risk**: Low. Needs one test (Change 19); see INV-006 for the limit of what the text can enforce.

### Change 13: Who writes `continue.md` for a re-armed Implement claim (from Variant B)
- **Source**: Variant B, FR-7.
- **Target**: Merged Section 6 group FR-7 (append).
- **Rationale**: C-016 won by B at 60 (B and C pick B; A dissents). Base-selection item B5. INV-012 (ADDRESSED) notes the coordinator needs the work agent's terminal handle.
- **Integration point**: Requirement: for a re-armed Implement claim, the coordinator writes `continue.md` into the worktree copy only (`claim.md:139`) and reaches the agent through the recorded terminal; if no handle is recorded the coordinator reports and does not guess.
- **Risk**: Low. Confidence 60 is the lowest of the incorporated points; the text states the rule once and leaves the mechanism to design.

### Change 14: Replace the open hedge in FR-3 (Variant A style)
- **Source**: Variant A's closed field lists (`claim_agent`, `initial_agent` objects with named keys) as the style; no new content.
- **Target**: Merged Section 5/FR-3 sentence "Session objects contain session, terminal, operation, and dispatch identifiers where applicable" (replace).
- **Rationale**: Base-selection Clarity 1, C NOT MET after re-evaluation ("where applicable leaves required fields open").
- **Integration point**: Name the required keys for each role object: claim (operation id, session id, terminal or null), initial (session id, terminal, launch time), execution (Dispatch id, terminal, nonce, start-intent id). State that a key not yet known is `null`, which the base already says blocks identity-dependent actions.
- **Risk**: Low.

### Change 15: New section "Invariants that the design must satisfy" (mandatory)
- **Source**: `invariant-probe.md` (13 findings: 2 ADDRESSED, 11 UNADDRESSED; HIGH: INV-001, 002, 003, 004, 006, 013; MEDIUM: INV-007 to 011).
- **Target**: Merged Section 7, new (insert after the functional requirements).
- **Rationale**: Base-selection carry-over: the HIGH findings "apply to the base and are not resolved by any variant". Invariant & Edge Case 5/5 for C is "a rubric result, not a claim of completeness".
- **Integration point**: Three parts.
  - 7.1 HIGH items. Each is a testable requirement, or a named open risk with the rollout condition, tagged with its ID. Draft content:
    - INV-001 (resumed claim session): requirement that the coordinator starts the execution agent only after the recorded claim and initial sessions are shown not live; a test with a stub holding a live claim session expects a refusal and an escalation. Named open risk: after the start, nothing fences a claim session that a person resumes or types into; the design can only detect it (see the INV-013 counting).
    - INV-002 (default first tab): requirement that the first tab Orca opens is closed or recorded as a non-agent in every path that creates the worktree; for the claim path Wave 7 already closes it (`orca_worktree.py:603-620`). The coordinator-created-worktree path appears in no variant; it stays a named open risk until the design covers it.
    - INV-003 (`already_launched` gap): requirement that a start-intent record is created with exclusive create on its final name before `orca agent launch` or `worker-start`, that a timeout never removes it, and that an existing intent blocks the next start. Test: inject a timeout after the create and assert a second start is refused. The existing unlink at `orca_worktree.py:1832` is not an acceptable retry path.
    - INV-004 (re-armed claim): requirement that a claim run which finds a handoff, a launch entry or an adoption row for the same issue and stage starts no agent and writes no new handoff; test with the watcher re-run stub. Named open risk: the watcher side is unchanged (A-005), so this check lives in the claim's instructions, not in code the watcher runs.
    - INV-006 (guard acceptance): not statically verifiable. Requirement: guard or L2 refusal fails closed (Change 12). Rollout condition: observed governed-worker binding for a coordinator-started agent (OB-H1 items) before the change ships. Named open risk RK-1.
    - INV-013, rephrased: "The design guarantees at most one agent started through governed paths (`cmd_launch` or `worker-start`, counted by nonce publication and adoption rows) for one issue worktree. It does not guarantee exactly one active agent, because `orca agent launch` is an ordinary command that any session or person can run, and the nonce and `already_launched` checks cannot see such a session." The acceptance test counts two separate numbers: (a) governed starts for the issue, which must be at most 1, and (b) live agent sessions in the worktree from the terminal list and `worker-list`, which is expected to be 1 and is reported, not enforced. Records (launch entries, adoption rows, session files) are not counted as agents (INV-009). The seed brief's "exactly one active agent" (SC1) is restated this way in AC-1 (Change 18).
  - 7.2 MEDIUM items, one line each, tagged: INV-007 (cite the contract clause that lets the coordinator close another session's terminal, or do not close it; the setup agent must not launch, message or close, WC-13); INV-008 (state the rule for zero, one and many recorded sessions, including several claim terminals after a re-armed claim); INV-009 (the invariant counts live agents; a stale session record that only a person can release must not be counted as a second agent); INV-010 (name one authoritative count and the reconciliation order among the launch entry, the adoption row and the terminal list or `worker-list`); INV-011 (define "primary coordinator", give the handoff an expiry or recheck, and fence a coordinator that returns after a replacement has acted).
  - 7.3 The two ADDRESSED findings (INV-005, INV-012) are listed by ID with their residual, so they are not lost.
- **Risk**: Medium. The section adds requirements no variant stated (INV-001, INV-004). Mitigation: each is phrased as a check on recorded state, not new machinery, and each unsolved part is labeled a named open risk instead of being promised.

### Change 16: Carry-over of shared-assumption outcomes (from `scoring-matrix.md`)
- **Source**: A-001 to A-011 outcomes in `scoring-matrix.md`.
- **Target**: Merged Section 7, subsection 7.4 "Assumptions carried from the debate" (insert).
- **Rationale**: Base-selection "Carry-over for the merge" names A-001, A-002, A-003, A-009, A-011 (QUALIFY) and A-004, A-010 (REJECT).
- **Integration point**: A short table: ID, assumption, outcome, requirement it feeds. QUALIFY items feed requirements: A-001 (coordinator identity and wake discovery, with INV-011), A-002 (atomic replace, fsync, invalid record blocks), A-003 (adoption store serializes concurrent callers), A-009 (reused worktree checked for leftover records or agents), A-011 (ending a turn does not stop a resumed session, with INV-001). REJECT items are written as prohibitions: A-004 (`already_launched` alone is not a duplicate guard, with INV-003), A-010 (approval is rechecked at start, FR-7). ACCEPT items (A-005 to A-008) appear as one-line constraints.
- **Risk**: Low. Restatement of agreed outcomes.

### Change 17: New section "Open decisions for the owner" (mandatory; carries B7 and B8)
- **Source**: `scoring-matrix.md` (unresolved: C-001, C-005, X-001, X-004; X-002 won by B at 60); Variant B for the smallest-design option (U-007) and the `full --submit` argument.
- **Target**: Merged Section 8, new (insert after the invariants).
- **Rationale**: Base-selection items B7 and B8: the merge "must leave [the four unresolved points] as an explicit owner decision rather than settle silently"; for X-002 "the base keeps C's position and the merge states B's argument". Convergence reached 91.5% on the diff-point score only; all four unresolved points turn on one question, whether an initial agent exists.
- **Integration point**: Each decision has options, the debate's lean with round and confidence, and what changes in the document for each option. The section opens with one explicit sentence: "This merge does not settle any decision in this section. Text that depends on a decision is tagged with the decision ID." Five points are grouped into three decisions:
  - OD-1 (C-001, X-001): initial agent. Options: keep it (Variants A and C); drop it, so the claim ends after Wave 7 and the coordinator starts the only agent (Variant B). Debate: unresolved at 50, no majority, each advocate at 55 to 60 in round 2; both keep-advocates lowered their confidence and conceded that the value of the initial agent is not shown (A: "That benefit is small"; C: "has not demonstrated enough additional value"). Lean: toward drop, because it needs the least machinery and removes the cleanup problem, but the lean is weak and the issue text asks for the role (seed brief Q4). If drop: delete the initial-agent rows, steps and FRs tagged OD-1, and use Variant B's file list.
  - OD-2 (C-005, X-004): how earlier agents are closed. Options: closure required, by recorded identity, after proving the sessions stopped (C); optional, only for an idle claim terminal, never blocking (B); required closure with a `retire` verb that acts on recorded handles (A). Debate: unresolved at 50; round 2 C 60, B 55 to 60, A 55. Already settled and outside this decision: no automated release of dead-session records (C-006 at 89, X-007 at 99). Lean: a slight edge to C's "prove stopped, then close, else `cleanup-blocked` and escalate", a margin of five to ten points only. The decision depends on OD-1 (without an initial agent only the claim terminal exists) and sets whether a blocked cleanup delays the start (INV-009).
  - OD-3 (X-002): full `--submit`. Options: it stays on the claim-launch path as today (Variant A; Variant C's original text; the seed brief says to preserve it unless analysis shows a change is needed); it moves to the coordinator with the other governed levels (Variant B). Debate: B wins at 60, with B and C choosing B in round 2 (C moved from A) and A holding at 75 for keeping it. B's argument: `--submit` is only a prompt flag legal with level `full` (`orca_worktree.py:796, 1923, 1934, 1950`), so the launched agent opens the PR whoever calls `launch`; keeping the claim as launcher leaves two owners at a governed level. C's reservation: equal prompt rendering does not settle authorization or scope. A's stated reason for keeping it: a supervised worker may not push or open a PR under owner rules. Lean: toward B, at confidence 55 to 60. The debate also records that the owner never said whether submit counts as part of `full`. The base text keeps the preserve position only because it is the base.
- **Risk**: Medium. A later reader may take the base's kept position as a decision. Mitigation: the opening sentence, the decision tags in the text, and the same list in Section 11.

### Change 18: Labelled acceptance criteria (from Variant A), with AC-1 reworded
- **Source**: Variant A, Section 10 (AC-1 to AC-6, including AC-4 `brief.build(N, "plan")` byte-identical and AC-6 `full --submit` argv snapshot).
- **Target**: Merged Section 9, restructures the base's five compound criteria; the base's crash-injection and concurrency criteria are kept as labelled ACs.
- **Rationale**: S-004 won by A at 90. U-005 rated Medium. Base-selection item A3. Base criteria 2 to 4 stay (C-017 and U-016 won by C at 99).
- **Integration point**: Split into labelled ACs, each tied to a requirement or INV tag. Replace the base's AC 1 "exactly one coordinator-owned execution worker" with the INV-013 wording: at most one governed start, and the live-agent count reported, as in Change 15. Add A's AC-5 (a `failed` handoff means no `pending` and no `worker-start` call) and reword AC-3: running the claim twice produces at most one governed start. AC-6 applies only while OD-3 = keep.
- **Risk**: Low to Medium. Rewording AC-1 weakens the seed brief's SC1 on purpose; the owner should see this. It is stated in INV-013 and Section 8 refers to it.

### Change 19: Extra tests (from Variant B)
- **Source**: Variant B, Section 9 (text-agreement test; re-run of `tests/hooks/test_launch_level_observations.py`).
- **Target**: Merged Section 9, test list (append).
- **Rationale**: C-017 won by C at 99 for the crash and concurrency tests; B's additions were folded in (base-selection item B6).
- **Integration point**: Add: a text test that `claim.md` and `WORKER-CONTRACT.md` name the same launch owner at `worktree` and `full`; a re-run of `tests/hooks/test_launch_level_observations.py`; a fail-closed test for Change 12. Keep the four test files named by the base. Keep `uv run pytest`, `make lint` and `make verify-sync` as acceptance gates (Variant A lacked the last two; the base states "lint, synchronization checks").
- **Risk**: Low.

### Change 20: Open-risk register with probability, impact and mitigation (from Variant A)
- **Source**: Variant A, Section 13 (R-1 to R-5).
- **Target**: Merged Section 11, new (insert); the base has no risk list.
- **Rationale**: S-006 won by A at 90. U-004 rated Medium. Base-selection item A5. Risk Coverage 1 and 2 were NOT MET for A, B and (criterion 1) C; the merge must add the three fields.
- **Integration point**: Rename to RK-1 to RK-n to avoid clashing with FR labels. Carry A's risks for the `result` block against `worker_done` and for OB-H1 not covering `worker-start` agents (the two risks the others miss). Drop A's R-1 as written (it proposes automating a person's step) and restate it as the cleanup risk under OD-2. Add RKs for INV-006, the INV-001 residual, the INV-002 uncovered path, the single-file partition (Change 8), the lock and fsync behavior C conceded as unspecified, and the unverified coordinator lookup (INV-011). Each row: probability (Low, Medium, High), impact, mitigation or "owner decision".
- **Risk**: Medium. Probability values are judgments, not measurements; mark them "estimate".

### Change 21: "Not verifiable statically" list merged into the register (from Variant B)
- **Source**: Variant B, Section 10 (five items).
- **Target**: Merged Section 11, subsection "Not verifiable statically" (append).
- **Rationale**: U-009 rated Medium. Base-selection item B3.
- **Integration point**: Keep B's items: guard acceptance when the launcher differs from the claim session; whether the coordinator's own guard settings allow `launch`; the stale-prompt check after the claim ends; identification of the claim terminal handle; Orca behavior for an agent launched by a supervised orchestrator. Cross-reference the first two to INV-006 and the fourth to INV-008.
- **Risk**: Low.

### Coverage of base-selection "Strengths to Incorporate"

| Item | Change |
|------|--------|
| A1 roles table and sequence | 5 |
| A2 one-line FRs, numbering, cross-references | 9 |
| A3 labelled ACs (AC-4, AC-6) | 18 |
| A4 non-goals | 2 |
| A5 open risks R-1 to R-5 with probability, impact, mitigation | 20 |
| A6 start command and `brief.build` contract | 6 |
| A7 `--role` flag | 10 |
| A8 one versioned handoff file | 8 |
| A9 `retire` rules without automated release | 11 |
| B1 root cause and premise corrections | 1 |
| B2 channel for/against | 7 |
| B3 not-verifiable list | 21 |
| B4 `W-ENFORCEMENT-ABSENT` rule | 12 |
| B5 `continue.md` writer | 13 |
| B6 added tests | 19 |
| B7 X-002 as an open decision | 17 (OD-3) |
| B8 smallest design as named alternative | 17 (OD-1) |

## Base Weaknesses and the Variant That Fixes Each

| Base weakness (source in `base-selection.md`) | Fixed by | Change |
|---|---|---|
| Only 4 H2 sections, section coverage 0.31 | Variant A layout | 5, 9, 20 |
| FRs bundle several rules (Structure 3, S-003) | Variant A | 9 |
| No navigation aids (Structure 4) | Variant A numbering and cross-references | 9 |
| No roles table or sequence; actors only inside state names (S-005) | Variant A | 5 |
| No non-goals (S-009) | Variant A | 2 |
| No root cause or alternatives analysis (S-002, S-008) | Variant B | 1, 7 |
| No concrete start command or module owner (C-002, C-012; conceded in round 2) | Variant A | 6, 10 |
| Two handoff files duplicating state (C-003; conceded) | Variant A | 8 |
| No risk list with probability, impact, mitigation (Risk 1) | Variant A structure; the merge fills the fields | 20 |
| No statement of what cannot be checked statically | Variant B | 21 |
| Hedge "where applicable" in FR-3 (Clarity 1) | Variant A style of closed lists | 14 |
| Undefined IR-4, L2, Dispatch (Clarity 4) | None (all three fail); merge-authored | 4 |
| No rule that approvals go only through chat or dashboard, no link-flag ban (K4, Completeness 1) | None; merge-authored from the seed brief | 3 |
| Who writes `continue.md` unstated (C-016) | Variant B | 13 |
| UNADDRESSED HIGH and MEDIUM invariants (INV-001 to 013) apply to the base too | None; mandatory section | 15, 16 |
| Coordinator availability check has no named lookup mechanism (INV-011; C conceded) | None; named open risk | 15, 20 |
| FR-4 "not one transaction" lacks a full recovery algorithm (C conceded) | None; named open risk | 20 |

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-001, X-001 | Variant B: no initial agent; claim ends after Wave 7 | Unresolved (50, no majority). Not adopted and not rejected: carried as OD-1 with B's argument. The base's position stays only as provisional text. |
| X-003, C-002 | Variant B: coordinator runs `cmd_launch` itself, no brief | A won at 80 (C moved to A and conceded). One supervised `worker-start` path. B partly conceded the Run-binding gap. Revisit only if OD-1 = drop and the design step prefers fewer changes. |
| C-012, X-008 | Variant B: no change to `brief.py`, "a larger change" | A won at 75 and 72; one adoption path needs a level-aware brief. |
| C-003, S-007 | Variant B: `handoff.md` with four fixed lines and `status: ready-to-launch` | A won C-003 at 99; C won S-007 at 99. A four-line flag cannot carry the named transitions or a torn-write check. B conceded the write-integrity gap (A-002). |
| C-003 | Base: second file `coordinator-handoff.json` | C conceded; replaced by one file (Change 8). |
| X-005, C-009 | Variant A: failed or timed-out launch unlinks the pending record and "re-running the claim is safe" | C won both at 99; A conceded. A timeout may mean an agent started (`orca_worktree.py:1832-1834`). Contradiction A-2 also lives here. |
| X-006, A-004 | Variant B: `already_launched` is "the single guard" | C won at 99; B conceded the check-then-write gap (`:1757`, `:1863`). Contradiction B-1. |
| C-006, X-007 | Variant A: `retire` releases the initial agent's session record | C won at 89 and 99; A conceded it automates a person's step. Release stays a person's action; `cleanup-blocked` plus escalation. |
| C-005 (part) | Variant A: `retire` resolves a null claim handle from `operation_id` | Unverified (R-2); creates contradiction A-1 (closes a handle that was not recorded). Replaced by "report and leave the terminal". |
| (contradiction A-3) | Variant A: `checks` list includes ccsession while FR-4 forbids that check | Internal contradiction; the merged `preflight` list follows the base's closed enum and each check is traced to the FR that allows it. |
| C-015 | Variants A and B: no approval recheck at the coordinator's start | C won at 99; both conceded. Base rule kept: ownership transfer grants no extra approval; eligibility rechecked (A-010 REJECT). |
| C-011 | Variants A and B: no coordinator availability check | C won at 62. Kept, with the lookup mechanism flagged as unspecified (INV-011). |
| S-002 | Variant A: "Design stance" as the opening section | B won at 95. A's one-sentence stance is not used as the opening. |
| S-001 | Variant A: its 13-section layout wholesale | A won S-001 at 99 for the roles and sequence only. The merged layout is a hybrid (see the structure table). |
| C-018 | Variant B: smallest file list (`claim.md`, `WORKER-CONTRACT.md`) | B won at 80, but the list fits only if OD-1 = drop and the coordinator calls `cmd_launch`. It appears under OD-1 as the alternative list. |
| S-010 | Variants A and B: relative `file:line` paths | C won at 60 (A dissents). Absolute paths kept. |
| X-002 | Variant B: move `full --submit` to the coordinator | B won at 60, not decisive; the seed brief says preserve unless analysis shows a change is needed. Carried as OD-3, not applied. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Opening section wrong on a source claim | Delete Section 1; Section 2 still stands |
| 2 | Low | `full --submit` read as decided | Restore the base's one sentence |
| 3 | Low | Owner rule misquoted | Remove the subsection; link the repository rules instead |
| 4 | Low | A definition is wrong | Mark "to confirm" |
| 5 | Medium | Sequence out of step with FRs, or wrong when OD-1 = drop | Remove Section 4; the base states carry the actors |
| 6 | Medium | Start path rests on an unobserved guard (INV-006) | Revert to the base's one-sentence brief extension |
| 7 | Low | None; additive | Delete subsection |
| 8 | Medium | Setup evidence overwritten by a progress update | Return to the base's two files |
| 9 | Medium | A base clause dropped in the split | Restore the base paragraph for that group; run the clause check |
| 10 | Medium | Seam is dead text if OD-1 = drop | Delete the FR lines tagged OD-1 |
| 11 | Medium | Cleanup-first order stalls the start (INV-009) | Keep only "act on recorded identities" and defer order to OD-2 |
| 12 | Low | Fail-closed rule not enforceable (INV-006) | Keep as a rollout condition only |
| 13 | Low | Mechanism unspecified | Delete the line |
| 14 | Low | Key list incomplete | Restore the base wording and keep the null rule |
| 15 | Medium | New requirements (INV-001, INV-004) over-reach | Convert each to a named open risk |
| 16 | Low | Table out of step with `scoring-matrix.md` | Remove subsection |
| 17 | Medium | Decisions mistaken for settled text | Strengthen the opening sentence and tags |
| 18 | Low to Medium | AC-1 reworded against seed brief SC1 | Restore the base AC with a note that INV-013 qualifies it |
| 19 | Low | None; additive | Delete lines |
| 20 | Medium | Estimates read as measurements | Mark "estimate" |
| 21 | Low | None; additive | Delete subsection |

Overall: Medium. The largest exposure is Section 4 and Changes 6, 10 and 11, which depend on OD-1 and on the guard result (INV-006).

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-11-30T19:28:16Z

## Addendum: Coordinator gaps (owner-approved 2026-11-30; evidence in gap-probe.md)

The owner approved four extra gaps after the debate ran. They were probed (gap-probe.md, INV-014 to INV-021) and are merged as four extra planned changes. They are inputs from the coordinator's own notes (`Coordinator/.dev/issues/949/draft-notes.md` lines 28-35 and `Coordinator/.dev/issues/766/run-id-research.md`), not debated by the advocates; the merged document says so.

### Change 22: Gap 1, a Task and a Dispatch id for worktree and full claims (new section, base target: after the roles table)
- Content: GAP-1-R1, GAP-1-R2, GAP-1-R3 from gap-probe.md. Debate lean after this evidence: the coordinator starts the work agent with `worker-start` (so a Task and a Dispatch id exist and `/sc:closeout --dispatch` can reach it); `cmd_launch` stays the claim-time path only. The claim agent's and the initial agent's terminals never have a Task, whatever is chosen.
- Effect on open decisions: the "worker-start versus cmd_launch" decision (X-001 family) now carries this evidence and a lean; it stays an owner decision.
- Risk: Medium (rewrites the sentence "the coordinator starts no worker for them"). Maps to INV-014, INV-015.

### Change 23: Gap 2, one Run per coordinator (new section)
- Content: GAP-2-R1, GAP-2-R2, GAP-2-R3. The coordinator holds exactly one Run for work it starts, rebinds with `run-use` after a restart, never runs `run-create` for a claim wake, reads other Runs read-only (`worker-list --run`, `task-list --run`); the Run id comes from Orca, never from a file. Open issues 755 and 786 own the Run rule: the spec depends on them and states the minimal rule meanwhile. Maps to INV-016, INV-018.

### Change 24: Gap 3, key every attempt by Dispatch id (extend the handoff file section)
- Content: GAP-3-R1, GAP-3-R2. Before start the record is keyed by `handoff_id`; after `adopt-mark started` it carries `dispatch_id` and `run_id` read from Orca. A lookup by worktree returns a list (12 of 162 worktrees span Runs, one spans 13); an accepted record's `dispatch_id` equals Orca's row; a second attempt in another Run writes a new entry and never overwrites. Maps to INV-017.

### Change 25: Gap 4, the handoff belongs in the contract and the handover is recorded without a Task (new section plus contract text)
- Content: GAP-4-R1, GAP-4-R2, GAP-4-R3. A "Handoff" duty in the worker contract with the fixed order (claim agent writes the handoff and ends; coordinator reads, reserves, starts the work agent, closes the old terminal by recorded handle). Handoff file location and fields as in GAP-4-R2; the human-readable `handoff.md` and `new-session-prompt.md` of past manual takeovers (issue-468, issue-766, issue-891, issue-942, run-ledger) are bodies the coordinator copies in, never the source of identity. The handover record is a `cleanup` entry (old handle, who closed it, time, result, work-report note) and does not depend on an Orca Task. Maps to INV-019, INV-020.

### Effect on the invariants section (Change 15)
Add INV-014, INV-015, INV-016, INV-017, INV-019 (HIGH) and INV-018, INV-020 (MEDIUM) as tagged requirements next to INV-001 to INV-013. Total HIGH UNADDRESSED after the addendum: 11.
