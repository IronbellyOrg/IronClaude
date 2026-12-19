### Variant 1 Advocate (opus class), Round 2 rebuttal

**Responses to criticisms**
- F1 "unpassable" (criticism right): plan:42 already requires `env -i` on every executable orca command except the labelled live reads, so the help citation (plan:31) can carry it, and plan:36 does not force a label and a live command onto one line. A correct document can pass. What remains true: the line rule at plan:60 also scans prose lines (the source's "`orca serve` exits 3", source.md:17) and, if it matches substrings, "Observation" or "observe" lines, so a careful writer has to reword. The repo's `_fenced_lines` (tests/docs/test_release_procedure.py:55-65) removes that friction. This is a real defect, but no acceptance outcome is forced wrong.
- F5 (criticism right): "its first `Verdict:` line" (plan:52) does not permit a second one, and one header line satisfies both plan:52 and plan:71. The "How to fill this in" section (plan:49) can say "set the verdict" without the `Verdict:` token. The conflict is not established; it is a Note at most.
- F6 (criticism right): plan:29 says "Take every fact from source sections ... Isolation design", and that section includes "by the pid printed at start" (source.md:31). The shorter bullet at plan:37 does not revoke it. F6 becomes a Note (wording).
- F4 grade: agreed, Blocking (Missing), the same grade as variant 2 F1. Both halves of the source.md:60 sentence are reduced to presence checks at plan:40,60.

**Concessions.** Variant 1 F1 is Medium, not Blocking. F5 and F6 are Notes. Variant 2 F1 is the stronger finding on C-001.

**Updated positions**
- S-001: superior = both; layout is not graded; confidence 60.
- C-001: superior = both, variant 2 leads. Variant 2 F1 is Blocking (Missing): the guard commands at plan:34 are untested (plan:40,60,82). Variant 1 F1 is Medium: prose and substring false positives are real but passable by rewording, and nothing named rests on the line rule failing. Confidence 75.
- C-008: superior = neither; variant 1 F5 becomes a Note; confidence 75.
- Plan-level item (source.md:67 exclusions not restated at plan:23): Medium. A real gap in the plan's Constraints, but no plan step directs a commit, push or upstream action (plan:27-102), and plan:3,14 point to the source, so nothing named rests on the restatement. Not Safety, because following the plan text crosses no boundary. Confidence 65.
- A-004: QUALIFY. The source defines "mutating" in substance: "creates or switches anything" (source.md:29) and "create, switch, close or reset a Run, worker or terminal" (source.md:71). The plan's verb list (plan:60) diverges: it adds `send`, `reply` and `serve`, and leaves out close and the draining `check --ack` (source.md:19). The plan list should be derived from source.md:71 plus source.md:19. This supports variant 1 F2 (Medium) and F3 (Medium). Confidence 70.
