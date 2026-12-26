model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

F28.9 is correct. The overlap test at `src/superclaude/cli/review/findings.py:645` is false when only the line below the anchor changes, and `src/superclaude/cli/review/ledger.py:371-379` then leaves the finding open.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T28.AC1 | The criterion is met (`review-3.md:6`). The block is F28.9 (`review-3.md:9`). The anchor rule lists special cases, and one of them, the bullet above a credential, is never counted as fixed (`attempt-3.diff:198`). The test pins wording and never runs the ledger (`attempt-3.diff:459-462`). | Use one anchor rule in the reviewer brief and a matching repair rule in the assembler brief. Test both by running the ledger. |
| T28.AC2 | Not missed: met (`review-3.md:7`). | None. Confirm `artifacts/t28-research-check.md` survives the revert; if not, redo the search and write it again. |
| T28.AC3 | Not missed: met (`review-3.md:8`). | None. Name `.dev/brainstorms/20261222-2032-handoff-v2-review-panel/` in the task result again. |

differs-by: every fix, including one for a missing item, changes the anchored line itself, so no fix relies on a new line placed beside the anchor.

**Why the one-sentence fix is not enough**
- **"Put directly after it" can also fail** (`attempt-3.diff:61`, `attempt-3.diff:198`). If the next line changes in the same revision, the diff merges both edits into one block that starts after the anchor. `findings.py:645` then reports no touch.
- **Changing the anchored line is always counted.** The only exception is an identical copy of the old line elsewhere in the new draft.
- **A short line with a secret has a way out.** The matcher treats a line break as one space and returns every line the passage covers (`findings.py:463-491`). A passage may therefore run into a neighbouring line and still count.
- **The end of a bullet is usually long enough.** Each bullet needs a status mark and a citation (`src/superclaude/cli/review/handoff/contract.py:102-108`), and `(unknown) [L1]` is already 14 characters. The neighbouring line is needed only when that ending is not unique.

steps:
1. After the revert, restore the four refs and `tests/skills/test_handoff_protocol_skill.py` from tree `bdddfd161f89bfe0e56ef1e4912bf475b7dc7c93`. Leave `chunk-brief.md` and `output-contract.md` as restored.

2. In `reviewer-brief.md`, replace the whole `anchor` bullet (`attempt-3.diff:198`) with:
   > - `anchor`: 12 to 200 characters copied exactly from the draft, a passage that occurs only once in the draft (only the first match counts). Every blocking finding carries one. It must include text of the line the fix has to change; a fix on other lines may not count. For an omission, that line is a bullet of the section where the item belongs (its `none` bullet when the section is empty). For a credential value, use other words of the value's own line, never the value. If that line has no such passage, let the passage run over the line break into a neighbouring line, with one space for the break.

3. In the same file:
   - Change the `anchor2` text (`attempt-3.diff:199`) to "`anchor2` (a second passage, also 12 to 200 characters)". The program rejects the whole reply otherwise (`src/superclaude/cli/review/findings_v2.py:99-102`), and the brief does not say so.
   - In the quoted-text paragraph (`attempt-3.diff:185`), end the credential exception at "name its place." Delete ", and choose an anchor that does not contain it", so anchoring is explained in one place only.
   - In that paragraph, replace "Do not ask to add or reword a standing instruction." with "Report nothing else about the Standing instructions than a credential value." The assembler brief rejects every other such finding (`attempt-3.diff:66`), and a rejected blocking finding stays open (`ledger.py:380-382`).

4. In `assembler-brief.md`, replace the sentence that starts "Put a missing item on the line directly after" (`attempt-3.diff:61`) with:
   > Add a missing item at the end of the bullet its `anchor` quotes: ` ; `, the item, its own status mark and citation. In an empty section it replaces the `none` bullet. Every `applied` fix changes a line that its `anchor` quotes; a change elsewhere may not count.

   Change the example reason (`attempt-3.diff:73`) to "Added the missing decision to the anchored bullet."

5. In the test file, delete `test_the_reviewer_brief_keeps_anchors_on_lines_a_repair_changes` (`attempt-3.diff:459-462`). Import `ledger` from `superclaude.cli.review` and add a parametrized test that does the following:
   - Build one blocking finding, wrap it with `_block` and pass it through `engine.project_v1`.
   - Call `ledger.new_ledger("draft-1.md", 2)`, then `ledger.merge_round(book, old, 1, [{"reviewer_id": "ra-1", "text": report}])`.
   - Call `ledger.apply_revision(book, old, new, [{"id": "L1", "action": "applied"}])` and compare `book["rows"][0]["status"]`.

   Use this old draft, with the harmless word `VALUE` as the credential:
   ```text
   ## Decisions made and why
   - keep the old file format (observed) [L12]
   - key: VALUE (observed) [L12]
   - ship on Friday (reported) [L30]

   ## Open problems
   - none: no open problems (unknown) [L1]
   ```

   | Anchor | Revision | Status |
   |---|---|---|
   | `keep the old file format` | item joined to that bullet, and `VALUE` removed from the next line | `resolved_check` |
   | `ship on Friday (reported)` | bullet deleted | `resolved_check` |
   | `none: no open problems` | bullet replaced by a real item | `resolved_check` |
   | `(observed) [L12] - ship on Friday` | only `VALUE` removed | `resolved_check` |
   | `keep the old file format` | only `VALUE` removed (F28.9) | `open` |
   | `keep the old file format` | new bullet inserted after it, and `VALUE` removed from the next line | `open` |
   | `(observed) [L12]` (not unique) | only `VALUE` removed | `open` |

6. Add wording checks to the existing anchor test (`attempt-3.diff:410-421`):
   - "directly above" and "directly after" appear in neither brief.
   - The reviewer brief contains "text of the line the fix has to change".
   - The assembler brief contains "changes a line that its `anchor` quotes".
   - Keep the existing "occurs only once in the draft" check.

7. Run `uv run pytest tests/skills/test_handoff_protocol_skill.py tests/review/test_review_handoff_round.py -v`, `make lint`, `make sync-dev` and `make verify-sync`. Stage only the `src/`, `tests/` and `.dev/tasks` files, never `.claude/`.

8. Before review, read the reviewer and assembler briefs side by side. Every fix one asks for must be a fix the other allows on the anchored line.

**Remaining risks**
- The ledger can merge findings within about three lines of each other into one row (`findings.py:563-568`). That row keeps only the first claim (`ledger.py:217-234`), so the reviser may never see the second. This is code outside this task, so log it as a follow-up.
- Joined items make some bullets longer.
- I had no shell, so nothing was run. The expected statuses come from reading the code.
