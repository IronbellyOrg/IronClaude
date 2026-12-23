model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T15.AC1 | Attempt 3 decides whether a line may claim a state by looking at the entry above it, and it measures the indentation after the quote marks are removed. The quote-mark pattern also removes the spaces in front of `>` (`attempt-3.diff:555`, `attempt-3.diff:602`), so an indented quoted line looks unindented and claims its own state (`review-3.md:18`). By reading, not running, I found two more gaps in the same check (`attempt-3.diff:590-598`). First, a tab counts as one column, so a tab-indented sub-item under a two-space item escapes. Second, a parent such as `- Door S3: ACCEPTED, green.` is not seen as stating a state, because the opening pattern allows only words containing a digit before the state word (`attempt-3.diff:551`). The test covers only two unquoted, space-indented forms (`attempt-3.diff:1283-1290`). | Stop looking at the entry above. Only a line at the left margin of the raw record may claim a state. A line that starts with white space or `>` never does. |
| T15.AC2 | Not missed in attempt 3: `review-3.md:3` marks it met. The spec sentence is at `attempt-3.diff:18`, and the spacing, one-word and cycle tests are at `attempt-3.diff:1030-1049` and `attempt-3.diff:1087-1089`. | Restore unchanged. Entry splitting and line joining stay as they are, so wrapped quotes still pass. |
| T15.AC3 | Not missed in attempt 3: `review-3.md:4` marks it met, and the test run passed (`extras-3.log:1-2`). | Restore unchanged. Add no import and do not touch the registry test. |

differs-by: A line's right to claim a state depends only on its own raw position (at the left margin, neither indented nor quoted). Attempt 3 worked it out from the indentation and wording of the entry above, and the suggested fix of keeping the leading spaces would still do that.

steps:
1. **Restore attempt 3 as the base.** Use `git show 6aa0751491e79ab9872adad9f82a8d066b3d485c:<path>` for each file below. I could not check that commit, so confirm that `git rev-parse 6aa0751491e79ab9872adad9f82a8d066b3d485c:<path>` starts with the id shown. If one differs, take that file from `attempt-3.diff`.
   - `.dev/issues/917/spec/decide-spec.md` (`a309684df`)
   - `src/superclaude/cli/review/decide/pipeline/deps.py` (`c9112ee5f`), `evidence.py` (`7f026a043`) and `legend.py` (`87eb124e8`)
   - `src/superclaude/skills/sc-decide-protocol/refs/stages.md` (`e53963e44`)
   - `tests/skills/test_decide_protocol.py` (`a30d3ea8b`)
   - `tests/skills/decide/fixtures/manifest.json` (`25cfeaea8`), `owner-chat.txt` (`65a17ddf7`) and `record.md` (`d6fb2d2b7`)

2. **Change `record_entries` in `legend.py` (closes F3.1).**
   - Delete the `above` list and the whole `under_a_state` function.
   - Add `_INNER = re.compile(r"[\s>]")` beside the other patterns. Leave `_QUOTE_MARK` as it is: it is now used only to split and join text.
   - Start the loop body like this, testing the raw line and not the stripped one:
     ```python
     line = _QUOTE_MARK.sub("", lines[i])
     # an indented or quoted line belongs to something else, so it states no state of its own
     inner = _INNER.match(lines[i]) is not None
     ```
   - In the table branch, remove `nested = under_a_state(line)` and use `if not inner and column is not None and len(cells) == len(header):`.
   - In the heading branch, append `"" if inner else line` as the state text.
   - In the list-or-paragraph branch, use `first, parts, unclear = i + 1, [line], inner`.
   - Keep the rule that a wrapped line opening with a state word makes the entry unclear.
   - Add to the docstring: "Only a line at the left margin can state a state; an indented or quoted one never does."

3. **Leave F3.2 alone.** An unindented bullet under a heading behaves exactly as in attempt 3. Unindented paragraphs also keep their state.

4. **Add one limit to the `evidence.py` module docstring.** An indented or quoted record line gives no label except Unverified, even when its state is genuine. Make no other change in that file.

5. **Extend `test_a_line_inside_an_agent_default_claims_no_state_of_its_own`.** Keep its two cases and add the six below, each with an id. Also assert `"with that state" in data["dropped"][0]["reason"]`, so that a case cannot pass for another reason.
   - Indented quoted paragraph: `"\n- S3 ACCEPTED: green door.\n\n  > ANSWERED cards are unaffected (chat ref shed-2026-01-02).\n"`
   - Quoted sub-list: `"\n- S3 ACCEPTED: green door.\n  > - ANSWERED cards are unaffected (chat ref shed-2026-01-02).\n"`
   - Whole item inside a quote: `"\n> - S3 ACCEPTED: green door.\n>\n>   ANSWERED cards are unaffected (chat ref shed-2026-01-02).\n"`
   - Unindented quote after the item: `"\n- S3 ACCEPTED: green door.\n\n> ANSWERED cards are unaffected (chat ref shed-2026-01-02).\n"`
   - Tab indent: `"\n  - S3 ACCEPTED: green door.\n\t- ANSWERED cards are unaffected (chat ref shed-2026-01-02).\n"`
   - Parent that does not open with its state: `"\n- Door S3: ACCEPTED, green.\n  - ANSWERED cards are unaffected (chat ref shed-2026-01-02).\n"`

6. **Replace `test_a_sub_item_of_a_plain_list_item_keeps_its_own_state`,** because the new rule reverses it on purpose. Use two tests:
   - A left-margin line keeps its state: `"\n- S4 ANSWERED: slate (chat ref shed-2026-01-02).\n"` and the same text without `- ` both exit 0 as "Owner answer".
   - The old nested example, claimed as "Owner answer", exits 20. The same quote with `label="Unverified"` exits 0.

7. **Prove the new cases catch the defect.** Before making step 2's change, run the extended test against the restored `legend.py`. The indented quoted paragraph and the quoted sub-list must fail there. Then make the change and confirm that all eight cases pass.

8. **Sync and verify.** Run these, and never stage anything under `.claude/`:
   - `make sync-dev`, then `make verify-sync`
   - `uv run pytest tests/skills/test_decide_protocol.py tests/review/decide -q`
   - `uv run ruff check src/superclaude/cli/review/decide tests/skills/test_decide_protocol.py`

9. **Record these points in the approach note.**
   - The cost of this rule is that a genuine owner answer written as a nested or quoted line loses its owner label when cited through the record. It can still be proved through the owner's chat message or listed comment.
   - Text inside an unindented code block is still read as ordinary lines. That is unchanged from attempt 3.
   - The adviser had read-only tools, so none of this code or these tests has been run.
