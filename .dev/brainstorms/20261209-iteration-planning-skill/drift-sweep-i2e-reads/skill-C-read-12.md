sha256 of the file the reader was given: 37654ca58e6ace25b9d66c37d09e31e4f1ac582a6ae86d789e750fb9abf601fb (SKILL.md); 92aa3c375f113afad7eb5e3ca37a92e2416553f1a024a67a310994213f26e42d (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-C-read-12.md

I found no place in the region where the text states a condition the code does not enforce, or omits one while reading as the whole rule. Section 1 is empty on that basis, and the sections that follow list the notes, what held, and what I did not read.

## 1. Disagreements (A and O)

None verified.

## 2. Notes (N, wording only)

1. **Rules, "Run every step as `... <verb> --run <run dir> --session <id>`".** This is not literally true for a new `intake`, which has no `--run` (`iterplan.py:533-643`, `register("intake", ..., needs_run=False)`). It is also not true for `status --stop <code>` with no run (`iterplan.py:2513-2524`). The Inputs table already shows `intake` without `--run`, so no reader is misled.

2. **Rules, the `ruling approve` stale-plan clause: "(`E-ITER-LIVE-STALE`: a later live read or ruling made it so, or there is no live read, or the write plan is missing, was edited by hand or is no longer what the last `plan-writes` made)".** The live-read staleness test compares the plan map and the rulings file against the newest live read (`live.py:349-355`, `live.py:416-428`). The text names rulings but not the map in that first clause. A map change made after `plan-writes` is also caught by the last clause, because `plan/map.json` is among the files `plan-writes` records (`iterplan.py:1836-1840`, `qa.py:62-81`). I found no case that acts differently.

3. **Files table versus the folder.** The folder listing shows `scripts/__pycache__/*.pyc` and `scripts/lib/__pycache__/*.pyc`, which the table does not name. `state.tree_hash` skips `__pycache__` (`state.py:227-235`). I did not read the test the text says compares the two, so I do not know if it excludes them.

## 3. What held (compared and found equal)

Frontmatter and intro (waves 0 to 7, the live check, the plan review, the brief, `apply --approved` then `ready-check`, the close; GitHub written only after the recorded approval line; the overwrite exceptions: the `move`-ruling Iteration row, the `assignee-remove` rows, Status `Backlog`); the Inputs table; the Terms table (`dir=` and `run=`, the five handler-less verbs, the not-built forms, `run=` as a row count in the `apply --approved` line, the `--session` fallback chain, `--root`, the project copy of the agent and the guard); the Rules (exit codes, `ruling list`, worker waves 2, 3, 4 and 9, the two replacement tests, stub flipping, `ruling approve` flags and refusals, the naive `--at` TypeError at `apply.py:79`, receipts, config defaults); the Files table against the folder in both directions (SKILL.md, 6 data files, 16 refs, `iterplan.py`, 29 lib modules, 18 template files); the wave 11 files; the waves table Ends-when cells for waves 0 to 13; the gate note (no code defines a G4; `review.py:324` mentions G5 and G10); the four waits; the return contract (nine keys, three outcomes, exit-5 codes, `NO_BLOCK`); the error-handling intro (38 codes, one `exit: null`); Will Do (`apply --approved` refusals; `ready-check` judges only stories whose `approved` row is `verified`, `readycheck.py:321-387`); Will Not Do (the `Approved` guard order and conditions (a) to (g), `gh.py:661-755`, including the hard prerequisite, label time and clock known, and "verified, already-correct or left-alone that blocks nothing"; no raise site for `E-ITER-NOT-A-PERSON-SESSION`; no `--unattended` string); and the sentences of `commands/iteration-plan.md` that state what the command does.

## 4. Not verified (not read, or not resolvable from the code I read)

- **Worker guard hook.** The claim that it refuses any path starting with `~` lives in `~/.claude/hooks/iterplan-worker-guard.sh`, which the reader did not read. `state.py:80` only comments on it.
- **The Files-table test.** The test that compares the table with the folder is under `tests/`, which was off limits.
- **Design labels.** The gate labels G1 to G14 are the design's labels. Only G5, G8, G10 and G12 appear, in docstrings, and no code reads a label.
- **Refs and templates.** No `refs/*.md` content was read, and no template body beyond `result.md`.
- **Code not read in full.** `links.py` and `cards.py` (grep hits only); `selection.py`, `snapshot.py`, `live.py`, `workmap.py`, `mapcheck.py`, `planrecord.py`, `render.py`, `tables.py`, `keys.py`, `themes.py` (parts only) and `tsv-schemas.json`; the `cli/review/ledger.py` functions beyond `_decision`, `defer` and `verdict`; `gh.py` lines 130 to 600. No text sentence in the region depends on them beyond what is listed above.

(The reader's "what held" list is condensed in this saved copy; the notes and the not-verified list are verbatim.)
