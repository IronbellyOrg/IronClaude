pick: refactor of advice-4-b.md; runner-up: none; reason: escalation 3
## Task 16: Build the debate and sensitivity stages

Acceptance criteria:
- T16.AC1: A test shows advocate outputs are passed to the judge without the stance names attached to objections, and that the judge brief states the four criteria before any output is attached.
- T16.AC2: A brief or a result that says a pick won by the number of advocates is rejected by a named test; a combined option is accepted only as a new option with its own id.
- T16.AC3: The seat mapping uses only the slot ids named above and fails with a named error for a panel file that lacks one.

Steps:
1. Restore these five files with `git show 82f143552728413165e0695b2c8e4ca128a910ff:<path>`. Keep the structured `reason`, the reply check that covers `reason` (`rows_by_card` calls `refuse_tally`), the seat mapping, option ids, combine checks and batch limit, which the last review found sound (review-4.md:13, review-4.md:16).
   - `src/superclaude/cli/review/decide/pipeline/debate.py`
   - `src/superclaude/cli/review/decide/pipeline/sensitivity.py`
   - `src/superclaude/skills/sc-decide-protocol/refs/roles/advocate.md`
   - `src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md`
   - `tests/skills/test_decide_debate.py`
2. In `debate.py` replace `_WHO`, `_MANY`, `_NOT_BY`, `_PICKED`, `_SIDED`, `_LIKE`, `_OTHERS`, `_MAJORITY`, `_IF`, `_ADV`, `REPORT` and `TOPICS` with two patterns, split by whether they name a voter: `REPORT` needs the word advocate or stance next to a side-taking or winning word (so "It has the support of two of the three advocates." and "Most advocates are for it." match); `TALLY` needs no voter (majority, unanimous, outvoted, won the vote, "both of them picked", "picked by a large majority", but not "a majority of users"). Add `SEAT` (the words advocate and stance, not inside another word, a path or an agent file name) and `TALLY_TOPIC` (unanim, majority, vote, votes, voting, outvoted). Keep a `shortcut:` comment naming the two limits of step 9.
3. Seat text (`refuse_tally`): always `REPORT`; add `SEAT` unless the card's question or card text uses advocate or stance; add `TALLY` unless that text matches `TALLY_TOPIC`.
4. Question and card text (`_material`, `judge_brief`, `sensitivity_brief`): a new `refuse_reports(value, what)` splits each text into sentences. A sentence that ends in "?" and opens with a word that only supposes (should, shall, do, does, if, can, could, would, will, may, must, whether) reports nothing and skips `REPORT`; one that ends in "?" and opens with any asking word (those, plus is, are, was, were, did, has, have, what, when, which, how, who, where, why) also skips `TALLY`. Every other sentence gets both. The error says the text "speaks of the advocates or a vote" and tells the writer to name options by id and argue from evidence.
5. An advocate's option keeps only `name`, `description` and the computed `id`. `assumptions` and `evidence_refs`, when present, must be lists of strings, else `E-BAD-REPLY`.
6. In `advocate.md` (opening bullets) and `judge.md` (before `## Comparison`) state the rule: unless the decision itself is about them, do not write the words advocate or stance; never report who held or chose an option, a vote, a majority win or a unanimous choice; a reply that breaks this is refused.
7. Tests, keeping the existing grid and accepted sentences: the four sentences of review-4.md:17 are refused as a judge comparison, an advocate objection, a rebuttal answer and a flip `change` on "Which colour?" and on "Which database instance do we keep?"; the four questions of review-4.md:18 reach all four briefs; an option with an extra `stance` key never shows that key in the judge brief, and a non-string assumption is `E-BAD-REPLY` (review-4.md:19). The four quoted lines are in the review file named here.
8. Run `make sync-dev` and `make verify-sync`, do not stage `.claude/`, then `uv run pytest tests/skills/test_decide_debate.py tests/skills/test_decide_protocol.py tests/review/decide -q`, `uv run ruff check src/superclaude/cli/review/decide tests/skills` and `uv run ruff format --check src/superclaude/cli/review/decide tests/skills`. If a listed sentence fails, fix the pattern and keep the sentence.
9. Record two limits: a tally that names no advocate and uses none of the listed words can pass in prose, never as the recorded `reason`; on a decision that is itself about advocates only the listed report patterns apply.
lessons from A4:
- Listing phrasings for sentences that name advocates does not close them; refuse the word itself where the decision is not about it (review-4.md:17).
- Patterns that name no voter must not fire on a real question (review-4.md:18).
- Copy only named keys from a seat's reply into another seat's brief (review-4.md:19).
differs-by: On an ordinary decision a seat may not write "advocate" or "stance" at all, and a real question is not treated as a report, where brief 4 listed reporting phrasings and checked every sentence.
