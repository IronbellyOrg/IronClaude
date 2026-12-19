# Base Selection Report

Step 3 (Hybrid Scoring and Base Selection). Inputs: `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`, `diff-analysis.md`, `scoring-matrix.md`, `invariant-probe.md`, and the seed brief `../../../seed-brief.md`. Labels A, B, C only.

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant A | Variant B | Variant C |
|--------|--------|-----------|-----------|-----------|
| requirement_coverage | 0.30 | 0.8125 (13/16) | 0.6875 (11/16) | 0.9375 (15/16) |
| internal_consistency | 0.25 | 0.9559 (1 - 3/68) | 0.9796 (1 - 1/49) | 1.0000 (1 - 0/107) |
| specificity_ratio | 0.15 | 1.0000 (71 / (71 + 0)) | 1.0000 (47 / (47 + 0)) | 1.0000 (26 / (26 + 0)) |
| dependency_completeness | 0.15 | 1.0000 (7/7) | 1.0000 (5/5) | 1.0000 (6/6) |
| section_coverage | 0.15 | 1.0000 (13/13) | 0.7692 (10/13) | 0.3077 (4/13) |
| **quant_score** | | **0.9327** | **0.8665** | **0.8774** |

Arithmetic: A = 0.24375 + 0.23897 + 0.15 + 0.15 + 0.15 = 0.93272. B = 0.20625 + 0.24490 + 0.15 + 0.15 + 0.11538 = 0.86653. C = 0.28125 + 0.25 + 0.15 + 0.15 + 0.04615 = 0.87740.

### RC: requirement list and matches

The seed brief has no formal IDs, so section-level topic matching is used over its Success Criteria (SC1 to SC5), Constraints (K1 to K6) and Open Questions (Q1 to Q5): 16 requirements. Rule applied identically to all three: a requirement with several joined parts matches only when every part is addressed; a requirement the variant rejects is not covered.

| # | Requirement (seed brief) | A | B | C |
|---|---|---|---|---|
| SC1 | Exactly one active agent in `issue-<N>`, owned by the coordinator | Y (AC-1) | Y (AC 1, §2 "Exactly one agent is created in the worktree, by the coordinator") | Y (AC 1) |
| SC2 | Claim and initial agents closed and cleaned up (terminals, launch/session records) | Y (§6, FR-6, AC-2) | N (FR-9 closure is optional: "may close") | Y (FR-5 handed-off, FR-8) |
| SC3 | Initial agent limited to setup/pre-flight; writes a handoff the coordinator's agent reads | Y (FR-4, §5) | N (initial agent rejected, §2) | Y (FR-1, FR-2 "its worker reads it before any stage") |
| SC4 | Launch failure and retry never leave duplicate active work | Y (§8, AC-3) | Y (§6) | Y (FR-5, FR-8, AC 2-3) |
| SC5 | Tests extended in the three named files; `uv run pytest`, `make lint`, `make verify-sync` pass | N (§12 names the files; no lint or verify-sync gate) | Y (§9, AC 6) | Y (Acceptance Criteria and Tests) |
| K1 | Preserve `none` and `full submit` | Y (§2 Non-goals) | N (FR-1 moves `full --submit` with no analysis) | Y ("Preserve `none` and `full --submit`") |
| K2 | Keep launch enforcement (guard, nonce, L2) and claim safety checks | Y (§7) | Y (FR-4) | Y (FR-6) |
| K3 | No hardcoded `src/superclaude/` paths in installed primitives; edit `src/`, then sync | N (sync only) | N (sync only) | Y (final paragraph) |
| K4 | Owner rules: approvals via chat/dashboard; no worker push/PR/comment; Orca-only worktrees; no link flags | N (push/PR only) | N | N (push only, no chat/dashboard or link-flag rule) |
| K5 | One coordinator; coordinator down means nothing starts | Y (§5) | Y (§6) | Y (FR-1, FR-8) |
| K6 | No existing coordinator step closes other sessions' terminals | Y (adds `retire`, FR-6) | Y (§5) | Y (FR-8) |
| Q1 | Channel; coordinator down or never acts | Y (§5, §8) | Y (§4) | Y (FR-3, FR-8) |
| Q2 | How earlier agents are closed, by whom | Y (§6) | Y (§5) | Y (FR-5, FR-8) |
| Q3 | Which role carries nonce and level | Y (§7) | Y (FR-4) | Y (FR-6) |
| Q4 | Is the initial agent needed | Y (§3 keeps it) | Y (§2 drops it) | Y (Scope keeps it) |
| Q5 | Do `full` and `worktree` differ in who runs the stage chain | Y (FR-9, step 9) | Y (FR-1, FR-3) | Y (FR-7) |
| | **Matched** | **13** | **11** | **15** |

