# Table B and U hypotheses (verification-planning-2.md): status per item

Each item is a hypothesis to check against THIS branch's code; a hit is fixed in the text. Tasks 13 to 16 must check every open item of their refs and give each item a result here (`holds, fixed`, `does not hold on this branch`, or `not a ref of this branch`).

| Item | Ref | Status |
|---|---|---|
| B1 | `return-contract.md` escalations | holds for the three kinds `closeout.py:171-197` lists (fixed T15); does not hold for the write, watcher-skip and board-count kinds (not in this branch's code); T16 re-checks |
| B2 | `approve.md` step 4 | holds, fixed in T10 (unreadable row counts as strictest) |
| B3 | `apply.md` (rule on approved) | not a ref of this branch (board write is not built) |
| B4 | `select.md` rule 3 | holds, fixed in T7 |
| B5 | `map.md` MAP-10 (tested only when the gate is not none) | holds, fixed in T13 |
| B6 | `select.md` rulings (the approver quoted words are also required when the approver records exclude, gate, card, person, umbrella-real-work) | holds, fixed in T13 |
| B7 | `review.md` `check qa` refusal list | open: T14 |
| B8 | `links.md` lists `E-ITER-NO-REVIEW-ENGINE` as a wave 4 stop | open: T14 |
| B9 | `assign.md` dependency tag (not closed, not only open) | open: T14 (also T9 note F1.4) |
| B10 | `dependencies.md` merge-scope | holds, fixed in T10 |
| B11 | `themes.md` listed theme needs the reason `listed` | open: T14 |
| B12 | `SKILL.md` error rows (RENAMED, PROJECT-FIELD, GH-AUTH, USAGE exit) | open: T16 (rows equal `data/error-codes.json`; a change of an exit cell to or from 5 goes to the questions section) |
| B13 | `SKILL.md`, command, `apply.md` Status over Backlog | T15: does not hold as cited (no such sentence in this branch's `SKILL.md` or command; the Status-over-`Backlog` case is in `approve.md:21`, `writeplan.py:405-410`); T16 searches `SKILL.md` again |
| B14 | `intake.md` block sentence and `--config` | block sentence fixed in T6; the `--config` wins sentence: holds, fixed in T15 |
| B15 | `approve.md` live message | holds, fixed in T10 |
| B16 | `SKILL.md` status text | open: T16 |
| U items | MS-D1, D2, D13 | hold, fixed in T13; MS-D5 does not hold on this branch (whole-name match, mapcheck.py:476-479) |
| U items | AL-D2 to D27 (assign, dependencies, themes, links, cards, review) | T14 (AL-D9 fixed in T10; AL-D4 and D2, D3 for assign still open) |
| U items | IA-D2 to D40 (SKILL.md, intake, snapshot, publish, handoffs, return-contract, approve) | T15 and T16 (IA-D36 to D40 partly done in T10) |
