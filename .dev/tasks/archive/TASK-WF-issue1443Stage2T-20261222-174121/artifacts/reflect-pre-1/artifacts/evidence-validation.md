| Status | Result |
|---|---|
| DONE | Re-read every cited line in the review card and the coverage matrix. All seven findings and all ten inferred rows hold. |
| NEXT | None. |

**Counts:** 46 citations total, 46 re-read, 0 dropped. That is 17 in the findings block, 19 more that appear only in the card's prose, and the 10 quotes in the matrix. Findings and requirement rows were each kept or dropped as a whole, and none was dropped.

The validator brief says a zero-drop result is suspect, so I checked beyond whether the lines exist. For each finding I confirmed the cited text supports the claim.

**Review card findings**
- **F1: kept.**
  - `tests/sweep/conftest.py:78-79` shows `GitFake.__call__` with the `from superclaude.cli.sweep import probes` import inside the method.
  - A search found no top-level `probes` import in that file, and `GitFake` is a `@dataclass` at line 52-53, so a `limit=probes.OUTPUT_LIMIT` default would raise `NameError` when the file loads.
  - The plan instruction is at plan line 34. The cited range 34-42 contains it, and line 42 is the pytest command that would load that file. Narrowing the range to line 34 would be tidier but is not required.
- **F2: kept.**
  - Plan line 89 contains the quoted text "so no file exists on disk and status reports them as deleted".
  - `tests/sweep/test_git_config_hole.py:95` contains the quoted "control failed" assert.
  - Lines 73-76 (`make_stat_dirty`) and 176-183 show the existing filter test builds a real file on disk and makes it stat-dirty twice. Plan lines 89-91 do neither for `zz-last.dat`.
- **F3: kept.**
  - The quote is at plan line 109, inside the cited 106-109.
  - Plan lines 71-72 are the batch-size and joined-stdin checks in Task 3.
  - `probes.py:1389-1399` is the old code: one `ls-files` read, then one `check-attr` call with all paths. With a stand-in `_git`, as plan line 106 says, nothing bounds that, so the old code passes.
- **F4: kept.**
  - `probes.py:438-448` shows the shortcut comment, `subprocess.run` with `capture_output`, and the size check after the child exits.
  - Plan line 23 states the chosen method.
  - Spec lines 18 and 19 (`source.md`) support "a bounded reading method" and the memory risk.
  - The claim also says the spec allows an equivalent. That rests on spec line 1 ("bounded reader or equivalent") and line 24 ("bounded reading or a reliable alternative"), which are real but not in the findings block. Add them to the block if you want it airtight.
- **F5: kept.**
  - The quote is at plan line 95, and `probes.py:1389` is the `ls-files` call.
  - Using the plan's path format (`d<number>/<100 characters>.txt`), 90,000 entries come to about 10 MB, over 8,388,608 bytes. `ls-files` fails before `check-attr` runs.
- **F6: kept.**
  - Spec line 27 names "sync verification" in the effort-estimate block, which spec line 22 labels "worker estimate, not measured".
  - A search of the whole plan for "sync" finds nothing, and the Makefile `verify-sync` target (line 191 onward) covers skills, agents, commands, hooks, templates and output styles, none of which the plan edits.
  - Weak point: plan lines 108-111 are Task 5's acceptance bullets and do not by themselves show that sync verification is missing. The proof is that the search finds nothing in the whole plan. No change to the verdict.
- **F7: kept.** Spec lines 43-51 are the cheatsheet rows for binary paths, safe arguments, time limits, worktree-state fields, history cleanup and consumer tests. `t1-card.md:11-32` is the matrix table, and INF-001 to INF-010 contain none of these items.

**Prose citations, all re-read**
- The first group, in the "What I checked" section, held:
  - `probes.py` lines 118, 198, 269, 411, 447-448 and 1424-1428.
  - `test_probes_allowlist.py:2161-2173`.
  - `commands.py:534`, the only other `_git` caller. A search for `limit=` in that file finds nothing.
  - `test_probes_allowlist.py:3180-3274`, which includes the odd-count case at line 3244.
  - `observation.py` lines 254-275, 342-346 and 432-436.
- The second group also held: plan lines 23, 32, 71-72, 95, 106-109 and `source.md` lines 1, 18, 24, 27, 43-51.
- Not checked: the contents of `invariant-probe.md` (INV-001, INV-002, INV-004, INV-015, INV-016). The file exists, but I did not open it, and the card cites those probe results without file:line. I also did not check the debate item IDs (C-001 to C-008).

**Inferred rows in `t1-card.md`:** every quote matches its cited line of `source.md` word for word.
- INF-001: kept. `source.md:18` contains the quote.
- INF-002: kept. `source.md:35` contains the quote.
- INF-003: kept. `source.md:35` contains the quote.
- INF-004: kept. `source.md:35` contains the quote.
- INF-005: kept. `source.md:35` contains the quote, which continues the sentence "so the remaining acceptance check must prove...".
- INF-006: kept. `source.md:37` contains the quote at the end of its paragraph.
- INF-007: kept. `source.md:24` contains the quote as the first part of the line.
- INF-008: kept. `source.md:25` contains the quote.
- INF-009: kept. `source.md:26` contains the quote.
- INF-010: kept. `source.md:27` contains the quote.

KEPT_FINDINGS: F1,F2,F3,F4,F5,F6,F7
