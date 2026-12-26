# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-26T09:34:17Z (the one readiness check of this run; this package is the rebuild of `TASK-WF-issueSummary-20261226-093332` inside the same run, and no product file changed since)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1930
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1930
- access: mcp
- tokens: none

## Resolved symbols

All read with Read after the lookup.

- `redact_text` : `src/superclaude/cli/review/handoff/safety.py:152`
- `_redact` : `src/superclaude/cli/review/handoff/safety.py:136`
- `_find_spans` : `src/superclaude/cli/review/handoff/safety.py:107`
- `_value_part` and `_is_placeholder` : `src/superclaude/cli/review/handoff/safety.py:94` and `:102`
- `_PATTERNS` : `src/superclaude/cli/review/handoff/safety.py:67`; `EXTRA_PATTERNS` : `:41`; `KEY_DENY_WORDS` : `:30`
- `scan_json_line` and `_walk` : `src/superclaude/cli/review/handoff/safety.py:183` and `:159`
- `_SECRET_PATTERNS` and `_PLACEHOLDER_PATTERNS` : `src/superclaude/cli/audit/credential_scanner.py:18` and `:52`
- `CASES` and `test_cases_cover_every_pattern` : `tests/review/test_review_handoff_safety.py:43` and `:63`
- `has_secret` : `src/superclaude/cli/review/handoff/accept.py:245`
- `_strings` and `_scan_text` : `src/superclaude/cli/review/handoff/eval/runner.py:284` and `:296`

## Dependents

`codegraph_callers redact_text` showed 35 of 35 rows. Each production call site below was confirmed by Grep for `redact_text(` and by Read where a line range is quoted (resolution: call-site-verified).

- `has_secret` : `src/superclaude/cli/review/handoff/accept.py:246` (a hit decides refusal); its caller, the reply check, passes the raw reply text: `src/superclaude/cli/review/handoff_cmd.py:1349-1350`
- `_redact` : `src/superclaude/cli/review/handoff/assemble.py:54`
- `record_reviewer` : `src/superclaude/cli/review/handoff/engine.py:314`
- `_cli` : `src/superclaude/cli/review/handoff/engine.py:355`
- `clean` : `src/superclaude/cli/review/handoff/facts.py:122`
- `reduce` : `src/superclaude/cli/review/handoff/intake.py:381` and `:387`; `scan_json_line` at `:393` (its only caller in `src/`, by Grep)
- `_redact` : `src/superclaude/cli/review/handoff/publish.py:120`
- `publish` : `src/superclaude/cli/review/handoff/publish.py:669` (a hit stops the write)
- `port_holder` : `src/superclaude/cli/review/handoff/eval/runner.py:116`
- `_quarantine` : `src/superclaude/cli/review/handoff/eval/runner.py:1157` (a hit moves the file); it reads a `.jsonl` file through `_scan_text`, `src/superclaude/cli/review/handoff/eval/runner.py:296-308`
- `_clean` : `src/superclaude/cli/review/handoff_cmd.py:195`
- `_safe` : `src/superclaude/cli/review/handoff_cmd.py:209`
- `scan` : `src/superclaude/cli/review/handoff_cmd.py:580` (prints hit counts by pattern name, exit 4)

Readers of `_PATTERNS` and `KEY_DENY_WORDS` that are not callers (Grep):

- `_safety_rules` : `src/superclaude/cli/review/handoff/policy.py:66-70` hashes the pattern names, the key word list and the bytes of `safety.py`.
- `tests/review/test_review_handoff_no_secret_files.py:35` runs every pattern of `safety._PATTERNS` over the raw text of the files matched by its `ROOTS` (lines 17-23).
- `tests/review/test_review_handoff_policy.py:93-102` and `tests/review/test_review_handoff_safety.py:64,160` patch or read `safety._PATTERNS`.
- `src/superclaude/cli/review/handoff/eval/freeze.py:38-57` lists `safety.py` and the handoff briefs among the hash-frozen files of an evaluation study. Grep over `src/` and `tests/` found no test that compares the tracked record `.dev/handoff-eval/studies/handoff-1402-20261224e/freeze.json` with the working files.

