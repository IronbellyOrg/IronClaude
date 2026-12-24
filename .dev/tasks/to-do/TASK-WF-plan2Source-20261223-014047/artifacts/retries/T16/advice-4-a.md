model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T16.AC1 | Not missed. Review 3 marks it met (`/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T16/review-3.md:2`). | Restore the code and its test. Only the text check inside `judge_brief` changes. |
| T16.AC2 | Attempt 3 let the text switch its own check off. Any sentence ending in "?" is skipped (`/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T16/attempt-3.diff:85-88`).<br><br>The letters "stance" inside "instance" drop the advocate-count rule (`attempt-3.diff:105-106`, same folder).<br><br>Question and card text gets only the narrowest pattern (`attempt-3.diff:184`, `attempt-3.diff:289`, `attempt-3.diff:442`).<br><br>"Unanimous" and "majority" count only in a few fixed phrases (`attempt-3.diff:47-52`).<br><br>The shared reply check leaves out the advocate-count rule (`attempt-3.diff:132`). Only the judge adds it later (`attempt-3.diff:390`), so sensitivity rows never get it (`attempt-3.diff:453`).<br><br>The brief test tried one sentence (`attempt-3.diff:763`), so the suite passed (`/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T16/extras-3.log:2`). | Add one rule for "a side was taken or won", applied to every text with no exemption. Bare counts are a second rule for seat-written text only. Run both from the one function every reply passes through. Test every sentence against every brief and every reply. The combined-option half is already met (`review-3.md:3`, same folder) and stays unchanged. |
| T16.AC3 | Not missed. Review 3 marks it met (`/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T16/review-3.md:4`). | Restore `seats()` and its tests unchanged. |

differs-by: The rule against reporting that a side was taken or won can never be switched off, whether by a question mark, by who wrote the text, or by a decision being about advocates. Only the separate rule against bare counts has a topic exception.

steps:
1. Restore these five files with `git show 13fe862dda2688a9c4ccdbfb6c66bf709b634626:<path>`, and first confirm they match `attempt-3.diff`. Keep the seat mapping, option ids, combine checks, structured `reason` and batch limit.
   - `src/superclaude/cli/review/decide/pipeline/debate.py`
   - `src/superclaude/cli/review/decide/pipeline/sensitivity.py`
   - `src/superclaude/skills/sc-decide-protocol/refs/roles/advocate.md`
   - `src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md`
   - `tests/skills/test_decide_debate.py`

