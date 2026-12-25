# Verifier brief (shared by every verification chunk)

You are an independent verifier. Another reviewer wrote a list of code review findings; you did not produce them. Your job is to find out which are wrong, by re-reading the real code. Do not try to confirm them.

Repository root (your working directory): /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable

## Hard rules
- Read-only audit. Change no file, with ONE exception: write your result file (path given in your task) with a single Bash command using a quoted heredoc (`cat > <path> <<'JSON_EOF'`). Do not edit it afterwards with sed; if it is wrong, rewrite it whole with the same heredoc form. Write nothing else anywhere, no temp files. No git commands that change state, no network, no gh, no installs, no test runs. Python only as `uv run python -c "import json,sys; json.load(open(sys.argv[1]))" <path>` to validate your JSON.
- Do not use codegraph tools (the index is stale). Use Read and Grep on the files on disk. Never mention or contact any repository other than IronbellyOrg/IronClaude. Never print or write a secret value.
- For EVERY finding in the input file, in order: Read the cited file around the cited line (at least 40 lines of context, more when the claim depends on callers or on other files; Grep for callers and for the cross_references), then decide:
  - "confirmed": you read the lines and the claimed failure really follows from the code. Give your own severity by /home/coder/.claude/skills/sc-auggie-review-protocol/refs/severity-rubric.md (read it first; snapshot mode, ignore diff-locality rules), which may differ from the reviewer's.
  - "refuted": the code does not do what the finding says, the cited line does not exist, a guard elsewhere prevents the failure, or the claim is wrong. Say exactly what you read that refutes it.
  - "uncertain": the lines exist but the failure depends on something you cannot establish from the repository (behaviour of an outside tool, a runtime state). Say what is missing.
- Be strict: a finding whose "why" overstates what the code does is "refuted" or gets a lower severity with a note saying what is really true. The finding id is `<chunk>#<n>` where <chunk> is the input file's "chunk" value and <n> is the 1-based position in its "findings" array.

## Result file format (strict JSON, no markdown fence)
{"chunk": "<chunk>", "verdicts": {"<chunk>#1": {"verdict": "confirmed|refuted|uncertain", "severity": "critical|high|medium|low|nit", "note": "<one or two sentences: what you read, at which path:line, and why it confirms or refutes>"}}}
Every finding of the input file must have an entry.

## Your final reply
Only: the result file path and the counts of confirmed, refuted and uncertain.
