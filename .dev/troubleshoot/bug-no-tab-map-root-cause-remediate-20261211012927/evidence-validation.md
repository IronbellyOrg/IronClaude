# Evidence Validation Report (round 1 of 2, persisted by the parent from the validator's returned text)

**Report under validation**: REPORT.md.draft as of 2026-12-11T01:32:23Z
**Total citations**: 13 (8 file:line, 5 command). Verified 8, dropped 0, passed through 5 (command, no re-execution).
**Suggested report status**: partial (the mechanical rubric gave success; the validator suggested partial because of two uncited Diagnosis claims, below).

## Verified file:line citations
- `ccsession:764-772` (and :764, :766, :767, :771-772): verified; lock taken at 763, released at 773.
- `ccsession:413`: verified (`compgen -G "$PROJECTS_DIR/*/$1.jsonl"`, inside `session_saved` 411-414).
- `install.sh:110`: verified (`"timeout": 5`, used for all three registrations at 102-104).
- `~/.claude/settings.json:38`, `:77`: verified. A third `"timeout": 5` exists at `:337` (SessionEnd); the draft's "three hooks" wording needed it cited.
- `ccsession:544-557`: verified (lock_list, 4 second wait at 557).
- `ccsession:777-802`: verified (`orca_tab_reopen`; function closes at 803).
- `tests/unit/test_ccsession_tag.py:2739`: verified.

## Findings the parent acted on
1. "Oldest entry 2026-11-03" and "oldest transcript 2026-10-24" were not in the observation file: captured as O8.
2. The timeline sentence ("crossed roughly 900 entries after 153 new entries on 2026-12-10") contradicted the draft's own data: 153 is a count of file modification days, and 153 writes succeeded on 12-10 with the map already about 973 entries by that arithmetic. Removed; the draft now says the first failure time is not established.
3. "Two process-level lookups" overstated: `compgen -G` is a builtin. Reworded; the O(files x folders) split is marked an inference.
4. "Byte-identical installed copy" had no capture: captured as O8 (`cmp` same for four files).
5. Item 7 said "newest first"; the data is oldest first. Fixed.

## Structural assertions
A1 no, A2 skipped (diff_path null), A3 no, A4 no, A5 skipped, A6 skipped, A7 no, A8 no, A9 skipped, A10 no.
