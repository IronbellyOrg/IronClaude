f23ccfb96779b993928c89b615d08d5b6774e94f
family=repair-failure-detail
defect form: the skill states which failure details quote the draft, and is wrong for some codes
search: grep -n -E 'detail|fixmap_invalid|unexpected_text' src/superclaude/skills/sc-handoff-protocol/SKILL.md
before (tree dc6eaca3):
74: add its detail only for missing_heading, section_over_budget, over_lines, over_chars and critical_missing
after:
after: 74:- `retry_same` or `retry_next_model <agent>`: call that agent with attempt n+1 and the same paths. Add the `code` of each entry of `failures`; add its `detail` only for `missing_heading`, `section_
family=publish-no-line
defect form: a failure with no result line has no allowed next step
search: grep -n -E 'abort' src/superclaude/skills/sc-handoff-protocol/SKILL.md
before (tree dc6eaca3):
109: Never use --abort for this step
after:
after: 23:- The arguments are one session log path and at most `--output <file>`. For anything else, run `superclaude review handoff publish --abort --code 2 --reason internal_usage`, print its line and stop
after: 109:It prints the result line and exits non-zero on a failure; both are the normal end. If it prints no line starting `handoff:` (it was interrupted), run the same command once more, not `--abort`: th
after: 134:| any other verb failure | A verb exits non-zero and prints no `handoff:` line | `superclaude review handoff publish --abort --run <run_dir> --code 2 --reason internal_usage` (without `--run` when