### IC: claims and contradictions

Scorable claims counted per item (each FR, AC, sequence step, table row, failure/cleanup/enforcement bullet, risk, and each falsifiable sentence in prose FRs); file and test lists excluded. A = 68, B = 49, C = 107.

Contradictions found:

- A-1: §6 "`retire` closes only handles recorded in `handoff.json`" against §6 "When `claim_agent.terminal` is null, `retire` resolves the handle from the `operation_id`" (closes a handle that was not recorded).
- A-2: §8 "no handoff entry is written, and re-running the claim is safe" against FR-3 "writes `handoff.json` with `state: "requested"` before `orca agent launch`" and §8 "A `handoff` entry in any state other than `failed` returns `already_launched`" (impossible sequence: the entry exists before the failed launch, and it blocks the re-run).
- A-3: §5 `checks` lists "ccsession" against FR-4 "allows only these actions: read files, check the L1 guard's effect, check the L2 state, check `origin`, check base freshness, write `handoff.json`, end the turn" (no ccsession check permitted).
- B-1: §6 "`already_launched` ... is the single guard" against §6 "Timeout: ... the coordinator must check Orca before any re-run" (B itself requires a second check; conceded under X-006).
- C: none found.

### SR, DC, SC detail

- SR uses the protocol formula `concrete / (concrete + vague)`, counted per substantive line (headings and table separators excluded). Concrete line = holds a number, a named entity or a code token. Vague line = holds one of the listed indicators (appropriate, as needed, properly, adequate, should consider, might, various, etc., best practices, industry standard). No variant has a listed vague indicator, so SR = 1.0 for all three. Not used in the score, for reference only: concrete lines over all substantive lines would be A 71/75 = 0.947, B 47/52 = 0.904, C 26/34 = 0.765. C's off-list hedge "where applicable" (FR-3) is scored under Clarity 1 instead.
- DC counts labelled references (FR, AC, step, section) plus cross-section term references to items the same document defines. A: "listed under FR-4", "resumes at step 6", step 3 `setup` block (FR-4), step 7 `retire` (FR-6), §7 nonce A/B (steps 3 and 8), FR-7 `handoff.state` (§5), AC-2 nonce A/B (§7): 7/7. B: "after FR-2" (twice), FR-5, §6 and AC 5 `handoff.md` (FR-2): 5/5. C: FR-2 "the notification" (FR-3), FR-5 "reserved adoption" (FR-6), FR-5 "ready handoff" (FR-2), FR-5 "The claim's notification" (FR-3), FR-6 "saved intent" (FR-5), FR-6 "coordinator brief" (FR-7): 6/6. File:line citations to other documents are excluded as external.
- SC counts H2 headings: A 13, B 10, C 4; max 13.

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Each row is one Claim-Evidence-Verdict: the claim is "criterion N is met / not met in Variant X", the evidence is the quote or the sections searched, and Final is the verdict. Pass 1 ran A, B, C; pass 2 ran C, B, A independently. Rows where the passes differ were re-evaluated (see Position-Bias Mitigation); the Final column holds the re-evaluated verdict.

### Completeness (5 criteria)

