sha256 of the file the reader was given: b165b494626b3f556a7d76efec6653070cc21d3c644caf2f2fc3c597f0051795 (SKILL.md); c06c5ee31690ad9cf7a573e83ae9b1a0080b94adf603840cc61878122e3e82c3 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-A-read-10.md

**Disagreements (A and O)**

**1. A (Medium; low practical reach). The OVERWRITE-REFUSED row says "an accepted `intake --amend` moves the recorded hash of the team file".**
- Text: row `E-ITER-OVERWRITE-REFUSED`, in the parenthesis about the hash of an installed file. The JSON entry has the same wording.
- Code: `intake.amend` at `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py:687-689` returns `[]` when `config_diff` finds no changed top-level key, before it reaches `state.reset_config_baseline` (`intake.py:704`).
- `config_diff` compares parsed JSON (`intake.py:654-659`). A formatting-only edit followed by `intake --amend` is accepted. It leaves `config.lock.json` unchanged and the baseline hash unmoved.
- `iterplan.py:608` still calls `intake.write_facts` with the new file hash. The next worker-wave start or `worker --end-check` compares the new file bytes with the old baseline (`state.py:687-705`, `workers.py:256-259`). That raises `E-ITER-OVERWRITE-REFUSED` and marks the run stopped.
- The text reads as the whole rule, so I mark this COMPLETE-CLAIMING. The baseline moves only when at least one top-level key changed, and only when an install baseline already exists (`state.py:711`).

I found no other A or O disagreements in the 19 rows or their JSON entries. The JSON entries carry the same text as the table rows, cell for cell, except that the table's "none" is `null` in the JSON.

**Notes (N, wording only)**

- **N1.** OVERWRITE-REFUSED: "a stop for this cause, at either place, marks the run stopped". "This cause" is the installed-file hash change only.
  - The other cause at `--end-check`, a foreign file change or new file, raises at `workers.py:531-536`. It appends a `STOP` line to `record.md` but never sets `state["stopped"]`. Only `check_install` does that (`state.py:696`).
  - The sentence sits inside the hash parenthesis, so it is correct. A reader could still apply it to all three causes.
- **N2.** OVERWRITE-REFUSED: "outside its one writer". The code (`workers.py:511-515`) compares against the stubs of the wave's started or filled worker rows. The files the driver writes itself are excluded (`DRIVER_OWN`, `DRIVER_OWN_DIRS`, `workers.py:42-43`).
- **N3.** SNAPSHOT-COUNT: "a verb that needs the snapshot (`carryover`, `ongoing`, `prepare`, `live`) finds none".
  - `carryover` and `prepare` test the current snapshot and also `board.tsv` or `keys.tsv` (`iterplan.py:716, 927`).
  - `live` tests only `keys.tsv` (`iterplan.py:1731`), not the snapshot folder.
  - The same result, exit 1 with this code, comes from `_no_snapshot` (`iterplan.py:656`).
- **N4.** REPO-REFUSED: `read_with_date` (`gh.py:370-376`) accepts only an issue or an issue's events path of a configured repository. That fits "an API path it does not use", but the text gives no sign of how narrow it is.

**What held (compared and equal)**

- NOT-A-PERSON-SESSION: only `closeout.py:42` (`NO_BLOCK`) names it in code; `status --stop` for it returns no block with exit 2 (`iterplan.py:2507-2512`).
- RUN-NOT-FOUND, USAGE, CONFIG-MISSING, CONFIG-INVALID, GH-AUTH, WRITER, REPO-REFUSED, REPO-UNREADABLE, REPO-RENAMED, PROJECT-FIELD, NO-ITERATION, ROLE-UNRESOLVED, NO-REVIEW-ENGINE, RUN-LOCKED, GH-READ, RULING-INVALID, SNAPSHOT-COUNT, OVERWRITE-REFUSED: every cause, wave and exit code of the row matched the code at the sites listed in the reader's full report (summarised: `workers.py:244-381, 478-536`; `state.py:109-112, 130-198, 650-723`; `iterplan.py:176-237, 365-422, 516-522, 576-585, 631-665, 2478-2537`; `intake.py:53-325, 355-521, 654-704`; `gh.py:105-437, 559-605, 667-682`; `apply.py:395-402, 509-524, 948-959`; `branches.py:42-111`; `snapshot.py:184-256`; `closeout.py:392-401, 463-475`; `rulings.py:53-62, 237-259`).
- Exit codes match in every row; the JSON entries equal the table rows cell for cell ("none" is `null`).

**What I did not read or verify**

- I confirmed that no raise site for these 19 codes exists in the other listed files by grepping them. I did not read these in full: `assignment.py`, `cards.py`, `links.py`, `selection.py`, `workmap.py`, `mapcheck.py`, `writeplan.py`, `brief.py`, `render.py`, `themes.py`, `journal.py`, `planrecord.py`, `review.py`, and all of `cli/review/ledger.py`.
- I did not read `data/release-pieces.json`. I did not check the vocabulary lists beyond the names the code uses.
- "No verb reaches either guard with user input" rests on the call sites seen; I did not trace every caller.
- I did not check the exit-code paragraph at SKILL.md line 125, which was outside the region.

(The reader's full per-row "what held" list is condensed in this saved copy; the disagreement and notes above are verbatim.)
