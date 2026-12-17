# Round 1 statement, advocate for V2 (Decide as a skill that integrates the engine)

Inputs read 2026-11-27: V1 (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/adversarial/variant-1-sonnet-architect.md`), the diff analysis (same folder, `diff-analysis.md`), and the dependency assessment (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/dependency-assessment-520-549.md`). Codes: X-nnn is a contradiction row, C-nnn a content-difference row, A-nnn a shared assumption, all from the diff analysis. Issue 520 is Centralized Review Panel, issue 549 is Review-Panel Merged Efforts (both open, 0 of 14 boxes ticked). The Opus model is not used.

## 1. Position summary
The assessment changes my recommendation. I moved from "Option S, 70 percent" to a synthesis, "skill-led first slice, engine edits filed under 549 and kept additive", at 60 percent. The assessment judges the dependence on 520 and 549 soft (section E), so my claim that Option I "waits on five engine changes" was too strong. It also shows two things that still hurt V1: three of the five changes have no home in the plan (per-card digests, per-card repair cap, gateway dispatch), and the stage list collides with planned step M1-12 and with pinned tests. What survives of Option S is the first slice: the assessment's own list of "earliest work that needs no engine change" is the skill folder I proposed. The owner's direction (Decide is an engine module) is the end state; the debate is about order and about what the first pull request touches.

## 2. Steelman of V1
V1's strongest version, in my words. The end state is one shared core with thin modules, which the owner approved on 2026-11-14 (assessment A, comment on 549). The engine edits Decide needs are small and additive: a `decide` entry in the lens tuple works today, and the quote check is a function lift with a parameter (assessment E). The seven new components cost the same either way, so the real choice is five mirrored pieces, dispatch and the interface (V1 section 9). A CLI line, `superclaude review decide pack`, is a contract that a skill, an agent with a shell, and a person in a pre-commit hook can all use with no Claude session (V1 section 3). One package version removes skew between skill and CLI. Each edit ships with a test that the default 9-state manifest and the 3 lenses are byte-identical (V1 section 5, contribution U-001). V1 also offers an interim hybrid: the first pull request touches only the module list and keeps Decide's own stage list and quote check until engine edits merge (U-003), and V1 names its own weakness (unowned engine edits) with a cheap control. That hybrid is close to what I want.

## 3. Strengths claimed
1. **Only 2 of the 5 engine changes are near-free, and 3 have no plan home.** Assessment D: the `decide` lens is a tuple entry today; the quote check needs a hard-fail parameter against a plan that "flags, drops nothing" (M1-21); the per-card repair cap is "not planned"; per-card digests are "not planned"; gateway dispatch is "deliberately undefined" (owner item O-2, open). So Decide-first edits are Decide-owned work, not engine progress.
2. **The stage list collides with live plans and pinned tests.** `STATES` (`manifest.py` lines 39 to 49) is pinned by `test_review_manifest.py` and read by an exit script over 13 recorded manifests; the plan's M1-12 changes the same list; five branch layouts A to E are unchosen (assessment E, risks 1 and 2). A skill touches none of that.
3. **The trust-bearing scripts need no engine.** The assessment's "earliest Decide work that needs no engine change" lists the agent files, claim schema, renderer, `decide_check.py` subcommands, blind-reader scoring and `models.jsonl`. These are the parts that decide whether a card is done.
4. **Data integrity is specified in V2 and silent in V1.** Atomic writes, `run.lock`, per-card digest and revision, resume from stage files, and a fail-closed engine schema check (V2 section 3; diff rows S-004, U-011, U-012). V1 leans on the engine manifest's hash chain, but its stage list is the part Decide must change.
5. **V1's claim that the engine fixes dispatch for everyone has no plan step.** The plan keeps gateway `launch: {}` on purpose (assessment D row 5). Evals need a working mechanism sooner (V2 section 8), and its proof is evidence the engine will need.
6. **Governance.** 549 is the owner's tracker. A skill-led slice plus a short issue under 549 naming the two small engine edits keeps the owner's tracker the single record (assessment E risk 4).

## 4. Weaknesses in V1
1. **"Three edits" undercounts.** V1 section 4 lists stage list, lens registry, and quote check plus repair cap; dispatch appears only in section 7 and per-card digests nowhere. The assessment and the source list five (X-003).
2. **The interim hybrid contradicts V1's divergence argument.** V1 section 9 keeps Decide's own stage list and quote check inside `review/decide/` until engine edits merge. That is a copy awaiting reconciliation, the exact cost V1 section 5 charges to Option S.
3. **"Lift `_check`" hides a behaviour difference.** The plan's citation step flags and cannot block; Decide needs a hard fail (assessment D row 3; A-007). A shared function needs a parameter and a decision on who owns it.
4. **The byte-identical guard is too narrow.** Default output of the 9-state manifest is not the only pinned thing; old recorded manifests must stay valid (assessment E, change 1). The guard must cover those.
5. **The divergence evidence is weak.** V1 cites D11 and D12 as defects "rediscovered in each copy", but D11 lives in the resolver that both options call, and the owner told us to ignore D11 for now.
6. **"Skew between skill and CLI" is inferred, not observed** (V1 section 3, R-29). Both options rely on installed state (X-010).
7. **V1's migration claim rests on a wrong premise.** It says callers will have learned a script path (V1 section 8). V2's contract is `/sc:decide` plus `request.json` and `result.json`, not the script path (A-011).
8. **"Works with no Claude session" is true only for the deterministic subset.** V1 admits the CLI cannot launch agents (section 9, item 5; A-010). Option S can expose the same subset by script.