| # | Criterion | Var | P1 | P2 | Final | Evidence |
|---|---|---|---|---|---|---|
| 1 | Covers all explicit requirements | A | NOT MET | NOT MET | NOT MET | No evidence found for the lint/verify-sync gate, the installed-path rule or the full owner rules; searched §2, §9, §11, §12. RC 13/16. |
| 1 | | B | NOT MET | NOT MET | NOT MET | Rejects a stated requirement: "The restricted initial agent is not needed."; FR-1 "(including `full --submit`)" against the preserve constraint. RC 11/16. |
| 1 | | C | NOT MET | MET | NOT MET | P2 cited "must not execute stages, create subordinate agents, commit, push" and "Require affected tests, full tests, lint, synchronization checks". Re-eval: no rule on approvals only through chat or dashboard and no Orca link-flag ban; searched Scope, FR-1 to FR-8, Files to Change. RC 15/16. |
| 2 | Edge cases and failure scenarios | A | MET | MET | MET | §8: "**Initial agent reports `failed`**: the coordinator retires it, starts nothing, and escalates to the person with the failing `checks`." |
| 2 | | B | MET | MET | MET | §6: "Coordinator down: nothing starts, nothing duplicates." |
| 2 | | C | MET | MET | MET | FR-8: "Claim death after worktree creation leaves discoverable intent." |
| 3 | Dependencies and prerequisites | A | MET | MET | MET | FR-7: "The coordinator runs `worker-start` for a governed level only when `handoff.state == "retired"` and the adoption row is `created`." |
| 3 | | B | MET | MET | MET | FR-3: "It adopts through the existing `adopt-create` row (`WORKER-CONTRACT.md:315`) before acting" |
| 3 | | C | MET | MET | MET | FR-6: "Reserve through `adopt-create` before the execution start; only `created` authorizes the call." |
| 4 | Success/completion criteria | A | MET | MET | MET | AC-1: "`orca worktree ps` shows exactly one agent in `issue-<N>`, started by `worker-start`." |
| 4 | | B | MET | MET | MET | AC 1: "`orca terminal list` for `issue-<N>` shows zero agents until the coordinator launches; after it, exactly one." |
| 4 | | C | MET | MET | MET | AC 1: "Each affected level produces one ready handoff and exactly one coordinator-owned execution worker" |
| 5 | Explicit out of scope | A | MET | MET | MET | §2 "### Non-goals": "`--pipeline none`: unchanged" |
| 5 | | B | NOT MET | MET | MET | P1: no non-goals section. P2 and re-eval: "Run-binding is left as follow-up." and FR-1 "Level `none` stays unchanged." |
| 5 | | C | MET | MET | MET | Scope: "Preserve `none` and `full --submit`." |
| | **Subtotal** | | | | A 4/5, B 4/5, C 4/5 | |

### Correctness (5 criteria)

| # | Criterion | Var | P1 | P2 | Final | Evidence |
|---|---|---|---|---|---|---|
| 1 | No factual errors | A | NOT MET | NOT MET | NOT MET | §8 "The pending record is unlinked (`orca_worktree.py:1832`), no handoff entry is written, and re-running the claim is safe." is false for the timeout case: `invariant-probe.md` INV-003 reads `orca_worktree.py:1832`-`1834` (unlink on timeout although "an agent may have started"); conceded under X-005. |
| 1 | | B | MET | MET | MET | Source claims match lines the probe read: "No coordinator message is sent anywhere in `launch.py:121-166`." |
| 1 | | C | MET | MET | MET | "Current launch deduplication checks a launch entry before starting, but writes that entry afterward" matches INV-003 (`:1757` check, `:1863` write). |
| 2 | Feasible with stated constraints | A | MET | NOT MET | NOT MET | P1 cited reuse of `pending`, `brief.build`, `worker-start`. Re-eval: R-1 "Automating the session-record release in `retire` replaces a step that is a person's action today", and the §8 unlink-and-retry path cannot meet "Launch failure and retry never leave duplicate active work". |
| 2 | | B | MET | NOT MET | MET | P2: moving `full --submit` conflicts with the preserve constraint. Re-eval: X-002 was won by B (60) on "a caller change does not change who opens the PR"; the mechanism itself stays inside the constraints: "`cmd_launch` is unchanged in behaviour: preflight, L2, `publish_pending`, nonce marker, `already_launched` guard and launch record all stay." |
| 2 | | C | MET | NOT MET | MET | P2: the coordinator availability check has no named mechanism (INV-011). Re-eval: its failure default is safe and within K5: "absence or uncertainty queues the request without startup"; cleanup falls back to "If unavailable, record `cleanup-blocked`, retain evidence, and escalate." |
| 3 | Terminology consistent | A | MET | MET | MET | §3 roles table names "Claim agent", "Initial agent", "Work agent", used unchanged in §4 to §8. |
| 3 | | B | MET | MET | MET | "claim agent" and "`handoff.md`" used uniformly from FR-2 through AC 5. |
| 3 | | C | MET | NOT MET | MET | P2: state name "coordinator-agent-started" against "execution worker". Re-eval: one role, one primary term: FR-1 "Only the primary coordinator creates the execution worker", AC 1 "coordinator-owned execution worker"; the state name describes the event, not a second role. |
| 4 | No internal contradictions | A | NOT MET | NOT MET | NOT MET | Contradictions A-1, A-2, A-3 (see IC). |
| 4 | | B | NOT MET | NOT MET | NOT MET | Contradiction B-1 (see IC). |
| 4 | | C | MET | MET | MET | None found in 107 claims; error handling agrees with the revision rule: "Errors retain the last committed state plus a reason; they never reset it to `claimed`." |
| 5 | Claims supported by rationale | A | MET | MET | MET | §5: "If the coordinator is down, the file waits. This keeps the rule "nothing starts while the coordinator is down" (`WORKER-CONTRACT.md:311`)." |
| 5 | | B | MET | MET | MET | §4 for/against: "the claim agent has no known coordinator address (the watcher never gives it one, `launch.py:121-166`)" |
| 5 | | C | MET | MET | MET | FR-6: "Current `pending` publishes afresh on every call, so it is not itself idempotent; retries must use the saved intent rather than call it again." |
| | **Subtotal** | | | | A 2/5, B 4/5, C 5/5 | |

