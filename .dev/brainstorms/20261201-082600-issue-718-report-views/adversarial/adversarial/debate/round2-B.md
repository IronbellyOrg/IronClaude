# Round 2: Advocate for Variant B (analyzer persona), rebuttals

Round: 2. Speaking second (order A, B, C). Lines re-read today (2026-12-01): `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1025-1063`; SPEC `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` 253-264 and 498-500; seed-brief lines 1-58. Carried from Round 1 (not re-read this round): techref 799, 805, 809, 823; SPEC 786. Not read, UNVERIFIED: archived `exclude.py`, the issue-716 C14 record, OA-25a.

## Response to Criticisms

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

## Updated Assessment

**A:** stronger than I rated it on structure (gate-to-item mapping, "runnable today" column, `tests/observe/` placement, shared fixture). Its two real defects, "no live session: unknown" and file-shape writer detection, are both fixable by slot-in text from C and from `settle.sh`. Six decisions are too many for a parked issue; Decisions 4 and 5 become a deferred list.

**C:** the best model of what a display may claim (current, stale, absent, unknown), the right D1 key, and continuity as a testable requirement. Its weaknesses (unsourced caps, fixture wording, AT-1 bundling ten behaviours, no placement or per-item gate map) are edits, not redesigns. I now rate C above B on D1 and D2 content.

**B:** its value is the root-cause opening, `human_assignee` (techref:805) with the ban on inferring it from `assignees`, `session_id`-only records, and the D3 residue sentence. Everything else is thinner than A or C.

## New Evidence

1. **The writer-absent signal is a closeout probe, and it fits FR-80 word for word.** `settle.sh:1037` runs `superclaude orchestrator report-entry --help </dev/null >/dev/null 2>&1` and, on failure, prints `why=surface_absent` and exits 1. SPEC:263 says "titles and links only while `report-entry` is absent". The probe tests the command, not the files, so hand-built entries cannot fool it. Limits: a passing `--help` proves the command exists, not that its record has C14's fields (UNVERIFIED); and `settle.sh:1055-1057` shows `no_entry` as a first word the command may print for a missing key, a contract `refs/settle.md:99` marks UNVERIFIED. So "writer present, zero entries" is a legitimate state, which is FR-44's "zero rows".
2. **Where a subprocess probe would run is open.** Closeout runs it once per call; an observer refreshing a screen should not spawn it per frame. I did not check how `observe` refreshes (UNVERIFIED), so the spec should demand one shared predicate evaluated at start-up and on explicit refresh, and not name a mechanism.
3. **FR-79 (SPEC:262) is the plan's own "unknown is not absent" rule.** "A missing or old file is its own state, never 'no sessions'", with a test for wrong-root, old and missing. It supports C on X-001 and shows the rule is already plan policy for this observer.
4. **FR-80's wording closes C-007.** SPEC:263 says "block fields length-capped" with no number, and SPEC:500 says "owner fills the FR-80 allowlist and cap". No variant's number is sourced.
5. **Seed:42 limits the owner questions.** "Every owner decision needed is listed once, each with a recommended answer and what each answer would do." That favours a short list with answer lines and does not require a D3 or D4 question.

## Proposed Merge Resolutions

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

## Revised Per-Point Table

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
