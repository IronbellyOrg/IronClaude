b997f462511a8f339ad1d8a5b049d134bc6a9129
family=scan-blind-spot: a text scan that pairs backticks wrongly after a longer span.
search: grep -rn -F "````" src/superclaude/skills/sc-pr-submit-protocol
before: refs/thread-reply.md holds one.
coupled: _commands pairs backticks line by line, so only that line is affected there.