### Structure (5 criteria)

| # | Criterion | Var | P1 | P2 | Final | Evidence |
|---|---|---|---|---|---|---|
| 1 | Logical ordering | A | MET | MET | MET | Stance, scope, roles and sequence (§1 to §4) precede mechanics (§5 to §8), then FR, AC, files, tests, risks (§9 to §13). |
| 1 | | B | MET | MET | MET | "## 1. Root cause" precedes "## 2. Decision: no initial agent" precedes "## 3. Functional requirements". |
| 1 | | C | MET | NOT MET | MET | P2: FR-2 relies on "the notification" defined in FR-3. Re-eval: a term pointer, not a prerequisite; order runs roles, record, notification, atomicity, states, binding, execution, recovery ("### FR-1. Roles and Authority" to "### FR-8. Failure Recovery and Cleanup"); A's step 5 to FR-4 pointer was treated the same way. |
| 2 | Consistent hierarchy, no orphans | A | MET | MET | MET | §2 holds "### In scope" and "### Non-goals"; no other subsections. |
| 2 | | B | MET | MET | MET | "### 1.1 Why a second owner exists", "### 1.2 What the issue gets wrong"; §4 holds three channel subsections. |
| 2 | | C | MET | MET | MET | All eight "### FR-n" headings sit under "## Functional Requirements". |
| 3 | Separation of concerns | A | MET | MET | MET | "## 5. Notification channel and handoff document", "## 6. Closing and cleanup", "## 7. Enforcement binding" are separate. |
| 3 | | B | MET | MET | MET | "## 4. Notification channel", "## 5. Cleanup of earlier agents", "## 6. Failure and retry" are separate. |
| 3 | | C | NOT MET | NOT MET | NOT MET | FR-6 mixes adoption ("Reserve through `adopt-create`"), launch-entry layout ("The setup launch must not occupy the execution `launch` entry") and nonces ("Publish a separate nonce for each governed session"); diff S-003. |
| 4 | Navigation aids | A | MET | MET | MET | Numbered sections plus cross-references: "runs the setup checks listed under FR-4"; "The next wake resumes at step 6." |
| 4 | | B | MET | MET | MET | Numbered sections plus "It finishes after FR-2." |
| 4 | | C | NOT MET | NOT MET | NOT MET | No evidence found: no contents list, no section numbers, no labelled cross-reference; searched all four H2 sections. |
| 5 | Artifact-type conventions | A | MET | MET | MET | "## 9. Functional requirements", "## 10. Acceptance criteria", "## 11. Files to change", "## 12. Tests to add". |
| 5 | | B | MET | MET | MET | "## 3. Functional requirements", "## 7. Acceptance criteria", "## 8. Files to change". |
| 5 | | C | MET | MET | MET | "## Functional Requirements", "## Acceptance Criteria and Tests", "## Files to Change". |
| | **Subtotal** | | | | A 5/5, B 5/5, C 3/5 | |

### Clarity (5 criteria)

