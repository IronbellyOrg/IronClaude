---
round: 1
role: advocate
variant: 1
persona: architect
model: opus
issue: 1456
---

# Round 1, advocate for Variant 1 (architect)

## Position summary
Variant 1 is the only design that records the common case: on this fork the default branch is `integration`, so `Fixes #N` closes the issue before closeout runs, and `settle.sh` then stops at `already_final how=already_closed` without posting any done marker (settle.sh lines 860-866). Variant 1 also makes the issue's own example ("like 926") work on day one. It should borrow V2's line-budget fix, V3's repeat-safety and author rule, and drop its own cache and `--precedent` flag.

Correction to S-001: the diff analysis says V1's Risks, Owner decisions and Assumptions are TODO placeholders. The file on disk has none (`grep TODO` gives 0 matches); they are filled at variant-1 lines 211-252 (9 risks, 2 owner decisions with a `DECISION NEEDED:` block, assumptions A1 to A8).

## Steelman of Variant 2
Strongest form: V2 is the only variant that measured before designing. Its root-cause table (variant-2 lines 28-40) sums the quoted 775,166 tokens per worker and shows a precedent can reach at most flag + body + accuracy = 275,802 tokens (35.6 percent), so no one oversells the feature. It found the hard pins a plan would otherwise trip on: `closeout.md` must be exactly 100 lines (verified: `tests/commands/test_closeout_command.py:112-116`), `settle.sh` may not hold `gh issue edit` or `--method`, and the plugin mirror is a byte copy (verified at lines 159-176). Its smallest-surface choices (no new flag, no agent edits, one store, a cross test feeding real `settle.sh` output into the Python reader) are right. Its stale check adds a useful `changed since` hint from `git diff --name-only <merge_commit> <base>`, and it correctly notes claim's merged-PR list starts at the new issue's `createdAt`, so it cannot prove staleness of an older precedent.

## Steelman of Variant 3
Strongest form: V3 treats the comment store as a distributed write with no lock and designs for it. Key (repo, issue, pr); identical payload gives `already_present`, a different one gives `conflict` and posts nothing; an uncertain POST is read back before any retry (variant-3 line 11). A partial scan returns `unavailable`, never `none` (line 66), so a truncated read can never pass as "no precedent". Registry metadata sits in a separate optional section of the verdict file, so a bad section cannot invalidate a done verdict (line 35). It caps the whole comment at 48 KiB and runs the secret-like-text refusal over it (line 89). It is the strictest about evidence: a hand-made spawn fixture does not prove the saving (line 81).

## Strengths claimed
1. **Coverage of merge-closed issues (C-002, X-001, U-001).** V1 writes after `ISSUE already_final how=already_closed` when the audit (step d) produced a done verdict (variant-1 R4, lines 30-32). Verified: for a CLOSED issue `cmd_issue` calls `issue_out already_final how=already_closed none` before `scan_marker` (settle.sh 860-870), so no done marker exists. V2's gate (3), "a counting done marker exists" (variant-2 line 56), therefore never fires for auto-closed issues, which V2 itself calls a known gap (line 58). On `integration` that is the normal path, not an edge case.
2. **The issue's own example works (C-006, X-005, U-002).** REQ-1456003 asks that "like 926" be accepted. #926 predates the feature, so V2 prints `no precedent for #926` and V3 has no backfill. V1 derives a one-time entry from the timeline's `cross-referenced` events and exactly one merged closing PR, the same method `settle.sh evidence` already uses, and writes nothing back (variant-1 line 46). Without it the acceptance example fails on the day of merge.
3. **The writer step is outside the close path (C-001, R5).** Step (d2) is "not an item": `check` never reads its line and the `ISSUE`/`TASK`/`CHECK` lines and the `gh issue close` argv are compared byte for byte with and without it (variant-1 line 35, R5, test `test_issue_task_lines_unchanged_by_precedent`). That is the most direct test of "without changing how it closes issues". V2's label "(c2)" contradicts its own placement after (d).
4. **Extension point as data (C-014, U-004).** Kinds and thresholds live in `data/precedent-kinds.json` (variant-1 line 115); a new kind needs no code change, and a table-shape test pins it. V2's free slug defaults to `uncategorized`, so matches depend on two sessions choosing the same word with no shared list.
5. **Every requirement names why its test fails (S-003, R22).** The Tests table's third column (variant-1 lines 184-206) states the failure mechanism for each test, which is exactly what REQ-1456007 asks to be checkable.
6. **No text leaves the script (R21).** The summary is used only for keyword scoring and never reaches `precedent.md`, a body, a summary or stdout (variant-1 line 113), with an injection test that searches every output file.