2. In `debate.py`, replace `_N`, `_GROUP`, `_PAST`, `GROUP`, `SIDED` and `LOOSE` with the block below. Keep a `shortcut:` comment saying these are word patterns, not meaning.
   ```python
   _N = r"(?:two|three|four|both|all|most|more|many|several|every|each|\d+)"
   _WHO = r"\b(?:advocates?|stances?)\b"
   _MANY = (
       rf"\b(?:{_N}|majority|number|half|thirds)(?: of)?(?: the)?(?: {_N})?(?: other)?"
   )
   _ADV = r"(?: (?:has|have|had|already|also|all|both|each|\w+ly)){0,3}"
   _NOT_BY = r"\b(?! (?:by|up)\b)"
   _PICKED = rf"(?:agreed|backed|chose|picked|preferred|voted){_NOT_BY}"
   _SIDED = (
       rf"(?:{_PICKED}|(?:argued for|endorsed|favou?red|recommended|selected|"
       rf"supported){_NOT_BY})"
   )
   _LIKE = r"(?:agree|favou?r|prefer|recommend|support)s?\b(?! one option\b)"
   _OTHERS = rf"(?! of (?!(?:the )?{_WHO}|them\b))"  # "a majority of users" is a fact
   _MAJORITY = rf"by (?:an? |the )?(?:\w+ )?majority\b{_OTHERS}"
   _IF = (
       r"(?:if|when|once|until|unless|whether|should|could|would|can|do|does|let|"
       r"needs?|requires?|without)"
   )
   # a report that a side was taken or won: refused in every text, on every decision
   REPORT = re.compile(
       "|".join(
           [
               rf"{_WHO}{_ADV} {_SIDED}",
               rf"{_WHO} (?:are|were|is|was){_ADV} "
               r"(?:for|against|behind|in favou?r|unanimous)\b",
               rf"{_WHO} behind (?:it|this|that|the)\b",
               r"(?<!\bbe )\b(?:backed|chosen|endorsed|favou?red|picked|preferred|"
               r"recommended|selected|supported) by (?:only |just )?(?:the )?"
               rf"(?:{_MANY} )?{_WHO}",
               # `hypo`: "if two advocates agree" reports nothing
               rf"(?P<hypo>\b{_IF} )?(?:\bthe )?(?:"
               rf"\b(?:support|backing) (?:of|from) (?:the )?{_MANY} {_WHO}|"
               rf"(?:{_MANY} |(?<=\bthe )){_WHO}{_ADV} {_LIKE})",
               rf"\bmajority(?: of (?:the )?(?:{_WHO}|them))?{_ADV} {_PICKED}",
               rf"\b(?:has|have|had|got|won) (?:a|the) majority\b{_OTHERS}",
               rf"\bof them{_ADV} {_PICKED}",
               rf"\b(?:{_N} of the|all) {_N}{_ADV} "
               rf"(?:agreed on|chose|picked|voted){_NOT_BY}",
               r"(?<!\bbe )\b(?:won|chosen|picked|selected|preferred|backed|"
               rf"(?:was|were) decided) {_MAJORITY}",
               r"(?<!\bis )(?<!\bbe )(?<!\ban )\bout-?voted\b",
               rf"\bwon the vote\b|\b(?:got|had|received|won) (?:the )?{_N} votes\b",
               rf"\b(?:was|were) unanimous(?:ly)?\b|\bunanimously {_PICKED}",
           ]
       ),
       re.I,
   )
   # a bare count in a seat's argument: refused unless the decision is about that topic
   TOPICS = (
       (re.compile(_WHO, re.I), re.compile(rf"{_MANY} {_WHO}", re.I)),
       (
           re.compile(r"\b(?:unanim\w+|majority|votes?|voting|out-?voted)\b", re.I),
           re.compile(
               rf"\bunanim\w+|\bout-?voted\b|\b{_MAJORITY}|\b{_N} votes?\b", re.I
           ),
       ),
   )
   ```

3. Replace `refuse_counting` and `refuse_tally` with the code below. There is no sentence splitting and no "?" skip. Do not use `json.dumps` for the topic text: it writes a line break as `\n`, which joins an "n" to the next word and breaks whole-word matching.
   ```python
   def _texts(value: Any) -> Iterator[str]:
       """Every string inside a value, with its whitespace collapsed."""
       if isinstance(value, str):
           yield " ".join(value.split())
       elif isinstance(value, (dict, list)):
           for item in value.values() if isinstance(value, dict) else value:
               yield from _texts(item)


   def refuse_counting(value: Any, what: str, *patterns: re.Pattern[str]) -> None:
       for text in _texts(value):
           for pattern in patterns:
               for found in pattern.finditer(text):
                   if not found.groupdict().get("hypo"):
                       raise DebateError(
                           f"E-VOTE-COUNT: {what} argues from a number of advocates: "
                           f"{found[0]!r}"
                       )


   def refuse_tally(
       rows: list[dict[str, Any]], subjects: dict[str, Any], what: str
   ) -> None:
       """`subjects` holds, by card id, the question or card each row answers."""
       for row in rows:
           about = " ; ".join(_texts(subjects.get(row["card"], "")))
           counts = [count for topic, count in TOPICS if not topic.search(about)]
           refuse_counting(row, what, REPORT, *counts)
   ```
   Import `Iterator` from `collections.abc`.

