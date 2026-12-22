# Round 1: Advocate for Variant C

## Position summary

C should supply the deployment safeguards and failure-handling rules, not the final document shape. Its strongest contribution is preventing a successful-looking cutover that enables an unrelated sender or loses waking after restart. The owner's decisions on wider scope, enabling wakes and retiring the chat prompt remain open.

## Steelman of A

A's strongest argument is operational clarity. Section 4 pairs each step with permission, proof and rollback. Its requirement table makes completion easier to judge than C's paragraphs (requirement form, S-002; step layout, S-007). Section 2 also preserves the chain-map acceptance box that B omits (traceability, S-006). Keep A's read-only diagnosis before changing seeding (diagnosis, U-001).

## Steelman of B

B's strongest argument is that present code, historical results and current host uncertainty must stay separate. Section 1.1 distinguishes the unread-worker problem from the later wrong-folder problem. Its host-shaped integration test and retained rejection cases are stronger evidence than C's suite-wide promises (seed tests, U-008 and U-012). Section 3 correctly rejects duplicate health storage and warns that an inbox watcher can observe its own wakes.

## Strengths claimed
1. **State mechanics (L3): isolate permission to send.** C section 4 distinguishes watcher-only selection from enabling every module (sender activation, C-012/X-007/U-016). The registry includes the question relay, and that relay sends questions: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/registry.py:13-17; /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/asks/module.py:14-16. Selection keeps only a module and its dependencies, and the watcher depends on the sweep: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/worker.py:368-380; /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/module.py:145-157.
2. **State mechanics (L3): preserve actual waking after restart.** C section 4 demands preservation of the approved module choice, not merely presence of a cron entry (restart safety, X-012/U-017).
3. **Structure and data integrity (L2/L3): keep source boundaries explicit.** C's conditional read requirement treats unfinished page sequences as unknown coverage, never deletion, and excludes watcher-generated inbox messages (source safety, C-010/X-006/U-019). These are necessary acceptance conditions if wider scope is approved, not approval to build it.
4. **Delivery integrity (L3): keep saved delivery promises.** C's delivery requirements specify saving before sending, retaining identity on retry and resuming received-but-unhandled work (delivery safeguards, C-013/U-020). Keep these as regression checks, not a new delivery system.

## Weaknesses identified in A and B
1. **Both confuse cron presence with wake persistence.** A section 4 and B section 4 remove module selection, enabling the separate relay described above. Their restart checks can also pass with waking disabled: the proposed boot writer explicitly restores sweep-only selection, not the watcher (/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/docs/developer-guide/sweep-engine-runbook.md:112). C wins these operational boundaries (activation and persistence, X-007/X-012).
2. **A leaves a settled first-seed claim unresolved.** Its section 7 treats bootstrap behavior as uncertain, but ordinary seeding explicitly reports nothing (/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/changes.py:176-180). Remove the stale promise rather than preserving doubt (silent seeding, X-008).
3. **B drops explicit chain-map proof.** Its requirement list omits that acceptance box. Merge A's checked requirement with C's traceability commitment (coverage, S-006).
4. **Both leave the new command boundary underspecified.** Their conditional source plans do not address the engine policy's lack of a pull-request command slot. Its allowed-command record exposes only Orca and git (/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/contract.py:30-36). C identifies this structural gap without granting broad command rights (read boundary, X-009/U-018).

## Concessions about C
C loses on evidence presentation (L1, S-003) and testable requirement structure (L2, S-002): no line citations, prose and weak suite-wide proofs. Its delivery requirements repeat built behavior: saving before sending already exists (/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/pending.py:422-432).

Accept the quiet-test and health settlements (X-003/X-004/X-005): engine quiet tests use a stand-in, and the existing record already contains attempt times (/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/state.py:93-103), exported in status JSON (/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/cli.py:159-161). Drop C's duplicate liveness file. Keeping complete-scan seeding preserves current behavior, not a solution to every permanently unread row; any relaxation remains an owner choice (seed guard, X-001).

One dependency lookup beyond file end returned no evidence; the corrected end-of-file read confirmed the dependency.

## Shared assumption responses
- Historical unread-worker cause (A-001): QUALIFY. The dated record does not establish today's rows.
- Quiet-scan health (A-002): QUALIFY. Success requires complete coverage and a successful latest-report write.
- Historical send proof (A-003): QUALIFY. Preserve it, but verify the deployed send arguments still match.
- Removing module selection (A-004): REJECT. It also enables the question relay.
- Restart persistence (A-006): REJECT. The proposed boot line restores sweep-only behavior.
- One pull request for every result (A-007): QUALIFY. Restart evidence can follow later; do not fabricate it.
- Installed fixes (A-008): QUALIFY. Check the deployed build for both decision muting and unread-row exemptions.
- Handled wake before prompt retirement (A-010): QUALIFY. Keep that order and the fallback prompt while awaiting a real change.

## Which diff points you think each variant should win
- Requirement tables, rollback layout and chain-map proof: A (S-002, S-006, S-007).
- Historical diagnosis and host-shaped tests: B (C-001, U-007, U-008).
- Existing health reporting: B (X-004, X-005).
- Sender isolation, command boundary and restart safety: C (X-007, X-009, X-012).
- Inbox scope, seed policy, quiet integration proof and later restart evidence: MERGE (X-001, X-003, X-006, X-011).
- Delivery regression checks and partial-page safety: C (U-019, U-020).