Not indexed (Markdown), found by Grep: the three briefs that describe the refusal rule, `src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:49`, `chunk-brief.md:41`, `reviewer-brief.md:39`. `tests/skills/test_handoff_protocol_skill.py:489-492` asserts that no handoff brief trips the secret scan. There is no plugin copy of the handoff skill under `plugins/superclaude/skills/`.

## Trial run

On 2026-12-26 the pattern text of Task 2, the `_value_part` change, the skip rule and the five added key words were loaded in memory by a scratch script outside the repository (no product file was changed) and run with random values. Observed:

- The six reported forms: value gone, `hits == {"secret_assignment": 1}` each. The same for a quoted name and value written with a backslash before each quote, as raw JSON text holds them.
- Variations (names `password`, `passwd`, `pwd`, `token`, `api-key`, `apikey`; prefixes none, `DB_`, `GITHUB_`; name bare or quoted; `=` or `:`; no space or one space; value bare, double-quoted or single-quoted; 12 characters holding a digit, 40 for a bare value after `:`): 0 misses out of 432 cases.
- 23 texts came back unchanged with no hits, among them the eight prose texts of the first plan, `token_count = 12345678`, `token == expected_value_1`, `- api token: (observed) [L5]`, `token: [REDACTED]`, `secret=[REDACTED]`, `token: "[REDACTED]"`, `{"api_key":"[REDACTED]"}` and the four placeholder texts.
- After a colon: 12 letters without a digit stayed; 13 characters holding a digit and 20 letters were removed.
- Source lines of the kind the new tests will hold, run through the guard test's own check: `{v}` templates, the placeholder texts, the unchanged texts and the long-line strings did not match; a line that joins `"password="` to a value with `+` and has another quote later on the same line did match (the quoted shape reads the code between the two quotes as a value). The plan therefore requires the template form.
- The one string of the clean stream test of Task 3 (`max_tokens=4096, token_count = 12345678, the token: authentication is checked first, token: "[REDACTED]"`) gave no hit.
- Texts matched today kept today's hit names: `password=` plus 12 characters and `DB_PASSWORD=` plus 12 characters gave `{"generic_password": 1}`; `api_key=` plus 24 gave `{"generic_api_key": 1}`; `token=` plus 24 gave `{"generic_token": 1}`.
- Time for the new pattern alone on one line of 200,000 characters (six shapes: letters and digits, `a.` repeated, `token=` repeated, an open quote followed by backslash pairs, `token: ` followed by letters, `api_key ` repeated): 0.05 seconds or less each.
- The pattern over the files the guard test reads: one match, `tests/review/test_review_handoff_intake.py:390`.
- `uv run pytest tests/review tests/audit tests/skills/test_handoff_protocol_skill.py tests/skills/test_closeout_protocol.py tests/cli/reflect/test_reviewer_brief_constraints.py` with the change loaded in memory: two failures, `tests/review/test_review_handoff_no_secret_files.py::test_no_secret_in_tracked_handoff_files` (the fixture line above) and `tests/review/test_review_handoff_safety.py::test_cases_cover_every_pattern` (no `CASES` entry yet). Tests that start the command in a new process did not see the in-memory change.
- The sentence Task 4 appends to the briefs does not trip the scan (`has_secret` is false for it).

## Pre-check

Advisory, read-only, no new readiness check. Simple plan: no.

- Files named by tasks: all exist (the product files `safety.py`, the eight caller files, the three briefs, `Makefile`, and under `tests/review/` the files `test_review_handoff_safety.py`, `_intake.py`, `_cmd.py`, `_eval_runner.py`, `_publish.py`, `_accept.py`, `_facts.py`, `_policy.py`, `_no_secret_files.py`, plus `tests/skills/test_handoff_protocol_skill.py`).
- Symbols named by tasks: all resolve (see Resolved symbols). The neighbour tests named in Tasks 1 and 3 exist: `tests/review/test_review_handoff_safety.py:238`, `tests/review/test_review_handoff_intake.py:389`, `tests/review/test_review_handoff_cmd.py:334`, `tests/review/test_review_handoff_eval_runner.py:682` and `:704`, `tests/review/test_review_handoff_publish.py:269`, `tests/review/test_review_handoff_accept.py:394`.
- Dependents of the touched symbols that no task names: none in `src/`. One file outside product code, `.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/size-probe.py`, calls `redact_text`; it is another plan's evidence script and is left alone.
