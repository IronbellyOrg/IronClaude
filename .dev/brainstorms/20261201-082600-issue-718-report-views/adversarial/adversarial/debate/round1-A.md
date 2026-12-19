# Round 1: Advocate for Variant A (architect persona)

Round: 1. Variant defended: A (`blind/variant-A.md`). Lines re-read today (2026-12-01): techref 799, 801, 805, 809, 823; SPEC 253-264, 498-500, 786; `settle.sh:1035-1062`; `view.py:890-905`; `render.py:1-10`; `sanitize.py:1-48`; `terminal.py:170` (`def clip`); `tests/observe/` listing; seed brief (at `.dev/brainstorms/20261201-082600-issue-718-report-views/seed-brief.md`; the `../seed-brief.md` path one level above `adversarial/adversarial/` does not exist).

## Position Summary

Variant A is the best base for the merged spec because its structure is the one a later maintainer can extend: every D2 requirement is assigned to either a contract layer (specifiable and fixture-testable) or a wiring layer (gated), every gate has an id, a source and a per-item mapping, and every acceptance test says whether it can run today. That structure is exactly the seed's success criterion (seed-brief.md:41). A's real defects sit in D2 state wording and the D1 matching key; C's better rules for those drop into A's slots without restructuring A. The reverse (adding A's gate map, layer split, test placement and shared fixture to C's prose) is the larger edit.

## Steelman of B

