pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a (both cite the same two blocking finding lines of review-2.md)
## Task 18: Build the work map

Acceptance criteria:
- `test_map.py` shows lanes are topological per owner, one task per person and feature with a story, a `task-merge` proposal only above `tasks.min_stories` and only into the person's largest task, a merge only with the ruling, and story and feature counts that still add up after a merge.
- `PLAN.md` and each overview render owner-facing text through `render.py` with no bare issue number.
- Rebuilding with unchanged inputs leaves `map.json` byte-equal and the generation unchanged.

Steps:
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

differs-by: owner-facing text is cleaned at one place, the finished document, with issue references carried as markers until one last expansion, so leaving a value unwrapped can no longer leak an issue key. Every earlier attempt relied on wrapping each value by hand at its call site.
