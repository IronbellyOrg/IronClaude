model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T17.AC1 | The criterion was met (review-3.md:3), but the coverage check only compares the reply with the rows the extractor wrote (attempt-3.diff:307-313). The extractor drops a listed number when it is shorter than the one before it and the next word looks like a counted thing (attempt-3.diff:95, attempt-3.diff:136-139). A dropped number therefore passes coverage unseen (review-3.md:14). | Remove every rule that decides what a number is. In a sentence that holds a reference, each number not already inside a path, line, issue, code or count claim gets its own row of kind `number`, copied as written. Coverage and repair code stay as they are. |
| T17.AC2 | Not missed (review-3.md:4). The brief already sends each row's kind and sentence (attempt-3.diff:243-244). The splitter instead glued the list word onto every number (attempt-3.diff:140-141), so a wrong guess became an invented reference such as "Issues 40" (review-3.md:15). | Keep the brief builder. Add one line to `verifier.md` saying how to check a `number` row. It names no tool. |
| T17.AC3 | Not missed (review-3.md:5; attempt-3.diff:258-278). | Restore unchanged, with its tests. |

differs-by: The script never decides whether a number is a reference, a date or a count. It gives every such number a row holding exactly the card's own text, without the list word, and the verifier reads the meaning from the sentence.

steps:
1. Restore these five files with `git show 8f0461cd0d4b6dbd8291b2bc020a7c148a1d9bdc:<path>`:
   - `.dev/issues/917/spec/decide-spec.md`
   - `src/superclaude/cli/review/decide/pipeline/claims.py`
   - `src/superclaude/skills/sc-decide-protocol/refs/roles/verifier.md`
   - `src/superclaude/skills/sc-decide-protocol/refs/stages.md`
   - `tests/review/decide/test_claims.py`

   Confirm that `claims.py` matches the version in attempt-3.diff before you edit it.
2. In `claims.py`, delete `ITEM`, `NOT_LISTED`, `COUNTED`, `LIST`, their comments, and the function `_each`. Add this above `TYPED`:
   ```python
   # a number as the card writes it: "915", "#915", "L91", "91-93", "91 to 93", "2026-12-23"
   WORD = r"#?\b\w*\d\w*"
   NUMBER = rf"{WORD}(?:(?:[.\u2013-]| to ){WORD})*"
   REFERS = re.compile(r"\b(?i:issue|pull request|PR|line)s?\b")
   # the claims whose digits need no second row
   HOLDS_NUMBERS = ("path", "line", "issue", "code", "count")
   ```
   Do not join numbers at a comma or a slash, so "915,916" gives two rows.
3. In `TYPED`, match single references only. Plural lists are handled by step 4.
   ```python
   "line": rf"\b(?i:line) {NUMBER}",
   "issue": r"(?:#|\b(?i:issue|pull request|PR) #?)\d+\b",
   ```
4. In `extract_card`, replace the `found = [...]` expression with the code below. Keep the `authority_labels` override after it.
   ```python
   found = [
       (kind, match[0])
       for kind, pattern in TYPED.items()
       if kind != "quotation"
       for match in re.finditer(pattern, sentence)
   ]
   if found or REFERS.search(sentence):
       rest = sentence
       for kind in HOLDS_NUMBERS:
           rest = re.sub(TYPED[kind], "|", rest)
       found += [("number", n[0]) for n in re.finditer(NUMBER, rest)]
   ```
   Leave `owner` and `label` out of `HOLDS_NUMBERS`. An owner match can span the whole sentence and would hide the numbers in it.
5. In `add`, use `(kind, text, sentence, where)` as the duplicate key, in both the test and the `seen.add` call. The present key (attempt-3.diff:150-151) would drop the second "3" in "Issue 5 has 3 tests. Issue 6 has 3 docs."
6. Change the `extract_card` docstring to say exactly what the code does: "Every reference is a claim. In a sentence that holds one, or that names an issue, pull request or line, every other number is a claim too, as written, be it a reference, a date or a count. A sentence that yields none of these is a claim itself, unless it is a question or its field only names something."
7. In `verifier.md`, add one bullet before "## Reply": "A claim of kind `number` is one number or range exactly as the card writes it. Its sentence says whether it is an issue, a line, a date or a count. Check it as the sentence uses it."
8. In `test_claims.py`, change `test_a_list_yields_its_own_numbers_and_ranges_only` to filter on the kinds `line`, `issue` and `number`. Rename it to say that every number gets a row. Typed rows come first, then numbers. Use these cases:
   - "The fix for issues 1399 and 915 ships." gives `1399`, `915`.
   - "The fix for issues 1399 and #915 ships." gives `#915`, `1399`.
   - "Issues 915 and 916 are closed." gives `915`, `916`.
   - "Issues 915,916 are closed." gives `915`, `916`.
   - "See lines 91, 93, 99 and 100." gives `91`, `93`, `99`, `100`.
   - "See lines 91 to 93." gives `91 to 93`.
   - "See lines 91-93, 97 to 99 and 100." gives `91-93`, `97 to 99`, `100`.
   - "It merged in issue 1623, 2026-12-23." gives `issue 1623`, `2026-12-23`.
   - "Issue 409 and 3 tests cover it." gives `Issue 409`, `3`.
   - "Issues #12 and #13, and 40 tests pass." gives `#12`, `#13`, `40`.
   - "The check at src/a.py:12 and 40 fails." gives `40` under this filter, because the path row is a different kind.
9. In the same test, add a check that does not depend on the listed answers. Take the texts of all rows from the `constraints` field, remove them from the sentence longest first, and assert that no digit is left. This fails if any later rule drops a number.
10. Update the other tests that relied on the old row text:
    - In `test_each_number_of_a_list_and_a_long_quotation_are_claims`, expect `915`, `916`, `91`, `100`, `#12`, `#13`.
    - In `test_every_kind_of_reference_becomes_a_claim`, change the sentence to "Issue 409 covers Q9 and 3 tests." and expect the kinds `{*claims.TYPED, "number", "statement"}`.
    - Add a test for the step 5 example that expects two `3` rows with different sentences.
11. Run `make sync-dev`, then `make verify-sync`, then the two commands recorded in extras-3.log:1 and extras-3.log:3. The forty-claim test must still give exactly 40 rows, because "Fact 5 holds for the shed." names no reference and stays one statement.
12. Report the closures this way. F3.2 and F1.1 close because each number has its own row that needs an answer. The minor finding F3.3 closes too, because the list word is no longer attached to a count. Leave F3.4 and F3.5 as logged follow-ups. One limit remains: the sentence splitter breaks after an abbreviation, so in "Issues 1399 vs. 915." the lone "915." gets no row. Record that in a `shortcut:` comment beside the split. I could not run any code here, so the expected outputs in step 8 come from reading the patterns and need the test run to confirm them.
