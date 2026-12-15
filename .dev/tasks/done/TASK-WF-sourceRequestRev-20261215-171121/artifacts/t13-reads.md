# Task 13: independent reads of `refs/select.md` and `refs/map.md`

One fresh `reflect-reviewer` agent per ref per read (agents started with the Agent tool, read-only, the brief in each case naming the ref, the code files and functions to read in full and the grading rule; no reader was told an earlier count). The raw reply of each read is saved beside this file. `matters` counts the reader's Blocking and Medium items, `notes` its Note items. The same table is in the ledger `.dev/brainstorms/20261215-pr1326-strip/drift-sweep.md`.

| ref | read | file | matters | notes | what the writer fixed |
|---|---|---|---|---|---|
| select.md | 1 | `t13-select-read1.md` | 6 | 5 | `no-writer` and `behind-left-out` hold only for issues still in; the ruled card is read by every rule; the overlay changes which sub-issues are open and which prerequisites are closed; who may record each ruling kind (any person of the config; the approver needs the quoted words for the approver-or-cited kinds); which `dependency` values count; the detail of a kept issue; the stop exit codes; "latest" means in force; the facts list; the order of rules 15 and 16 |
| select.md | 2 | `t13-select-read2.md` | 1 | 3 | rules 15 and 16 and the detail use the text order of the key (`IC-10` before `IC-9`); the manifest scope of the rows; rule 8 reads other issues; the reach of the state and milestone overlay |
| select.md | 3 | `t13-select-read3.md` | 0 | 2 | the link table name; `E-ITER-USAGE` in the stops |
| map.md | 1 | `t13-map-read1.md` | 4 | 11 | MAP-19 and the wide dash; MAP-6 as a substring test over the whole start text; the runner's "could not read the map" failure; the merge ruling that must equal the proposal; MAP-7 over every line and earlier builds; MAP-10 only for a gated story; the sort defaults; the intent reason and who; the `partial` note; MAP-16, MAP-20 and MAP-22 details; the build's template refusal |
| map.md | 2 | `t13-map-read2.md` | 3 | 8 | a ruled removal blocks no start; the real MAP-10 pattern; the sources of the edges; the `left` and `reassign` reasons; `who`; MAP-20 `T` and `Z`; MAP-17 exemptions; MAP-3 builds section 5 from the run files; the generation counter |
| map.md | 3 | `t13-map-read3.md` | 3 | 1 | MAP-10 gap rule and word endings; the `dash` filter of MAP-19; the `assignee-remove` ruling for a login that `issues.tsv` does not hold; a story that depends on itself |

Read 3 of `map.md` still had `matters` items and the cap of 3 reads is reached. They were fixed in the text after read 3 and checked by the writer against the code (`links.py:32-35`, `mapcheck.py:412-418`, `workmap.py:141-143,422`); no fourth read exists. Two of them are code behaviours put to the design owner as questions 3 and 4 of the ledger and are marked `stopped` (the MAP-19 `dash` filter and the `assignee-remove` intent source; the code is kept and the text states what it does).

## Table B and U items named under Reads

| Item | Result |
|---|---|
| B4 `select.md` rule 3 skips rules 4 to 14 | holds here and fixed (Task 7, kept through the reads) |
| B5 `map.md` MAP-10 tested only when the gate is not none | holds here and fixed (map read 1 R13 and read 3 R1) |
| B6 `select.md` ruling authority: the approver's quoted words also required | holds here and fixed (select read 1 R5) |
| MS-D1 every MAP check can fail with "the check could not read the map" | holds here and fixed (map read 1 R4) |
| MS-D2 MAP-7 tests every `PLAN.md` line that holds the story's reference | holds here and fixed (map read 1 R6) |
| MS-D5 MAP-22 substring match | does not hold on this branch as stated: `mapcheck.py:476-479` is a whole-name match (`(?<!\w)...(?!\w)`); the row says so; an overview has no allowed place (stated) |
| MS-D13 guarantees say "any issue" is out with `no-writer` or `behind-left-out` | holds here and fixed (select read 1 R1 and R2) |
