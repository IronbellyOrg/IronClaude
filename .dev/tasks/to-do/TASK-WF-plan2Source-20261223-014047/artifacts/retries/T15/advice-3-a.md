model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T15.AC1 | Both attempts let text typed by the collecting agent stand as proof. The comment route compares only typed ids and never the comment's words (`attempt-2.diff:215-218`; `review-2.md:12-13`), and its test accepts a hand-written file as the comment (`attempt-2.diff:789-803`). The request carries no text for a comment row (`.dev/issues/917/spec/contract.md:27`), so an offline check cannot close this. The state word may sit anywhere in a row (`attempt-2.diff:232`; `review-2.md:14`). I also found by reading, not running: the row search scans the whole record, not the cited lines (`attempt-2.diff:228-235`). A quote of "invented shed" cited at the ACCEPTED row can therefore borrow the ANSWERED row (`attempt-2.diff:586-587`). | The script fetches the listed comment from GitHub and compares it with the saved copy. It reads the state from the state column of the record entry at the cited lines. |
| T15.AC2 | The fix for F1.3 added a second quote check that needs the quote and state word on one physical line, for every label (`attempt-2.diff:221-235`, `attempt-2.diff:300-307`; `review-2.md:15`). | Only the cited-lines check decides whether a quote stands. The record check decides only the label, and works on a whole entry with its wrapped lines joined. |
| T15.AC3 | Attempt 1 crashed on a numeric id (`review-1.md:12`). Attempt 2 met this criterion (`review-2.md:4`). The new GitHub read must not break it. | Reach `gh` only through `_proc.run_readonly` (`src/superclaude/cli/review/decide/eval/_proc.py:122`), as `src/superclaude/cli/review/decide/eval/harvest.py:462-474` does. A failed read exits 1, the contract's failure code (`.dev/issues/917/spec/contract.md:13`). |

differs-by: The script gets the proof of an owner label from the source itself (the comment body fetched from GitHub, and the state column of the record entry at the cited lines). Both earlier attempts compared values the collecting agent typed.

steps:
1. **Restore attempt 2.** Use `git show bccec25f03ab2ca3a2e43571c8ca2c1fb6d830da:<path>` for:
   - `.dev/issues/917/spec/decide-spec.md`
   - `deps.py`, `legend.py` and `evidence.py` in `src/superclaude/cli/review/decide/pipeline/`
   - `src/superclaude/skills/sc-decide-protocol/refs/stages.md`
   - `tests/skills/test_decide_protocol.py` and the three files in `tests/skills/decide/fixtures/`

   I could not check that commit. If a path is missing there, take it from `attempt-2.diff`. Leave `deps.py`, the spec and the fixtures as restored. Do not edit `contract.md`, `contract.py`, `commands.py` or `_proc.py`.

2. **`legend.py`: add `entries_of(text)`**, returning `(first line, last line, state text, whole text)` per record entry.
   - Table: the first `|` line is the header. Split cells on unescaped pipes (`(?<!\\)\|`) and strip spaces, `*` and backticks. The state text is the cell under a header named `state` or `status`. It is empty if there is no such header or the cell count differs from the header's.
   - List item or paragraph: join its wrapped lines with a space. A blank line, heading, table line or new list marker ends it. The state text is the whole joined text.

3. **`legend.py`: add `state_is(state, word, words)`** (F2.2). It is true only when both hold:
   - After removing a list marker, `*`, backticks and one leading id token that contains a digit, the text begins with `word`, followed by neither a word character nor a hyphen.
   - The state text holds no other word from that record's map with a different label.

   This accepts real cells such as `ANSWERED (2026-11-16)` and `**DEFERRED**`, and refuses the S3 row in F2.2.

4. **`evidence.py`, `problem()`: replace `_record_row` and its call** (F2.2, F2.3). Run the record check only when the label is not `Unverified`. Then require all of these, else drop the entry:
   - The label equals the mapped label.
   - `source` is the named record, and the entry's `digest` equals the sha256 of that record's current bytes.
   - Exactly one entry from `entries_of(text)` overlaps `location.lines` and holds the quotation.
   - `state_is` is true for that entry. Pass its whole text to `owner_route` as `row`.

