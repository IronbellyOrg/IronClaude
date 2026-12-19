model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Both attempts found sentences by reading and matching the brief's exact phrases by eye. Nothing searched the named files, so any sentence that says the same thing in other words was missed. The method states this: attempt-2.diff:9 says the files "were read for a claim"; no search is named. The SKILL.md rows on both sides of line 110 have audit rows (attempt-2.diff:30 for :106, attempt-2.diff:31 for :111), but SKILL.md:110 ("when `preview` stops, it writes none of its files") has none, because "writes none of its files" is not one of the brief's literal phrases. The reviewer logged this as family audit-coverage, origin late (review-2.md:4). That sentence is false on the built `preview` path. `iterclick.py:2847` writes the machine files and `:2852` writes the owner files. After that, `:2856` (`approvals.digest`, which can raise at `approvals.py:125` STALE and at `:104` INVALID) and `:2871` (`check_codes_only_in_block`, which can raise at `approvals.py:59` and `:95`) can still stop the verb. The same blind spot leaves other failure-matrix rows that make "nothing written or sent" claims without an audit row; no line of attempt-2.diff:13-35 cites any of them: design `docs/designs/sc-iteration-clickup.md:818` (E-CLK-AUTH, "makes no further call"), `:821` (E-CLK-READ, "no write follows a failed read"), `:826` (E-CLK-NO-TOKEN, "stops before any read"), `:832` (E-CLK-ITERATION-KEY, "makes no run folder and no index line"), `:833` (E-CLK-STATE-INVALID, "no write for that iteration ... goes on"), `:834` (E-CLK-UNMAPPED-MATCH, "creates nothing") and `:839` (probe, "nothing is deleted"). A third review would find these one at a time. There is also a minor wording issue: attempt-2.diff:15 says "every raise", which must become "every reachable raise" (review-2.md:12). | First build a ledger of search hits: one fixed set of literal patterns, searched over exactly the named places. Every hit line is listed in the audit and given either a row or a written reason why it is not a claim. Then write each row's verdict only after reading the driver lines it cites. |
| T4.AC2 | Met (review-2.md:3). Nothing failed. | No change. Write only `c1d-told-audit.md`. Run every search with the read-only Grep tool, never a write command. |

differs-by: Coverage comes from a search, not from reading. A fixed set of literal patterns is searched over each named place, and every hit line appears in an appendix of the audit with a stated outcome. No earlier attempt searched; both read and patched only the sentences a review named.

steps:
1. Create the stub the brief asks for (heading, two-sentence method, empty table header). Add a second empty section, "Hit ledger", with the columns: file:line, matched words, outcome ("row: <code/place>" or "not a claim: <reason>").
2. Run the Grep tool, case-insensitive with line numbers, with the same pattern on each named place and nowhere else:
   - `src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json` (every `told` and `meaning` line)
   - `.../refs/errors.md` (every code row)
   - `.../SKILL.md` lines 103-115 (Error handling table)
   - `docs/designs/sc-iteration-clickup.md` lines 806-881 (11.1 stop/wait/finding, 11.2 matrix, 11.3 code table and its note)

   The pattern is these literal stems joined by `|`: `retr`, `twice`, `nothing`, `none`, `never`, `\bno\b`, `not `, `writ`, `wrote`, `\bsen[dt]\b`, `delet`, `call`, `before any`, `before the first`, `incomplete`, `went on`, `goes on`, `go on`, `time shown`, `left alone`.

   I checked that this pattern catches SKILL.md:110 (through "none of" and "writes no"), SKILL.md:105, 106 and 111, error-codes.json 141, 158, 166, 191, 207, 215, 222, 223, 239, 240, 248, 256 and 264, and refs/errors.md 23-38. Record how many distinct hit lines each place returned, as a measured fact.
3. Put every hit line into the ledger before writing any verdict rows. A hit becomes a row if the sentence says any of these:
   - something was not written, sent, called, created or deleted (in any wording, including "writes none", "makes no further call", "no write follows", "creates nothing", "stops before any read", "never resent", "left alone")
   - something was retried or done twice
   - something was marked incomplete
   - the other rows or iterations went on
   - when to resume

   It is "not a claim" only when the word is used in another sense, for example "matches nothing the plan wants" (error-codes.json:141), "The written text" (:191), or "none" in the Exit column (design :847). Write the reason in one clause. Several hits that make the same claim about one code may share a row, but each hit's ledger line names that row.
4. For each row, name the step and verb that raises the code, then use Grep to find the code's name under `scripts/` and Read the lines found. Codes raised by built verbs get a verdict from the driver, never "not built in this version": AUTH, STATE-INVALID, ITERATION-KEY, NO-TOKEN, LIST, WRITER, PREVIOUS-MISSING, NEEDS-PLAN-SKILL, UNMAPPED-MATCH at S2, PAGE-CAP, READ and RATE-LIMITED. "Not built in this version" plus the backing design line is used only where Grep shows no raise in a built verb (S5-S8, the C-0 write half). Cite the function name and line you read; never copy a line number from the brief or from the earlier attempt without reopening it.
5. SKILL.md:110 row: verdict false for `preview`. Cite `iterclick.py:2847`, `:2852` (writes), then `:2856` / `approvals.py:104`, `:125` and `:2871` / `approvals.py:59`, `:95` (raises after the writes). The `read` half of the same sentence is true (`iterclick.py:1633`). Put the sentence on the "left" list as an open item: the driver contradicts it and it is outside Task 5's edit list (data and refs/errors.md). Label this "false, driver contradicts, left"; do not use "design-backed, driver not built".
6. Carry over the attempt-2 verdicts only after re-reading their cited lines, and change "every raise" to "every reachable raise" (`clickup_api.py:203` is `pragma: no cover`).
7. Write the "To change" list from the rows only: what Task 5 rewords, what Task 7 corrects in the design, what stays because the driver backs it, what stays because the design backs it and the driver does not build it, and the open items. Every row appears in exactly one of these groups.
8. Self-check before finishing:
   - Grep the audit for every ledger file:line marked "row:" and confirm the row exists.
   - Confirm the number of ledger lines per place equals the count from step 2.
   - Grep for leftover placeholders (`TODO`, `RF_PLACEHOLDER`, `{{`), em dashes and en dashes.

I did not check the `state.read_state` call at `iterclick.py:2873`; it may be one more raise after the writes in `preview`. I also did not check, row by row, whether every new matrix row (818, 821, 826, 832-834, 839) is true or false against the driver. That is step 4's job.

Files:
- `/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1/src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/approvals.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1/docs/designs/sc-iteration-clickup.md`
