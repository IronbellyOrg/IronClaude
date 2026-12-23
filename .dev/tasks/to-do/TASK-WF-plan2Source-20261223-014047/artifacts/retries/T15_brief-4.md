pick: advice-4-a.md; runner-up: advice-4-b.md; reason: tie, -a
## Task 15: Build evidence, legend and classification

Acceptance criteria:
- T15.AC1: A forged owner label (an agent default relabelled as an owner answer, an agent comment under the owner's login with no comment id) is rejected by a named test each; an invented legend line is rejected; a deleted supporting quote makes `evidence` fail.
- T15.AC2: A cycle in `edges.json` terminates with a named error; a quote that differs from its source only in spacing passes and one that differs in a word fails (a test each); the "Script check" sentence of `decide-spec.md` says "same words, any spacing".
- T15.AC3: Each replaced stub exits 0 or 20 per the contract rules and `tests/review/decide/test_subcommand_registry.py` still passes, unedited (M03); no module imports `subprocess` other than through the existing helper.

Steps:
1. **Restore attempt 3.** Use `git show 6aa0751491e79ab9872adad9f82a8d066b3d485c:<path>` for each path below. If one is missing there, take it from `attempt-3.diff`.
   - `.dev/issues/917/spec/decide-spec.md`
   - `legend.py`, `evidence.py` and `deps.py` in `src/superclaude/cli/review/decide/pipeline/`
   - `src/superclaude/skills/sc-decide-protocol/refs/stages.md`
   - `tests/skills/test_decide_protocol.py`
   - `manifest.json`, `owner-chat.txt` and `record.md` in `tests/skills/decide/fixtures/`

   After this, edit only `legend.py` and `test_decide_protocol.py`.

2. **Simplify `record_entries` in `legend.py` (F3.1).** Delete `_QUOTE_MARK`, the `above` list and `under_a_state`. Keep `close()`, `leads`, `holds`, `_cells` and the other patterns. Replace the main loop with this:
   ```python
   i = 0
   while i < len(lines):
       line = lines[i]
       own = bool(line) and not line[0].isspace() and line[0] not in ">|"
       if "|" in line and i + 1 < len(lines) and _DELIMITER.match(lines[i + 1]):
           # straight after a list item or a quote, the table is that entry's own text
           inside = bool(parts) and (unclear or bool(_LIST.match(parts[0])))
           close()
           header = [c.lower() for c in _cells(line)]
           column = next(
               (k for k, c in enumerate(header) if c in ("state", "status")), None
           )
           readable = line.startswith("|") and not inside and column is not None
           i += 2
           while i < len(lines) and lines[i].strip():
               cells = _cells(lines[i])
               state = ""
               if readable and lines[i].startswith("|") and len(cells) == len(header):
                   state = cells[column]
               if len({words[w] for w in words if holds(state, w)}) > 1:
                   state = ""
               out.append((i + 1, i + 1, lines[i], state))
               i += 1
           continue
       if not line.strip():
           close()
       elif _HEADING.match(line):
           close()
           out.append((i + 1, i + 1, line, line if own else ""))
       elif _LIST.match(line) or not parts or line.lstrip()[0] in ">|":
           close()
           first, parts, unclear = i + 1, [line], not own
       else:
           # a wrapped line that opens with a state word could be read as a new entry
           unclear = unclear or any(leads(line, w) for w in words)
           parts.append(line)
       i += 1
   close()
   return out
   ```
   - A quoted line or a stray `|` line now opens an entry with no state. An unindented line straight after it joins that entry, so it cannot claim a state either.
   - The table loop now runs to the next blank line, so loose text under a table is not read as a new entry.
   - `evidence.py` needs no edit. An empty state already fails its `lg.leads` check.

3. **Update the `record_entries` docstring.** Say that a state is read only from a table row, list item, paragraph or heading that starts in the first column. Say that indented or quoted text gets no state, and that such a quotation can still be kept as Unverified.

4. **Extend `test_a_line_inside_an_agent_default_claims_no_state_of_its_own`.** Keep its two cases. Also assert that the drop reason contains "with that state", so each case fails for the right reason. Below, `X` stands for `ANSWERED cards are unaffected (chat ref shed-2026-01-02).` Add:
   - indented quoted paragraph: `"\n- S3 ACCEPTED: green door.\n\n  > X\n"`
   - quoted sub-list: `"\n- S3 ACCEPTED: green door.\n  > - X\n"`
   - list wholly inside a quote: `"\n> - S3 ACCEPTED: green door.\n>   - X\n"`
   - unindented line straight after a quote: `"\n> - S3 ACCEPTED: green door.\nX\n"`
   - tab under a space-indented item: `"\n  - S3 ACCEPTED: green door.\n\n\tX\n"`
   - parent with an unmapped state word: `"\n- S3 TRIMMED: green door.\n  - X\n"`
   - table straight after the item: `"\n- S3 ACCEPTED: green door.\n| Id | State | Text |\n|---|---|---|\n| S9 | ANSWERED | cards are unaffected (chat ref shed-2026-01-02). |\n"`

5. **Replace `test_a_sub_item_of_a_plain_list_item_keeps_its_own_state`.** It expects the behaviour this approach removes. The new test uses the same record text and checks three things:
   - The nested `ANSWERED: slate` line claimed as "Owner answer" exits 20.
   - The same quotation with `record` set, no state word and label `Unverified` exits 0.
   - `- S6 ANSWERED: slate (chat ref shed-2026-01-02).` in the first column, claimed as "Owner answer", exits 0.

   Leave the other tests unchanged. They cover the wrapped list item, the table rows and the comment web address.

6. **Mirror and verify.**
   - Run `make sync-dev`, then `make verify-sync`. Confirm `.claude/skills/sc-decide-protocol/refs/stages.md` exists and leave it unstaged.
   - Run `uv run pytest tests/skills/test_decide_protocol.py tests/review/decide -q`.
   - Run `uv run ruff check src/superclaude/cli/review/decide tests/skills/test_decide_protocol.py`.
   - Run `uv run ruff format --check` on the two edited files.

7. **State these limits in the approach note.** I had read-only tools, so none of this code has been run.
   - A true owner state written in a quote block or a nested item no longer gets an owner label through the record. Examples are the banners at `.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/open-decisions.md:148` and `:163`. The state table in that file (from line 81) starts in the first column and is still read.
   - Table rows without a leading `|` get no state.
   - F3.2 is left alone, as instructed.
   - By reading, a struck-through state such as `- S3 ~~ANSWERED~~ ACCEPTED: ...` still reads as `ANSWERED`, because `_HEAD` skips the `~` marks (`attempt-3.diff:551`). No review raised it and it is not part of F3.1, so the parent should decide whether to add it.

differs-by: A state is read only from text that starts in the first column, and every indented or quoted line is refused. Attempt 3 rebuilt the nesting and blocked only the cases it recognised.
