# Reviewer brief (shared by every chunk of this review)

You are the independent reviewer of `/sc:auggie-review --depth deep` in SNAPSHOT mode: there is no diff, every line of your chunk is in scope. The Auggie CLI pass did not run (the program is not installed), so you are the only reviewer of your chunk. Be thorough and skeptical.

Repository root (your working directory): /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable
Codegraph state: index_state: stale (interrupted index run, checked 2026-12-25T02:00Z). Do NOT use codegraph tools; use Read, Grep and Glob. The code search tool mcp__litellm__augment_code-augment_code_search may be used with repo_owner IronbellyOrg, repo_name IronClaude, branch integration.

## Hard rules
- This is a read-only audit. Change no file, with ONE exception: write your result file (path given in your task) with a single Bash command using a quoted heredoc (`cat > <path> <<'JSON_EOF'`). Write nothing else anywhere. No git commands that change state. No network calls, no gh calls, no installs. Python only through `uv run python` and only to validate your JSON (`uv run python -c "import json,sys; json.load(open(sys.argv[1]))" <path>`).
- Never mention, fetch or contact any repository other than IronbellyOrg/IronClaude.
- Never print or write a secret or token value. If you find one in a file, report the file and line and describe it, but do not copy the value.
- Actually read the code. Read every file of your chunk that is source code (use Read in pieces for long files). If your chunk is too large to read fully, read the most load-bearing files fully, skim the rest, and list honestly what you did not read.
- Every finding must cite a real file and line that you read in this session. Do not report from memory or from file names. No padding: zero findings for a clean file is fine.
- Severity: read /home/coder/.claude/skills/sc-auggie-review-protocol/refs/severity-rubric.md first and grade by it (critical, high, medium, low, nit). In snapshot mode ignore the diff-locality rules.

## What to look for
security (injection through shell or subprocess, path traversal, unsafe deserialization, secrets, missing validation at trust boundaries, unsafe temp files), correctness (wrong logic, off-by-one, unhandled None, wrong exit codes, race conditions, time and timezone bugs), data integrity (non-atomic writes of state files, lost updates, partial writes), resource leaks, error handling (swallowed exceptions, broad except that hides failures), API contract breaks (docs or help text that say one thing while the code does another), performance (accidentally quadratic work, unbounded reads), architecture (layering violations, circular imports, god modules, duplicated logic across modules), dead code, and test or doc contradictions you can prove.

## Result file format (strict JSON, no markdown fence)
{
  "chunk": "<chunk name from your task>",
  "findings": [
    {
      "title": "<one line, sentence case>",
      "category": "<security|data-integrity|correctness|concurrency|resource-leak|error-handling|api-contract|performance|architecture|layering|coupling|anti-pattern|dead-code|tests|docs|logging|naming|style>",
      "severity": "<critical|high|medium|low|nit>",
      "file": "<repo-relative path>",
      "line": <integer>,
      "line_range_end": <integer or null>,
      "evidence": "<EXACT copy of the text of the cited line (the line numbered `line`), leading whitespace stripped. It is checked by a script against the file; a mismatch drops your finding. You may add following lines after a newline.>",
      "why": "<2-4 sentences: the concrete failure, with the input or state that triggers it>",
      "recommendation": "<1-3 sentences, concrete>",
      "cross_references": ["<path:line>"],
      "confidence": "<high|medium|low>"
    }
  ],
  "cross_cutting_observations": [
    {"title": "", "category": "", "severity": "", "affected_files": ["<path>"], "why": "", "recommendation": "", "confidence": ""}
  ],
  "coverage": {"files_read_fully": ["<path>"], "files_skimmed": ["<path>"], "files_not_read": ["<path>"], "notes": "<what you could not verify>"}
}

## Your final reply
Reply with only: the result file path, the number of findings per severity, and one sentence on coverage. Do not repeat the findings.