| # | Criterion | Var | P1 | P2 | Final | Evidence |
|---|---|---|---|---|---|---|
| 1 | Unambiguous language | A | MET | MET | MET | Zero listed hedges (SR scan); requirements use "only", "always", "never", e.g. FR-2 "always publishes the nonce at level `worktree`". |
| 1 | | B | MET | MET | MET | Zero listed hedges; FR-8 "It never launches, messages workers or closes terminals." |
| 1 | | C | MET | NOT MET | NOT MET | P2 and re-eval: FR-3 "Session objects contain session, terminal, operation, and dispatch identifiers where applicable." leaves the required identifiers open, the same class as "as appropriate". |
| 2 | Concrete over abstract | A | MET | MET | MET | Step 8: "runs `orca_worktree.py pending --level <worktree|full>`, which returns nonce B" |
| 2 | | B | MET | MET | MET | FR-3: "runs `orca_worktree.py launch --number <N> --source <D> --level <L> [--submit]` itself" |
| 2 | | C | MET | MET | MET | FR-4: "Write JSON through an exclusive same-directory temporary file, flush and fsync, atomically replace, then fsync the directory." |
| 3 | Each section has a clear purpose | A | MET | MET | MET | Each H2 title states its job, e.g. "## 8. Failure and retry". |
| 3 | | B | MET | MET | MET | e.g. "## 10. Not verifiable statically". |
| 3 | | C | MET | MET | MET | e.g. "### FR-4. Atomicity and Validation". |
| 4 | Terms defined on first use | A | NOT MET | NOT MET | NOT MET | "IR-4 preflight and the L2 install" (step 3), "OB-H1" (R-5) undefined; searched §1 to §7. |
| 4 | | B | NOT MET | NOT MET | NOT MET | "the IR-4 preflight, the L2 hook install" (§2), "WC-16", "W-01" undefined. |
| 4 | | C | NOT MET | NOT MET | NOT MET | "Preserve IR-4 checks, L2 installation/checking" (FR-6), "Dispatch" undefined. |
| 5 | Next steps / decision points | A | MET | MET | MET | R-1: "This needs an owner decision." |
| 5 | | B | MET | MET | MET | FR-5: "the coordinator reports it to the person and does not hand-start an agent" |
| 5 | | C | MET | MET | MET | "Require affected tests, full tests, lint, synchronization checks, and observed governed-worker binding before rollout." |
| | **Subtotal** | | | | A 4/5, B 4/5, C 3/5 | |

### Risk Coverage (5 criteria)

| # | Criterion | Var | P1 | P2 | Final | Evidence |
|---|---|---|---|---|---|---|
| 1 | 3+ risks with probability and impact | A | NOT MET | NOT MET | NOT MET | R-1 to R-5 carry no probability or impact; searched §13. |
| 1 | | B | NOT MET | NOT MET | NOT MET | §10 lists five unknowns, no probability or impact. |
| 1 | | C | NOT MET | NOT MET | NOT MET | No risk list; searched all sections. |
| 2 | Mitigation per risk | A | NOT MET | NOT MET | NOT MET | R-5 "Governed agents started by `worker-start` are not covered by the OB-H1 observations taken so far." and R-4 "needs checking" have no mitigation. |
| 2 | | B | NOT MET | NOT MET | NOT MET | None of the five §10 items has a mitigation. |
| 2 | | C | NOT MET | MET | MET | P1: no explicit risk list. Re-eval: C's identified risks are its FR-8 failure modes, and each carries a handling rule: "zero or multiple matches require a person, never an automatic second start"; "If unavailable, record `cleanup-blocked`, retain evidence, and escalate." |
| 3 | Failure modes and recovery | A | MET | MET | MET | §8: "**Coordinator down after `ready`**: ... The next wake resumes at step 6." |
| 3 | | B | MET | MET | MET | §6: "`orca agent launch` fails: `cmd_launch` unlinks the pending record (`orca_worktree.py:1832`)." |
| 3 | | C | MET | MET | MET | FR-8: "A lost worker-start reply requires worker-list reconciliation" |
| 4 | External dependencies and their failures | A | MET | MET | MET | R-2: "The claim agent's own terminal handle is not known today. Resolving it from the operation id is unverified." |
| 4 | | B | MET | MET | MET | §10: "Whether a coordinator-run `orca agent launch` is accepted by the launch-level guard when the launching session differs from the claim session" |
| 4 | | C | MET | MET | MET | FR-8: "Current release instructions require a person; implementing dead-session cleanup needs a narrowly authorized host-side path" |
| 5 | Monitoring / detection | A | MET | MET | MET | Step 6: "finds `handoff.json` through the `/sc:sweep` report" |
| 5 | | B | MET | MET | MET | §4: "A person sees it in `orca worktree ps` with an empty `agents` list." |
| 5 | | C | MET | MET | MET | FR-3: "the coordinator reads it every wake" |
| | **Subtotal** | | | | A 3/5, B 3/5, C 4/5 | |

