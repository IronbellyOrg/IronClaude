## Rebuttals to the Variant 2 advocate

**(a) C-001 is Blocking, and the repair is to reword Task 9. The spec's fit order stays.**
- I concede the point that cost V1 most. V1's card offered "reorder the fit steps". That is not available. `source.md:205` and Revision 1 D-002 (`source.md:401`) fix the order, and requirements INV-003 (`merged-requirements.md:411`) says "progress dropped first, then `packages`". The first review's invariant probe already predicted the outcome: following that order "empties every progress row" (`.dev/reflect/pre-designSpec-20261222215123/adversarial/adversarial/invariant-raw.md:75`). Its repair note, `REPORT.md:86`, only asked to add step 2. So rewording is the plan author's job, not the owner's. My card's "owner-level choice" line was overstated, as V2 says.
- **Why the check cannot pass.**
  - Task 5 (plan line 92) defines `still_over_by` as what remains "after every row that may be dropped is dropped". So step 2 runs only when every row is already gone.
  - Task 9's bullet (plan line 162) needs step 2 and also needs "keeps `progress` rows for the first worktrees". Those two cannot both happen.
  - This holds whatever the byte size is. The size only decides whether step 2 runs. The plan's own figure (100 x 235 x 86 = 2,021,000 bytes against 1,835,008) says it runs.
- **Second mismatch in the same bullet.** It says "under `SWEEP_FILE_MAX_BYTES` (2 MiB)", but step 2 stops at the 1.75 MiB budget.
- **Wording that can pass** (replaces plan line 162):
  > A 100-worktree sweep file built by the test, each worktree listing 235 package entries of the real entry size (about 86 bytes as serialized by `to_json`), has a scan without `progress` that already exceeds `SWEEP_FILE_BUDGET_BYTES` (1.75 MiB). After both steps: `progress.omittedWorktrees` is 100, coverage is `partial`, and every `worktrees[]` entry cut from the last backwards has an empty `packages` list and an integer `packages_omitted`. The whole file is at or under 1.75 MiB, so under `SWEEP_FILE_MAX_BYTES`. The session rows are byte-equal to the uncut output, and `parse_sweep` returns state ok. A second fixture, with shorter package lists so the scan without `progress` is under the budget but with `progress` over it, keeps the first rows, sets `omittedWorktrees` above 0 and has no `packages_omitted` key.
- Product consequence to record, not a plan defect: at about 100 worktrees the band would carry no rows. Whether that is acceptable is the owner's call.

**C-011 is Blocking, not Medium.** I conceded V2 is right to look hard at this, but the grading text decides it.
- Plan line 225 pins "known worktrees over discovered". `merged-requirements.md:275` says "Fully measurable active worktrees over active plus unknown worktrees". Task 14 (plan line 234) sends the implementer to that file for the KPI labels.
- "Discovered" also counts finished or idle worktrees (Task 4, plan line 84). Following the plan text gives a different number from the requirements on any fixture with an idle worktree.
- `reflect-reviewer.md:119` says "a wrong number used in an acceptance check blocks".
- Repair: replace the phrase and add an idle-worktree fixture.
- My Round 1 worry, that the error shows only on a fixture with an idle worktree, does not change the grade. Line 122 asks whether the named check can pass while the spec's behaviour is wrong, and here it can.

**C-008 is Blocking. I move from my Round 1 lean to Medium, now conceding.**
- The Task 9 bullet (plan line 161) says that after a cut "only `progress` and the new `packages_omitted` key ... differ". Plan line 156 empties the `packages` list of each cut entry, so a third value differs.
- Revision 1 D-002 (`source.md:401`) says the old "only the new key differs" sentence is replaced. The replacement is still false at value level.
- The first review graded the old sentence Blocking on that same value-level reading ("PLAN 158 forbids the old-key change", `debate-transcript.md:339`). Consistency says the same grade here.
- Counter-reading, for the record: "differ" could mean keys added. Task 9's described tests (plan line 156) would pass either way.
- Repair: add "and the `packages` list of a cut entry is empty".
- Confidence 60.

**(d) C-003, C-004, C-006, C-009.** The principle I now use is this. A finding is Blocking when the plan's own text, followed literally, gives wrong behaviour or an unpassable check. It is Medium when the text is incomplete or thin and the obvious completion is right.
- **C-003 (Medium).**
  - Plan line 76 gives `unknown_worktree(reason)` no key or label. Task 9 (plan line 156) hands `build_document` only `result.worktrees[*].progress`, so a None entry loses the worktree's identity.
  - `WorktreeFacts` (`source.md:87`) has `worktree_key` and `label` as fields with no defaults. Building one without them fails loudly, and the fix is to pass them in. That is an obvious completion, so no named check changes.
