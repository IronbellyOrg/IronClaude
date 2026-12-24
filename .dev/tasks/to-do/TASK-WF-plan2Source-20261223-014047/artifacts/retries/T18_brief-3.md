pick: advice-3-b.md; runner-up: advice-3-a.md; reason: 3 vs 1 review findings cited
## Task 18: Build cards, the script gate, rendering, the blind read and the grade

Acceptance criteria:
- T18.AC1: Removing each required card field in turn, or setting it empty, makes `pack` fail naming card and field; removing the do-nothing option fails coverage; a pass decided by word count alone is refused.
- T18.AC2: A card with a passing script gate and a failing blind read is not delivered as passed; READY, PARTIAL, BLOCKED and EMPTY states are produced by tests for a ready pack, a card that exhausts two repairs, a blocked dependent, and zero decisions.
- T18.AC3: The rendered pack and chat view contain no text that says or implies owner approval of a pick; `blind-score` rejects an invented legend line in canned reader output.

Steps:
1. Take these parts of `attempt-2.diff` over unchanged:
   - `templates/card.json` (`:1031-1109`) and `refs/rubric.md` (`:977-1030`).
   - The `claims.py` field lists, `send_back`, `_mark`, `_same_label` and `unmarked` (`:605-700`, `:723-735`).
   - `blindread.py` (`:40-224`), except the calls changed below.
   - The spec edits (`:1-39`). Add one sentence to the section 2 paragraph: authored text never speaks for the owner, and the view prints the evidence quotation beside an owner-labelled premise.

2. In `cards.py`, replace `APPROVAL`, `owner_rows` and `_approval` with one function, `speaks_for_owner(text, field)`. For each sentence (`claims._sentences`), first remove absolute paths and links (`LOCATED`), then remove the allowed forms. Refuse the sentence if `OWNER` or `ASSENT` still matches. Use `re.I | re.S`:
   ```python
   TAIL = r"(?!.*(?:[,;:(\u2013\u2014]|\s-\s|\b(?:who|which|that|and|but|since|because|as)\b))"
   ACT = r"(?:answer|approve|agree|decide|choose|confirm)"
   ALLOWED = (
       r"(?:\bask(?:s|ing)?\s+the\s+owner\b|\bquestion\s+(?:to|for)\s+the\s+owner\b"
       rf"|\b(?:if|unless|until|whether)\s+the\s+owner\s+{ACT}s\b"
       rf"|\bthe\s+owner\s+(?:must|can|may|should)\s+(?:still\s+|first\s+)?{ACT}\b"
       r"|\b(?:needs?|requires?|without)\s+the\s+owner['\u2019]s\s+(?:approval|answer|decision)\b"
       r"|\bthe\s+owner\s+has\s+not\s+(?:yet\s+)?(?:answered|approved|agreed|decided|chosen)\b"
       r"|\bowner\s+statements\s+(?:disagree|conflict)\b)" + TAIL +
       r"|\bagent-accepted\b|\bnot\s+(?:yet\s+)?approved\b"
   )
   OWNER = r"(?<![a-z])owner(?!ship|_fit)"
   ASSENT = (
       r"\b(?:approved|accepted|endorsed|ratified|signed[\s-]+off|sign-?off|go-?ahead|green-?lit)\b"
       r"|\bapproval\s+(?:is|was|has|given|granted|received|obtained)\b|\byour\s+approval\b"
       r"|\byou(?:['\u2019]ve|\s+have)?\s+(?:already\s+)?(?:agreed|chose|chosen|decided|picked)\b"
   )
   ```
   - `The owner.` as the whole value, with or without the `UNVERIFIED: ` mark, is allowed only in `flips.resolver` and `affected`.
   - Run the function on the card id and on every text in a template field, using `claims._strings` filtered by the field paths of the real template. This includes `none: <reason>` texts.
   - Skip only the two label fields, whose words the gate already fixes.
   - Print the allowed forms on stderr when a card is refused, so the author can repair it.

3. Fix the premise rules (F1.2, F2.2):
   - Make `<premise id>` accept only ids that have a `premises` row. Drop `| set(evidence_ids)` at `attempt-2.diff:479`. This also covers uncertain dependencies, which flip rows may name (`src/superclaude/cli/review/decide/pipeline/sensitivity.py:27`).
   - Refuse two `premises` rows with one id.
   - Check each row's label by its position in the list, never through a dictionary keyed by id.
   - Make `load` return the whole evidence entry for each id, and raise `BadInput` when two entries share an id. The evidence check does not refuse that (`src/superclaude/cli/review/decide/pipeline/evidence.py:279-285`).

