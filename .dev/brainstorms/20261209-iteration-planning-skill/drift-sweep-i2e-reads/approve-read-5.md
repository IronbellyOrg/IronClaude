sha256 of the file the reader was given: b891e611ea45bbfbb0df8ae20348124ed5acda260bc244894095169217c06af2
reader prompt: ./artifacts/reader-prompts/approve-read-5.md

**Disagreements (A and O)**

O-1. Text line 31: "(a story with a `move` ruling is counted and deferred here too, although it gets no label row)". It reads as a rule for every story with a move ruling, so it is COMPLETE-CLAIMING.
- `routes()` counts and defers only keys in `inp.stories`, the map's stories (`writeplan.py:527-529`). A key that is in `moves` but not in the map is never counted. `build()` gives such a key its move rows through a separate loop (`writeplan.py:556-558`).
- A rebuilt map never contains a moved story. `selection.first_rules` puts it out with reason `moved` (`selection.py:157-163`). `assignment.py:375-377` takes only `in_out == "in"` rows. `workmap.selected_keys` is the set of assignment keys (`workmap.py:117-118`).
- So the count and deferral happen only for a story that is still in the map. That happens when the move ruling was recorded after the map was built, and then `live` and `plan-writes` were rerun.
- The text omits that condition. A reader would expect a moved story in a rebuilt plan to use up a label slot of its owner. It does not.

I found no A-type disagreement, where the text states a wrong value, order, count, code or exit.

**Notes (N)**

- N-1. Line 58 lists what gives `E-ITER-APPROVAL-REFUSED`. It does not list `without` or `accept-findings` with no list after it. Both are refused with that code (`brief.py:482-486`, `brief.py:499-505`). The words "any other word or order" probably cover this.
- N-2. Line 58 says "open Decision row". The code also counts status `regressed` as open (`review.py:360`, `review.py:376`).
- N-3. Line 54 says the approved row is planned only when nothing keeps it out. It does not list a switched-off `approved` kind (`writeplan.py:466`). Line 19 already says a switched-off kind is not planned.
- N-4. Line 58 says "read the brief again" for `E-ITER-APPROVAL-STALE`. The code messages say "run brief again" (`iterplan.py:2278`, `iterplan.py:2317`). The messages are not an acceptance check, so this changes nothing a reader would act on.

**What held (compared and found equal)**

*Step 1 (`live`)*
- Exit 1 when the plan is not built. `keys.tsv` is checked first and gives `E-ITER-SNAPSHOT-COUNT` (`iterplan.py:1731`, `iterplan.py:656-665`). A missing plan file has no code (`iterplan.py:1733-1742`). The four required files are `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv` (`live.py:149-158`).
- A failed GitHub read stops `live` before anything is written to `live/`. `live.read` writes nothing and `live.write` runs after it (`iterplan.py:1749-1765`).
- `E-ITER-GH-READ` and `E-ITER-SNAPSHOT-COUNT` come from `gh.py:311` and `snapshot.py:250`, the second one after one re-pull.
- Only two reads are tolerated: the blocked-by list (`snapshot.py:125-134`, giving `unknown`) and the trigger-label time (`live.py:188-205`).
- The projection is rewritten only on a byte change (`tables.write`, `tables.py:101-119`). The full read `.json` and `.tsv` are written also when there is drift (`iterplan.py:1765-1779`).
- The drift result is exit 1 with `code`, `drift` and `first`. The full list is in `errors`, which go into the receipt, and in the `drift` field of the `.json` (`live.py:373`).
- The compared columns are exactly `DRIFT_COLUMNS[1:]`: state, assignees, board value, milestone, open blockers, blocker read, pull requests, carry, picked-up. Board value is Iteration, no Iteration, or not on the board.
- Planned keys are the map's stories, else the selected-in rows, plus every open issue assigned to a person with status `left`, plus the effective `move` keys (`live.py:39-58`).
- The first `live` compares with the wave 1 snapshot, later ones with `plan-facts.tsv`. A key that left the plan keeps its row (`live.py:384-394`, `iterplan.py:1758-1764`).
- "Not in the earlier read" is raised only against a kept projection. It is excused for effective `move` keys (`live.py:125-145`).
- "Opened since the snapshot" means an open issue of an in-scope repository whose key is not in `keys.tsv` (`live.py:255-263`).
- `live --require-fresh` reads nothing and gives `E-ITER-LIVE-STALE` with exit 4. It fails when no read exists or the digest of `map.json` or the whole `rulings.tsv`, `config-change` rows included, differs (`live.py:349-428`, `iterplan.py:1720-1729`).

*Step 2 (`plan-writes`)*
- Exit 1 when there is no map, and exit 1 when a planned story is missing from the newest read. `E-ITER-LIVE-STALE` has exit 4 (`iterplan.py:1789-1819`).
- `apply-plan.tsv` is rewritten only on change. The result keys are rows, writes, re_read, left_alone, approved_rows, start_left, deferred and changed (`iterplan.py:1821-1835`).
- `apply-plan.tsv` is in the plan hash (`state.py:261`).
- The three row classes come from `classify` (`writeplan.py:193-197`).

