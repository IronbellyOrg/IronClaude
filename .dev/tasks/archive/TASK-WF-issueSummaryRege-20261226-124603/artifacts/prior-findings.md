review: 4 of 4

# Re-review of the second repair of the plan for issue 1930 (the handoff text cleaner misses six secret forms)

Verdict: **FAIL**. The first earlier blocking finding (a Task 1 check that could not pass) is fixed. The second (placeholders that are kept today would be removed) is only partly fixed, so it stays open.

Candidate (the repaired plan): `/home/coder/workspaces/worktrees/IronClaude/issue-1930/.dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-123544/TASK-WF-issueSummaryRege-20261226-123544.md`. "Line N" below means a line of this file.

## Step 1: evidence block

These lines are copied from the supplied `diff -w` output (`/tmp/ic1930-proto/rereview4.diff`).

### BEFORE (baseline)

```text
< slug: TASK-WF-issueSummaryRege-20261226-122134
< - Placeholder cases appended to the parameter list of `test_proven_placeholder_values_are_exempt`: `secret=${APP_SECRET}`, `passphrase=changeme`, `api_key = "${API_KEY}"`, `token: "<YOUR_TOKEN>"`. Each must come back unchanged with no hits.
< - In that run the unchanged-text cases, the placeholder cases, the marker cases, the known-limit cases [M2, M6] and the "keeps today's result" cases pass already, which shows they pin present behaviour.
< - `_find_spans` (line 107) [M4, M6]: two tests, for a `secret_assignment` match only, in this order. First, the marker rule, only for a value group that holds `[REDACTED]` or `[REDACTED: unscannable]`: take those markers and all white space out of the value, and skip the match when fewer than 8 characters are left; a value that holds no marker is never skipped by this rule. Second, the skip rule: take the span of the value group, `match.span(match.lastindex)`; if one single span found by an earlier pattern in this call starts at or before the value's start and ends at or after the value's end, skip the match; in every other case add it. Do not compare each match with every earlier span, because one line can hold more than 10,000 matches: before the `secret_assignment` pattern runs, sort the earlier spans by start, keep the running maximum of their ends, and look up the last start at or before the value's start with `bisect`. Because the new entry is last in `_PATTERNS`, the private-key spans and every other pattern's spans are known when it runs. A text whose value lies wholly inside an earlier span keeps its hit names and its output. A text that an earlier pattern cuts only in part gains one `secret_assignment` hit and loses the rest of its value.
```

### AFTER (candidate)