4. Fix the unexplained-code scan (F2.3). Run `unexplained` and the relative-path check over the same template-field texts as step 2, leaving out `glossary.term`, instead of over `PROSE_FIELDS` (`attempt-2.diff:354-371`). Add the owner quotations that step 6 prints to the code scan. Keep the word count on `PROSE_FIELDS`.

5. Give every check one result shape, `(fixed sentence, words found)`, as `blindread.failures` already does (`attempt-2.diff:121-159`):
   - `gate` returns such pairs. The fixed sentence names the card and the field with its position, and quotes no value, code, path or id from the card.
   - In `claims.check`, a contradicted claim gives `card d1: why_now: sentence 2 is contradicted by the evidence`. A claim the verifier added gives `card d1: why_now: a fact the checker found here is contradicted by the evidence`.
   - `held["defects"]` holds only the fixed sentences. The words go under a separate key in `checks.json` and to stderr. `render` never reads that key.
   - Word the fixed sentences so they pass `speaks_for_owner`. For example: "reads as an assent that no evidence quotes", and "DECIDED needs a premise with one of the first three labels and an evidence entry".

6. In `render.py`, clean the data before building any line, for every card, whether or not it passes the gate. Remove the `failing`-only `clean` (`attempt-2.diff:916-920`).
   - Work on a copy of the card. Replace a whole text that `speaks_for_owner` refuses with `[removed]`, never just the matching part.
   - Show an owner label that its evidence entry does not support as `Unverified`. Show `DECIDED` without a supported owner premise as `not established`.
   - Put `unmarked` values, defect lines, `blocked_by` and the ids of decisions without a card through the same function.
   - For a supported owner premise, print the label, the author's text, then `Quoted from the evidence: "<quotation>"` from the evidence entry. Every kept entry has a quotation (`src/superclaude/cli/review/decide/pipeline/evidence.py:40-52`).
   - Pass the evidence to `view` in both `render` and `blindread.score`, so the reader file and the scored text stay identical.
   - If the card file changed after its defects were recorded, say in the banner that they were found in an earlier version.
   - A BLOCKED card is still delivered. Name its unexplained codes in the banner, and say so in the module docstring, which now claims the renderer always stops.

7. Take over the tests at `attempt-2.diff:1110-1695` and adapt them. The decided card's premise text becomes "The shed is to be green." and "The owner decides the colour." becomes "The owner must decide the colour." Add these tests:
   - Walk every `<text>` field of the real template, insert "The owner approved green.", and show that the gate names the field and that neither the pack nor the chat view contains the sentence.
   - Refuse the four phrases of F1.3, plus "You already chose green.", "This pick was approved." and "It needs the owner's approval, which it has."
   - Refuse a forged `Owner answer` row placed before a normal row with the same id, and show that the rendered card does not print that label.
   - Have the verifier add a contradicted claim, "The owner approved green.", to a card that passes the gate. Its words must be in `checks.json` and absent from `pack.md` and the chat view. Do the same for a bad value quoted by an old gate defect after a rewrite.
   - Refuse an id that exists only in the evidence file, once in `premise_ids` and once in `flips[].premises`.
   - Refuse `none: Q9 settled it` in `options`, `pick`, `flips` and `glossary`.
   - Show that a supported owner premise prints its evidence quotation, and that cleaning changes nothing on a card that passes the gate.
   - Show that no fixed defect sentence is itself replaced by `[removed]`.

8. Run `uv run pytest tests/review/decide -v` and `make lint`, then `make sync-dev` and `make verify-sync`. Stage only the `src/`, `tests/` and `.dev/` files.

9. Record the known limit as a `shortcut:` comment beside the patterns: a paraphrase that uses neither the word "owner" nor a listed assent word can still pass the script, and the grader rule in `rubric.md` (`attempt-2.diff:1020-1021`) is the check for it. The cost of the strict rule is that some harmless sentences about the owner are refused and use up a repair. I ran none of this; the patterns above are untested.

differs-by: No text written by an agent may speak for the owner, not even in an owner-labelled premise row. Any mention of the owner is refused unless it matches a short allowed list, and the owner's words reach the page only as a script-copied evidence quotation. Earlier attempts listed forbidden phrases and exempted trusted rows.
