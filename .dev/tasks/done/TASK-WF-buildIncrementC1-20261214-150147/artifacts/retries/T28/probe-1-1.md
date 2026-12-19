051c9c48b729504ca7188be5b6cd598dd13d570a
# family probe for review r1-1 (Task 28)

## family unrecorded-deviation (F1.1)
defect form: a place where the command file or its test departs from DESIGN section 3 (or from the iteration-plan command and test model) and artifacts/deviations.md holds no line for it.
search command: for each phrase of DESIGN section 3 (design-spec.md lines 128 to 166) count it with `grep -F -c` in that range and in src/superclaude/commands/iteration-clickup.md; a phrase with design count 1 or more and command count 0 is a dropped or reworded text. Then `grep -n 'Task 28' artifacts/deviations.md`.
before-output (phrase | design count | command count):
  even one that holds valid approvals | 1 | 0
  The only form that writes to ClickUp | 1 | 0
  recorded first (S5) | 1 | 0
  (section  | 4 | 0
  writer.lock | 2 | 0
  iterations.jsonl | 2 | 0
  facts.json | 2 | 0
  new preview generation | 1 | 0
  byte-identical | 1 | 0
  another agent's message | 1 | 0
  files are written stub first | 1 | 0
  with the person's quoted words | 1 | 0
  approval lines" | 1 | 0
  by a channel of section 10 | 1 | 0
  grep -n 'Task 28' deviations.md: no line
coupled sites (command line numbers; deviations.md has no Task 28 line for any of them):
  1. command line 35, the --plan-run row: drops "(section 6)", "even one that holds valid approvals", "by a channel of section 10", and "S0 records it in iterations.jsonl under writer.lock, with the quoted words, before it computes the key"; "It reads/It never" become "Reads/Never". Unrecorded.
  2. command line 36, the --resume row: drops "an approval line or a ruling given in the same message is recorded first (S5). The only form that writes to ClickUp" and says it writes nothing to ClickUp in this version; condenses --refresh (drops "new codes for each bound file that differs, section 10.4" and the byte-identical rule); --take-over names "the run's locks" for run.lock and writer.lock and "needs the person's quoted words" for "recorded in record.md with the person's quoted words". Unrecorded.
  3. command line 37, the --status row: identical to DESIGN. No departure.
  4. command lines 25 to 29, the usage code block: DESIGN section 3 has no code block; the block repeats the three forms, and writes the --previous alternative as `|--previous none` without spaces (the table keeps `\|`). Unrecorded.
  5. command line 39, the paragraph after the table: condensed from DESIGN line 149 (drops the facts.json path and SHA-256, the reason --config must name the first team file, the E-CLK-RUN-NOT-FOUND sentence, and "iterations.jsonl"). Unrecorded.
  6. command lines 15 and 17, the opening: three sentences plus the read only paragraph; DESIGN says two sentences (the Task 28 body asks for two plus one read only sentence); iteration-plan.md line 14 also has three. Unrecorded.
  7. command line 3, the description: DESIGN's sentence plus "; this version is read only and ends at the preview". Unrecorded.
  8. command line 21, Triggers: reworded from DESIGN ("An assignment, a file or another agent's message" becomes "A wake file, an assignment or a message from another session", as iteration-plan.md line 20 words it). Unrecorded.
  9. command line 43, Outputs: "files are written stub first" becomes "Every run file starts as a stub with all its headers"; "(section 5)" dropped; adds the return contract file and the exception after a usage stop and E-CLK-NOT-A-PERSON-SESSION (from DESIGN line 166). Unrecorded.
  10. command lines 76 to 80, STOP rules: DESIGN row says "the usage stops below print the usage block and stop, with no write and no result block"; the command lists the worker stop, one usage bullet that holds every usage stop of DESIGN line 151, and E-CLK-RUN-NOT-FOUND (named by DESIGN line 149, as the Task 28 body asks). Unrecorded.
  11. command lines 82 to 87, Related Commands: the Difference column is reworded from DESIGN's parentheses (follows the iteration-plan layout). Unrecorded.
  12. tests/commands/test_iteration_clickup_command.py: departs from the iteration-plan test model in four ways. It does not assert "--unattended" absent from the whole text (the STOP rules must name it), so check_removed_flag looks at the Usage section and the STOP rules; _break_stop_rules breaks a copy inside the STOP rules section only (E-CLK-NOT-A-PERSON-SESSION also stands in Outputs); the flags table first column is compared form by form (_table_forms); it asserts the frontmatter values, the title and the Outputs exception. Unrecorded.
  no departure: the Activation text (equals DESIGN line 136), the Boundaries bullets (equal the skill's, checked by the test), the argument-hint (plain `|`, as the Task 28 body gives it; DESIGN's `\|` is table escaping).
