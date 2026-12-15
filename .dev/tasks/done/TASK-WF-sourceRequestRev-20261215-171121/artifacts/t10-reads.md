# Task 10 reads: hard-edge sources and the write plan

## Hard-edge sites

`grep -n "hard" scripts/lib/selection.py` (saved in `./artifacts/t10-hard-grep.log`) gives 10 lines (46, 218, 389, 392, 404, 405, 408, 410, 415, 433). They are 5 sites that build a hard edge (lines 389 and 392, 404, 405 and 408, 410, 415) and 3 lines that only declare, read or pass the list (46, 218, 433). Sites found: 5. Rows in the section "Where the hard edges come from" of `refs/dependencies.md`: 5. Equal.

| Site (selection.py, `load_inputs`) | Grep lines | Row of `refs/dependencies.md` |
|---|---|---|
| the `hard-depends-on` field of each card, after `apply_card_rulings` (`:383`, `:389-394`) | 389, 392 | "the `hard-depends-on` field of the story's card (after any `card` ruling for that field has replaced it)" |
| `hard` lines of the `## Dependencies` section of `plan/buckets.md` with a `to` (`:396-404`) | 404 | "the `hard` lines of the `## Dependencies` section of `plan/buckets.md`" |
| `hard` rows of `plan/link-dependencies.tsv` (`:405-409`) | 405, 408 | "the `hard` rows of `plan/link-dependencies.tsv`, which `apply links` writes at wave 4" |
| rows of `blocked-by.tsv` with a blocker whose state is open (`:410-414`) | 410 | "the issue's open blockers read from GitHub (`blocked-by.tsv`), whose blocker is still open" |
| `dependency` rulings whose value is exactly one key (`:415-419`) | 415 | "a `dependency` ruling whose key is the story and whose value is exactly one story key" |

The other grep lines are not sites: line 46 declares the `hard_edges` field of `Inputs`; line 218 (`decide`) reads it for rule 16; line 433 passes the sorted, de-duplicated list into `Inputs`.

## Code ranges read

All in `src/superclaude/skills/sc-iteration-plan-protocol/`:

- `scripts/lib/selection.py:139-248` (rules 15 and 16 over `hard_edges`), `:373-437` (`load_inputs`, the five sites), `:276-284` (`apply_card_rulings`).
- `scripts/lib/themes.py:34-39` (`ORDER_KINDS`), `:131-171` (`parse_dependencies`), `:174-199` (`find_cycle`), `:205-305` (`check_text`: parse, evidence, key known, partial scope, conditional condition, cycle), `:308-329` (`check_file`).
- `scripts/lib/links.py` was not needed for the edge kinds; the link report rows reach this ref through `plan/link-dependencies.tsv`, read at `selection.py:405-409` and `workmap.py:671-679`.
- `scripts/lib/workmap.py:32` (`LANE_KINDS`), `:133-197` (`lanes_for`), `:200-274` (`start_info`), `:464-493` (unblocks count, the cross-owner cycle check), `:624-709` (`load_inputs`: the edge sources).
- `scripts/lib/live.py:19-34` (projection columns), `:60-145` (`projection`, `drift`), `:236-420` (`read`, `write`, `previous_projection`, `stale_reason`), `scripts/iterplan.py:1723-1785` (`_live`), `:1791-1852` (`_plan_writes`), `:2106-2360` (`_brief`, `_ruling_approve`, `_approve`).
- `scripts/lib/writeplan.py:1-545` (whole file: order, routes, Pipeline rules, rows, approved-row conditions), `scripts/lib/brief.py:1-528` (whole file: first line, the sections, `check_brief`, `parse_line`), `scripts/lib/review.py:351-411` (`open_decision_rows`, `acceptance_problems`, `blocking_rows`, `refuse_while_blocking`), `scripts/lib/rulings.py:138-170` (ruling checks), `scripts/lib/state.py:334-368` (the plan hash covers `apply-plan.tsv`, not the `config-change` rulings), `data/release-pieces.json`, `data/thresholds.json:7-8`.
- Checks run: `./artifacts/t10-test.log` (1468 passed), `./artifacts/t10-values.log` (every route, level and Status word of `approve.md` is in `release-pieces.json`, and every Status word of the JSON is in the table), the banned-pattern grep over `dependencies.md` and `approve.md` (no hit) and a grep for write wording (`gh`, a git write, an API method): no hit.

