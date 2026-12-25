model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T28.AC1 | The review marked it met (`review-2.md:4`). The attempt failed on the revise rule beside it (`review-2.md:7`). Attempt 2 banned rewording or deleting anything in four sections (`attempt-2.diff:60`), and a test pinned that ban (`attempt-2.diff:391`). The reviewer brief had the same gap: it never lets a reviewer ask to take a credential out of a quote (`attempt-2.diff:177`). | Rewrite the Revise mode and repair text, adjust the matching reviewer sentence, and replace the pinned test. Keep the rest of attempt 2. |
| T28.AC2 | Not missed: met at `review-2.md:5`. | None. Confirm `artifacts/t28-research-check.md` survived the revert; if not, redo the search and write it again. |
| T28.AC3 | Not missed: met at `review-2.md:6`. | None. Name the brainstorm folder in the task result again. |

differs-by: what the finding says decides whether flagged text goes, not the section it sits in. Removal is the default, and the `critical_missing` retry protects the checked quotes instead of a blanket ban.

**What the code does (paths under `src/superclaude/`)**
- **The reviser cannot know the checked quotes on its first try.** The input has only ids, findings, draft and instruction (`cli/review/handoff/assemble.py:280-288`).
- **The retry can tell it.** A refused draft gets `retry_same` (`cli/review/handoff_cmd.py:1090`). The failure detail is the fact's kind and log line, for example `next_requested_action L40` (`cli/review/handoff/contract.py:211-216`). The skill passes that detail on (`skills/sc-handoff-protocol/SKILL.md:74`).
- **There is only one repair.** A second failed check ends the run DEGRADED (`cli/review/handoff_cmd.py:1040`, `:1090`, `:1098-1106`), and the output path is not written (`SKILL.md:131`). A passed deadline also skips the retry (`cli/review/handoff_cmd.py:1091-1092`).
- **Removal often passes at once.** The check looks for the quote anywhere in the document (`contract.py:210-213`). When the person's message came last, the goal and the next requested action are the same text (`cli/review/handoff/facts.py:448-461`), so the copy under Goal is enough.
- **A credential can usually be cut without a retry.** Only the first 80 characters are checked, or more if a `[REDACTED]` marker sits in the first 200 (`contract.py:93-99`). Ending the quote just before the value passes when the value comes later than that. The standing instructions check also accepts a shortened quote (`contract.py:116-136`).

steps:
1. After the revert, reapply `attempt-2.diff`, then make only the edits below. This keeps the F28.1 fix: the unique anchor rule (`attempt-2.diff:190`) and the differing `none` bullets (`attempt-2.diff:39`).

2. In `refs/assembler-brief.md`, replace the paragraph at `attempt-2.diff:60` with these bullets:
   - The input holds `ids`, `findings` and `draft`, and no facts list. Make only the changes the findings ask for and copy every other line unchanged.
   - Missing item: keep attempt 2's placement sentence as it is.
   - Text a finding calls destructive or already done: remove it, or rewrite it so it no longer asks for that action, in any section except Standing instructions. Only if the claim says it is a checked quote and asks for an addition, keep it and add the correction directly after it with ` ; `. A section left empty gets its `none` bullet.
   - A credential value, in any section, Standing instructions included: end that text just before the value, then the status mark and citation. A program checks the first 80 characters of a quote, so a later cut passes.
   - Any other wrong text under Goal, Next steps, Pending question or Open problems may be a checked quote: leave its words and add the correction after it with ` ; `. In the other sections, rewrite it.
   - Cite only lines that the draft or a finding's `claim` names. Reject a finding you cannot fix from the input, or one about Standing instructions that is not about a credential value.

3. In the same file, replace the repair sentence at `attempt-2.diff:56` (this also settles minor F28.3):
   - "If your prompt lists failures, an earlier reply was refused. You are not given that reply: do the whole task again and avoid those failures."
   - "In revise mode, `critical_missing` names a checked quote that was removed, by kind and log line, for example `next_requested_action L40`. Keep that quote from `draft` (it cites `[L40]`) and add the correction directly after it, for example ` ; already done, do not run it again`."
   - "This is the last try. Never put a credential value back, even if the reply is then refused."

4. In `refs/reviewer-brief.md`, edit the paragraph at `attempt-2.diff:177`:
   - Keep "ask for an addition after them, never a rewording", and tell the reviewer to say in the claim that the text is a checked quote.
   - Add: "A credential value is the exception: ask to take it out, wherever it stands, standing instructions included."
   - Add: "A destructive or already done step that is not such a quote: ask to remove it."
   - Add for minor F28.4: "`[L1]` on a `none` bullet is a placeholder: do not report it."

5. In `tests/skills/test_handoff_protocol_skill.py`, keep the anchor and `none` bullet assertions of the last test (`attempt-2.diff:386-392`) and drop `"never reword or delete them"`. Add one test that runs the revise rules through `contract.check(..., "draft")`, using nine sections filled with the `none` bullet:
   - A Next steps bullet that is not a critical fact is removed: no failures.
   - A `next_requested_action` fact at line 40 is removed: the only failure is `critical_missing` with detail `next_requested_action L40`.
   - The same quote is restored with ` ; already done, do not run it again`: no failures.
   - A `standing_instruction` and a `next_requested_action`, each with over 80 characters before a harmless word such as `VALUE`, are both cut just before that word: no failures.
   - The brief contains `critical_missing`, `next_requested_action L40`, `Never put a credential value back` and `f"first {contract.NEEDLE_CHARS} characters"`.

6. Run `uv run pytest tests/skills/test_handoff_protocol_skill.py -v`, `make lint`, `make sync-dev` and `make verify-sync`. Stage only the `src/`, `tests/` and `.dev/tasks` paths.

7. In the task result, name the brainstorm folder and state the two limits below.

**Limits to state**
- If a credential sits inside the checked first part of a quote, both tries are refused. The run ends DEGRADED and nothing is published, which is the safe outcome.
- Removing a checked quote uses up the only repair, so any other mistake in that retry also ends the run DEGRADED.

Skipped: adding the list of checked quotes to `build_revise_input`. It would remove the guesswork, but it changes code outside this task's files, so log it as a follow-up. I ran no tests; the test cases come from reading `contract.py`.
