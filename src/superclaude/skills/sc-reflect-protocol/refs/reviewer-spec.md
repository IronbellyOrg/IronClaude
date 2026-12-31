# Reviewer Specification

This reference governs Wave 3A (T2 reviewer composition) of `sc-reflect-protocol`. It defines (1) the per-reviewer brief package shape materialized at Step 3B.0 and (2) the composition rules — model/persona rotation, the executor-class exclusion rule, post-removal logic, and the Khan ICML 2024 judge-class collision avoidance principle.

Consumed by: Wave 3A (T2 reviewer composition).

---

## Constraints (READ-ONLY)

Wave-3A reviewers operate **read-only** (reliability / data-loss-prevention — a reviewer must never mutate the repository it is auditing):

- **No file mutation.** A reviewer never edits, writes, moves, renames, or deletes any file. It only RETURNS structured deviation findings; the orchestrator persists them.
- **No shell execution, no git.** A reviewer runs no `Bash` and no git verbs. Verification (tests/linters/build) is run by the orchestrator at §6.1 steps 5 and 5.5 and surfaced to the reviewer as the FR-4 verification-results grounding hunk — never delegated to the reviewer to execute.
- **Audits supplied evidence only.** A reviewer audits the pre-computed hunks, matrices, and verification-result blocks in its **self-contained** brief (plus what it can Read/Grep/Glob from its grounding root); the brief carries no live-execution instructions.

These are the advisory, human-readable backstop to the mechanical L1 allowlist (the fixed `reflect-reviewer` agent-type carries no mutator tool) and the L2 snapshot grounding. The `self-contained` brief invariant (below) is unchanged.

## Brief template

**Step 3B.0 (materialize per-reviewer brief packages).** Before spawning N reviewers, the orchestrator materializes one brief per reviewer at:

```text
<output>/reviewer-briefs/reviewer-<N>.md
```

Where `<N>` is the 1-indexed reviewer ordinal (e.g., `reviewer-1.md`, `reviewer-2.md`, `reviewer-3.md`).

Each brief is **self-contained**, so reviewers run truly in parallel without orchestrator round-trips. Brief file shape is testable via the `yaml_field` grader assertion.

### Required sections (per brief)

A reviewer brief MUST contain exactly these three sections, in this order:

#### `## T1 card excerpt`

The slice of the Tier 1 reflection card relevant to **this reviewer's persona**. For example, the `analyzer` reviewer receives the root-cause / deviation section; the `qa` reviewer receives the coverage / acceptance section; the `refactorer` reviewer receives the structural / tech-debt section.

The slice is a verbatim excerpt from `<output>/t1-card.md` — not a paraphrase — with one exception: when the effective `--t2-engine` is `shadow` or `panel` (SKILL.md §4.3a), one instruction line is appended inside this section, after the excerpt and not as a fourth section: `End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.` A legacy run's briefs do not carry this line and are unchanged. In a shadow or panel run the orchestrator also writes `persona:`, `model_class:` and `model:` at the top of each reviewer card it saves, where `model:` is the model requested, not proof of who answered: it is copied from `panel/resolution.json` and never from the model the harness reports (SKILL.md §4.3a step 2), so the Stage 2 aggregator can recompute panel parity from the card headers and `panel/resolution.json`.

#### `## Grounding hunks`

Reviewer-scoped grounding hunks: `file:line` excerpts pulled from Wave 1A's grounding pass. Each hunk is filtered to those the reviewer's persona will actually cite.

Example shape — the brief contains an H2 `## Grounding hunks` heading followed by one H3 per hunk; each H3 is the `file:line-range` ref, and the H3 body is the language-tagged fenced code block of the source excerpt. For example, an H3 like `### src/superclaude/pm_agent/confidence.py:42-58` is followed by a ```` ```python ```` fenced block containing the verbatim source between lines 42 and 58. The same shape is used for test files, e.g., H3 `### tests/pm_agent/test_confidence.py:101-115` followed by the corresponding fenced Python block.

Each hunk preserves the `file:line` ref so the `evidence-validator` agent can re-Read it at the Wave 5 final gate.

**FR-1 implementor-list hunks.** When §6.1 step 3b (`codegraph_search` class candidates confirmed by Grep and Read when the index is usable, plus the best-effort Grep for `class .*\(<Base>\)` / `implements <Iface>`) enumerated the polymorphic surface of an abstract symbol the reviewer will cite, that implementor list is injected into this `## Grounding hunks` block as additional `file:line` H3 hunks (one per implementor site) so reviewers see the full abstract-symbol implementor set, not just the abstract declaration. The `file:line` hunk-shape convention is unchanged.

