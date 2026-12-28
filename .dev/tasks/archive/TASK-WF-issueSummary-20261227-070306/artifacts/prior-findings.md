review: 3 of 4

Verdict: FAIL. All four prior blockers resolved; one new blocker, one medium.

- F9 Blocking (Safety): Task 1 drops every heredoc body, but with an unquoted marker (`<<EOF`) Bash runs `$(...)` and backticks inside the body, so a foreign orca or gh issue command there passes. Anchor: "Reading a Bash command: drop heredoc bodies, then tokenize with `shlex`". Fix: drop the body only when the marker is quoted; for an unquoted marker judge the substitutions inside it; test one refusal of each kind.
- F10 Medium: no acceptance check covers `gh issue new`, `--field` or `--raw-field`.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"prior": "F4", "status": "resolved"}
{"id": "F9", "severity": "MAJOR", "blocking": true, "category": "safety", "anchor": "Reading a Bash command: drop heredoc bodies, then tokenize with `shlex`", "claim": "A foreign command inside a substitution in an unquoted heredoc body passes the guard."}
{"id": "F10", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "they allow a foreign `gh issue view` and an own comment.", "claim": "No acceptance check covers gh issue new, --field or --raw-field."}
```