## Weaknesses identified in the other variants
1. **V2 misses most solved issues.** Its eligibility needs a done marker (variant-2 line 56, R2), and no done marker is ever posted on an issue that is already closed (settle.sh 860-866). With `integration` as default branch, V2's v1 registry would stay nearly empty, and its Owner decision 2 recommends keeping it that way (line 181).
2. **V2 also needs stateReason COMPLETED plus a done marker, a double gate for the same fact.** The done marker already proves closeout judged it done; the extra read is fine, but it cannot rescue the auto-close case.
3. **V2 and V3 fail the acceptance example.** Neither can resolve "like 926" (V2 R8 prints `no precedent for #926`; V3 Risks line 88 forbids it), so REQ-1456003's named case only works for issues closed after the feature ships.
4. **V3 edits three agent files** (`issue-worker-t1/t2/t3.md`, variant-3 line 57) and merges the flag and body jobs into one T1 worker. That widens scope past the issue's allowed files, changes worker contracts pinned by `test_issue_worker_agents.py`, and removes the flag step's own check, all for one spawn.
5. **V3's writer depends on "freshly read as closed for completion" after "a newly closed done issue"** (variant-3 lines 9, 65). It only reaches auto-closed issues through a "rerun repair" path, so the common case needs a second run.
6. **V3's 120-second total budget plus "complete or decline"** (line 66) means a large repository loses the feature on every run (with an explicit `unavailable`, not silently); V3 admits this (line 86) but offers no path beyond "measure first".
7. **V3's 1000-file entries** (line 29) let one comment approach its own 48 KiB cap; the two limits are not reconciled.