**FR-3 extended-info references.** When §6.1 step 4 (`codegraph_callers` rows and the referrer Grep) Read the referrers' call sites, the surrounding signatures and docstrings it Read are surfaced into the same grounding-hunks block alongside the plain `file:line` reference hunks — denser reference grounding without a new brief structure. The `reviewer_briefs_materialized` contract emission is unchanged.

**FR-4 verification-results hunk.** When §6.1 steps 5 and 5.5 ran the verification run, a grounding-hunk entry carrying the artifact-path ref `<output>/verify-logs/invocations.yaml` (the per-invocation `evidence_ref` array: `{cmd, exit_code, deviation_class, ...}`) is injected into this `## Grounding hunks` block for the **`qa`-persona** reviewer (persona-filtered — the qa reviewer owns the coverage/acceptance/verification surface). The artifact ref is preserved verbatim so the Wave-5 evidence-validator can re-Read it. This is an entry under the existing `## Grounding hunks` section — NOT a fourth brief section; the "exactly three sections" invariant is unchanged.

**D13 spec-body hunks (UC-1).** In UC-1 runs, the SPEC BODY ITSELF is injected into this `## Grounding hunks` block for the **`qa`-persona** reviewer (persona-filtered, the same FR-4 pattern: the qa reviewer owns the coverage/acceptance surface): whole-file as a single fenced hunk when the spec is 400 lines or fewer; otherwise per-section hunks (one H3 per top-level spec section) covering 100 percent of the spec body. Each hunk carries its `file:line-range` ref so the Wave-5 evidence-validator can re-Read it. The qa reviewer's persona instructions gain one line: "Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding." This is the recall backstop behind the Step 1B.0 two-pass extraction: even if Pass 2 under-extracts, one reviewer reads the source document rather than the matrix derived from it. An entry under the existing `## Grounding hunks` section, NOT a fourth brief section; the "exactly three sections" invariant is unchanged.

**FR-RSR.9 runtime-surface ledger hunk.** On a Tier-2 UC-2 run with a non-empty runtime-surface ledger, a grounding-hunk entry carrying the artifact-path ref `<output>/artifacts/runtime-surface-ledger.yaml` is injected into this `## Grounding hunks` block for the **`qa`-persona** reviewer (persona-filtered — the qa reviewer owns the coverage/acceptance/runtime-surface reachability surface). The artifact ref is preserved verbatim so the Wave-5 evidence-validator can re-Read the byte-preserved ledger. This is an entry under the existing `## Grounding hunks` section — NOT a fourth brief section; the "exactly three sections" invariant is unchanged. The `reviewer_briefs_materialized` contract emission is unchanged.

**Codegraph run-state entry (every persona).** The first entry of this `## Grounding hunks` block, before any H3 hunk, is one plain line `codegraph run state: index_state=<state> checked_at=<UTC> worktree_root=<abs path> projectPath=<abs path>`, copied from the Wave 0 readiness check (SKILL.md §6). The `reflect-reviewer` agent calls its codegraph tools only when `index_state=fresh`, passing that `projectPath`; otherwise it audits the supplied hunks with Read/Grep/Glob only. This is an entry under the existing `## Grounding hunks` section — NOT a fourth brief section; the "exactly three sections" invariant is unchanged.

#### `## Coverage slice`

The coverage-matrix slice containing **only the rows this reviewer is responsible for**. For UC-1, this is the requirement-to-card mapping subset; for UC-2, this is the tasklist-task-to-diff-hunk mapping subset.

Example shape:

```markdown
## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| REQ-014: confidence floor | C-04 | covered | confidence.py:42 |
| REQ-015: alternatives surface | C-05 | partial | confidence.py:71 |
```

### Contract emission

When Step 3B.0 completes, the contract emits `reviewer_briefs_materialized: <N>` (count of brief files written). Reviewer spawning Wave 3A reads each brief from disk; no in-memory state is shared between reviewers.

### Finding counts (contract 1.9.0)

The contract field `finding_counts: {blocking, label_high, medium, note}` is computed from the merged findings after the evidence validator. A shadow-panel reviewer's findings-v2 lines map as follows: severity CRITICAL counts as `label_high` (the panel has no HIGH label); a finding whose `blocking` flag is true counts as `blocking`; severity MAJOR with `blocking` false counts as `medium`; severity MINOR counts as `note`. On the legacy path the counts come from the Deviations-table grades instead: the label HIGH is `label_high`, and `Blocking (...)`, `Medium:` and `Note:` are `blocking`, `medium` and `note`.

