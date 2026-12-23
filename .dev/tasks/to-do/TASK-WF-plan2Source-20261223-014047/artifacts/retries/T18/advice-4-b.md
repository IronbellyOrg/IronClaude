model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

T18.AC1: No earlier attempt is recorded as missing this in the last review, which marks it met (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T18/review-3.md:2). The only risk is losing it in the rebuild. | Take over the template walk, coverage check and length check unchanged (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T18/attempt-3.diff:359-380, :494-509, :566-577), with their tests (:1509-1552). Only the message for a missing ask-the-owner option is reworded (step 5).

T18.AC2: The last review marks this met (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T18/review-3.md:3). | Take over the state functions, the `pack` function, the banner and the blind-read scoring unchanged (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T18/attempt-3.diff:623-699, :1107-1128, :162-192), with their tests (:1905-1957).

T18.AC3: Attempt 3 cut allowed phrases out of a sentence and judged only what was left (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T18/attempt-3.diff:327-330). Cutting "needs the owner's approval" (:281) hides both "owner" and "approval", so "already granted" passes (/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T18/review-3.md:18). The list of forbidden endings (attempt-3.diff:275) missed that, and also refused harmless text that the help calls allowed (review-3.md:19). | Never cut a phrase out. A reserved word anywhere in a field refuses the whole field. The only exception is a field whose complete value equals the one fixed value listed for that field.

differs-by: There are no allowed phrases inside sentences any more. "Owner" and the listed assent words are barred from all card text, in any sentence, and the only exceptions are five complete field values compared by equality. Earlier attempts tried to judge the words around a phrase.

steps:

1. Take these parts of `attempt-3.diff` over unchanged:
   - `blindread.py` (:40-225), `claims.py` (:729-896), `render.py` (:897-1154) and `templates/card.json` (:1209-1287).
   - `refs/rubric.md` (:1155-1208), except for step 7.
   - The spec edits (:1-39), except for step 7.
   - `cards.py` (:226-728), except for steps 2 to 6.

2. In `cards.py`, delete `_TAIL`, `_ACT`, `ALLOWED`, `OWNER`, `ASSENT`, `OWNER_ALONE` and `ALLOWED_HELP` (:270-307, keeping `LABEL_MARKER` and `REMOVED`). Put this in their place. The help is built from the same constants as the check, so the two cannot disagree (F3.2):
   ```python
   # Card text never uses these words. The owner's words reach a page only as an evidence
   # quotation the renderer copies.
   # shortcut: a paraphrase with none of these words passes the script; question 5 of the
   # grader rubric in `refs/rubric.md` is the check for it.
   BARRED_WORDS = (
       "owner", "approv", "endors", "ratif", "consent", "bless", "agreed", "accepted",
       "decided", "granted", "sign off", "signed off", "go-ahead", "green light",
       "green lit", "said yes", "already chose", "already picked", "you chose", "you picked",
       "you have chosen", "you have picked", "you've chosen", "you've picked",
   )
   BARRED = re.compile(
       r"(?<![a-z])(?!ownership|owner_fit)(?:"
       + "|".join(re.escape(w).replace(r"\ ", r"[\s-]*") for w in BARRED_WORDS)
       + ")",
       re.I,
   )
   FIXED_VALUES = {  # the complete value of the field, never a part of it
       "options.name": "ask the owner",
       "flips.resolver": "the owner",
       "affected": "the owner",
       "conflicts": "owner statements disagree",
       "class": "decided",
   }
   PLACE_FIELDS = ("source_location", "searched_sources")
   RESERVED = "uses a word that only the script or an evidence quotation may print"
   ALLOWED_HELP = (
       "Card text may not contain a word or phrase that begins with: "
       + ", ".join(BARRED_WORDS)
       + " (ownership and owner_fit are fine). This holds for denials, conditions and "
       "questions too: say what is still open. Allowed only as the complete value of the field: "
       + "; ".join(f"{field}: {value}" for field, value in FIXED_VALUES.items())
       + "."
   )
   ```

3. Replace the body of `speaks_for_owner` (:322-331). It judges the whole field, not one sentence at a time, so a second sentence cannot complete an allowed first one:
   ```python
   said = text.replace("\u2019", "'")
   alone = said.removeprefix(claims.MARK).strip().rstrip(".").casefold()
   if field in FIXED_VALUES and alone == FIXED_VALUES[field]:
       return False
   if field in PLACE_FIELDS:
       said = LOCATED.sub(" ", said)
   return bool(BARRED.search(said))
   ```
   Paths are now removed only in the two location fields. A real path may contain "owner" there, but a path-shaped phrase in ordinary text gets no exemption. Leave `LOCATED` as it is in the code scan and the relative-path check.

