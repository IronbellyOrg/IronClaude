model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T16.AC1 | Not missed; the last review marks it met (`.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/retries/T16/review-2.md:2`). The behaviour is at attempt-2.diff:246-272. | Restore as is and keep its test. |
| T16.AC2 | The judge's `reason` could be any non-empty prose (attempt-2.diff:335), so the word pattern (attempt-2.diff:41-49) was the only guard. It needs a listed choosing word after "advocates" (attempt-2.diff:45), which causes the misses in review-2.md:12. Its "number of number" and "of them" branches never require an advocate (attempt-2.diff:39 and 46). It also runs on question text (attempt-2.diff:159), which causes the wrong rejections in review-2.md:13. The combined-option half already holds (review-2.md:3). | Make `reason` structured data that has no place for a vote. Keep a narrower text check for briefs and the remaining prose, with a lighter version for question text. |
| T16.AC3 | Not missed; the last review marks it met (review-2.md:4). The code is at attempt-2.diff:56-68. | Restore as is and keep its test. |

differs-by: The judge no longer writes a prose reason. `reason` becomes one row per losing option, naming which of the four fixed criteria the pick beat it on, so a claim about advocate numbers is refused by its shape, whatever its wording.

steps:

1. Restore these five files with `git show c23bd7ec3e1952441a805bc8523bd3c45bce6d6a:<path>`. Leave the seat mapping, option ids, combine checks and criteria order unchanged.
   - `src/superclaude/cli/review/decide/pipeline/debate.py`
   - `src/superclaude/cli/review/decide/pipeline/sensitivity.py`
   - `src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md`
   - `src/superclaude/skills/sc-decide-protocol/refs/roles/advocate.md`
   - `tests/skills/test_decide_debate.py`

2. In `validate_judge`, require only `pick` as text. Then require `reason` to be a list of `{"over": <option id>, "criterion": <name>}`.
   - The `over` values must be strings and must cover every option except the pick, each exactly once. The list is empty when there is only one option.
   - `criterion` must be one of `CRITERIA`.
   - Anything else, including any string, raises `DebateError("E-REASON: ...")`. This rejects every sentence in F1.1 and F2.1 when given as the reason.
   - The readable explanation stays in the `comparison` entries of the pick and its rivals.

3. In `validate_sensitivity`, require each row's `reason` to be one of `CRITERIA`, with the same `E-REASON` error. It also says why an option wins. The explanation goes in `change`.

4. Update both JSON shapes in `judge.md`. Add one sentence: "`reason` names, for each option the pick beats, the one criterion that decides it; write the explanation in the comparison." For sensitivity, say that `reason` is one criterion name and `change` explains it. Keep the rule against counting advocates.

5. Replace `_VERB`, `_COUNT`, `_WHO`, `_NEAR` and `COUNTING` with three patterns. Collapse whitespace in the text before matching.
   ```python
   _N = r"(?:two|three|four|both|all|most|every|each|\d+)"
   _GROUP = rf"\b{_N}(?: of)?(?: the)?(?: {_N})?(?: other)? (?:advocates?|stances?)\b"
   _PAST = r"(?:agreed|backed|chose|picked|preferred|voted)\b"
   GROUP = re.compile(_GROUP, re.I)
   SIDED = re.compile(
       rf"{_GROUP} (?:(?:already|all|both|have|had) )?(?:agreed?|argued|backed|chose|"
       rf"favou?r(?:ed)?|picked|prefer(?:red)?|recommend(?:ed)?|support(?:ed)?|voted|"
       rf"(?:are|were) (?:for|against))\b|\bsupport of {_GROUP[2:]}",
       re.I,
   )
   LOOSE = re.compile(
       rf"\b(?:advocates|stances)(?: were)? unanimous(?:ly)?\b|\bout-?voted\b|"
       rf"\bwon (?:the vote|by (?:a |the )?majority)\b|"
       rf"\bmajority (?:of (?:the )?(?:advocates|stances)\b|{_PAST})|\bof them {_PAST}",
       re.I,
   )
   ```
   Change the function to `refuse_counting(value, what, *patterns)`, still raising `E-VOTE-COUNT`. For `SIDED` only, split the text into sentences and skip those ending in `?`, because a question asserts nothing.

6. Choose the patterns by who wrote the text:
   - **Question text and sensitivity cards:** `SIDED` only. Questions about backends, jobs or config files then pass, which closes F2.2. "Should we run two advocates or three?" passes too. "Two advocates already picked blue. Which colour?" is still refused.
   - **Every reply, in `rows_by_card`:** `SIDED` and `LOOSE`.
   - **Advocate text entering the rebuttal or judge brief, and the judge's own rows:** `SIDED` and `LOOSE`, plus `GROUP` when that card's question does not mention "advocate" or "stance". This refuses any number directly before "advocates" without needing a choosing word, which closes F2.1. It still allows a decision that is itself about advocates.
   - **Evidence quotations:** unchecked, as now.

   Check row by row against the question with the same card id. To do this, change `validate_judge` to take the question rows instead of the card id strings, and derive the ids from them.

7. Update the tests in `tests/skills/test_decide_debate.py`. The `judge()` helper builds a valid structured `reason`, and `flips()` uses `"cost"`.
   - **Reason rejection:** give all eleven existing sentences plus the four in F2.1 as `reason`, and expect `E-REASON`. Also reject `criterion: "number of advocates"`, a missing rival and a repeated rival.
   - **Prose rejection:** put the same fifteen sentences in a comparison entry and in an advocate's objection passed to `judge_brief`. Expect `E-VOTE-COUNT`.
   - **Accepted text:** put the three F2.2 sentences in the question of `advocate_brief` and `judge_brief`, and in a comparison entry.
   - **Decision about advocates:** the question "Should the panel run two advocates or three?" with the option text "Run two advocates instead of three." passes both briefs and the judge check. On that same card, "Two advocates recommend it." in a comparison entry is still refused.
   - Keep the existing tests for question, card and quotation handling. Remove the old accepted-reason test, since prose reasons no longer exist.

8. Optional, for the minor finding F2.3: move the five-question limit into `_material`, and keep only own options and objections whose card is in the questions passed to `rebuttal_brief`.

9. Run `make sync-dev` and do not stage `.claude/`. Then run `uv run pytest tests/skills/test_decide_debate.py tests/skills/test_decide_protocol.py tests/review/decide -q` and `uv run ruff check src/superclaude/cli/review/decide tests/skills`.

Not checked: I had read-only tools, so I ran neither the patterns nor the tests, and I did not confirm that the restore commit holds these files. Remaining risk: an unusual wording with no number next to "advocates" (for example "the choice was unanimous") can still appear in a comparison entry or an objection, but it can no longer be the recorded reason for a pick.
