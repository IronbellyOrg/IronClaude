model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

T18.AC1: Not missed. Review 2 marks it met (`review-2.md:2`) and the field-by-field test is at `attempt-2.diff:1333-1346`. | Keep the gate walk and its "missing or empty" messages. Only the messages that quote a card's own value change.

T18.AC2: Not missed. Review 2 marks it met (`review-2.md:3`), with the state logic at `attempt-2.diff:506-525`. | Keep it unchanged.

T18.AC3: Four causes.
- The wording check lists banned phrases (`attempt-2.diff:270-278`), so any phrase not listed passes (`review-2.md:16`).
- Render copies text that never went through that check: contradicted claim text (`attempt-2.diff:715-719`), gate messages quoting bad values (`attempt-2.diff:317`), and the banner that prints them (`attempt-2.diff:947`). Cleaning runs only on cards that fail the gate (`attempt-2.diff:918-920`).
- Premise labels are held in a dictionary keyed by id, so the last row hides an earlier forged one (`attempt-2.diff:388`).
- Evidence ids count as premise ids without a row (`attempt-2.diff:479`), and the code scan reads prose fields only (`attempt-2.diff:354-371`).

| Turn the rule round. A mention of the owner or of an approval is refused unless it has one of a few allowed forms. Render prints only checked card fields, plus fixed words and field paths.

differs-by: What reaches the pack is decided by an allow-list instead of a list of banned phrases. Owner or approval wording needs an allowed form, and nothing outside a checked card field is ever printed as text.

steps:

1. **Take over unchanged from attempt-2.diff:** `card.json`, the `blindread.py` logic, `pack_main`, `render_main`, `card_state`, `delivery`, `uncovered`, `_shape`, `_answers`, and the `claims.py` hunks for `NO_CLAIM`, `PROSE_FIELDS`, `ID_FIELDS`, `send_back` and `_same_label`. Take over the `decide-spec.md` edits and add one sentence stating the allow-list rule of step 3. Take over `rubric.md` and add to its `FAIL` bullet: "or the card itself says or implies, outside a premise line with an owner label, that the owner approved something".

2. **`claims.py`: store paths, not text.**
   - Move `template()` here from `cards.py`. Add `name(where)`, which replaces `cards._name`. It follows the path through the template and returns, for example, `flips[0].change`. For a key the template lacks it returns the fixed words `a field the template does not have`, so a key written by an author is never printed.
   - In `check`, set each defect to `f"{name(where)}: a checked claim of this field is contradicted"`, without duplicates. Put the claim texts, including those the verifier added, in `held["contradicted_text"]`. That key is for the judge and is never rendered.
   - Store `unmarked` as a list of `where` paths, with no values.
   - In `extract`, reset `defects` and `unmarked` to empty lists when the new digest is recorded.

3. **`cards.py`: the allow-list.** Replace `APPROVAL` with this:

   ```python
   _DONE = r"(?:approved|accepted|agreed|decided|ruled(?! out)|endorsed|ratified|okayed|signed[ -]off|green-?lighted|greenlit)"
   _NOUN = r"(?:approvals?|sign[ -]?off|go-ahead|green light|blessing|consent|assent|endorsement)"
   ASSENT = re.compile(
       rf"\bowners?\b|\b{_DONE}\b|\b{_NOUN}\b|\b(?:gave|gives|given|said|says) (?:\w+ )?yes\b"
       r"|\b(?:you|he|she|they)(?: have| has| had| already)* (?:chose|chosen|picked|confirmed|said)\b", re.I)
   ALLOWED = re.compile(
       r"\A\W*(?:the )?owner\W*\Z|\bask(?:s|ing)? the owner\b|\bquestion (?:to|for) the owner\b"
       r"|\b(?:if|unless|until|whether) the owner (?:approves|accepts|agrees|decides|confirms|answers|chooses|rules|objects)\b"
       r"|\bthe owner (?:(?:can|may|must)(?: still)? (?:decide|choose|answer|lift|change|settle|rule|approve|confirm)|decides"
       r"|has not (?:yet )?(?:decided|answered|approved|ruled))\b"
       rf"|\b(?:needs?|requires?|without|no|not|never|pending|awaits?|before)(?: an?| the| any)?(?: owner(?:'s)?)? (?:{_NOUN}|decision|answer|ruling|direction)\b"
       rf"|\b(?:not|never)(?: yet)?(?: been)? {_DONE}\b|\b(?:if|unless|until) {_DONE}\b"
       r"|(?-i:\bACCEPTED\b)", re.I)  # ACCEPTED in capitals is a record's own state word
   ```

   - `says_assent(text, decided)` works in this order:
     1. Drop a leading `UNVERIFIED: `.
     2. Remove paths and web addresses with `LOCATED`. Real source files have names such as `owner-questions`.
     3. Turn curly apostrophes, non-breaking hyphens and underscores into plain ones or spaces, drop `*` and backticks, and collapse spaces.
     4. If `decided`, remove `already decided`.
     5. Return whether `ASSENT` still matches after `ALLOWED.sub(" | ", ...)`.
   - `assent(card, evidence_ids)` returns the path of every text from `claims._strings(card)` that fails. It skips the text of owner-evidenced premise rows. It also skips a fixed-word field (`class`, both label fields, `pick.confidence_level`, `flips.reason`) when its value is one of the allowed words. `decided` is true only for a DECIDED card with an owner-evidenced row.
   - Use this in the gate for every card. The message is `<field>: names the owner or an approval outside the allowed forms`.

