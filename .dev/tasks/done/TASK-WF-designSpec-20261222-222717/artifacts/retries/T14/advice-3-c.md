model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T14.AC1 | Not missed: the reviewer marked it met at `.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/retries/T14/review-2.md:4`. The blocker is one false clause inside an Example 3 table row, `.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/retries/T14/attempt-2.diff:741`. The clause follows the skill's short summary at `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:487`. The full rule at `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1035` gives compare mode one advocate per input file, with `--agents` optional. | Rewrite that cell from the full rule, lines 1034-1040 of the skill (step 2). |
| T14.AC2 | Not missed: marked met at `.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/retries/T14/review-2.md:5`. The one failing guide test names only Appendices A to C, at `.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/retries/T14/extras-2.log:18-20`. Those belong to Task 15. | Add no fenced block and no new path. Rerun the tests after the last text edit (step 7). |
| T14.AC3 | Not missed: marked met at `.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/retries/T14/review-2.md:6`. The row was drafted at `.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/drafts/T14/corrections-rows.md:1`. | Restore the seven correction rows, numbers 91 to 97, unchanged (step 1). |
| T14.AC4 | Marked met at `.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/retries/T14/review-2.md:7`, but three OK marks were wrong. (a) The table's advocate clause never had its own ledger row: the quote at `.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/drafts/T14/ledger-rows.md:98` stops just before it. The only advocate row, `.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/drafts/T14/ledger-rows.md:67`, quotes the Example 3 introduction and cites only the skill's summary. (b) That introduction, `.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/drafts/T14/section.md:42`, was replaced at `.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/retries/T14/attempt-2.diff:362`. Its two rows kept their old quotes and OK marks (`.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/retries/T14/review-2.md:9`). (c) R14.112 carried an extra claim about which files name the ref. The draft wording, "refs and tests only" (`.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/drafts/T14/ledger-rows.md:112`), and the later "tests only" are both disproved by `docs/developer-guide/agent-dispositions.md:28`. | Give the advocate clause its own row, remove the stale quotes and the extra claim, then check from the text to the ledger as well as from the ledger to the text (steps 3 to 6). |

differs-by: The final check starts from the section text. Every sentence and table cell of the frozen section 10 must map to a ledger row that quotes the whole claim, and a claim with no row counts as a failure. Earlier attempts started from the ledger rows and re-read only the changed ones, so a clause that no row quoted, or a quote whose text had gone, was not caught.

steps:
1. After the revert, restore the attempt 2 state of both files from one patch: `/home/coder/workspaces/worktrees/IronClaude/issue-1582/.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/review-diffs/T14-r2-1.diff`.
   - It holds the guide section, ledger rows R14.01 to R14.135, the correction rows and the run-log line. `attempt-2.diff` holds the guide only.
   - Do not rebuild from the `drafts/T14` folder, which still has wording that was fixed later.

2. Make two edits in the Example 3 table. Keep each table row on one physical line, then freeze the guide text.
   - **`## Agent Delegation` row, second column:** "Lines 466-488, `## Agent Delegation`. It names `debate-orchestrator`, `merge-executor` and the advocate agents. Lines 1034-1040 give the full rule for the advocates, which are created during the run for the debate: from the `--agents` specs in generate mode, and one per input file in compare mode, where `--agents` is optional."
   - Do not write "for each run". The skill skips the debate when the variants are nearly identical (`src/superclaude/skills/sc-adversarial-protocol/SKILL.md:947-950`).
   - **`## 5-Step Adversarial Protocol` row, third column:** start it with "The skill delegates to agents by name, and each of the five steps names its template in a ref", and keep both section links.
   - The old wording, "names each ref where a step needs it" (`.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/retries/T14/attempt-2.diff:739`), contradicts the two rows at `.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/retries/T14/attempt-2.diff:746-747`. The reviewer did not list this as a blocker, but it is a false sentence in the section being rewritten.

3. Update the ledger rows to match. Do not renumber the others.
   - **R14.66:** delete it. R14.134 already covers the new introduction.
   - **R14.67:** quote the new clause from "Lines 1034-1040 give the full rule" to "`--agents` is optional". Use class D and result FIXED. Cite `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1035` and `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1039`.
   - **R14.98:** extend the quote to include "and the advocate agents".
   - **R14.94:** quote the new sentence. Cite lines 122, 127, 207, 271, 308, 313 and 327 of `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`.
   - **R14.112:** end the evidence cell after "prints nothing (2026-12-22)". Do not replace the deleted clause with another list of files.
   - **All R14 rows:** set the verifier cell back to `pending-T14`.

4. Check ledger to text with a throwaway script in a new folder under `/tmp`, run with `uv run python`. For each R14 row, require its quote to occur in section 10.
   - Before comparing, reduce Markdown links to their link text, ignore letter case, and treat " ... " as a gap between parts that appear in order.
   - Run it once on the restored ledger, before step 3, as a control. It must report R14.66 and R14.67.
   - After step 3 it must report nothing.

5. Check text to ledger. Have one new reader, who wrote none of this, list every sentence of section 10 outside the tables and every claim in the second and third columns, each with the R14 row that covers it.
   - A clause that no quote reaches gets a new row, numbered from R14.136.
   - A claim about how a command or skill behaves must cite the detailed rule where one exists, not only a summary heading.

6. The same reader then opens the evidence of every R14 row and records OK or MISMATCH.
   - A false extra clause in the evidence cell is a MISMATCH even when the quoted claim is true.
   - A statement that something is absent may cover only the files named in its command.
   - Save the result as a new file, `T14-reader-6.md`, in the `artifacts/readers` folder.
   - If the guide text changes, repeat steps 4 to 6 in full. If only a ledger row changes, rerun step 4 and have the reader re-read that row and every row about the same subject.
   - Fill in the verifier cells only after the last edit.

7. Run `uv run pytest tests/docs/test_post_release_docs.py -k test_guide_ -q` and the two pinned tests. The only expected failure is `test_guide_examples_are_labelled`, with hits under Appendices A to C. Leave those for Task 15. Update the Task 14 run-log line with the test result, the empty result of step 4 and the name of the reader file.

Not checked: I had read-only tools, so I ran no test and did not apply the patch. I confirmed only by search that the patch contains the ledger rows, the run-log line and the guide change. The main risk is an edit made after step 6 without repeating the checks, which is how the stale rows arose.
