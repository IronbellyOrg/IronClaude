# Round 1 advocate statement: Variant 2 (sonnet, analyzer)

Date: 2026-12-03. Code claims checked: `sweep/models.py:226-252`, `sweep/report.py:905-927`. No `orca` command run.

## Position summary
V2 is the best base because it names the real question (may the observer read one sweep file) and marks every unproven fact UNVERIFIED instead of building on it. I defend its facts-only item 7, its blocked-items table and its failure handling, and I concede its summary/steps contradictions (see Concessions).

## Steelman
V1 (architect): its strongest argument is that one classifier gives one set of facts. It makes the fewest new keys by reusing the nine #409 dimensions already on `SessionRow` (`models.py:237-248`), it asks the owner a separate question about the new file source (U-001), and it adds a guard test that `adapter.py` gains no template. It is right that deriving steps and summary from existing data avoids inventing a new vocabulary, and right that the stable ids are the only two-way scaffolding worth having.

V3 (backend): its strongest argument is that a file contract between two processes needs integrity rules. Atomic replacement, size limit, duplicate-key and symlink rejection, last-good retention and "never mix publications" are real failure modes of a file hand-off that V1 and V2 leave open. Its per-field provenance (Orca, transcript, contract, git, fixture) directly serves the rule "never present synthetic fields as Orca fields", and its question-text export test (V-9) closes a leak V1 and V2 only mention.

## Strengths claimed
1. Root-cause framing: items 2-4 need facts that exist only on the sweep side; the real decision is "one file source", not a format (V2 section 1). The code agrees: rows carry `row_id` but no path, link, summary or steps (`report.py:838-857`).
2. Evidence discipline: V2 marks the row-to-worker join, any open verb and the PR link source UNVERIFIED and adds checks to settle them (V-8 to V-10), so no requirement stands on a guess.
3. Honest blocked table (section 5) with a fallback per item. It is the only variant that tells the owner what still waits, which is a stated success criterion in the seed brief.
4. Failure isolation: FR-9 shows "sweep data unavailable" and leaves Orca facts untouched. Orca-derived facts never depend on the sweep file.
5. Item 7 facts-only plus "watcher state" listed as unavailable follows the existing `UNAVAILABLE_FACTS` pattern (`view.py:134`) and the sweep skill "recommends nothing"; no new product logic.
6. Smallest viable requirement set (13 FR) that is still testable line by line.

## Weaknesses identified in others
1. V1 FR-7 reuses `safety_net.limit_seconds` as the staleness limit, but that value is `ASK_DELIVERY_LIMIT_S` (`report.py:922`), an ask-delivery limit, not a freshness limit for an observer. Wrong meaning borrowed.
2. V1 FR-6 joins on `session_id` while its own E12 says the id relation is UNVERIFIED; the requirement is written before the fact is known. (`models.py:228,236` shows two separate fields, `id` and `row_id`.)
3. V1 FR-2 puts all nine dimensions in JSON, which reverses the OQ-11 comment (`models.py:238`) with no owner question for that reversal.
4. V3 FR-3 `recommendation_text` and X-001 option b need a text generator; there is no source (sweep "recommends nothing"). The disclaimer "Suggestion only" does not remove the wrong-advice risk and V3 itself says advice "may look like permission".
5. V3 has 40 FR and an 8 MiB limit, a 45 s threshold and a 5 s skew rule with no evidence for any number; this is precision without data, and V3 FR-16 demands PR links with no named source.
6. V3 FR-13 forbids branch-name guessing yet the repo naming rule (`<login>/issue-<N>`) is a stated convention; it rejects the only available issue-link source.
7. V3 (b) "prepare for two-way" is in practice the same as V1/V2 (a) once C-6 forbids code, so it adds a label that can be misread as scope.

## Concessions
- V2 FR-4 adds a `summary` string while section 2.3 says no new sentences are written; the diff analysis is right. The summary must be deterministic from existing fields.
- V2 FR-6 `steps` has no defined source (V2 section 5 admits it). V1's derivation from `phase`/`lifecycle` is the only grounded source in the code.
- V2 has no integrity rules (atomic write, size cap, symlink) and no provenance per field; V3's are worth adopting in reduced form.
- V2 does not ask the owner the "may the observer read one file" question as a separate yes/no; V1's does.
- V2's "limit set at design time" for staleness defers a decision.

## Shared assumptions
- A-003 (someone runs the sweep often enough): QUALIFY. Unproven; accept only with a visible age label and a "stale" state, and record who runs the sweep as an open owner fact.
- A-004 (sweep scope covers the observer's sessions): QUALIFY. The JSON has `scope` and `window` keys (context note), so a mismatch can be shown; unmatched rows must print "unknown", never be merged.
- A-005 (JSON v1 plus keys gives report parity): REJECT as stated. Nine dimensions, links, steps and summaries are absent from the JSON today; parity is a claim to test by comparing report sections to keys, not an assumption.

## Per-point table
| Point | Preferred | Evidence |
|---|---|---|
| S-001 | MERGE: V2 size plus V3's atomic publish, regular-file only, last-good retention | V3 FR-27/32/40 are real file-handoff failures; V3's other 30 FR add numbers without evidence |
| S-002 | MERGE: V1 fact table with V2 root-cause lead | V1 table carries file:line status per fact; V2 explains why it matters |
| S-003 | MERGE: V2 four-letter package plus V1's separate file-source question | U-001 isolates the real rule change (Orca-only to Orca plus file) |
| C-001 | MERGE: sweep emits one deterministic `summary` built from class/rule/evidence | V1 avoids new prose; V2 key avoids the observer duplicating logic |
| C-002 | V1 source, V2/V3 shape: steps derived from `phase`/`lifecycle` as an ordered list with a closed state set including unknown | Only `phase`/`lifecycle` exist (`models.py:239-240`); V2 section 5 admits its own source is undefined |
| C-003 | V1 shape (flat keys plus one `dimensions` object) with a per-field source tag from V3 | `asks` precedent was flat additive keys (`models.py:249-251`); `observer_detail` nesting is not needed for compatibility |
| C-004 | MERGE: limit declared at design time on `observed_at`, last-good shown with a stale label (V3), not `ASK_DELIVERY_LIMIT_S` | `report.py:922` shows that limit is about ask delivery |
| C-005 | V2 (V1 same): PR link null until a source is verified | No PR source in `report.py:815-927`; V3 FR-16 names none |
| C-006 | V2 (V1 same): show copyable worktree path | A path is a sweep fact (`worktrees[].path`, `report.py:858`); V3 identifiers alone give the person nothing to act on |
| X-001 | V2: facts only, no advice text | Sweep recommends nothing; no recommendation source exists |
| X-002 | MERGE: issue link only on exact `<login>/issue-<N>` match, tagged "derived from branch name", else null | Repo naming rule makes it deterministic; V3's concern is met by the tag and null fallback |
| X-003 | V2/V1: stay read-only, keep stable ids only | #727 gates writing; V3 C-6 already forbids any code, so "prepare" adds nothing but wording risk |
| X-004 | MERGE: show `safety_net.last_scan_at` labelled "last sweep scan"; drop the `lapsed` flag; list watcher state as unavailable | `last_scan_at` is a sweep fact (`report.py:920`); `lapsed` rests on the ask-delivery limit, not watcher health |
