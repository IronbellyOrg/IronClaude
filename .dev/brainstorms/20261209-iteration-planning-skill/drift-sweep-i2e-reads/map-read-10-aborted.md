sha256 of the file the reader was given: 4c9fbf44842269269b90d6bee999b1fba43940ec392ba04a278762f1ebbcbe48
reader prompt: /tmp/i2e/reader-prompt-template.md with FILE and CODE filled in

NOT COUNTED AS A READ. The worker sent this reader a status message while it was still working ("return your full report now"), so it stopped early and did not read `state.py` or `iterplan.py` (only a grep). The redo is `map-read-10.md`. What follows is a condensed copy of its returned text (not verbatim).

Disagreements (A and O): none verified.

Notes (N):
1. Line 6 "older than the run's files": the code compares bytes of the rebuilt map with the file (`iterplan.py:1668-1669`), not ages.
2. Line 57 `dependency` value: `workmap.py:666` strips the value before the match; `workmap.KEY` (`workmap.py:33`) allows any number of digits, `keys.RE_KEY` (`keys.py:13`) at most 9.
3. MAP-20 "followed at once": the label regex starts with `\s*` (`mapcheck.py:425`).
4. Line 12 dependents count has no `from != to` filter (`workmap.py:464-466`), while `lanes_for` (141) and `start_info` (207) drop self-edges.
5. The readers of `include`, `task-merge` and `assignee-remove` rulings do not check the author (`mapcheck.py:62-65`, `workmap.py:338-345`, `workmap.py:414-418`, `mapcheck.py:245-249`); authorship is enforced at `ruling add` (`rulings.py:250-252`) and by MAP-23.

Not verified (as listed by the reader): line 57 `assignee-remove` login against the `assignees` column of `ongoing.tsv` (`rulings.py:139` reads `ctx["assignees"]`; `workmap.py:612-615` and `assignment.py:385-388` build `assignees` from `issues.tsv`); `task-merge` proposed by the last `build map`; MAP-10 "open question" (no filter in `map_10`); MAP-15 `links.repeat_safe`; MAP-2 and MAP-21 source questions; lines 5, 13, 16 to 18, 22 and 63 to 73 (iterplan.py and state.py not read).
