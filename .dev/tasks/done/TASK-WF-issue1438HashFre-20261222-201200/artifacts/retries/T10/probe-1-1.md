9ebdffe5e8a948995d1cc788077ecdf04578dcb8

## family: claude-token-cause

- Defect form: a sentence says the Claude prompt is recorded only as cache writing, while many calls record part of it as cache read.
- Search: grep -n -E 'cache creation|cache writ|as 2 tokens|counts as 2' on gold-summary.md, h1-summary.md, h2-summary.md, tests/review/grader_eval/comparison.md
- Before: gold-summary.md:24, h1-summary.md:23, h2-summary.md:91, comparison.md:52, comparison.md:99, comparison.md:109
- Coupled sites: comparison.md:52 (column name), comparison.md:99, comparison.md:109.
- Check behind the fix: over all Claude calls of study 2 the recorded input is 2 tokens; Opus 15 of 30, Sonnet 16 of 30 and Haiku 43 of 60 calls also record cache read.
after:
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/gold-summary.md:24:Token figures are the frozen measure (input plus output tokens as the runner recorded them). For the Claude models the recorded input is 2 tokens a call, because the prompt 
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/h1-summary.md:23:Token figures are the frozen measure (input plus output tokens as the runner recorded them). For the Claude models the recorded input is 2 tokens a call, because the prompt is
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/h2-summary.md:91:Token figures are the frozen measure (input plus output tokens as the runner recorded them). For the Claude models the recorded input is 2 tokens a call, because the prompt is
tests/review/grader_eval/comparison.md:109:- The frozen token count reads input and output tokens only. For Claude models almost the whole prompt is recorded as cache writing or cache reading, so their input counts as 2. The "cached input counted" column is an