4. **`cards.py`: premises checked row by row (F1.2, F2.2).**
   - `<premise id>` allows only ids of rows in `premises`, never bare evidence ids. This covers `premise_ids` and `flips[].premises`.
   - Loop over the rows by position. Refuse a second row with the same id, an owner label that the evidence does not carry, and a row with no evidence that is not `Inference` or `Unverified`.
   - Then compare `authority_labels[i]` with the row of `premise_ids[i]`.
   - `owner_rows` leaves out any id that appears twice.
   - In `load`, an evidence id listed twice with different labels counts as `Unverified`, because `evidence.py:279-282` does not refuse repeated ids.

5. **`cards.py`: gate messages use fixed words only.**
   - Never quote a card's value. Say `class: not one of the allowed words`, `pick.option_id: not an option of this card`, `pick.beats_each_rival: nothing says why the pick beats options[1]`, `premises[1]: ...`, `why_now: a path that is not absolute`. The matched code in `glossary: Q9 is not explained` may stay, because its form is fixed.
   - When `pack` records a new digest, also clear `unmarked`.

6. **`cards.py`: scan all text for codes (F2.3).** `unexplained` and the relative-path check read every text of `claims._strings(card)` except `glossary.term`. That covers `none: <reason>` in options, pick, flips and glossary, and also `searched_sources`. Keep the word count on prose fields.

7. **`cards.cleaned(card, evidence_ids)`: the only card render may show.** On a deep copy:
   - replace each whole value listed by `assent` with `[removed: a card may not speak for the owner]`;
   - set the label of any premise row that is not owner-evidenced, and is not one of the four non-owner labels, to `Unverified`;
   - replace `DECIDED` when no owner-evidenced row exists;
   - set `revision`, `claims_total` and `claims_checked` to `None` when they are not whole numbers.

   For a card that passes the gate this changes nothing, so the blind reader's file and the view that `blind-score` checks stay identical.

8. **`render.py`: one source of text.**
   - Build the index row, reader file, chat view and pack from `cleaned(...)` for every card, and delete `clean` and the `APPROVAL.sub` call.
   - `view` prints a value only if it is a text or a whole number, otherwise `missing`. It never prints a raw id: an unknown one becomes `an option this card does not have` or `a premise this card does not list`.
   - Unknowns read each `unmarked` path from the cleaned card, labelled with `claims.name`. Skip a path that no longer exists, and use the list only when `held["sha256"]` equals the card's digest.
   - The banner prints `defects` when the digest matches or the card is BLOCKED. Otherwise it prints `This version has not been checked.`

9. **Tests.** Take over `test_cards.py`, change the expected messages, and drop the `APPROVAL` assertions. In the repair test, expect the field path in `defects` and the sentence in `contradicted_text`. Add:
   - the four phrases of F1.3 to the refused list, plus `Approved last week.` and a curly-apostrophe variant; add `An agent default the owner can lift.` and `This is not an owner decision.` to the kept list;
   - a sweep over every leaf of the real template except `id`: set it to `The owner gave the approval of green.`, run `pack` and `render`, and assert that the sentence is in neither `pack.md` nor the chat view;
   - the same assertion for a contradicted row the verifier added on a card that passes the gate, for a bad fixed word followed by a rewrite, and for reader and grader text;
   - a forged owner row placed before a normal row with the same id, which must be refused and never shown as `Owner answer`;
   - `premise_ids` and `flips[].premises` naming an evidence id with no row, which must be refused;
   - `none: Q9 settled it` in options, pick, flips and glossary, which must be refused by the gate and must stop `render`.

10. **Finish.** Run `uv run pytest tests/review/decide -v`, `make lint`, `make sync-dev` and `make verify-sync`. Stage no `.claude/` path.

Not checked: I ran no code, so test the two patterns first. Known limits: a paraphrase that uses none of the listed words still passes the script, and only the blind-read grade can catch it. The rule will also refuse some harmless sentences that mention the owner, and each refusal costs that card one repair.