- **C-004 (Blocking). I concede this one.**
  - Plan line 218 says the export is "the fields `parse_consumer` keeps". `source.md:248` says "the document unchanged". Plan line 92 says `parse_consumer` ignores unknown fields, so an additive field in the producer's document would vanish from the snapshot.
  - Task 13's bullets (plan lines 224-225) pass either way, which is exactly the line-122 case: a named check passes while the spec's behaviour is wrong.
  - This differs from C-006, where the plan text states the right behaviour.
  - Repair: "the progress document as read, strings sanitized, unknown fields kept", plus one bullet that an unknown optional field survives into the snapshot. Confidence 55.
- **C-006 (Medium).** Plan line 189 already states the `generatedAt` rule. Only the checks at line 196 are thin, and an implementation that follows the body text is right.
- **C-009 (Medium).**
  - `PackageFacts` appears in the plan only at line 76, in Task 4. Task 3 returns it per `source.md:93-94`. Task 2 already defines `TaskCounts` and `LedgerFacts` in the task that first needs them, so defining the type early is the obvious move.
  - Task 3's bullets assert counts and phases, so they are passable.

**(e) C-010 (live screen check) is Medium and can be carried, in Task 15.**
- Quality-gates line 22 and the template (line 18) allow a final live-run task only when it runs the shipped command "in a start state named by the Source's `## Launch contexts` block". `source.md` has no such block (grep count 0), so it cannot be a task. The gate also bars a verification-only task, so it cannot be a task of its own.
- Line 30 only bars REQ ids off `Covers:` lines, and the bullet needs none.
- As an acceptance bullet of Task 15, the last delivery task that changes the screen, it is allowed. Task 9's real-run bullet (D-003, `source.md:402`) is the precedent.
- It can pass without a terminal. `observe` has `--once`, `--width`, `--fixture` and `--sweep-dir` (`commands.py:466-520`).
- Not Blocking: WP8 (`source.md:312`) is a verification package the gate bars as a task. The line-level tests (plan line 239) and the goldens (plan line 253) already compare fixture counts cell for cell.
- Wording that can pass, for Task 15:
  > One run of `uv run superclaude observe --once --width 116 --sweep-dir ./artifacts/t15-sweep`, with the fixture folder holding a hand-built `latest.json`, prints a project row whose counts equal the fixture's. The output is saved as `./artifacts/t15-screen.txt`.
- UNVERIFIED: whether `--fixture base` or `--sweep-dir` switches the sweep group on. The executor must confirm that before the bullet can pass.

**(f) C-005 is Medium. The place is wrong and the cache hazard is real, so I concede V2's point.**
- `parse_sweep(data, file_name)` (`sweepfile.py:268`) and `read_sweep` have no clock. The observer clock "already used for `sweep_age_seconds`" lives in `build_view`, where `now` is available (`view.py:540-542`, `:1541`).
- `Collector._read_sweep` returns the cached `SweepRead` while folder, inode, mtime and size are unchanged (`collector.py:276-277`). A 30-second verdict computed at read time would freeze until the file is rewritten.
- The cache is right for the "older `observedAt`" rule, which compares reads and not clocks.
- Medium because plan line 196 tests one read at one moment, and the plan leaves two clean placements: `build_view` with `now`, or a per-cycle check in the collector.
- Which rule wins is also unstated. `observedAt` is `collected.end` (plan line 156), and the 1.0 s skew rule tests the same value (`view.py:38`, `:540-542`). A document 1 to 30 seconds ahead is "skewed" for the file line but accepted for progress. A skewed read still joins (`view.py:670` comment), so this is Medium.

## Updated assessment of Variant 2

- I rate V2 higher than in Round 1. It found three defects V1 missed that I now grade Blocking: C-004, C-008 and C-011. Its repair direction for C-001 ("respect the drop-first order") was right and V1's menu was wrong.
- V2's own Round 1 left it one grading step off. It applies the rule to V1's findings but also calls C-003, C-006 and C-009 Blocking on weaker grounds. Its own F5 and F6 claims admit the listed checks can pass.
- V2 still missed C-005 and C-012, and its summary said it verified the clock-placement concern but then emitted no finding.
- V2's provenance is weak: "model_observed: unknown".
- Net: V2 is better on breadth and V1 is better on grading discipline. The merge should take V2's finding list and the regraded set below.

## New evidence

- `still_over_by > 0` means every row is already gone (plan line 92). That proves the C-001 contradiction without any byte figure.
- Task 12's own instruction (plan line 203) says to locate the stale texts "with a search for `10 minute`". The help string at `commands.py:530` contains "10 minute sweep job". The obvious implementation catches it, so C-007 is a Note.
- C-013: `source.md:192` ends "Stage counts in `project.stageCounts` use the word, not the index". Task 4 (plan line 76) copies the rest of that line but not that sentence. The requirements example (`merged-requirements.md:166`) shows `{"spec": 1, "implement": 1}`, so the obvious implementation uses words.
- Task 9 says "under `SWEEP_FILE_MAX_BYTES` (2 MiB)" but step 2 stops at the 1.75 MiB budget. That is a second mismatch in the C-001 bullet.
- Arithmetic checked: 23,500 x 86 = 2,021,000. 1.75 MiB = 1,835,008. Break-even is 78.08 bytes per entry.
- The first review recorded this same order problem (`invariant-raw.md:75`) but did not decide it. Revision 1 then fixed the order.

