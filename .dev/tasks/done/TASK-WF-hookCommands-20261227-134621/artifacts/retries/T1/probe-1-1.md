83ce48ba58114faf07a9e17b0467d01c69280320
family=fence-length
form: a shell block opened with more than three backticks is not read
search: grep -rnE '^[[:space:]]*````+(bash|sh|shell)' docs src/superclaude
before: docs/testing/v6.4.0/user/D14-review-cli.md:255, docs/testing/v6.4.0/user/D14-review-cli.md:298
coupled: .dev/eval-workspaces/exp-proof-checks/hook_replay/commands.py:17 (FENCE), :40 (block loop)
after: the same two lines (documents unchanged); the test reads a four-backtick block
