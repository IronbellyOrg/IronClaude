# Round 2: rebuttal for Variant A (architect)

## 1. Answers to criticisms of A

- **"A third agent and a new verb to fix two owners" (B).** The steelman: B removes the cause instead of managing it. Partly conceded. The IR-4 preflight and L2 install already run in the claim process (`orca_worktree.py:1777`-`1806`), so the initial agent adds only checks taken from inside the agent's own environment, which the preflight admits it cannot see. That benefit is small. A keeps the initial agent only because the issue asks for it.
- **"`brief.build` has no level slot" (B).** This is correct: the docstring says the brief is "used only at launch level `none`" and its rows "stop before `/sc:implement`". But the governed worker path is already half built. `build` takes a `nonce` and emits the `[sc-launch:v1:<nonce>]` marker, and `cmd_pending` exists "for a coordinator-started worker (G2)" (`orca_worktree.py:1557`). FR-5 adds a level and one row to an existing binding. It does not create a new mechanism.
- **R-1 automates a person's step (B).** Conceded, as in round 1. `retire` should return `cleanup-blocked` until the owner rules.
- **`retire` relies on a claim handle that R-2 says is unknown (B).** Partly conceded. Section 6 already falls back to `W-CLAIM-TAB-LEFT` and never fails, so on that point A behaves like B's optional close. It closes the initial agent's terminal by its recorded handle.
- **Setup scope rests only on the prompt (B).** Conceded. The level `worktree` bounds it, but having no agent at all is stronger.
- **Retry is unsafe and publication semantics conflict (B, C).** Conceded. The fix uses A's own states: a definite failure moves `requested` to `failed`, which allows a re-run; a timeout leaves `requested` in place, which blocks a re-run until a person checks Orca. New point: the atomic-replace pattern (`:1546`-`1551`) overwrites the target, so the first `requested` write must use an exclusive create on the final name. Without it, two concurrent claims could both pass the check.

## 2. Updated view of B and C

**B:** The contract supports B more than I allowed in round 1. "Completion" already reads a launched agent's `result.md` through the sweep, so a coordinator-run `cmd_launch` fits the existing completion step. My "unsupervised" charge still stands, because Run binding is deferred, but it weighs less. The duty "Worktree, then worker" ("the worktree is never left without one or used by anyone else") counts against A's initial agent and in favour of starting one agent per worktree.

**C:** Its controls hold up against the code. The contract also says "nothing starts for a project while its coordinator is down", and A's initial agent starts whether or not the coordinator is up. C's availability check therefore fixes a defect in A, not a redundancy. C's split across two files and its bundled requirements remain weaknesses.

## 3. New evidence

1. `cmd_pending` and the brief's nonce marker already exist for governed workers that `worker-start` starts (supports X-003 and C-002).
2. `publish_pending` is not an exclusive create on the final name (affects C-008, X-006 and A-004).
3. The "Completion" and "Worktree, then worker" duties in `WORKER-CONTRACT.md` (supports B on C-001 and X-001; I lowered my confidence).
4. "Nothing starts while its coordinator is down" (C-011 changes to C).

## 4. Table

Changed from round 1: **S-007 A→C**, **C-011 B→C**. Lowered confidence: C-001, X-001, C-005, X-004.

| point ID | superior variant | confidence |
|---|---|---|
| S-001 | A | 65 |
| S-002 | B | 80 |
| S-003 | A | 80 |
| S-004 | A | 70 |
| S-005 | A | 85 |
| S-006 | A | 60 |
| S-007 | C | 65 |
| S-008 | B | 90 |
| S-009 | A | 75 |
| S-010 | A | 60 |
| C-001 | A | 55 |
| C-002 | A | 65 |
| C-003 | A | 65 |
| C-004 | B | 80 |
| C-005 | A | 55 |
| C-006 | C | 80 |
| C-007 | C | 75 |
| C-008 | C | 85 |
| C-009 | C | 85 |
| C-010 | C | 80 |
| C-011 | C | 65 |
| C-012 | A | 65 |
| C-013 | A | 55 |
| C-014 | B | 85 |
| C-015 | C | 90 |
| C-016 | A | 55 |
| C-017 | C | 75 |
| C-018 | A | 55 |
| X-001 | A | 55 |
| X-002 | A | 75 |
| X-003 | A | 65 |
| X-004 | A | 55 |
| X-005 | C | 90 |
| X-006 | C | 90 |
| X-007 | C | 85 |
| X-008 | A | 60 |
| A-001 | A | 60 |
| A-002 | C | 85 |
| A-003 | C | 75 |
| A-004 | C | 90 |
| A-005 | A | 70 |
| A-006 | A | 75 |
| A-007 | A | 60 |
| A-008 | B | 65 |
| A-009 | C | 75 |
| A-010 | C | 90 |
| A-011 | A | 60 |
