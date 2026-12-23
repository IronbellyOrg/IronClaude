pick: advice-3-b.md; runner-up: none; reason: only passing answer
## Task 15: Build evidence, legend and classification

Acceptance criteria:
- T15.AC1: A forged owner label (an agent default relabelled as an owner answer, an agent comment under the owner's login with no comment id) is rejected by a named test each; an invented legend line is rejected; a deleted supporting quote makes `evidence` fail.
- T15.AC2: A cycle in `edges.json` terminates with a named error; a quote that differs from its source only in spacing passes and one that differs in a word fails (a test each); the "Script check" sentence of `decide-spec.md` says "same words, any spacing".
- T15.AC3: Each replaced stub exits 0 or 20 per the contract rules and `tests/review/decide/test_subcommand_registry.py` still passes, unedited (M03); no module imports `subprocess` other than through the existing helper.

Steps:
1. **Restore attempt 2 as the base.** Use `git show bccec25f03ab2ca3a2e43571c8ca2c1fb6d830da:<path>` for each of these:
   - `.dev/issues/917/spec/decide-spec.md`
   - `legend.py`, `evidence.py` and `deps.py` in `src/superclaude/cli/review/decide/pipeline/`
   - `src/superclaude/skills/sc-decide-protocol/refs/stages.md`
   - `tests/skills/test_decide_protocol.py`
   - the three files in `tests/skills/decide/fixtures/`

   Keep the spec sentence, the cycle check, the whole-line legend rule and `lg.holds` as they are.

2. **Fetch the comment (F1.2, F2.1), in `evidence.py`.** Add `from superclaude.cli.review.decide.eval import _proc` and call it as `_proc.run_readonly(...)`, so tests can patch it. `harvest.py:462-474` in the eval folder is the pattern to follow.
   ```python
   class FetchFailed(Exception):
       pass

   def comment_body(ref: str) -> str:
       """The listed comment as GitHub holds it; empty when it does not exist."""
       if not re.fullmatch(r"[0-9]+", ref):
           return ""
       path = f"repos/{contract.REPO}/issues/comments/{ref}"
       try:
           done = _proc.run_readonly(["gh", "api", path])
           if done.returncode == 0:
               return str(json.loads(done.stdout).get("body") or "")
       except Exception as exc:  # gh missing, timed out or not JSON
           raise FetchFailed(f"E-GH: comment {ref}: {type(exc).__name__}") from None
       if "HTTP 404" in done.stderr:
           return ""
       raise FetchFailed(f"E-GH: comment {ref}: gh exited {done.returncode}")
   ```
   - In `check`, build each `origins` row with `text` taken from the request for `chat`, and `text: None` for `comment`. Ignore any text a comment row carries.
   - In `owner_route`, keep the existing source and `location.comment` checks. For a comment, set `origin["text"] = comment_body(ref)` when it is `None`, so each comment is read once and only when an owner label needs it.
   - Then use one rule for both kinds: `findings.flat(text) == findings.flat(origin["text"])`. An empty body never matches.
   - In `evidence_main`, catch `FetchFailed`, print it and exit 1 before `_write_atomic`. A network fault then never erases a valid entry. A 404 drops the entry and exits 20.
   - Describe this route and exit code in the module docstring.

3. **Read a record by entry (F2.2, F2.3), in `legend.py`.** Add `leads(text, word)`. It is true when the flattened text opens with the word after optional markers, item ids or dates: head pattern `[\W_]*(?:[A-Za-z]*\d[\w.]*[\W_]+){0,4}`, then the escaped word, then the same end boundary as `holds`. Add `record_entries(text, words)`, returning `(first line, last line, state text)` by these rules:
   - **Table:** it starts at a line containing `|` whose next line is a `|---|` delimiter row. The header names the state column, by a whole cell equal to `state` or `status` in any letter case, ignoring `*`. Each later row is one entry, and its state text is that cell only. The state text is empty when there is no such column, or when the cell holds two mapped words with different labels.
   - **A line starting with `|` outside such a table:** its own entry with empty state text.
   - **Prose:** a list marker, a heading (`#{1,6}` plus a space) or a blank line (ignoring `>`) ends the previous entry. Other lines are joined to the open entry, and a heading takes no continuation lines. The state text is the entry's first line.
   - **Ambiguity:** if a joined continuation line itself satisfies `leads` for any mapped state word, set the state text to empty. Otherwise a sentence wrapped just before "ANSWERED again" would become a forged answer.

4. **Use it in `evidence.py` in place of `_record_row`.**
   - Keep the legend-label comparison and the rule that the source is the record, for every label.
   - Run the entry check only when the label is not `Unverified`.
   - Require `entry["digest"]` to equal the sha256 of the record file, so the cited lines refer to the record itself.
   - Select the entries that overlap `location.lines` and whose joined text `lg.holds` the quote. Exactly one must remain.
   - Require `lg.leads(state, word)`, and refuse when a longer mapped word with a different label also leads.
   - Pass the joined entry text to `owner_route` as `row`.

5. **Fix the link boundary (F2.4).** In the record branch of `owner_route`, keep `lg.holds(row, ref)` for chat references. For a comment use `re.search(rf"(?<![A-Za-z0-9]){re.escape(ref)}(?![A-Za-z0-9])", row)`. Do not loosen `lg.holds`.

6. **Close the two minor findings.**
   - F2.7: in `check`, raise `lg.BadInput` when `searched`, `dropped`, `sources`, `records`, `owner_origin` or a decision's `source_refs` is present, not null and not a list. Also refuse a `dropped` row that is not an object, and print dropped rows with `.get`.
   - F2.6: in `stages.md`, say that decided, locked and moved items still get a complete short card. Also say that a `DECIDED` item without a verified owner quotation is rewritten to `OPEN` and flagged "downgraded".

7. **Update `tests/skills/test_decide_protocol.py`.** Add an autouse fixture that patches `_proc.run_readonly` to fail the test if it is called, so no test reaches the network. Comment tests replace it with a fake returning `returncode`, `stdout` and `stderr`. Write any extra records into the temporary folder and refresh the legend digest there, so the fixtures and their manifest stay unchanged. Cover:
   - The saved comment equal to the fetched body passes, with the id as text and as a number. The fake also asserts the exact fork path and runs `_proc.check_allowed(argv)`.
   - The saved `record.md` presented as `comment:<listed id>` with an owner label is dropped (the F2.1 case).
   - A 404 drops the entry with exit 20. Any other `gh` failure exits 1 and leaves `evidence.json` byte-identical.
   - The row `| S3 | ACCEPTED | Green door unless S1 is ANSWERED again (chat ref shed-2026-01-02). |` claimed as `ANSWERED` is dropped. So is the same sentence as a list item, including when it wraps just before `ANSWERED`.
   - A wrapped list item opening with its true state passes when quoted across the line break. The same quote with one word changed fails.
   - An `ANSWERED` row citing `https://github.com/IronbellyOrg/IronClaude/issues/1#issuecomment-5550001` passes. A row citing `15550001` does not.
   - A number in each list field exits 2.

8. **Mirror and verify (F2.5).** After the last edit to `stages.md`, run `make sync-dev`, then `make verify-sync`. Confirm that `.claude/skills/sc-decide-protocol/refs/stages.md` exists, and never stage it. Then run:
   - `uv run pytest tests/skills/test_decide_protocol.py tests/review/decide -q`
   - `uv run ruff check src/superclaude/cli/review/decide tests/skills/test_decide_protocol.py`

   I had read-only tools, so none of the code above has been run. Two limits belong in the docstring:
   - Only issue and pull-request conversation comments are fetched. An inline code-review comment id gets no owner label.
   - The script cannot notice a state word that the collector left out of `legend-map.json`. The later verifier stage checks that mapping.

differs-by: The script fetches the owner-listed comment from GitHub itself and compares its text with the saved copy. Both earlier attempts trusted ids typed by the collecting agent. The request format does not change.
