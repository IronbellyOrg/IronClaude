model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T5.AC1 | This one was not missed. Attempt 2 met it (review-2.md:2), and the first fix kept it working (review-2.md:7, attempt-2.diff:247-266, attempt-2.diff:394-400). The fix that made unanswered tool calls count as pending permission prompts is also where the new leak came in: it stored the raw tool-call detail already cut to 300 characters (attempt-2.diff:261). | Rebuild the attempt-2 extractors and tests for this AC, including pending tool-call tracking and the "a human prompt clears open tool calls" rule. Change only where text gets redacted (see the differs-by line). |
| T5.AC2 | The three canary assertions passed (attempt-2.diff:852-866, review-2.md:3), but the redaction was still unsafe: redaction ran at each write site, so any value stored raw and cut early slipped past it. `detail[:LINE_CAP]` was cut before redaction (attempt-2.diff:261), and the cut text was only cleaned later, inside the pending text (attempt-2.diff:399-400, attempt-2.diff:431). By then the token was too short for the 36-character minimum (credential_scanner.py:24), so the final whole-file pass could not catch it either (attempt-2.diff:374-382). The tool name was also cut raw (`name[:80]`, attempt-2.diff:226). That is the same family of bug; the reviewer did not flag it. | Redact each log string once, in full, when an extractor reads it, and store only the redacted text. Every later cut (all are plain slices) then works on clean text. Add one parametrized test that places a run-time token across every cut boundary. Make `Acc.clean` cache by exact input so that two extractors reading the same string count one hit, and keep the exact hit-count assertion. |
| T5.AC3 | Not missed: met at review-2.md:4, using the import-scan test and the fresh-interpreter test (attempt-2.diff:904-933). | Keep both tests and the import allow-list unchanged. Add nothing to facts.py's imports outside that allow-list (attempt-2.diff:891-901). |
| T5.AC4 | Not missed: met at review-2.md:5 (code at attempt-2.diff:355-359, test at attempt-2.diff:944-950). | Keep the `no_human_prompt` critical item and its test as they were. |

differs-by: redaction moves from the write sites to the read sites. Every string an extractor takes from a full record goes through `acc.clean` on its full length before it is stored, so the accumulator (`Acc`) never holds raw log text. Every cap, head cut or tail cut then applies to text that is already clean. Both earlier attempts kept some raw strings in `Acc` and redacted them later (attempt-2.diff:261, attempt-2.diff:290-293, attempt-2.diff:341).

steps:
1. Create `src/superclaude/cli/review/handoff/facts.py` with the attempt-2 structure: constants, the `_Command`/`Acc`/`Facts` classes, the `_blocks`/`_tool_uses`/`_tool_results`/`_assistant_texts`/`_question` helpers, the 11 extractors in the `EXTRACTORS` tuple, `_critical`, `_scrub`, `facts_sha256`, `extract` and `critical_facts` (attempt-2.diff:7-448). Imports stay as they were: `Reduced`, `_text_of` and `is_human_prompt` from intake (intake.py:190, intake.py:204, intake.py:312), `atomic_write`, and `redact_text` (safety.py:86-91 gives `.text` and `.hits`). Steps 2-5 change it.
2. In `Acc`, add `_memo: dict[str, str]`. `clean(text)` returns the cached result when it has seen that exact text before. Otherwise it calls `redact_text(text, source_label=LABEL)`, adds the hits, caches `result.text` and returns it. Write a docstring that says `Acc` holds only cleaned strings.
3. Make every extractor clean on read:
   - `x_prompts`: clean, then cap at 8000.
   - `x_branches`/`x_cwds`: clean the key before `_span`.
   - `x_files`: clean the path.
   - `x_commands`: keep the full cleaned command, cut it to 800 when the list is built, and match `TEST_COMMAND`/`OUTWARD` against the raw command because that result is never written.
   - `x_urls`: clean each match.
   - `x_tools`: `acc.clean(name)[:80]`.
   - `x_pending`: store `(ln, name_clean, acc.clean(detail))` with no cut at all, and store `acc.pending = (ln, acc.clean(asked))`.
   - `x_standing`: match `STANDING` on the raw line, then `acc.clean(line.strip())[:LINE_CAP]` (as before).
   - `x_status`: store `acc.clean(text)` and `acc.clean(line.strip())`.
4. In `extract`, build the permission-prompt text from the already-clean name and detail, and cut the detail to `LINE_CAP` only there. In `_critical`, `item()` keeps `acc.clean(text)[:CRITICAL_CAP]` as a harmless second pass. `latest_status` stays clean-then-tail at 500, which keeps the first blocker fixed. Leave the `_scrub` pass over keys and values in place.
5. Search the new file for every `[:`, `[-` and `[` + `-` slice. Each must apply to a value that came out of `acc.clean`. The only exception is the `tail = text[-RESULT_TAIL:]` used only for result-pattern matching (attempt-2.diff:205), which is never stored. Add a one-line comment there saying so.
6. Create `tests/review/test_review_handoff_facts.py` from attempt-2.diff:455-960, with the same helpers and the run-time `canary()` (`"ghs_"` plus 40 random alphanumerics).
7. Add `test_a_token_across_every_cut_is_redacted_first`, parametrized over each cut, with the token placed so the cut falls inside it:
   - a non-final prompt at 2000 (token at offset 1980, followed by 5 more prompts);
   - the last prompt at 8000 (offset 7980);
   - a Bash command at 800 (offset 780);
   - a standing line at 300 (`"IMPORTANT: " + "x"*270 + token`);
   - `latest_goal` at 500 (prompt with the token at offset 480);
   - the `latest_status` tail at 500 (from attempt-2.diff:717-726);
   - an unanswered Bash command with the token at offset 262 and no result, as the blocker asks;
   - an unanswered question line ending in `?` at 500 (offset 480);
   - a tool name at 80 (`tool_use(token_prefix_name)`, token at offset 60).

   Each case asserts that `token`, `token[:20]` and `token[-20:]` are absent from `facts.path.read_text()` and that `facts.redactions.get("github_token", 0) >= 1`. The pending case also asserts that `pending_question` and the `pending_question` critical item exist, so the assertion is not passing just because the item is missing.
8. Keep `test_a_canary_in_a_tool_result_a_command_and_a_prompt_never_reaches_facts` with `facts.redactions == {"github_token": 3}`. The cache from step 2 is what stops the command being counted twice (once by `x_commands`, once by `x_pending`).
9. Run `uv run pytest tests/review/test_review_handoff_facts.py -v`, then `uv run pytest tests/review -q -k handoff`, then `uv run ruff check src/superclaude/cli/review/handoff tests/review/test_review_handoff_facts.py`. These are the same commands as extras-2.log:1 and extras-2.log:6. Do not touch any other file.

Relevant paths:
- /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/retries/T5/attempt-2.diff
- /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/retries/T5/review-2.md
- /home/coder/workspaces/worktrees/IronClaude/issue-1402/src/superclaude/cli/review/handoff/intake.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1402/src/superclaude/cli/review/handoff/safety.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1402/src/superclaude/cli/audit/credential_scanner.py

The worktree may not have been reverted: a search found `/home/coder/workspaces/worktrees/IronClaude/issue-1402/src/superclaude/cli/review/handoff/facts.py` still on disk (its line 74 matches attempt-2.diff:80). Check the revert before the next attempt starts. I did not fix the double-counting note where one secret is cleaned in two different shapes (a whole prompt and one line of it); the cache only removes duplicates of identical strings.
