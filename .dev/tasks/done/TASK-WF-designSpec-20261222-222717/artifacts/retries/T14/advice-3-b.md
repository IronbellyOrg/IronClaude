model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified spawn path for a GPT T1 model on this install
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T14.AC1 | The table shape passed (review-2.md:4). What blocked was a false sentence inside one table (review-2.md:8). The row at attempt-2.diff:741 says advocate agents come from the `--agents` specs. The skill gives compare mode one advocate per input file, with `--agents` optional (src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1035). An earlier reader named both places that carried the claim (.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/readers/T14-reader-3.md:1). Only the intro was rewritten (attempt-2.diff:362). | Rewrite the second cell of that row from SKILL.md:1034-1040, then search section 10 for every other place that makes the same claim. |
| T14.AC2 | Not missed (review-2.md:5). The only failing test in the block names three appendix headings and none in section 10 (extras-2.log:18-20). | Keep the paths of attempt 2 and add no fence. Rerun the block after the last text edit. |
| T14.AC3 | Not missed (review-2.md:6). The Example 3 correction rows were drafted with old text and real lines (.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/drafts/T14/corrections-rows.md:1-5). | Restore correction rows 71 to 77 unchanged. |
| T14.AC4 | The re-read did not cover the final text. R14.66 and R14.67 got OK before the intro was rewritten (.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/readers/T14-reader.md:66-67) and kept it afterwards (review-2.md:9). The fix pass sent only three rows to a reader (.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/readers/T14-fixed-rows.txt:1-3). One of them, R14.112, got OK (.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/readers/T14-reader2.md:2) with a false "tests only" clause (review-2.md:10). That clause was copied from a review note (review-1.md:9), and docs/developer-guide/agent-dispositions.md:28 disproves it. | Freeze the guide text, check every R14 quote against it by script, clear all old verdicts, and have one new reader judge every row, including the evidence cell. |

differs-by: The section 10 text is frozen first, and then every R14 ledger row loses its old verdict and is re-proved against that frozen text. Earlier attempts patched single sentences, re-read only the rows they had touched, and carried old OK marks forward.

steps:
1. Restore the last reviewed text after the revert.
   - Apply attempt-2.diff to the guide.
   - For the ledger, run `git diff e0b9d17e27d5833dc4888c0a7e663f87eb077ed7 8fc08089984ac375867a50b9bfae2961468803c0 -- .dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/guide-evidence.md` (both ids are on review-2.md:1) and re-add the lines it shows.
   - Do not rebuild from the drafts folder. Its section.md:17 and section.md:57 still hold the wrong line range and the wrong advocate claim.
2. In the guide row at attempt-2.diff:741, replace the second cell with: "Lines 466-488, `## Agent Delegation`. It names `debate-orchestrator`, `merge-executor` and the advocate agents. Lines 1034-1040 say which advocates a debate has: one per input file in compare mode, where `--agents` is optional, and one per `--agents` spec in generate mode." Say "a debate has", not "each run has", because the skill skips the debate when the variants are nearly identical (SKILL.md:947-950).
3. In the guide row at attempt-2.diff:739, replace "The skill delegates to agents by name and names each ref where a step needs it" with "The skill delegates to agents by name, and each of its five steps names its template in a ref". Keep the section links. The old wording contradicts the rows at attempt-2.diff:746-747, and the first review noted it (review-1.md:8). SKILL.md:122, 207, 271, 308 and 327 support the new wording.
4. Search section 10 for `advocate`, `--agents`, `each ref`, `only` and `every`. Check each hit against its source file and fix all places that share a wrong claim together. Keep each table row on one physical line so guide line numbers do not move. Then freeze the guide text.
5. Update the ledger to match the frozen text.
   - Delete R14.66 and R14.67. R14.134 already covers the rewritten intro. Do not renumber the other rows.
   - Requote R14.98 so it includes "and the advocate agents".
   - Requote R14.94 with the sentence from step 3, and add SKILL.md:122, 207, 271, 308 and 327 to its evidence.
   - Add R14.136, class D, quoting the "Lines 1034-1040 say which advocates a debate has" sentence, with evidence SKILL.md:1034-1040.
   - In R14.112, delete everything from "; the file is named by" to the end of the evidence cell. The grep over the two files already proves the quote.
6. Run a throwaway script from a new folder under /tmp; do not add it to the repository. For each `| R14.` row:
   - take the quote cell, strip the outer quotation marks and split it at " ... ";
   - reduce Markdown links in section 10 to their link text;
   - require every piece to occur in section 10.

   Run it on the restored ledger before step 5 as a control. It must report R14.66 and R14.67. After step 5 it must report nothing.
7. Rerun every command quoted in an R14 evidence cell that claims "prints nothing", "prints only" or an exact list of lines. The cell may state only what that command printed over the files it names. Remove any wider claim.
8. Set the verifier cell of every R14 row to pending. Give one new reader, who wrote none of this, the frozen section and all R14 rows. For each row the reader checks three things:
   - the quote is in the section;
   - the cited lines support it;
   - nothing else in the evidence cell is false.

   The reader then goes through section 10 sentence by sentence and lists every checkable claim that has no row. Save the result as a new file, artifacts/readers/T14-reader-6.md. Do not reuse a verdict from an older reader file.
9. For each mismatch or missing row, fix every place the reader names, not just the first. Rerun the step 6 script, then have the reader re-read every row whose quote or evidence changed and every row about the same claim. Write verdicts into the ledger only after the last text edit.
10. Run `uv run pytest tests/docs/test_post_release_docs.py -k test_guide_ -q` and the two pinned tests. The one expected failure is `test_guide_examples_are_labelled`, with hits under Appendices A to C only. Leave those for Task 15. I had read-only tools, so I ran none of these commands.
