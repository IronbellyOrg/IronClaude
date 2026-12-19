sha256 of the file the reader was given: a80a06e4924ae0ba2dcb4831bfd424b52181f0f4477d01cc99787fe6094b5acb
reader prompt: ./artifacts/reader-prompts/guide-read-3.md

I read lines 463 to 509 of `docs/user-guide/commands.md` against the code and found no disagreement of type A (text states something wrong) or O (text omits a condition it presents as complete). I found six notes (N, wording only). I sent the full report, with `file:line` evidence, to team-lead by message.

**Notes**
- **`dir=` claim (line 487):** "every built verb with a run prints the absolute run folder as `dir=`" is not universal. `status` opens the run itself, so `status --final` refused by another session's lock prints no `dir=` (`scripts/iterplan.py:2551`, `:2527`).
- **`--amend-config` (line 489):** "recorded in the run (not another file)" does not say that a run started from a pointer file loads whatever the pointer names now (`lib/intake.py:567-574`). The guide never mentions pointer files.
- **Work map (line 469):** "one task per person and feature" leaves out that a small task merges into another only on a `task-merge` ruling, and that a pair with no story gets no task (`lib/workmap.py:296-345`).
- **Unbuilt waves (line 469):** only waves 8 and 12 get a "wave <n> not built in this version" line. The refresh does not (`data/vocabulary.json:299-303`).
- **Permissions (line 491):** the permission-bit removal is recursive and runs for every verb, not only `status` (`lib/state.py:91-116`).
- **Pointer and stop (lines 487-488):** the code removes the pointer's `.binding` file too (`lib/workers.py:298-301`). The stop message adds "reinstall the skill" to the guide's "(start a new run)" (`lib/state.py:716-723`).

**What held:** the approval-line grammar and order, the cap of three review rounds, and the `E-ITER-REVIEW-STALE` rule with and without open Decision rows. The `apply --approved` refusals are all listed, and the `ready-check` rules match. Also equal: the install-change stop list, the `--take-over` and `--amend-config` behaviour, the `--status` reads and writes, the nine result-block keys, the run folder name and the default paths.

**Not checkable (no driver code):**
- The usage block and `--config` with `--resume`.
- Whether `--take-over`, `--amend-config` and `--refresh` need `--resume`.
- "Never a worker" and "no `--unattended`".
- The v6.1.0 status sentence.

**Not read in full:** `rulings.py`, `gh.py`, `tables.py`, `keys.py`, `render.py`, `journal.py`, `writeplan.py`, `selection.py`, `assignment.py`, `themes.py`, `links.py` and `cards.py`. I also did not open the worker agent file, the guard script or the `refs/` files.

| Status | Result |
|---|---|
| DONE | Read the section against the code and sent the full report to team-lead. |
| NEXT | None. |