## Corrections

`refs/dependencies.md`: the patch hunk applied cleanly. Every sentence was read against the code above. Changes:

1. Wave 7 bullet: the patch named only the cycle among one owner's lane edges. The code also looks across owners when no other problem was found (`workmap.py:476-493`). Added.
2. Wave 10 bullet: the patch said `live` reads each planned story's open blockers. The projection holds nine more values per story (state, assignees, board iteration, milestone, blocker read, pull requests, carry-over, picked-up), and drift is reported for each of them (`live.py:19-32,129-145`). Stated, with the `unknown` blocker read.
3. Sentences found correct: the two line forms; the table (`ORDER_KINDS` for the cycle column, `LANE_KINDS` for the lanes column, the notes for `conditional`, `completion` and `partial`); the five sources; the three parse and check rules; the wave 5 rule 16 sentence. A dependency ruling with a value that is not one key is read as nothing (`selection.py:415-419`, `KEY.fullmatch`).

`refs/approve.md`: the patch hunk conflicts (it describes the later version's board write). The file was written by hand from this branch's code. Differences found and applied against the patch text:

4. The patch said a yes lets `apply --approved` write the rows. This branch has no such write: the brief's own sentence says nothing is written to GitHub (`brief.py:33`), and the ref says an approval records the go and changes no board.
5. The patch said a story with a `move` ruling gets a board row and an Iteration row, and that a switched-off Iteration kind gives such a story no row. On this branch a story that is out of the plan is not in the map and has no row (`writeplan.py:508-512`); the Iteration piece never writes over a set value (`:247-272`). Removed.
6. `live` and the drift line: the old text and the patch said the message lists each difference. The result line gives the count and the first (`iterplan.py:1778-1781`); all are in the receipt `errors`. Corrected.
7. Left-alone Iteration: a story selected as `carried-over` or `owner-added` whose Iteration is set to another value adds a decision to the brief (`writeplan.py:266-271`, `brief.py:254-265`). Added.
8. The brief: the sentence list follows `brief.py:229-251` (the opening sentence, the counts, restricted rows, launch routes, the `move` sentence, the watcher paragraph) and the template sections (`templates/build/approval-brief.md`). The patch's text about "the first sentence ... lets apply --approved write" does not apply.
9. `refuse_while_blocking` covers the links and plan reviews (`review.py:34,390-411`), so `brief` and `ruling approve` name both in the cap refusal. Stated.
11. After review 1 (Table B items of `verification-planning-2.md` checked against this branch): B2 holds, so step 4 and the approval-line paragraph now say a row whose report cannot be read back counts as the strictest kind (`review.py:23-28,233-268`); B10 holds, so `dependencies.md` says a merge-scope pair is skipped when it would close a cycle (`workmap.py:148-159`); B15 held and is corrected (point 6). Also added: the full list of `E-ITER-LIVE-STALE` cases shared by `brief` and `ruling approve` (`qa.py:62-81`, `live.py:408-420`), the hard prerequisites `live` reads and their effect on the approved row (`live.py:331-335`, `writeplan.py:453-457`), a story waiting for itself in `check buckets` (`themes.py:290-291`), the write-only filter of the brief's counts (`brief.py:130-132,229-235`), and the codes of the `live` refusals (`iterplan.py:662-671,1737-1762`).
10. Values: the Pipeline levels (`Worktree`, `Full`, `Full Submit`, `None`), the Status options and the routes are in this branch's `data/release-pieces.json` (`./artifacts/t10-values.log`).
