model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T16.AC1 | Not missed. The last review marks it met (`.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T16/review-2.md:2`). | Keep the code and its test. Only the text check inside `judge_brief` changes (step 4). |
| T16.AC2 | One pattern judges every text. It needs a listed choosing word after "advocates" (`.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T16/attempt-2.diff:45`), so "Most advocates are for it." passes. Its "number of number" branch allows any words within 30 characters (`attempt-2.diff:40`, `attempt-2.diff:46`), so "Two of the three backends support" is refused. The same pattern runs on seats' replies (`attempt-2.diff:107`) and on the caller's question (`attempt-2.diff:159`), so loosening it for one breaks the other. The combined-option half already holds (`review-2.md:3`). | Use two checks, chosen by the field the text is in (steps 2 to 4). Leave the combined-option code alone. |
| T16.AC3 | Not missed. The last review marks it met (`review-2.md:4`). | Keep `seats()` and its tests unchanged. |

differs-by: The field decides the rule, not the wording. Text a seat writes as an argument may not mention the advocates at all, with or without a number, because the seat can always name an option by its id instead. Text that states the decision (question, options, premises) may mention and count advocates, and is refused only when it reports that advocates already took a side.

steps:
1. Restore these five files with `git show c23bd7ec3e1952441a805bc8523bd3c45bce6d6a:<path>`: `src/superclaude/cli/review/decide/pipeline/debate.py`, `src/superclaude/cli/review/decide/pipeline/sensitivity.py`, `src/superclaude/skills/sc-decide-protocol/refs/roles/advocate.md`, `src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md` and `tests/skills/test_decide_debate.py`. First confirm they match `attempt-2.diff`; I had no git access to check that commit.

2. In `debate.py`, delete `_VERB`, `_COUNT`, `_WHO`, `_NEAR` and `COUNTING`, and put this in their place. The guards around `_PANEL` keep a cited path such as `roles/advocate.md:6` legal.
   ```python
   # shortcut: word lists, not meaning; a tally that names no advocate can still slip through,
   # upgrade to a check by a reading seat if that is seen in real runs
   _PANEL = r"(?<![\w/.-])(?:advocates?|stances?)(?![\w/-]|\.\w)"
   _CHOSE = r"(?:picked|chose|agreed|preferred|voted|backed)"
   _N = r"(?:two|three|both|all|most|each|majority|\d+)"
   # an argument a seat wrote: no mention of the advocates, no tally
   ARGUMENT = re.compile(
       rf"{_PANEL}|\b(?:unanimous(?:ly)?|out-?voted|won the vote|majority(?! of\b)|"
       rf"(?:{_N} of (?:them|(?:the )?(?:two|three|\d+))|all three) {_CHOSE})\b",
       re.I,
   )
   # the decision itself may be about advocates: only a report that they took a side is refused
   SUBJECT = re.compile(
       rf"{_PANEL}(?: \w+)? (?:{_CHOSE}|favou?red|supported|recommended|argued for|"
       rf"(?:are|were) for|(?:prefer|back|favou?r|support|recommend)s? (?:it|this))\b|"
       rf"\bsupport of [^.;]{{0,30}}?{_PANEL}|"
       rf"\b(?:was|were|been) (?:{_CHOSE}|chosen|supported|recommended) by [^.;]{{0,30}}?{_PANEL}",
       re.I,
   )
   ```

3. Give `refuse_counting` a third argument, the pattern, and pass it through the recursion. Keep the `E-VOTE-COUNT` name, and end the message with "name an option by its id and argue from evidence". Then add one helper:
   ```python
   def refuse_tally(rows: list[dict[str, Any]], what: str) -> None:
       """Options state the decision; every other field but the card id is an argument."""
       for row in rows:
           refuse_counting([row.get("option"), row.get("options")], what, SUBJECT)
           said = {k: v for k, v in row.items() if k not in ("card", "option", "options")}
           refuse_counting(said, what, ARGUMENT)
   ```

4. Change every call site:
   - `rows_by_card`: `refuse_tally(rows, what)`. This covers advocate, rebuttal, judge and sensitivity replies.
   - `_material`: `refuse_counting(asked, "advocate brief", SUBJECT)`.
   - `rebuttal_brief`: `refuse_tally([*own, *others], "rebuttal brief")`.
   - `judge_brief`: `refuse_counting(asked, "judge brief", SUBJECT)`, then `refuse_tally([*options, *objections, *answers], "judge brief")`.
   - `sensitivity_brief`: `debate.refuse_counting(shown, "sensitivity brief", debate.SUBJECT)`.
   - Leave evidence quotations unchecked, as now.

5. State the rule in both role files, so a seat can obey what the script enforces: "Outside an option's name and description, never use the words advocate or stance, and never report a vote, a majority or how many agreed. Name an option by its id, or describe it, and argue from evidence. A reply that breaks this is refused."
   - In `judge.md`, put it in the opening bullets, before `## Comparison`. The sensitivity brief keeps only the text before that heading (`attempt-2.diff:390`), so a rule under "Rules" would not reach it.
   - In `advocate.md`, replace the last opening bullet (`attempt-2.diff:450`) with it, but keep "never call a choice decided". Text before `## Stances` reaches both rounds (`attempt-2.diff:135`).

6. Extend the rejection test, with each sentence as the judge's `reason`. Keep the eleven existing sentences (they include all six from F1.1) and add:
   - The four from F2.1: "It has the support of two of the three advocates.", "Most advocates are for it.", "All three advocates argued for it." and "Two advocates recommend it."
   - "Two of the three picked it." and "All three agreed on it."
   - One case with a tally in a `comparison` entry, and one with a tally in `disagreements`.

7. Extend the accepted-sentence test.
   - As a `reason`, remove "Run two advocates instead of three." (F2.1 asks for this). Add "Two of the three backends support retries.", "Two of the 5 jobs chose the old runner.", "The repo has two config files and both of them support overrides.", "The majority of requests are reads." and "roles/advocate.md:6 fixes the input."
   - As a question, through both `advocate_brief` and `judge_brief`, accept "Two of the three backends support retries. Which do we keep?" (F2.2) and "Should Decide run two advocates or three?"
   - As an option description, through `validate_advocate`, accept "Run two advocates instead of three."

8. Keep the existing test that "Two advocates already picked blue. Which colour?" reaches no brief. Parametrize it with "Most advocates are for blue. Which colour?" and "Blue has the support of two of the three advocates. Which colour?"

9. Close the minor finding F2.3 in the same functions. Move the `BATCH` check from `advocate_brief` into `_material`, which both briefs call. In `rebuttal_brief`, keep only the `own` and `others` rows whose `card` is among the ids of the questions passed in. Test six questions, and one out-of-batch objection.

10. Run `uv run pytest tests/skills/test_decide_debate.py tests/skills/test_decide_protocol.py tests/review/decide -q`, `uv run ruff check src/superclaude/cli/review/decide tests/skills`, `make sync-dev` and `make verify-sync`. I checked the patterns by reading only, so if a listed sentence fails, fix the pattern and do not drop the sentence.

11. Record two limits in the approach notes. A tally that names no advocate and uses none of the listed words (for example "It had the most backers") still passes. An argument that uses "advocates" as a verb is refused and must be reworded, which step 5 tells the seat.
