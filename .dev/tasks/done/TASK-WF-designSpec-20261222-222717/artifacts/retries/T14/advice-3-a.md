model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T14.AC1 | Not missed: `review-2.md:4` marks it met. A blocking defect (F2.1) sits in one table row, `attempt-2.diff:741`. It says advocates are created for each run from the `--agents` specs, but `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1035` gives compare mode one advocate per input file, with a default when `--agents` is absent. A run can also skip the debate (`SKILL.md:950`). The bad wording was already in the draft (`drafts/T14/section.md:57`). | Replace the claim with a pointer to the two assignment rules, `SKILL.md:1034-1040` (step 2). |
| T14.AC2 | Not missed: `review-2.md:5` marks it met. The one failing test, `extras-2.log:17-20`, names only Appendices A to C, which belong to Task 15. | Add no fenced block and no new repository path. Re-run the same tests (step 7). |
| T14.AC3 | Not missed: `review-2.md:6` marks it met. The draft row is `drafts/T14/corrections-rows.md:1`. | Carry the seven correction rows over unchanged, numbered 91 to 97 (step 1). |
| T14.AC4 | Marked met at `review-2.md:7`, but the OK marks were stale (F2.2). The reader passed R14.66 and R14.67 (`readers/T14-reader.md:66-67`) against the draft sentence at `drafts/T14/section.md:42`. That sentence was later rewritten (`attempt-2.diff:362`) and the two rows were not. Later readers saw only a few rows (`readers/T14-reader2.md:1-3`, `readers/T14-reader-4.md:1-2`, `readers/T14-reader-5.md:1`). `readers/T14-reader-3.md:1` did report that the wrong wording recurs at guide line 1302, but that row was left as it was. For F2.3, R14.112 was passed at `readers/T14-reader2.md:2` although `docs/developer-guide/agent-dispositions.md:28` and `:48` also name the file. | Fix the three rows, string-match every quote against the final guide text, then have one new reader re-read all rows (steps 3 to 6). |

differs-by: The guide text is frozen first, and the whole Task 14 ledger block is then checked against it by a string match and one full read. Any later edit cancels every OK mark and restarts both checks. Earlier attempts patched single rows and re-read only those.

steps:
1. Rebuild from the attempt 2 state, not from `drafts/T14/`, because the drafts still hold wording that was fixed later (for example `269-271` at `drafts/T14/section.md:17`).
   - Take the guide section from the added lines of `attempt-2.diff`.
   - That file has no ledger part. Take the ledger rows, correction rows 91 to 97 and the run-log line from `/home/coder/workspaces/worktrees/IronClaude/issue-1582/.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/review-diffs/T14-r2-1.diff`, lines 1-165.

2. Make two guide edits, then freeze the text.
   - In the `## Agent Delegation` row (`attempt-2.diff:741`), make the second column: "Lines 466-488, `## Agent Delegation`. It names `debate-orchestrator`, `merge-executor` and the advocate agents. Lines 1034-1040 (`mode_a_assignment` and `mode_b_assignment`) say where the advocates come from: in compare mode there is one per input file, and its spec defaults to the current model when `--agents` is not given; in generate mode each `--agents` spec gives one variant and one advocate."
   - Do not write "for each run", because a debate can be skipped. Do not write the bare word "optional", because `SKILL.md:558` has an error text against combining `--compare` with `--agents`.
   - In the `## 5-Step Adversarial Protocol` row (`attempt-2.diff:739`), change the start of the third column to "The skill delegates to agents by name and names the template ref at each step", and keep its links. The old text, "names each ref where a step needs it", contradicts the rows at `attempt-2.diff:746-747`. This was only a note in review 1, but it is a false sentence that could block the next review.

3. Fix the ledger rows.
   - R14.66: delete it. R14.134 already quotes the whole new sentence with the same evidence.
   - R14.67: replace the quote with "in compare mode there is one per input file, and its spec defaults to the current model when `--agents` is not given; in generate mode each `--agents` spec gives one variant and one advocate". Use class D and evidence `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1035` and `:1039`.
   - R14.94: quote the new sentence from step 2 and add `SKILL.md:122, 207, 271, 308, 327` to its evidence.
   - R14.112: end the evidence after "prints nothing (2026-12-22)". Delete the clause about who else names the file and put no other list in its place.
   - Set the verifier cell of every R14 row back to `pending-T14`.

4. Run a throwaway script from `/tmp` with `uv run python`. For each R14 row it takes the text between the first and last double quote of the quote cell and looks for it in section 10 of the guide.
   - Before comparing, turn `[text](#anchor)` into `text`, collapse spaces and ignore letter case.
   - Treat ` ... ` as a gap between parts that must appear in order.
   - Print every row with no match. Fix the ledger quote, not the frozen guide, until the list is empty.

5. Search section 10 for `advocate`, `--agents`, `each run`, `only`, `every` and `each`. For each hit, open the cited source and check that the sentence holds in compare, generate and pipeline mode and when the debate is skipped. If one fails, correct the guide and go back to step 4.

6. Give one new reader, who wrote none of this, the final section and the whole R14 block plus corrections 91 to 97. Save the result as `readers/T14-reader-6.md`.
   - The reader records OK or MISMATCH for every row. A quote that is not in the guide, or any evidence clause that is false, is a MISMATCH even when the main claim is true.
   - The reader also goes through every sentence and table cell of section 10 and lists any checkable claim that has no row.
   - If anything is reported, fix it everywhere the wording occurs, then repeat steps 4 to 6 in full. Do not send a short list of changed rows.
   - Fill the verifier cells only from the last full read.

7. Run `uv run pytest tests/docs/test_post_release_docs.py -k test_guide_ -q` and the two pinned tests. The only expected failure is `test_guide_examples_are_labelled`, with hits under Appendices A to C only. Update the Task 14 run-log line with the test result, the empty list from step 4 and the name of the last reader file.