4. Make `rows_by_card` the only reply check, which closes F3.2, F3.3 and F3.4 together.
   - Change its signature to `rows_by_card(text, subjects, what)`. Take the expected ids from the keys of `subjects`.
   - After the id check, call `refuse_tally(rows, subjects, what)` on the whole row, including `reason`.
   - `validate_advocate` and `validate_rebuttal` now take the question rows instead of id strings. They and `validate_judge` pass `{q["id"]: q for q in questions}`.
   - `validate_sensitivity` passes `{c["card"]: c for c in cards}`.
   - Delete the separate `refuse_tally` call at the end of `validate_judge`.

5. Fix the briefs, which closes F3.1 and F1.2.
   - Use `refuse_counting(..., REPORT)` for the questions in `_material` and `judge_brief`, and for the cards in `sensitivity_brief`.
   - Keep `refuse_tally` in `rebuttal_brief` and `judge_brief` for advocate text, now passing the id-to-question dict.
   - Leave evidence quotations unchecked.

6. Tell the seats the rule.
   - In `judge.md`, move the "how many advocates" rule from the "Rules" list to the opening bullets. The sensitivity brief keeps only the text before `## Comparison`, so it never sees the rule today.
   - Word it: "Never say how many advocates held, chose or opposed an option, and never report a vote, a majority or a unanimous choice. Name options by id. You may count advocates only where the question itself is about them. A reply that breaks this is refused."
   - Put the same rule in the last opening bullet of `advocate.md`, and keep "never call a choice decided".

7. Rebuild the rejection test as a full grid in `tests/skills/test_decide_debate.py`.
   - **Sentences:** the 15 in `TALLIES`, plus every sentence quoted in F3.1 to F3.4.
   - **Briefs:** put each sentence in the question for `advocate_brief`, `rebuttal_brief` and `judge_brief`, and in a premise for `sensitivity_brief`. Also put each in an objection for the rebuttal and judge briefs.
   - **Replies:** put each in an advocate objection, a rebuttal answer, a judge comparison entry, a judge `reason` and a flip row's `change`.
   - **Decisions:** run the judge replies for "Which colour?", "Which database instance do we keep?" and "Should we run two advocates or three?". Run the flip rows for `CARD` and for a card with the premise "The panel has three advocates."
   - Expect `E-VOTE-COUNT` everywhere. The `reason` case changes from `E-REASON`. Add a plain string reason, "Looks nicest.", that still gives `E-REASON`.

8. Extend the accepted-text tests.
   - **As a question, in all four briefs** (a premise for sensitivity):
     - the three existing sentences about backends, jobs and config files
     - "Should we run two advocates or three?"
     - "If two of the three advocates agree, do we stop?"
     - "Should a pick need the support of two advocates?"
     - "Should options be picked by a majority?"
     - "Should the merge gate need unanimous approval?"
     - "The dark theme was preferred by a majority of users. Do we ship it?"
   - **As a judge comparison on "Which colour?":** the three existing sentences and "The majority of requests are reads."
   - **Bare counts:** "It has three advocates." is refused on "Which database instance do we keep?". "Run two advocates instead of three." is accepted on the question about advocates, and in a flip row for the card about advocates.
   - Keep the test that an evidence quotation passes unchanged.

9. Run these, and do not stage `.claude/`. If a listed sentence fails, fix the pattern and never drop the sentence.
   - `uv run pytest tests/skills/test_decide_debate.py tests/skills/test_decide_protocol.py tests/review/decide -q`
   - `uv run ruff check src/superclaude/cli/review/decide tests/skills`
   - `uv run ruff format --check src/superclaude/cli/review/decide tests/skills`
   - `make sync-dev`, then `make verify-sync`

10. Record these limits in the approach note.
    - I checked the patterns by reading only. I ran nothing and could not open the restore commit.
    - A tally that uses none of the listed words, such as "Blue had the most backers", still passes in prose. It cannot be the judge's recorded `reason`, which accepts only criterion names.
    - A question that states as fact that advocates chose something is refused and must be reworded, even when the decision is about advocates.