### Invariant & Edge Case Coverage (5 criteria)

| # | Criterion | Var | P1 | P2 | Final | Evidence |
|---|---|---|---|---|---|---|
| 1 | Collection boundaries (empty, one, many) | A | NOT MET | NOT MET | NOT MET | Only a null single field: "When `claim_agent.terminal` is null, `retire` resolves the handle"; no rule for zero or several recorded sessions (INV-008); searched §6, §8. |
| 1 | | B | NOT MET | NOT MET | NOT MET | No evidence found; searched §5, §6. |
| 1 | | C | MET | MET | MET | FR-8: "one matching Dispatch repairs state; zero or multiple matches require a person" |
| 2 | State interactions across components | A | MET | MET | MET | §5: "The coordinator writes only the `adopted` and `retired` states." with FR-7 joining `handoff.state` and the adoption row. |
| 2 | | B | MET | MET | MET | §4: "a stale file must be ignored once `worktree.json` holds a `launch` entry (use that as the truth, not the file)" |
| 2 | | C | MET | MET | MET | FR-4: "Multiple files are not one transaction: recovery reconciles durable identities before advancing." |
| 3 | Guard condition gaps | A | MET | MET | MET | R-3: "The setup scope rests on the prompt plus level `worktree`. A dedicated `setup` guard word would be stronger" |
| 3 | | B | MET | MET | MET | §10: "Whether the coordinator's session is allowed to call `launch` under its own guard settings." |
| 3 | | C | MET | MET | MET | Scope: "checks a launch entry before starting, but writes that entry afterward" |
| 4 | Count divergence | A | NOT MET | MET | NOT MET | P2 cited "at most one live nonce-bound agent exists in `issue-<N>` at any time". Re-eval: that states the invariant but names no case where records and live agents diverge; A's own timeout path (X-005) is that case and is missed. |
| 4 | | B | MET | MET | MET | §6: "Timeout: the detail text already says an agent may have started (`:1834`); the coordinator must check Orca before any re-run." |
| 4 | | C | MET | MET | MET | Scope: "timeout removes the pending record despite possible startup" |
| 5 | Interaction effects | A | MET | MET | MET | R-4: "Whether the `result` block of `launch-prompt.md` is compatible with `worker_done` needs checking." |
| 5 | | B | MET | MET | MET | FR-7: "A re-armed Implement claim (`already_launched`) still writes `continue.md` into the worktree copy only (`claim.md:139`); now the coordinator does it" |
| 5 | | C | MET | MET | MET | FR-7: "Ownership transfer grants no additional approval." |
| | **Subtotal** | | | | A 3/5, B 4/5, C 5/5 | |

### Qualitative Summary

| Dimension | Variant A | Variant B | Variant C |
|-----------|-----------|-----------|-----------|
| Completeness | 4/5 | 4/5 | 4/5 |
| Correctness | 2/5 | 4/5 | 5/5 |
| Structure | 5/5 | 5/5 | 3/5 |
| Clarity | 4/5 | 4/5 | 3/5 |
| Risk Coverage | 3/5 | 3/5 | 4/5 |
| Invariant & Edge Case | 3/5 | 4/5 | 5/5 |
| **qual_score** | **21/30 = 0.7000** | **24/30 = 0.8000** | **24/30 = 0.8000** |

### Edge Case Floor Check

| Variant | Invariant & Edge Case | Floor (>= 1/5) | Eligible as base |
|---|---|---|---|
| A | 3/5 | pass | Yes |
| B | 4/5 | pass | Yes |
| C | 5/5 | pass | Yes |

Floor not suspended. Note: a 5/5 here is a rubric result, not a claim of completeness; `invariant-probe.md` lists 11 UNADDRESSED findings (6 HIGH) that apply to every variant, C included.

## Position-Bias Mitigation