B is the most economical honest spec. Its root-cause opening (PR 700 removed the skill, `report-entry` is absent, `settle.sh:1037` prints `why=surface_absent`) explains in one paragraph why every item is held, and its build order (#719, #716 C14, #720, D1, D2) is the only explicit sequence. It names the real field `human_assignee` (techref:805, re-read) and forbids guessing it from `assignees`, which closes a plausible implementer error. It treats the length cap as an owner input, which is exactly what SPEC:500 says ("owner fills the FR-80 allowlist and cap"). Its R-D3-4 identifies the one thing D3 adds beyond FR-46 and issue 719 (where the session lives), which is the fact that decides "closed by reference".

## Steelman of C

C is strongest on correctness of states and identity. R-D2-4 separates verified absence from failed or stale verification, so the display never asserts "no live session" without proof. R-D1-1 keys D1 on repository-qualified identity, which matches the archived file name `<owner>__<repo>__<N>.json` (techref:801, re-read) and the URL-based removal (techref:809). R-D2-3 reuses the exact-identity join already in `view.py:898-902` (re-read: "The join is exact ... no other session is ever listed or counted"). R-D2-7 keeps link validation apart from text cleaning, which is right because `sanitize.py:4-5` states markup safety is not its job and it validates no target. Its failure-compatibility gate (do not fake `report-entry`, `settle.sh:1037-1062`) and its D1 incomplete-result rule with valid entries still processed are precise. Declining to ask D3/D4 questions respects the owner's latest decision.

## Strengths Claimed

1. **Layer split as the organising rule.** A assigns R-D2-1 to R-D2-9 to the contract layer and R-D2-10 to R-D2-12 to the wiring layer (variant-A.md:48-68). The seed asks for exactly this separation (seed-brief.md:41); B and C state it only in passing.
2. **Gate map a restarter can compute from.** Eight gates with source and state, plus "D1 needs G1, G2 and G7; the D2 contract layer needs G3, G4, G5 and G7; the wiring layer also needs G6 and G8" (variant-A.md:90-101). C's five prose gates have no per-item mapping; B's table has no layer split.
3. **Extension seam that matches the codebase.** R-D2-9 puts content decisions in one `view.py` builder and layout in one `render.py` function, mirroring `render.py:3-5` ("It only lays out and truncates. Every status literal ... come from the View"). A new field is an allowlist line plus one builder change.
4. **Only mechanical answer to fixture drift.** One shared fixture file for the writer's tests and the display tests (variant-A.md:124). B lists drift as a risk only; C has no placement.
5. **Test placement that exists.** `tests/observe/` already holds `test_view.py`, `test_render.py`, `test_sanitize.py` (Glob, today). The "runnable today" column makes "nothing runs yet" visible per test.
6. **Only variant with a writer-absent detection method** (R-D2-8), the guard every variant needs (A-005).
7. **D1 read failure stated** (R-D1-5), following FR-44's three states (SPEC:255, re-read); B omits it for D1.
8. **Decision 6 answers a seed open question** (narrow or split, seed-brief.md:52) that B leaves to a risk bullet and C omits; the restore itself is left to issue 720 and not asked twice (variant-A.md:128).
9. **Safer D4 mechanism.** A one-way compare with any write needing its own go (R-D4-3), versus C's "apply approved changes, and repeat" which builds cross-repository writes into the mechanism.

## Weaknesses Identified in B and C

1. **B conflates folder states with session states.** B R-D2-6 attaches FR-44's three states (empty folder, zero rows, could not read; SPEC:255) to "a missing session". Those describe the entry source, not a session's liveness, and B has no display for a record that lacks an id or a reason (X-001).
2. **B has no D1 read-failure rule** (C-003) and **no writer-absent detection method** (C-008), so an implementer must guess the two guards that decide whether entries are hidden or shown.
3. **B's build order skips its own gates.** The order lists #719, C14, #720, D1, D2 (variant-B.md:78) but omits S5 and S12, which its own gate table requires for D1 and D2 (variant-B.md:73), and it puts D2 after D1 even though an observer-hosted D2 does not need D1.
4. **B Decision 4 asks a self-answered question.** "Who fills the FR-80 allowlist and cap?" is answered by SPEC:500 ("owner fills"); only the timing is open. B Decision 3 also bundles D3 and D4, whose answer lines differ.
5. **C authorises held work without an owner go.** "Current work may define fixtures and expected outcomes" (variant-C.md:69) and R-D2-1 "Define the consumer contract now" sit against the seed constraint "C14 first" (seed-brief.md:33) and the owner's park. A routes the same question to the owner (Decision 2).
6. **C's consumer contract risks a second format.** R-D2-1 lists consumer-side fields (issue identity, title, assignee information, session identities, absence evidence) before C14 exists, which is the drift FR-48's single-writer rule (SPEC:259) is meant to prevent.
7. **C leaves seed questions unanswered.** The seed asks whether D3 is closed by reference and whether D4 is meaningful (seed-brief.md:49-50) and requires every needed decision to be listed once (seed-brief.md:42). C's "Do not ask new D3/D4 questions now" records no recommendation for either; A records one and recommends no change.
8. **C's proposed caps are unsourced.** 256 and 1,024 come from no cited file; SPEC:500 makes the cap the owner's.
9. **C has no test placement, no extension seam and no per-item gate map**, so its requirements are harder to maintain once work restarts.

## Concessions

1. **X-001 and C-005: C is right.** A's "no live session: unknown" (R-D2-6) asserts absence when the record proves nothing, and A has no state for a failed liveness read. C's "session availability unknown" should replace it.
2. **C-002: C is right.** A's D1 key ("an entry exists in `orchestrated/`") leaves the identity implicit. The archive already keys files by owner, repo and number (techref:801) and removes by URL (techref:809); the merge should state repository-qualified identity.
3. **C-006: C is right.** A never says how sessions are matched or that a link target is validated separately from cleaning; C's exact join (`view.py:898-902`) and link validation belong in the merge.
4. **A's R-D2-8 detection method is weak.** File presence does not prove the writer exists: techref:805 says "tests build entries by hand" and techref:806 says `move_to_closed` writes closed entries. A writer-set marker in the C14 record (UNVERIFIED that C14 has one) or closeout's own probe (`settle.sh:1037`) would be sounder.
5. **C-007: B is right.** A cites `terminal.clip` (exists at `terminal.py:170`), but that is a column cut, not the FR-80 block-field length cap the owner fills (SPEC:263, 500). A conflates the two.
6. **U-006: B is better on the assignee.** A's R-D2-7 does not name `human_assignee` (techref:805) or forbid inferring it from `assignees`.
7. **C-004: C is better.** Waiting-decision continuity deserves its own requirement and test, not only a risk row (RK-6).
8. A is the longest variant, and six owner decisions is more than the owner needs now; Decisions 5 and 6 could be held until issue 720 is decided. Gate G8 (C8 integration) content is UNVERIFIED.

## Shared Assumptions

- **A-001: QUALIFY.** The archived entry contract already carried `human_assignee`, `orchestrator{}`, `worker{}` and `session_status` (techref:805), so the fields are likely, but C14's own list is not in this checkout, so D2 must stay gated on C14 (A's G4) rather than assume them.
- **A-002: QUALIFY.** The `orchestrated/`, `closed/`, `info/` layout is documented (techref:801, 809) but FR-46 makes the state path per-user (SPEC:257), so the root will not return unchanged; requirements should name folders relative to the per-user state root, as A's R-D2-11 does.
- **A-003: QUALIFY.** No variant may assume a Yes: SPEC:786 says a No drops or rewrites FR-45, FR-46 and FR-48, so the merge must say D1 becomes moot and D2 re-targets on a No, while the question itself stays with issue 720.
- **A-004: ACCEPT.** The observer already owns cleaning and literal rendering (`sanitize.py:1-6`, `render.py:1-10`) and FR-80 speaks of "observer entry fields" (SPEC:263), so it is the right host, still put to the owner as a recommendation.
- **A-005: QUALIFY.** The guard is required, but no variant's method is sound yet: file presence is defeated by hand-built and `move_to_closed` entries (techref:805-806), so the merge should require a writer-set marker or the closeout probe, fixed once C14 lands.
- **A-006: ACCEPT.** The seed asks for a spec of the held items (seed-brief.md:40-41) and a spec changes no code; the risk is only in what the spec authorises, which A's Decision 2 keeps on hold.