## Concessions

- V1 missed C-008, C-011, C-006, C-009 and C-010, and C-004's grade was wrong (I now say Blocking).
- V1's "reorder" option was unavailable, and "owner-level choice" was overstated.
- V1 did not know about the cache hazard in C-005.
- V1's C-012 is a Note only. Numeric order makes Task 8 and Task 10 work.

## Per-point positions

| id | position | evidence | confidence |
|---|---|---|---|
| S-001 | MERGE | Form. Keep V1's by-id accounting and V2's grade words. | 60 |
| S-002 | NEITHER | Regraded: 5 Blocking (C-001, C-002, C-004, C-008, C-011), not 2 or 9. | 70 |
| C-001 | V1 on grade and need, V2 on fix direction | Plan lines 92, 97, 156, 162; `source.md:205`, `:401`; `merged-requirements.md:411`. | 88 |
| C-002 | MERGE | Plan line 69; `source.md:188`. | 90 |
| C-003 | V1 | Plan lines 76, 156; `source.md:87`. | 65 |
| C-004 | V2 | Plan line 218; `source.md:248`; plan line 92. | 55 |
| C-005 | V1 | `sweepfile.py:268`; `view.py:540-542`; `collector.py:276-277`. | 72 |
| C-006 | V2 on substance, Medium | Plan lines 189, 196; `source.md:414`. | 68 |
| C-007 | MERGE | `commands.py:530`; plan line 203. | 88 |
| C-008 | V2 | Plan lines 156, 161; `source.md:401`. | 60 |
| C-009 | V2 on substance, Medium | `source.md:93-94`; plan lines 61, 76. | 65 |
| C-010 | V2 on need, Task 15 bullet | `source.md:312`; template line 18; `commands.py:466-520`. | 60 |
| C-011 | V2 | Plan line 225; `merged-requirements.md:275`; `reflect-reviewer.md:119`. | 68 |
| C-012 | V1 | Plan lines 140, 171, 180. | 80 |
| C-013 | NEITHER | `source.md:192`; the matrix is the review's own artifact. | 62 |
| X-001 | V1 | Same as C-003. | 65 |
| X-002 | V2 | Same as C-004. | 55 |
| X-003 | NEITHER | Real gap, but Medium, and only as a Task 15 bullet. | 60 |

## Final grade proposal

| point id | grade | one-line reason |
|---|---|---|
| C-001 | Blocking | Task 9's "keeps rows" cannot pass once step 2 runs; reword the bullet and keep the order. |
| C-002 | Blocking | Expected phase `running` contradicts `source.md:188`; the fixture gives `blocked`. |
| C-003 | Medium | Unknown rows lack identity inputs; required dataclass fields force the obvious fix. |
| C-004 | Blocking | The plan's own export text contradicts "document unchanged"; the named checks pass either way. |
| C-005 | Medium | Clock rule placed where no clock exists, plus the cache-freeze hazard; two clean placements. |
| C-006 | Medium | Behaviour is in plan line 189; only the future `generatedAt` and retained-age tests are missing. |
| C-007 | Note | Task 12's own search for `10 minute` finds the help string. |
| C-008 | Blocking | The Task 9 bullet still says "only `progress` and `packages_omitted` differ"; the emptied lists also differ. |
| C-009 | Medium | `PackageFacts` is introduced after its first use; define it early. |
| C-010 | Medium | Carriable only as a Task 15 bullet; goldens already match fixture counts. |
| C-011 | Blocking | The plan's Known measure contradicts the cited requirements and can pass wrongly. |
| C-012 | Note | Numeric order makes Task 8 and Task 10 work. |
| C-013 | Note | The matrix omission is a review artifact; the plan gap is passable by the obvious reading. |

## Shared assumptions

- **A-001: ACCEPT with one gap.** I re-read these and they matched:
  - the plan lines I cite (61, 69, 76, 92, 97, 156, 161, 162, 189, 196, 203, 218, 225);
  - the `source.md` lines (87, 93-94, 188, 192, 205, 248, 312, 401, 402, 414);
  - `sweepfile.py:268`, `view.py:38` and `:540-542`, `commands.py:103` and `:530`, `collector.py:174` and `:276-277`;
  - `merged-requirements.md:275`.
  I did not open `coverage-matrix.yaml:159-165` or `source.md:152`.
- **A-002: QUALIFY.** The arithmetic is right (2,021,000 against 1,835,008; break-even 78.08 bytes). The 86-byte entry size is the plan's own figure and I did not measure it. The C-001 contradiction does not depend on it.

Skipped: I ran no tests and measured no sweep file. I did not verify the schema accepts an empty `worktrees[]`, or that `--once` renders the band for a hand-built sweep folder. Both are UNVERIFIED.