---

## Composition

Reviewers are heterogeneous by model class, with persona supplied via the per-reviewer brief, to maximise representational diversity (per Topic 2 research, Wisdom of Silicon Crowd, LLM-TOPLA). **All reviewers are `reflect-reviewer` or a `reflect-reviewer-*` type, all with the same read-only tools** (so each inherits the L1 read-only allowlist and cannot mutate the repo under audit); the **Persona rotation** column below is the brief-supplied lens, NOT a distinct all-tools persona agent-type. The §4 Wave 0 alias-routing table clamps the count of reviewers started on a short name, the older list included; reviewers started by agent name are capped by the smaller of `--reviewers` and 3 (SKILL.md §4.3a D5).

### Executor-class exclusion rule (anti-self-confirmation, structural)

The *executor* (the agent whose work is under review) MUST NOT appear in the reviewer pool. Reflect resolves the executor's model class at Wave 0 step 0.5b (a new sub-step inserted between alias resolution and reviewer composition) from `--executor-model <class>` flag, the `EXECUTOR_MODEL_CLASS` env var, or — if neither is set — from the most-recent commit-author hint in the task log (heuristic; emit `executor_class_source: flag | env | log-heuristic | unknown` to telemetry). When the executor's class is in the candidate rotation, it is **removed** from the rotation; if removal drops reviewer count below the gate floor (N=2 minimum for T2), reflect emits `executor_exclusion_degraded: true` and degrades to T1 with WARN: `"executor class collides with reviewer pool; N=2 floor cannot be satisfied with disjoint set."` This rule extends the §11.3 disjoint-set principle (calibrator class disjoint from reviewer classes) to also separate **executor class from reviewer classes** — the three classes (executor, reviewers, calibrator) form a partition where collisions weaken the structural anti-self-confirmation guarantee.

When `executor_class_source == unknown` (no flag, no env var, no log hint), reflect proceeds with the standard rotation and emits `executor_class_resolved: false` + WARN: `"executor class not resolved — anti-self-confirmation guarantee weakened; pass --executor-model to enforce."` This is fail-open by design: missing executor identity is not a STOP condition, but the weakened guarantee is logged loudly.

### Reviewer rotation table

| Reviewer count | Model rotation (BEFORE executor-class removal) | Persona rotation |
|----------------|----------------|------------------|
| 2 (`--reviewers 2`) | sonnet, haiku | analyzer, qa |
| 3 (default) | sonnet, haiku, (qwen \| kimi \| deepseek if alias available; else opus) | analyzer, qa, refactorer |
| 3 with `--strategy enterprise` | sonnet, haiku, opus | analyzer, qa, architect |

### Post-removal logic

Post-removal: if the executor is `sonnet`, the N=3 default rotation becomes `haiku, (qwen|kimi|deepseek|opus)` and reflect adds the next-available class from the resolved alias set to restore N=3, or degrades to N=2 if no replacement is available. The N=2 minimum is hard — below it, T2 cannot fire (see executor-exclusion-degraded path above).

Concretely, post-removal proceeds in this order:

1. Resolve executor class from `--executor-model` / `EXECUTOR_MODEL_CLASS` / log heuristic.
2. Remove the matching class entry from the rotation table row for the requested N.
3. If post-removal count < N, attempt to backfill from the next available alias class (qwen, kimi, deepseek, opus — whichever is alias-resolvable and not already in the rotation).
4. If backfill fails to reach N, attempt to satisfy the N=2 floor.
5. If N=2 cannot be satisfied with a disjoint set, emit `executor_exclusion_degraded: true` and degrade to T1.

### Khan ICML 2024 judge-class collision avoidance

The merge judge in Wave 4 is `sc-adversarial-protocol`'s internal scoring; per Khan et al. ICML 2024 Oral, the judge being a *different* class than the debaters is the right default. The protocol does not pin a judge model — sc-adversarial owns that selection.

This means the three classes — **executor**, **reviewers**, and **calibrator/judge** — form a partition. Any collision among them weakens the structural anti-self-confirmation guarantee. Reflect enforces executor-vs-reviewer disjointness directly (via the exclusion rule above) and delegates reviewer-vs-judge disjointness to `sc-adversarial-protocol`'s judge selection.
