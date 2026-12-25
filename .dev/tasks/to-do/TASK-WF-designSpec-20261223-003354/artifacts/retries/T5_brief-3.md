pick: advice-3-a.md; runner-up: advice-3-b.md; reason: 1 vs 0 review findings cited
## Task 5: Add the deterministic facts and critical facts

Acceptance criteria:
- `uv run pytest tests/review/test_review_handoff_facts.py -v` passes: one test per extractor; the last unanswered prompt is found; a standing instruction that sits in a tool result cut by reduction is still extracted from the full record; two runs on the same input give the same `sha256`.
- A canary token placed in a tool result, in a shell command and in a human prompt is absent from `facts.json` (three assertions), and the hit count is recorded by pattern name.
- The last 5 human prompts and the critical facts are produced without any model call (the test imports no client and runs offline).
- A fixture log with no human prompt yields an empty `human_prompts` list and a `critical` list that states so, not an exception.
Ids in source order: T5.AC1 to T5.AC4 are the four bullets above, first to last.

steps:
1. Create `src/superclaude/cli/review/handoff/facts.py` with the same public surface and structure as attempt-2.diff:7-448. That means the same imports (`Reduced`, `_text_of`, `is_human_prompt` from intake.py, found at src/superclaude/cli/review/handoff/intake.py:190, 204, 312; `atomic_write` from src/superclaude/cli/review/handoff/runstate.py:107; `redact_text` from src/superclaude/cli/review/handoff/safety.py:152), plus `SCHEMA`, the constants, the 11-function `EXTRACTORS` tuple, `Facts`, `facts_sha256`, `extract(reduced, full_records)` and `critical_facts`. Read only `reduced.records()` (full records, intake.py:327), never `reduced.lines`. Apply steps 2-7 while writing it.
2. In `Acc`, add `memo: dict[str, str]`. Make `clean(text)` return `memo[text]` when it exists. Otherwise call `redact_text(text, source_label=LABEL)` once, add its `hits` to `acc.hits`, store the result in `memo` and return it. Each distinct raw string is then redacted and counted only once.
3. Add exactly two shortening helpers and no other slice anywhere in the module:
   - `_fit(acc, text, cap, *, tail=False)` returns `acc.clean(text)[-cap:]` if `tail` is set, else `acc.clean(text)[:cap]`.
   - `_newest(items, n)` returns `list(items)[-n:]` and is used only on lists of facts, never on a string.
4. The extractors store raw full text only:
   - `x_prompts` stores the raw prompt text.
   - `_Command` gets a `raw` field holding the full command. The `test_command` and `outward` flags are computed on the raw command, as at attempt-2.diff:193-194.
   - `x_pending` stores `(ln, name, detail)` with the full detail and no cut.
   - `x_standing` keys `acc.standing` by the raw stripped line (pop then set, so a repeat moves to the newest place).
   - `x_tools` counts the raw name.
   - `x_status` and the `Next:` line store raw text.
5. Remove the result-tail slice. Match the test outcome with `RESULT_FAILED.search(text, max(0, len(text) - RESULT_TAIL))`, and the same for `RESULT_PASSED`, instead of `text[-RESULT_TAIL:]`.
6. When `extract` and `_critical` build the output, shorten only through `_fit`:
   - prompt text: `_fit(acc, raw, LAST_PROMPT_CAP)` for the last 5 prompts, `_fit(acc, raw, PROMPT_CAP)` for older ones
   - `cmd`: `_fit(acc, c.raw, COMMAND_CAP)`
   - tool-histogram key: `_fit(acc, name, 80)`
   - unanswered tool call: build `f"unanswered tool call or permission prompt: {name} {_fit(acc, detail, LINE_CAP)}"`, then pass that string through `_fit(..., CRITICAL_CAP)` for both `pending_question` and the critical item
   - standing items: `_fit(acc, line, LINE_CAP)`
   - uncertain outward action: `f"{_fit(acc, c.raw, LINE_CAP)} ({why})"`
   - `latest_goal` and `next_requested_action`: `_fit(acc, raw_prompt_or_line, CRITICAL_CAP)`
   - `latest_status`: `_fit(acc, raw.strip(), CRITICAL_CAP, tail=True)`
   - standing and uncertain lists: `_newest(..., MAX_LISTED)`

   Keep the no-prompt item, the fixed order of kinds, the final `_scrub` (now using the cached `acc.clean`), the sorted-key document with `schema` first and `sha256` last, and `Facts.redactions` exactly as at attempt-2.diff:337-443.
7. Keep the pending rule from attempt-2.diff:247-266 and 394-400: a human prompt clears pending items, a tool result closes its call, and the newest open call wins unless a later question exists. Only the stored detail changes.
8. Create `tests/review/test_review_handoff_facts.py` by porting every test at attempt-2.diff:455-960, keeping the exact hit-count checks. They passed on that tree (extras-2.log:5), and the cache in step 2 keeps the counts the same. Build canaries at run time as at attempt-2.diff:485-486.
9. Add a test for the reviewer's case. Use one unanswered `Bash` call (no result, no later prompt) whose command is `"x" * 262 + token + " && echo done"`. Assert that no 8-character window of `token[4:]` appears in `facts.json`, and that the pending text starts with `unanswered tool call or permission prompt: Bash`.
10. Add one parametrized test that puts a run-time token across each cut, with the cut boundary falling inside the token:
    - an older prompt at 2,000 (six prompts, token at offset 1,980 of the first)
    - the last prompt at 8,000
    - a command at 800
    - a standing line at 300 (`IMPORTANT: ` + padding + token, inside a tool result)
    - `latest_goal` at 500
    - the status tail at 500
    - the pending tool-call detail at 300
    - a tool name at 80
    - an uncertain outward action at 300 (`git push ` + padding + token, no result)

    For each, assert that no 8-character window of `token[4:]` is in the written file and that `facts.redactions["github_token"] >= 1`.
11. Add a source test: parse facts.py with `ast`, walk every `FunctionDef`, and assert that every `ast.Subscript` whose `slice` is an `ast.Slice` sits inside a function named `_fit` or `_newest`. Also assert that no module-level slice exists.
12. Run `uv run pytest tests/review/test_review_handoff_facts.py -v`, then `uv run pytest tests/review -q -k handoff`, then `uv run ruff check src/superclaude/cli/review/handoff tests/review/test_review_handoff_facts.py`. No `make sync-dev` is needed, because no command, skill or agent changes.

differs-by: The extractors store only raw, uncut text. Exactly one helper, `_fit` (redact the full string once, cached, then cut its head or tail), is allowed to shorten a string. A test that parses facts.py fails if a slice appears in any function other than `_fit` and a list-only `_newest`. Earlier attempts wrote `acc.clean(x)[:N]` separately at each site and fixed sites one at a time.
