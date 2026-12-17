# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2 debate rounds plus Round 2.5 (invariant probe); no Round 3 (depth is not deep)
- Blind mode: on (advocates saw variants labelled A, B, C with model names stripped)
- Convergence threshold: 0.75 (flag value). Result: 0.79 decided-points score, 1.00 formula score (see Convergence Assessment)
- Focus areas: all
- Advocate count: 3 (A architect, B analyzer, C backend). Advocate C's first Round 1 attempt did not write its file (its agent definition forbids writing report files); it was retried once with a general-purpose agent and then wrote `debate/round1-C.md`.
- Source files: `debate/round1-A.md`, `round1-B.md`, `round1-C.md`, `round2-A.md`, `round2-B.md`, `round2-C.md`, `debate/consensus-and-tally.md`, `invariant-probe.md`. The full text of each round is reproduced below.

---

## Round 1: Advocate Statements

### Variant A Advocate

#### Round 1: Advocate for Variant A (architect persona)

Round: 1. Variant defended: A (`blind/variant-A.md`). Lines re-read today (2026-12-01): techref 799, 801, 805, 809, 823; SPEC 253-264, 498-500, 786; `settle.sh:1035-1062`; `view.py:890-905`; `render.py:1-10`; `sanitize.py:1-48`; `terminal.py:170` (`def clip`); `tests/observe/` listing; seed brief (at `.dev/brainstorms/20261201-082600-issue-718-report-views/seed-brief.md`; the `../seed-brief.md` path one level above `adversarial/adversarial/` does not exist).

##### Position Summary

Variant A is the best base for the merged spec because its structure is the one a later maintainer can extend: every D2 requirement is assigned to either a contract layer (specifiable and fixture-testable) or a wiring layer (gated), every gate has an id, a source and a per-item mapping, and every acceptance test says whether it can run today. That structure is exactly the seed's success criterion (seed-brief.md:41). A's real defects sit in D2 state wording and the D1 matching key; C's better rules for those drop into A's slots without restructuring A. The reverse (adding A's gate map, layer split, test placement and shared fixture to C's prose) is the larger edit.

##### Steelman of B

B is the most economical honest spec. Its root-cause opening (PR 700 removed the skill, `report-entry` is absent, `settle.sh:1037` prints `why=surface_absent`) explains in one paragraph why every item is held, and its build order (#719, #716 C14, #720, D1, D2) is the only explicit sequence. It names the real field `human_assignee` (techref:805, re-read) and forbids guessing it from `assignees`, which closes a plausible implementer error. It treats the length cap as an owner input, which is exactly what SPEC:500 says ("owner fills the FR-80 allowlist and cap"). Its R-D3-4 identifies the one thing D3 adds beyond FR-46 and issue 719 (where the session lives), which is the fact that decides "closed by reference".

##### Steelman of C

C is strongest on correctness of states and identity. R-D2-4 separates verified absence from failed or stale verification, so the display never asserts "no live session" without proof. R-D1-1 keys D1 on repository-qualified identity, which matches the archived file name `<owner>__<repo>__<N>.json` (techref:801, re-read) and the URL-based removal (techref:809). R-D2-3 reuses the exact-identity join already in `view.py:898-902` (re-read: "The join is exact ... no other session is ever listed or counted"). R-D2-7 keeps link validation apart from text cleaning, which is right because `sanitize.py:4-5` states markup safety is not its job and it validates no target. Its failure-compatibility gate (do not fake `report-entry`, `settle.sh:1037-1062`) and its D1 incomplete-result rule with valid entries still processed are precise. Declining to ask D3/D4 questions respects the owner's latest decision.

##### Strengths Claimed

1. **Layer split as the organising rule.** A assigns R-D2-1 to R-D2-9 to the contract layer and R-D2-10 to R-D2-12 to the wiring layer (variant-A.md:48-68). The seed asks for exactly this separation (seed-brief.md:41); B and C state it only in passing.
2. **Gate map a restarter can compute from.** Eight gates with source and state, plus "D1 needs G1, G2 and G7; the D2 contract layer needs G3, G4, G5 and G7; the wiring layer also needs G6 and G8" (variant-A.md:90-101). C's five prose gates have no per-item mapping; B's table has no layer split.
3. **Extension seam that matches the codebase.** R-D2-9 puts content decisions in one `view.py` builder and layout in one `render.py` function, mirroring `render.py:3-5` ("It only lays out and truncates. Every status literal ... come from the View"). A new field is an allowlist line plus one builder change.
4. **Only mechanical answer to fixture drift.** One shared fixture file for the writer's tests and the display tests (variant-A.md:124). B lists drift as a risk only; C has no placement.
5. **Test placement that exists.** `tests/observe/` already holds `test_view.py`, `test_render.py`, `test_sanitize.py` (Glob, today). The "runnable today" column makes "nothing runs yet" visible per test.
6. **Only variant with a writer-absent detection method** (R-D2-8), the guard every variant needs (A-005).
7. **D1 read failure stated** (R-D1-5), following FR-44's three states (SPEC:255, re-read); B omits it for D1.
8. **Decision 6 answers a seed open question** (narrow or split, seed-brief.md:52) that B leaves to a risk bullet and C omits; the restore itself is left to issue 720 and not asked twice (variant-A.md:128).
9. **Safer D4 mechanism.** A one-way compare with any write needing its own go (R-D4-3), versus C's "apply approved changes, and repeat" which builds cross-repository writes into the mechanism.

##### Weaknesses Identified in B and C

1. **B conflates folder states with session states.** B R-D2-6 attaches FR-44's three states (empty folder, zero rows, could not read; SPEC:255) to "a missing session". Those describe the entry source, not a session's liveness, and B has no display for a record that lacks an id or a reason (X-001).
2. **B has no D1 read-failure rule** (C-003) and **no writer-absent detection method** (C-008), so an implementer must guess the two guards that decide whether entries are hidden or shown.
3. **B's build order skips its own gates.** The order lists #719, C14, #720, D1, D2 (variant-B.md:78) but omits S5 and S12, which its own gate table requires for D1 and D2 (variant-B.md:73), and it puts D2 after D1 even though an observer-hosted D2 does not need D1.
4. **B Decision 4 asks a self-answered question.** "Who fills the FR-80 allowlist and cap?" is answered by SPEC:500 ("owner fills"); only the timing is open. B Decision 3 also bundles D3 and D4, whose answer lines differ.
5. **C authorises held work without an owner go.** "Current work may define fixtures and expected outcomes" (variant-C.md:69) and R-D2-1 "Define the consumer contract now" sit against the seed constraint "C14 first" (seed-brief.md:33) and the owner's park. A routes the same question to the owner (Decision 2).
6. **C's consumer contract risks a second format.** R-D2-1 lists consumer-side fields (issue identity, title, assignee information, session identities, absence evidence) before C14 exists, which is the drift FR-48's single-writer rule (SPEC:259) is meant to prevent.
7. **C leaves seed questions unanswered.** The seed asks whether D3 is closed by reference and whether D4 is meaningful (seed-brief.md:49-50) and requires every needed decision to be listed once (seed-brief.md:42). C's "Do not ask new D3/D4 questions now" records no recommendation for either; A records one and recommends no change.
8. **C's proposed caps are unsourced.** 256 and 1,024 come from no cited file; SPEC:500 makes the cap the owner's.
9. **C has no test placement, no extension seam and no per-item gate map**, so its requirements are harder to maintain once work restarts.

##### Concessions

1. **X-001 and C-005: C is right.** A's "no live session: unknown" (R-D2-6) asserts absence when the record proves nothing, and A has no state for a failed liveness read. C's "session availability unknown" should replace it.
2. **C-002: C is right.** A's D1 key ("an entry exists in `orchestrated/`") leaves the identity implicit. The archive already keys files by owner, repo and number (techref:801) and removes by URL (techref:809); the merge should state repository-qualified identity.
3. **C-006: C is right.** A never says how sessions are matched or that a link target is validated separately from cleaning; C's exact join (`view.py:898-902`) and link validation belong in the merge.
4. **A's R-D2-8 detection method is weak.** File presence does not prove the writer exists: techref:805 says "tests build entries by hand" and techref:806 says `move_to_closed` writes closed entries. A writer-set marker in the C14 record (UNVERIFIED that C14 has one) or closeout's own probe (`settle.sh:1037`) would be sounder.
5. **C-007: B is right.** A cites `terminal.clip` (exists at `terminal.py:170`), but that is a column cut, not the FR-80 block-field length cap the owner fills (SPEC:263, 500). A conflates the two.
6. **U-006: B is better on the assignee.** A's R-D2-7 does not name `human_assignee` (techref:805) or forbid inferring it from `assignees`.
7. **C-004: C is better.** Waiting-decision continuity deserves its own requirement and test, not only a risk row (RK-6).
8. A is the longest variant, and six owner decisions is more than the owner needs now; Decisions 5 and 6 could be held until issue 720 is decided. Gate G8 (C8 integration) content is UNVERIFIED.

##### Shared Assumptions

- **A-001: QUALIFY.** The archived entry contract already carried `human_assignee`, `orchestrator{}`, `worker{}` and `session_status` (techref:805), so the fields are likely, but C14's own list is not in this checkout, so D2 must stay gated on C14 (A's G4) rather than assume them.
- **A-002: QUALIFY.** The `orchestrated/`, `closed/`, `info/` layout is documented (techref:801, 809) but FR-46 makes the state path per-user (SPEC:257), so the root will not return unchanged; requirements should name folders relative to the per-user state root, as A's R-D2-11 does.
- **A-003: QUALIFY.** No variant may assume a Yes: SPEC:786 says a No drops or rewrites FR-45, FR-46 and FR-48, so the merge must say D1 becomes moot and D2 re-targets on a No, while the question itself stays with issue 720.
- **A-004: ACCEPT.** The observer already owns cleaning and literal rendering (`sanitize.py:1-6`, `render.py:1-10`) and FR-80 speaks of "observer entry fields" (SPEC:263), so it is the right host, still put to the owner as a recommendation.
- **A-005: QUALIFY.** The guard is required, but no variant's method is sound yet: file presence is defeated by hand-built and `move_to_closed` entries (techref:805-806), so the merge should require a writer-set marker or the closeout probe, fixed once C14 lands.
- **A-006: ACCEPT.** The seed asks for a spec of the held items (seed-brief.md:40-41) and a spec changes no code; the risk is only in what the spec authorises, which A's Decision 2 keeps on hold.