Pass 1 order A, B, C; pass 2 order C, B, A. Pass totals before resolution: pass 1 A 22, B 23, C 24; pass 2 A 22, B 23, C 22. Of 90 criterion-variant pairs, 80 agreed.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| Completeness 1 (all explicit requirements) | C | NOT MET | MET | DISAGREE | NOT MET: no approvals-through-chat rule and no Orca link-flag ban |
| Completeness 5 (out of scope) | B | NOT MET | MET | DISAGREE | MET: "Run-binding is left as follow-up." is an explicit exclusion |
| Correctness 2 (feasible with constraints) | A | MET | NOT MET | DISAGREE | NOT MET: unlink-and-retry cannot meet SC4; R-1 automates a person's step |
| Correctness 2 (feasible with constraints) | B | MET | NOT MET | DISAGREE | MET: mechanism unchanged; submit move upheld in X-002 |
| Correctness 2 (feasible with constraints) | C | MET | NOT MET | DISAGREE | MET: unavailable or uncertain coordinator queues, which K5 allows |
| Correctness 3 (terminology) | C | MET | NOT MET | DISAGREE | MET: one role term, "execution worker"; the state name labels an event |
| Structure 1 (ordering) | C | MET | NOT MET | DISAGREE | MET: forward term pointers treated as in A |
| Clarity 1 (unambiguous) | C | MET | NOT MET | DISAGREE | NOT MET: "where applicable" leaves required fields open |
| Risk 2 (mitigation per risk) | C | NOT MET | MET | DISAGREE | MET: each FR-8 failure mode carries a handling rule |
| Invariant 4 (count divergence) | A | NOT MET | MET | DISAGREE | NOT MET: invariant stated, divergence case missed |

Disagreements re-evaluated: 10.
Final verdicts changed: 4 against pass 1 (B Completeness 5, A Correctness 2, C Clarity 1, C Risk 2); 6 against pass 2 (the other six rows). No re-evaluated verdict differs from both passes.

## Combined Scoring

| Variant | Quant | Qual | Quant (×0.50) | Qual (×0.50) | **Final Score** | Debate Tiebreaker (Points Won, S+C+X) |
|---------|-------|------|---------------|--------------|-----------------|-------------------|
| A | 0.9327 | 0.7000 | 0.4664 | 0.3500 | **0.8164** | 12 |
| B | 0.8665 | 0.8000 | 0.4333 | 0.4000 | **0.8333** | 7 |
| C | 0.8774 | 0.8000 | 0.4387 | 0.4000 | **0.8387** | 13 |

Ranking: C 0.8387, B 0.8333, A 0.8164.

