# Round 2 rebuttal: Variant C advocate

Citations: A/B/C mean `blind/variant-*.md`; R1/R2 mean the corresponding advocate files. Skill paths are relative to `src/superclaude/skills/sc-issue-protocol/`; installer paths are relative to `src/superclaude/cli/`.

## Steelman and responses to criticisms

**A's strongest case** is compatibility: an honest, separately labelled worker estimate preserves numeric consumers while reference evidence is evaluated. Its revised registry makes capability boundaries reviewable rather than claim-time improvisation (A-R2 D1–D5). **B's strongest case** is testing the complete shipping rule, including fallbacks, rather than approving a median-only experiment and deploying something else (B-R2 §2, D1).

I respond to every criticism of C, grouping repetitions across rounds:

- **Unreachable project table** (A-R1 a; B-R1 §Critique; both R2 D6): concede. Acquisition records can stay project-local; claim lookup must use the resolved skill folder, with repository/population checks. D6 replaces C's runtime project pointer.
- **Unreadable hours change bug routing** (A-R1 b; both R2 D3): concede the effect and withdraw the proposal. Independently checked `refs/claim.md:82`: unreadability precedes bug handling; `tests/skills/test_issue_protocol.py:905–907` explicitly pins that order. C acknowledged the fallback, but failed to separate its deliberate conservative policy from compatibility.
- **Capability is untestable judgment** (A-R1 c; B-R1 §Critique; both R2 D5): partly concede. C never required fresh boundary invention on every claim, but supplied no executable mapping. Adopt reviewed boundary descriptions plus deterministic path lookup, not folders alone.
- **Numberless pieces fail the requirement** (A-R1 d; B-R1 §Critique; both R2 D2): concede. I incorrectly required measurements for a forecast breakdown; the owner's requirement is per-piece hours (`stories/721.md`, Decided block). Independent worker estimates are legitimate if labelled, not disguised as measured allocations.
- **Coarse FRs and unnumbered decisions** (A-R1 e/f; B-R1 weaknesses 8): concede; split C's bundled checks into A-style atomic requirements and numbered decisions (A §9–10).
- **Unrefreshed counts/no analysis** (A-R1 weakness 7; B-R1 §Critique; B-R2 §2): concede the missed investigation. Use B's refreshed evidence with its R2 qualifications, not my stale disclaimer; those online counts remain B's measurements, not independently recounted here.
- **Median chosen before evaluation** (B-R1 §Critique): concede; D1 requires acceptance of the complete rule. Historical labels also cannot define training classes uncritically: recompute structural keys under one frozen registry/policy (B Risks; A-R2 response 4).
- **Pointer overengineering** (B-R1 weakness 9; both R2 D6): concede the runtime pointer is unnecessary for a git-versioned table. Counter the claim that reinstall is atomic: `install_skill.py:46–55` deletes the old folder before copying and can fail afterward. D6 keeps validation without inventing an installer redesign.

## Updated assessment

A now supplies a workable numeric contract, a reviewed capability registry, population guards and chronological replay; these answer my main R1 objections (A-R2 D1–D8). B improves the evidence by separating trivial probes, correcting the linkage denominator, and retaining the unrecorded-pre-claim/time-basis assumptions; my blanket wall-clock objection narrows accordingly (B-R2 §0). Neither empirical upper bounds nor historical label agreement alone establish active effort or anchoring causation (B RC2; B-R2 §0).

## Final paste-ready rules

### D1 — Headline

Until the complete reference-class rule passes the pre-registered acceptance gate, print the independent breakdown total as `Effort estimate`, explicitly labelled worker estimate; afterward print the approved primary-clock p50 for the most specific approved class reaching the floor. Try approved coarser keys; if all are thin or no admissible table/data exists, print the breakdown total with `no adopted reference class: worker breakdown total`, never claim it is measured evidence.

**Versus A/B:** agree with B's whole-rule gate; A's “p50 passes” must include fallbacks, not merely the median-only arm (B-R2 D1).

### D2 — Pieces

Every applicable piece carries finite nonnegative estimated hours, subsystem id, kind and scope rationale under `Effort breakdown (worker estimate, not measured)`; their arithmetic sum is `Total`. Produce these before class lookup, deny the worker table access, never allocate or scale the class statistic across pieces, and test that table-only changes leave pieces unchanged.

**Versus A/B:** agree with B-R2 D2, including identifiers; withdraw C's measurement-only restriction (C Script-readable contract).

### D3 — Unavailable

Do not emit a nonnumeric aggregate: reserve `unavailable` for evidence metadata and use D1's numeric fallback; malformed/missing aggregate inputs still follow the existing unreadable-input rule. Any proposal to route unavailable evidence differently requires explicit launch-policy approval and bug/feature fixtures.

**Versus A/B:** agree. With no explicit override, unreadable bugs and features both get `worktree`; readable bugs get `full`, and readable features follow complexity/hours (`refs/claim.md:82`; test above).

