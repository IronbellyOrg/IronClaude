# Round 1: Advocate for Variant B

Repo root: /home/coder/workspaces/worktrees/IronClaude/issue-718. Lines re-read this session (all hold): techref 799, 805, 809, 823; SPEC 255, 257, 259, 263, 500, 786; `settle.sh:1037-1042`; `view.py:896-903` (docstring of the exact join, so C's 898-902 citation is right); `render.py:1-10`. Not read: archived `exclude.py` (UNVERIFIED), the issue-716 C14 record (UNVERIFIED for every variant), `sanitize.py` and `parse.py` bodies (only cited by others).

## Position Summary

B is the smallest variant that still answers every item the seed brief asks for (`seed-brief.md:38-43`): status, what would be built, acceptance test, hard dependencies and restart trigger for D1 to D4. Its distinctive value is the root cause. PR 700 removed the skill, and the writer `report-entry` is absent (`settle.sh:1037-1039` prints `why=surface_absent`), so every item is held for a concrete reason, and the build order (#719, #716 C14, #720, D1, D2) falls out of it. Its conditional "SHALL means when un-parked" wording is the safest reading of the owner's 2026-11-22 hold.

B is also the least complete. It lacks C's evidence-state model and repository-qualified key, and A's test table, gate mapping and placement decision. I argue B's core is right and concede the gaps below.

## Steelman of A

A is the most disciplined document. It splits each item into a contract layer (fixture-testable) and a wiring layer (gated), so it can say what is specifiable today without starting anything, which is what the seed asks for (`seed-brief.md:40-41`). It gives an extension seam (one view builder, one render function, matching `render.py:1-6`), a shared fixture between the writer's tests and the display tests so they cannot drift, a gate table with per-item mapping, and a risk table with likelihood and effect. It also names a way to narrow or split issue 718 (seed open question 6). It gets right that the restore decision belongs to #720 and is not asked twice.

## Steelman of C

C has the best model of what a display may claim. It separates current, stale, absent and unknown evidence, so a failed read never shows "no live session". It keys D1 by repository-qualified identity, keeps link validation apart from sanitising, matches sessions by exact id (citing `view.py:898-902`, the docstring "The join is exact"), and gives waiting-decision continuity its own requirement and test. Its absolute-path evidence lines are easy to check. It refuses to invent a second writer, API or database.

## Strengths Claimed

1. Root-cause framing is verified. SPEC:786 (restore still undecided), `settle.sh:1037` (probe and escalate) and techref:799/809 (server, `exclude.py`) all say what B says. A and C list the same facts but do not derive the order from them. B's order (#719, C14, #720, D1, D2) is the only explicit sequence, and it matches SPEC:500 (S16 waits on S5 and S12).
2. B names `human_assignee` and bans guessing it from `assignees`. Techref:805 lists both `assignees` and `human_assignee` as separate entry fields, so the confusion risk is real. A and C leave the field vague ("human-assignee information", C R-D2-1).
3. B's `session_id`-only rule (R-D2-2, citing FR-46 at SPEC:257) puts the "no person-specific value, no full URL" constraint on the record itself, which is the safest place for it.
4. B treats the `orca://session/<id>` string correctly (R-D2-8): techref:809 shows it only as something `exclude.py` removes, which does not prove Orca opens it. A also says this; C says it indirectly. B ties it to the seed's "click-to-open does not exist".
5. B is honest about what it did not read (OA-25a, line 891 drift, who made owner ruling 1) and it re-read only four techref lines, saying so.
6. B asks the owner the fewest questions, and each of its four is one the owner must answer. It does not ask what a recommendation already settles (A's Decision 5 recommends not answering).
7. Conditional wording means no requirement can be read as un-parking, so no clause contradicts the 2026-11-22 owner position (`seed-brief.md:43`).

## Weaknesses Identified in A and C

1. A, R-D2-6 and R-D2-8 (C-005, X-001): "no live session: unknown" is shown when there is no id or no reason. That text still claims there is no session when the truth is "not known". C's separate "session availability unknown" fixes this; A's does not.
2. A, R-D2-8 (C-008, A-005): "decides from the presence of entry files with C14's shape" cannot tell a missing writer from a writer with no entries yet, and C14's shape is unknown (A's own R-D2-1). It looks like a method but is a guess.
3. A, Decision 5 asks what "IronFlow copy" means while recommending "do not answer now". The seed rule is to ask only what the owner must decide. Decision 2 asks the owner to approve work on a held item that A's own text says "may need rewriting"; it adds one more question.
4. A, AT-D2-1 to 6 use "fixtures in C14's shape" while C14's field list was not found (A R-D2-1). The tests are runnable only against invented shapes. B says the same about fixtures (Risks) but does not pretend they are ready.
5. A and B share the weakness C-002 shows: R-D1-2 (A) and R-D1-1 (B) key D1 on file existence in `orchestrated/`, with no repository. Techref:809 says the archived code removes the issue URL, which already includes the repository, so C is the faithful one here.
6. C, R-D2-1 and X-002: "define the consumer contract now" and "may define fixtures" sits against a hold the owner set. The seed does ask for a "fixture-based test" (`seed-brief.md:41`), so this is arguable, but C gives no decision on it and no gate table.
7. C, Owner Decisions: the first question, "un-park D1/D2?", is the owner's restore question (#720) asked under another name. C proposes 256 and 1,024 as limits with no source; SPEC:500 says the owner fills the cap.
8. C, AT-1 bundles ten behaviours in one test, so a failure does not say which rule broke. C's AT-2 "Failure blocks release" imposes a release gate on an item no one may build. C also never states how the display knows the writer is absent (A-005).
9. C, R-D4-3 "apply approved changes, repeat until stable" describes writes to another repository; A's one-way compare is the safer shape (C-010).

## Concessions

- B has no repository-qualified key and no D1 unreadable-state rule (C-002, C-003). Both are real gaps; B's R-D1-1 does not say what it keys on.
- B's R-D2-6 covers "no live session" plus a reason but not the unknown case (X-001). C is right on this, and B's three read states do not fix it.
- B has no placement decision (observer or skill). A and C ask it; B's Decision 1 asks only whether to write the rule now.
- B has no test-to-requirement mapping and no D3/D4 acceptance lines (S-001); A's table is better.
- B's Decisions 3 and 4 lack context lines, so they are not self-sufficient for an owner reading blind.
- B's risks are unranked (S-004), and it has no shared-fixture or extension-seam rule (U-001, U-002).
- B names no way to detect writer absence either (C-008).

## Shared Assumptions

- A-001: QUALIFY. Techref:805 shows the archived entry contract carried `human_assignee`, `orchestrator{}` and `worker{}`, but #716 C14 is the live record and its field list is UNVERIFIED.
- A-002: QUALIFY. Techref:809 describes `orchestrated/`, `closed/` and `info/` as designed behaviour of archived code I did not read, so any restore PR must re-verify the layout.
- A-003: QUALIFY. SPEC:786 says "No" drops or rewrites FR-45, FR-46 and FR-48, so every D1 and D2 clause must stay conditional on a Yes.
- A-004: QUALIFY. The observer already has `sanitize` and a text-only renderer (`render.py:1-10`), which favours it, but this is a placement decision that only the owner can settle, and B did not ask it.
- A-005: REJECT. Nothing in SPEC:263 or `settle.sh` gives a way to tell "writer absent" from "no entries yet"; the fallback needs a named probe before it can be required.
- A-006: ACCEPT. The seed's success criteria (`seed-brief.md:38-43`) ask for a specification of a parked issue, and conditional wording keeps it from un-parking anything.

## Per-Point Table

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