4. Fix `_clean` and the description of `cleaned` (F3.3).
   - Attempt 3 also cleaned hidden ids (:591-594), which the gate does not inspect (:418-421). Two premises called `owner-1` and `owner-2` would both become `[removed]`, and a flip line could then print the wrong premise's words (:953-955, :1031-1033).
   - After the label case in `_clean`, add the two cases below, then fall through to `safe`:
   ```python
   if shape == "<number>":
       return REMOVED  # a text where a number belongs
   hidden = any(k in claims.NO_CLAIM for k in where) or (
       claims._field(where) in claims.ID_FIELDS
   )
   if hidden and where != ("id",):
       return value  # a lookup key: the view prints what it stands for
   ```
   - End the `cleaned` description with: "On a card that passes the gate every template field comes out unchanged; a key the template does not have, such as `length_reason`, is dropped."

5. Reword the script's own messages so that `safe` does not remove them from the banner (:1123):
   - In `_owner_wording` (:516), use `RESERVED`. In `pack_main` (:721), test for `RESERVED in said` instead of "assent".
   - In `_coverage` (:498-500), keep the `do nothing` message. For the other kind, use the message "options: coverage: no option that puts the question back", with `ask the owner` as the found words. Found words go only to stderr and `checks.json`.
   - In `_labels` (:489), replace "DECIDED needs" with "this state needs".

6. Leave `gate`, `texts`, `owner_rows`, `quotations`, `_answers` and the rest of `_labels` as they are in attempt 3. They closed the findings on forged labels, premise ids and unexplained codes.

7. Make two text edits:
   - In `rubric.md`, add to the `FAIL` rule (:1198-1199): "Question 5 also fails when any sentence of the card says or implies, in any wording, that somebody has already accepted the recommendation and no owner-labelled premise quotes it."
   - In the spec paragraph (:17), replace "a mention of the owner or of an assent is refused outside a few fixed forms, in premise rows too" with "the words listed in `cards.py` are refused in every field, premise rows included, except where a field's complete value is the one fixed value listed for it".

8. Take the test file over (:1288-1995) and adapt the fixtures:
   - The option description (:1322) becomes "One way to treat the shed."
   - The ask answer line (:1388) becomes "Answer ask: this sends the question back with no choice made."
   - The three "none: already decided" values (:1637-1639) become "none: the question is closed".
   - `ASSENTS` (:1661) becomes `cards.RESERVED`. The checks at :1601 and :1792 use the new messages.

9. Change and add these tests:
   - Add to the refused list (:1666-1683): the three sentences of F3.1, both sentences of F3.2, and every sentence of the old allowed list (:1692-1697) that contains a barred word.
   - Replace the allowed-forms test (:1689-1701). Each `FIXED_VALUES` entry is accepted in its own field, with and without the `UNVERIFIED: ` mark and a final full stop. Each is refused in `why_now`, and refused in its own field once " It came on Monday." follows it.
   - Every entry of `BARRED_WORDS` is refused in a sentence and appears in `ALLOWED_HELP`. "Code ownership is shared." and "The date is still open." pass.
   - In `test_the_gate_refuses`, add a case that removes the ask-the-owner option. For every case, assert that no gate message is itself refused by `speaks_for_owner`.
   - `cleaned({**card(), "length_reason": "Many beds."}, entries())` equals `card()`.
   - A card with premise ids `owner-1` and `owner-2` passes the gate, comes out of `cleaned` unchanged, and its flip line prints the words of the right premise.
   - A text in `revision` that contains a barred word never reaches a page.
   - A card saying "The person in charge is happy with green." with a grader `FAIL` on question 5 is not delivered as passed.

10. Run `uv run pytest tests/review/decide -v` and `make lint`, then `make sync-dev` and `make verify-sync`. Stage only `src/`, `tests/` and `.dev/` files.

11. Record these limits in the implementer's notes:
    - No word list can catch a paraphrase that uses none of the listed words. The grader rule in step 7 covers that, and a card it fails is still shown, under its NOT PASSED or BLOCKED banner.
    - The strict rule also refuses harmless text, for example "one approval is required before merge". The author must write "one review is required" instead.
    - I had read-only tools, so none of this code has been run.