### D4 — Thin classes

After approved coarsening, print the class key, n, observed minimum–maximum and evidence gaps, but no median or quantiles below the frozen sample floor; this descriptive line never supplies the headline.

**Versus A/B:** agree; withdraw C's thin median because it would expose the very point statistic barred from routing (A/B-R2 D4; C Estimate method).

### D5 — Subsystems

A subsystem is a reviewed registry entry naming one capability and its contract/state boundary, with longest-prefix path mappings; source, supporting tests, docs, sync copies and mirrors share its id. Count distinct matched ids, allow multiple boundary entries within one folder, list/count unmatched paths as `unmapped:<top folder>`, and test those cases plus predicted-versus-completed-path counts.

**Versus A/B:** agree with their revised definitions; capability semantics belong in registry review, not ad hoc claim judgment (A-R2 D5; B-R2 D5).

### D6 — Publishing

Read the approved aggregate-only table from `<skill base>/data/`, never a project dataset path; publish reviewed git-versioned, hash-identifiable immutable snapshots, retaining raw records/rejects locally and naming schema, population, policies, date and source commit. Validate and pin the entire table once per claim, treat missing/invalid/unsupported tables as unavailable evidence under D1, and never rebuild during claiming or replace approved evidence with a failed generation.

**Versus A/B:** accept no runtime pointer, but reject “git is the atomic publish” as an installed-filesystem guarantee: delete-then-copy is observable (`install_skill.py:46–55`). Pinning validated content avoids mixed reads without expanding this issue into installer repair.

### D7 — Anchoring

The fixed-tier estimator receives only a validated facts projection and neutral definitions; all prose-bearing channels pass the same size/complexity/prior-hours scrub, and unapproved channels are inaccessible. Route-only information remains orchestrator-only; lookup receives structured scope, registry and approved table, while original estimates remain evaluator-only.

Channel rules (A-R2 D7; B-R2 D7; C Anchoring removal):

- **Issue title/body/comments, edit history, linked discussions:** scrub prior estimates; drop earlier claim/accuracy summaries whole.
- **Issue fields, labels, project metadata, iteration stories/plans:** exclude size/complexity metadata; sanitize necessary requirements excerpts.
- **Scout guesses, worker titles/descriptions, tier/fallback notes, dispatch prompts:** exclude routing explanations; add fallback notes only afterward.
- **Accuracy/analysis reports:** project facts only; remove depth markers and route-derived commentary (`refs/claim.md:56–60`).
- **Code/docs/comments, PR/commit titles/bodies, search/tool results:** supply verified scope excerpts, not unfiltered estimate-bearing prose.
- **Earlier run files, parent conversation, memory and other generated artifacts:** no inherited context or unrestricted retrieval; reconstruct the approved input afresh.

**Versus A:** extend its closed list to retrieval/context channels. **Versus B:** reject “labels need no rule”; today's absence of size labels cannot guarantee tomorrow's isolation (B-R2 D7). Test invariance across every channel, not just scout lines (C FR-5).

### D8 — Replay

Use rolling-origin evaluation: each training observation must have completed before the tested claim, with leave-one-out only a sensitivity analysis; pre-register minimum evaluable coverage and declare insufficient coverage `not evaluable`. Read historical code without checkout, reconstruct issue/comment versions at claim time from verified edit history and creation times, filter through D7, and exclude unreconstructible inputs from primary replay with explicit counts.

**Versus A/B:** agree with B's coverage guard; one successful edit-history example does not establish every historical version's availability (B-R2 §0, D8).

## Changed R1 verdicts

| Point | Old | New | Reason |
|---|---|---|---|
| C-001 | C median | D1 whole-rule gate/fallback | Avoid preselecting winner |
| C-008, X-001 | C nullable pieces | D2 numeric forecasts | Forecast is not measurement |
| C-007, X-003 | Installed/project combination | D6 installed-only lookup | Portability |
| C-012, X-004 | C thin median | D4 no point statistic | Avoid headline leakage |
| C-014 | C pointer safeguards | D6 git snapshot/validation | No runtime refresh needed |
| X-007 | Reference total only | Headline may equal piece total | D1 fallback |
| C-009 | Structural isolation plus fixture | D7 all-channel isolation | Context/retrieval also leak |

## C requirements still essential

- **Canonical keys, nullable authoritative hours, rejection accounting and reproducible bytes:** prevent incomplete evidence becoming zero or silently disappearing (C Data contract, FR-2–4).
- **Partial coverage cannot become authoritative active effort:** neither elapsed time nor a completion heartbeat fills missing sessions (C Back-test and operations).
- **Legacy/duplicate-aggregate validation and no re-claim escalation/restart:** preserve parser and permission safety independently of estimate quality (C FR-6, FR-10; test `test_issue_protocol.py:923–925`).

These were C's distinct requirements in the original variants; later adoption does not make them dispensable. No source changed and no tests ran; installer failure behavior was inspected, not exercised.