```text
> slug: TASK-WF-issueSummaryRege-20261226-123544
> - Decision, a placeholder with a sign after it [F2]: an unquoted value that is a placeholder once trailing `.`, `,`, `;`, `)` and `]` are taken off is not a `secret_assignment` hit, so texts such as `export API_KEY=${API_KEY};` stay unchanged as they do today; a value that is not a placeholder is still removed.
> - Placeholder cases appended to the parameter list of `test_proven_placeholder_values_are_exempt`: `secret=${APP_SECRET}`, `passphrase=changeme`, `api_key = "${API_KEY}"`, `token: "<YOUR_TOKEN>"`. Each must come back unchanged with no hits. [F2] These nine also come back unchanged with no hits: `export API_KEY=${API_KEY};`, `Set API_KEY=<YOUR_API_KEY>.`, `secret=${APP_SECRET},`, `(api_key=${API_KEY})`, `token=process.env.API_TOKEN;`, `[token=${GH_TOKEN}]`, `passphrase=changeme.`, `secret=xxxxxxxxxxxx,`, `api_key=your_key)`; on the removal side, `secret=` followed by a generated value and `,`, and `secret=${APP_SECRET}` directly followed by a generated value and `,`, each give one `secret_assignment` hit with the value absent (these two are among the failing tests of this task). The texts with `<YOUR_API_KEY>`, `process.env`, `changeme`, `xxxxxxxxxxxx` and `your_key` are built from a `{v}` template at test time (the whole value part, sign included, is the placeholder), because their raw source line would match the pattern in the guard test; the `${...}` texts may be written as they are, since the guard test skips a match that holds `${`.
> - In that run the unchanged-text cases, the placeholder cases that expect no hit [F2], the marker cases that expect no hit [F1], the known-limit cases [M2, M6] and the "keeps today's result" cases pass already, which shows they pin present behaviour.
> - `_find_spans` (line 107) [M4, M6]: three tests, for a `secret_assignment` match only, in this order. First [F2], only for an unquoted value (group 3 or 4): skip the match when `value.rstrip(".,;)]")` passes `fullmatch` against `_PLACEHOLDER_PATTERNS`; `_is_placeholder` and the test for every other pattern are not changed. Then the marker rule, only for a value group that holds `[REDACTED]` or `[REDACTED: unscannable]`: take those markers and all white space out of the value, and skip the match when fewer than 8 characters are left; a value that holds no marker is never skipped by this rule. Third [F2], the skip rule: take the span of the value group, `match.span(match.lastindex)`; if one single span found by an earlier pattern in this call starts at or before the value's start and ends at or after the value's end, skip the match; in every other case add it. Do not compare each match with every earlier span, because one line can hold more than 10,000 matches: before the `secret_assignment` pattern runs, sort the earlier spans by start, keep the running maximum of their ends, and look up the last start at or before the value's start with `bisect`. Because the new entry is last in `_PATTERNS`, the private-key spans and every other pattern's spans are known when it runs. A text whose value lies wholly inside an earlier span keeps its hit names and its output. A text that an earlier pattern cuts only in part gains one `secret_assignment` hit and loses the rest of its value.
```

## Earlier blocking findings

| Earlier finding | Status | Why, from the new text |
|---|---|---|
| F1: a Task 1 acceptance check could not pass | resolved | Line 75 now says "the marker cases that expect no hit". The two marker cases that expect a hit are no longer claimed to pass on the unchanged cleaner. I checked the no-hit marker cases against today's patterns and none of them matches. |
| F2: a placeholder followed by punctuation is removed | **open** | The four examples of the earlier report are fixed (the trial record `/tmp/ic1930-proto/ph7-out.txt` shows them kept). The same fault remains for other following signs, including the closing curly bracket and the backslash of an escape in raw JSON. See G1. |

## Findings

### G1. Blocking (Decision): placeholders that are kept today are still removed when another sign follows them

- **Tag:** origin=changed (lines 27 and 106).
- **Affected action:** cleaning handoff text, and the reply check that refuses a whole chunk reply. That check scans the raw reply text (`/home/coder/workspaces/worktrees/IronClaude/issue-1930/src/superclaude/cli/review/handoff_cmd.py:1349-1350`), and a hit ends the attempt as `invalid` / `scan_hit` (same file, lines 943-944, 1058-1059 and 1178-1179).
- **What happens:** the new rule takes off only `.`, `,`, `;`, `)` and `]` from the end of the value. An unquoted value runs to the next space, quote or backtick (line 92). The placeholder test needs the whole value to match (`/home/coder/workspaces/worktrees/IronClaude/issue-1930/src/superclaude/cli/review/handoff/safety.py:104`). So each of these is removed:

| Text | Value the new pattern reads | Today |
|---|---|---|
| Raw JSON `"export API_KEY=${API_KEY}\nmake test"` (`\n` is the two characters in the JSON) | `${API_KEY}\nmake` | unchanged |
| Raw JSON `"run \"export API_KEY=${API_KEY}\""` | `${API_KEY}\` | unchanged |
| `{token=${GH_TOKEN}}` | `${GH_TOKEN}}` | unchanged |
| `?api_key=${API_KEY}&page=2` | `${API_KEY}&page=2` | unchanged |
| `Set API_KEY=<YOUR_API_KEY>?` | `<YOUR_API_KEY>?` | unchanged |

- **Why they are unchanged today:** no current rule matches `secret=`, and the current API key and token rules do not accept `$` or `<` as the start of a value (`/home/coder/workspaces/worktrees/IronClaude/issue-1930/src/superclaude/cli/audit/credential_scanner.py:29` and `:36`).
- **What it contradicts:** line 15 promises to keep "every placeholder and every removal it has today". The issue requires "Preserve placeholders already kept today" (`/home/coder/workspaces/worktrees/IronClaude/issue-1930/.dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-123544/source.md:65` and `:67`). None of the listed over-removals on line 31 mentions placeholders.
- **No planned check sees it:** the nine new placeholder texts on line 64 use only the five signs the rule takes off.
- **Fix direction (not run):** adding more signs to the strip list cannot work for `}` or `>`, because that would also cut the closing sign of `${...}` and `<YOUR_...>` themselves. Instead, for unquoted values only, match a placeholder at the start of the value and skip the match when what follows starts with a sign and holds no run of 8 letters or digits. This still removes `${APP_SECRET}` followed by a generated value. Add the two raw JSON texts and the curly bracket text to the placeholder tests, and record what still gets removed.

### G2. Note: one sentence now says more than is true

- **Tag:** origin=unchanged (line 26), made inaccurate by the changed line 27.
- Line 26 ends "A value that holds no marker always counts." Line 27 now says a placeholder with a sign after it does not count, and such a value holds no marker.
- **Fix:** say "the marker rule never skips a value that holds no marker", as line 106 already does.

## Coverage

- **Read:**
  - The review prompt file, the candidate in full, its source file, the earlier review report and the supplied diff.
  - Both trial records.
  - The cleaner (`safety.py`), the shared scanner patterns (first 70 lines), the guard test and the safety tests.
  - A search of the review command code for the reply check.
- **Checked on the changed text and holding:**
  - The nine new placeholder texts are kept today and are skipped by the new rule.
  - The two removal texts still give a hit.
  - The plan's statements about which test texts the guard test would flag are correct.
- **Not done:**
  - I ran no code. The five rows in G1 come from reading the pattern and the rule. The trial record does not include them.
  - I did not check the candidate's sha256, and I did not open the baseline file (the supplied diff stands in for it).
  - The prompt's text search of quoted lines was not run.
  - As instructed, the earlier findings F3, F4 and F5 were not rechecked or graded.
- **Scoped PASS line:** none, because one blocking finding is open. Scope was changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn.
- **Next step:** this was review 4 of 4, so the open finding goes to the owner. There is no fifth review.

counts: blocking=1 label_high=1 medium=0 note=1

verdict: FAIL

## Findings block

```findings-v1
{"id": "G1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "skip the match when `value.rstrip(\".,;)]\")` passes `fullmatch` against `_PLACEHOLDER_PATTERNS`", "anchor2": "keeps every placeholder and every removal it has today", "refs": ["REQ-1930001", "REQ-1930003"], "claim": "A placeholder followed by a curly bracket, a JSON escape backslash, a question mark or a query string is still removed and can get a chunk reply refused, although the cleaner keeps it today.", "repeat_of": "3:F2"}
{"id": "G2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "A value that holds no marker always counts.", "refs": ["REQ-1930003"], "claim": "The sentence is no longer true, because a placeholder with a sign after it holds no marker and does not count."}
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "open"}
```
