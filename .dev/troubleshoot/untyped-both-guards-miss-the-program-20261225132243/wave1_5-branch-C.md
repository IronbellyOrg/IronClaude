# Wave 1.5 branch C (semantic restrictions), as returned by the worker

degraded: false. Paths are relative to the repository root. Every quote was Read by the worker at that line. HTML escapes in the worker's reply are written here as the plain characters.

```json
[
  {"source_file": "src/superclaude/hooks/scripts/launch-level-guard.sh", "file_line": 648, "quoted_text": "# shortcut: 8192 bytes and 64 arguments at most, so the check ends inside the hook's 5 s limit; raise only with a timing test.", "applies_to": "send/ask raw-command check: the caps may not be raised without a timing test"},
  {"source_file": "src/superclaude/hooks/scripts/launch-level-guard.sh", "file_line": 645, "quoted_text": "LL_RE_CALL=\"^ *([A-Za-z0-9_.@+/-]*/)?orca +orchestration +(send|ask)(( +${LL_RE_TOK})*) *\\$\"", "applies_to": "send/ask check: the whole raw command must be one call whose program name is exactly orca; this anchor refuses the quoted-message send today"},
  {"source_file": "src/superclaude/hooks/scripts/launch-level-guard.sh", "file_line": 641, "quoted_text": "# a segment), so the raw command must be one orca send|ask call of plain words and quoted", "applies_to": "send/ask check (comment 639-642): the word list is not the real argument list, so the decision is made on the raw command"},
  {"source_file": "src/superclaude/hooks/scripts/launch-level-guard.sh", "file_line": 535, "quoted_text": "# substitution runs over the text (fact T5); one sed and four tr.", "applies_to": "Bash/Monitor branch: no pattern substitution over the command text, and exactly one sed and four tr processes"},
  {"source_file": "tests/hooks/test_launch_level_guard.py", "file_line": 2192, "quoted_text": "assert (calls.count(\"sed\"), calls.count(\"tr\")) == counts", "applies_to": "test_nrm_one_sed_four_tr pins the number of sed and tr processes"},
  {"source_file": "tests/hooks/test_launch_level_guard.py", "file_line": 2173, "quoted_text": "(\"Bash\", {\"command\": \"git status | tail -5\"}, (1, 4)),", "applies_to": "same test: a Bash call costs exactly 1 sed and 4 tr"},
  {"source_file": "tests/hooks/test_launch_level_guard.py", "file_line": 1934, "quoted_text": "assert text.count(\"# >>> normalise\") == 1", "applies_to": "test_nrm_block_is_marked_once: each normalise marker appears exactly once"},
  {"source_file": "src/superclaude/hooks/scripts/launch-level-guard.sh", "file_line": 540, "quoted_text": "# >>> normalise (NM1a to NM7; the tests run this block on its own)", "applies_to": "normalise block (540-555) must stay runnable on its own"},
  {"source_file": "src/superclaude/hooks/scripts/launch-level-guard.sh", "file_line": 603, "quoted_text": "# verb Orca runs is unknown (w1 and w2 are \"-\"); the loop stops there, so its cost", "applies_to": "the orca arm of the word loop: the inner loop stops early so its cost does not grow with later words"},
  {"source_file": "tests/hooks/test_launch_level_guard_worker.py", "file_line": 105, "quoted_text": "assert time.monotonic() - started < 3", "applies_to": "test_a_command_with_very_many_orca_words_is_blocked_inside_the_time_limit: 3000 to 12000 orca words refused in under 3 seconds"},
  {"source_file": "tests/hooks/test_launch_level_guard_worker.py", "file_line": 86, "quoted_text": "assert time.monotonic() - started < 5", "applies_to": "test_the_address_check_ends_well_inside_the_hook_time_limit: a send with 1300 option pairs refused in under 5 seconds"},
  {"source_file": "tests/hooks/test_launch_level_guard.py", "file_line": 1046, "quoted_text": "LARGE_LIMIT_S = 3.5", "applies_to": "speed pin for 64 KB commands"},
  {"source_file": "tests/hooks/test_launch_level_guard.py", "file_line": 4929, "quoted_text": "assert mirror.read_text() == HOOK.read_text()", "applies_to": "plugin copy of the guard must equal the source guard"},
  {"source_file": "tests/hooks/test_launch_level_guard_l2_tokens.py", "file_line": 151, "quoted_text": "assert filecmp.cmp(HOOK, mirror, shallow=False)", "applies_to": "second pin of guard and plugin copy byte equality"},
  {"source_file": "src/superclaude/hooks/scripts/launch-level-guard.sh", "file_line": 10, "quoted_text": "# launch-level-guard-version: 6", "applies_to": "version stamp; must sit in the first 10 lines"},
  {"source_file": "tests/hooks/test_launch_level_guard.py", "file_line": 4930, "quoted_text": "assert \"# launch-level-guard-version: 6\" in HOOK.read_text().splitlines()[:10]", "applies_to": "version stamp pin (also line 267); 4931-4935 forbid stamps 1 to 5"},
  {"source_file": "src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py", "file_line": 1022, "quoted_text": "GUARD_VERSION_LINE = \"# launch-level-guard-version: 6\"", "applies_to": "claim preflight: reports the installed guard as stale when this exact line is missing"},
  {"source_file": "tests/skills/test_issue_orca_worktree.py", "file_line": 2496, "quoted_text": "assert \"launch-level-guard-version: 6\" in reason", "applies_to": "claim preflight test pins the stamp number in the stale message"},
  {"source_file": "src/superclaude/hooks/scripts/launch-level-guard.sh", "file_line": 5, "quoted_text": "# with a message on stderr; never exit 1, no onFailure. Only a session that the", "applies_to": "guard exit contract: exit 0 allows, exit 2 blocks, never exit 1"},
  {"source_file": "src/superclaude/hooks/scripts/require-orca-worktree-agent.sh", "file_line": 11, "quoted_text": "#   allow -> exit 0; block -> one message on stderr + exit 2; never exit 1.", "applies_to": "worktree guard decision contract; lines 12-15: fail open on any input it cannot judge; blocks only when the scanner positively reports a bare create"},
  {"source_file": "src/superclaude/hooks/scripts/require-orca-worktree-agent.sh", "file_line": 145, "quoted_text": "if (b == \"orca\" || b ~ /^\\$/) { isorca[o] = 1; nargs[o] = 0; a1[o] = \"\"; a2[o] = \"\"; hasagent[o] = 0; hashelp[o] = 0 }", "applies_to": "worktree guard, the only place the program name is tested; line 102 prints the word orca and line 349 blocks only on that exact output"},
  {"source_file": "tests/hooks/test_require_orca_worktree_agent.py", "file_line": 133, "quoted_text": "assert result.stderr.decode() == BLOCK_MESSAGE", "applies_to": "worktree guard refusal text is pinned byte for byte (BLOCK_MESSAGE, lines 31-38)"}
]
```

Worker notes:

- Neither script uses MUST / SHALL / FORBIDDEN wording; the binding limits are the `shortcut:` line (648), the "one sed and four tr" remark (535) with its test, and the header exit contracts.
- `orca-ide` is not read as a path to `orca`: the word character set on line 552 keeps `-`, and line 592 strips only the directory part, so the word stays `orca-ide` and misses the `orca)` case on line 600.
- `tests/hooks/test_launch_level_guard_worker.py:73` (`"/usr/local/bin/" + HEARTBEAT,`) requires a send through an absolute path to stay allowed.
- If the stamp moves from 6 to 7, these change together: guard line 10 and its plugin copy; `orca_worktree.py:1022`; `tests/hooks/test_launch_level_guard.py` lines 267 and 4930-4935; `tests/skills/test_issue_orca_worktree.py` lines 1491, 2314-2338 and 2496.
- Not checked by the worker: the plugin copies; `GUARD_COMMANDS` used on `orca_worktree.py` line 1148 was not located.
