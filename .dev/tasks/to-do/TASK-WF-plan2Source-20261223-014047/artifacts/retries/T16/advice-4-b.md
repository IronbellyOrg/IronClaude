model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T16.AC1 | Not missed: the last review marks it met (review-3.md:2). The code is at attempt-3.diff:267-300. | Keep the code and its test. |
| T16.AC2 | Every rule but one needs a listed number word before "advocates", and "more" is not listed (attempt-3.diff:37-38). The one rule for wordings without a number is a short list that omits "by majority" and "was unanimous" (attempt-3.diff:47-52). Questions and cards never get that rule (attempt-3.diff:184, 289, 442), and any sentence ending in "?" is skipped (attempt-3.diff:85-88). The "about advocates" test matches inside "instance" (attempt-3.diff:105). Sensitivity rows only pass through the weaker reply check (attempt-3.diff:132, 453). The suite passed (extras-3.log:2) because its sentence list lacks these cases (attempt-3.diff:703-719). The combined-option half is met (review-3.md:3). | Stop looking for numbers. Refuse any mention of the voters in seat text, and any report of a side taken in every text (steps 2 to 6). |
| T16.AC3 | Not missed: the last review marks it met (review-3.md:4). The code is at attempt-3.diff:59-71. | Keep `seats()` and its tests. |

differs-by: The check looks for the voters, never for a number. A seat's text may not use "advocate", "stance", "unanimous" or "majority" at all unless that card's own decision uses the word. No sentence is skipped for ending in "?".

steps:

1. Restore these five files with `git show 13fe862dda2688a9c4ccdbfb6c66bf709b634626:<path>`, and confirm they match attempt-3.diff (I had no git access). Leave the seat mapping, option ids, combine checks, structured `reason` and five-question limit unchanged.
   - `src/superclaude/cli/review/decide/pipeline/debate.py`
   - `src/superclaude/cli/review/decide/pipeline/sensitivity.py`
   - `src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md`
   - `src/superclaude/skills/sc-decide-protocol/refs/roles/advocate.md`
   - `tests/skills/test_decide_debate.py`

2. In `debate.py`, replace `_N`, `_GROUP`, `_PAST`, `GROUP`, `SIDED`, `LOOSE` and their comments with the code below. I checked these patterns by reading only. If a sentence in step 7 fails, fix the pattern and keep the sentence.
   ```python
   # A vote is recognised by its voters, never by a number.
   # shortcut: word patterns, not meaning; a tally that names no voter and uses none of these
   # words can pass, upgrade to a check by a reading seat if real runs show it
   _SEAT = r"(?<![\w/.-])(?:advocates?|stances?)(?![\w/-]|\.\w)"  # not a path or agent name
   _MANY = rf"(?:{_SEAT}|\bmajority\b(?! of\b))"
   _SOME = (
       r"(?:(?:an?|the|our|of|all|both|only|other|some|more|most|every|each|majority|"
       r"two|three|four|\d+) )*"
   )
   _ALSO = r"(?: (?:all|already|also|both|each|had|has|have|\w+ly))*"
   _PAST = (
       r"(?:agreed|argued|backed|chose|favou?red|opposed|picked|preferred|recommended|"
       r"rejected|selected|supported|voted|wanted|won)\b"
   )
   # a report that a side was taken: refused in every text. `asks` marks "should two advocates
   # support ...", which reports nothing
   REPORT = re.compile(
       r"(?P<asks>\b(?:can|could|did|do|does|let|make|may|must|should|will|would) )?"
       rf"{_SOME}(?:"
       rf"(?:{_MANY}|(?<!\bbe )\bunanimously|\bof (?:them|the (?:two|three|four|\d+))|"
       rf"\ball (?:three|four|\d+)){_ALSO} "
       rf"(?:{_PAST}(?! (?:up|by)\b)|(?:has|have|had) chosen\b)"
       rf"|(?:{_SEAT}|\bthe majority){_ALSO} "
       r"(?:agree|back|favou?r|prefer|recommend|support|want)s?\b"
       r"(?! (?:their|its|each|every|both)\b)"
       rf"|{_SEAT}(?: (?:all|are|both|is|mostly|stand|stood|was|were))* "
       r"(?:behind|in favou?r|unanimous)\b"
       rf"|{_SEAT} (?:are|were)(?: all| both| mostly)? (?:for|against)\b)"
       rf"|(?<!\bbe )\b(?:{_PAST}|chosen|proposed)(?: unanimously)? by {_SOME}{_MANY}"
       rf"|\b(?:backing|support|votes?) (?:of|from|by) {_SOME}{_SEAT}"
       r"|\bout-?voted\b|\bwon (?:the|a) vote\b"
       rf"|(?<!\bbe )\bunanimously chosen\b|\b{_PAST} unanimously\b"
       r"|\b(?:it|choice|decision|pick|verdict) (?:is|was) unanimous\b",
       re.I,
   )
   # words a seat may use only when the decision of that card uses them
   VOTER_WORDS = [
       re.compile(p, re.I)
       for p in (
           _SEAT.replace("|stances?", ""),
           _SEAT.replace("advocates?|", ""),
           r"\bunanim(?:ous(?:ly)?|ity)\b",
           r"\bmajority\b(?! of (?!them\b))",
       )
   ]
   ```

