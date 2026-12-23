model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T17.AC1 | Not missed: met at review-2.md:2. The blockers are in the extraction that feeds its coverage check. The list suffix takes any later number after a comma, "and" or "or", for singular words too (attempt-2.diff:90, attempt-2.diff:95), so dates and counts become claims (review-2.md:10). The splitter then collects bare digit runs again and does not know " to " (attempt-2.diff:122), so it cuts a range the line pattern had matched whole (attempt-2.diff:94, review-2.md:11). The list test covers neither case (attempt-2.diff:647-655). | Replace `MORE` and `_each` as in steps 2 and 3. Add the test in step 4. Leave coverage, repair and BLOCKED code as it is. |
| T17.AC2 | Not missed: met at review-2.md:3. No open finding touches the brief (attempt-2.diff:225-240). | Restore unchanged. |
| T17.AC3 | Not missed: met at review-2.md:4. No open finding touches the context check (attempt-2.diff:243-263). | Restore unchanged. |

differs-by: only a plural word ("issues", "lines", "PRs", "pull requests") can open a list, and one shared pattern for "a number or a range" both matches the list and splits it. Attempt 2 let any reference open a list and split it by searching for digits again.

steps:
1. Restore these five files with `git show e8d6b8f89c7dbe1213ac90a25cd69fa8063825fa:<path>`. I could not run git, so first confirm that the restored `claims.py` contains `def _each`; if it does not, rebuild the files from attempt-2.diff.
   - `.dev/issues/917/spec/decide-spec.md`
   - `src/superclaude/cli/review/decide/pipeline/claims.py`
   - `src/superclaude/skills/sc-decide-protocol/refs/roles/verifier.md`
   - `src/superclaude/skills/sc-decide-protocol/refs/stages.md`
   - `tests/review/decide/test_claims.py`
2. In `claims.py`, delete `MORE` and its comment, and put this in its place:
   ```python
   # one number or one range: "91", "#915", "91-93", "91 to 93"
   ITEM = r"#?\d+(?:(?:-| to )#?\d+)?\b"
   # a later number that is a date, a share or a count ("3 tests") is not in the list
   # shortcut: "3 new tests" after a plural list is still taken; parse words if that matters
   NOT_LISTED = r"(?!-\d|\.\d|%| of \d| (?:[A-Z]|[a-z]{2,}[a-rt-z]s\b))"
   # only a plural word opens a list: "issues 915 and 916", never "issue 409 and 3 tests"
   LIST = rf"{ITEM}(?:(?:,\s*(?:and |or )?| and | or ){ITEM}{NOT_LISTED})*"
   ```
   Replace the two entries in `TYPED`:
   ```python
   "line": rf"\b(?i:lines) {LIST}|\b(?i:line) {ITEM}",
   "issue": rf"\b(?i:issues|pull requests|PRs) {LIST}"
   r"|(?:#|\b(?i:issue|pull request|PR) #?)\d+\b",
   ```
3. Replace the body of `_each` so that it splits with the same `ITEM`. A range is then one item and is never cut. This closes F2.2.
   ```python
   """One claim for each number or range of a listed line or issue reference."""
   items = list(re.finditer(ITEM, text)) if kind in ("line", "issue") else []
   if len(items) < 2:
       return [text]
   head = text[: items[0].start()]
   return [head + item[0] for item in items]
   ```
4. In `test_claims.py`, keep the existing list test and add a parametrized test. It compares the exact ordered texts of the rows whose kind is `line` or `issue`, so an invented claim fails as well as a missing one. This closes F2.1 and F2.2.
   - `It merged in issue 1623, 2026-12-23.` gives `["issue 1623"]`
   - `Issue 409 and 3 tests cover it.` gives `["Issue 409"]`
   - `Issues 1623 and 1624, 2026-12-23.` gives `["Issues 1623", "Issues 1624"]`
   - `See lines 91 and 93 and 3 tests.` gives `["lines 91", "lines 93"]`
   - `See lines 91 to 93.` gives `["lines 91 to 93"]`
   - `See lines 91-93, 97 to 99 and 100.` gives `["lines 91-93", "lines 97 to 99", "lines 100"]`
   - `Issues #12 and #13 are closed.` gives `["Issues #12", "Issues #13"]`
5. Run the new test against the restored, unedited `claims.py` first. The two sentences from F2.1 and the one from F2.2 must fail there. Then apply steps 2 and 3 and see every case pass. I traced these patterns by reading only; I did not run them.
6. Run the two commands recorded at extras-2.log:1 and extras-2.log:3, then `make sync-dev` and `make verify-sync`. Stage nothing under `.claude/`.
7. Record this known limit in the approach file: a list after a singular word ("issue 915 and 916") yields only its first number. The full sentence still reaches the verifier, whose brief tells it to add a row for any uncovered statement (attempt-2.diff:444). A missed number therefore has a second chance, while an invented claim has none.