*Step 4 (`brief`)*
- Exit 1 when there is no map. The stale checks (`live.stale_reason`, then `qa.plan_stale`) come first. The causes in `qa.plan_stale` match the list in the text (`qa.py:62-81`).
- The blocking-row check uses `E-ITER-REVIEW-CAP` with exit 5, over both review targets. A row counts when its strictest category is not `other` and its status is not `resolved` (`review.py:259-264`, `review.py:390-411`).
- A new loop starts when the hash of the config slice plus `live/plan-facts.tsv` and `keys.tsv` changes (`qa.py:89-99`).
- The plan review must be pass, accepted at the cap, or escalate with an open Decision row. Otherwise `E-ITER-REVIEW-STALE` with exit 4 (`iterplan.py:2147-2164`).
- After that comes the fresh-plan comparison with `E-ITER-LIVE-STALE` (`iterplan.py:2165-2175`).
- A failed self-check gives exit 1 and no brief (`iterplan.py:2179-2191`). `MapError` and `RenderError` give exit 1 with a message and no code (`iterplan.py:2177-2178`).
- No `HOME` gives `E-ITER-WORKER-STALLED` with exit 4 (`workers.py:47-57`, `brief.py:108-125`).
- A built brief returns exit 5 with the `DECISION NEEDED:` line carrying `approved ap-<run>-plan-<code>` (`iterplan.py:2192-2205`).

*Step 5 (`ruling approve`) and the approval line*
- The check order in `_approve` is exactly the nine-step order in line 58 (`iterplan.py:2242-2319`).
- Chat and relay are the only channels (`iterplan.py:2222`). The relay name, `--relayed-by` on chat, the ISO time, the run and the plan code checks match the text. The write-kind list is `vocabulary.json` `write_kinds`. The token form is `^(links|plan):L[0-9]+$` (`brief.py:451`).
- `parse_line` accepts the parts only in the order `without`, `no-publish`, `accept-findings`. A relayed line may be quoted (`brief.py:454-520`).
- The `E-ITER-REVIEW-CAP` check runs before the plan-review state check (`iterplan.py:2294-2308`). Every refusal exits 4 except `E-ITER-REVIEW-CAP`.
- The columns written to `approvals.tsv` match the schema (`iterplan.py:2324-2338`).
- `E-ITER-LIVE-STALE` and `E-ITER-APPROVAL-STALE` are ordered as the text says. The plan code covers `plan/map.json` and `rulings.tsv` without `config-change` rows (`state.py:320-376`).

*Line 13 (run opening and files)*
- The refusals match: run or `state.json` missing gives `E-ITER-RUN-NOT-FOUND` with exit 2 (`state.py:109-112`); lock missing or held by another session gives `E-ITER-RUN-LOCKED` with exit 4; a stopped run gives its own code with exit 4 (`state.py:179-192`, `state.py:716-723`).
- `live` (not `--require-fresh`), `plan-writes` and `brief` need `config.lock.json` and `facts.json`. `ruling approve` needs only `config.lock.json` (`iterplan.py:190-204`, `iterplan.py:647-653`).

*Write plan and brief*
- The row order (`writeplan.py:28-39`, `writeplan.py:559-566`) and the blocked-by kinds that cannot be switched on (`config.py:477-486`) match.
- Switched-off kinds and the iteration-off move case match (`writeplan.py:232-247`, `writeplan.py:489-490`).
- The three row classes, the assignee rows (`writeplan.py:274-355`) and the `move` story rows (`writeplan.py:483-522`) match the text.
- The route rule (`base_route`), the trigger-label limit (`thresholds.json`: `trigger_label_warn_per_login`) and the four watcher-only pieces match. An already-approved issue or one whose approval cannot be read is listed as left to a person (`writeplan.py:357-366`).
- The Pipeline table (`writeplan.py:104-129`) and the Status table (`release-pieces.json`) match.
- The list of conditions that keep the approved row out is complete against `writeplan.py:418-465`. The row is last.
- The brief matches: the opening sentence, the first line, the left-alone section, the launch routes, the watcher paragraph, the move note and the titles notice (`brief.py:33-36`, `brief.py:232-254`, `brief.py:284-305`, the template).
- The Decision entry for a left-alone Iteration of a carried-over or owner-added story matches (`writeplan.py:266-271`, `brief.py:257-269`).
- "Ends when" matches `state.ends_10` (`state.py:850-855`).

**Not verified or not read**
- The gate names "G11 live check" and "G12 approval". Only `SKILL.md:100` links G11 and G12 to wave 10, and I did not read it for the names.
- The review engine's rules for the cap of 3 rounds and when it records ESCALATE. I read only the reading side in `review.py` and `qa.py`.
- The number the line "`refs/review.md`" points to; I confirmed only that the file exists.
- `scripts/lib/ledger.py` does not exist in that folder, so it could not be read.
- `keys.py` and `rulings.py` beyond `_approver`, `read_effective` and `latest`: no sentence in the text rests on the rest of them.
- `workmap.load_inputs` internals and the `MapError` and `RenderError` classes beyond their use in `iterplan.py:2177`.
- I did not open `.dev/` or `tests/`, and I ran nothing.