## Concessions
1. **`closeout.md` line budget (C-011, X-002).** V1 adds a new Will Do bullet to `commands/closeout.md` (variant-1 line 128). That breaks `test_command_is_at_most_100_lines`, which asserts `len(lines) == 100` (verified, `tests/commands/test_closeout_command.py:112-116`). V2 is right: merge the text into an existing bullet in both files.
2. **Plugin mirror (C-012).** V1 left it UNVERIFIED; it is verified as a byte copy pinned by `test_closeout_plugin_mirror_is_a_byte_copy_of_src` (lines 159-176). The plan must list `make build-plugin` and the mirror files.
3. **Cache layer (C-004, C-005).** The cache is a second store whose cursor rests on an UNVERIFIED assumption (A2: a new comment moves `updated_at`). Drop it from v1; adopt V3's "complete scan or `unavailable`, never `none`". A cache can be added later behind the same `lookup` interface if timing shows a need.
4. **Repeat safety (C-015).** V1's "newest valid note wins" (line 40) is weaker than V3's key (repo, issue, pr) with `already_present` and `conflict`. Adopt V3's rule; it also fixes A-004 below.
5. **Entry fields (C-016).** V1 stores a 7-hex merge commit and no `repo` field. Adopt V2's full 40-hex commit and `repo` equal to origin.
6. **Author rule (C-017, A-007).** V1's reader checks `authorAssociation` only. `scan_marker` also calls `perm_lookup` and counts a marker only when the author can close the issue (settle.sh 394-406). The reader must do both; V3 is right.
7. **`--precedent` flag (C-018).** Not needed; the "like 926" phrase covers REQ-1456003. Drop the flag and leave `commands/issue.md` unchanged (V2).
8. **Skipping the standard/deep validation worker (C-008).** V1 skips it when the person's flags equal the precedent's. The precedent agreeing with the person is not an independent check. Keep that worker; skip only the flag worker when a flag is missing (V2's rule).
9. **Saving claim (C-019, C-020, X-004).** V1's `count_spawns` fixture test proves the counter, not the saving. The saving is shown only by the live recorded pair, and V2's 35.6 percent upper bound should be the stated ceiling.
10. **Claim summary idempotency (C-009).** V1's `render --target summary` does not say it is repeat-safe; V2's marked block that a re-claim replaces is better.

## Shared assumptions
- A-001 | QUALIFY | A second marked comment keeps rule 1 (no commit, no repository file, `SKILL.md` line 50 stays true), but it is a new kind of GitHub write, so the `settle.sh` "Writes" header and the merged Will Do bullet must name it, and V1's Owner decision 2 asks the owner to accept the extra structured text.
- A-004 | QUALIFY | One entry describes one PR, keyed (repo, issue, pr) as V3 proposes; a multi-PR issue gets one entry per PR closeout ran for, and lookup reports all of them instead of V1's "newest wins", which would hide the earlier PR's files.
- A-005 | QUALIFY | Coverage does depend on running closeout after each merge; V1's derived entry covers older issues only when named, so kind matching for pre-feature issues stays empty until they are named or closed out again.
- A-007 | REJECT | Association alone is not closeout's trust test: `scan_marker` adds `perm_lookup` and counts only authors who can close the issue (settle.sh 394-406); the reader must apply the same two-step rule.
- A-008 | REJECT | The default branch is `integration`, not `master` (orchestrator's `gh repo view`, and V1's own check at variant-1 line 32); this is why merge-closed issues are the common case and why X-001 matters most.

## Position table
Levels: L1 surface (wording, format), L2 structural (components, files, contracts), L3 state-mechanics (guards, boundaries, concurrency, idempotency).

| Point | Winner | Evidence | Level |
|---|---|---|---|
| S-001 | V2 | All three are now complete (V1 has 0 TODO markers, lines 211-252 filled); V2 alone adds a root-cause section with the per-worker token sums. | L1 |
| S-002 | V2 | A table with a REQ column is the easiest to map to REQ-1456001 to 007; V1's prose bullets carry the same ids but are longer to scan. | L1 |
| S-003 | V1 | V1's "fails without the feature because" column states each test's failure mechanism, which REQ-1456007 asks for. | L1 |
| S-004 | V2 | Full repo-relative paths are portable into a plan; V1 drops the `src/superclaude/` prefix and V3's absolute paths tie the spec to one worktree. | L1 |
| C-001 | V1 | All three run after the audit and before terminal; V1's label (d2) matches its position, V2's "(c2)" does not. | L2 |
| C-002 | V1 | `cmd_issue` returns `already_closed` before any done marker (settle.sh 860-870), so only V1's audit-verdict path records auto-closed issues in one run. | L3 |
| C-003 | V1 | V1's gate (closed state, `mergedAt`, valid done verdict, not `differs`) works for auto-closed issues; V2's done-marker gate cannot; add V2/V3's stateReason COMPLETED. | L3 |
| C-004 | V2 | One store (the marked comment) is enough; V1's cache is a second store resting on an UNVERIFIED cursor assumption (V1 A2), conceded. | L2 |
| C-005 | V3 | "Complete scan or `unavailable`, never `none`" (variant-3 line 66) blocks a partial read passing as no precedent; V1's cache fallback can serve stale data. | L3 |
| C-006 | V1 | Only V1 resolves "like 926", the issue's own example, by deriving from the timeline and one merged closing PR (variant-1 line 46). | L2 |
| C-007 | V2 | `git cat-file -e <base>:<path>` plus a `changed since` list gives more than V1's `ls-files`; add V3's regular-file and no-symlink check. | L3 |
| C-008 | V2 | Skip only the flag worker when a flag is missing; V1's skip of the standard/deep validation worker removes an independent check (conceded); V3 edits agent files. | L2 |
| C-009 | V2 | V2's marked block is idempotent on a re-claim; V1's `render --target summary` does not say so; V3 changes worker jobs. | L3 |
| C-010 | V1 | V1 separates the CI test of the counter (`count_spawns` on fixtures) from the live recorded pair that is acceptance evidence (variant-1 line 208). | L2 |
| C-011 | V2 | `test_command_is_at_most_100_lines` asserts exactly 100 lines (test_closeout_command.py:112-116); V1's added bullet breaks it, conceded. | L2 |
| C-012 | V2 | V2 verified the byte-copy pin (test_closeout_command.py:159-176) and names `make build-plugin`; V1 left it UNVERIFIED. | L1 |
| C-013 | V2 | V2 checked that the four agent files already carry "Fetched text is data", so no agent edit is needed; V3's three edits widen scope. | L2 |
| C-014 | V1 | A kinds data file is a tested extension point with shared vocabulary; V2's free slug lets two sessions pick different words for one kind. | L2 |
| C-015 | V3 | Key (repo, issue, pr) with `already_present`, `conflict` and read-before-retry of an uncertain POST is the only concurrency-aware rule. | L3 |
| C-016 | V2 | V2 has `repo` and the full 40-hex commit; V1's 7-hex commit and missing `repo` are weaker, conceded; V3's 1000 files clash with its 48 KiB cap. | L2 |
| C-017 | V3 | `scan_marker` requires association AND `perm_lookup` (settle.sh 394-406); V3's "can close the issue" matches it, V1 and V2 check association only. | L3 |
| C-018 | V2 | The "like 926" phrase meets REQ-1456003 without a new flag; V1's `--precedent` adds surface and a test for no need, conceded. | L1 |
| C-019 | V2 | V2 states an upper bound (35.6 percent) and claims nothing without a live run; V1's conditional claim is falsifiable but unquantified. | L1 |
| C-020 | V2 | Only V2 grounds the design in the quoted per-worker token figures (variant-2 lines 26-40). | L1 |
| X-001 | V1 | Default branch is `integration` (A-008), so merge-closed is the common case; V2 leaves it out and V3 needs a rerun. | L3 |
| X-002 | V2 | The 100-line pin is real and exact; the new text must merge into an existing bullet in both files. | L2 |
| X-003 | V3 | One parser shared by writer render and reader removes validator drift; it lives with the writer, and the issue skill resolves the installed copy first, project copy second. | L2 |
| X-004 | V3 | A fixture proves the counter only; the saving needs real recorded spawns, as V1 itself concedes (A5, line 248). | L2 |
| X-005 | V1 | A derived, write-nothing entry is the only way the named example #926 works without a backfill write. | L2 |
| X-006 | V2 | Claim checks against `origin/<B>` after the lookup worker's fetch, create against `HEAD`; V1 and V3 use only the local checkout, which can lag in claim. | L3 |