5. **`evidence.py`: add `comment_text(ref)`** (F1.2, F2.1).
   - Return `None` unless `ref` is all digits, so it cannot alter the API path.
   - Import `_proc` from the eval package and call `_proc.run_readonly(["gh", "api", f"repos/{contract.REPO}/issues/comments/{ref}"])`.
   - Return the JSON `body`, or `None` when stderr says HTTP 404 or 410.
   - Any other failure (gh missing, timeout, not signed in, bad JSON) raises a new `FetchFailed`. `evidence_main` catches it, prints the reason and exits 1 without writing `evidence.json`, so a network fault never drops an entry for good. Add this to the docstring's exit list.

6. **`evidence.py`, `owner_route()`, comment branch.** Keep the source and `location.comment` checks and run them first. Then require `findings.flat(text) == findings.flat(body)`, where `text` is the saved copy. Fetch each comment once per run. Ignore any `text` the request gives on a comment row. State in the docstring that a comment's saved copy is its body and nothing else.

7. **`evidence.py`: replace `lg.holds(row, ref)` with a small `cites(row, origin)`** (F2.4). It is true when `lg.holds(row, ref)` is true, or when the kind is `comment` and the row matches `#issuecomment-<ref>(?!\w)`. This accepts the web address without loosening the word rule for chat references or quotes.

8. **`evidence.py`: two small guards.**
   - `allowed_source` refuses a file inside the run folder unless the caller named it, so a collector cannot write its own "record" there.
   - `check()` raises `BadInput` (exit 2) when `sources`, `records`, `owner_origin`, a decision's `source_refs`, `searched` or `dropped` is present and not a list (F2.7).

9. **`stages.md`** (F2.6): add that DECIDED, LOCKED and MOVED items still get a complete short card, and that a DECIDED item without a verified owner-labelled quotation is rewritten to OPEN and flagged "downgraded".

10. **Tests in `tests/skills/test_decide_protocol.py`.** Add an autouse fixture that patches `_proc.run_readonly` to fail if called, and a helper that rewrites the record, its snapshot and the legend digest together. Keep the existing tests, giving the two saved-comment tests a fake `gh` reply. Add:
    - a copy of `record.md` cited as `comment:5550001`, with a different fetched body: exit 20
    - the true body with CRLF line ends: exit 0, and `_proc.check_allowed` accepts the captured command
    - a 404 reply: exit 20; a timeout: exit 1 with `evidence.json` unchanged
    - the S3 row from F2.2 claimed as `ANSWERED`: exit 20
    - "invented shed" cited at line 10 with state `ANSWERED`: exit 20
    - a wrapped list item `- S4 ANSWERED: ...` that cites the chat reference: kept as Owner answer; a wrapped sentence with `record` set and label `Unverified`: also kept
    - a row citing `.../issues/1#issuecomment-5550001`: kept; the same row with `...55500012`: exit 20
    - a record inside the run folder: exit 20; a number in `searched`: exit 2
    - none of the three modules imports `subprocess`

11. **Sync and verify** (F2.5). Run `make sync-dev` after the last `stages.md` edit, then `make verify-sync`. Leave `.claude/` unstaged. Run `uv run pytest tests/skills/test_decide_protocol.py tests/review/decide -q` and `uv run ruff check src/superclaude/cli/review/decide tests/skills/test_decide_protocol.py`.

12. **State these limits in the approach note.**
    - Owner comment labels now need a signed-in `gh`, including inside the eval's private HOME, which I did not check.
    - Only issue and pull request conversation comments are read. Inline code-review comments get no owner label.
    - A true legend line given the wrong label is still left to the verifier (`.dev/issues/917/spec/decide-spec.md:198`).
    - F1.7 (no date field) stays open as a minor.
