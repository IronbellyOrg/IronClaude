review: 2 of 3

Re-review of the surgical repair of the plan TASK-WF-designSpec-20261211-185353 (baseline, archived) by TASK-WF-designSpec-20261211-194345 (candidate). Reviewer: reflect-reviewer agent (read-only). Inputs: baseline sha256 940dc494e3794705790d2c1ba0e3645d0a31ce5ebcbc4e213f0cecd63eabf838, candidate sha256 e4bd7318323bcd27abb432857ddb43ca052d184d4969ae5f050ad62b4ddffed6, prior report .dev/reflect/pre-designSpec-20261211190002/REPORT.md. The saved `diff -w` output the reviewer worked from is `plan.diff` in this folder (hunks 6c6, 52c52, 65c65, 79c79, 110c110, 174c174, 188c188, 216c216, 224c224, 237a238).

The orchestrator saved this file from the reviewer's two messages; the first message was cut off by the notification channel inside the Step 1 evidence block, so the evidence block is kept in short form (the changed sentence of each hunk, as the reviewer re-sent it).

## Step 1 evidence block (changed sentences)

- 6c6: slug changed to the new package id.
- 52c52 (Task 2 body, M1): the paragraph gained the `gate_open` fixture, the `_seed_unknown(tmp_state, world, n)` helper with a `gh_world` world, the now-within-24-hours rule, the first `retry_state` is `pending` assertion and the counter reset.
- 65c65 (Task 2 acceptance, M2): BEFORE "exactly one `read_tail` call in each of the four cases"; AFTER "one `read_tail` call with a pending retry, one call without, no call with `audit=None` and no call when the store read raises".
- 79c79 (Task 3, M6): final sentence added: the field-set test fails until Task 4 updates it, so Phase 2 is committed as one unit.
- 110c110 (Task 5, M7): BEFORE "not an int (a bool is not an int) of 0 or more"; AFTER "fails the test `type(v) is int and v >= 0`".
- 174c174 (Task 9, M4): BEFORE "that every evidence token appears on both lines"; AFTER the four printed tokens appear on both lines and `complete` prints no tag.
- 188c188 (Task 10, M5): the exactly-at-the-limit file is described as complete newline-ended JSON object lines.
- 216c216 (Task 12, M8): places are found by heading or quoted sentence.
- 224c224 (Task 12 acceptance, M3): AFTER "No tracked file under `.claude/` is changed; the sync check is left to the last task."
- 237a238 (Task 13 acceptance, M3): added "Before the pull request, `make sync-dev` is run (its output under `.claude/` is gitignored and never staged), then the full `uv run pytest`, `make lint` and `make verify-sync` all pass."

Every AFTER sentence is in the candidate (lines 52, 65, 79, 110, 174, 188, 216, 224, 238) and every BEFORE sentence in the baseline. Roles are not swapped.

## Prior blocker status

- M1: resolved. Task 2 now names `gate_open`, `_seed_unknown(tmp_state, world, n)` and `gh_world`, and asserts `retry_state` is `pending` first. Repo checks: `gate_open` is a monkeypatch fixture at tests/issue_watch/test_cycle.py:7414; `_seed_unknown` is at test_cycle.py:7427 and writes an Orca-format id, a prompt, a cwd and `_PENDING_AT` (test_cycle.py:3679); `gh_world` is a fixture factory at tests/issue_watch/conftest.py:1158; `pending` is reachable in cycle.py:2417-2427; `record.retry_due` gives `retry_too_old` only at 24 hours or more (record.py:521, 737).
- M2: resolved. The acceptance line reads 1, 1, 0, 0, which agrees with the Task 2 body (line 54) and Task 1's acceptance (line 43).
- M3: resolved. Task 13 carries the `make sync-dev`, full `uv run pytest`, `make lint`, `make verify-sync` sentence as a prose acceptance bullet, not a new task or phase. The Task 12 bullet no longer demands a passing `make verify-sync`. Makefile:109 (`sync-dev`) and Makefile:166 (`verify-sync`) exist; the `.claude/` output of `sync-dev` is gitignored.

## Review of the non-blocking hunks (M4 to M8)

- M4: correct. The tag prints only when evidence is not `complete` (Task 8, spec 5.2). The AFTER text names exactly the four printed tokens and the untagged `complete`, and keeps them apart from the five JSON tokens.
- M5: correct. audit.py:193-217: a file of exactly the budget size starts at 0, so nothing is stripped, and `pieces.pop()` drops only the empty piece after a final newline. Valid JSON dicts with a string `kind` pass `_parse_tail_lines` (audit.py:220-234). `exhausted` is set at audit.py:351, so `limited` follows with `torn` false and `ignored_lines` 0.
- M6: correct. The new sentence is true: the field-set test at tests/issue_watch/test_audit_reader.py:706 fails after Task 3. It is consistent with Task 3's acceptance.
- M7: correct. `type(v) is int and v >= 0` matches spec rule c4. A bool, a string, a list and a negative int all fail it. It is consistent with Task 6's test values. Null and absent stay in c3.
- M8: correct. Wording only; the quoted sentences still locate each place.

## New findings

- F1 (Note, origin=changed): eight inline "(review finding Mn)" tags in executable plan text. They are review-process residue and change no value an implementer or check uses.
- F2 (Note, origin=changed): Task 2 says `now` is "less than 24 hours after `_PENDING_AT`". The existing status tests use FIXED_NOW + 120 s (test_cycle.py:7296). `_PENDING_AT` is CYCLE_NOW - 10 min, which is FIXED_NOW + 50 min (conftest.py:361: CYCLE_NOW = FIXED_NOW + 1 h). So that `now` is earlier than `_PENDING_AT`. It is still `pending`, because a negative age is below 24 hours. Wording only.

## Follow-up candidates

- F1: strip the "(review finding Mn)" tags before the plan runs, if a clean executable plan is wanted.
- F2: say "or any earlier `now`", or name FIXED_NOW + 120 s.
- No Medium findings.

## What I covered

Every hunk of the supplied diff, with each AFTER sentence confirmed in the candidate and each BEFORE sentence in the baseline; the three prior blockers against the AFTER text; the names the new text uses (`gate_open`, `_seed_unknown`, `_PENDING_AT`, `gh_world`, `make sync-dev`, `make verify-sync`, `make lint`); the code behind the changes (cycle.py `status_report`, record.py `retry_due`, audit.py `_tail_raw_lines` and `_read_chain`); cross-consistency of Tasks 1, 2, 3, 4, 5, 8, 9, 10, 12 and 13. The old slug appears only in `supersedes:` and `Replaces package:`, which is correct. Not redone: the workflow quality gate. The reviewer did not recompute the sha256 hashes.

verdict: PASS

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "(review finding M1)", "refs": [], "claim": "Review-process tags such as (review finding M1) were left inside executable plan text, which changes no value an implementer or a check uses."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "The `now` passed to `status_report` is less than 24 hours after `_PENDING_AT`", "refs": ["tests/issue_watch/test_cycle.py:7296", "tests/issue_watch/test_cycle.py:3679"], "claim": "The wording says now is after _PENDING_AT, but the existing status tests use FIXED_NOW plus 120 seconds, which is earlier; the entry is still pending, so only the wording is off."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
```

reviewer_model_self_report: claude-gw-tier1b (as stated in the reviewer's system prompt)
