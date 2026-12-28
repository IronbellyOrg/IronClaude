65b0b62517164331ad305d3eeb5f9c5a134800f1
family=repo-sentence-scan
command: grep -n -E "_STARTS_WITH_LINES =|_SENTENCE =" -A2 tests/pr_submit/test_static_grep.py
family=printed-command-variable
command: grep -rn -E "If the PR head \(|commits/<base_sha>" src/superclaude/skills/sc-pr-submit-protocol/refs
family=worktree-excuse
command: grep -n -E "_FOLDER_SENTENCE|names.add\(\"WT\"\)" tests/pr_submit/test_static_grep.py