3. Replace `refuse_counting` and `refuse_tally` with the code below. Do not split sentences or skip any. Do not use `json.dumps` for the decision's text: it turns a line break into `\n`, which hides the word after it.
   ```python
   def texts(value: Any) -> list[str]:
       """Every text inside a value, with single spaces."""
       if isinstance(value, str):
           return [" ".join(value.split())]
       if isinstance(value, dict):
           value = list(value.values())
       return [t for v in value for t in texts(v)] if isinstance(value, list) else []


   def refuse_counting(value: Any, what: str, *words: re.Pattern[str]) -> None:
       """Reject a value that reports advocates taking a side, or that uses one of `words`."""
       for text in texts(value):
           for pattern in (REPORT, *words):
               for found in pattern.finditer(text):
                   if not found.groupdict().get("asks"):
                       raise DebateError(
                           f"E-VOTE-COUNT: {what} speaks of the advocates or a vote: "
                           f"{found[0]!r}; name an option by its id and argue from evidence"
                       )


   def refuse_tally(rows: list[dict[str, Any]], decisions: dict[str, Any], what: str) -> None:
       """The check of a seat's text: it may use a voter word only if its decision does."""
       for row in rows:
           own = " ".join(texts(decisions.get(row["card"])))
           words = [w for w in VOTER_WORDS if not w.search(own)]
           said = {k: v for k, v in row.items() if k not in ("card", "reason")}
           refuse_counting(said, what, *words)
   ```

4. Update the call sites in `debate.py`.
   - **Questions**, in `_material` and `judge_brief`: `refuse_counting(asked, "<same label>")`. This closes F3.1 and F1.2 for the advocate, rebuttal and judge briefs.
   - **Replies**, in `rows_by_card`: `refuse_counting(said, what)`. Still leave out the top-level `reason`, so prose there keeps failing with `E-REASON`.
   - **Seat text**, in `rebuttal_brief`, `judge_brief` and `validate_judge`: pass `{q["id"]: q for q in questions}` as the second argument of `refuse_tally`. This closes F3.2 and F3.3.
   - **Evidence quotations** stay unchecked.

5. Update `sensitivity.py`.
   - In `sensitivity_brief`, call `debate.refuse_counting(shown, "sensitivity brief")`. This closes the rest of F3.1 and F1.2.
   - In `validate_sensitivity`, directly after `rows_by_card`, call `debate.refuse_tally(list(by_card.values()), {c["card"]: c for c in cards}, "sensitivity result")`. This closes F3.4. A card whose own text is about advocates gets the same exception as a question.

6. Tell the seats the rule the script enforces: "Unless the decision itself is about them, do not write the words advocate, stance, unanimous or majority. Never report a vote or who agreed. Name an option by its id, or describe it, and argue from evidence. A reply that breaks this can be refused."
   - In `judge.md`, add it to the opening bullets, before `## Comparison`. The sensitivity brief keeps only the text above that heading (attempt-3.diff:443).
   - In `advocate.md`, put it in place of the last opening bullet (attempt-3.diff:507), and keep "never call a choice decided".

7. Extend `tests/skills/test_decide_debate.py`. Keep all fifteen `TALLIES` and every existing accepted sentence.
   - **Results:** add to `TALLIES` the five sentences of F3.3, the three of F3.2, and "Two of the three advocates independently chose it."
   - **Briefs:** put each of the six F3.1 sentences, plus "Two advocates already picked blue. Which colour?", in the question of `advocate_brief`, `rebuttal_brief` and `judge_brief`, and in a premise of `sensitivity_brief`. Expect `E-VOTE-COUNT` from all four.
   - **"instance":** with the question "Which database instance do we keep?", the three F3.2 sentences in a comparison entry are refused.
   - **Sensitivity result:** the three F3.4 sentences as `change` are refused. For a card with the premise "The panel runs three advocates.", the `change` "Run two advocates instead of three." passes and "Two advocates recommend it." is refused.
   - **Decision about advocates:** for "Should we run two advocates or three?", every `TALLIES` sentence in a comparison entry is still refused. "Three advocates cost more than two." and "The owner chose three advocates." pass.
   - **Accepted questions:** "Should two advocates support each option, or three?", "Should a merge need a majority vote?" and "The majority of users chose dark mode. Which theme?" pass `advocate_brief` and `judge_brief`.

8. Run `make sync-dev` and `make verify-sync`, and do not stage `.claude/`. Then run `uv run pytest tests/skills/test_decide_debate.py tests/skills/test_decide_protocol.py tests/review/decide -q`, `uv run ruff check src/superclaude/cli/review/decide tests/skills` and `uv run ruff format --check src/superclaude/cli/review/decide tests/skills`.

9. Record these limits in the approach notes.
   - A tally that names no voter and uses none of the listed words (for example "It had the most backers") can still pass in prose. It cannot be the recorded `reason`.
   - A seat that uses "advocate" as a verb, or "stance" in another sense, on an ordinary decision is refused and must reword. Step 6 tells it so.
   - A question that reports another group's unanimous choice is refused. That fact belongs in an evidence quotation, which is not checked.
