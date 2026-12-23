pick: advice-4-a.md; runner-up: advice-4-b.md; reason: tie, -a
## Task 6: Rewrite section 2, the Quick Start
Acceptance criteria:
T6.AC1: Section 2 holds one block labelled command, one labelled skill and one labelled agent; the command ends with `## Activation` and `> Skill sc:hello-protocol`, the skill is named `sc:hello-protocol` in folder `sc-hello-protocol`, and the agent has `model: inherit`.
T6.AC2: `test_guide_installed_primitive_examples_use_installed_paths`, `test_guide_agent_examples_state_a_model`, `test_guide_backed_templates_invoke_their_skill`, `test_guide_example_frontmatter_parses`, `test_guide_skill_examples_use_the_repo_naming_form` and `test_guide_example_values_exist_in_real_commands` print no hit under the headings of section 2 (they read labelled blocks only); the two pinned tests still pass.
T6.AC3: The ledger holds a row for each checkable statement of section 2 and the corrections table names the hello-example and minimal-agent fixes with the old and new text.
T6.AC4: A reader who did not write this section has re-read its ledger rows and recorded OK or a mismatch note for each row before the next task starts.
Steps:
1. Restore the section 2 hunk from attempt-3.diff:5-239 with one change. At attempt-3.diff:117, replace "a few skills differ, and section 5.1 names them." with "a few skills differ." Add no pointer to section 1.2, 1.3 or 5.1, because none of them names all six today. Task 9 can add a link once section 5.1 lists them.
2. Rebuild the T6 ledger rows R06.01 to R06.44 from drafts/T6/ledger-rows-a3.md:1-44, with the verifier cells left as pending-T6.
   - R06.43: quote "a few skills differ". Its evidence is the six `name:` lines at line 2 of confidence-check, ccsession-tag, sc-bare-review, sc-crash-recovery, sc-recommend and sc-spec-panel-stoprule-protocol under src/superclaude/skills/. Remove the task 9 promise.
   - R06.42: give as evidence that 31 of 37 skills match both the name and the folder form. Count each against its own folder's SKILL.md:2.
   - R06.45: add a row for attempt-3.diff:180, class C, citing the sub-agents page quote from ledger-rows-a3.md:26.
3. Add corrections rows 6 to 12 from drafts/T6/corrections-rows-a3.md:1-7 unchanged. The reader accepted them as C6 to C12 (readers/T6-reader-2.md:45-51).
4. Run `uv run pytest tests/docs/test_post_release_docs.py -k test_guide_` and the two pinned tests. Confirm that no hit falls under the `## 2.` to `### 2.4` headings, and record the output in the run log.
5. Freeze the guide, the T6 rows and the corrections rows.
6. Start a new reader that did not write or fix section 2. It checks R06.01 to R06.45 and C6 to C12 against the final text and the cited files, and writes one line per id (OK or a mismatch note, plus any UNROWED lines) to readers/T6-reader-3.md. Keep the old reader files.
7. If T6-reader-3.md holds any MISMATCH or UNROWED line, fix the guide text or the row and repeat steps 4 to 6 with a new reader file. Never send a MISMATCH to review.
8. Copy each verdict into its row as `reader-T6: <line>`. Before review, use Grep to check that the ledger holds no `pending-T6` and no `MISMATCH`, and that each id from R06.01 to R06.45 and C6 to C12 appears once in the last reader file.
differs-by: this attempt changes the guide sentence itself. It cuts the cross-reference and keeps only "a few skills differ", backed by the six real SKILL.md files. Every earlier attempt kept the attempt-2 wording word for word and tried to settle the pointer through the reader or the ledger.
