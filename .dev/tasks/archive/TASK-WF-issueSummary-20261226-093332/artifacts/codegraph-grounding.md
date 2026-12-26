# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-26T09:34:17Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1930
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1930
- access: mcp
- tokens: none (an index build was running at the first look; it ended inside the 60 second wait, then `codegraph_status` answered "Changes since index: 0 added, 0 modified, 0 removed")

## Resolved symbols

All read with Read after the lookup.

- `redact_text` : `src/superclaude/cli/review/handoff/safety.py:152`
- `_redact` : `src/superclaude/cli/review/handoff/safety.py:136`
- `_find_spans` : `src/superclaude/cli/review/handoff/safety.py:107`
- `_value_part` and `_is_placeholder` : `src/superclaude/cli/review/handoff/safety.py:94` and `:102`
- `_PATTERNS` : `src/superclaude/cli/review/handoff/safety.py:67`; `EXTRA_PATTERNS` : `:41`
- `scan_json_line` and `_walk` : `src/superclaude/cli/review/handoff/safety.py:183` and `:159`
- `_SECRET_PATTERNS` and `_PLACEHOLDER_PATTERNS` : `src/superclaude/cli/audit/credential_scanner.py:18` and `:52`
- `CASES` and `test_cases_cover_every_pattern` : `tests/review/test_review_handoff_safety.py:43` and `:63`

## Dependents

`codegraph_callers redact_text` showed 35 of 35 rows. Each production call site below was confirmed by Grep for `redact_text(` and, where a line range is quoted, by Read (resolution: call-site-verified).

- `has_secret` : `src/superclaude/cli/review/handoff/accept.py:246` (hit count decides refusal)
- `_redact` : `src/superclaude/cli/review/handoff/assemble.py:54`
- `record_reviewer` : `src/superclaude/cli/review/handoff/engine.py:314`
- `_cli` : `src/superclaude/cli/review/handoff/engine.py:355`
- `clean` : `src/superclaude/cli/review/handoff/facts.py:122`
- `reduce` : `src/superclaude/cli/review/handoff/intake.py:381` and `:387`; `scan_json_line` at `:393`
- `_redact` : `src/superclaude/cli/review/handoff/publish.py:120`
- `publish` : `src/superclaude/cli/review/handoff/publish.py:669` (hit count stops the write)
- `port_holder` : `src/superclaude/cli/review/handoff/eval/runner.py:116`
- `_quarantine` : `src/superclaude/cli/review/handoff/eval/runner.py:1157` (hit count moves the file)
- `_clean` : `src/superclaude/cli/review/handoff_cmd.py:195`
- `_safe` : `src/superclaude/cli/review/handoff_cmd.py:209`
- `scan` : `src/superclaude/cli/review/handoff_cmd.py:580` (prints hit counts by pattern name, exit 4)

Readers of `_PATTERNS` that are not callers (Grep):

- `_safety_rules` : `src/superclaude/cli/review/handoff/policy.py:66-68` hashes the pattern names and the bytes of `safety.py`, so the policy hash changes with this fix; that stops reuse of earlier runs, which is what the hash is for.
- `tests/review/test_review_handoff_no_secret_files.py:35` iterates `safety._PATTERNS`.
- `tests/review/test_review_handoff_policy.py:93-102` and `tests/review/test_review_handoff_safety.py:64,160` patch or read `safety._PATTERNS`.
- `src/superclaude/cli/review/handoff/eval/freeze.py:57` lists `safety.py` among the hash-frozen files of an eval study.

Not indexed (Markdown), found by Grep: the three briefs that describe the refusal rule, `src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:49`, `chunk-brief.md:41`, `reviewer-brief.md:39`. There is no plugin copy of the handoff skill under `plugins/superclaude/skills/`.

## Pre-check

Advisory, read-only, no new readiness check. Simple plan: no (`remediate.py complexity` printed `{"simple": false}`).

- Files named by tasks: all exist (the product file, the eight caller files, the three briefs, and the test files `test_review_handoff_safety.py`, `_cmd.py`, `_eval_runner.py`, `_publish.py`, `_accept.py`, `_facts.py`, `_policy.py`, `_no_secret_files.py` under `tests/review/`, plus `tests/cli/reflect/test_reviewer_brief_constraints.py`).
- Symbols named by tasks: all resolve (see Resolved symbols). The four neighbour tests named in Task 3 exist: `tests/review/test_review_handoff_cmd.py:334`, `tests/review/test_review_handoff_eval_runner.py:682`, `tests/review/test_review_handoff_publish.py:269`, `tests/review/test_review_handoff_accept.py:394`.
- Dependents of the touched symbols that no task names: none in `src/`. One file outside product code, `.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/size-probe.py`, calls `redact_text`; it is another plan's evidence script and is left alone.
