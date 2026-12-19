# Round 2: C rebuttal (backend)

## Answers to criticisms of C

**Steelman first:** A offers the clearest implementable sequence; B eliminates an agent whose useful work is mostly already performed. Neither simplicity nor clear presentation should be dismissed as cosmetic.

- **Bundled requirements, missing module/interface/start command, no non-goals or alternatives:** conceded. C names a validated helper but not its owner or callable interface. Its worker-start reference in FR-8 does not replace an explicit startup instruction. A wins those implementation seams; B wins alternatives analysis. Split C's paragraphs into independently testable obligations.
- **Two files duplicate state and cannot commit together:** partly conceded. FR-2 makes setup evidence immutable; FR-3 owns mutable progress. They serve different purposes, not two equal authorities. Nevertheless, FR-4's acknowledgement of non-atomicity is not a complete recovery algorithm. Specify publication ordering and recovery for each interrupted write; prefer A's smaller schema until that exists.
- **Too many fields for a ready flag:** session identities, approval identity and saved launch intent support recovery, not readiness alone. Hashes detect changed inputs, not approval. Concede that every copied field needs justification; B's fixed-data notification is stronger against accidental instruction handling.
- **Availability check is unimplementable or redundant:** concede the missing authoritative coordinator lookup and availability proof. Missing messaging coordinates do not prove that lookup impossible. A's second-round contract evidence establishes the requirement; durable queuing does not authorize starting setup while the coordinator is down. B satisfies this more cheaply by not starting setup, but C still needs the check if setup remains.
- **Initial agent is unnecessary:** B's strongest criticism stands: C has not demonstrated enough additional value to justify it independently. C retains the requested role, not a proven architectural necessity. Removing it requires an explicit scope decision, not a claim that cleanup alone supplies value.
- **Cleanup needs an unavailable host path and likely blocks:** conceded as a delivery blocker, not evidence that unsafe release is acceptable. C explicitly escalates instead of inventing authority. The claim-terminal handle and resumed-session fencing are also unresolved; proving termination once does not prevent later resume. No runtime evidence establishes how often cleanup would block.
- **Locks, revisions and fsync introduce failures and are untested:** conceded. Specify shared-lock location, process-death recovery and filesystem support. Still, immutable publication cannot serialize mutable launch decisions; B's admitted duplicate-wake race survives without serialization. C's crash tests are proposed checks, not results.

## Updated assessment

**A:** Its timeout, approval and release concessions substantially narrow our disagreement. Its proposed exclusive-create correction also recognizes that atomic replacement alone is insufficient. Those are repairs, not properties already guaranteed by A. Prefer A's sequence, named schema owner and concrete startup seam, supplemented by C's reconciliation rules.

**B:** Completion support makes its missing Run binding less damaging than I argued, though completion observation is not supervised Dispatch recovery. Its submit defense defeats my narrower claim that changing the caller necessarily changes who opens the PR. I now prefer B on X-002, cautiously: equivalent prompt rendering does not settle authorization or scope. B remains the smallest candidate if setup is waived, but its admitted integrity, approval and concurrency gaps still need fixes.

## New evidence

- `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude/core/WORKER-CONTRACT.md:311-319` confirms coordinator downtime blocks starts, specifies worker-start adoption, and already accepts launched-agent completion files. This supports C's availability requirement and B's completion defense simultaneously.
- `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:770-802,1910-1952` confirms submit selects an additional prompt block and requires full level; it is not a separate caller-owned submission operation.

Changed from round 1: **S-006 B→A; C-002 C→A; C-003 C→A; C-013 C→A; X-002 A→B; X-003 C→A; A-008 C→B.** A's explicit risks and concrete interfaces deserve more weight. Runtime enforcement, cleanup and lock recovery remain unchecked.

| point ID | superior variant | confidence 50-100 |
|---|---|---|
| S-001 | A | 90 |
| S-002 | B | 90 |
| S-003 | A | 90 |
| S-004 | A | 85 |
| S-005 | A | 95 |
| S-006 | A | 75 |
| S-007 | C | 80 |
| S-008 | B | 95 |
| S-009 | A | 90 |
| S-010 | C | 65 |
| C-001 | C | 55 |
| C-002 | A | 75 |
| C-003 | A | 65 |
| C-004 | B | 90 |
| C-005 | C | 60 |
| C-006 | C | 85 |
| C-007 | C | 90 |
| C-008 | C | 80 |
| C-009 | C | 90 |
| C-010 | C | 85 |
| C-011 | C | 60 |
| C-012 | A | 85 |
| C-013 | A | 65 |
| C-014 | B | 95 |
| C-015 | C | 95 |
| C-016 | B | 65 |
| C-017 | C | 85 |
| C-018 | B | 85 |
| X-001 | C | 55 |
| X-002 | B | 55 |
| X-003 | A | 75 |
| X-004 | C | 60 |
| X-005 | C | 95 |
| X-006 | C | 95 |
| X-007 | C | 90 |
| X-008 | A | 85 |
| A-001 | C | 55 |
| A-002 | C | 85 |
| A-003 | C | 75 |
| A-004 | C | 95 |
| A-005 | C | 65 |
| A-006 | A | 90 |
| A-007 | B | 70 |
| A-008 | B | 80 |
| A-009 | C | 85 |
| A-010 | C | 95 |
| A-011 | C | 55 |
