# Round 2: Advocate for Variant A (architect persona), rebuttals

Round: 2. Speaking order A, B, C. Lines re-read today (2026-12-01): `settle.sh:1020-1063`; `refs/settle.md:95-99`; techref 797-824; SPEC 253-264, 498-500, 786; `cli/main.py:18-20, 559-596` (Grep); seed-brief 20-52.

## Response to Criticisms

1. **"no live session: unknown" asserts absence (B1, C2; X-001, C-005).** Conceded in full, as in Round 1. New support for C is below (FR-79): the plan already forbids turning a missing or old input into "no sessions".
2. **R-D2-8's writer-absent guard is a guess (B2, C1; C-008, A-005).** Conceded: file presence is defeated by hand-built entries and by `move_to_closed`, which writes closed entries with no `report-entry` at all (techref:805-806). But "no variant can do this" (B's A-005 REJECT) is too strong; a usable signal exists, see New Evidence 1.
3. **Decision 5 asks what it recommends deferring; Decision 2 adds a question (B3; C4; X-003).** Steelman: a parked issue should cost the owner zero questions until the owner reopens it, and the seed asks only for decisions "needed" (seed:42). Conceded for Decisions 4 and 5: they become a deferred list with a recorded recommendation, asked only on a scope change. Decision 2 stays, but under C's sequencing rule (asked only if the owner reopens D2), because seed:41 ("specified and tested today") and seed:33 ("C14 first") pull in opposite directions and only the owner can settle which wins for test code.
4. **AT-D2 fixtures "in C14's shape" while C14 is unknown (B4).** Rebutted. A's table marks AT-D2-1 to AT-D2-6 runnable only "after G3, G4, G5", and G4 is "C14 record defined" (variant-A.md:95, 114). A does not claim they run against an invented shape.
5. **A omits the `how` rule (C3).** Conceded. FR-80 says "`how` hidden until reviewed" (SPEC:263); R-D2-3 must carry it.
6. **A's read-only test is weaker than C's interrupted-publication test (C, strength 3).** Partly conceded: C's AT-5 belongs in the merge. Its exact setup waits on how `report-entry` publishes (S15c, SPEC:499), which no file in this checkout defines.
7. **A conflates column clipping with the FR-80 cap (B; C-007).** Conceded in Round 1; unchanged.

## Updated Assessment

B: its evidence discipline holds up; its `human_assignee` naming (techref:805, re-read) and its D3 residue sentence ("where the session lives", R-D3-4) are the two lines the merge most needs from it. Its build order still omits S5 and S12, which its own gate table requires.

C: I now rate C higher than in Round 1. Its advocate's own concessions (no runnable fixtures before authorization; caps are not defaults; identity join is a pattern, not a schema) remove most of what I opposed. C's D4 mechanism (compare, apply approved changes, compare again) also fits the issue's own acceptance line ("the copy ... is updated to match", AT-D4-1) better than A's compare-only check, provided C's R-D4-2 gate (owner names repository, files and the permitted operation) stays attached. I move C-010 to C.

## New Evidence

1. **A usable writer-absent signal already exists (C-008, A-005).** `settle.sh:1037` decides "writer absent" with one probe: `superclaude orchestrator report-entry --help` fails, then it prints `why=surface_absent`. Once the command exists, the same script tells "no entry for this key" apart by the command's first word `no_entry` (`settle.sh:1055-1057`; contract UNVERIFIED per `refs/settle.md:99`, item U1). So the repository already separates "writer absent" (probe fails) from "writer present, nothing there" (probe passes, zero entries or `no_entry`). The probe tests the command, not the files, so hand-built or `move_to_closed` files cannot fool it. The observer is a sibling command in the same `superclaude` click group (`cli/main.py:18-20`, `observe` registered at `:596`; no `orchestrat` match in `main.py` today), so the same fact is available to it without a guess. Whether the observer runs the probe as a subprocess, as closeout does, or checks the registered command in-process is an implementation choice; the in-process route's import cost and cycle risk are UNVERIFIED.
2. **The plan already states C's rule for the observer (X-001, C-005).** FR-79 (SPEC:262): "a missing or old file is its own state, never 'no sessions'", tested by "wrong-root, old, missing files each give their own state". That is C's "unknown is not absent" principle, already adopted for the same observer. The archived entry contract also carries `session_status` and `last_update` (techref:805), the likely sources for "no live session" and "stale"; both stay UNVERIFIED until C14.
3. **The length cap has one source (C-007).** S16's row reads "owner fills the FR-80 allowlist and cap" (SPEC:500). Neither A's `terminal.clip` nor C's 256 and 1,024 is that value.
4. **The restore's No branch is stated (A-003, C-012).** SPEC:786: "No: FR-45, FR-46 and FR-48 are dropped or rewritten against a new report skill." FR-48 is the single-writer rule, so on a No, D2 loses its writer and must re-target whatever replaces it; D1 has no daily run to filter.
5. **The seed answers part of X-002 itself.** Seed:41 puts "a fixture-based test" in the "specified and tested today" group, and seed:33 says "C14 first". The merge must honour both, which supports a "describe now, write code after C14 and a go" split.

## Proposed Merge Resolutions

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

## Revised Per-Point Table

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
