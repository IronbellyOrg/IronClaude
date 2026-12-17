# D1 debate: where the dashboard gets its facts (issue 409, alignment item 1)

## Facts checked
Read on `origin/integration`:
- The sweep JSON (`to_json`, `src/superclaude/cli/sweep/report.py:614-700`) has 12 top-level keys, pinned by a golden test (`tests/sweep/test_cli_contract.py:997-1017`). Per row it carries class, rule, evidence, policy and safe-to-close. It has no summary text, no issue or PR links, no steps, and not the ten dimensions (those are Markdown columns only).
- The sweep prints that JSON to stdout once (`sweep/commands.py:291-292`) and publishes a Markdown report file; the JSON itself is not stored (owner Q9, as briefed).
- The observer's adapter (`observe/adapter.py:29-32`, `assert_allowed` at 135) accepts only three read-only Orca command shapes: worker list, question check, and a skills probe. A sweep run is not one of them, and a sweep run writes a report file.
- Owner Q17: no sweep facts on the observer for now. Q19: summaries, links and named steps go into the coordinator/sweep report first (`evidence-owner-answers-copy.md:217`). Q19 does not authorize an observer data-path change.
- The 2026-11-25 comment on #727 asks for one fixed question format stored in a database or JSON. UNVERIFIED: whether any such store exists in code (none found in the observer; #727 says nothing is built).

## Positions and advocates
- **A, two collectors, differences documented (Advocate Ana):** the observer already works, has its own tested allow-list, and Q17 says leave it alone. Documenting differences meets 706 item 1's second branch at near-zero cost.
- **B, observer reads sweep JSON (Advocate Ben):** one classification means "waiting on a person" cannot differ between screens. Add additive keys (summary, links, steps) in a v2.
- **C, observer parses sweep Markdown (Advocate Cy):** the Markdown already has the ten dimensions, so no schema change is needed.
- **D, shared store from the #727 evaluation (Advocate Dee):** summaries, links and steps are written once by the coordinator and sweep, and both readers consume the same records.
- **E, split by kind (Advocate Eve):** live Orca facts stay in the observer's own read; narrative facts (summary, links, steps) appear only from coordinator-written records, in whatever shape #727 picks.

## Round 1 and Round 2
**Round 1 attacks**
- Ben on A: two classifiers drift. If the observer shows "working" and the sweep says "stalled" for one session, the person gets two answers and no rule for which wins.
- Ana on B: the observer would have to run the sweep (it writes a report file) or read a stored JSON that Q9 says does not exist. Both break the observer's read-only allow-list or need new storage.
- Ana on C: parsing Markdown tables couples the observer to column wording; any report edit breaks it silently.
- Cy on B: v2 JSON still lacks summaries and links; someone must produce them, so B alone solves nothing for items 2 to 4.
- Eve on D: D waits on an evaluation nobody has scheduled; the 706 items would be blocked indefinitely.
- Dee on E: E leaves two classification paths, same drift risk as A.

**Round 2 rebuttals**
- Ana: drift is bounded; the observer only shows worker ledger rows and questions today, while the sweep owns classes. They do not yet show the same fact.
- Eve: E does not invent a store. It names the producer (coordinator/sweep) now and defers the container to #727, so no work is thrown away if #727 picks Postgres or files. Narrative fields are read-through, never recomputed, so they cannot drift.
- Ben: concedes JSON cannot feed the observer under Q17 and Q9; the only honest route is a stored record.
- Dee: concedes D cannot be built before the evaluation; the verdict must not block on it.

Nobody defended C. A and E agree on the live half; E adds a rule for the narrative half.

## Verdict
**Path E.** Confidence 75%.
Why: it is the only path that fits every standing ruling at once. Q17 and Q9 block reading sweep output now. Q19 puts summaries, links and steps in the coordinator/sweep first. The adapter allow-list stays untouched. #727 stays free to choose the storage later.
Runner-up A: right that the live half needs no change today, and cheapest. E is A plus a rule that narrative facts are never computed by the observer.
Would flip it: (1) the owner lifts Q17 and approves a stored sweep result (then B or D); (2) the #727 evaluation picks a store early (then D); (3) a real case of the observer and sweep disagreeing on one session (then add a shared classifier).

## Consequences
**(a) Issue 409 text.** Alignment item 1 becomes: "The observer keeps its own live Orca read. Summary, links and named steps come only from coordinator-written records; the observer reads them and never computes them. Every difference from the sweep is documented." The acceptance line "shows the same facts as the sweep, or documents every difference" is met by its second branch. The sentence "Proposal: read the sweep's JSON" and the diagram arrow from the JSON to the observer should be removed as stale.

**(b) Related issues.**
- #706: item 1 closes on its second branch; items 2 to 4 wait for a record format and a producer. Item 6 (scale tests) is unaffected.
- #727: gains one input, the field list (summary, links, steps, who writes each). It also holds the container choice.
- #726, #604: no change. #604 stays on its ownership-join gate.
- #339 and #534: the sweep report (not JSON v1) gets summaries, links and steps first, per Q19. No schema bump now.
- #716, #718, Coder#477, #423, #717: #716 and #718 supply coordinator-written records; #718's parked report tool stays parked. #423 and #717 are unchanged. Coder#477 is not touched.

**(c) Broader context.** The observer gets no second narrative path, so a later database changes only where it reads, not what it shows. The two-classifiers drift risk stays open and is watched, not solved.

**(d) Next action.** Agent (coordinator): add the field list to the #727 evaluation brief, then post the revised item 1 wording on #409 after the owner's go. Owner: confirm or reject E in chat.