##### Per-Point Table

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

### Variant B Advocate

#### Round 1: Advocate for Variant B

Repo root: /home/coder/workspaces/worktrees/IronClaude/issue-718. Lines re-read this session (all hold): techref 799, 805, 809, 823; SPEC 255, 257, 259, 263, 500, 786; `settle.sh:1037-1042`; `view.py:896-903` (docstring of the exact join, so C's 898-902 citation is right); `render.py:1-10`. Not read: archived `exclude.py` (UNVERIFIED), the issue-716 C14 record (UNVERIFIED for every variant), `sanitize.py` and `parse.py` bodies (only cited by others).

##### Position Summary

B is the smallest variant that still answers every item the seed brief asks for (`seed-brief.md:38-43`): status, what would be built, acceptance test, hard dependencies and restart trigger for D1 to D4. Its distinctive value is the root cause. PR 700 removed the skill, and the writer `report-entry` is absent (`settle.sh:1037-1039` prints `why=surface_absent`), so every item is held for a concrete reason, and the build order (#719, #716 C14, #720, D1, D2) falls out of it. Its conditional "SHALL means when un-parked" wording is the safest reading of the owner's 2026-11-22 hold.

B is also the least complete. It lacks C's evidence-state model and repository-qualified key, and A's test table, gate mapping and placement decision. I argue B's core is right and concede the gaps below.

##### Steelman of A

A is the most disciplined document. It splits each item into a contract layer (fixture-testable) and a wiring layer (gated), so it can say what is specifiable today without starting anything, which is what the seed asks for (`seed-brief.md:40-41`). It gives an extension seam (one view builder, one render function, matching `render.py:1-6`), a shared fixture between the writer's tests and the display tests so they cannot drift, a gate table with per-item mapping, and a risk table with likelihood and effect. It also names a way to narrow or split issue 718 (seed open question 6). It gets right that the restore decision belongs to #720 and is not asked twice.

##### Steelman of C

C has the best model of what a display may claim. It separates current, stale, absent and unknown evidence, so a failed read never shows "no live session". It keys D1 by repository-qualified identity, keeps link validation apart from sanitising, matches sessions by exact id (citing `view.py:898-902`, the docstring "The join is exact"), and gives waiting-decision continuity its own requirement and test. Its absolute-path evidence lines are easy to check. It refuses to invent a second writer, API or database.

##### Strengths Claimed

1. Root-cause framing is verified. SPEC:786 (restore still undecided), `settle.sh:1037` (probe and escalate) and techref:799/809 (server, `exclude.py`) all say what B says. A and C list the same facts but do not derive the order from them. B's order (#719, C14, #720, D1, D2) is the only explicit sequence, and it matches SPEC:500 (S16 waits on S5 and S12).
2. B names `human_assignee` and bans guessing it from `assignees`. Techref:805 lists both `assignees` and `human_assignee` as separate entry fields, so the confusion risk is real. A and C leave the field vague ("human-assignee information", C R-D2-1).
3. B's `session_id`-only rule (R-D2-2, citing FR-46 at SPEC:257) puts the "no person-specific value, no full URL" constraint on the record itself, which is the safest place for it.
4. B treats the `orca://session/<id>` string correctly (R-D2-8): techref:809 shows it only as something `exclude.py` removes, which does not prove Orca opens it. A also says this; C says it indirectly. B ties it to the seed's "click-to-open does not exist".
5. B is honest about what it did not read (OA-25a, line 891 drift, who made owner ruling 1) and it re-read only four techref lines, saying so.
6. B asks the owner the fewest questions, and each of its four is one the owner must answer. It does not ask what a recommendation already settles (A's Decision 5 recommends not answering).
7. Conditional wording means no requirement can be read as un-parking, so no clause contradicts the 2026-11-22 owner position (`seed-brief.md:43`).

##### Weaknesses Identified in A and C

1. A, R-D2-6 and R-D2-8 (C-005, X-001): "no live session: unknown" is shown when there is no id or no reason. That text still claims there is no session when the truth is "not known". C's separate "session availability unknown" fixes this; A's does not.
2. A, R-D2-8 (C-008, A-005): "decides from the presence of entry files with C14's shape" cannot tell a missing writer from a writer with no entries yet, and C14's shape is unknown (A's own R-D2-1). It looks like a method but is a guess.
3. A, Decision 5 asks what "IronFlow copy" means while recommending "do not answer now". The seed rule is to ask only what the owner must decide. Decision 2 asks the owner to approve work on a held item that A's own text says "may need rewriting"; it adds one more question.
4. A, AT-D2-1 to 6 use "fixtures in C14's shape" while C14's field list was not found (A R-D2-1). The tests are runnable only against invented shapes. B says the same about fixtures (Risks) but does not pretend they are ready.
5. A and B share the weakness C-002 shows: R-D1-2 (A) and R-D1-1 (B) key D1 on file existence in `orchestrated/`, with no repository. Techref:809 says the archived code removes the issue URL, which already includes the repository, so C is the faithful one here.
6. C, R-D2-1 and X-002: "define the consumer contract now" and "may define fixtures" sits against a hold the owner set. The seed does ask for a "fixture-based test" (`seed-brief.md:41`), so this is arguable, but C gives no decision on it and no gate table.
7. C, Owner Decisions: the first question, "un-park D1/D2?", is the owner's restore question (#720) asked under another name. C proposes 256 and 1,024 as limits with no source; SPEC:500 says the owner fills the cap.
8. C, AT-1 bundles ten behaviours in one test, so a failure does not say which rule broke. C's AT-2 "Failure blocks release" imposes a release gate on an item no one may build. C also never states how the display knows the writer is absent (A-005).
9. C, R-D4-3 "apply approved changes, repeat until stable" describes writes to another repository; A's one-way compare is the safer shape (C-010).

##### Concessions

- B has no repository-qualified key and no D1 unreadable-state rule (C-002, C-003). Both are real gaps; B's R-D1-1 does not say what it keys on.
- B's R-D2-6 covers "no live session" plus a reason but not the unknown case (X-001). C is right on this, and B's three read states do not fix it.
- B has no placement decision (observer or skill). A and C ask it; B's Decision 1 asks only whether to write the rule now.
- B has no test-to-requirement mapping and no D3/D4 acceptance lines (S-001); A's table is better.
- B's Decisions 3 and 4 lack context lines, so they are not self-sufficient for an owner reading blind.
- B's risks are unranked (S-004), and it has no shared-fixture or extension-seam rule (U-001, U-002).
- B names no way to detect writer absence either (C-008).

##### Shared Assumptions

- A-001: QUALIFY. Techref:805 shows the archived entry contract carried `human_assignee`, `orchestrator{}` and `worker{}`, but #716 C14 is the live record and its field list is UNVERIFIED.
- A-002: QUALIFY. Techref:809 describes `orchestrated/`, `closed/` and `info/` as designed behaviour of archived code I did not read, so any restore PR must re-verify the layout.
- A-003: QUALIFY. SPEC:786 says "No" drops or rewrites FR-45, FR-46 and FR-48, so every D1 and D2 clause must stay conditional on a Yes.
- A-004: QUALIFY. The observer already has `sanitize` and a text-only renderer (`render.py:1-10`), which favours it, but this is a placement decision that only the owner can settle, and B did not ask it.
- A-005: REJECT. Nothing in SPEC:263 or `settle.sh` gives a way to tell "writer absent" from "no entries yet"; the fallback needs a named probe before it can be required.
- A-006: ACCEPT. The seed's success criteria (`seed-brief.md:38-43`) ask for a specification of a parked issue, and conditional wording keeps it from un-parking anything.

##### Per-Point Table

| Point | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | A | 75% | A's 11-row table marks "runnable today" and kind; B has none for D3/D4 and C's tests are grouped. |
| S-002 | A | 65% | A maps gates per item (G1 to G8); B's single explicit order is useful but has no mapping. |
| S-003 | A | 60% | A's six decisions each have context, recommendation and answer lines; B's 3 and 4 lack context and C's are conditional. |
| S-004 | A | 70% | A's ranked risk table has likelihood, effect and mitigation. |
| S-005 | C | 55% | C's absolute-path evidence lines match the owner's full-path rule; A and B use relative citations. |
| C-001 | A | 65% | A's contract/wiring split states what is specifiable today while still gating the build. |
| C-002 | C | 85% | Techref:809 shows exclusion by issue URL, which is repository-qualified; A and B key on file existence alone. |
| C-003 | C | 60% | C keeps valid entries and flags the result incomplete; A's flat "exclude nothing" is safe but coarse; B is silent. |
| C-004 | C | 75% | C's R-D1-5 and AT-2 test the OA-25a risk; A and B only note it. |
| C-005 | C | 80% | C separates verified absence from unknown; A conflates them and B omits the unknown case. |
| C-006 | C | 80% | C separates link validation from sanitising and cites the exact join at `view.py:898-902`. |
| C-007 | C | 55% | C's numbers are labelled proposals the owner can amend; B and A leave the value open. |
| C-008 | A | 60% | A at least names a probe (entry files in C14 shape), though it is weak (see A-005); B and C name none. |
| C-009 | B | 60% | B asks one D3/D4 question; A asks two, one it recommends not answering; C asks none and leaves the seed's open question unrecorded. |
| C-010 | A | 60% | A's one-way compare keeps writes behind a separate owner go; C's apply-and-repeat opens writes. |
| C-011 | A | 65% | A's Decision 6 answers seed open question 6; B only notes it; C omits it. |
| C-012 | A | 60% | A leaves the restore to #720 and does not re-ask it; C asks it first; B folds it into hold wording. |
| C-013 | A | 75% | A's shared fixture file with the writer's tests prevents drift; B names the risk only. |
| C-014 | B | 55% | B alone says what FR-46 and #719 leave open (where the session lives), which isolates D3's actual residue. |
| X-001 | C | 80% | "Session availability unknown" avoids claiming absence without proof; A's "no live session: unknown" and B's omission do not. |
| X-002 | A | 60% | A's layer split plus a No-recommended decision respects the hold; C's "may define now" has no decision attached. |
| X-003 | B | 55% | B asks one combined question; A's Decision 5 asks what it recommends deferring; C records no answer to the seed's closed-by-reference question. |
| A-001 | TIE | 60% | All three mark C14 fields UNVERIFIED; none can resolve it from this checkout. |
| A-002 | TIE | 60% | All three rely on techref:809 alone and none read the archived code. |
| A-003 | A | 55% | A states the conditional on the restore most explicitly (G1, R-D1-6). |
| A-004 | A | 65% | A gives reasons for observer placement and a decision with answer lines; B has no placement decision. |
| A-005 | A | 55% | A is the only one to name a detection method, even if weak. |
| A-006 | TIE | 70% | All three specify a parked issue; B and C word it as conditional, A adds a No-recommended decision. |

### Variant C Advocate

#### Round 1: Advocate C, backend

##### Position Summary

C is the strongest basis for data integrity: it makes issue identity, uncertain session evidence, partial reads, and decision visibility explicit acceptance obligations rather than presentation details (C:17-35, R-D1-1 to R-D2-7; C:71-76, AT-1 to AT-6). I would retain those safeguards but adopt A's gate mapping and shared producer-consumer fixture, plus B's explicit separation of location choice from security work (A:90-103,124; B:55). No variant settles how writer availability is detected, and C does not deserve a win on that unresolved boundary (A:61; B:42; C:33).

Citations below use these full-path source keys; line numbers refer to sources re-read for this debate. The archive implementation, producer schema, external copy, and live session-opening mechanism remain UNVERIFIED, not inferred from historical descriptions (C:11; A:54; seed:25-27).

[A]: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261201-082600-issue-718-report-views/adversarial/adversarial/blind/variant-A.md
[B]: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261201-082600-issue-718-report-views/adversarial/adversarial/blind/variant-B.md
[C]: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261201-082600-issue-718-report-views/adversarial/adversarial/blind/variant-C.md
[seed]: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261201-082600-issue-718-report-views/seed-brief.md
[diff]: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261201-082600-issue-718-report-views/adversarial/adversarial/diff-analysis.md

##### Steelman of A

A's best argument is that a useful design must be restartable without becoming permission to build. Its contract/wiring split explains which work needs which dependency, and its gate table makes owner authorization distinct from a verified record, stage completion, and working session links ([A:32,90-103][A]). Its shared fixture is especially valuable: testing the writer and reader against the same approved example reduces disagreement about the record without creating another writer ([A:124][A]). A also correctly leaves restoration with its existing decision owner instead of introducing a second approval route ([A:128][A]). Those are operational strengths worth importing, not excess ceremony.

##### Steelman of B

B's best argument is that removal of the report skill and absence of its writer explain the dependency problem before any display design begins; its requirements are explicitly conditional rather than promises of current functionality ([B:7-18][B]). It protects the distinction between a human assignee and an issue's ordinary assignee list, and refuses to claim that a historical session URL proves working navigation ([B:44-45][B], R-D2-7/8). Its sharpest scope distinction is that configuration and server safety do not answer where the owner wants the session to live ([B:53-55][B], R-D3-2/4). This keeps related safety work from falsely completing the dormant location-choice requirement.

##### Strengths Claimed

1. **Identity before filtering.** C explicitly requires repository-qualified issue matching and tests equal issue numbers in different repositories; A and B describe entry existence without an equivalent collision case ([C:17,71][C], R-D1-1/AT-1; [A:39,111][A]; [B:24,84][B]). This is a proposed invariant, not a claim that the historical implementation matched bare numbers.
2. **Unknown is not absent.** C reserves verified absence for supported evidence and labels failed verification unknown; A explicitly calls a missing identity or reason "no live session: unknown" ([C:32,73][C], R-D2-4/AT-3; [A:59][A], R-D2-6). C avoids telling the owner a session is gone merely because it could not be checked.
3. **Reads cannot repair production state.** C forbids rewriting malformed records and tests refresh during incomplete publication, with no mixed record accepted ([C:30,63,75][C], R-D2-2, Producer first, AT-5). This extends the common single-writer commitment into a concrete interruption case, rather than merely testing an ordinary read-only directory ([A:119][A]).
4. **Safe text is not a safe destination.** C separately validates session targets and supported opening mechanisms, while its acceptance test requires invalid links to remain inert ([C:35,74,76][C], R-D2-7/AT-4/AT-6). Live opening remains unproven until observed.
5. **Keep the owner's question visible.** C makes decision continuity a release-blocking test, directly addressing the seed's warning against losing the waiting-decision surface ([C:21,72][C], R-D1-5/AT-2; [seed:26][seed]). A and B acknowledge the risk, but C makes an implementer demonstrate the replacement visibility.

##### Weaknesses Identified in A and B

1. **A's state guard does not establish writer availability.** Its rule uses schema-shaped entry files as proof that the writer exists; the text does not explain installed-but-empty or removed-but-stale cases ([A:61][A], R-D2-8). B and C avoid that specific inference but leave the required detection mechanism unspecified ([B:42][B]; [C:33][C]). None earns a complete solution here.
2. **B leaves exclusion failures underspecified.** Its daily-filter requirements cover active entries and repeatability but do not define malformed or unreadable daily-filter input; its three read states occur under session presentation ([B:24-28,43][B]). C explicitly returns an incomplete result and keeps unrelated valid entries usable ([C:19][C]).
3. **A's prohibition is narrower than the earlier display policy.** Its allowlist requirement expressly bans recommendation fields but does not state the separate review prerequisite for the `how` field, which B and C do preserve ([A:56][A]; [B:40][B]; [C:34][C]). This matters when an approved field list changes, not just in today's requested fields.
4. **Dormant work needs no fresh status negotiation.** B's combined location/copy closure question and A's location-recording question add decisions despite their own recorded not-pursued status; C explicitly defers such questions until scope changes ([B:107-110][B]; [A:147-151][A]; [C:104][C]). A's external-copy question is already explicitly deferred, so the difference analysis overstates that part of the disagreement ([A:153-155][A]; [diff:47][diff]).

##### Concessions

1. **C blurs specification and test implementation.** "Fixture-tested" and "current work may define fixtures" need an explicit boundary: describe examples now, write no runnable consumer or test code before authorization and producer agreement ([C:33,69][C]). A's contract-layer permission rule is clearer ([A:136-139][A]).
2. **C's proposed caps lack evidence.** Its 256/1,024-character limits are honestly labelled proposals, but no usability observation supports those values; B correctly leaves the cap as an owner input ([C:93][C]; [B:41][B]). They should not silently become defaults.
3. **C leaves acceptance dependencies too implicit.** Its grouped tests need A's explicit stage mapping and shared producer-consumer fixture, especially for testing interrupted publication against a contract not yet finalized ([C:63,75][C]; [A:90-101,124][A]). Reusing one fixture does not, by itself, prove every record shape matches.
4. **C's identity analogy is not schema evidence.** The existing source joins verified dispatch identities, not report-entry session fields; it supports exact matching as a safety pattern, not a ready-made report join ([view:898-902][view]; [C:31][C]). C also omits the seed's narrowing question, which A records without recommending immediate scope change ([seed:52][seed]; [A:158-162][A]).

[view]: /home/coder/workspaces/worktrees/IronClaude/issue-718/src/superclaude/cli/observe/view.py

##### Shared Assumptions (A-001..A-006)

- **A-001: QUALIFY.** Required assignee/session data are consumer needs, not a verified producer schema, so final field names and completeness stay gated ([C:29][C]; [A:95][A]).
- **A-002: REJECT.** Returning unchanged storage layout is not guaranteed; C's producer-first rule must govern the final layout instead of treating a historical structure as a compatibility promise ([C:63][C]).
- **A-003: REJECT.** Conditional restart requirements do not predict a Yes to restoration, and leaving the existing hold unchanged is expressly allowed ([C:81-86][C]).
- **A-004: QUALIFY.** Observer placement is an explicit recommendation pending owner choice, not established authority, including in C despite the difference analysis calling it unstated ([C:88-91][C]; [A:130-134][A]).
- **A-005: REJECT.** A stated fallback does not establish a reliable availability detector, and B/C supply none ([B:42][B]; [C:33][C]).
- **A-006: ACCEPT.** The seed explicitly requests conditional requirements and fixture-based expectations while forbidding revival of held work, so specification is authorized without granting implementation permission ([seed:40-43][seed]).

##### Per-Point Table

| Point id | Winner | Confidence | One-sentence evidence |
|---|---|---|---|
| S-001 | A | 85% | A's acceptance table exposes both test kind and dependency readiness, making execution status easier to audit ([A:109-122][A]). |
| S-002 | A | 90% | A provides named gates and per-item mapping rather than relying on the reader to assemble prerequisites ([A:90-103][A]). |
| S-003 | C | 80% | C makes its decision sequence conditional and explicitly requires no new answer to retain the hold ([C:81-86][C]). |
| S-004 | A | 75% | A connects named risks with effects and mitigations in one table, although its likelihood estimates are not measurements ([A:166-175][A]). |
| S-005 | C | 75% | C uses absolute evidence paths and expressly distinguishes proposed tests from executed results ([C:69,119][C]). |
| C-001 | A | 85% | A explicitly requires authorization even for the fixture-only contract layer ([A:52,136-139][A]). |
| C-002 | C | 95% | C requires repository-qualified identity and an equal-number cross-repository collision test ([C:17,71][C], R-D1-1/AT-1). |
| C-003 | C | 85% | C names malformed input and visible incomplete exclusion while preserving valid unrelated entries ([C:19,71][C], R-D1-3/AT-1). |
| C-004 | C | 90% | C turns preservation of the owner's waiting question into a requirement and blocking acceptance case ([C:21,72][C], R-D1-5/AT-2). |
| C-005 | C | 95% | C distinguishes unknown availability from evidence-backed absence rather than labelling absent evidence a missing session ([C:32,73][C], R-D2-4/AT-3). |
| C-006 | C | 90% | C specifies both authoritative identity matching and target validation independent of text cleanup ([C:31,35][C], R-D2-3/7). |
| C-007 | B | 90% | B leaves the numeric cap to the owner instead of introducing untested candidate defaults ([B:41][B], R-D2-4; [C:93][C]). |
| C-008 | TIE | 90% | A's file-shape guard does not resolve installed-but-empty or stale-file cases, while B and C omit a detector ([A:61][A]; [B:42][B]; [C:33][C]). |
| C-009 | C | 85% | C explicitly postpones dormant-item questions until scope changes, while A already separately defers its copy question ([C:104][C]; [A:154][A]). |
| C-010 | C | 80% | C's future authorized workflow compares, applies approved changes, and checks again rather than stopping at a diagnostic diff ([C:54-57][C], R-D4-2/3). |
| C-011 | A | 85% | A records narrowing and splitting with a no-change recommendation, whereas C omits this scope question ([A:158-162][A]; [C:79-104][C]). |
| C-012 | A | 85% | A assigns restoration to its existing issue and avoids asking that decision again ([A:128][A]). |
| C-013 | A | 95% | A names observer test placement and a shared writer/reader fixture after the producer contract lands ([A:124][A]). |
| C-014 | B | 85% | B explicitly separates session-location choice from overlapping configuration and security obligations ([B:55][B], R-D3-4). |
| X-001 | C | 95% | C's unknown-state wording avoids claiming verified absence when identity or evidence is missing ([C:32][C], R-D2-4; [A:59][A]). |
| X-002 | A | 85% | A's explicit no-start-without-go rule is less ambiguous than C's permission-sounding fixture language ([A:52,136-139][A]; [C:33,69][C]). |
| X-003 | C | 80% | C keeps dormant-item questions closed until a scope change, though A does not actually recommend asking its external-copy question now ([C:104][C]; [A:154][A]). |
| A-001 | TIE | 90% | All require the single producer record, but neither desired content nor historical field names verifies its future schema ([A:54][A]; [B:38,44][B]; [C:29][C]). |
| A-002 | C | 75% | C anchors filtering in issue identity and producer agreement instead of requiring a named active-entry directory to return unchanged ([C:17,20,63][C]; [A:39][A]; [B:24][B]). |
| A-003 | TIE | 90% | Conditional specifications and retained holds do not establish any prediction that restoration will be approved ([A:13][A]; [B:18][B]; [C:81-86][C]). |
| A-004 | A | 80% | A explicitly recommends observer placement while keeping it an owner choice and a shared report-view contract ([A:50,130-134][A]). |
| A-005 | TIE | 90% | No variant supplies a reliable distinction between unavailable writer and valid empty state ([A:61][A]; [B:42][B]; [C:33][C]). |
| A-006 | TIE | 95% | The seed expressly requests conditional specifications and test expectations without reviving held work, which all three attempt ([seed:40-43][seed]; [A:13][A]; [B:18][B]; [C:9][C]). |

---

## Round 2: Rebuttals

### Variant A Advocate (rebuttal)

#### Round 2: Advocate for Variant A (architect persona), rebuttals

Round: 2. Speaking order A, B, C. Lines re-read today (2026-12-01): `settle.sh:1020-1063`; `refs/settle.md:95-99`; techref 797-824; SPEC 253-264, 498-500, 786; `cli/main.py:18-20, 559-596` (Grep); seed-brief 20-52.

##### Response to Criticisms

1. **"no live session: unknown" asserts absence (B1, C2; X-001, C-005).** Conceded in full, as in Round 1. New support for C is below (FR-79): the plan already forbids turning a missing or old input into "no sessions".
2. **R-D2-8's writer-absent guard is a guess (B2, C1; C-008, A-005).** Conceded: file presence is defeated by hand-built entries and by `move_to_closed`, which writes closed entries with no `report-entry` at all (techref:805-806). But "no variant can do this" (B's A-005 REJECT) is too strong; a usable signal exists, see New Evidence 1.
3. **Decision 5 asks what it recommends deferring; Decision 2 adds a question (B3; C4; X-003).** Steelman: a parked issue should cost the owner zero questions until the owner reopens it, and the seed asks only for decisions "needed" (seed:42). Conceded for Decisions 4 and 5: they become a deferred list with a recorded recommendation, asked only on a scope change. Decision 2 stays, but under C's sequencing rule (asked only if the owner reopens D2), because seed:41 ("specified and tested today") and seed:33 ("C14 first") pull in opposite directions and only the owner can settle which wins for test code.
4. **AT-D2 fixtures "in C14's shape" while C14 is unknown (B4).** Rebutted. A's table marks AT-D2-1 to AT-D2-6 runnable only "after G3, G4, G5", and G4 is "C14 record defined" (variant-A.md:95, 114). A does not claim they run against an invented shape.
5. **A omits the `how` rule (C3).** Conceded. FR-80 says "`how` hidden until reviewed" (SPEC:263); R-D2-3 must carry it.
6. **A's read-only test is weaker than C's interrupted-publication test (C, strength 3).** Partly conceded: C's AT-5 belongs in the merge. Its exact setup waits on how `report-entry` publishes (S15c, SPEC:499), which no file in this checkout defines.
7. **A conflates column clipping with the FR-80 cap (B; C-007).** Conceded in Round 1; unchanged.

##### Updated Assessment

B: its evidence discipline holds up; its `human_assignee` naming (techref:805, re-read) and its D3 residue sentence ("where the session lives", R-D3-4) are the two lines the merge most needs from it. Its build order still omits S5 and S12, which its own gate table requires.

C: I now rate C higher than in Round 1. Its advocate's own concessions (no runnable fixtures before authorization; caps are not defaults; identity join is a pattern, not a schema) remove most of what I opposed. C's D4 mechanism (compare, apply approved changes, compare again) also fits the issue's own acceptance line ("the copy ... is updated to match", AT-D4-1) better than A's compare-only check, provided C's R-D4-2 gate (owner names repository, files and the permitted operation) stays attached. I move C-010 to C.

##### New Evidence

1. **A usable writer-absent signal already exists (C-008, A-005).** `settle.sh:1037` decides "writer absent" with one probe: `superclaude orchestrator report-entry --help` fails, then it prints `why=surface_absent`. Once the command exists, the same script tells "no entry for this key" apart by the command's first word `no_entry` (`settle.sh:1055-1057`; contract UNVERIFIED per `refs/settle.md:99`, item U1). So the repository already separates "writer absent" (probe fails) from "writer present, nothing there" (probe passes, zero entries or `no_entry`). The probe tests the command, not the files, so hand-built or `move_to_closed` files cannot fool it. The observer is a sibling command in the same `superclaude` click group (`cli/main.py:18-20`, `observe` registered at `:596`; no `orchestrat` match in `main.py` today), so the same fact is available to it without a guess. Whether the observer runs the probe as a subprocess, as closeout does, or checks the registered command in-process is an implementation choice; the in-process route's import cost and cycle risk are UNVERIFIED.
2. **The plan already states C's rule for the observer (X-001, C-005).** FR-79 (SPEC:262): "a missing or old file is its own state, never 'no sessions'", tested by "wrong-root, old, missing files each give their own state". That is C's "unknown is not absent" principle, already adopted for the same observer. The archived entry contract also carries `session_status` and `last_update` (techref:805), the likely sources for "no live session" and "stale"; both stay UNVERIFIED until C14.
3. **The length cap has one source (C-007).** S16's row reads "owner fills the FR-80 allowlist and cap" (SPEC:500). Neither A's `terminal.clip` nor C's 256 and 1,024 is that value.
4. **The restore's No branch is stated (A-003, C-012).** SPEC:786: "No: FR-45, FR-46 and FR-48 are dropped or rewritten against a new report skill." FR-48 is the single-writer rule, so on a No, D2 loses its writer and must re-target whatever replaces it; D1 has no daily run to filter.
5. **The seed answers part of X-002 itself.** Seed:41 puts "a fixture-based test" in the "specified and tested today" group, and seed:33 says "C14 first". The merge must honour both, which supports a "describe now, write code after C14 and a go" split.

##### Proposed Merge Resolutions

- **C-008 / A-005:** "Writer presence is decided by the same probe closeout uses (`superclaude orchestrator report-entry --help` succeeds, `settle.sh:1037`), implemented once and shared, never by the presence or shape of entry files. Writer absent: titles and links only (FR-80). Writer present: the entry folder gives one of three states, as FR-44 sets for the observer: could not read, zero entries, entries."
- **X-001 / C-005:** Four session displays: the session id (verified live); "no live session: <reason>" (record shows not live, with reason); "no live session, reason not recorded" (record shows not live, no reason); "session availability unknown" (no id, read failed, or record stale). Cite FR-79.
- **C-007:** Cap value is the owner's at S16 (SPEC:500); no number in the spec. `terminal.clip` is the column cut only. C's numbers may appear only as an example in the owner's question.
- **C-009 / X-003:** Ask no D3 or D4 question now. Record once, as deferred decisions with a recommendation: D3 "not pursued; config and server safety covered by FR-46 and #719; the residue is where the session lives (B R-D3-4)"; D4 "not pursued; target UNVERIFIED". Asked only on an owner scope change.
- **C-010:** C's compare, apply, compare again, with C's R-D4-2 gate and A's rule that the write step needs its own owner go naming repository, files and operation.
- **C-012:** The spec asks no restore or un-park question. If the owner asks for renewed work, the restore question goes to issue 720; the merge adds the SPEC:786 No branch.
- **X-002 / C-001:** Fixture records and expected outcomes are written in the spec text now; no test file, view builder or fixture file is written before G3, G4, G5 and an owner go (Decision 2, asked only when D2 is reopened).
- **S-003:** A's decision block form; C's rule "ask only the next applicable question; none is needed to keep the hold"; decisions reduced to placement (1), early contract work (2), D1's survival (3), narrow or split (6), plus C's field-and-cap question.
- **C-014:** A's R-D3-2 and R-D3-3 invariants plus B's residue sentence; C's "migration and rollback only after inspecting chosen locations" as the restart rule.
- **C-013 / C-002 to C-006:** C's repository-qualified key, incomplete-exclusion rule, continuity requirement and test (AT-2), exact-id matching and separate link validation, and AT-5; A's `tests/observe/` placement and shared fixture, with C's caveat that one fixture does not prove every shape.
- **A-001 / A-002:** Name the archived fields (`human_assignee`, `orchestrator{}`, `worker{}`, `session_status`, `last_update`, techref:805) as expected, UNVERIFIED until C14; folders relative to the FR-46 per-user root; identity from the `<owner>__<repo>__<N>` key (techref:801).

##### Revised Per-Point Table

| Point | Winner | Confidence | Reason |
|---|---|---|---|
| S-001 | A | 75% | Only A's test table gives requirement ids, runnability and kind per test. |
| S-002 | A | 75% | Only A maps each gate to each item and layer. |
| S-003 | TIE | 55% | A's block form plus C's "ask only the next applicable one" rule is better than either alone. |
| S-004 | A | 65% | A's risk table ties each risk to effect and mitigation ids. |
| S-005 | C | 55% | Absolute evidence paths are unambiguous; no decision turns on it. |
| C-001 | A | 65% | Layer split with a go matches seed:41 and seed:33 together. |
| C-002 | C | 85% | Archive keys files by `<owner>__<repo>__<N>` (techref:801); C states it. |
| C-003 | C | 70% | C keeps valid entries usable while flagging an incomplete result. |
| C-004 | C | 70% | C makes decision continuity a requirement with its own test. |
| C-005 | C | 85% | FR-79 (SPEC:262) already rules that a missing input is never "no sessions". |
| C-006 | C | 80% | Exact-id matching and link validation separate from cleaning are both missing from A. |
| C-007 | B | 80% | SPEC:500 says the owner fills the cap. |
| C-008 | TIE | 60% | No variant had a sound method; the `settle.sh:1037` probe supplies one for the merge. |
| C-009 | C | 60% | No D3 or D4 question is needed now; record a recommendation and defer. |
| C-010 | C | 55% | C's mechanism meets the issue's "updated to match" line, gated by its R-D4-2. |
| C-011 | A | 70% | Only A answers seed open question 6 with a decision block. |
| C-012 | A | 55% | Restore stays with issue 720; C's conditional framing is acceptable but re-asks it. |
| C-013 | A | 75% | `tests/observe/` exists and the shared fixture is the only mechanical drift guard. |
| C-014 | B | 60% | B alone names what D3 adds beyond FR-46 and #719. |
| X-001 | C | 90% | "Session availability unknown" avoids claiming absence; FR-79 agrees. |
| X-002 | A | 65% | Describe fixtures now, write code only after C14 and a go; C's advocate conceded the same boundary. |
| X-003 | C | 65% | Seed:42 asks for decisions "needed"; none on D3 or D4 is needed now. |
| A-001 | B | 55% | B names the verified archived `human_assignee` field; all three keep C14 UNVERIFIED. |
| A-002 | TIE | 55% | A's per-user root (FR-46) and C's identity key both belong in the merge. |
| A-003 | TIE | 60% | None states the SPEC:786 No branch; the merge must add it. |
| A-004 | A | 70% | A gives the reasons for observer placement and keeps it an owner decision. |
| A-005 | TIE | 60% | All three assumed a guard; only the closeout probe makes it real. |
| A-006 | TIE | 70% | The seed asks for a conditional spec of a parked issue; all three comply. |

### Variant B Advocate (rebuttal)

#### Round 2: Advocate for Variant B (analyzer persona), rebuttals

Round: 2. Speaking second (order A, B, C). Lines re-read today (2026-12-01): `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1025-1063`; SPEC `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` 253-264 and 498-500; seed-brief lines 1-58. Carried from Round 1 (not re-read this round): techref 799, 805, 809, 823; SPEC 786. Not read, UNVERIFIED: archived `exclude.py`, the issue-716 C14 record, OA-25a.

##### Response to Criticisms

1. **R-D2-6 mixes folder states with session states (A, C).** Conceded. FR-44's three states (SPEC:255) describe the entry source, not one session's liveness, and my text had no display for a record that lacks an id or a reason (X-001). The merge needs two separate rules: three source states, and a session display with its own "unknown".
2. **No D1 read-failure rule, no repository-qualified key (C-002, C-003).** Conceded. Techref:809 removes by issue URL, which already holds the repository, so C's key is the faithful reading. B's R-D1-1 said only "entry file exists".
3. **Build order omits S5 and S12 (A).** Conceded for D2: my own gate table lists S16, and SPEC:500 says S16 follows S5 and S12. Also conceded: D1 and D2 do not depend on each other, so "D1 then D2" was a listing order, not a dependency. Which stage D1 extends is UNVERIFIED.
4. **Decision 4 asks something SPEC:500 already answers (A).** Conceded. SPEC:500 says the owner fills the allowlist and cap, so only the timing was open. Decision 3 also bundled D3 and D4, whose answers differ.
5. **A-005 REJECT was too strong.** Steelman of A and C: a fallback needs a detector, and "titles and links only while `report-entry` is absent" (SPEC:263) names the exact condition. I said no source gives that detector. `settle.sh:1037` does (New Evidence 1). I withdraw the rejection, but A's variant method (file shape) stays wrong.
6. **"B asks the fewest questions" (my Round 1 strength 6).** Retired as a virtue. C's rule is better: none is needed to keep the hold, and the next applicable one is asked only after the owner reopens work.

Where I still push back:

- **C-009 / X-003, my own Decision 3 and A's Decisions 4 and 5.** Seed:42 asks for decisions "needed". None on D3 or D4 is needed to keep the hold. I drop Decision 3. The seed's open questions (seed:49-50) are answered inside the spec as findings, not asked: D3 is not closed by reference because FR-46 and issue 719 leave the session location open (B's R-D3-4), and D4 has no object while the skill is absent.
- **C-001 / X-002.** C's "current work may define fixtures" sounds like permission. The seed holds two lines in tension: "a fixture-based test" is in the "specified and tested today" group (seed:41) and "C14 first" (seed:33). I read both as: write examples and expected outcomes in the spec text now; write no test file, view builder or fixture file until C14 lands and the owner says go.
- **C-007.** Both A and C now concede the cap is the owner's (SPEC:500). C's 256 and 1,024 may appear only as marked proposals inside the owner's one question, never as spec defaults.
- **C-010.** Steelman of C: the issue's own acceptance line is "the copy ... is updated to match", so a compare-only check does not meet it. I accept C's compare, apply approved changes, compare again, but only behind C's R-D4-2 gate plus A's rule that the write step needs its own go naming repository, files and operation.

##### Updated Assessment

**A:** stronger than I rated it on structure (gate-to-item mapping, "runnable today" column, `tests/observe/` placement, shared fixture). Its two real defects, "no live session: unknown" and file-shape writer detection, are both fixable by slot-in text from C and from `settle.sh`. Six decisions are too many for a parked issue; Decisions 4 and 5 become a deferred list.

**C:** the best model of what a display may claim (current, stale, absent, unknown), the right D1 key, and continuity as a testable requirement. Its weaknesses (unsourced caps, fixture wording, AT-1 bundling ten behaviours, no placement or per-item gate map) are edits, not redesigns. I now rate C above B on D1 and D2 content.

**B:** its value is the root-cause opening, `human_assignee` (techref:805) with the ban on inferring it from `assignees`, `session_id`-only records, and the D3 residue sentence. Everything else is thinner than A or C.

##### New Evidence

1. **The writer-absent signal is a closeout probe, and it fits FR-80 word for word.** `settle.sh:1037` runs `superclaude orchestrator report-entry --help </dev/null >/dev/null 2>&1` and, on failure, prints `why=surface_absent` and exits 1. SPEC:263 says "titles and links only while `report-entry` is absent". The probe tests the command, not the files, so hand-built entries cannot fool it. Limits: a passing `--help` proves the command exists, not that its record has C14's fields (UNVERIFIED); and `settle.sh:1055-1057` shows `no_entry` as a first word the command may print for a missing key, a contract `refs/settle.md:99` marks UNVERIFIED. So "writer present, zero entries" is a legitimate state, which is FR-44's "zero rows".
2. **Where a subprocess probe would run is open.** Closeout runs it once per call; an observer refreshing a screen should not spawn it per frame. I did not check how `observe` refreshes (UNVERIFIED), so the spec should demand one shared predicate evaluated at start-up and on explicit refresh, and not name a mechanism.
3. **FR-79 (SPEC:262) is the plan's own "unknown is not absent" rule.** "A missing or old file is its own state, never 'no sessions'", with a test for wrong-root, old and missing. It supports C on X-001 and shows the rule is already plan policy for this observer.
4. **FR-80's wording closes C-007.** SPEC:263 says "block fields length-capped" with no number, and SPEC:500 says "owner fills the FR-80 allowlist and cap". No variant's number is sourced.
5. **Seed:42 limits the owner questions.** "Every owner decision needed is listed once, each with a recommended answer and what each answer would do." That favours a short list with answer lines and does not require a D3 or D4 question.

##### Proposed Merge Resolutions

- **C-008 / A-005:** "Writer presence is one predicate, the same one closeout uses (`superclaude orchestrator report-entry --help` succeeds, `settle.sh:1037`), evaluated at start-up and on refresh, never inferred from entry files. Absent: titles and links only (FR-80). Present: the entry source is in one of three states (could not read, zero entries, entries; FR-44). A passing probe does not prove C14's fields exist; missing fields show as unknown."
- **X-001 / C-005:** Four session displays: id with verified live; "no live session: <reason>" (record says not live, with reason); "no live session, reason not recorded" (record says not live, none given); "session availability unknown" (no id, failed read, or stale). Cite FR-79.
- **C-007:** No number in the spec. Owner fills the cap at S16 (SPEC:500). `terminal.clip` is only the column cut. C's 256 and 1,024 appear once, labelled proposals, inside the owner's field-and-cap question.
- **C-009 / X-003:** No D3 or D4 question now. Record D3 as "not pursued; config and server safety belong to FR-46 and issue 719; residue is where the session lives" and D4 as "not pursued; target UNVERIFIED". Asked only on a scope change.
- **C-010:** C's compare, apply, compare again, gated by C's R-D4-2 and A's separate go for the write.
- **C-012:** The spec asks no restore question. If the owner reopens work, the restore goes to issue 720, and the spec states the SPEC:786 No branch (FR-45, FR-46, FR-48 dropped or rewritten; D1 moot; D2 re-targets).
- **S-003:** A's block form, C's "ask only the next applicable one; none is needed to keep the hold". Decisions: observer vs skill, early contract work, D1's survival, narrow or split, field-and-cap.
- **C-001 / X-002:** Examples and expected outcomes in text now; no test or builder code before C14 plus an owner go.
- **A-001 / A-002:** Name archived fields (`human_assignee`, `orchestrator{}`, `worker{}`, `session_status`, `last_update`; techref:805) as expected, UNVERIFIED until C14. Folders relative to the FR-46 per-user root; identity follows the archived `<owner>__<repo>__<N>` key (techref:801, per advocate A's reading; I did not re-read it).
- **C-002 to C-006, C-013, C-014:** C's key, incomplete-exclusion rule, continuity test, exact-id join, link validation; A's `tests/observe/` and shared fixture; B's D3 residue sentence.

##### Revised Per-Point Table

| Point | Winner | Confidence | Reason |
|---|---|---|---|
| S-001 | A | 75% | Only A's test table gives ids, runnability and kind per test. |
| S-002 | A | 75% | Only A maps each gate to each item and layer. |
| S-003 | TIE | 55% | A's block form plus C's "ask only the next applicable one" beats either alone. |
| S-004 | A | 65% | A's risk table ties each risk to effect and mitigation ids. |
| S-005 | C | 55% | Absolute evidence paths are unambiguous; no decision turns on it. |
| C-001 | A | 65% | Layer split plus an owner go honours seed:41 and seed:33 together. |
| C-002 | C | 85% | Techref:809 removes by issue URL, so repository-qualified identity is the faithful key. |
| C-003 | C | 70% | C keeps valid entries usable and flags an incomplete result. |
| C-004 | C | 70% | Continuity gets its own requirement and test. |
| C-005 | C | 85% | FR-79 (SPEC:262) already says a missing input is never "no sessions". |
| C-006 | C | 80% | Exact-id match and link validation apart from sanitising are missing from A and B. |
| C-007 | B | 75% | SPEC:500 makes the cap the owner's; C's numbers are unsourced. |
| C-008 | TIE | 60% | No variant had a sound method; the `settle.sh:1037` probe supplies one for the merge. |
| C-009 | C | 65% | No D3 or D4 question is needed now; record the finding and defer. |
| C-010 | C | 55% | C's compare, apply, compare meets "updated to match", if A's separate write go is kept. |
| C-011 | A | 65% | Only A answers seed open question 6 with a decision block. |
| C-012 | A | 55% | Restore stays with issue 720; C's conditional framing is acceptable but re-asks it. |
| C-013 | A | 75% | `tests/observe/` plus a shared fixture is the only mechanical drift guard. |
| C-014 | B | 60% | B alone names what D3 adds beyond FR-46 and issue 719. |
| X-001 | C | 90% | "Session availability unknown" avoids claiming absence; FR-79 agrees. |
| X-002 | A | 65% | Describe examples now, write code only after C14 and a go. |
| X-003 | C | 65% | Seed:42 asks for decisions "needed"; none on D3 or D4 is. |
| A-001 | B | 55% | B names the archived `human_assignee` field; all three keep C14 UNVERIFIED. |
| A-002 | TIE | 55% | A's per-user root (FR-46) and C's identity key both belong in the merge. |
| A-003 | TIE | 60% | No variant states the SPEC:786 No branch; the merge must add it. |
| A-004 | A | 65% | A gives reasons for observer placement and keeps it an owner decision. |
| A-005 | TIE | 60% | All three assumed a guard; only the closeout probe makes it real. |
| A-006 | TIE | 70% | The seed asks for a conditional spec of a parked issue; all three comply. |

### Variant C Advocate (rebuttal)

#### Round 2: Variant C rebuttal

##### Response to Criticisms

**Held work and invented producer fields (C-001, X-002, A-001, A-006).** A and B's strongest objection is that fixture implementation is still implementation on a parked item. Conceded: describe examples and expected outcomes now; write no runnable fixtures, tests or consumer before authorization and producer agreement. C's requested fields are consumer needs, not a second schema. Historical names must remain provisional until the issue-716 entry contract is verified.

**Caps, test structure and missing maintenance detail (C-007, S-001, S-002, C-013).** Conceded: the proposed 256/1,024 limits have no measured basis. Remove them rather than repeat them in a question that anchors the owner's answer. Adopt A's per-test readiness and gate mapping, test placement and shared producer-consumer example. Split C's bundled AT-1 into independently checked cases. Continuity blocks enabling suppression after restart, not today's specification or unrelated releases. Keep interrupted-publication coverage; its setup waits for the producer's publication contract. Adopt the existing content/layout separation, but not A's unsupported promise that adding any field requires no other module changes.

**Writer detection (C-008, A-005).** Conceded: C supplies no detector. A and B now correctly withdraw file-shape detection. Their replacement help probe is useful evidence, but its failed exit cannot distinguish a missing command from a broken installed command. Titles-and-links fallback may be conservative in both cases; the displayed reason must not falsely certify absence.

**Dormant questions and restoration (C-009, X-003, C-012, S-003).** Steelman: the seed asks us to resolve its open questions, including closure and the external copy. Resolve them as findings: overlapping safety work does not complete location selection; an unnamed external target cannot be aligned; neither changes the recorded hold. Both advocates now accept C's no-question-now rule. Conversely, I concede that C's conditional un-park question duplicates the existing restoration route. Remove it; use issue 720 if renewed work makes restoration relevant.

**External writes and omitted scope choice (C-010, C-011, C-014).** Steelman: A's compare-only workflow minimizes cross-repository risk. But it cannot satisfy the recorded requirement to update the copy. Retain C's compare, approved application, compare again, with separate explicit write permission. This is not an automatic repeat-until-stable loop. Concede C's omission of narrowing/splitting; record A's no-change recommendation for later. Import B's distinction between safety work and the still-unselected session location; preserve C's inspection-before-migration rule.

##### Updated Assessment

A remains the strongest organizational base, not the strongest state contract. B's explicit human-assignee distinction and location-choice residue remain useful. Both Round 2 tables now agree with C on uncertain sessions, dormant questions and authorized copy updates. I converge on their revised table except A-001: naming an archived field does not verify the future producer, so that assumption remains TIE. I also reject startup/refresh scheduling as a settled requirement: B explicitly did not inspect the refresh mechanism.

##### New Evidence

**The proposed detector has two overlooked boundaries.** [Closeout:1037-1039][closeout] suppresses diagnostic output and maps every failed help invocation to `surface_absent`. That branch proves failure, not its cause. More importantly, its `no_entry` result comes from the closing operation, alongside `moved` and `already_closed` ([closeout:1042-1057][closeout]). A read-only display must never call that operation merely to detect emptiness. The result contract is explicitly untested ([closeout notes:99][notes]). Reuse the capability-check concept, not the mutation.

**Restoration No is not permanent cancellation.** [Plan:786][plan] permits dropping OR rewriting the report requirements against a replacement skill. A and B's shorthand “D1 moot; D2 re-targets” must mean the old wiring is unusable, not that either requirement is automatically dropped or authorized against a replacement.

**Historical fields remain historical.** [Technical reference:801-809][techref] documents repository-qualified names, separate human and ordinary assignees, hand-built tests and a different historical writer. It supports consumer expectations, not the unverified future record. [Plan:500][plan] assigns numeric caps to the owner, not to any existing clipping helper.

[closeout]: /home/coder/workspaces/worktrees/IronClaude/issue-718/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
[notes]: /home/coder/workspaces/worktrees/IronClaude/issue-718/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
[plan]: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md
[techref]: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261120-pr686-unify/techref/OBSERVER-SWEEP-DASHBOARD-TECHNICAL-REFERENCE.md

The archive implementation, future producer schema, external destination and live opening mechanism remain UNVERIFIED. No runtime check was performed.

##### Proposed Merge Resolutions

- **Writer capability and empty entries (C-008, A-005):** Require a non-mutating capability check independent of stored files. Failed verification keeps restricted presentation with an honest failure reason; successful capability verification still requires a separately successful record read. Never use the closing operation as a reader.
- **Questions and restore routing (S-003, C-009, C-012, X-003):** Use A's self-contained decision blocks with C's next-applicable-only sequencing. No answer is needed to retain the hold. Record dormant findings without asking; restoration stays in issue 720, including its drop-or-rewrite alternative.
- **Copy updates (C-010):** After scope reopening and named canonical/destination files, compare, obtain explicit permission for writes, apply only approved changes, then verify differences. No autonomous synchronization loop.
- **Limits and held work (C-007, C-001, X-002, A-006):** No numeric defaults. Describe acceptance examples now; implementation requires the producer contract, applicable stages and owner go. Column clipping does not replace the owner-approved content cap.
- **Schema and placement (A-001, A-002, A-004, C-013):** Treat historical fields/layout as provisional. Read approved per-user storage; recommend observer hosting and shared producer-consumer examples, without assuming a directory layout or implementing another format.
- **Restoration assumption (A-003):** Neither dependency completion nor this specification predicts approval. A rejected archive restore requires explicit reassessment of both report behaviors against any replacement.
- **Session claims (C-005, X-001):** Show verified live, verified absent with reason, verified absent with reason unrecorded, or unknown/stale. Missing identity or failed reads never establish absence.
- **Remaining content:** Keep repository-qualified identity, visible incomplete filtering, decision continuity, exact session matching, separate target validation and interrupted-publication checks (C-002 to C-006). Record no-change on narrowing/splitting (C-011); preserve safety ownership, unresolved location choice and inspection before migration (C-014).

##### Revised Per-Point Table

| Point | Winner | Confidence | One short sentence |
|---|---|---|---|
| S-001 | A | 85% | Per-test readiness and kind make conditional acceptance auditable. |
| S-002 | A | 90% | Per-item gate mapping is clearer than prose prerequisites. |
| S-003 | TIE | 85% | A supplies decision context while C avoids unnecessary present questions. |
| S-004 | A | 75% | Risk-to-effect-to-mitigation mapping is useful despite unmeasured likelihoods. |
| S-005 | C | 75% | Absolute evidence paths remove location ambiguity. |
| C-001 | A | 85% | Contract and wiring layers remain explicitly permission-gated. |
| C-002 | C | 95% | Repository-qualified identity prevents cross-repository collisions. |
| C-003 | C | 85% | Incomplete filtering stays visible while unrelated valid records remain usable. |
| C-004 | C | 90% | Decision continuity is an explicit requirement and acceptance case. |
| C-005 | C | 95% | Unknown or stale evidence never proves session absence. |
| C-006 | C | 90% | Identity matching and target validation are separate safety obligations. |
| C-007 | B | 95% | The owner supplies caps without invented numeric defaults. |
| C-008 | TIE | 90% | None provides a complete detector distinguishing unavailable capability from empty storage. |
| C-009 | C | 90% | Dormant findings need no new owner answer now. |
| C-010 | C | 85% | Approved application and re-comparison meet update acceptance without automatic synchronization. |
| C-011 | A | 85% | A records narrowing or splitting while recommending no present change. |
| C-012 | A | 90% | Restoration belongs to its existing decision route. |
| C-013 | A | 90% | Shared producer-consumer examples and named test placement reduce drift. |
| C-014 | B | 85% | Safety overlap does not settle the owner's session-location choice. |
| X-001 | C | 95% | Missing evidence receives an unknown label rather than false absence. |
| X-002 | A | 85% | Describe examples now but gate runnable fixture work. |
| X-003 | C | 90% | Existing dormant status stands until explicit scope change. |
| A-001 | TIE | 90% | Archived field names do not verify the future producer schema. |
| A-002 | TIE | 85% | Historical folders and the new per-user root require contract verification. |
| A-003 | TIE | 90% | Every variant needs the explicit drop-or-rewrite restoration alternative. |
| A-004 | A | 85% | Observer placement has reasons and remains an explicit recommendation. |
| A-005 | TIE | 90% | File shape proves neither writer availability nor installation health. |
| A-006 | TIE | 90% | Conditional specification is requested but implementation remains unauthorized. |

---

## Round 2.5: Invariant Probe

Full table in `invariant-probe.md` (16 findings: 2 HIGH, 10 MEDIUM, 3 LOW unaddressed; 1 addressed). The two HIGH items blocked convergence until resolved; see Convergence Assessment.

---

## Scoring Matrix


| Diff Point | Level | Votes | Winner | Confidence | Evidence Summary |
|------------|-------|-------|--------|------------|------------------|
| S-001 | L2 | A,A,A | Variant A | 78% | Test table with requirement ids, "runnable today" and kind per test |
| S-002 | L2 | A,A,A | Variant A | 80% | Gate table maps each gate to each item and layer |
| S-003 | L2 | TIE,TIE,TIE | Combine A and C | 65% | A's decision blocks with context plus C's "ask only the next applicable one; none needed to keep the hold" |
| S-004 | L1 | A,A,A | Variant A | 68% | Risk table ties risk to effect and mitigation ids |
| S-005 | L1 | C,C,C | Variant C | 62% | Absolute evidence paths remove ambiguity; no decision turns on it |
| C-001 | L2 | A,A,A | Variant A | 72% | Contract layer and wiring layer, each behind an owner go |
| C-002 | L2 | C,C,C | Variant C | 88% | Repository-qualified identity (archive keys files by owner, repo, number, techref:801; removal by URL, techref:809) |
| C-003 | L3 | C,C,C | Variant C | 75% | Unreadable input gives a visible incomplete result; valid unrelated entries stay usable |
| C-004 | L2 | C,C,C | Variant C | 77% | Decision continuity is a requirement with its own test |
| C-005 | L3 | C,C,C | Variant C | 88% | Unknown or stale evidence never proves absence; SPEC:262 (FR-79) is the same rule |
| C-006 | L2 | C,C,C | Variant C | 83% | Exact session-id match (`view.py:898-902`) and link validation apart from sanitising |
| C-007 | L1 | B,B,B | Variant B | 83% | Cap value is the owner's (SPEC:500); no number in the spec |
| C-008 | L3 | TIE,TIE,TIE | None; merge adopts a non-mutating capability check | 70% | No variant had a sound detector; `settle.sh:1037` probe is the nearest signal, limits in Open Items |
| C-009 | L2 | C,C,C | Variant C | 72% | Ask no D3 or D4 question now; record findings as deferred |
| C-010 | L2 | C,C,C | Variant C | 65% | Compare, approved apply, compare again; the write step needs its own owner go naming repository, files, operation |
| C-011 | L1 | A,A,A | Variant A | 73% | Narrow-or-split recorded as a decision with a no-change recommendation |
| C-012 | L2 | A,A,A | Variant A | 67% | Restore question stays with issue 720; spec states the SPEC:786 No branch |
| C-013 | L2 | A,A,A | Variant A | 80% | `tests/observe/` placement and one shared fixture with the writer's tests |
| C-014 | L1 | B,B,B | Variant B | 68% | Safety work does not settle where the session lives; inspect before migrating |
| X-001 | L3 | C,C,C | Variant C | 92% | "Session availability unknown" instead of "no live session: unknown" |
| X-002 | L2 | A,A,A | Variant A | 72% | Describe examples and expected outcomes now; write no test, builder or fixture file before C14 and an owner go |
| X-003 | L2 | C,C,C | Variant C | 73% | No owner question about D3 or D4 now |
| A-001 | L2 | B,B,TIE | Variant B (majority) | 55% | Name the archived `human_assignee` field (techref:805) as expected, UNVERIFIED until C14 |
| A-002 | L3 | TIE,TIE,TIE | Combine | 65% | Folders relative to the FR-46 per-user root; identity from the owner, repo, number key |
| A-003 | L2 | TIE,TIE,TIE | Combine | 70% | State the SPEC:786 No branch: drop or rewrite, not automatic cancellation |
| A-004 | L2 | A,A,A | Variant A | 73% | Observer placement is a recommendation with reasons, put to the owner |
| A-005 | L3 | TIE,TIE,TIE | Combine | 70% | One writer-presence check that does not read entry files; see Open Items |
| A-006 | L2 | TIE,TIE,TIE | Combine | 77% | Conditional specification is allowed; building is not |


---

## Convergence Assessment

- Points with a stated resolution: 28 of 28 (S 5, C 14, X 3, A 6).
- Decided points (one variant named the better approach): 22 of 28, 21 unanimous and 1 by 2-of-3 majority (A-001).
- Unanimous "combine or none" resolutions: 6 (S-003, C-008, A-002, A-003, A-005, A-006).
- Alignment score used for routing: **0.79** (22 decided points of 28). The formula in the protocol (agreed points over total points, counting a unanimous "combine" as agreed) gives 1.00; the lower number is reported because the Round 2.5 probe showed the 1.00 is inflated by the six "combine" rows (INV-008).
- Threshold: 0.75. Met by 0.79.
- Taxonomy coverage: L1 5 points, L2 17, L3 6. All three levels debated; no forced round.
- Status at the end of the debate: BLOCKED_BY_INVARIANTS (2 HIGH unaddressed invariants, INV-001 and INV-002; 10 MEDIUM unaddressed, warned, not blocking).
- Resolution: both HIGH items, and the MEDIUM items that name a concrete wrong outcome, were written into the refactoring plan (CH-05, CH-06, CH-10 and others) and are present in `merged-output.md` as R-D1-8, R-D2-6, R-D2-8 and related requirements (checked by reading the merged text). The advocates did not argue these new requirements: they were drafted by the orchestrator from the probe's findings and the Round 2 resolutions. Final status: **partial** (completed with a warning), not success.
- Unresolved points: none by vote. Open items carried into the merged text (`## Open Items`): how the writer-presence check runs; what the entry's session id holds; the repository-qualified key shape; what "old" means for a sweep read; the issue-716 C14 field list.
- Caution: the three advocates converged in two rounds partly by conceding to each other. The independent probe found 16 further issues, so the convergence should not be read as proof that the merged text is complete.
