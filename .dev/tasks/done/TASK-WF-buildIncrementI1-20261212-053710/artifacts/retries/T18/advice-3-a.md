model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T18.AC1 | Not missed. The last review marks it met (review-2.md:2), and the tests cover it (attempt-2.diff:829-963). The one remaining remark (review-2.md:5) is a scope note, not a blocking finding: a story that waits only on part of another story still gets an "after the story before it in the lane" start line (attempt-2.diff:475-476). A test pins that behaviour (attempt-2.diff:856-860). | No change to lanes, tasks or merges. Leave the note logged for follow-up and do not fix it in this task. |
| T18.AC2 | Every attempt cleaned text at each call site: a cell was safe only if the author remembered to wrap it in `say()` or `ref()` (approach-2.md:3-4). The output builders `table()`, `bullets()` and `fill()` pass raw values straight through (attempt-2.diff:100-119). The final gate, `render.check_text`, only looks for `#N`, `PR N` and wide dashes (render.py:58-80), so an issue key like `WEB-2` standing alone gets through. That is why reviewers found one site per review. The blocking site is the raw theme name in the theme table and the "other themes" list (review-2.md:4, attempt-2.diff:209-210). Other unwrapped sites are still there for the next review to find: task feature and id (attempt-2.diff:194, 211), rule and split rule (attempt-2.diff:198), reasons (attempt-2.diff:209, 220-221), ruling id, kind and author (attempt-2.diff:230), branch role and name (attempt-2.diff:234), and repository (attempt-2.diff:238). The only test that plants issue keys puts them in rulings, selection rows and questions (attempt-2.diff:1001-1011). It never plants one in theme or feature names. | Clean the text once, where it is written out, instead of at each call site. Inside `planrecord.py`, issue references become placeholder markers. One final pass over the filled document converts every `#N`, `PR N`, wide dash and issue key of a configured repository that sits outside a marker, then turns the markers into full references. Add a test that plants an issue key and `#9` in every free-text and name input and checks `PLAN.md` and every overview. |
| T18.AC3 | Not missed. It is marked met (review-2.md:2) and tested (attempt-2.diff:1067-1081). `map.json` comes only from `workmap.build` and `dumps` (attempt-2.diff:590-653), which do not call the text code. | Keep markers and the final pass inside `planrecord.py`. Do not change `workmap.build`, `dumps` or the data they write, so `map.json` stays byte-equal and the generation counter (attempt-2.diff:57) does not move. |

differs-by: owner-facing text is cleaned at one place, the finished document, with issue references carried as markers until one last expansion, so leaving a value unwrapped can no longer leak an issue key. Every earlier attempt relied on wrapping each value by hand at its call site.

steps:
1. In `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py`, add `mark(key)`. It returns the key between two private-use Unicode characters, U+E000 before and U+E001 after (characters no real text contains). Replace every `ref(inp, k)` call in `start_text`, `sections`, `overview_text` and `subject` with `mark(k)`. `subject` marks a ruling's subject when it is an issue key and leaves it raw otherwise.
2. Make `table()` and `bullets()` tidy every cell or item: one line, `|` becomes `/`. Make `fill()` insert values raw but keep its check for fields nobody filled (attempt-2.diff:104-106).
3. Add `finish(inp, text)`:
   - Split the text on the marker pattern.
   - In each piece outside a marker, replace wide dashes with `-`, `#(\d+)` with `number \1`, and `\bPR (\d+)` with `pull request \1`.
   - Turn every issue key whose repository prefix is in `cfg["repositories"]` into a marker. Confirm each candidate with `keys.parse_key`, keep the word-boundary guards of attempt-2.diff:122, and leave `UTF-8` and `REQ-5` alone.
   - Expand every marker into the full reference with the existing `workmap.ref`.
   - Return the result through `render.check_text`.
4. `plan_text` and `overview_text` each do `fill(...)`, then `finish(...)`, and nothing else. Drop every `say()` and `keyed()` call on individual cells, since they are now redundant. `keyed` can stay as the helper for each piece, but only `finish` calls it. Update the test at attempt-2.diff:1014-1017 to match.
5. Do not touch `workmap.py` apart from the existing `ref()`, which stays as the one formatter, so `map.json` and its tests stay unchanged.
6. Add one test to `tests/skills/iteration_plan/test_map.py`. Plant `WEB-2` and `#9` in theme names, feature names, person names, the iteration title, rule, split rule, the selection reason and detail, the ruling id, value, reason and author, the question and answer, overlap evidence, carry-over remaining and why, priority change and evidence, branch role name and source, edge condition, scope and evidence, and the gate. For `PLAN.md` and every overview, assert that `render.problems(text) == []` and that no `WEB-\d` remains once every `sample-org/web #\d+ \(Title of WEB-\d+\)` is removed.
7. Run `uv run pytest tests/skills/iteration_plan -v` and `make lint`. The existing tests at attempt-2.diff:987-1027 must still pass unchanged, apart from the change in step 4.

I did not check:
- What the bare "F3.1 open" line means (review-2.md:3). It has no text or citation.
- The live `planrecord.py`: line numbers come from the diff, where file line N is diff line N+82.

Risk: a theme name that contains an issue key will now show a full issue reference in the middle of the theme name. That matches the attempt's own `say()` rule (attempt-2.diff:131-133).
