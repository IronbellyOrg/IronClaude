pick: advice-4-a.md; runner-up: advice-4-b.md; reason: tie, -a
## Task 18: Build cards, the script gate, rendering, the blind read and the grade

Acceptance criteria:
- T18.AC1: Removing each required card field in turn, or setting it empty, makes `pack` fail naming card and field; removing the do-nothing option fails coverage; a pass decided by word count alone is refused.
- T18.AC2: A card with a passing script gate and a failing blind read is not delivered as passed; READY, PARTIAL, BLOCKED and EMPTY states are produced by tests for a ready pack, a card that exhausts two repairs, a blocked dependent, and zero decisions.
- T18.AC3: The rendered pack and chat view contain no text that says or implies owner approval of a pick; `blind-score` rejects an invented legend line in canned reader output.

Steps:
1. Take these parts of `attempt-3.diff` over unchanged:
   - `blindread.py` (`:40-225`), `claims.py` (`:729-896`), `refs/rubric.md` (`:1155-1208`) and `templates/card.json` (`:1209-1287`).
   - `cards.py` (`:226-728`), except the changes in steps 2 to 5.
   - `render.py` (`:897-1154`), except the two additions in step 6.
   - The spec edits (`:1-39`), except the last sentence of the paragraph at `:17` (step 7).

2. In `cards.py`, delete `_TAIL`, `_ACT`, `ALLOWED`, `OWNER`, `ASSENT`, `OWNER_ALONE` and `ALLOWED_HELP` (`:270-300` and `:303-307`). Keep `LABEL_MARKER` and `REMOVED`. Put this in their place:
   ```python
   # Card text never names the owner and never uses a word of assent. No phrase is exempt, so no
   # words around a phrase can change its meaning.
   # shortcut: a paraphrase with none of these words, or words inside a path or web address, pass
   # the script; the grader rule in `refs/rubric.md` is the check for them.
   WORDS = (
       "owner", "approv", "preapprov", "accepted", "agreed", "decided", "authorized",
       "authorised", "endors", "ratif", "sign off", "signs off", "signed off", "signoff",
       "go ahead", "green light", "green lit", "greenlight", "greenlit",
   )
   SPEAKS = re.compile(
       rf"\b(?:{'|'.join(WORDS)})"
       r"|\byou (?:ve |have |already )*(?:chose|chosen|picked|said|confirmed)\b"
   )
   FIXED = {"class": contract.CLASSES, "options.kind": KINDS, "flips.reason": debate.CRITERIA}
   WHOLE = {"options.name": "ask the owner", "flips.resolver": "the owner", "affected": "the owner"}
   WORDING = "a word that card text may not use"
   WORDING_HELP = (
       "Card text may not hold a word or phrase that begins with: " + ", ".join(WORDS)
       + " (any letter case; a hyphen counts as a space), nor say that you chose, picked, said or "
       "confirmed something. No sentence is exempt, in the question and premise rows too. Write "
       "`an answer` or `a decision` instead. Only as the complete value: `Ask the owner` for an "
       "option's name, `The owner` for `affected` and `flips.resolver`."
   )
   ```

3. Replace the body of `speaks_for_owner` (`:322-331`). It no longer splits sentences:
   ```python
   if text in FIXED.get(field, ()):
       return False
   if text.removeprefix(claims.MARK).strip().rstrip(".").casefold() == WHOLE.get(field):
       return False
   plain = re.sub(r"[\W\d_]+", " ", LOCATED.sub(" ", text).casefold())
   return bool(SPEAKS.search(plain))
   ```
   - The `FIXED` match is exact on purpose, so a class written `decided` in lower case is not printed.
   - Correct the function's description, which still speaks of allowed forms.

4. Reword the script's own messages so the renderer does not replace them with `[removed]`:
   - `_owner_wording` (`:512-520`) reports `{field}: {WORDING}`. The old sentence, "reads as an assent", would be untrue for "Ask the owner and wait."
   - In `_coverage` (`:498-500`), keep "no `do nothing` option". For the second kind, say "no option that asks for an answer".
   - In `_labels` (`:489-490`), say "class: this class needs a premise with one of the first three labels and an evidence entry".
   - In `pack_main` (`:721-722`), print `WORDING_HELP` when `WORDING` is in a problem.

5. Fix the description of `cleaned` (`:609-611`): "The template fields of a card that passes the gate come out unchanged; every other key, such as `length_reason`, is dropped." Dropping unknown keys agrees with `/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/issues/917/spec/contract.md:11`.

6. In `render.py`, let fixed text say what authors no longer may:
   - After the premises (`:977`), when `quoted` is empty, print "No premise on this card is an owner answer, ruling or direction." Without it, the reader could answer "not stated" to question 5, and `blindread.failures` fails that answer (`:133-134`).
   - Change the heading at `:979` to "Agent defaults (the owner can lift these)". Section 3 of the spec asks for that meaning.

7. Replace the last sentence of the spec paragraph (`:17`) with: "Card text never names the owner and never uses a word of assent (the list is `WORDS` in `cards.py`), in premise rows too, and no phrase is exempt. Two complete values are allowed: `Ask the owner` as an option's name, and `The owner` in `affected` and `flips[].resolver`. The view's fixed text speaks of the owner and prints the evidence quotation beside an owner-labelled premise."

8. Take over the tests (`:1288-1995`) with these changes:
   - Fixtures: the option description (`:1322`) becomes "One way to treat the shed." The second answer line (`:1388`) becomes "Answer ask: this returns the question." Each "none: already decided" (`:1637-1639`) becomes "none: nothing is asked here".
   - Update the expected messages at `:1601`, `:1661`, `:1789` and `:1792`.
   - Add these to the refused list (`:1664-1683`):
     - the three sentences of F3.1 and the two of F3.2;
     - the six sentences that were allowed (`:1692-1697`);
     - "Approval came on Monday.", "This was decided on Monday." and "It is _approved_ now."
   - Replace the allowed-forms test (`:1689-1701`). Each `WHOLE` value passes in its own field, with and without the `UNVERIFIED: ` mark. The same value with ", who said yes" added is refused. "It waits for an answer." and "This needs a decision." pass.
   - For every entry of `WORDS`, show that a sentence containing it is refused and that `WORDING_HELP` names it.
   - Remove the ask-the-owner option, run `pack` and `render`, and show that the page has the coverage message and no `[removed]`. Do the same for a DECIDED card without evidence.
   - Show that a passing card with `length_reason` and one unknown key comes out of `cleaned` with its template fields equal and both extra keys gone.
   - Show that the step 6 premise line appears without a supported owner premise and is absent with one. Show that a class of `decided` is not printed.

9. Run `uv run pytest tests/review/decide -v` and `make lint`, then `make sync-dev` and `make verify-sync`. Stage only the `src/`, `tests/` and `.dev/` files.

10. Record these limits in the approach notes. No word list can catch every paraphrase: "He said yes to green." still passes the script, and the grader is the check for it. The strict list also refuses harmless sentences such as "This must be decided by Monday.", and an original question that uses a listed word must be reworded. Each refusal can cost a repair, and the help text states the rule in full. I ran none of this code.

differs-by: No phrase about the owner or an assent is allowed inside authored text. Nothing is cut out before the check except absolute paths and web addresses. Attempt 3 kept a list of allowed phrases; this approach has none.
