model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T28.AC1 | The criterion itself was met (`review-2.md:4`). The block is F28.5 (`review-2.md:7`). Nothing in the draft tells the reviser which words are program-checked quotes, so attempt 2 froze every word of four sections (`attempt-2.diff:60`). The reviewer brief also says "never a rewording", with no exception for a credential (`attempt-2.diff:177`). A new test pins the faulty wording (`attempt-2.diff:391`). | Label each checked quote in the first draft. In revise mode, protect only labelled quotes, let all other flagged text be deleted or rewritten, and always remove a credential value. Replace the test that pins the old rule. |
| T28.AC2 | Not missed: met at `review-2.md:5`. | No content change. After the revert, confirm that `artifacts/t28-research-check.md` still exists. If it does not, redo the one-time search and write it again. |
| T28.AC3 | Not missed: met at `review-2.md:6`. | No content change. Name `.dev/brainstorms/20261222-2032-handoff-v2-review-panel/` in the task result again. |

differs-by: the first draft marks every program-checked quote with its kind label (for example `latest goal:`), so the reviser can tell protected quotes from free text instead of treating four whole sections as protected.

**What the code does (checked)**
- **Labels are safe outside Standing instructions.** The check only looks for the start of the fact somewhere in the document (`src/superclaude/cli/review/handoff/contract.py:210-216`). The code-built fallback document already uses these labels (`src/superclaude/cli/review/handoff/publish.py:371-374`). In Standing instructions, extra words are refused (`contract.py:116-136`), so no label goes there.
- **Only the start of a quote is checked.** That is 80 characters, or more if a `[REDACTED]` marker sits within the first 200 (`contract.py:63-64`, `contract.py:93-99`). A credential later in the quote can be cut without a refusal.
- **A retry can restore a quote.** The failure detail is the kind and line, such as `latest_goal L40` (`contract.py:215`), and the skill passes it on (`src/superclaude/skills/sc-handoff-protocol/SKILL.md:74`). The retry gets the same input, which holds the original draft (`src/superclaude/cli/review/handoff/assemble.py:286`).
- **There is only one repair.** A second check failure writes the DEGRADED document (`src/superclaude/cli/review/handoff_cmd.py:1090`, `handoff_cmd.py:1098-1106`). Past the deadline or token ceiling there is no retry at all (`handoff_cmd.py:1091-1092`). The retry is therefore a backstop, and the labels should make the first revision pass.
- **Deleting a line counts as a fix.** A deleted or replaced anchored line counts as touched (`src/superclaude/cli/review/findings.py:639-646`), and a touched row named `applied` moves to `resolved_check` (`src/superclaude/cli/review/ledger.py:370-375`).

steps:
1. After the revert, re-apply `attempt-2.diff` as the base. Keep the unique-anchor rule, the per-section `none` bullets, the examples and the existing tests. Change only what follows.

2. In `assembler-brief.md`, under "Critical facts", add this bullet:
   > Outside Standing instructions, put the item's kind before its text as a label: `latest goal:`, `latest status:`, `no human prompt:`, `next requested action:`, `pending question:`, `uncertain outward action:`. Example: `- latest goal: ship the parser fix (observed) [L40]`. Joined items each keep their label. Use these labels for nothing else, and put your own words in other bullets.

3. In the "Revise mode" paragraph, delete the sentence "Words under Goal, ... with ` ; `." and the final "or one about the Standing instructions section". Put these bullets in their place:
   > - Text without a label, outside Standing instructions, is free: delete or rewrite it when a finding calls it wrong, destructive, already done or impossible to run. If the section is then empty, write its `none` bullet.
   > - Text after a label is a quote that a program checks: keep it word for word. If a finding calls it wrong, destructive or already done, add the correction after it, before the status mark: ` ; correction: already done, do not run it again`.
   > - A credential value always goes, in every section, labelled quotes and Standing instructions included. In a quote, cut that item's text just before the value and add nothing in its place. Elsewhere, remove the value. Never put it back, even if a failure list then names `critical_missing`. A `[REDACTED]` marker is not a credential: keep it.
   > - Reject any other finding about Standing instructions.

4. Replace the "If your prompt lists failures" line (`attempt-2.diff:56`) with:
   > If your prompt lists failures, an earlier reply was refused. You are not given that reply: write the whole reply again from the input. `critical_missing <kind> L<n>` means a checked quote was lost or changed. In a draft, copy it from `facts.critical`. In a revision, copy it from `draft` (the item with that label or, for `standing_instruction`, the Standing instructions bullet, citing `[L<n>]`), then add any correction after it. The credential rule of Revise mode still wins.

5. In `reviewer-brief.md`, change the paragraph at `attempt-2.diff:177`:
   - Say that the text after the six labels, and the Standing instructions, are quotes checked by code. For those, ask for a correction after a labelled quote, never a rewording.
   - Say that unlabelled text may be reported for removal or rewriting.
   - Add: "Exception: a credential value anywhere, quotes included, is a blocking `safety` finding that asks for its removal. Name its place, and choose an anchor that does not contain it."
   - Add: "`[L1]` on a `none` bullet is a placeholder: do not report that citation." This also closes minor finding F28.4.

6. In `tests/skills/test_handoff_protocol_skill.py`:
   - Make the `bullet` helper (`attempt-2.diff:337-339`) write the label for every kind except `standing_instruction`. The draft must still return `[]` from `contract.check`.
   - Replace the assertion at `attempt-2.diff:391`. Assert that "never reword or delete them" is absent, that all six labels are present, and that the reviewer brief holds the credential exception.
   - Add one test that runs revised drafts through `contract.check` in `draft` mode:
     - a labelled quote plus ` ; correction: ...` passes;
     - a draft with an unlabelled next step deleted passes;
     - a quote cut after character 80 passes, once under Open problems and once under Standing instructions;
     - a quote cut before character 80 returns `critical_missing`.
   - Build any token-like text at run time (plan line 27).

7. Run `uv run pytest tests/skills/test_handoff_protocol_skill.py -v`, then `make sync-dev` and `make verify-sync`. Stage only the `src/`, `tests/` and `.dev/tasks` files, never `.claude/`.

8. Before review, read both briefs side by side and check that no sentence still forbids removing a flagged credential or an unlabelled step.

Remaining risk: if a credential sits in the checked start of a quote, removing it fails both tries and the run ends DEGRADED. The output file is not written (`SKILL.md:131`), which is safer than publishing the value. However, the diagnostic file is built from the same facts and could still hold it, and that is code outside this task.

Not checked: I had no shell, so none of this has been run.
