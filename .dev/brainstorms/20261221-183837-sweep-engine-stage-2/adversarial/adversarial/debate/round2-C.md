# Round 2: Rebuttal of Variant C

## Rebuttals
1. **Repeating built delivery behavior: holds.** Keep C's delivery rules as regression checks, not another delivery specification (delivery integrity, C-013; scope, S-005). Saving before sending already exists in [the delivery implementation](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/pending.py#L422-L432).
2. **Duplicate liveness storage: the technical criticism holds; omission no longer does.** My Round 1 concession must change. The owner said, "Decision 1: yes, everything belongs in this issue"; the [scope record](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/brainstorms/20261221-183837-sweep-engine-stage-2/owner-answers.md#L7-L27) explicitly includes a liveness file. Keep it as a derived view, not independent health truth (liveness, C-003/X-005).
3. **Weak proofs, prose requirements and checkout-specific commands: hold.** C names suites rather than individual checks and embeds this checkout in commands ([original requirements and checks](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/brainstorms/20261221-183837-sweep-engine-stage-2/adversarial/adversarial/blind/variant-C.md#L17-L75)). Adopt A's table and portable acceptance commands, with B's evidence grading (proof quality, S-002/S-003/S-012).
4. **Leaving contract wording undecided: holds.** Remove the obsolete decision-wake promise. The [detector's documented rule](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/changes.py#L19-L23) names one change-only decision display (contract correction, C-008). Wider question observation must not silently restore a duplicate relay.
5. **C's safeguards are useful but its seed policy needs no fix: countered.** Both rebuttals retain C's sender isolation, restart selection and incomplete-page guards. However, all three variants now need a planned seed-block fix and test, not another wait for permission (first baseline, C-004/X-001).

## Updated assessment
A remains the best document frame, not the unchanged technical answer. B's separation of historical cause from current evidence improves the diagnosis. Its [existing-test concession](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/brainstorms/20261221-183837-sweep-engine-stage-2/adversarial/adversarial/debate/round2-B.md#L25-L33) is right: [the seed fixture](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/tests/coord_watch/test_module.py#L382-L437) already exercises removed contracts and rejects an outside-project row. It contains 13 worker rows and 14 contract-source entries, not 14 worker rows. Existing coverage is useful, but is not an exact reproduction of every reported host row.

Both rebuttals now need three reversals: no more waiting for the scope answer, no omission of the inbox or liveness file, and no leaving the seed fix optional. B's closing claim that the decisions remain open conflicts with [the new planning input](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/brainstorms/20261221-183837-sweep-engine-stage-2/owner-answers.md#L14-L29). Reported sending and retirement are not verified completion evidence.

## New evidence
**B's health finding passes an executable check.** Using UV with dependency updates and network access disabled, I loaded the actual state-completion and health functions into memory, without importing the application. Assertions passed: a degraded target-mismatch attempt records completion time, leaves complete-scan time absent, and displays unhealthy. This checks [completion behavior](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/state.py#L250-L278) against [health interpretation](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/cli.py#L134-L145), not the full engine or host.

**B's proposed remedy is unsafe if applied to every target mismatch.** A new source-structure assertion passed: [the target-selection branch](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/module.py#L96-L127) gives missing, ambiguous and unreadable targets the same reason. Its detailed explanation is in the output, but [the saved attempt record](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/state.py#L89-L105) has neither that detail nor the output payload. Therefore a status-only rule cannot safely mark every mismatch as expected. Distinguish proven absence from lookup failure before displaying "not applicable"; ambiguity and unreadable evidence remain faults (project health, C-003/C-017).

## Final merged specification
- **Document frame:** take A's requirement tables, rollback columns and chain-map proof; B's cause section and evidence levels; C's durable-state protection. Promote every formerly conditional requirement to required scope, not optional follow-up (structure, S-001-S-011).
- **First baseline:** take A's diagnosis and fix intent, B's realistic inputs and rejection cases, C's refusal to invent evidence. Require a failing reproduction of the remaining old-finished-worker block, then a narrow fix and engine-level proof. Two unchanged unread observations alone cannot prove a worker finished. Preserve blocking for active unread workers, outside-project evidence and source gaps. [Existing exemptions](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/observation.py#L208-L261) are narrow, not a reason to omit the requested fix (seeding, C-004/X-001).
- **Liveness:** retain C's required atomic file, derived from existing attempt records. Add A's readable timestamps and B's per-project view. Test quiet, degraded, interrupted, stale and failed-file-write cases; never advance complete-scan health because the liveness file was written (health, C-003/X-004/X-005).
- **Sources:** retain inbox and open-pull-request observation from C, with A's separate source files. Take B's feedback-loop warning, not its removal of an approved source. Require Run-pinned non-consuming reads, exclusion of watcher wakes, stable identities and complete paging. Failed pages cannot prove deletion. Pull-request commands need an explicitly checked boundary because [the current command contract](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/contract.py#L29-L36) has only Orca and git slots (source safety, C-010/X-006/X-009).
- **Questions and silence:** require question observation, reconcile it explicitly with the existing decision-display mute, and prevent duplicate alerts. Take A's pinned contract sentence and C's exception: no routine no-change chat, but genuinely new questions and safety escalations remain visible. Persistent unanswered questions must not generate repeated unchanged chatter (question behavior, C-008/C-009; silence, C-018).
- **Cutover:** keep C's watcher-only module selection and restart check of scope plus selection. Verify reported activation and retirement rather than repeating them. A delivered message alone does not prove handling. Record handled-wake and prompt-retirement evidence; defer restart evidence until a real authorized restart. Workspace-cron implementation belongs to the other worker, while this spec retains its acceptance dependency. No host mutation is authorized by this debate (deployment, C-011/C-012/C-014/X-011/X-012).
- **Proof and documents:** merge A's quiet real-sweep and project-isolation tests, B's degraded and document-agreement checks, and C's publication-failure, delivery-replay and partial-source cases. Fail-first applies to changed behavior, not existing regression pins. Correct bootstrap wording: [ordinary seeding is silent](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/changes.py#L173-L206). Reconcile historical host claims with verified new evidence, never replace them with unchecked relay claims (tests and records, C-002/C-005-C-007/C-013/C-015-C-019).

I did not inspect the host or run the full suites. Host activation, handling, retirement and persistence remain unverified here.

## Positions
```positions
POS | S-001 | A | Use one clear requirement prefix without variant collisions
POS | S-002 | MERGE | Named proofs; fail-first only for changed behavior
POS | S-003 | B | Direct citations and explicit confidence separate evidence from inference
POS | S-004 | B | Give the cause chain its own section
POS | S-005 | MERGE | Widened scope and seed fix are required, delivery remains regression-only
POS | S-006 | A | Keep explicit chain-map acceptance with meaningful target checks
POS | S-007 | A | Gate, pass check and rollback belong together
POS | S-008 | MERGE | Named invariants plus durable-state protection
POS | S-009 | A | Every live step needs a safe rollback
POS | S-010 | MERGE | Combine exact document corrections and agreement checks
POS | S-011 | MERGE | Close answered questions; retain unresolved implementation and host facts
POS | S-012 | A | Portable acceptance commands, real names, no placeholders
POS | C-001 | MERGE | B supplies historical mechanism; new host claims need verification
POS | C-002 | MERGE | Real quiet sweep, degraded attempts and publication failures
POS | C-003 | MERGE | Required derived liveness file plus readable per-project status
POS | C-004 | MERGE | Diagnose then fix retired-worker blocking, with a failing reproduction
POS | C-005 | MERGE | Substantive contract correction; clarify historical acceptance without unauthorized issue edits
POS | C-006 | MERGE | Correct contradictions and pin agreement with a test
POS | C-007 | B | Delete the obsolete ordinary-seed bootstrap promise
POS | C-008 | A | Remove obsolete decision-wake clause and name existing display
POS | C-009 | MERGE | Required question observation must reconcile, not silently reverse, muting
POS | C-010 | C | Required inbox and pull-request sources need narrow reads
POS | C-011 | C | Verify scope and module selection across boot
POS | C-012 | C | Select watcher dependencies without enabling the question sender
POS | C-013 | MERGE | Keep delivery regression pins, not duplicate implementation requirements
POS | C-014 | MERGE | Verify reported completed steps; coordinate external workspace-cron dependency
POS | C-015 | MERGE | Targeted new tests plus existing regression and failure cases
POS | C-016 | MERGE | Keep project, budget, feedback-loop and incomplete-source risks
POS | C-017 | MERGE | Test isolation; distinguish expected absence from failed target discovery
POS | C-018 | MERGE | Silence routine repeats; preserve genuinely actionable questions and escalations
POS | C-019 | MERGE | Preserve dated history; verify reported current state before rewriting
POS | X-001 | MERGE | Fix retired-worker blocking without treating stable unreadness as completeness
POS | X-002 | MERGE | Recorded cause was unread workers; folder failures require precise boundaries
POS | X-003 | B | Existing engine test substitutes the sweep; add real-path proof
POS | X-004 | B | Existing record exposes attempts; text timestamps still need improvement
POS | X-005 | MERGE | Owner requires file; derive it from authoritative attempt records
POS | X-006 | C | Include approved inbox source with non-consuming reads and self-wake exclusion
POS | X-007 | C | Removing selection includes unrelated question sender
POS | X-008 | B | Ordinary seed is silent; correct obsolete documentation
POS | X-009 | C | Pull-request reads need an explicit checked command boundary
POS | X-010 | MERGE | Scope approval does not itself authorize rewriting issue acceptance
POS | X-011 | C | Restart evidence belongs to the next authorized restart
POS | X-012 | C | Presence alone fails; preserve watcher selection and scope
POS | A-001 | QUALIFY | Historical cause stands; current rows and reported recovery remain unverified
POS | A-002 | QUALIFY | Quiet success needs complete coverage and successful latest publication
POS | A-003 | QUALIFY | Sender arguments are pinned locally; deployed build still needs verification
POS | A-004 | REJECT | Removing selection also enables the question sender
POS | A-005 | QUALIFY | Require unique project target; classify absence separately from lookup failure
POS | A-006 | REJECT | Workspace template alone does not prove watcher persistence
POS | A-007 | REJECT | Later restart evidence cannot be promised in earlier cutover work
POS | A-008 | QUALIFY | Verify deployed muting and exemption fixes, not merely command availability
POS | A-009 | QUALIFY | Budget constants do not prove complete scans under real load
POS | A-010 | QUALIFY | Retirement reported done; verify handling and fallback instead of repeating gates
```
