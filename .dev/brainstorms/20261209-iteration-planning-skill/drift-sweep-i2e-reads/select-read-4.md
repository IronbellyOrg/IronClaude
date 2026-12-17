sha256 of the file the reader was given: 7155bf620d28d7df69ced148d83ebaa5de8e75cdef415f07d9817fd3f6369fba
reader prompt: ./artifacts/reader-prompts/select-read-4.md

I found no place where the text states something the code contradicts. I found two omissions that read as complete (O) and three wording-only points (N). Every other row and sentence matched the code. Paths below are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`.

## Disagreements (A and O)

**O-1, COMPLETE-CLAIMING. The `move` ruling's Iteration write.**
- Text (Rulings section): "A `move` ruling to an iteration takes the story out of the plan and writes the Iteration of that one issue at `apply`, by hand, and only when the Iteration write is switched on in the config and the issue is open in the live read".
- Code: `scripts/lib/writeplan.py:550` calls `selection.iteration_moves`. That function (`scripts/lib/selection.py:80-89`) counts a move only when it is the latest of the exclude, move and include rulings for the key, and its value is non-empty and is not a person id.
- Text vs. code: a `move` that a later `include` or `exclude` has replaced gets no Iteration row, and the text does not say so. The "only when" wording reads as the full list of conditions.
- The text does say "to an iteration", which covers the person-id value.
- The "latest of the three" test is stated only in table row 2, not here.
- Evidence for the other two conditions: `writeplan.py:553-558` requires the key in the live read with state `open`, and `writeplan.py:488-489` returns no rows when the Iteration write is off.

**O-2, minor. Rule 7 compares logins without regard to letter case.**
- Text row 7: "the evidence names a login outside the team, and it names no active person".
- Code: `selection.py:176-182` lower-cases the team logins, the active logins and every evidence login before comparing.
- The text does not say the comparison ignores case. "Team" means every configured person of any status, which the text implies correctly.

## Notes (N)

- **Accounting wording.** Text: "a second pass changes nothing". `selection.py:277` re-runs `decide(inp)` from scratch and compares it with the rows. It does not run a second pass over the result. The failure message at `selection.py:278` says "a second pass of rules 15 and 16 changes the selection". Nothing a reader acts on changes.
- **No-writer bullet.** Text: "(active, with write access to its repository and the capabilities its card needs)". It leaves out the `person` ruling that leaves only the person it names (`selection.py:131-135`). Table row 15 states that ruling, so the bullet is only incomplete on its own.
- **`E-ITER-RULING-INVALID` parenthetical.** Text: "(a ruling outside its list, or a missing approver quote)". `scripts/lib/rulings.py:61-260` raises this code for many more causes: a non-story key, a bad value, a retired kind, a missing key, reason or source, an unknown `--by`, a non-approver, and a bad `supersedes`. The statement that `select` does not raise it holds (`rulings.py` is only read through `read_effective` in `selection.py:331`).

## What held (compared and equal)

**Opening paragraph (line 3):**
- Exit 1 unless wave 4 ended, and exit 1 when an issue has no card (`iterplan.py:1496-1513`).
- Failed accounting exits 1 and writes no `selection.tsv` (`iterplan.py:1515-1522`).
- A record line and a failed receipt are written for exit 0 or 1 (`iterplan.py:281-306`).
- A call that exits 2 or 4 has no wave in its receipt (`iterplan.py:291`).
- `ends_5` uses the latest `select` receipt that carries wave 5 (`state.py:536-541, 830-831`).

**Facts and prerequisites (line 5):**
- The list of input files matches `selection.py:322-401`, including `live/plan-facts.tsv` replacing state and board iteration (`selection.py:342-348`).
- The five sources of hard prerequisites match `selection.py:353-383`, including the open-only blocked-by filter and the story-key test.
- Both the card token and the `dependency` ruling value must match the story-key pattern, and `ruling add` accepts any non-empty dependency value (`rulings.py:197-221`).
- Every reason in `select_reasons_in` and `select_reasons_out` appears beside exactly one rule.

**Rules 1 to 16 (`selection.py:151-260`):**
- Rules 1, 2, 4, 5 and 6 match.
- Rule 3 matches, including the full list of rules it skips, and rule 15 being the only one that can still put an include out.
- Rule 7 matches, including the three evidence sources, snapshot-only authors and the conventional-prefix list (`vocabulary.json:148-158`).
- Rule 8 matches: exact `open`, the `umbrella-real-work` ruling, and live replacing `keys.tsv`.
- The MAP-2 remark matches: `mapcheck.py:59` defaults a missing story to `open`, and `inp.keys` is `keys.tsv` alone (`workmap.py:611`).
- Rules 9 to 14 match: close-candidate before stale, the hold gate test, three-part questions, the L/XL size set, and the fit-to-reason mapping.
- Rule 15 matches: stricter-of access, unknown or missing live value keeps the config, missing repository counts as none, and capabilities. The live values are only `write`, `read`, `none` or `unknown` (`intake.py:410-450`).
- Rule 16 matches: the not-a-row and closed skips, the owner-added and carried-over exception, the "last in sorted order" detail, and `X-10` before `X-9`.
- Rules 15 and 16 act only on issues that are still in, and repeat to a fixpoint.

**Guarantees:**
- One row per manifest key that `keys.tsv` knows, no closed issue in, and each reason from the closed list of its side (`selection.py:263-279`).

**Rulings paragraph:**
- Approver-only versus approver-or-cited versus session kinds match `vocabulary.json:27-55`.
- Exit 4 for a missing approver quote matches `rulings.py:250-259`.
- `person` appears only under wave 6, and `answer` under wave 5 with no value read by `select` (`vocabulary.json:382-411`).
- The `board-add` row is planned first and is a re-read when the issue is already on the board (`writeplan.py:491-508`).
- The two writes over a set value, and `Backlog` as writable for Status, match (`writeplan.py:409`).

**Ends when and Stops:**
- `E-ITER-RUN-LOCKED`, and `E-ITER-OVERWRITE-REFUSED` only from a recorded stop (`state.py:179-192, 696-705`).
- The `E-ITER-RUN-NOT-FOUND` cases, `E-ITER-CONFIG-INVALID`, and the `E-ITER-USAGE` cases for a missing `--run` and for table and key errors (exit 1, `iterplan.py:309-317`).
- The `ongoing.tsv` key check happens only when a snapshot exists, and malformed keys in the other tables are ignored.
- A missing `manifest.tsv` or `keys.tsv`, or a `facts.json` that is not valid JSON, goes uncaught with no `ITERPLAN` line and no receipt.

## Not verified

- "The plan tells its owner to start it after the prerequisite" (bullet 4). `selection.py` only sets the detail to `after <prereq>`. A grep of the other library files found no consumer of that detail. Start lines in `planrecord.py` come from `s["after"]`, which I did not trace.
- "At `apply`, by hand". I did not read `apply.py`. I confirmed only that the move rows carry route `manual` (`writeplan.py:503, 520-521`).
- "Gate G6" is a label that appears only in `SKILL.md:95` and the text, not in code.
- Parsing in `cards.py` and `themes.py` (open-questions format, the `Dependencies` section) and `snapshot.load_current`.
- The live sentinels `NOT_ON_BOARD` and `NO_ITERATION` in `live.py`. I read them only through their use in `selection.py` and `writeplan.py`.

I also read `intake.py:410-450`, grepped `workmap.py` and grepped the library for consumers of the selection detail. These are outside your list but within the skill.