## 5. Concessions
- **I overstated the dependence.** "Waits on five engine changes" (V2 section 1 and 5) is wrong as written. The assessment says soft: the lens entry is possible now, and only the stage list is partial. Time to first Decide is not bounded by 520 and 549 closing (X-001, X-002).
- **I said "no owner today" as if that blocked Option I.** The Decide build can own small edits (V1 is right on X-004), but they should be filed under 549.
- **My count of mirrored pieces was wrong.** The audit's 14 split 2, 4, 1, 7; my "5 mirrors" counted the identity record twice.
- **Copies drift, and my control is unbuilt.** The contract test and `refs/engine-copies.md` are proposals; a permanent fork remains my main weakness.
- **A CLI contract helps callers with no session.** V1 has a real point for pre-commit and CI use. My flip condition 4 is therefore partly met for the deterministic checks.
- **My migration claim depends on A-011.** S to I is cheap only if callers key on `/sc:decide` and the schemas.
- **My 70 percent was too high.** Revised: 60 percent for the synthesis, and about 45 percent for pure Option S. Revised flip evidence: the first engine PR for the tuple entry and quote-check parameter merging within a week would move me to V1.

## 6. Shared-assumption responses
| A-NNN | Response | One line |
|---|---|---|
| A-001 | QUALIFY | Stable only for `panel resolve` and manifest, and only with a fail-closed schema check |
| A-002 | ACCEPT | Agents without a shell get the result from the parent under either option |
| A-003 | QUALIFY | Holds only if the owner acknowledges the edits under 549; nobody is assigned today |
| A-004 | ACCEPT | Both papers version by schema string; callers must honor it |
| A-005 | REJECT | Assessment: M1-04 moves lenses and M1-12 changes the stage list; seams may be reshaped |
| A-006 | ACCEPT | Correct buckets are 2, 4, 1, 7 which add to 14; the source double counted |
| A-007 | QUALIFY | Shareable only with a hard-fail parameter; the plan's check flags and drops nothing |
| A-008 | REJECT | Assessment: the gate measures reflect panel quality, not manifest or lens code; I drop that argument |
| A-009 | QUALIFY | Both options depend on installed state; skew is unobserved; the adapter check limits damage |
| A-010 | ACCEPT | A CLI cannot launch agents; the runner needs the Agent tool |
| A-011 | QUALIFY | True only if callers key on `/sc:decide` and schemas, not on script paths or one CLI line |
| A-012 | ACCEPT | Alias-only agent files work; the eval route stays UNVERIFIED until a pilot |
| A-013 | REJECT | Assessment risks 1 and 2: pinned tests and golden-file conflicts across parallel branches |
| A-014 | REJECT | Assessment governance risk: a Decide slice must be filed under 549 |
| A-015 | ACCEPT | Unverified for both; both fall back to the parent running Decide |
| A-016 | QUALIFY | Accept as the owner's direction; the evidence supports order of work, not the end state |

## 7. Votes
Winner values: V1, V2, or syn (a synthesis of both). Reasons are at most 8 words.

| id | winner | reason | confidence % |
|---|---|---|---|
| X-001 | syn | Dependence is soft, neither five gates nor none | 85 |
| X-002 | V1 | Decide need not wait for closure | 70 |
| X-003 | V2 | Five changes, matching assessment and source | 80 |
| X-004 | syn | Decide owns edits; file them under 549 | 70 |
| X-005 | syn | Depends on caller contract; keep schemas stable | 60 |
| X-006 | syn | Same fact; skew and blast radius both real | 55 |
| X-007 | V2 | Plan has no dispatch step for gateway | 65 |
| X-008 | syn | Gate irrelevant to seams; both arguments weak | 60 |
| X-009 | syn | Re-check needs Bash only; pipeline needs session | 55 |
| X-010 | syn | Both depend on installed state | 70 |
| X-011 | syn | Copies small but resume logic not trivial | 55 |
| X-012 | V1 | Byte-identical guard handles regression, if widened | 60 |
| X-013 | syn | Role map is data under either option | 75 |
| X-014 | syn | Tuple entry now, registry later | 80 |
| C-001 | syn | CLI line for checks, skill for pipeline | 60 |
| C-002 | V2 | Runner needs Agent tool; file hand-off | 65 |
| C-003 | syn | Both entries; CLI works without session | 65 |
| C-004 | syn | Package version plus schema strings together | 60 |
| C-005 | syn | Assessment says soft dependence | 85 |
| C-006 | syn | Neither estimates; skill slice starts earliest | 70 |
| C-007 | V2 | Assessment lists skill-folder scripts first | 65 |
| C-008 | V2 | Five changes counted, matches assessment | 80 |
| C-009 | V2 | Pinned tests and collisions; adapter shields | 60 |
| C-010 | syn | Copies real; register plus contract test | 60 |
| C-011 | syn | Byte-identical tests plus 23 pinned files | 70 |
| C-012 | syn | Same coverage; test unchanged by either | 80 |
| C-013 | syn | Union of both mutation and replay sets | 65 |
| C-014 | syn | Own models.jsonl now; engine launch later | 55 |
| C-015 | V1 | Concrete arithmetic and INVALID rule | 60 |
| C-016 | syn | Depends on A-011; keep schemas stable | 60 |
| C-017 | syn | Package suite and folder boundary both help | 60 |
| C-018 | syn | Union of failure modes covers more | 70 |
| C-019 | syn | Flip conditions mostly unmet; synthesis fits | 60 |
| C-020 | syn | Both right once counts corrected | 75 |
| C-021 | V1 | V1 names S's weak point sharply | 60 |
| C-022 | V2 | Owner direction is not evidence | 60 |
