model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T5.AC1 | The review passed it (review-2.md:2). But the attempt-2 fix that made an unanswered tool call count as a pending permission prompt kept the raw tool input cut to 300 characters (`detail[:LINE_CAP]`, attempt-2.diff:261, with `LINE_CAP = 300` at attempt-2.diff:39). That text later becomes the pending item (attempt-2.diff:397-400), so the fix for the earlier blocker created the new one (review-2.md:8). | Keep the full raw tool input. Redact it, then shorten it, only when the pending text is built. Keep every extractor test from attempt-2.diff:542-807, which passed (extras-2.log:5). |
| T5.AC2 | The canary tests put the tokens in the middle of short strings (attempt-2.diff:852-866). Only the latest-status cut had a test with a token crossing the cut (attempt-2.diff:717-726). Each site shortened text in its own way, and one of them (attempt-2.diff:261) shortened before redacting. The tool name is also shortened before redaction (`name[:80]`, attempt-2.diff:226). The final scrub (attempt-2.diff:374-382, 437) cannot catch either case: once the token is cut short, the `github_token` pattern no longer matches, because it needs 36 or more characters after the prefix (src/superclaude/cli/audit/credential_scanner.py:24). | Route every shortening through one helper that redacts first and then cuts. Add a test that puts a token across every cut, and a source-level test that forbids any other slice in facts.py. |
| T5.AC3 | Not missed: met (review-2.md:4). The import check and the fresh-interpreter check are at attempt-2.diff:904-925. | Keep both tests and `test_the_last_five_prompts_and_critical_facts_need_no_model` (attempt-2.diff:928-933) as they are. |
| T5.AC4 | Not missed: met (review-2.md:5). The no-prompt item is at attempt-2.diff:358-359 and its test at attempt-2.diff:944-950. | Keep them as they are. |

differs-by: The extractors store only raw, uncut text. Exactly one helper, `_fit` (redact the full string once, cached, then cut its head or tail), is allowed to shorten a string. A test that parses facts.py fails if a slice appears in any function other than `_fit` and a list-only `_newest`. Earlier attempts wrote `acc.clean(x)[:N]` separately at each site and fixed sites one at a time.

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

Files: `/home/coder/workspaces/worktrees/IronClaude/issue-1402/src/superclaude/cli/review/handoff/facts.py` and `/home/coder/workspaces/worktrees/IronClaude/issue-1402/tests/review/test_review_handoff_facts.py`.

Not checked: whether the two minor notes need more than step 2 (the cache stops one secret from being counted twice). The newest-open-call rule is left as it was. Risk: a file search still finds `src/superclaude/cli/review/handoff/facts.py` in the worktree, even though the revert was said to remove it. The implementer should check `git status` and overwrite the file completely rather than edit it.