## Per-Point Table

| Point | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | A | 70% | A's test table carries requirement ids, a "runnable today" column and a kind; B has no mapping; C maps ids but gives no runnability per test. |
| S-002 | A | 70% | Only A maps each gate to each item and layer (variant-A.md:101); C's five gates are prose with no mapping. |
| S-003 | A | 60% | A gives full context and answer lines per decision; C's "ask only the next applicable one" sequencing is good and should be merged in. |
| S-004 | A | 65% | A's risk table ranks likelihood and ties each mitigation to requirement ids; B's bullets are unranked. |
| S-005 | TIE | 55% | A's short citations are readable, C's absolute evidence paths are unambiguous; neither changes a decision. |
| C-001 | A | 65% | A's contract/wiring split plus an owner go matches seed-brief.md:41 without starting held work. |
| C-002 | C | 80% | Repository-qualified identity matches the archived `<owner>__<repo>__<N>.json` key (techref:801). |
| C-003 | C | 65% | C adds that valid unrelated entries are still processed, which A's "exclude nothing" lacks. |
| C-004 | C | 60% | C's own requirement and test (R-D1-5, AT-2) make continuity checkable; A has only RK-6. |
| C-005 | C | 80% | C separates verified absence from unknown and stale reads; A and B do not. |
| C-006 | C | 75% | Exact-identity join (`view.py:898-902`) and link validation separate from `sanitize` (`sanitize.py:4-5`). |
| C-007 | B | 60% | SPEC:500 makes the cap the owner's; A conflates it with column clipping, C invents numbers. |
| C-008 | A | 60% | Only A names a detection method, though it needs the fix in Concession 4. |
| C-009 | A | 60% | A answers the seed's D3/D4 questions (seed-brief.md:49-50) while recommending no status change. |
| C-010 | A | 70% | A's one-way compare keeps writes to another repository behind a separate go; C builds them into the mechanism. |
| C-011 | A | 70% | Only A turns the seed's narrow-or-split question (seed-brief.md:52) into a decision block. |
| C-012 | A | 55% | The restore belongs to issue 720 (SPEC:786); A avoids asking it twice, though C's conditional framing is reasonable. |
| C-013 | A | 75% | `tests/observe/` exists with view, render and sanitize tests, and A's shared fixture prevents drift. |
| C-014 | B | 55% | B's R-D3-4 names what D3 adds beyond FR-46 and #719, which decides the closed-by-reference question. |
| X-001 | C | 85% | "no live session: unknown" asserts absence without proof; C's "session availability unknown" does not. |
| X-002 | A | 70% | The seed says C14 first (seed-brief.md:33) and the owner parked the tool; A asks before any fixture work, C pre-authorises it. |
| X-003 | A | 60% | Seed success criterion requires each needed decision listed once (seed-brief.md:42); A lists them with "defer" recommendations. |
| A-001 | B | 55% | B ties the assignee to the verified `human_assignee` field (techref:805); all three still mark C14 UNVERIFIED. |
| A-002 | A | 60% | A's R-D2-11 reads from the FR-46 per-user state path (SPEC:257) instead of assuming the old root. |
| A-003 | TIE | 55% | All three make D1/D2 conditional on the restore and none states the No branch from SPEC:786. |
| A-004 | A | 65% | A gives the reasons (sanitize, render, FR-80 wording) and a decision block; B and C only lean. |
| A-005 | A | 55% | A is the only variant with a stated guard, but it needs a writer marker or probe to be sound. |
| A-006 | A | 60% | A's layer split plus Decision 2 makes clear what the spec authorises and what stays held. |