**Margin**: C over B is 0.0054 (0.54 points), below the 0.05 threshold.
**Tiebreaker applied**: Yes, level 1 (debate performance). `scoring-matrix.md` Points Won: C 13, B 7. The difference (6, 46% of C's count) is not within 5%, so level 1 decides: C. Levels 2 and 3 not needed (for the record, correctness counts are C 5, B 4).

A is also within 0.05 of C (0.0223) but is not in the top two. Had it been compared, level 1 would still pick C (13 against 12, a 7.7% difference, outside 5%).

## Selected Base: Variant C

### Selection Rationale

- C has the highest combined score (0.8387) and wins the level 1 tiebreaker over B (13 points won against 7). It passes the edge-case floor at 5/5.
- C leads on the dimensions the issue turns on: Correctness 5/5 (A 2/5, B 4/5) and Invariant & Edge Case 5/5. It has the highest requirement coverage (15/16) and no internal contradiction found in 107 claims.
- The debate agrees: C won every decided L3 S/C/X point except X-002 (S-007, C-006 to C-011, C-015, X-005, X-006, X-007; C-005 and X-004 are unresolved), and both rivals conceded C's position on the riskiest mechanics: blind retry after a timeout (X-005, A conceded) and the `already_launched` check-then-write gap (X-006, B conceded).
- C's weaknesses are form, not substance: 4 H2 sections (SC 0.31), FRs that bundle several rules (Structure 3), no navigation aids (Structure 4), undefined IR-4/L2/Dispatch (Clarity 4) and one hedge, "where applicable" (Clarity 1). These are fixed by borrowing A's layout, listed below.
- A has the best quantitative score (0.9327) but the lowest qualitative score (0.70): its retry path is unsafe (X-005) and it holds three internal contradictions (A-1 to A-3). B is the smallest design but drops a required role, leaves cleanup optional and moves `full --submit` (RC 11/16).

### Strengths to Preserve from Base (C)

1. FR-5 named state transitions (claimed, worktree-ready, handed-off, coordinator-agent-started, cleaned-up) with "Errors retain the last committed state plus a reason" (S-007, won by C 99).
2. FR-4 write integrity and concurrency: issue lock across claim checkouts, expected `revision` returning `conflict`, temp file plus fsync of file and directory, mode 0600, deterministic `handoff_id` (C-008, U-012, U-013).
3. FR-5/FR-6 retry safety: persist start intent and the execution nonce before startup; "ambiguous startup blocks another attempt"; "Never remove pending state merely because a response timed out"; setup identity kept out of the execution `launch` entry (C-007, C-009, X-005, X-006, U-017).
4. FR-8 lost-reply reconciliation through `worker-list`: one match repairs, zero or several go to a person (C-010, U-014).
5. FR-8 cleanup by recorded identity only, with release of dead-session records left to a person and `cleanup-blocked` plus escalation when no authorized path exists (C-006, X-007).
6. FR-7 approval carry-over: "Ownership transfer grants no additional approval", plus `approval_event_id` and current-eligibility recheck (C-015, U-015, A-010 REJECT outcome).
7. FR-1 coordinator availability precheck with no substitute coordinator (C-011, U-011).
8. Crash-injection and concurrency acceptance tests (C-017, U-016) and the installed-path rule in the closing paragraph (U-018, seed constraint K3).
9. Preservation of `none` and `full --submit` (K1), and the Scope paragraph's source-grounded statement of the dedup gap.

### Strengths to Incorporate from Non-Base Variants

From Variant A:

1. §3 Roles table and §4 nine-step end-to-end sequence, rewritten to C's states (S-001, S-005, U-003; won by A at 99).
2. §9 one-line FR style: split C's paragraph FRs into single testable requirements, and give the document numbered sections and labelled cross-references (S-003, Structure 3 and 4).
3. §10 labelled ACs, including the byte-identical regression AC-4 (`brief.build(N, "plan")` unchanged) and AC-6 (`full --submit` argv snapshot) (S-004, U-005).
4. §2 explicit Non-goals list (S-009).
5. §13 Open risks R-1 to R-5, especially R-4 (`result` block against `worker_done`) and R-5 (OB-H1 gap for `worker-start` agents); add probability, impact and a mitigation to each to close Risk 1 and 2 (S-006, U-004).
6. §4 step 8 concrete start command: `pending` for the nonce, `brief.build(N, stage, level=L, nonce=B)`, then `worker-start --worktree path:<wt> --agent claude --spec <brief>` (C-002, X-003), and FR-5's `brief.build` level/row/nonce contract with level `none` byte-identical (C-012, X-008).
7. FR-2 single `--role {setup,work}` flag on `cmd_launch` as the seam for the setup launch (C-013).
8. §5 one versioned handoff file (`sc-handoff/v1`, reader refuses unknown versions, no backward state move) in place of C's two-file split; C conceded C-003. Keep C's integrity fields inside it (U-002).
9. §6 `retire` rules: closes only recorded handles and is idempotent (`already_retired`), and `retire` finishes before the execution nonce is published (U-001); without A's automated session-record release (C-006 and X-007 went to C).

From Variant B:

1. §1 Root cause and §1.2 corrections of the issue's premises (the watcher launches the claim agent itself and does not alert the coordinator; the Pipeline value is not always `none`) as the opening section (S-002, C-014, U-006).
2. §4 for/against comparison of the three notification channels, including "the claim agent has no known coordinator address" (S-008, C-004, U-008).
3. §10 "Not verifiable statically" items, merged into the open-risk list: guard acceptance of the new launcher, the coordinator's own guard settings, claim terminal handle identification (U-009).
4. FR-5 rule: `W-ENFORCEMENT-ABSENT` or `W-LAUNCH-FAILED` leaves the handoff unchanged and forbids a hand-started (ungoverned) agent (U-010).
5. FR-7 statement of who writes `continue.md` for a re-armed Implement claim (C-016, won by B).
6. §9 tests: a text-agreement test that `claim.md` and `WORKER-CONTRACT.md` describe the same owner, and a re-run of `tests/hooks/test_launch_level_observations.py` (C-017 additions).
7. X-002 (won by B at 60): record as an open decision whether `full --submit` also moves to the coordinator; the seed brief says to preserve it unless analysis shows a change is needed, so the base keeps C's position and the merge states B's argument.
8. U-007 smallest design (no initial agent) as the named alternative for the four unresolved points C-001, C-005, X-001, X-004, which the merge must leave as an explicit owner decision rather than settle silently.

Carry-over for the merge: the shared-assumption outcomes A-001, A-002, A-003, A-009, A-011 (QUALIFY) and A-004, A-010 (REJECT) from `scoring-matrix.md`, and the UNADDRESSED HIGH findings INV-001, INV-002, INV-003, INV-004, INV-006, INV-013 from `invariant-probe.md`, apply to the base and are not resolved by any variant.
