6aa74226d56bc85cf00c94759b094bcdf218dab8
family=scan-sc-exception
defect: a command line starting /sc: is not excused inside a fenced block
command: grep -rn -E "^/sc:" src/superclaude/skills/sc-pr-submit-protocol src/superclaude/commands/pr-submit.md
coupled: tests/pr_submit/test_static_grep.py _commands, both the fenced and the span branch

family=stale-read-reference
defect: prose counts the reads of a block that now has more of them
command: grep -rn -E "first read|second read" src/superclaude/skills/sc-pr-submit-protocol
coupled: src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md step 10(d)
after: the fenced branch now skips /sc: lines; the probe hits are those lines
after: no hit for either phrase
